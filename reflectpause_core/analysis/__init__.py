"""
Component analysis and dependency validation module for reflectpause-core.

This module provides tools to analyze project dependencies and validate
component availability, supporting the development and deployment workflows
of the Reflective Pause system.
"""

from .models import (
    ComponentType,
    ComponentStatus,
    OverallStatus,
    ComponentInfo,
    AnalysisResult,
    AnalysisSummary,
    AnalysisMetadata,
    VersionInfo,
    ValidationDetails,
)

# ComponentAnalyzer will be imported once implemented
try:
    from .analyzer import ComponentAnalyzer
    _ANALYZER_AVAILABLE = True
except ImportError as e:
    print(f"Warning: ComponentAnalyzer not available: {e}")
    _ANALYZER_AVAILABLE = False

__version__ = "0.1.0"
__all__ = [
    "ComponentType",
    "ComponentStatus", 
    "OverallStatus",
    "ComponentInfo",
    "AnalysisResult",
    "AnalysisSummary",
    "AnalysisMetadata", 
    "VersionInfo",
    "ValidationDetails",
]

if _ANALYZER_AVAILABLE:
    __all__.append("ComponentAnalyzer")