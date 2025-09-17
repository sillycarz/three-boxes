"""
Integration tests for missing dependency handling.

Tests how the system handles and reports missing components.
"""

import pytest
from unittest.mock import patch, MagicMock
from reflectpause_core.analysis import ComponentAnalyzer, ComponentStatus


class TestMissingDependencies:
    """Test missing dependency detection and handling."""

    def test_missing_package_detection(self):
        """Test detection of missing Python packages."""
        analyzer = ComponentAnalyzer()
        
        # Mock a missing package scenario
        with patch('importlib.util.find_spec') as mock_find_spec:
            mock_find_spec.return_value = None  # Package not found
            
            result = analyzer.validate_component("nonexistent-package", "PYTHON_PACKAGE")
            
            assert result.status == ComponentStatus.MISSING
            assert "nonexistent-package" in result.name
            assert len(result.remediation_steps) > 0
    
    def test_missing_package_remediation(self):
        """Test remediation steps for missing packages."""
        analyzer = ComponentAnalyzer()
        
        with patch('importlib.util.find_spec') as mock_find_spec:
            mock_find_spec.return_value = None
            
            result = analyzer.validate_component("missing-pkg", "PYTHON_PACKAGE")
            
            remediation_text = " ".join(result.remediation_steps).lower()
            assert "install" in remediation_text
            assert "pip" in remediation_text
            assert "missing-pkg" in remediation_text
    
    def test_optional_dependency_handling(self):
        """Test handling of optional vs critical dependencies."""
        analyzer = ComponentAnalyzer()
        
        # Test with optional dependencies included
        result = analyzer.analyze(include_optional=True)
        
        # Should categorize dependencies appropriately
        optional_missing = [c for c in result.components 
                           if c.status == ComponentStatus.MISSING 
                           and c.component_type.name == "BUILD_TOOL"]
        
        # Missing optional dependencies should not cause critical failure
        if optional_missing:
            assert result.summary.overall_status != "CRITICAL"
    
    def test_critical_dependency_failure(self):
        """Test system response to critical dependency failures."""
        analyzer = ComponentAnalyzer()
        
        # Mock critical dependency as missing
        with patch.object(analyzer, '_validate_core_dependencies') as mock_validate:
            mock_validate.return_value = [
                # Mock missing critical dependency
                MagicMock(
                    name="numpy",
                    status=ComponentStatus.MISSING,
                    component_type=MagicMock(name="PYTHON_PACKAGE"),
                    remediation_steps=["pip install numpy>=1.21.0"]
                )
            ]
            
            result = analyzer.analyze()
            
            assert result.summary.overall_status == "CRITICAL"
            assert result.summary.missing_count > 0
            assert len(result.recommendations) > 0
    
    def test_missing_system_dependencies(self):
        """Test detection of missing system-level dependencies."""
        analyzer = ComponentAnalyzer()
        
        # Mock system command failure
        with patch('subprocess.run') as mock_run:
            mock_run.return_value = MagicMock(returncode=1, stderr="command not found")
            
            result = analyzer.validate_component("nonexistent-tool", "SYSTEM_DEPENDENCY")
            
            assert result.status == ComponentStatus.MISSING
            assert "install" in " ".join(result.remediation_steps).lower()
    
    def test_error_vs_missing_distinction(self):
        """Test distinction between missing and error states."""
        analyzer = ComponentAnalyzer()
        
        # Missing package (import fails cleanly)
        with patch('importlib.util.find_spec') as mock_find_spec:
            mock_find_spec.return_value = None
            result_missing = analyzer.validate_component("missing", "PYTHON_PACKAGE")
        
        # Error during validation (exception during import)
        with patch('importlib.util.find_spec') as mock_find_spec:
            mock_find_spec.side_effect = Exception("Permission denied")
            result_error = analyzer.validate_component("error-pkg", "PYTHON_PACKAGE")
        
        assert result_missing.status == ComponentStatus.MISSING
        assert result_error.status == ComponentStatus.ERROR
        
        # Different remediation approaches
        missing_remediation = " ".join(result_missing.remediation_steps).lower()
        error_remediation = " ".join(result_error.remediation_steps).lower()
        
        assert "install" in missing_remediation
        assert ("permission" in error_remediation or "check" in error_remediation)
    
    def test_missing_dependency_performance(self):
        """Test that missing dependency detection doesn't slow analysis."""
        analyzer = ComponentAnalyzer()
        
        import time
        start_time = time.time()
        
        # Analyze with some missing dependencies
        with patch('importlib.util.find_spec') as mock_find_spec:
            def mock_find_spec_func(name):
                if "missing" in name:
                    return None
                return MagicMock()  # Package exists
            
            mock_find_spec.side_effect = mock_find_spec_func
            result = analyzer.analyze()
        
        duration = time.time() - start_time
        
        # Should still meet performance requirements
        assert duration < 0.05, f"Analysis with missing deps took {duration:.3f}s"
        assert result.summary.total_components > 0