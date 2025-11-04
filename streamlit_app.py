"""
Streamlit Frontend for LLM Reasoning System
============================================

A beautiful, interactive web interface for exploring different LLM reasoning strategies.
"""

import streamlit as st
import os
import html
from dotenv import load_dotenv
import sys
from pathlib import Path

# Add parent directory to path to import src package
sys.path.insert(0, str(Path(__file__).parent))

from src.reasoning_engine import ReasoningEngine
from src.chain_of_thought import ChainOfThought
from src.self_consistency import SelfConsistency
from src.tree_of_thoughts import TreeOfThoughts
from src.best_of_n import BestOfN
from src.self_refinement import SelfRefinement

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="LLM Reasoning System",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .strategy-card {
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    .result-box {
        padding: 1.5rem;
        border-radius: 8px;
        background-color: #ffffff;
        border-left: 4px solid #1f77b4;
        margin-top: 1rem;
        color: #1e1e1e;
        line-height: 1.6;
        font-size: 1rem;
    }
    .result-box p {
        color: #1e1e1e;
        margin: 0.5rem 0;
    }
    .result-box strong {
        color: #1f77b4;
        font-weight: 600;
    }
    /* Fix text area contrast in dark theme */
    .stTextArea textarea {
        color: #1e1e1e !important;
        background-color: #ffffff !important;
    }
    .stTextArea textarea:disabled {
        color: #1e1e1e !important;
        background-color: #f5f5f5 !important;
    }
    .metric-box {
        display: inline-block;
        padding: 0.5rem 1rem;
        margin: 0.5rem;
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def main():
    """Main Streamlit application."""
    
    # Header
    st.markdown('<div class="main-header">🧠 LLM Reasoning System</div>', unsafe_allow_html=True)
    st.markdown("### Master the Art of AI Reasoning - From Theory to Implementation")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # API Key input
        api_key = st.text_input(
            "Gemini API Key",
            value=os.getenv('GEMINI_API_KEY', ''),
            type="password",
            help="Enter your Gemini API key or set it in .env file"
        )
        
        if not api_key:
            st.warning("⚠️ Please enter your Gemini API key")
            st.stop()
        
        # Model selection
        model = st.selectbox(
            "Model",
            ["gemini-2.5-flash", "gemini-2.5-pro", "gemini-2.0-flash-exp", "gemini-pro", "gemini-1.5-pro", "gemini-1.5-flash"],
            index=0,
            help="Select the Gemini model to use (will fallback to gemini-pro if not available)"
        )
        
        st.divider()
        
        # Strategy selection
        st.header("🎯 Strategy Selection")
        strategy = st.radio(
            "Choose Reasoning Strategy",
            ["Chain-of-Thought (CoT)", "Self-Consistency", "Tree-of-Thoughts (ToT)", 
             "Best-of-N (BoN)", "Self-Refinement", "Compare All"],
            help="Select the reasoning strategy to use"
        )
        
        st.divider()
        
        # Strategy parameters
        st.header("📊 Parameters")
        
        if strategy == "Chain-of-Thought (CoT)":
            use_few_shot = st.checkbox("Use Few-Shot Examples", value=False)
            temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
        
        elif strategy == "Self-Consistency":
            num_paths = st.slider("Number of Paths", 3, 10, 5, 
                                 help="⚠️ Note: Each path makes an API call. Lower values use fewer API calls and reduce rate limit issues.")
            temperature = st.slider("Temperature", 0.0, 1.0, 0.8, 0.1)
        
        elif strategy == "Tree-of-Thoughts (ToT)":
            depth = st.slider("Search Depth", 2, 5, 3)
            branches = st.slider("Branches per Node", 2, 5, 3)
            temperature = st.slider("Temperature", 0.0, 1.0, 0.9, 0.1)
        
        elif strategy == "Best-of-N (BoN)":
            n = st.slider("Number of Solutions", 3, 10, 5,
                         help="⚠️ Note: Each solution makes an API call. Lower values use fewer API calls and reduce rate limit issues.")
            temperature = st.slider("Temperature", 0.0, 1.0, 0.9, 0.1)
        
        elif strategy == "Self-Refinement":
            max_iterations = st.slider("Max Refinement Iterations", 1, 5, 3)
            temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
        
        # Example problems
        st.divider()
        st.header("📝 Example Problems")
        
        examples = {
            "Math Problem": """
            A bookstore has 120 books. On Monday, they sold 25% of their books.
            On Tuesday, they received a shipment of 40 new books.
            How many books do they have now?
            """,
            "Logic Puzzle": """
            A farmer has chickens and cows. Together they have 20 heads and 56 legs.
            How many chickens and how many cows does the farmer have?
            """,
            "Planning Task": """
            Plan a 3-day budget trip to a beach destination.
            Budget: $500
            Priorities: accommodation, food, activities
            Provide a detailed plan.
            """,
            "Coding Task": """
            Write a Python function that checks if a string is a valid palindrome,
            ignoring spaces and punctuation. Include docstring and example usage.
            """
        }
        
        example_choice = st.selectbox("Select Example", ["None"] + list(examples.keys()))
        
        if example_choice != "None":
            st.text_area("Example Problem", examples[example_choice], height=150, disabled=True)
    
    # Main content area
    st.markdown("---")
    
    # Problem input
    st.header("📝 Enter Your Problem")
    
    problem = st.text_area(
        "Problem Description",
        value=examples.get(example_choice, "") if example_choice != "None" else "",
        height=150,
        placeholder="Enter the problem you want to solve using LLM reasoning..."
    )
    
    if not problem.strip():
        st.info("👆 Please enter a problem or select an example from the sidebar")
        st.stop()
    
    # Solve button
    if st.button("🚀 Solve Problem", type="primary", use_container_width=True):
        
        # Initialize engine
        try:
            engine = ReasoningEngine(model=model, verbose=False, api_key=api_key)
            
            # Progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Execute based on strategy
            if strategy == "Chain-of-Thought (CoT)":
                status_text.text("🧠 Applying Chain-of-Thought reasoning...")
                progress_bar.progress(20)
                result = engine.solve(problem, strategy='cot', few_shot=use_few_shot, temperature=temperature)
                
            elif strategy == "Self-Consistency":
                status_text.text("🔄 Generating multiple reasoning paths...")
                progress_bar.progress(30)
                result = engine.solve(problem, strategy='self_consistency', num_samples=num_paths, temperature=temperature)
                
            elif strategy == "Tree-of-Thoughts (ToT)":
                status_text.text("🌳 Exploring reasoning tree...")
                progress_bar.progress(40)
                result = engine.solve(problem, strategy='tot', depth=depth, branches=branches, temperature=temperature)
                
            elif strategy == "Best-of-N (BoN)":
                status_text.text("🎲 Generating and evaluating solutions...")
                progress_bar.progress(50)
                result = engine.solve(problem, strategy='bon', n=n, temperature=temperature)
                
            elif strategy == "Self-Refinement":
                status_text.text("🔄 Refining solution iteratively...")
                progress_bar.progress(60)
                result = engine.solve(problem, strategy='self_refine', max_iterations=max_iterations, initial_temperature=temperature)
                
            elif strategy == "Compare All":
                status_text.text("⚖️ Comparing all strategies...")
                progress_bar.progress(70)
                strategies = ['cot', 'self_consistency', 'bon']
                results = engine.compare_strategies(problem, strategies=strategies)
                progress_bar.progress(100)
                status_text.text("✅ Comparison complete!")
                
                # Display comparison results
                st.header("📊 Comparison Results")
                
                cols = st.columns(len(strategies))
                for idx, (strategy_name, result) in enumerate(results.items()):
                    with cols[idx]:
                        st.markdown(f"### {strategy_name.upper()}")
                        if result.get('success'):
                            st.markdown(f"**Time:** {result['time_elapsed']:.2f}s")
                            if result.get('confidence'):
                                st.markdown(f"**Confidence:** {result['confidence']:.1f}%")
                            if result.get('score'):
                                st.markdown(f"**Score:** {result['score']:.2f}/10")
                            st.markdown(f"**Solution:**")
                            # Use markdown with result-box class for better contrast
                            solution_text = result['solution'][:500] + "..."
                            solution_escaped = html.escape(solution_text)
                            solution_html = solution_escaped.replace('\n', '<br>')
                            st.markdown(f'<div class="result-box">{solution_html}</div>', unsafe_allow_html=True)
                        else:
                            st.error(f"Error: {result.get('error', 'Unknown error')}")
                
                progress_bar.empty()
                status_text.empty()
                st.stop()
            
            progress_bar.progress(100)
            status_text.text("✅ Solution complete!")
            
            # Display results
            st.header("🎉 Solution")
            
            # Metrics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Time Elapsed", f"{result['time_elapsed']:.2f}s")
            
            if result.get('confidence'):
                with col2:
                    st.metric("Confidence", f"{result['confidence']:.1f}%")
            
            if result.get('score'):
                with col3:
                    st.metric("Score", f"{result['score']:.2f}/10")
            
            # Solution
            st.markdown("### 📝 Detailed Solution")
            # Replace newlines with <br> for proper HTML display and escape HTML
            solution_escaped = html.escape(result["solution"])
            solution_html = solution_escaped.replace('\n', '<br>')
            st.markdown(f'<div class="result-box">{solution_html}</div>', unsafe_allow_html=True)
            
            # Strategy info
            with st.expander("ℹ️ Strategy Information"):
                strategy_info = {
                    'cot': "Chain-of-Thought breaks down problems into intermediate steps, making reasoning explicit.",
                    'self_consistency': "Self-Consistency generates multiple reasoning paths and selects the most consistent answer.",
                    'tot': "Tree-of-Thoughts explores multiple reasoning branches systematically.",
                    'bon': "Best-of-N generates multiple solutions and selects the best one.",
                    'self_refine': "Self-Refinement iteratively critiques and improves its own solutions."
                }
                st.info(strategy_info.get(result['strategy'], "No additional information available."))
            
            progress_bar.empty()
            status_text.empty()
            
        except Exception as e:
            error_str = str(e).lower()
            error_message = str(e)
            
            # Check if it's a rate limit error
            is_rate_limit = (
                "429" in error_message or 
                "resource exhausted" in error_str or 
                "rate limit" in error_str or
                "quota" in error_str
            )
            
            if is_rate_limit:
                # Check if it's a daily quota limit
                daily_quota_indicators = ["per day", "daily quota", "daily limit", "free_tier_requests"]
                is_daily_quota = any(indicator in error_str for indicator in daily_quota_indicators)
                
                if is_daily_quota:
                    st.error("❌ **Daily Quota Limit Exceeded**")
                    st.warning("""
                    **You've exceeded your daily API quota (50 requests/day for free tier).**
                    
                    **Options:**
                    1. **Wait until tomorrow** - Quota resets daily
                    2. **Upgrade your API plan** - Get higher limits
                    3. **Use fewer API calls** - Try Chain-of-Thought (uses 1 call) instead of Self-Consistency (uses 5+ calls)
                    """)
                    st.info("💡 **Tip:** Use Chain-of-Thought strategy which makes only 1 API call per problem!")
                else:
                    # Extract retry time if available
                    import re
                    retry_match = re.search(r'retry in ([\d.]+)s', error_message, re.IGNORECASE)
                    retry_time = retry_match.group(1) if retry_match else None
                    
                    if retry_time:
                        st.error(f"⚠️ **Rate Limit Error (429)**")
                        st.warning(f"**Please wait {retry_time} seconds and try again.**")
                        st.info("""
                        **The system will automatically retry with exponential backoff.**
                        
                        **Tips to avoid rate limits:**
                        - Try using Chain-of-Thought (1 API call) instead of Self-Consistency (5+ calls)
                        - Reduce the number of paths/solutions for Self-Consistency or Best-of-N
                        - Wait a few minutes between requests
                        """)
                    else:
                        st.error(f"⚠️ **Rate Limit Error (429):** Resource exhausted")
                        st.warning("""
                        **Tips to avoid rate limits:**
                        - Wait a few minutes before trying again
                        - Try using Chain-of-Thought (1 API call) instead of Self-Consistency (5+ calls)
                        - Reduce the number of paths/solutions for Self-Consistency or Best-of-N
                        - Check your Google Cloud quota limits
                        """)
            else:
                st.error(f"❌ Error: {str(e)}")
            st.exception(e)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 2rem;'>
        <p>🧠 LLM Reasoning System | Built with Streamlit</p>
        <p>Check out the <a href='https://github.com/MahendraMedapati27'>GitHub repository</a> for more details</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()

