#!/usr/bin/env python3
"""
Path Simplifier Console Application
A console application for simplifying Unix-style absolute paths.
"""

import sys
import argparse
from path_simplifier import simplify_path, validate_path


def main():
    """Main function that runs the console application."""
    parser = argparse.ArgumentParser(description="Path Simplifier - Simplify Unix-style absolute paths")
    parser.add_argument(
        "--version", 
        action="version", 
        version="%(prog)s 1.0.0"
    )
    parser.add_argument(
        "--verbose", 
        "-v", 
        action="store_true", 
        help="Enable verbose output"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Simplify command
    simplify_parser = subparsers.add_parser('simplify', help='Simplify a Unix path')
    simplify_parser.add_argument('path', help='The Unix path to simplify (must start with /)')
    
    # Test command
    test_parser = subparsers.add_parser('test', help='Run test cases')
    test_parser.add_argument('--examples-only', action='store_true', help='Run only the example cases')
    
    # Interactive command
    interactive_parser = subparsers.add_parser('interactive', help='Interactive path simplification mode')
    
    # Info command
    info_parser = subparsers.add_parser('info', help='Show information about path simplification')
    
    args = parser.parse_args()
    
    if args.verbose:
        print("Verbose mode enabled")
    
    # Handle different commands
    if not args.command:
        parser.print_help()
        return 1
    elif args.command == "simplify":
        return handle_simplify_command(args)
    elif args.command == "test":
        return handle_test_command(args)
    elif args.command == "interactive":
        return handle_interactive_command(args)
    elif args.command == "info":
        return handle_info_command(args)
    else:
        print(f"Unknown command: {args.command}")
        parser.print_help()
        return 1


def handle_simplify_command(args):
    """Handle the simplify command."""
    try:
        if args.verbose:
            print(f"Simplifying path: {args.path}")
        
        result = simplify_path(args.path)
        print(result)
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


def handle_test_command(args):
    """Handle the test command."""
    print("Running Path Simplification Tests")
    print("=" * 40)
    
    # Example test cases from the problem
    example_cases = [
        ("/home/", "/home"),
        ("/home//foo/", "/home/foo"),
        ("/home/user/Documents/../Pictures", "/home/user/Pictures"),
        ("/../", "/"),
        ("/.../a/../b/c/../d/./", "/.../b/d"),
    ]
    
    additional_cases = [
        ("/", "/"),
        ("/a/./b/../../c", "/c"),
        ("///", "/"),
        ("/a/b/../..", "/"),
        ("/...", "/..."),
        ("/home/./foo/../bar", "/home/bar"),
        # Trailing dot test cases
        ("/directory.....", "/directory"),
        ("/path/.......", "/path/..."),
        ("/file.txt....", "/file.txt"),
    ]
    
    test_cases = example_cases if args.examples_only else example_cases + additional_cases
    
    passed = 0
    total = len(test_cases)
    
    for input_path, expected in test_cases:
        try:
            result = simplify_path(input_path)
            status = "✓ PASS" if result == expected else "✗ FAIL"
            if result != expected or args.verbose:
                print(f"{status} Input: '{input_path}'")
                print(f"      Expected: '{expected}'")
                print(f"      Got:      '{result}'")
                print()
            if result == expected:
                passed += 1
        except Exception as e:
            print(f"✗ ERROR Input: '{input_path}'")
            print(f"        Error: {e}")
            print()
    
    print(f"Results: {passed}/{total} tests passed")
    return 0 if passed == total else 1


def handle_interactive_command(args):
    """Handle the interactive command."""
    print("Interactive Path Simplification Mode")
    print("Enter Unix paths to simplify (Ctrl+C to exit)")
    print("-" * 40)
    
    try:
        while True:
            try:
                path = input("Path: ").strip()
                if not path:
                    continue
                
                result = simplify_path(path)
                print(f"Simplified: {result}")
                print()
                
            except ValueError as e:
                print(f"Error: {e}")
                print()
            except EOFError:
                break
    except KeyboardInterrupt:
        print("\nGoodbye!")
    
    return 0


def handle_info_command(args):
    """Handle the info command."""
    print("Path Simplifier - Unix Path Canonicalization")
    print("=" * 45)
    print()
    print("This application simplifies Unix-style absolute paths according to these rules:")
    print()
    print("• '.' represents the current directory (ignored)")
    print("• '..' represents the parent directory (go up one level)")
    print("• Multiple consecutive slashes are treated as a single slash")
    print("• Paths must start with '/' and not end with '/' (unless root)")
    print("• Sequences like '...', '....' are valid directory names")
    print()
    print("Examples:")
    examples = [
        ("/home/", "/home"),
        ("/home//foo/", "/home/foo"),
        ("/home/user/Documents/../Pictures", "/home/user/Pictures"),
        ("/../", "/"),
        ("/.../a/../b/c/../d/./", "/.../b/d"),
    ]
    
    for input_path, output_path in examples:
        print(f"  {input_path:<35} → {output_path}")
    
    print()
    print("Usage:")
    print("  python main.py simplify '/path/to/simplify'")
    print("  python main.py test")
    print("  python main.py interactive")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())