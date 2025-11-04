# 🚀 Quick Start Guide

Get up and running with the LLM Reasoning System in minutes!

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/MahendraMedapati27/How-Large-Language-Models-Learn-to-Reason.git
cd How-Large-Language-Models-Learn-to-Reason
```

### Step 2: Set Up Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Or run the setup script:

```bash
python setup.py
```

## Usage

### Basic Example

```python
from src.reasoning_engine import ReasoningEngine

engine = ReasoningEngine(model="gemini-2.5-flash")

problem = "What is 234 + 567 + 891?"
result = engine.solve(problem, strategy='cot')

print(result['solution'])
```

### Run Examples

```bash
python examples/basic_examples.py
```

### Run Streamlit App

```bash
streamlit run streamlit_app.py
```

## Available Strategies

1. **Chain-of-Thought (CoT)** - `strategy='cot'`
2. **Self-Consistency** - `strategy='self_consistency'`
3. **Tree-of-Thoughts (ToT)** - `strategy='tot'`
4. **Best-of-N (BoN)** - `strategy='bon'`
5. **Self-Refinement** - `strategy='self_refine'`

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check out the [examples](examples/) directory
- Try the [Streamlit app](streamlit_app.py) for interactive usage

Happy coding! 🎉

