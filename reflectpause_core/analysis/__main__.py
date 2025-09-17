"""
Entry point for component analysis module.

Usage:
    python -m reflectpause_core.analysis analyze [options]
    python -m reflectpause_core.analysis validate <component> [options]
"""

import sys
from typing import List, Optional

from .cli import main as cli_main


def main(argv: Optional[List[str]] = None) -> int:
    """
    Main entry point for analysis CLI.
    
    Args:
        argv: Command line arguments (defaults to sys.argv)
        
    Returns:
        Exit code (0=success, 1=critical missing, 2=optional missing)
    """
    return cli_main(argv)


if __name__ == "__main__":
    sys.exit(main())