# Coding Standards for Daily Enthusiasts Webapp

## Python Standards

### 1. File Size Limit
- **Maximum 500 lines per file**
- When a file exceeds 500 lines, refactor by:
  - Extracting related functions into separate modules
  - Creating logical component groupings
  - Moving constants and configuration to dedicated files

### 2. Single Responsibility Principle
- **Each function should serve ONE functionality**
- Function names should clearly describe their single purpose
- If a function does multiple things, split it into separate functions
- Examples:
  - ✅ Good: `load_article(slug)` - loads one article
  - ❌ Bad: `load_and_format_article(slug)` - does two things

### 3. PEP 8 Compliance
- Follow [PEP 8](https://peps.python.org/pep-0008/) style guide strictly
- Key points:
  - **Indentation**: 4 spaces (no tabs)
  - **Line length**: Maximum 79 characters for code, 72 for docstrings
  - **Blank lines**: 2 blank lines around top-level functions/classes, 1 between methods
  - **Imports**:
    - Standard library first
    - Third-party libraries second
    - Local imports last
    - Each group separated by blank line
  - **Naming conventions**:
    - `snake_case` for functions and variables
    - `PascalCase` for classes
    - `UPPER_CASE` for constants
  - **Whitespace**:
    - No trailing whitespace
    - One space around operators
    - No space before colons, one space after
  - **Docstrings**: Use `"""triple quotes"""` for all functions, classes, and modules
  - **Type hints**: Use type hints for function parameters and returns

## Reflex-Specific Standards

### 4. Component Structure
- Components should be pure functions returning `rx.Component`
- Component functions should start with lowercase (following PEP 8)
- Keep component logic minimal - extract complex logic to separate functions

### 5. State Management
- State classes should be focused and minimal
- Avoid putting too much logic in state classes
- Extract data processing to separate utility functions

## Code Organization

### Module Structure
When files grow large, organize by:

```
dailyenthusiasts/
├── __init__.py          # App setup and routes only
├── components/          # UI components
│   ├── hero.py
│   ├── articles.py
│   └── contact.py
├── state/               # State management
│   └── article_state.py
├── utils/               # Utility functions
│   └── seo.py
├── articles.py          # Article repository
└── site.py              # Site configuration
```

## Examples

### Good Example (Single Responsibility)
```python
def format_article_date(date_obj: date) -> str:
    """Format article date for display."""
    return date_obj.strftime("%B %d, %Y")


def calculate_read_time(content: str) -> int:
    """Calculate reading time in minutes."""
    word_count = len(content.split())
    return max(1, word_count // 200)
```

### Bad Example (Multiple Responsibilities)
```python
def process_article(article):
    """Process article - does too much!"""
    # Formats date
    formatted_date = article.date.strftime("%B %d, %Y")
    # Calculates read time
    read_time = len(article.content.split()) // 200
    # Generates HTML
    html = markdown.markdown(article.content)
    # Builds metadata
    return {"date": formatted_date, "time": read_time, "html": html}
```

## Enforcement

- Run `black` for auto-formatting: `black dailyenthusiasts/`
- Run `flake8` for linting: `flake8 dailyenthusiasts/ --max-line-length=79`
- Run `mypy` for type checking: `mypy dailyenthusiasts/`

## Pre-commit Checklist

Before committing code:
- [ ] File is under 500 lines
- [ ] Each function has one clear purpose
- [ ] Code follows PEP 8 (run `black` and `flake8`)
- [ ] All functions have docstrings
- [ ] Type hints are present
- [ ] No unused imports or variables
- [ ] No trailing whitespace
