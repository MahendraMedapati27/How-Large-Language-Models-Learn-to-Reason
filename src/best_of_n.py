"""
Best-of-N (BoN) Search Implementation
======================================

This module implements Best-of-N search, a technique that generates N candidate
solutions and selects the best one based on evaluation criteria.

Best-of-N is useful when you need high-quality solutions and can afford
multiple generation attempts.
"""

import os
import time
from typing import List, Tuple, Optional, Callable
import re
from dotenv import load_dotenv
import google.generativeai as genai
from .api_utils import safe_api_call

# Load environment variables
load_dotenv()

class BestOfN:
    """
    Best-of-N search implementation.
    
    Generates multiple solutions and selects the best one.
    """
    
    def __init__(self, model: str = "gemini-2.5-flash", api_key: Optional[str] = None):
        """
        Initialize Best-of-N solver.
        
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
    
    def generate_solution(self, problem: str, solution_id: int, temperature: float = 0.9) -> str:
        """
        Generate a single candidate solution.
        
        Args:
            problem: The problem to solve
            solution_id: Unique identifier for this solution
            temperature: Sampling temperature (higher = more diverse)
        
        Returns:
            Candidate solution
        """
        prompt = f"""You are a skilled problem solver.

Solve this problem (Solution attempt {solution_id}).
Provide a complete, clear solution.

Problem: {problem}

Solution:
"""
        
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=600,
        )
        
        # Use safe API call with retry logic
        return safe_api_call(self.model, prompt, generation_config)
    
    def default_reward(self, solution: str, problem: str) -> float:
        """
        Default scoring function using LLM evaluation.
        
        Args:
            solution: The solution to evaluate
            problem: The original problem
        
        Returns:
            Score from 0-10
        """
        prompt = f"""You are an expert evaluator.

Problem: {problem}

Proposed Solution: {solution}

Rate this solution 0-10 based on:
- Correctness (0-4 points): Is the solution correct?
- Clarity (0-3 points): Is the solution clear and well-explained?
- Completeness (0-3 points): Does it fully address the problem?

Return ONLY the number (0-10).
"""
        
        # Use same model for evaluation (Gemini doesn't have cheaper models)
        generation_config = genai.types.GenerationConfig(
            temperature=0.2,
            max_output_tokens=10,
        )
        
        # Use safe API call with retry logic
        score_text = safe_api_call(self.model, prompt, generation_config)
        
        try:
            # Extract first number found
            numbers = re.findall(r'\d+\.?\d*', score_text)
            score = float(numbers[0]) if numbers else 5.0
            # Clamp to 0-10
            return max(0.0, min(10.0, score))
        except:
            return 5.0
    
    def solve(self, problem: str, n: int = 5, temperature: float = 0.9, 
              reward_function: Optional[Callable[[str, str], float]] = None) -> Tuple[str, float, List[Tuple[str, float]]]:
        """
        Generate N solutions and select the best one.
        
        Args:
            problem: Question to solve
            n: Number of solutions to generate
            temperature: Sampling temperature for diversity
            reward_function: Optional custom scoring function (solution, problem) -> score
        
        Returns:
            Tuple of (best solution, best score, all solutions with scores)
        """
        print(f"🔄 Generating {n} candidate solutions...\n")
        print(f"📋 Problem: {problem}\n")
        
        solutions = []
        
        # Generate N solutions
        for i in range(n):
            solution = self.generate_solution(problem, i + 1, temperature)
            solutions.append(solution)
            print(f"✓ Solution {i + 1}/{n} generated")
            
            # Add delay between API calls to avoid rate limits (except for last call)
            if i < n - 1:
                time.sleep(2.0)  # 2 second delay between calls to reduce rate limit hits
        
        # Evaluate each solution
        print(f"\n📊 Evaluating solutions...\n")
        
        scored_solutions = []
        reward_func = reward_function or self.default_reward
        
        for i, solution in enumerate(solutions):
            score = reward_func(solution, problem)
            scored_solutions.append((solution, score))
            print(f"Solution {i + 1} Score: {score:.2f}/10")
        
        # Pick best
        best_solution, best_score = max(scored_solutions, key=lambda x: x[1])
        
        print(f"\n🏆 Best Solution (Score: {best_score:.2f}/10):")
        print("-" * 60)
        print(best_solution)
        print("-" * 60)
        
        return best_solution, best_score, scored_solutions


# Example usage
if __name__ == "__main__":
    print("=" * 60)
    print("🎲 Best-of-N Search Demo")
    print("=" * 60 + "\n")
    
    bon = BestOfN(model="gemini-2.5-flash")
    
    problem = """
    Write a Python function that checks if a string is a valid palindrome,
    ignoring spaces and punctuation. Include docstring and example usage.
    """
    
    best_solution, best_score, all_solutions = bon.solve(problem, n=5)
    
    print("\n" + "=" * 60)
    print("📊 ALL SOLUTIONS RANKED")
    print("=" * 60)
    
    # Sort by score
    sorted_solutions = sorted(all_solutions, key=lambda x: x[1], reverse=True)
    
    for i, (solution, score) in enumerate(sorted_solutions, 1):
        print(f"\n--- Rank {i} (Score: {score:.2f}/10) ---")
        print(solution[:200] + "..." if len(solution) > 200 else solution)

