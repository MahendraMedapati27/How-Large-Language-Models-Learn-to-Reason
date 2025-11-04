# 📁 Project Structure

This document describes the project structure and file organization.

```
How-Large-Language-Models-Learn-to-Reason/
│
├── src/                          # Source code directory
│   ├── __init__.py              # Package initialization
│   ├── chain_of_thought.py     # Chain-of-Thought implementation
│   ├── self_consistency.py     # Self-Consistency implementation
│   ├── tree_of_thoughts.py    # Tree-of-Thoughts implementation
│   ├── best_of_n.py            # Best-of-N implementation
│   ├── self_refinement.py      # Self-Refinement implementation
│   └── reasoning_engine.py    # Main reasoning engine (combines all strategies)
│
├── examples/                     # Example scripts
│   └── basic_examples.py       # Basic usage examples for each strategy
│
├── images/                       # Image assets
│   └── 1_CEZSIxeYr6PCxsN6Gr38MQ.png  # Buy Me a Coffee image
│
├── streamlit_app.py             # Streamlit web interface
├── setup.py                      # Setup script
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment variables template
├── .gitignore                    # Git ignore file
├── LICENSE                       # MIT License
├── README.md                     # Main documentation (comprehensive)
├── QUICKSTART.md                 # Quick start guide
└── PROJECT_STRUCTURE.md          # This file

```

## File Descriptions

### Source Code (`src/`)

- **`__init__.py`**: Package initialization, exports all main classes
- **`chain_of_thought.py`**: Implements zero-shot and few-shot Chain-of-Thought prompting
- **`self_consistency.py`**: Implements self-consistency with multiple reasoning paths
- **`tree_of_thoughts.py`**: Implements tree-of-thoughts with search and evaluation
- **`best_of_n.py`**: Implements best-of-N search with evaluation
- **`self_refinement.py`**: Implements iterative self-refinement
- **`reasoning_engine.py`**: Main engine class that combines all strategies

### Examples (`examples/`)

- **`basic_examples.py`**: Contains example usage for each reasoning strategy

### Configuration Files

- **`requirements.txt`**: Python package dependencies
- **`.env.example`**: Template for environment variables (API keys)
- **`.gitignore`**: Files to ignore in git repository

### Documentation

- **`README.md`**: Comprehensive documentation with:
  - Project overview
  - Installation instructions
  - Detailed strategy documentation
  - API documentation
  - Examples
  - Best practices
  - Troubleshooting
  - Resources and links

- **`QUICKSTART.md`**: Quick start guide for rapid setup
- **`PROJECT_STRUCTURE.md`**: This file - project structure documentation

### Utilities

- **`setup.py`**: Automated setup script
- **`streamlit_app.py`**: Interactive web interface
- **`LICENSE`**: MIT License file

## Usage Flow

1. **Setup**: Run `python setup.py` or follow manual installation
2. **Configure**: Add API keys to `.env` file
3. **Run Examples**: `python examples/basic_examples.py`
4. **Use in Code**: Import from `src` directory
5. **Web Interface**: `streamlit run streamlit_app.py`

## Import Examples

```python
# Import individual strategy
from src.chain_of_thought import ChainOfThought

# Import main engine
from src.reasoning_engine import ReasoningEngine

# Import all strategies
from src import ChainOfThought, SelfConsistency, TreeOfThoughts, BestOfN, SelfRefinement, ReasoningEngine
```

