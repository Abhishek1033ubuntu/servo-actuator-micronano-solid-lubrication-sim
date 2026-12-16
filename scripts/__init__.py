"""
Copyright (c) 2026 Abhishek Singh
Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
Repository: https://github.com/Abhishek1033ubuntu/servo-actuator-micronano-solid-lubrication-sim
License: MIT

Package initialization for servo-actuator micro-nano solid lubrication
and minimal hardware adaptation in-silico simulation suite.
"""

__version__ = "1.0.0"
__author__ = "Abhishek Singh"
__orcid__ = "https://orcid.org/0009-0004-6913-096X"
__license__ = "MIT"

from .stage1_lubricant_spec_discovery import evaluate_lubricant_candidate
from .composite_and_minimal_adapt_sim import evaluate_no_film_minimal_adapt

__all__ = [
    "evaluate_lubricant_candidate",
    "evaluate_no_film_minimal_adapt",
    "__version__",
    "__author__",
    "__orcid__",
    "__license__",
]
