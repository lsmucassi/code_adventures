"""
Path Simplifier Module

This module provides functionality to simplify Unix-style absolute paths
according to canonical path rules.
"""


def clean_component(component: str) -> str:
    """
    Clean a path component by removing trailing dots.
    
    Rules:
    - Remove ALL trailing dots from directory/file names
    - If component is all dots (like '...', '....'), normalize to '...'
    - Don't modify '.' or '..' as they have special meaning
    
    Args:
        component (str): The path component to clean
        
    Returns:
        str: The cleaned component
        
    Examples:
        >>> clean_component("directory.....")
        "directory"
        >>> clean_component(".......")
        "..."
        >>> clean_component("file.txt....")
        "file.txt"
    """
    if component in ('.', '..'):
        return component
    
    # If the component is all dots and longer than 2, normalize to ...
    if component.count('.') == len(component) and len(component) > 2:
        return '...'
    
    # Remove all trailing dots
    cleaned = component.rstrip('.')
    
    # If after removing trailing dots we get an empty string,
    # it means the component was all dots, which we already handled above
    if not cleaned:
        return '...'
    
    return cleaned


def simplify_path(path: str) -> str:
    """
    Simplify an absolute Unix-style path to its canonical form.
    
    Rules:
    - '.' represents current directory (ignored)
    - '..' represents parent directory (go up one level)
    - Multiple consecutive slashes are treated as single slash
    - Path must start with '/' and not end with '/' (unless root)
    - Trailing dots are removed from directory names (except . and ..)
    - Sequences like '...', '....' are valid but trailing dots are trimmed
    
    Args:
        path (str): The absolute path to simplify (must start with '/')
        
    Returns:
        str: The simplified canonical path
        
    Example:
        >>> simplify_path("/home/user/Documents/../Pictures")
        "/home/user/Pictures"
        
        >>> simplify_path("/home//foo/")
        "/home/foo"
        
        >>> simplify_path("/path/to/dir.......")
        "/path/to/dir"
    """
    if not path or path[0] != '/':
        raise ValueError("Path must be absolute (start with '/')")
    
    # Stack to keep track of valid directory components
    stack = []
    
    # Split the path by '/' and filter out empty strings (from consecutive slashes)
    components = [comp for comp in path.split('/') if comp]
    
    for component in components:
        if component == '.':
            # Current directory - ignore
            continue
        elif component == '..':
            # Parent directory - go up one level if possible
            if stack:
                stack.pop()
        else:
            # Clean the component by removing trailing dots
            # but preserve the component if it's all dots (and not . or ..)
            cleaned_component = clean_component(component)
            if cleaned_component:  # Only add non-empty components
                stack.append(cleaned_component)
    
    # Construct the simplified path
    if not stack:
        # If stack is empty, we're at root
        return '/'
    
    # Join all components with '/' and add leading '/'
    return '/' + '/'.join(stack)


def validate_path(path: str) -> bool:
    """
    Validate if a path is a valid Unix absolute path.
    
    Args:
        path (str): The path to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not path:
        return False
    
    if path[0] != '/':
        return False
    
    # Check for invalid characters (basic validation)
    # In real Unix systems, almost any character is allowed in filenames
    # but for this problem we'll assume basic validation
    return True


if __name__ == "__main__":
    # Simple test when run directly
    test_cases = [
        "/home/",
        "/home//foo/",
        "/home/user/Documents/../Pictures",
        "/../",
        "/.../a/../b/c/../d/./"
    ]
    
    print("Path Simplification Tests:")
    print("=" * 40)
    
    for test_path in test_cases:
        result = simplify_path(test_path)
        print(f"Input:  {test_path}")
        print(f"Output: {result}")
        print("-" * 40)