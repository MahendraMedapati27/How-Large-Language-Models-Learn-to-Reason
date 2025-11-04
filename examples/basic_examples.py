"""
Basic Examples for LLM Reasoning Strategies
============================================

This file contains basic examples for each reasoning strategy.
Run these examples to understand how each strategy works.
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from reasoning_engine import ReasoningEngine
from chain_of_thought import ChainOfThought
from self_consistency import SelfConsistency
from tree_of_thoughts import TreeOfThoughts
from best_of_n import BestOfN
from self_refinement import SelfRefinement

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

def example_chain_of_thought():
    """Example: Chain-of-Thought reasoning."""
    print("\n" + "="*60)
    print("🧠 Chain-of-Thought Example")
    print("="*60 + "\n")
    
    cot = ChainOfThought(model="gemini-2.5-flash")
    
    problem = "What is 234 + 567 + 891?"
    
    print(f"Problem: {problem}\n")
    print("Solution (Zero-Shot CoT):")
    print("-" * 60)
    
    solution = cot.zero_shot_cot(problem)
    print(solution)
    print()

def example_self_consistency():
    """Example: Self-Consistency reasoning."""
    print("\n" + "="*60)
    print("🔄 Self-Consistency Example")
    print("="*60 + "\n")
    
    sc = SelfConsistency(model="gemini-2.5-flash")
    
    problem = """
    In a classroom, there are 4 times as many girls as boys.
    If there are 35 students total, how many girls are there?
    """
    
    print(f"Problem: {problem.strip()}\n")
    
    solution, confidence, paths = sc.solve(problem, num_paths=3)
    
    print("\n" + "="*60)
    print("📝 FINAL SOLUTION")
    print("="*60)
    print(f"\n{solution}\n")
    print(f"🎯 Confidence: {confidence:.1f}%\n")

def example_tree_of_thoughts():
    """Example: Tree-of-Thoughts reasoning."""
    print("\n" + "="*60)
    print("🌳 Tree-of-Thoughts Example")
    print("="*60 + "\n")
    
    tot = TreeOfThoughts(model="gemini-2.5-flash")
    
    problem = """
    Plan a 3-day budget trip to a beach destination.
    Budget: $500
    Priorities: accommodation, food, activities
    Provide a detailed plan.
    """
    
    print(f"Problem: {problem.strip()}\n")
    
    solution, path = tot.solve(problem, depth=2, branches=3)
    
    print("\n" + "="*60)
    print("📝 FINAL SOLUTION")
    print("="*60)
    print(f"\n{solution}\n")

def example_best_of_n():
    """Example: Best-of-N search."""
    print("\n" + "="*60)
    print("🎲 Best-of-N Example")
    print("="*60 + "\n")
    
    bon = BestOfN(model="gemini-2.5-flash")
    
    problem = """
    Write a Python function that checks if a string is a valid palindrome,
    ignoring spaces and punctuation. Include docstring and example usage.
    """
    
    print(f"Problem: {problem.strip()}\n")
    
    best_solution, score, all_solutions = bon.solve(problem, n=3)
    
    print("\n" + "="*60)
    print("🏆 BEST SOLUTION")
    print("="*60)
    print(f"\nScore: {score:.2f}/10\n")
    print(best_solution)
    print()

def example_self_refinement():
    """Example: Self-Refinement."""
    print("\n" + "="*60)
    print("✨ Self-Refinement Example")
    print("="*60 + "\n")
    
    sr = SelfRefinement(model="gemini-2.5-flash")
    
    problem = """
    Design a Python class for a simple task management system that:
    1. Allows adding tasks with priority levels
    2. Can mark tasks as complete
    3. Can list tasks sorted by priority
    4. Include basic error handling
    """
    
    print(f"Problem: {problem.strip()}\n")
    
    final_solution, all_solutions, all_critiques = sr.solve(problem, max_iterations=2)
    
    print("\n" + "="*60)
    print("🎉 FINAL REFINED SOLUTION")
    print("="*60)
    print(f"\n{final_solution}\n")

def example_reasoning_engine():
    """Example: Using the ReasoningEngine class."""
    print("\n" + "="*60)
    print("🚀 ReasoningEngine Example")
    print("="*60 + "\n")
    
    engine = ReasoningEngine(model="gemini-2.5-flash", verbose=True)
    
    problem = """
    A bookstore has 120 books. On Monday, they sold 25% of their books.
    On Tuesday, they received a shipment of 40 new books.
    How many books do they have now?
    """
    
    print(f"Problem: {problem.strip()}\n")
    
    # Solve using Chain-of-Thought
    result = engine.solve(problem, strategy='cot', few_shot=True)
    
    print("\n" + "="*60)
    print("📝 SOLUTION")
    print("="*60)
    print(f"\n{result['solution']}\n")
    print(f"⏱️  Time: {result['time_elapsed']:.2f}s\n")

def example_strategy_comparison():
    """Example: Comparing multiple strategies."""
    print("\n" + "="*60)
    print("⚖️  Strategy Comparison Example")
    print("="*60 + "\n")
    
    engine = ReasoningEngine(model="gemini-2.5-flash", verbose=False)
    
    problem = """
    A farmer has 17 sheep. All but 9 die. How many sheep are left?
    """
    
    print(f"Problem: {problem.strip()}\n")
    
    strategies = ['cot', 'self_consistency']
    results = engine.compare_strategies(problem, strategies=strategies)
    
    print("\n" + "="*60)
    print("📊 COMPARISON RESULTS")
    print("="*60)
    
    for strategy, result in results.items():
        if result.get('success'):
            print(f"\n{strategy.upper()}:")
            print(f"  Time: {result['time_elapsed']:.2f}s")
            if result.get('confidence'):
                print(f"  Confidence: {result['confidence']:.1f}%")
            print(f"  Solution: {result['solution'][:150]}...")
        else:
            print(f"\n{strategy.upper()}: Error - {result.get('error', 'Unknown error')}")

if __name__ == "__main__":
    print("\n🎉 LLM REASONING SYSTEM - EXAMPLES\n")
    
    # Check if API key is set
    if not os.getenv('GEMINI_API_KEY'):
        print("⚠️  Warning: GEMINI_API_KEY not found in environment variables.")
        print("   Please set it in your .env file or export it as an environment variable.")
        print()
    
    # Run examples
    # Uncomment the examples you want to run:
    
    example_chain_of_thought()
    # example_self_consistency()
    # example_tree_of_thoughts()
    # example_best_of_n()
    # example_self_refinement()
    # example_reasoning_engine()
    # example_strategy_comparison()

