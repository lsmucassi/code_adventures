# Path Simplifier

A Python console application that simplifies Unix-style absolute paths to their canonical form.

## Features

- Unix path simplification algorithm using stack-based approach
- Handles all standard Unix path rules (., .., multiple slashes, etc.)
- Command-line interface with multiple modes
- Comprehensive test suite
- Interactive mode for testing paths

## Installation

1. Clone or download this project
2. Install dependencies (if any):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

The application provides several commands for working with Unix paths:

### Available Commands

- `simplify <path>` - Simplify a Unix path
- `test` - Run test cases to verify the implementation
- `interactive` - Interactive mode for testing multiple paths
- `info` - Show detailed information about path simplification rules

### Command-line Options

- `--version` - Show version information
- `--verbose, -v` - Enable verbose output
- `--help, -h` - Show help message

### Examples

```bash
# Simplify a path
python main.py simplify "/home/user/Documents/../Pictures"
# Output: /home/user/Pictures

# Run all test cases
python main.py test

# Run only example test cases
python main.py test --examples-only

# Interactive mode
python main.py interactive

# Show path simplification rules and examples
python main.py info

# Enable verbose output
python main.py --verbose test
```

## Path Simplification Rules

The application follows these Unix path canonicalization rules:

1. **Current directory (`.`)** - Represents the current directory and is ignored
2. **Parent directory (`..`)** - Represents the parent directory (go up one level)
3. **Multiple slashes** - Consecutive slashes like `//` or `///` are treated as a single `/`
4. **Root directory** - The path must start with `/` and not end with `/` (unless it's the root `/`)
5. **Trailing dots** - Excessive trailing dots are removed from directory names
6. **Valid names** - Sequences like `...` are valid directory names (all-dot components are normalized)

### Example Transformations

| Input | Output | Explanation |
|-------|--------|--------------|
| `/home/` | `/home` | Remove trailing slash |
| `/home//foo/` | `/home/foo` | Collapse multiple slashes |
| `/home/user/Documents/../Pictures` | `/home/user/Pictures` | Navigate to parent directory |
| `/../` | `/` | Can't go above root |
| `/.../a/../b/c/../d/./` | `/.../b/d` | Complex navigation with valid `...` directory |
| `/directory.....` | `/directory` | Remove trailing dots from directory names |
| `/path/.......` | `/path/...` | All-dot components normalized to `...` |

## Development

The project structure:

- `path_simplifier.py` - Core path simplification algorithm
- `main.py` - Console application with multiple commands
- `test_path_simplifier.py` - Comprehensive test suite
- `requirements.txt` - Project dependencies

To extend this project:

1. Modify the `simplify_path()` function in `path_simplifier.py` for algorithm changes
2. Add new command handlers in `main.py`
3. Update test cases in `test_path_simplifier.py`

## Project Structure

```
.
├── main.py                    # Console application with multiple commands
├── path_simplifier.py         # Core path simplification algorithm
├── test_path_simplifier.py    # Comprehensive test suite
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── .gitignore                 # Git ignore rules
```

## Algorithm Details

The path simplification uses a **stack-based algorithm**:

1. Split the input path by `/` and filter out empty components
2. For each component:
   - If it's `.` (current directory): ignore it
   - If it's `..` (parent directory): pop from stack if possible
   - Otherwise: push the component onto the stack (valid directory name)
3. Join the stack components with `/` and add leading `/`
4. If stack is empty, return `/` (root directory)

This approach efficiently handles all the path canonicalization rules while maintaining O(n) time complexity.

## Testing

Run the comprehensive test suite:

```bash
# Run all tests with unittest
python test_path_simplifier.py

# Run integrated tests via main application
python main.py test

# Run only the original problem examples
python main.py test --examples-only
```

The test suite covers:
- All original problem examples
- Edge cases (root directory, multiple slashes, etc.)
- Parent directory navigation
- Current directory handling
- Multi-period directory names (`...`, `....`, etc.)
- Input validation