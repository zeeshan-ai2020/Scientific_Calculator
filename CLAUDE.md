# CLAUDE.md - Python Type Hints Instructions

## Overview
This document contains instructions for consistently using Python type hints in all code. Type hints improve code readability, enable better IDE support, and help catch errors early.

## Requirements

### 1. Import Required Modules
Always import from `typing` module when using type hints:

```python
from typing import Any, Callable, Dict, List, Optional, Tuple, Union
```

### 2. Function Type Hints
All functions must have complete type hints:

```python
def function_name(param1: type, param2: type) -> return_type:
    """Function docstring."""
    pass
```

#### Examples:

```python
from typing import List, Optional, Union

def calculate_sum(numbers: List[int]) -> int:
    """Calculate sum of a list of integers."""
    return sum(numbers)

def find_item(items: List[str], target: str) -> Optional[str]:
    """Find item in list, return None if not found."""
    return target if target in items else None

def process_data(data: Union[str, int], multiplier: float = 1.0) -> Union[str, float]:
    """Process data with optional multiplier."""
    if isinstance(data, str):
        return data * int(multiplier)
    return data * multiplier
```

### 3. Variable Type Hints
Always declare variable types:

```python
# Basic types
name: str = "John"
age: int = 25
height: float = 5.9
is_student: bool = True

# Complex types
scores: List[int] = [85, 92, 78]
grades: Dict[str, float] = {"math": 95.0, "english": 88.5}
coordinates: Tuple[int, int] = (10, 20)

# Optional types
nickname: Optional[str] = None
```

### 4. Class Type Hints
All class methods and attributes must have type hints:

```python
from typing import List, Optional

class Student:
    def __init__(self, name: str, age: int, grades: Optional[List[float]] = None) -> None:
        self.name: str = name
        self.age: int = age
        self.grades: List[float] = grades or []

    def add_grade(self, grade: float) -> None:
        """Add a grade to the student's record."""
        self.grades.append(grade)

    def get_average(self) -> float:
        """Calculate and return the average grade."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)
```

### 5. Common Type Hint Patterns

#### Optional Values
```python
from typing import Optional

def get_user_name(user_id: int) -> Optional[str]:
    """Get username by ID, returns None if not found."""
    # Implementation
    pass
```

#### Union Types
```python
from typing import Union

def convert_value(value: Union[str, int]) -> int:
    """Convert string or int to int."""
    if isinstance(value, str):
        return int(value)
    return value
```

#### Generic Types
```python
from typing import List, Dict, Tuple

def process_items(items: List[Dict[str, Union[str, int]]]) -> Dict[str, List[Union[str, int]]]:
    """Process list of dictionaries."""
    # Implementation
    pass
```

#### Callable Types
```python
from typing import Callable, List

def apply_function(func: Callable[[int], int], numbers: List[int]) -> List[int]:
    """Apply function to each number in list."""
    return [func(num) for num in numbers]
```

### 6. Return Type Annotations

#### Single Return Type
```python
def get_name() -> str:
    return "Alice"

def get_age() -> int:
    return 30
```

#### Multiple Return Types (Union)
```python
from typing import Union

def divide(a: float, b: float) -> Union[float, str]:
    if b == 0:
        return "Error: Division by zero"
    return a / b
```

#### No Return (None)
```python
def print_message(message: str) -> None:
    print(message)
```

### 7. Advanced Type Hints

#### Type Aliases
```python
from typing import List, Dict, Tuple

# Define type aliases for complex types
GradeReport = Dict[str, List[int]]
Coordinate = Tuple[int, int]
DataProcessor = Callable[[List[int]], int]

def process_grades(report: GradeReport) -> None:
    pass

def get_location() -> Coordinate:
    return (10, 20)

def apply_processor(data: List[int], processor: DataProcessor) -> int:
    return processor(data)
```

#### Generic Type Variables
```python
from typing import TypeVar, List

T = TypeVar('T')

def first_item(items: List[T]) -> T:
    """Get first item from list of any type."""
    return items[0]
```

### 8. Best Practices

#### 1. Always Use Type Hints
- Every function must have type hints
- Every variable declaration should include type
- Class methods and attributes must be typed

#### 2. Be Specific
```python
# Good
def process_data(data: List[Dict[str, Union[str, int]]]) -> Dict[str, int]:
    pass

# Avoid
def process_data(data):  # Missing type hints
    pass
```

#### 3. Use Appropriate Types
```python
# Use Optional for nullable values
def get_user(user_id: int) -> Optional[Dict[str, str]]:
    pass

# Use Union for multiple possible types
def parse_input(value: Union[str, int, float]) -> Union[int, float]:
    pass

# Use List, Dict, Tuple for collections
def get_coordinates() -> List[Tuple[int, int]]:
    pass
```

#### 4. Handle Edge Cases
```python
from typing import Optional

def divide(a: float, b: float) -> Optional[float]:
    """Divide two numbers, return None if division by zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return None
```

### 9. IDE and Tool Integration

#### Enable Type Checking
- Use mypy for static type checking
- Configure IDE for type hint support
- Enable type checking in linters

#### IDE Configuration
```bash
# Install mypy
pip install mypy

# Run type checking
mypy your_file.py

# Configure in VS Code settings.json
{
    "python.linting.mypyEnabled": true,
    "python.linting.enabled": true
}
```

### 10. Examples of Complete Type-Hinted Code

#### Calculator with Type Hints
```python
from typing import Union, Optional, List, Tuple

class Calculator:
    def __init__(self) -> None:
        self.history: List[Tuple[str, Union[int, float]]] = []

    def add(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Add two numbers."""
        result = a + b
        self.history.append((f"{a} + {b}", result))
        return result

    def divide(self, a: Union[int, float], b: Union[int, float]) -> Optional[Union[int, float]]:
        """Divide two numbers, return None if division by zero."""
        if b == 0:
            return None
        result = a / b
        self.history.append((f"{a} / {b}", result))
        return result

    def get_history(self) -> List[Tuple[str, Union[int, float]]]:
        """Get calculation history."""
        return self.history.copy()

# Usage
calc = Calculator()
result: Optional[Union[int, float]] = calc.divide(10, 2)
if result is not None:
    print(f"Result: {result}")
```

#### Data Processing with Type Hints
```python
from typing import List, Dict, Optional, Callable, Any

def process_user_data(
    users: List[Dict[str, Any]],
    filter_func: Optional[Callable[[Dict[str, Any]], bool]] = None
) -> List[Dict[str, Any]]:
    """Process user data with optional filter function."""
    if filter_func:
        return [user for user in users if filter_func(user)]
    return users.copy()

def is_adult(user: Dict[str, Any]) -> bool:
    """Check if user is an adult."""
    return user.get('age', 0) >= 18

# Usage
users: List[Dict[str, Any]] = [
    {'name': 'Alice', 'age': 25},
    {'name': 'Bob', 'age': 17}
]

adult_users: List[Dict[str, Any]] = process_user_data(users, is_adult)
```

## Enforcement
- All new code must include type hints
- Existing code should be updated to include type hints when modified
- Use type checking tools (mypy, pylint) in CI/CD pipeline
- Code review should verify proper type hint usage

## Benefits
1. **Better IDE Support**: Auto-completion and error detection
2. **Documentation**: Self-documenting code
3. **Error Prevention**: Catch type-related bugs early
4. **Refactoring**: Safer code changes with better tooling support
5. **Team Communication**: Clear expectations about data types