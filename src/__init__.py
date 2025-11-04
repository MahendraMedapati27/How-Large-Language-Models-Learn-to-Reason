"""
LLM Reasoning Package
=====================

This package provides implementations of various LLM reasoning strategies:
- Chain-of-Thought (CoT)
- Self-Consistency
- Tree-of-Thoughts (ToT)
- Best-of-N (BoN)
- Self-Refinement
"""

from .chain_of_thought import ChainOfThought
from .self_consistency import SelfConsistency
from .tree_of_thoughts import TreeOfThoughts
from .best_of_n import BestOfN
from .self_refinement import SelfRefinement
from .reasoning_engine import ReasoningEngine

__all__ = [
    'ChainOfThought',
    'SelfConsistency',
    'TreeOfThoughts',
    'BestOfN',
    'SelfRefinement',
    'ReasoningEngine'
]

__version__ = '1.0.0'

