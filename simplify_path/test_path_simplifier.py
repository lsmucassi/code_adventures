"""
Test suite for the path simplification module.

This module contains comprehensive tests for the simplify_path function,
covering all the examples and edge cases from the problem statement.
"""

import unittest
from path_simplifier import simplify_path, validate_path


class TestPathSimplifier(unittest.TestCase):
    """Test cases for path simplification functionality."""

    def test_example_cases(self):
        """Test all the provided example cases."""
        
        # Example 1: Remove trailing slash
        self.assertEqual(simplify_path("/home/"), "/home")
        
        # Example 2: Multiple consecutive slashes
        self.assertEqual(simplify_path("/home//foo/"), "/home/foo")
        
        # Example 3: Parent directory navigation
        self.assertEqual(simplify_path("/home/user/Documents/../Pictures"), "/home/user/Pictures")
        
        # Example 4: Going up from root
        self.assertEqual(simplify_path("/../"), "/")
        
        # Example 5: Complex case with valid "..." directory
        self.assertEqual(simplify_path("/.../a/../b/c/../d/./"), "/.../b/d")

    def test_root_directory(self):
        """Test root directory cases."""
        self.assertEqual(simplify_path("/"), "/")
        self.assertEqual(simplify_path("//"), "/")
        self.assertEqual(simplify_path("///"), "/")

    def test_current_directory_handling(self):
        """Test current directory (.) handling."""
        self.assertEqual(simplify_path("/./"), "/")
        self.assertEqual(simplify_path("/a/./b"), "/a/b")
        self.assertEqual(simplify_path("/a/./b/./c"), "/a/b/c")
        self.assertEqual(simplify_path("/."), "/")

    def test_parent_directory_handling(self):
        """Test parent directory (..) handling."""
        self.assertEqual(simplify_path("/.."), "/")
        self.assertEqual(simplify_path("/a/.."), "/")
        self.assertEqual(simplify_path("/a/../b"), "/b")
        self.assertEqual(simplify_path("/a/b/../.."), "/")
        self.assertEqual(simplify_path("/a/b/../../c"), "/c")

    def test_multiple_periods(self):
        """Test handling of multiple periods as valid directory names."""
        self.assertEqual(simplify_path("/..."), "/...")
        # Note: With trailing dot cleanup, excessive dots become normalized
        self.assertEqual(simplify_path("/...."), "/...")
        self.assertEqual(simplify_path("/....."), "/...")
        self.assertEqual(simplify_path("/a/.../b"), "/a/.../b")
        # All-dot components longer than .. get normalized to ...
        self.assertEqual(simplify_path("/a/..../b"), "/a/.../b")

    def test_trailing_dots(self):
        """Test handling of trailing dots in directory names."""
        # Trailing dots should be removed from regular directory names
        self.assertEqual(simplify_path("/directory....."), "/directory")
        self.assertEqual(simplify_path("/path/to/file.txt...."), "/path/to/file.txt")
        self.assertEqual(simplify_path("/home/user....../documents"), "/home/user/documents")
        
        # All-dot components should be normalized to ...
        self.assertEqual(simplify_path("/path/......."), "/path/...")
        self.assertEqual(simplify_path("/a/........../b"), "/a/.../b")
        
        # Mixed cases - ALL trailing dots are removed
        self.assertEqual(simplify_path("/dir.../subdir....."), "/dir/subdir")
        self.assertEqual(simplify_path("/test.file...../.../final...."), "/test.file/.../final")

    def test_consecutive_slashes(self):
        """Test handling of consecutive slashes."""
        self.assertEqual(simplify_path("//home"), "/home")
        self.assertEqual(simplify_path("///home"), "/home")
        self.assertEqual(simplify_path("/home///user"), "/home/user")
        self.assertEqual(simplify_path("/home//user//documents"), "/home/user/documents")

    def test_mixed_cases(self):
        """Test complex mixed cases."""
        self.assertEqual(simplify_path("/a/./b/../../c"), "/c")
        self.assertEqual(simplify_path("/a/../../b"), "/b")
        self.assertEqual(simplify_path("/../../../"), "/")
        self.assertEqual(simplify_path("/home/./foo/../bar"), "/home/bar")

    def test_valid_directory_names(self):
        """Test various valid directory names."""
        self.assertEqual(simplify_path("/home/user_name"), "/home/user_name")
        self.assertEqual(simplify_path("/123/456"), "/123/456")
        self.assertEqual(simplify_path("/a.txt/b.py"), "/a.txt/b.py")

    def test_edge_cases(self):
        """Test edge cases."""
        # Just root
        self.assertEqual(simplify_path("/"), "/")
        
        # Complex navigation that ends up at root
        self.assertEqual(simplify_path("/a/b/../.."), "/")
        
        # Long chain of parent directories
        self.assertEqual(simplify_path("/../../../../"), "/")
        
        # Mixed with valid multi-period names - trailing dots are removed
        self.assertEqual(simplify_path("/.../....//....././"), "/.../.../...")

    def test_invalid_paths(self):
        """Test validation of invalid paths."""
        with self.assertRaises(ValueError):
            simplify_path("")
        
        with self.assertRaises(ValueError):
            simplify_path("relative/path")
        
        with self.assertRaises(ValueError):
            simplify_path("../relative")

    def test_validate_path_function(self):
        """Test the path validation function."""
        self.assertTrue(validate_path("/"))
        self.assertTrue(validate_path("/home"))
        self.assertTrue(validate_path("/home/user"))
        
        self.assertFalse(validate_path(""))
        self.assertFalse(validate_path("relative"))
        self.assertFalse(validate_path("../relative"))


def run_manual_tests():
    """Run manual tests to see the output."""
    print("Manual Test Cases:")
    print("=" * 50)
    
    test_cases = [
        # Original examples
        ("/home/", "/home"),
        ("/home//foo/", "/home/foo"),
        ("/home/user/Documents/../Pictures", "/home/user/Pictures"),
        ("/../", "/"),
        ("/.../a/../b/c/../d/./", "/.../b/d"),
        
        # Additional test cases
        ("/", "/"),
        ("/a/./b/../../c", "/c"),
        ("///", "/"),
        ("/a/b/../..", "/"),
        ("/.../.../", "/.../..."),
    ]
    
    for input_path, expected in test_cases:
        result = simplify_path(input_path)
        status = "✓" if result == expected else "✗"
        print(f"{status} Input:    '{input_path}'")
        print(f"  Expected: '{expected}'")
        print(f"  Got:      '{result}'")
        print("-" * 50)


if __name__ == "__main__":
    print("Running comprehensive tests...")
    
    # Run manual tests first
    run_manual_tests()
    
    print("\nRunning unittest suite...")
    unittest.main(verbosity=2)