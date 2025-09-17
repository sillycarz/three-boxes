"""
Integration tests for JSON output formatting.

These tests validate JSON serialization and formatting requirements.
"""

import json
import pytest
from reflectpause_core.analysis import ComponentAnalyzer
from reflectpause_core.analysis.formatters import JSONFormatter


class TestJSONOutput:
    """Test JSON output formatting integration."""

    def test_json_serialization_complete(self):
        """Test that analysis results can be fully serialized to JSON."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        formatter = JSONFormatter()
        
        json_output = formatter.format(result)
        
        # Should be valid JSON
        data = json.loads(json_output)
        
        # Should contain all top-level fields
        required_fields = ["components", "summary", "recommendations", "analysis_metadata"]
        for field in required_fields:
            assert field in data, f"Missing required field: {field}"
    
    def test_json_summary_structure(self):
        """Test JSON summary section structure."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        formatter = JSONFormatter()
        
        json_output = formatter.format(result)
        data = json.loads(json_output)
        
        summary = data["summary"]
        assert isinstance(summary["total_components"], int)
        assert isinstance(summary["available_count"], int)
        assert isinstance(summary["missing_count"], int)
        assert isinstance(summary["error_count"], int)
        assert isinstance(summary["overall_status"], str)
        
        # Counts should sum to total
        total = summary["available_count"] + summary["missing_count"] + summary["error_count"]
        assert total == summary["total_components"]
    
    def test_json_component_structure(self):
        """Test JSON component array structure."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        formatter = JSONFormatter()
        
        json_output = formatter.format(result)
        data = json.loads(json_output)
        
        components = data["components"]
        assert isinstance(components, list)
        
        for component in components:
            # Required fields from ComponentInfo schema
            assert "name" in component
            assert "component_type" in component
            assert "status" in component
            assert "validation_details" in component
            assert "remediation_steps" in component
            
            # Type validation
            assert isinstance(component["name"], str)
            assert isinstance(component["remediation_steps"], list)
            
            # Enum values should be strings
            assert component["status"] in [
                "AVAILABLE", "MISSING", "VERSION_CONFLICT", "ERROR", "UNKNOWN", "CHECKING"
            ]
            assert component["component_type"] in [
                "PYTHON_PACKAGE", "SYSTEM_DEPENDENCY", "EXTERNAL_SERVICE", 
                "MODEL_FILE", "BUILD_TOOL"
            ]
    
    def test_json_version_info_structure(self):
        """Test JSON version info structure when present."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        formatter = JSONFormatter()
        
        json_output = formatter.format(result)
        data = json.loads(json_output)
        
        # Find components with version info
        versioned_components = [c for c in data["components"] 
                              if c.get("version_info") is not None]
        
        for component in versioned_components:
            version_info = component["version_info"]
            
            # Required version fields
            assert "required_version" in version_info
            assert "is_compatible" in version_info
            assert "version_constraint" in version_info
            
            # Type validation
            assert isinstance(version_info["is_compatible"], bool)
            assert isinstance(version_info["required_version"], str)
            assert isinstance(version_info["version_constraint"], str)
    
    def test_json_metadata_structure(self):
        """Test JSON metadata section structure."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        formatter = JSONFormatter()
        
        json_output = formatter.format(result)
        data = json.loads(json_output)
        
        metadata = data["analysis_metadata"]
        
        # Required metadata fields
        assert "timestamp" in metadata
        assert "analysis_duration" in metadata
        assert "environment_info" in metadata
        assert "analysis_scope" in metadata
        
        # Type validation
        assert isinstance(metadata["analysis_duration"], (int, float))
        assert isinstance(metadata["environment_info"], dict)
        assert isinstance(metadata["analysis_scope"], list)
        
        # Duration should be reasonable
        assert metadata["analysis_duration"] >= 0
        assert metadata["analysis_duration"] < 1.0  # Should be under 1 second
    
    def test_json_format_consistency(self):
        """Test that JSON format is consistent across multiple runs."""
        analyzer = ComponentAnalyzer()
        formatter = JSONFormatter()
        
        # Run analysis multiple times
        results = []
        for _ in range(3):
            result = analyzer.analyze()
            json_output = formatter.format(result)
            data = json.loads(json_output)
            results.append(data)
        
        # Structure should be consistent
        base_result = results[0]
        for result in results[1:]:
            assert result.keys() == base_result.keys()
            assert result["summary"].keys() == base_result["summary"].keys()
            
            # Component count should be stable
            assert len(result["components"]) == len(base_result["components"])
    
    def test_json_pretty_printing(self):
        """Test that JSON can be pretty-printed when requested."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        formatter = JSONFormatter(indent=2)
        
        json_output = formatter.format(result)
        
        # Pretty-printed JSON should have newlines and indentation
        assert "\n" in json_output
        assert "  " in json_output  # 2-space indentation
        
        # Should still be valid JSON
        data = json.loads(json_output)
        assert "summary" in data