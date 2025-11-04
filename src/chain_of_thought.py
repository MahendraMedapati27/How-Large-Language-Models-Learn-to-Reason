"""
Chain-of-Thought (CoT) Reasoning Implementation
================================================

This module implements Chain-of-Thought prompting, the simplest and most effective
technique for improving LLM reasoning capabilities.

Chain-of-Thought prompting enables complex reasoning by encouraging models to
decompose problems into intermediate reasoning steps, making the thought process
explicit and verifiable.
"""

import os
from typing import Optional
from dotenv import load_dotenv
import google.generativeai as genai
from .model_helper import get_model
from .api_utils import safe_api_call

# Load environment variables
load_dotenv()

class ChainOfThought:
    """
    Chain-of-Thought reasoning implementation.
    
    Supports both zero-shot and few-shot CoT prompting strategies.
    """
    
    def __init__(self, model: str = "gemini-2.5-flash", api_key: Optional[str] = None):
        """
        Initialize Chain-of-Thought solver.
        
        Args:
            model: Gemini model to use (default: gemini-2.5-flash)
            api_key: Gemini API key (if not in .env file)
        """
        self.model_name = model
        api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found. Please set it in .env file or pass it as api_key parameter.")
        self.model = get_model(self.model_name, api_key)
    
    def zero_shot_cot(self, problem: str, temperature: float = 0.7) -> str:
        """
        Zero-Shot Chain-of-Thought: Just add "Let's think step by step."
        
        This is the simplest CoT technique - just append the magic phrase
        to any problem and the model will show its reasoning steps.
        
        Args:
            problem: The problem to solve
            temperature: Sampling temperature (0.0-1.0)
        
        Returns:
            Solution with step-by-step reasoning
        """
        prompt = f"You solve problems methodically with clear reasoning.\n\n{problem}\n\nLet's think step by step."
        
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=800,
        )
        
        # Use safe API call with retry logic
        return safe_api_call(self.model, prompt, generation_config)
    
    def few_shot_cot(self, problem: str, examples: Optional[list] = None, temperature: float = 0.7) -> str:
        """
        Few-Shot Chain-of-Thought: Show examples of step-by-step reasoning.
        
        This technique provides example solutions to guide the model's
        reasoning format. More powerful than zero-shot CoT.
        
        Args:
            problem: The problem to solve
            examples: List of example (question, answer) tuples
            temperature: Sampling temperature (0.0-1.0)
        
        Returns:
            Solution with step-by-step reasoning
        """
        # Default examples if none provided
        if examples is None:
            examples = [
                (
                    "Roger has 5 tennis balls. He buys 2 more cans of tennis balls. "
                    "Each can has 3 tennis balls. How many tennis balls does he have now?",
                    """Let's think step by step:
1. Roger starts with 5 tennis balls
2. He buys 2 cans with 3 balls each: 2 × 3 = 6 balls
3. Total: 5 + 6 = 11 tennis balls
Final answer: 11 tennis balls"""
                ),
                (
                    "The cafeteria had 23 apples. If they used 20 to make lunch and "
                    "bought 6 more, how many apples do they have?",
                    """Let's think step by step:
1. Start with 23 apples
2. Used 20 for lunch: 23 - 20 = 3 apples left
3. Bought 6 more: 3 + 6 = 9 apples
Final answer: 9 apples"""
                )
            ]
        
        # Build few-shot prompt
        prompt = "Solve problems step-by-step. Here are examples:\n\n"
        
        for i, (q, a) in enumerate(examples, 1):
            prompt += f"Q: {q}\nA: {a}\n\n"
        
        prompt += f"Q: {problem}\nA: Let's think step by step:"
        
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=1000,
        )
        
        # Use safe API call with retry logic
        return safe_api_call(self.model, prompt, generation_config)
    
    def solve(self, problem: str, method: str = "zero_shot", **kwargs) -> str:
        """
        Solve a problem using Chain-of-Thought reasoning.
        
        Args:
            problem: The problem to solve
            method: "zero_shot" or "few_shot"
            **kwargs: Additional arguments (temperature, examples, etc.)
        
        Returns:
            Solution with reasoning steps
        """
        if method == "zero_shot":
            return self.zero_shot_cot(problem, **kwargs)
        elif method == "few_shot":
            return self.few_shot_cot(problem, **kwargs)
        else:
            raise ValueError(f"Unknown method: {method}. Use 'zero_shot' or 'few_shot'")


# Example usage
if __name__ == "__main__":
    print("=" * 60)
    print("🧠 Chain-of-Thought Reasoning Demo")
    print("=" * 60 + "\n")
    
    cot = ChainOfThought(model="gemini-2.5-flash")
    
    # Example 1: Zero-Shot CoT
    print("📝 Example 1: Zero-Shot Chain-of-Thought")
    print("-" * 60)
    problem1 = "What is 234 + 567 + 891?"
    solution1 = cot.zero_shot_cot(problem1)
    print(f"Problem: {problem1}\n")
    print(f"Solution:\n{solution1}\n")
    
    # Example 2: Few-Shot CoT
    print("\n📝 Example 2: Few-Shot Chain-of-Thought")
    print("-" * 60)
    problem2 = "Sarah had 15 stickers. She gave 7 to her friend and bought 12 more. How many does she have?"
    solution2 = cot.few_shot_cot(problem2)
    print(f"Problem: {problem2}\n")
    print(f"Solution:\n{solution2}\n")
    
    print("=" * 60)

