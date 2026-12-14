"""Module entry point for `python -m ats_matcher`."""

import sys
from .cli import main

if __name__ == "__main__":
    sys.exit(main())
