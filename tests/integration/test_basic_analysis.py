"""
Integration tests for basic component analysis functionality.

These tests validate the core analysis workflows end-to-end.
"""

import pytest
from reflectpause_core.analysis import ComponentAnalyzer, AnalysisResult, ComponentStatus


class TestBasicAnalysis:
    """Test basic component analysis integration scenarios."""

    def test_analyze_core_dependencies(self):
        """Test analysis of core project dependencies."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        
        assert isinstance(result, AnalysisResult)
        assert result.summary.total_components > 0
        
        # Should find core dependencies
        component_names = [c.name for c in result.components]
        assert "numpy" in component_names
        assert "onnxruntime" in component_names
        assert "requests" in component_names
        
        # Core dependencies should be available
        core_components = [c for c in result.components 
                          if c.name in ["numpy", "onnxruntime", "requests"]]
        for component in core_components:
            assert component.status == ComponentStatus.AVAILABLE
    
    def test_analysis_result_structure(self):
        """Test that analysis result has required structure."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        
        # Verify result structure matches data model
        assert hasattr(result, 'components')
        assert hasattr(result, 'summary')
        assert hasattr(result, 'recommendations')
        assert hasattr(result, 'analysis_metadata')
        
        # Verify summary calculations
        available_count = sum(1 for c in result.components 
                            if c.status == ComponentStatus.AVAILABLE)
        assert result.summary.available_count == available_count
        
        missing_count = sum(1 for c in result.components 
                          if c.status == ComponentStatus.MISSING)
        assert result.summary.missing_count == missing_count
    
    def test_component_info_completeness(self):
        """Test that component info contains all required fields."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        
        for component in result.components:
            # Required fields from data model
            assert component.name
            assert component.component_type
            assert component.status
            assert component.validation_details
            assert isinstance(component.remediation_steps, list)
            
            # Version info should be present for versioned components
            if component.component_type.name == "PYTHON_PACKAGE":
                assert component.version_info is not None
    
    def test_analysis_metadata(self):
        """Test that analysis metadata is populated correctly."""
        analyzer = ComponentAnalyzer()
        result = analyzer.analyze()
        
        metadata = result.analysis_metadata
        assert metadata.timestamp is not None
        assert metadata.analysis_duration >= 0
        assert isinstance(metadata.environment_info, dict)
        assert len(metadata.analysis_scope) > 0
        
        # Should include basic environment info
        env_info = metadata.environment_info
        assert "python_version" in env_info or "platform" in env_info
    
    def test_remediation_recommendations(self):
        """Test that missing components generate remediation steps."""
        analyzer = ComponentAnalyzer()
        
        # Force analysis to include a missing component for testing
        # This will be implemented in the analyzer
        result = analyzer.analyze(include_test_missing=True)
        
        missing_components = [c for c in result.components 
                            if c.status == ComponentStatus.MISSING]
        
        if missing_components:
            # Missing components should have remediation steps
            for component in missing_components:
                assert len(component.remediation_steps) > 0
                assert any("install" in step.lower() for step in component.remediation_steps)
        
        # Should have overall recommendations if anything is missing
        if result.summary.missing_count > 0:
            assert len(result.recommendations) > 0