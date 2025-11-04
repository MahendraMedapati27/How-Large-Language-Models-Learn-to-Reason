# 🧠 How Large Language Models Learn to Reason: The Ultimate 2025 Guide

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Google Gemini](https://img.shields.io/badge/Google-Gemini--Pro-blue.svg)](https://ai.google.dev/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.31+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Master the Art of AI Reasoning - From Theory to Implementation**

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-Support%20This%20Project-orange?style=for-the-badge&logo=buymeacoffee)](https://buymeacoffee.com/mahendramedapati)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [What is LLM Reasoning?](#-what-is-llm-reasoning)
- [Features](#-features)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Reasoning Strategies](#-reasoning-strategies)
  - [1. Chain-of-Thought (CoT)](#1-chain-of-thought-cot)
  - [2. Self-Consistency](#2-self-consistency)
  - [3. Tree-of-Thoughts (ToT)](#3-tree-of-thoughts-tot)
  - [4. Best-of-N (BoN)](#4-best-of-n-bon)
  - [5. Self-Refinement](#5-self-refinement)
- [Complete Code Implementation](#-complete-code-implementation)
- [Streamlit Web Interface](#-streamlit-web-interface)
- [API Documentation](#-api-documentation)
- [Examples](#-examples)
- [Best Practices](#-best-practices)
- [Performance Comparison](#-performance-comparison)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [Resources](#-resources)
- [License](#-license)

---

## 🎯 Overview

This repository provides a comprehensive implementation of various Large Language Model (LLM) reasoning strategies. Whether you're an AI enthusiast, a developer, or someone curious about how AI "thinks," this guide will demystify the entire process with practical examples and working code you can try right away!

### Why This Project?

In 2025, reasoning has become a critical differentiator among AI models. Leading models like DeepSeek-R1, OpenAI's o1 series, and Google's Gemini Pro have pushed the boundaries with advanced reasoning capabilities, achieving performance comparable to human experts in complex problem-solving tasks.

**Key Statistics:**
- 🎯 **60% improvement** in complex problem-solving with reasoning models
- 📈 **6x accuracy boost** on challenging tasks using proper techniques
- 🔬 MIT research shows test-time training can lead to **sixfold improvements** in accuracy

---

## 🧠 What is LLM Reasoning?

Let me break this down with a simple analogy. Think about how you solve problems:

### Simple Question ❌ (Not Reasoning):
**"What's the capital of France?"** → You just recall: **"Paris!"**

### Complex Question ✅ (Requires Reasoning):
**"If a train travels 60 mph for 3 hours, how far does it go?"**

You need to:
1. Recall the formula: `distance = speed × time`
2. Multiply: `60 × 3`
3. Get the answer: **180 miles**

**Reasoning is the act of answering questions that require multiple mental steps in the right order.**

### Real-World Examples

#### Example 1: Math Problem
```
Question: "A store has 45 apples. They sell 12 in the morning 
and 8 in the afternoon. How many are left?"

Reasoning Steps:
1. Start with total: 45 apples
2. Subtract morning sales: 45 - 12 = 33
3. Subtract afternoon sales: 33 - 8 = 25
4. Final answer: 25 apples remaining
```

#### Example 2: Logic Puzzle
```
Question: "If all roses are flowers, and some flowers fade quickly, 
can we say all roses fade quickly?"

Reasoning Steps:
1. Identify the premise: All roses are flowers
2. Note the qualifier: SOME flowers fade quickly
3. Recognize the logical gap: "some" ≠ "all"
4. Conclusion: No, we cannot make that claim
```

---

## ✨ Features

This project implements **5 powerful reasoning strategies**:

1. **🧠 Chain-of-Thought (CoT)** - Decompose problems into intermediate steps
2. **🔄 Self-Consistency** - Generate multiple paths and vote for the best answer
3. **🌳 Tree-of-Thoughts (ToT)** - Explore multiple reasoning branches systematically
4. **🎲 Best-of-N (BoN)** - Generate N solutions and pick the best one
5. **✨ Self-Refinement** - Iteratively critique and improve solutions

### Additional Features

- 🎨 **Beautiful Streamlit Web Interface** - Interactive UI for all strategies
- 📚 **Comprehensive Examples** - Real-world examples for each strategy
- 🔧 **Easy Configuration** - Simple setup with environment variables
- 📊 **Performance Metrics** - Track confidence scores and solution quality
- 🧪 **Comparison Tools** - Compare multiple strategies side-by-side
- 📖 **Complete Documentation** - Detailed API docs and usage examples

---

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))
- pip package manager

### Step 1: Clone the Repository

```bash
git clone https://github.com/MahendraMedapati27/How-Large-Language-Models-Learn-to-Reason.git
cd How-Large-Language-Models-Learn-to-Reason
```

### Step 2: Create Virtual Environment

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

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env
```

Edit `.env` and add your API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
DEFAULT_MODEL=gemini-2.5-flash
DEFAULT_TEMPERATURE=0.7
```

### Step 5: Verify Installation

```bash
python -c "from src.reasoning_engine import ReasoningEngine; print('✅ Installation successful!')"
```

---

## 🎯 Quick Start

### Basic Usage

```python
from src.reasoning_engine import ReasoningEngine

# Initialize the engine
engine = ReasoningEngine(model="gemini-2.5-flash", verbose=True)

# Define your problem
problem = """
A bookstore has 120 books. On Monday, they sold 25% of their books.
On Tuesday, they received a shipment of 40 new books.
How many books do they have now?
"""

# Solve using Chain-of-Thought
result = engine.solve(problem, strategy='cot', few_shot=True)

# Print the solution
print(result['solution'])
```

### Using Individual Strategies

```python
from src.chain_of_thought import ChainOfThought

# Initialize CoT solver
cot = ChainOfThought(model="gemini-2.5-flash")

# Solve with zero-shot CoT
solution = cot.zero_shot_cot("What is 234 + 567 + 891?")
print(solution)
```

### Running the Streamlit App

```bash
streamlit run streamlit_app.py
```

Then open your browser to `http://localhost:8501`

---

## 🧠 Reasoning Strategies

### 1. Chain-of-Thought (CoT)

Chain-of-Thought prompting enables complex reasoning by encouraging models to decompose problems into intermediate reasoning steps, making the thought process explicit and verifiable.

#### Zero-Shot CoT (Easiest!)

Just add one magic phrase: **"Let's think step by step."**

```python
from src.chain_of_thought import ChainOfThought

cot = ChainOfThought(model="gemini-2.5-flash")

problem = "What is 234 + 567 + 891?"
solution = cot.zero_shot_cot(problem)
print(solution)
```

**Output:**
```
Let's solve this step by step:
Step 1: Add 234 + 567 = 801
Step 2: Add 801 + 891 = 1692
Therefore, the answer is 1692.
```

#### Few-Shot CoT (More Powerful!)

Show examples of step-by-step reasoning:

```python
solution = cot.few_shot_cot(
    problem="Sarah had 15 stickers. She gave 7 to her friend and bought 12 more. How many does she have?",
    examples=[
        (
            "Roger has 5 tennis balls. He buys 2 more cans with 3 balls each. How many does he have?",
            """Let's think step by step:
1. Roger starts with 5 tennis balls
2. He buys 2 cans with 3 balls each: 2 × 3 = 6 balls
3. Total: 5 + 6 = 11 tennis balls"""
        )
    ]
)
print(solution)
```

#### When to Use CoT

✅ **Use CoT for:**
- Simple to moderate complexity problems
- Math problems
- Step-by-step logical reasoning
- When you need interpretable solutions

❌ **Skip CoT for:**
- Very simple fact lookups
- Single-step problems
- When speed is critical

---

### 2. Self-Consistency

Self-Consistency generates multiple reasoning paths and selects the most consistent answer through voting. This improves reliability by exploring diverse reasoning approaches.

#### Implementation

```python
from src.self_consistency import SelfConsistency

sc = SelfConsistency(model="gemini-2.5-flash")

problem = """
A farmer has chickens and cows. Together they have 20 heads and 56 legs.
How many chickens and how many cows does the farmer have?
"""

solution, confidence, paths = sc.solve(problem, num_paths=5)
print(f"Solution: {solution}")
print(f"Confidence: {confidence:.1f}%")
```

**Output:**
```
🧠 Generating 5 reasoning paths...

🔹 Path 1 completed
🔹 Path 2 completed
🔹 Path 3 completed
🔹 Path 4 completed
🔹 Path 5 completed

Path 1 answer: 12 chickens, 8 cows
Path 2 answer: 12 chickens, 8 cows
Path 3 answer: 12 chickens, 8 cows
Path 4 answer: 12 chickens, 8 cows
Path 5 answer: 12 chickens, 8 cows

✅ Final Answer: 12 chickens, 8 cows
📊 Confidence: 100.0% (5/5 paths agree)
```

#### When to Use Self-Consistency

✅ **Use Self-Consistency for:**
- Problems where reliability is critical
- When you need confidence scores
- Complex problems with multiple valid approaches
- When accuracy is more important than speed

❌ **Skip Self-Consistency for:**
- Simple problems
- When API costs are a concern
- Real-time applications requiring low latency

---

### 3. Tree-of-Thoughts (ToT)

Tree-of-Thoughts enables the model to explore multiple reasoning branches, backtrack when needed, and systematically search for the best solution. Especially useful for puzzles, planning, and games.

#### Implementation

```python
from src.tree_of_thoughts import TreeOfThoughts

tot = TreeOfThoughts(model="gemini-2.5-flash")

problem = """
You need to cross a river with a wolf, a goat, and a cabbage.
Your boat can only carry you and one other item at a time.
If left alone, the wolf will eat the goat, and the goat will eat the cabbage.
How do you get everything across safely?
"""

solution, path = tot.solve(problem, depth=3, branching_factor=3)
print(f"Solution: {solution}")
print(f"\nReasoning Path:")
for i, step in enumerate(path, 1):
    print(f"  Step {i}: {step}")
```

**Output:**
```
🌳 Starting Tree of Thoughts Search...

🔍 Level 1:
  🌟 Thought 1: Take the goat first (Score: 9.0/10)
  Thought 2: Take the wolf first (Score: 5.0/10)
  Thought 3: Take the cabbage first (Score: 4.0/10)

🔍 Level 2:
  🌟 Thought 1: Return alone and take the wolf (Score: 8.5/10)
  ...

✅ Best reasoning path found (Score: 9.0/10):
  Step 1: Take the goat first
  Step 2: Return alone and take the wolf
  Step 3: Bring the goat back, take the cabbage
  Step 4: Return alone and take the goat
```

#### When to Use ToT

✅ **Use ToT for:**
- Puzzles and games
- Planning problems
- Problems requiring exploration
- When you need to see reasoning branches

❌ **Skip ToT for:**
- Simple problems
- When cost is a major concern
- Real-time applications

---

### 4. Best-of-N (BoN)

Best-of-N generates N solutions and selects the best one based on evaluation criteria. Useful when you need high-quality solutions and can afford multiple generation attempts.

#### Implementation

```python
from src.best_of_n import BestOfN

bon = BestOfN(model="gemini-2.5-flash")

problem = """
Write a Python function that checks if a string is a valid palindrome,
ignoring spaces and punctuation. Include docstring and example usage.
"""

best_solution, best_score, all_solutions = bon.solve(problem, n=5)
print(f"Best Solution (Score: {best_score:.2f}/10):")
print(best_solution)
```

**Output:**
```
🔄 Generating 5 candidate solutions...

✓ Solution 1/5 generated
✓ Solution 2/5 generated
✓ Solution 3/5 generated
✓ Solution 4/5 generated
✓ Solution 5/5 generated

📊 Evaluating solutions...

Solution 1 Score: 8.50/10
Solution 2 Score: 9.20/10
Solution 3 Score: 7.80/10
Solution 4 Score: 9.50/10
Solution 5 Score: 8.90/10

🏆 Best Solution (Score: 9.50/10):
def is_palindrome(s: str) -> bool:
    \"\"\"Check if a string is a valid palindrome...\"\"\"
    ...
```

#### Custom Reward Function

```python
def custom_reward(solution: str, problem: str) -> float:
    """Custom scoring function."""
    score = 0.0
    
    # Check for docstring
    if '"""' in solution or "'''" in solution:
        score += 2.0
    
    # Check for type hints
    if 'def' in solution and '->' in solution:
        score += 2.0
    
    # Check for example usage
    if 'example' in solution.lower() or 'usage' in solution.lower():
        score += 2.0
    
    # Check for comments
    score += min(4.0, solution.count('#') * 0.5)
    
    return min(10.0, score)

best_solution, score, _ = bon.solve(problem, n=5, reward_function=custom_reward)
```

#### When to Use BoN

✅ **Use BoN for:**
- Creative problems
- Code generation
- When quality matters more than speed
- When you need diverse solutions

❌ **Skip BoN for:**
- Simple problems
- When API costs are a concern
- Real-time applications

---

### 5. Self-Refinement

Self-Refinement involves the model reviewing its own response, identifying mistakes or unclear reasoning, and rewriting or fixing its answer through iterative cycles until quality is satisfactory.

#### Implementation

```python
from src.self_refinement import SelfRefinement

sr = SelfRefinement(model="gemini-2.5-flash")

problem = """
Design a Python class for a simple task management system that:
1. Allows adding tasks with priority levels
2. Can mark tasks as complete
3. Can list tasks sorted by priority
4. Include basic error handling
"""

final_solution, all_solutions, all_critiques = sr.solve(problem, max_iterations=3)
print(f"Final Solution:\n{final_solution}")
```

**Output:**
```
🔄 Starting Self-Refinement Process

Step 1️⃣: Generating initial solution...
✓ Initial solution generated

Step 2️⃣: Refinement iteration 1
  🔍 Critique completed
  ✨ Solution refined (iteration 1)

Step 3️⃣: Refinement iteration 2
  🔍 Critique completed
  ✅ Solution approved!

🎉 FINAL REFINED SOLUTION:
class TaskManager:
    \"\"\"Simple task management system.\"\"\"
    ...
```

#### When to Use Self-Refinement

✅ **Use Self-Refinement for:**
- Complex problems requiring iteration
- Code generation
- When quality is paramount
- When you need self-correcting solutions

❌ **Skip Self-Refinement for:**
- Simple problems
- When speed is critical
- When API costs are a concern

---

## 💻 Complete Code Implementation

### Using the ReasoningEngine Class

The `ReasoningEngine` class provides a unified interface for all reasoning strategies:

```python
from src.reasoning_engine import ReasoningEngine

# Initialize the engine
engine = ReasoningEngine(model="gemini-2.5-flash", verbose=True)

# Solve using different strategies
problem = "Your problem here"

# Chain-of-Thought
result = engine.solve(problem, strategy='cot', few_shot=True)

# Self-Consistency
result = engine.solve(problem, strategy='self_consistency', num_samples=5)

# Tree-of-Thoughts
result = engine.solve(problem, strategy='tot', depth=3, branches=3)

# Best-of-N
result = engine.solve(problem, strategy='bon', n=5)

# Self-Refinement
result = engine.solve(problem, strategy='self_refine', max_iterations=3)
```

### Comparing Strategies

```python
from src.reasoning_engine import ReasoningEngine

engine = ReasoningEngine(model="gemini-2.5-flash", verbose=False)

problem = """
A farmer has 17 sheep. All but 9 die. How many sheep are left?
"""

# Compare multiple strategies
strategies = ['cot', 'self_consistency', 'bon']
results = engine.compare_strategies(problem, strategies=strategies)

# Print comparison
for strategy, result in results.items():
    if result.get('success'):
        print(f"\n{strategy.upper()}:")
        print(f"Solution: {result['solution'][:200]}...")
        print(f"Time: {result['time_elapsed']:.2f}s")
        if result.get('confidence'):
            print(f"Confidence: {result['confidence']:.1f}%")
```

---

## 🎨 Streamlit Web Interface

This project includes a beautiful, interactive web interface built with Streamlit.

### Running the Streamlit App

```bash
streamlit run streamlit_app.py
```

### Features

- **🎯 Strategy Selection** - Choose from 5 reasoning strategies
- **⚙️ Parameter Configuration** - Adjust temperature, depth, branching factor, etc.
- **📝 Example Problems** - Pre-loaded examples for quick testing
- **📊 Results Visualization** - Beautiful display of solutions and metrics
- **⚖️ Strategy Comparison** - Compare multiple strategies side-by-side
- **📈 Performance Metrics** - Track confidence scores, solution quality, and execution time

### Screenshots

The Streamlit interface provides:
- Interactive sidebar for configuration
- Real-time problem solving
- Visual results display
- Strategy comparison tools

---

## 📚 API Documentation

### ReasoningEngine

#### `ReasoningEngine(model: str = "gemini-2.5-flash", verbose: bool = True, api_key: Optional[str] = None)`

Initialize the reasoning engine.

**Parameters:**
- `model` (str): Gemini model to use (default: "gemini-2.5-flash")
- `verbose` (bool): Whether to print detailed logs (default: True)
- `api_key` (Optional[str]): Gemini API key (if not in .env file)

**Example:**
```python
engine = ReasoningEngine(model="gemini-2.5-flash", verbose=True)
```

#### `solve(problem: str, strategy: str = 'cot', **kwargs) -> Dict`

Solve a problem using specified strategy.

**Parameters:**
- `problem` (str): The problem to solve
- `strategy` (str): Reasoning strategy ('cot', 'self_consistency', 'tot', 'bon', 'self_refine')
- `**kwargs`: Strategy-specific parameters

**Returns:**
- `Dict`: Dictionary with solution and metadata

**Example:**
```python
result = engine.solve(problem, strategy='cot', few_shot=True)
print(result['solution'])
print(f"Time: {result['time_elapsed']:.2f}s")
```

#### `compare_strategies(problem: str, strategies: List[str] = None, **kwargs) -> Dict`

Compare multiple strategies on the same problem.

**Parameters:**
- `problem` (str): The problem to solve
- `strategies` (List[str]): List of strategies to compare (default: all)
- `**kwargs`: Strategy-specific parameters

**Returns:**
- `Dict`: Dictionary with results from all strategies

**Example:**
```python
results = engine.compare_strategies(problem, strategies=['cot', 'self_consistency'])
```

### Individual Strategy Classes

Each strategy can also be used independently:

#### ChainOfThought

```python
from src.chain_of_thought import ChainOfThought

cot = ChainOfThought(model="gemini-2.5-flash")
solution = cot.zero_shot_cot(problem)
solution = cot.few_shot_cot(problem, examples=[...])
```

#### SelfConsistency

```python
from src.self_consistency import SelfConsistency

sc = SelfConsistency(model="gemini-2.5-flash")
solution, confidence, paths = sc.solve(problem, num_paths=5)
```

#### TreeOfThoughts

```python
from src.tree_of_thoughts import TreeOfThoughts

tot = TreeOfThoughts(model="gemini-2.5-flash")
solution, path = tot.solve(problem, depth=3, branches=3)
```

#### BestOfN

```python
from src.best_of_n import BestOfN

bon = BestOfN(model="gemini-2.5-flash")
best_solution, score, all_solutions = bon.solve(problem, n=5)
```

#### SelfRefinement

```python
from src.self_refinement import SelfRefinement

sr = SelfRefinement(model="gemini-2.5-flash")
final_solution, all_solutions, all_critiques = sr.solve(problem, max_iterations=3)
```

---

## 📖 Examples

### Example 1: Math Problem with CoT

```python
from src.chain_of_thought import ChainOfThought

cot = ChainOfThought(model="gemini-2.5-flash")

problem = """
A bookstore has 120 books. On Monday, they sold 25% of their books.
On Tuesday, they received a shipment of 40 new books.
How many books do they have now?
"""

solution = cot.few_shot_cot(problem)
print(solution)
```

### Example 2: Logic Puzzle with Self-Consistency

```python
from src.self_consistency import SelfConsistency

sc = SelfConsistency(model="gemini-2.5-flash")

problem = """
In a classroom, there are 4 times as many girls as boys.
If there are 35 students total, how many girls are there?
"""

solution, confidence, paths = sc.solve(problem, num_paths=5)
print(f"Solution: {solution}")
print(f"Confidence: {confidence:.1f}%")
```

### Example 3: Planning with Tree-of-Thoughts

```python
from src.tree_of_thoughts import TreeOfThoughts

tot = TreeOfThoughts(model="gemini-2.5-flash")

problem = """
Plan a 3-day budget trip to a beach destination.
Budget: $500
Priorities: accommodation, food, activities
Provide a detailed plan.
"""

solution, path = tot.solve(problem, depth=3, branches=3)
print(solution)
```

### Example 4: Code Generation with Best-of-N

```python
from src.best_of_n import BestOfN

bon = BestOfN(model="gemini-2.5-flash")

problem = """
Write a Python function that checks if a string is a valid palindrome,
ignoring spaces and punctuation. Include docstring and example usage.
"""

best_solution, score, all_solutions = bon.solve(problem, n=5)
print(f"Best Solution (Score: {score:.2f}/10):")
print(best_solution)
```

### Example 5: Task Management with Self-Refinement

```python
from src.self_refinement import SelfRefinement

sr = SelfRefinement(model="gemini-2.5-flash")

problem = """
Design a Python class for a simple task management system that:
1. Allows adding tasks with priority levels
2. Can mark tasks as complete
3. Can list tasks sorted by priority
4. Include basic error handling
"""

final_solution, all_solutions, all_critiques = sr.solve(problem, max_iterations=3)
print(f"Final Solution:\n{final_solution}")
```

---

## 🎯 Best Practices

### ✅ Do's

1. **Start Simple 🎯**
   - Begin with Chain-of-Thought before trying complex methods
   - Use few-shot examples when possible

2. **Match Strategy to Problem 🧩**
   - Simple math → CoT
   - Need reliability → Self-consistency
   - Complex planning → Tree-of-Thoughts
   - Creative solutions → Best-of-N

3. **Tune Your Parameters ⚙️**
   ```python
   # For diversity
   temperature = 0.8-0.9
   
   # For consistency
   temperature = 0.3-0.5
   
   # For creativity
   temperature = 0.9-1.0
   ```

4. **Use Proper Prompting 📝**
   - Be specific and clear
   - Provide context
   - Show examples when possible

5. **Monitor Costs 💰**
   - Track token usage
   - Cache results when appropriate
   - Use cheaper models for evaluation steps

### ❌ Don'ts

1. **Don't Overuse Reasoning 🚫**
   - Simple tasks don't need complex reasoning
   - Consider the cost-benefit

2. **Don't Ignore Error Handling ⚠️**
   ```python
   try:
       result = engine.solve(problem)
   except Exception as e:
       print(f"Error: {e}")
       # Fallback to simpler method
   ```

3. **Don't Skip Testing 🧪**
   - Test on sample problems first
   - Validate results
   - Compare strategies

4. **Don't Forget Rate Limits ⏱️**
   - Add delays between API calls
   - Implement exponential backoff
   - Use async when possible

---

## 📊 Performance Comparison

| Strategy | Best For | Speed | Cost | Accuracy | Reliability |
|----------|----------|-------|------|----------|-------------|
| **CoT** | Simple problems | ⚡⚡⚡ | 💰 | ⭐⭐⭐ | ⭐⭐⭐ |
| **Self-Consistency** | Reliability | ⚡⚡ | 💰💰 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **ToT** | Complex puzzles | ⚡ | 💰💰💰 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **BoN** | Creative tasks | ⚡⚡ | 💰💰 | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Self-Refinement** | Quality | ⚡ | 💰💰💰 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

### When to Use Each Strategy

**Use Chain-of-Thought when:**
- Problem is simple to moderate complexity
- You need interpretable solutions
- Speed is important

**Use Self-Consistency when:**
- Reliability is critical
- You need confidence scores
- Accuracy matters more than speed

**Use Tree-of-Thoughts when:**
- Problem requires exploration
- You're solving puzzles or games
- You need to see reasoning branches

**Use Best-of-N when:**
- You need creative solutions
- Quality matters more than speed
- You want diverse approaches

**Use Self-Refinement when:**
- Quality is paramount
- Problem is complex
- You need self-correcting solutions

---

## 🔧 Troubleshooting

### Common Issues

#### 1. API Key Not Found

**Error:** `API key not found`

**Solution:**
```bash
# Make sure you have a .env file with your API key
echo "OPENAI_API_KEY=your_key_here" > .env
```

#### 2. Import Errors

**Error:** `ModuleNotFoundError`

**Solution:**
```bash
# Make sure you're in the project directory
cd How-Large-Language-Models-Learn-to-Reason

# Install dependencies
pip install -r requirements.txt

# Check if src directory exists
ls src/
```

#### 3. Rate Limit Errors

**Error:** `Rate limit exceeded`

**Solution:**
- Add delays between API calls
- Use exponential backoff
- Reduce the number of parallel requests

#### 4. Memory Issues

**Error:** `Out of memory`

**Solution:**
- Reduce `num_paths` or `n` parameters
- Use smaller models (gpt-3.5-turbo instead of gpt-4)
- Process problems sequentially

#### 5. Invalid Strategy

**Error:** `Unknown strategy: xyz`

**Solution:**
- Use one of: 'cot', 'self_consistency', 'tot', 'bon', 'self_refine'
- Check spelling and case sensitivity

### Getting Help

If you encounter issues:
1. Check the [Issues](https://github.com/MahendraMedapati27/How-Large-Language-Models-Learn-to-Reason/issues) page
2. Review the examples in this README
3. Check the API documentation
4. Open a new issue with details about your problem

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Contribution Guidelines

- Follow PEP 8 style guidelines
- Add docstrings to new functions
- Include examples in your PR
- Update the README if needed

---

## 📚 Resources

### Official Documentation

- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [Gemini API Guide](https://ai.google.dev/tutorials/python_quickstart)
- [Prompt Engineering Guide](https://ai.google.dev/docs/prompt_intro)

### Research Papers

1. **Chain-of-Thought Prompting**
   - Wei et al., 2022: "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"
   - [Paper Link](https://arxiv.org/abs/2201.11903)

2. **Self-Consistency**
   - Wang et al., 2022: "Self-Consistency Improves Chain of Thought Reasoning"
   - [Paper Link](https://arxiv.org/abs/2203.11171)

3. **Tree-of-Thoughts**
   - Yao et al., 2023: "Tree of Thoughts: Deliberate Problem Solving with Large Language Models"
   - [Paper Link](https://arxiv.org/abs/2305.10601)

4. **Graph-of-Thoughts**
   - Besta et al., 2023: "Graph of Thoughts: Solving Elaborate Problems with Large Language Models"
   - [Paper Link](https://arxiv.org/abs/2308.09687)

5. **Self-Refine**
   - Madaan et al., 2023: "Self-Refine: Iterative Refinement with Self-Feedback"
   - [Paper Link](https://arxiv.org/abs/2303.17651)

6. **Anthropic's Interpretability Research**
   - [Towards Monosemanticity](https://transformer-circuits.pub/2023/monosemantic-features/index.html)
   - [Mapping the Mind of a Large Language Model](https://www.anthropic.com/research/mapping-mind-language-model)

### Code Repositories

- [OpenAI Cookbook](https://github.com/openai/openai-cookbook)
- [LangChain Templates](https://github.com/langchain-ai/langchain/tree/master/templates)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🎓 Key Takeaways

### ✅ Reasoning ≠ Memorization

- LLMs use internal features and pathways
- They can follow logical chains
- But they also use shortcuts from training

### ✅ Multiple Strategies Available

- **Chain-of-Thought**: Simple and effective
- **Self-Consistency**: More reliable
- **Tree-of-Thoughts**: Best for complex problems
- **Best-of-N**: Great for creative tasks
- **Self-Refinement**: Best for quality

### ✅ Trade-offs Matter

- More reasoning = higher costs
- More reasoning = slower responses
- Balance accuracy with efficiency

### ✅ Implementation is Key

- Start with simple examples
- Test thoroughly
- Monitor performance
- Iterate and improve

---

## 🚀 Want to Master More AI?

**Subscribe to my YouTube channel** for in-depth tutorials, hands-on coding sessions, and the latest AI insights! 📺✨

**👆 Hit that subscribe button and ring the notification bell to never miss cutting-edge content!**

---

## 🔗 Let's Connect & Collaborate!

I'm passionate about sharing knowledge and building amazing AI solutions. Let's connect:

### 📱 Social Media & Professional Links

| Platform | Link | Description |
|----------|------|-------------|
| 🐙 **GitHub** | [@MahendraMedapati27](https://github.com/MahendraMedapati27) | Check out my latest projects and code repositories |
| 💼 **LinkedIn** | [Mahendra Medapati](https://www.linkedin.com/in/mahendra-medapati-429239289/) | Connect for professional discussions and industry insights |
| 🐦 **X (Twitter)** | [@MahendraM27](https://x.com/MahendraM27) | Follow for updates, thoughts, and discussions on AI |
| 📧 **Email** | [mahendramedapati.r469@gmail.com](mailto:mahendramedapati.r469@gmail.com) | Reach out directly for inquiries or collaboration |

### ☕ Support This Project

If you find this project helpful, consider **buying me a coffee** to support continued development! ☕✨

<div align="center">

<a href="https://buymeacoffee.com/mahendramedapati" target="_blank">
  <img src="images/1_CEZSIxeYr6PCxsN6Gr38MQ.png" alt="Buy Me A Coffee" width="300">
</a>

<br>

<a href="https://buymeacoffee.com/mahendramedapati" target="_blank">
  <strong>☕ Buy Me a Coffee</strong>
</a>

</div>

---

<div align="center">

**Made with ❤️ by [Mahendra Medapati](https://github.com/MahendraMedapati27)**

**⭐ If you find this project helpful, please give it a star!**

</div>

