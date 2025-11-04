"""
Complete LLM Reasoning System
==============================

This module provides a comprehensive reasoning engine that combines multiple
reasoning strategies for optimal results.

It implements:
- Chain-of-Thought (CoT)
- Self-Consistency
- Tree-of-Thoughts (ToT)
- Best-of-N (BoN)
- Self-Refinement
"""

import os
from typing import List, Dict, Tuple, Optional, Callable
from dotenv import load_dotenv
from collections import Counter
import json
import time
import re

# Import individual strategy modules
# Try relative imports first (when used as package), fall back to absolute
try:
    from .chain_of_thought import ChainOfThought
    from .self_consistency import SelfConsistency
    from .tree_of_thoughts import TreeOfThoughts
    from .best_of_n import BestOfN
    from .self_refinement import SelfRefinement
except ImportError:
    # Fall back to absolute imports (when used directly)
    from chain_of_thought import ChainOfThought
    from self_consistency import SelfConsistency
    from tree_of_thoughts import TreeOfThoughts
    from best_of_n import BestOfN
    from self_refinement import SelfRefinement

# Load environment
load_dotenv()

class ReasoningEngine:
    """
    A comprehensive reasoning engine that implements multiple strategies.
    """
    
    def __init__(self, model: str = "gemini-2.5-flash", verbose: bool = True, api_key: Optional[str] = None):
        """
        Initialize the reasoning engine.
        
        Args:
            model: The Gemini model to use (default: gemini-2.5-flash)
            verbose: Whether to print detailed logs
            api_key: Gemini API key (if not in .env file)
        """
        self.model = model
        self.verbose = verbose
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        
        # Initialize strategy modules
        self.cot = ChainOfThought(model, self.api_key)
        self.sc = SelfConsistency(model, self.api_key)
        self.tot = TreeOfThoughts(model, self.api_key)
        self.bon = BestOfN(model, self.api_key)
        self.sr = SelfRefinement(model, self.api_key)
        
        # Strategy registry
        self.strategies = {
            'cot': self.chain_of_thought,
            'self_consistency': self.self_consistency,
            'tot': self.tree_of_thoughts,
            'bon': self.best_of_n,
            'self_refine': self.self_refinement
        }
    
    def log(self, message: str, emoji: str = "ℹ️"):
        """Print log message if verbose mode is enabled."""
        if self.verbose:
            print(f"{emoji} {message}")
    
    def chain_of_thought(self, problem: str, few_shot: bool = False, **kwargs) -> str:
        """
        Implement Chain-of-Thought reasoning.
        
        Args:
            problem: The problem to solve
            few_shot: Whether to use few-shot examples
            **kwargs: Additional arguments
        
        Returns:
            Solution with step-by-step reasoning
        """
        self.log("Applying Chain-of-Thought reasoning...", "🧠")
        method = "few_shot" if few_shot else "zero_shot"
        solution = self.cot.solve(problem, method=method, **kwargs)
        self.log("Chain-of-Thought complete ✓", "✅")
        return solution
    
    def self_consistency(self, problem: str, num_samples: int = 5, **kwargs) -> Tuple[str, float]:
        """
        Implement self-consistency with multiple reasoning paths.
        
        Args:
            problem: The problem to solve
            num_samples: Number of reasoning paths to generate
            **kwargs: Additional arguments
        
        Returns:
            Tuple of (solution, confidence score)
        """
        self.log(f"Generating {num_samples} reasoning paths...", "🔄")
        solution, confidence, _ = self.sc.solve(problem, num_paths=num_samples, **kwargs)
        self.log(f"Consistency achieved: {confidence:.1f}%", "✅")
        return solution, confidence
    
    def tree_of_thoughts(self, problem: str, depth: int = 2, branches: int = 3, **kwargs) -> str:
        """
        Implement Tree-of-Thoughts reasoning with search.
        
        Args:
            problem: The problem to solve
            depth: Search depth
            branches: Number of branches per node
            **kwargs: Additional arguments
        
        Returns:
            Best solution found through tree search
        """
        self.log("Starting Tree-of-Thoughts search...", "🌳")
        solution, _ = self.tot.solve(problem, depth=depth, branching_factor=branches, **kwargs)
        self.log("Tree-of-Thoughts search complete ✓", "✅")
        return solution
    
    def best_of_n(self, problem: str, n: int = 5, **kwargs) -> Tuple[str, float]:
        """
        Generate N solutions and pick the best one.
        
        Args:
            problem: The problem to solve
            n: Number of solutions to generate
            **kwargs: Additional arguments
        
        Returns:
            Tuple of (best solution, score)
        """
        self.log(f"Generating {n} candidate solutions...", "🎲")
        solution, score, _ = self.bon.solve(problem, n=n, **kwargs)
        self.log(f"Best solution selected (Score: {score:.2f}/10)", "🏆")
        return solution, score
    
    def self_refinement(self, problem: str, max_iterations: int = 3, **kwargs) -> str:
        """
        Implement iterative self-refinement.
        
        Args:
            problem: The problem to solve
            max_iterations: Maximum refinement cycles
            **kwargs: Additional arguments
        
        Returns:
            Final refined solution
        """
        self.log("Starting self-refinement process...", "🔄")
        solution, _, _ = self.sr.solve(problem, max_iterations=max_iterations, **kwargs)
        self.log("Self-refinement complete ✓", "✅")
        return solution
    
    def solve(self, problem: str, strategy: str = 'cot', **kwargs) -> Dict:
        """
        Solve a problem using specified strategy.
        
        Args:
            problem: The problem to solve
            strategy: Reasoning strategy to use ('cot', 'self_consistency', 'tot', 'bon', 'self_refine')
            **kwargs: Strategy-specific parameters
        
        Returns:
            Dictionary with solution and metadata
        """
        start_time = time.time()
        
        self.log(f"{'='*60}", "")
        self.log(f"Problem: {problem[:100]}...", "📋")
        self.log(f"Strategy: {strategy.upper()}", "🎯")
        self.log(f"{'='*60}", "")
        
        if strategy not in self.strategies:
            raise ValueError(f"Unknown strategy: {strategy}. Available: {list(self.strategies.keys())}")
        
        # Execute strategy
        try:
            result = self.strategies[strategy](problem, **kwargs)
        except Exception as e:
            self.log(f"Error: {str(e)}", "❌")
            raise
        
        elapsed = time.time() - start_time
        
        self.log(f"{'='*60}", "")
        self.log(f"Completed in {elapsed:.2f}s", "⏱️")
        self.log(f"{'='*60}\n", "")
        
        # Format result
        if isinstance(result, tuple):
            solution, metric = result
            return {
                'problem': problem,
                'strategy': strategy,
                'solution': solution,
                'confidence': metric if isinstance(metric, float) else None,
                'score': metric if isinstance(metric, float) and strategy == 'bon' else None,
                'time_elapsed': elapsed,
                'success': True
            }
        else:
            return {
                'problem': problem,
                'strategy': strategy,
                'solution': result,
                'confidence': None,
                'score': None,
                'time_elapsed': elapsed,
                'success': True
            }
    
    def compare_strategies(self, problem: str, strategies: List[str] = None, **kwargs) -> Dict:
        """
        Compare multiple strategies on the same problem.
        
        Args:
            problem: The problem to solve
            strategies: List of strategies to compare (default: all)
            **kwargs: Strategy-specific parameters
        
        Returns:
            Dictionary with results from all strategies
        """
        if strategies is None:
            strategies = list(self.strategies.keys())
        
        self.log(f"Comparing {len(strategies)} strategies...", "⚖️")
        
        results = {}
        
        for strategy in strategies:
            self.log(f"\nTesting {strategy.upper()}...", "🔄")
            try:
                result = self.solve(problem, strategy=strategy, **kwargs)
                results[strategy] = result
            except Exception as e:
                self.log(f"Strategy {strategy} failed: {str(e)}", "❌")
                results[strategy] = {
                    'problem': problem,
                    'strategy': strategy,
                    'solution': None,
                    'error': str(e),
                    'success': False
                }
        
        return results


# ===== USAGE EXAMPLES =====
def example_basic_usage():
    """Basic usage example."""
    print("\n" + "="*60)
    print("🚀 BASIC USAGE EXAMPLE")
    print("="*60 + "\n")
    
    engine = ReasoningEngine(model="gemini-2.5-flash", verbose=True)
    
    problem = """
    A bookstore has 120 books. On Monday, they sold 25% of their books.
    On Tuesday, they received a shipment of 40 new books.
    How many books do they have now?
    """
    
    result = engine.solve(problem, strategy='cot', few_shot=True)
    
    print("\n📝 FINAL SOLUTION:")
    print(result['solution'])

def example_self_consistency():
    """Self-consistency example."""
    print("\n" + "="*60)
    print("🎯 SELF-CONSISTENCY EXAMPLE")
    print("="*60 + "\n")
    
    engine = ReasoningEngine(verbose=True)
    
    problem = """
    In a classroom, there are 4 times as many girls as boys.
    If there are 35 students total, how many girls are there?
    """
    
    result = engine.solve(problem, strategy='self_consistency', num_samples=5)
    
    print("\n📝 FINAL SOLUTION:")
    print(result['solution'])
    print(f"\n🎯 Confidence: {result['confidence']:.1f}%")

def example_tree_of_thoughts():
    """Tree-of-Thoughts example."""
    print("\n" + "="*60)
    print("🌳 TREE-OF-THOUGHTS EXAMPLE")
    print("="*60 + "\n")
    
    engine = ReasoningEngine(verbose=True)
    
    problem = """
    Plan a 3-day budget trip to a beach destination.
    Budget: $500
    Priorities: accommodation, food, activities
    Provide a detailed plan.
    """
    
    result = engine.solve(problem, strategy='tot', depth=3, branches=3)
    
    print("\n📝 FINAL SOLUTION:")
    print(result['solution'])

def example_comparison():
    """Compare multiple strategies."""
    print("\n" + "="*60)
    print("⚖️  STRATEGY COMPARISON")
    print("="*60 + "\n")
    
    engine = ReasoningEngine(verbose=False)
    
    problem = """
    A farmer has 17 sheep. All but 9 die. How many sheep are left?
    """
    
    strategies = ['cot', 'self_consistency', 'bon']
    results = engine.compare_strategies(problem, strategies)
    
    print("\n" + "="*60)
    print("📊 RESULTS COMPARISON")
    print("="*60)
    
    for strategy, result in results.items():
        if result.get('success'):
            print(f"\n{result['strategy'].upper()}:")
            print(f"Solution: {result['solution'][:200]}...")
            print(f"Time: {result['time_elapsed']:.2f}s")
            if result.get('confidence'):
                print(f"Confidence: {result['confidence']:.1f}%")
            if result.get('score'):
                print(f"Score: {result['score']:.2f}/10")

# Run examples
if __name__ == "__main__":
    print("\n🎉 LLM REASONING ENGINE - DEMO\n")
    
    # Uncomment the example you want to run:
    
    example_basic_usage()
    # example_self_consistency()
    # example_tree_of_thoughts()
    # example_comparison()

