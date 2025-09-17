"""
Command-line interface for component analysis.

Provides argument parsing and command coordination.
"""

import argparse
import sys
from typing import List, Optional

from .analyzer import ComponentAnalyzer
from .formatters import TextFormatter, JSONFormatter


def create_parser() -> argparse.ArgumentParser:
    """Create command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Analyze project components and dependencies",
        prog="python -m reflectpause_core.analysis"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze all components")
    analyze_parser.add_argument(
        "--format", 
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)"
    )
    analyze_parser.add_argument(
        "--verbose", 
        action="store_true",
        help="Include detailed diagnostic information"
    )
    analyze_parser.add_argument(
        "--check-optional",
        action="store_true", 
        help="Include optional development dependencies"
    )
    analyze_parser.add_argument(
        "--config-path",
        default=".",
        help="Path to project configuration directory (default: current)"
    )
    
    # Validate command
    validate_parser = subparsers.add_parser("validate", help="Validate specific component")
    validate_parser.add_argument("component", help="Name of component to validate")
    validate_parser.add_argument(
        "--component-type",
        choices=["PYTHON_PACKAGE", "SYSTEM_DEPENDENCY", "EXTERNAL_SERVICE", "MODEL_FILE", "BUILD_TOOL"],
        help="Type of component for targeted validation"
    )
    validate_parser.add_argument(
        "--format",
        choices=["text", "json"], 
        default="text",
        help="Output format (default: text)"
    )
    
    return parser


def handle_analyze_command(args) -> int:
    """Handle the analyze command."""
    try:
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze(
            include_optional=args.check_optional,
            parallel=True  # Always use parallel for better performance
        )
        
        # Format output
        if args.format == "json":
            formatter = JSONFormatter(indent=2 if args.verbose else None)
            output = formatter.format(result)
        else:
            formatter = TextFormatter()
            output = formatter.format(result, verbose=args.verbose)
        print(output)
        
        # Return appropriate exit code
        if result.summary.overall_status.value == "HEALTHY":
            return 0
        elif result.summary.overall_status.value in ["DEGRADED"]:
            return 2  # Optional issues
        else:
            return 1  # Critical issues or errors
            
    except Exception as e:
        print(f"Error during analysis: {e}", file=sys.stderr)
        return 1


def handle_validate_command(args) -> int:
    """Handle the validate command."""
    try:
        analyzer = ComponentAnalyzer()
        
        # Determine component type
        component_type = args.component_type
        if not component_type:
            # Try to infer component type from name
            if args.component in ["numpy", "onnxruntime", "requests", "pytest", "black", "mypy"]:
                component_type = "PYTHON_PACKAGE"
            elif args.component in ["python", "git"]:
                component_type = "SYSTEM_DEPENDENCY"  
            else:
                component_type = "PYTHON_PACKAGE"  # Default assumption
        
        result = analyzer.validate_component(args.component, component_type)
        
        # Format output
        if args.format == "json":
            formatter = JSONFormatter(indent=2)
            # For single component, just output the component data
            import json
            data = {
                "name": result.name,
                "component_type": result.component_type.value,
                "status": result.status.value,
                "validation_details": {
                    "validation_method": result.validation_details.validation_method,
                    "performance_metrics": result.validation_details.performance_metrics
                },
                "remediation_steps": result.remediation_steps
            }
            
            if result.validation_details.error_message:
                data["validation_details"]["error_message"] = result.validation_details.error_message
            
            if result.version_info:
                data["version_info"] = {
                    "installed_version": result.version_info.installed_version,
                    "required_version": result.version_info.required_version,
                    "is_compatible": result.version_info.is_compatible,
                    "version_constraint": result.version_info.version_constraint
                }
            
            print(json.dumps(data, indent=2))
        else:
            # Text format for single component
            status_symbol = "✓" if result.status.value == "AVAILABLE" else "✗"
            version_info = ""
            if result.version_info and result.version_info.installed_version:
                version_info = f" ({result.version_info.installed_version})"
            
            print(f"Component: {result.name}")
            print(f"Status: {status_symbol} {result.status.value}{version_info}")
            
            if result.validation_details.error_message:
                print(f"Error: {result.validation_details.error_message}")
            
            if result.remediation_steps and result.status.value != "AVAILABLE":
                print("Remediation:")
                for step in result.remediation_steps:
                    print(f"  • {step}")
        
        # Return exit code based on component status
        if result.status.value == "AVAILABLE":
            return 0
        else:
            return 1
            
    except Exception as e:
        print(f"Error validating component: {e}", file=sys.stderr)
        return 1


def main(argv: Optional[List[str]] = None) -> int:
    """Main CLI entry point."""
    parser = create_parser()
    args = parser.parse_args(argv)
    
    if not args.command:
        parser.print_help()
        return 1
    
    if args.command == "analyze":
        return handle_analyze_command(args)
    elif args.command == "validate":
        return handle_validate_command(args)
    else:
        print(f"Unknown command: {args.command}", file=sys.stderr)
        return 1