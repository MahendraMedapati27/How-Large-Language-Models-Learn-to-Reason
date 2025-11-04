"""
Setup script for LLM Reasoning System
======================================

This script helps set up the project environment.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.8 or higher."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required.")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def create_env_file():
    """Create .env file from .env.example if it doesn't exist."""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    if env_example.exists():
        # Copy .env.example to .env
        with open(env_example, 'r') as f:
            content = f.read()
        with open(env_file, 'w') as f:
            f.write(content)
        print("✅ Created .env file from .env.example")
        print("⚠️  Please edit .env and add your Gemini API key!")
        return True
    else:
        # Create basic .env file
        with open(env_file, 'w') as f:
            f.write("# Gemini API Configuration\n")
            f.write("GEMINI_API_KEY=your_gemini_api_key_here\n")
            f.write("\n# Model Configuration (Optional)\n")
            f.write("DEFAULT_MODEL=gemini-pro\n")
            f.write("DEFAULT_TEMPERATURE=0.7\n")
        print("✅ Created .env file")
        print("⚠️  Please edit .env and add your Gemini API key!")
        return True

def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def verify_installation():
    """Verify that the installation was successful."""
    print("\n🔍 Verifying installation...")
    try:
        # Try importing the main module
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        from reasoning_engine import ReasoningEngine
        print("✅ ReasoningEngine imported successfully")
        
        # Check if API key is set
        from dotenv import load_dotenv
        load_dotenv()
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key and api_key != 'your_gemini_api_key_here':
            print("✅ Gemini API key is set")
        else:
            print("⚠️  Gemini API key not set. Please add it to .env file")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def main():
    """Main setup function."""
    print("="*60)
    print("🧠 LLM Reasoning System - Setup")
    print("="*60)
    print()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Verify installation
    if not verify_installation():
        sys.exit(1)
    
    print("\n" + "="*60)
    print("✅ Setup complete!")
    print("="*60)
    print("\n📝 Next steps:")
    print("   1. Edit .env file and add your Gemini API key")
    print("   2. Run examples: python examples/basic_examples.py")
    print("   3. Run Streamlit app: streamlit run streamlit_app.py")
    print("\n🎉 Happy coding!")

if __name__ == "__main__":
    main()

