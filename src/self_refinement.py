"""
Self-Refinement Reasoning Implementation
=========================================

This module implements Self-Refinement, a technique where the model critiques
and improves its own answers through iterative cycles.

Self-Refinement involves the model reviewing its own response, identifying
mistakes or unclear reasoning, and rewriting or fixing its answer until
quality is satisfactory.
"""

import os
from typing import Optional, Tuple, List
from dotenv import load_dotenv
import google.generativeai as genai
from .api_utils import safe_api_call

# Load environment variables
load_dotenv()

class SelfRefinement:
    """
    Self-Refinement implementation.
    
    Iteratively critiques and improves its own solutions.
    """
    
    def __init__(self, model: str = "gemini-2.5-flash", api_key: Optional[str] = None):
        """
        Initialize Self-Refinement solver.
        
        Args:
            model: Gemini model to use (default: gemini-2.5-flash)
            api_key: Gemini API key (if not in .env file)
        """
        self.model_name = model
        api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found. Please set it in .env file or pass it as api_key parameter.")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(self.model_name)
    
    def generate_initial_solution(self, problem: str, temperature: float = 0.7) -> str:
        """
        Generate initial solution.
        
        Args:
            problem: The problem to solve
            temperature: Sampling temperature
        
        Returns:
            Initial solution
        """
        prompt = f"You are a helpful assistant.\n\nSolve this problem:\n{problem}"
        
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=800,
        )
        
        # Use safe API call with retry logic
        return safe_api_call(self.model, prompt, generation_config)
    
    def critique_solution(self, problem: str, solution: str, temperature: float = 0.5) -> str:
        """
        Generate critique of current solution.
        
        Args:
            problem: The original problem
            solution: Current solution to critique
            temperature: Sampling temperature
        
        Returns:
            Critique of the solution
        """
        prompt = f"""
Problem: {problem}

Current Solution:
{solution}

Provide a detailed critique. Identify:
1. What's correct and good about this solution
2. What's incorrect or unclear
3. What's missing or incomplete
4. Specific improvements needed
5. Is this solution satisfactory? (Yes/No/Needs Improvement)

Be thorough but concise.
"""
        
        full_prompt = f"You are a critical reviewer.\n\n{prompt}"
        
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=500,
        )
        
        # Use safe API call with retry logic
        return safe_api_call(self.model, full_prompt, generation_config)
    
    def refine_solution(self, problem: str, current_solution: str, critique: str, temperature: float = 0.7) -> str:
        """
        Refine solution based on critique.
        
        Args:
            problem: The original problem
            current_solution: Current solution to refine
            critique: The critique feedback
            temperature: Sampling temperature
        
        Returns:
            Refined solution
        """
        prompt = f"""
Problem: {problem}

Current Solution:
{current_solution}

Critique:
{critique}

Based on this critique, provide an improved solution.
Address all identified issues and incorporate the feedback.
"""
        
        full_prompt = f"You are a skilled problem solver.\n\n{prompt}"
        
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=800,
        )
        
        # Use safe API call with retry logic
        return safe_api_call(self.model, full_prompt, generation_config)
    
    def is_satisfactory(self, critique: str) -> bool:
        """
        Check if critique indicates solution is satisfactory.
        
        Args:
            critique: The critique text
        
        Returns:
            True if solution is satisfactory
        """
        critique_lower = critique.lower()
        
        # Check for positive indicators
        positive_indicators = [
            "satisfactory",
            "looks good",
            "correct",
            "complete",
            "well done",
            "no issues",
            "yes",
        ]
        
        # Check for negative indicators
        negative_indicators = [
            "needs improvement",
            "incorrect",
            "missing",
            "unclear",
            "no",
            "needs work",
        ]
        
        # Count indicators
        positive_count = sum(1 for indicator in positive_indicators if indicator in critique_lower)
        negative_count = sum(1 for indicator in negative_indicators if indicator in critique_lower)
        
        # Check if the last line contains "Yes" or "No"
        last_lines = critique_lower.split('\n')[-3:]
        for line in last_lines:
            if any(pos in line for pos in ["yes", "satisfactory", "correct"]):
                return True
            if any(neg in line for neg in ["no", "needs improvement"]):
                return False
        
        # Default to checking counts
        return positive_count > negative_count
    
    def solve(self, problem: str, max_iterations: int = 3, 
              initial_temperature: float = 0.7, critique_temperature: float = 0.5) -> Tuple[str, List[str], List[str]]:
        """
        Implement self-refinement loop.
        
        Args:
            problem: The problem to solve
            max_iterations: Maximum refinement cycles
            initial_temperature: Temperature for initial solution
            critique_temperature: Temperature for critique generation
        
        Returns:
            Tuple of (final solution, all versions, all critiques)
        """
        print("🔄 Starting Self-Refinement Process\n")
        print(f"📋 Problem: {problem}\n")
        
        # Step 1: Generate initial solution
        print("Step 1️⃣: Generating initial solution...")
        current_solution = self.generate_initial_solution(problem, initial_temperature)
        solutions = [current_solution]
        critiques = []
        
        print("✓ Initial solution generated\n")
        
        # Refinement loop
        for iteration in range(max_iterations):
            print(f"Step {iteration + 2}️⃣: Refinement iteration {iteration + 1}")
            
            # Critique current solution
            critique = self.critique_solution(problem, current_solution, critique_temperature)
            critiques.append(critique)
            print("  🔍 Critique completed")
            
            # Check if solution is good enough
            if self.is_satisfactory(critique):
                print("  ✅ Solution approved!\n")
                break
            
            # Refine based on critique
            refined_solution = self.refine_solution(problem, current_solution, critique, initial_temperature)
            solutions.append(refined_solution)
            current_solution = refined_solution
            print(f"  ✨ Solution refined (iteration {iteration + 1})\n")
        
        print("=" * 60)
        print("🎉 FINAL REFINED SOLUTION")
        print("=" * 60)
        print(f"\n{current_solution}\n")
        
        return current_solution, solutions, critiques


# Example usage
if __name__ == "__main__":
    print("=" * 60)
    print("🔄 Self-Refinement Reasoning Demo")
    print("=" * 60 + "\n")
    
    sr = SelfRefinement(model="gemini-2.5-flash")
    
    problem = """
    Design a Python class for a simple task management system that:
    1. Allows adding tasks with priority levels
    2. Can mark tasks as complete
    3. Can list tasks sorted by priority
    4. Include basic error handling
    """
    
    final_solution, all_solutions, all_critiques = sr.solve(problem, max_iterations=3)
    
    print("\n" + "=" * 60)
    print("📚 REFINEMENT HISTORY")
    print("=" * 60)
    
    for i, (solution, critique) in enumerate(zip(all_solutions, all_critiques + [""]), 1):
        print(f"\n--- Version {i} ---")
        print(f"Solution:\n{solution[:200]}...")
        if critique:
            print(f"\nCritique:\n{critique[:200]}...")

