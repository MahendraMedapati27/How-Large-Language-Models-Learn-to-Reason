"""
Self-Consistency Reasoning Implementation
=========================================

This module implements Self-Consistency, a technique that generates multiple
reasoning paths and selects the most consistent answer through voting.

Self-Consistency improves reliability by exploring diverse reasoning approaches
and aggregating their results.
"""

import os
import time
from typing import List, Tuple, Optional
from collections import Counter
import re
from dotenv import load_dotenv
import google.generativeai as genai
from .api_utils import safe_api_call

# Load environment variables
load_dotenv()

class SelfConsistency:
    """
    Self-Consistency reasoning implementation.
    
    Generates multiple reasoning paths and votes for the most common answer.
    """
    
    def __init__(self, model: str = "gemini-2.5-flash", api_key: Optional[str] = None):
        """
        Initialize Self-Consistency solver.
        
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
    
    def generate_reasoning_path(self, problem: str, path_id: int, temperature: float = 0.8) -> str:
        """
        Generate a single reasoning path for the problem.
        
        Args:
            problem: The problem to solve
            path_id: Unique identifier for this path
            temperature: Sampling temperature (higher = more diverse)
        
        Returns:
            Reasoning path with solution
        """
        prompt = f"""You are a precise problem solver.

Solve this problem using a unique approach (Path {path_id}).
Show your step-by-step reasoning.

Problem: {problem}

Reasoning Path {path_id}:
"""
        
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=500,
        )
        
        # Use safe API call with retry logic
        return safe_api_call(self.model, prompt, generation_config)
    
    def generate_multiple_paths(self, problem: str, num_paths: int = 5, temperature: float = 0.8) -> List[str]:
        """
        Generate multiple unique reasoning paths.
        
        Args:
            problem: The problem to solve
            num_paths: Number of different approaches to try
            temperature: Sampling temperature
        
        Returns:
            List of reasoning paths
        """
        paths = []
        
        print(f"🧠 Generating {num_paths} reasoning paths...\n")
        
        for i in range(num_paths):
            path = self.generate_reasoning_path(problem, i + 1, temperature)
            paths.append(path)
            print(f"🔹 Path {i + 1} completed")
            
            # Add delay between API calls to avoid rate limits (except for last call)
            if i < num_paths - 1:
                time.sleep(2.0)  # 2 second delay between calls to reduce rate limit hits
        
        return paths
    
    def extract_answer(self, reasoning_text: str) -> Optional[str]:
        """
        Extract the final numerical answer from reasoning text.
        
        Args:
            reasoning_text: The reasoning path text
        
        Returns:
            Extracted answer or None
        """
        # Look for common answer patterns
        patterns = [
            r'(?:answer is|final answer|answer:)\s*([^\n\.]+)',
            r'(?:therefore|thus|so)[,\s]+(?:the answer is)?\s*([^\n\.]+)',
            r'=\s*([0-9]+(?:\.[0-9]+)?)',
            r'(\d+)\s*(?:apples?|books?|items?|students?|sheep|cows?|chickens?)',
        ]
        
        # Try each pattern
        for pattern in patterns:
            match = re.search(pattern, reasoning_text.lower())
            if match:
                answer = match.group(1).strip()
                # Clean up the answer
                answer = re.sub(r'[^\d\.]', '', answer) if answer.replace('.', '').isdigit() else answer
                if answer:
                    return answer
        
        # Fallback: return last short line
        lines = [l.strip() for l in reasoning_text.split('\n') if l.strip()]
        if lines and len(lines[-1]) < 100:
            return lines[-1]
        
        return None
    
    def solve(self, problem: str, num_paths: int = 5, temperature: float = 0.8) -> Tuple[str, float, List[str]]:
        """
        Solve problem using self-consistency method.
        
        Args:
            problem: Question to solve
            num_paths: Number of reasoning attempts
            temperature: Sampling temperature for diversity
        
        Returns:
            Tuple of (most consistent answer, confidence score, all paths)
        """
        print(f"🧠 Starting Self-Consistency with {num_paths} paths...\n")
        print(f"📋 Problem: {problem}\n")
        
        # Generate multiple paths
        paths = self.generate_multiple_paths(problem, num_paths, temperature)
        
        # Extract answers from each path
        answers = []
        answer_map = {}  # Map answer to paths
        
        print(f"\n📊 Extracting answers from paths...\n")
        
        for i, path in enumerate(paths):
            answer = self.extract_answer(path)
            if answer:
                answers.append(answer)
                if answer not in answer_map:
                    answer_map[answer] = []
                answer_map[answer].append(i + 1)
                print(f"Path {i + 1} answer: {answer}")
            else:
                print(f"Path {i + 1}: Could not extract answer")
        
        if not answers:
            return "Could not extract consistent answer", 0.0, paths
        
        # Vote for most common answer
        vote_counts = Counter(answers)
        most_common_answer, count = vote_counts.most_common(1)[0]
        confidence = (count / len(answers)) * 100
        
        print(f"\n✅ Final Answer: {most_common_answer}")
        print(f"📊 Confidence: {confidence:.1f}% ({count}/{len(answers)} paths agree)")
        print(f"🎯 Paths supporting this answer: {answer_map.get(most_common_answer, [])}")
        
        # Generate final explanation
        final_prompt = f"""You are a helpful tutor.

Problem: {problem}

Multiple reasoning paths were explored. The most consistent answer is: {most_common_answer}
({count} out of {len(answers)} paths agree)

Provide a clear, final explanation for this answer:
"""
        
        generation_config = genai.types.GenerationConfig(
            temperature=0.5,
            max_output_tokens=400,
        )
        
        # Use safe API call with retry logic
        final_explanation = safe_api_call(self.model, final_prompt, generation_config)
        
        return final_explanation, confidence, paths


# Example usage
if __name__ == "__main__":
    print("=" * 60)
    print("🔄 Self-Consistency Reasoning Demo")
    print("=" * 60 + "\n")
    
    sc = SelfConsistency(model="gemini-2.5-flash")
    
    problem = """
    A farmer has chickens and cows. Together they have 20 heads and 56 legs.
    How many chickens and how many cows does the farmer have?
    """
    
    answer, confidence, paths = sc.solve(problem, num_paths=5)
    
    print("\n" + "=" * 60)
    print("📝 FINAL SOLUTION")
    print("=" * 60)
    print(f"\n{answer}\n")
    print(f"🎯 Confidence: {confidence:.1f}%\n")
    
    print("\n" + "=" * 60)
    print("📚 ALL REASONING PATHS")
    print("=" * 60)
    for i, path in enumerate(paths, 1):
        print(f"\n--- Path {i} ---")
        print(path[:300] + "..." if len(path) > 300 else path)

