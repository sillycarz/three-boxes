"""
Output formatters for analysis results.

Provides text and JSON formatting for analysis results.
"""

import json
from typing import Optional
from .models import AnalysisResult


class TextFormatter:
    """Formats analysis results as human-readable text."""
    
    def format(self, result: AnalysisResult, verbose: bool = False) -> str:
        """Format analysis result as text."""
        lines = []
        
        # Header
        lines.append("Component Analysis Results")
        lines.append("=" * 24)
        lines.append("")
        
        # Components
        for component in result.components:
            status_symbol = self._get_status_symbol(component.status.value)
            version_info = ""
            if component.version_info and component.version_info.installed_version:
                version_info = f" ({component.version_info.installed_version})"
            
            lines.append(f"{status_symbol} {component.name}{version_info} - {component.status.value}")
            
            if verbose and component.validation_details.error_message:
                lines.append(f"  Error: {component.validation_details.error_message}")
            
            if component.remediation_steps and component.status.value != "AVAILABLE":
                for step in component.remediation_steps[:2]:  # Limit to 2 steps in summary
                    lines.append(f"  → {step}")
        
        lines.append("")
        
        # Summary
        summary = result.summary
        lines.append(f"Summary: {summary.available_count}/{summary.total_components} components available ({summary.overall_status.value})")
        
        if summary.missing_count > 0:
            lines.append(f"Missing/Issues: {summary.missing_count}")
        if summary.error_count > 0:
            lines.append(f"Errors: {summary.error_count}")
        
        # Recommendations
        if result.recommendations and not verbose:
            lines.append("")
            lines.append("Recommendations:")
            for rec in result.recommendations[:3]:  # Limit recommendations in non-verbose mode
                lines.append(f"• {rec}")
        
        # Verbose information
        if verbose:
            lines.append("")
            lines.append("Environment Information:")
            for key, value in result.analysis_metadata.environment_info.items():
                lines.append(f"- {key}: {value}")
            
            lines.append(f"- Analysis duration: {result.analysis_metadata.analysis_duration:.3f}s")
            
            if result.recommendations:
                lines.append("")
                lines.append("All Recommendations:")
                for rec in result.recommendations:
                    lines.append(f"• {rec}")
        
        return "\n".join(lines)
    
    def _get_status_symbol(self, status: str) -> str:
        """Get symbol for component status."""
        symbols = {
            "AVAILABLE": "✓",
            "MISSING": "✗",
            "VERSION_CONFLICT": "⚠",
            "ERROR": "!",
            "UNKNOWN": "?",
            "CHECKING": "…"
        }
        return symbols.get(status, "?")


class JSONFormatter:
    """Formats analysis results as JSON."""
    
    def __init__(self, indent: Optional[int] = None):
        """Initialize JSON formatter with optional pretty printing."""
        self.indent = indent
    
    def format(self, result: AnalysisResult) -> str:
        """Format analysis result as JSON."""
        # Convert result to dictionary
        data = self._result_to_dict(result)
        
        # Serialize to JSON
        return json.dumps(data, indent=self.indent, default=str)
    
    def _result_to_dict(self, result: AnalysisResult) -> dict:
        """Convert AnalysisResult to dictionary for JSON serialization."""
        return {
            "summary": {
                "total_components": result.summary.total_components,
                "available_count": result.summary.available_count,
                "missing_count": result.summary.missing_count,
                "error_count": result.summary.error_count,
                "overall_status": result.summary.overall_status.value
            },
            "components": [
                self._component_to_dict(comp) for comp in result.components
            ],
            "recommendations": result.recommendations,
            "analysis_metadata": {
                "timestamp": result.analysis_metadata.timestamp.isoformat(),
                "analysis_duration": result.analysis_metadata.analysis_duration,
                "environment_info": result.analysis_metadata.environment_info,
                "analysis_scope": [scope.value for scope in result.analysis_metadata.analysis_scope]
            }
        }
    
    def _component_to_dict(self, component) -> dict:
        """Convert ComponentInfo to dictionary."""
        data = {
            "name": component.name,
            "component_type": component.component_type.value,
            "status": component.status.value,
            "validation_details": {
                "validation_method": component.validation_details.validation_method,
                "performance_metrics": component.validation_details.performance_metrics,
                "additional_info": component.validation_details.additional_info
            },
            "remediation_steps": component.remediation_steps
        }
        
        if component.validation_details.error_message:
            data["validation_details"]["error_message"] = component.validation_details.error_message
        
        if component.version_info:
            data["version_info"] = {
                "installed_version": component.version_info.installed_version,
                "required_version": component.version_info.required_version,
                "is_compatible": component.version_info.is_compatible,
                "version_constraint": component.version_info.version_constraint
            }
        
        return data