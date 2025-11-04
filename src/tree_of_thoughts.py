"""
Tree-of-Thoughts (ToT) Reasoning Implementation
================================================

This module implements Tree-of-Thoughts, a technique that explores multiple
reasoning branches like a game tree, allowing backtracking and systematic
search for the best solution.

Tree-of-Thoughts is especially useful for puzzles, planning, and games.
"""

import os
from typing import List, Tuple, Optional
import re
from dotenv import load_dotenv
import google.generativeai as genai
from .api_utils import safe_api_call

# Load environment variables
load_dotenv()

class TreeOfThoughts:
    """
    Tree-of-Thoughts reasoning implementation.
    
    Explores multiple reasoning branches and evaluates them to find the best path.
    """
    
    def __init__(self, model: str = "gemini-2.5-flash", api_key: Optional[str] = None):
        """
        Initialize Tree-of-Thoughts solver.
        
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
        self.thoughts_tree = {}
    
    def generate_thoughts(self, problem: str, parent_thought: str = "root", num_thoughts: int = 3, temperature: float = 0.9) -> List[str]:
        """
        Generate multiple possible next steps or approaches.
        
        Args:
            problem: The original problem
            parent_thought: Current context or previous thought
            num_thoughts: Number of distinct thoughts to generate
            temperature: Sampling temperature
        
        Returns:
            List of thought strings
        """
        if parent_thought == "root":
            prompt = f"""
Problem: {problem}

Generate {num_thoughts} distinct initial approaches to solve this problem.
Format each as:
1. [Approach]: [Brief description]
2. [Approach]: [Brief description]
...
"""
        else:
            prompt = f"""
Problem: {problem}

Current situation: {parent_thought}

Generate {num_thoughts} distinct next steps or approaches to continue solving this problem.
Format each as:
1. [Approach]: [Brief description]
2. [Approach]: [Brief description]
...
"""
        
        full_prompt = f"You are a strategic problem solver.\n\n{prompt}"
        
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=400,
        )
        
        # Use safe API call with retry logic
        content = safe_api_call(self.model, full_prompt, generation_config)
        
        # Parse the thoughts
        thoughts = []
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith('-') or line.startswith('•')):
                # Remove numbering/bullets
                thought = re.sub(r'^[\d\-\•\.\)]+\s*', '', line)
                if thought and len(thought) > 10:
                    thoughts.append(thought)
        
        return thoughts[:num_thoughts]
    
    def evaluate_thought(self, thought: str, problem: str) -> float:
        """
        Evaluate how promising a thought is (0-10 score).
        
        Args:
            thought: The thought/approach to evaluate
            problem: The original problem
        
        Returns:
            Score from 0-10
        """
        prompt = f"""You are an expert evaluator.

Problem: {problem}
Proposed approach: {thought}

Rate this approach from 0-10 based on:
- Likelihood to lead to solution (0-4 points)
- Logical soundness (0-3 points)
- Efficiency and clarity (0-3 points)

Return ONLY the number (0-10).
"""
        
        generation_config = genai.types.GenerationConfig(
            temperature=0.3,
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
            return 5.0  # Default mid-score
    
    def solve(self, problem: str, depth: int = 2, branching_factor: int = 3, temperature: float = 0.9) -> Tuple[str, List[str]]:
        """
        Solve problem using Tree of Thoughts.
        
        Args:
            problem: The problem to solve
            depth: How many levels deep to search
            branching_factor: How many branches per node
            temperature: Sampling temperature
        
        Returns:
            Tuple of (final solution, best path taken)
        """
        print(f"🌳 Starting Tree of Thoughts Search...\n")
        print(f"📋 Problem: {problem}\n")
        print(f"⚙️  Configuration: depth={depth}, branches={branching_factor}\n")
        
        best_path = []
        current_context = "root"
        best_score = 0
        
        # Tree search
        for level in range(depth):
            print(f"\n🔍 Level {level + 1}:")
            
            # Generate thoughts for current level
            thoughts = self.generate_thoughts(problem, current_context, branching_factor, temperature)
            
            if not thoughts:
                print("  ⚠️  No thoughts generated, stopping search")
                break
            
            # Evaluate each thought
            evaluated_thoughts = []
            for i, thought in enumerate(thoughts):
                score = self.evaluate_thought(thought, problem)
                evaluated_thoughts.append((thought, score))
                
                emoji = "🌟" if score > best_score else "  "
                preview = thought[:60] + "..." if len(thought) > 60 else thought
                print(f"  {emoji} Thought {i+1}: {preview} (Score: {score:.1f}/10)")
                
                if score > best_score:
                    best_score = score
            
            # Select best thought for this level
            best_thought, best_thought_score = max(evaluated_thoughts, key=lambda x: x[1])
            best_path.append(best_thought)
            current_context = best_thought
            
            print(f"\n  ✅ Selected: {best_thought[:60]}... (Score: {best_thought_score:.1f}/10)")
        
        if not best_path:
            return "No solution path found", []
        
        print(f"\n✅ Best reasoning path found (Score: {best_score:.1f}):")
        for i, step in enumerate(best_path, 1):
            print(f"  Step {i}: {step[:80]}...")
        
        # Generate final solution based on best path
        path_description = "\n".join([f"{i+1}. {step}" for i, step in enumerate(best_path, 1)])
        
        solution_prompt = f"""
Problem: {problem}

Follow this reasoning path:
{path_description}

Provide the complete final solution:
"""
        
        full_prompt = f"You are a helpful problem solver.\n\n{solution_prompt}"
        
        generation_config = genai.types.GenerationConfig(
            temperature=0.7,
            max_output_tokens=800,
        )
        
        # Use safe API call with retry logic
        final_solution = safe_api_call(self.model, full_prompt, generation_config)
        
        return final_solution, best_path


# Example usage
if __name__ == "__main__":
    print("=" * 60)
    print("🌳 Tree-of-Thoughts Reasoning Demo")
    print("=" * 60 + "\n")
    
    tot = TreeOfThoughts(model="gemini-2.5-flash")
    
    problem = """
    You need to cross a river with a wolf, a goat, and a cabbage.
    Your boat can only carry you and one other item at a time.
    If left alone, the wolf will eat the goat, and the goat will eat the cabbage.
    How do you get everything across safely?
    """
    
    solution, path = tot.solve(problem, depth=3, branching_factor=3)
    
    print("\n" + "=" * 60)
    print("🎉 FINAL SOLUTION")
    print("=" * 60)
    print(f"\n{solution}\n")
    
    print("=" * 60)
    print("🛤️  REASONING PATH TAKEN")
    print("=" * 60)
    for i, step in enumerate(path, 1):
        print(f"\nStep {i}: {step}")

