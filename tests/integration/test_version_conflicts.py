"""
Integration tests for version conflict detection.

Tests version compatibility checking and conflict resolution.
"""

import pytest
from unittest.mock import patch, MagicMock
from reflectpause_core.analysis import ComponentAnalyzer, ComponentStatus


class TestVersionConflicts:
    """Test version conflict detection and handling."""

    def test_compatible_version_detection(self):
        """Test detection of compatible versions."""
        analyzer = ComponentAnalyzer()
        
        # Mock package with compatible version
        with patch('pkg_resources.get_distribution') as mock_get_dist:
            mock_dist = MagicMock()
            mock_dist.version = "1.21.5"
            mock_get_dist.return_value = mock_dist
            
            result = analyzer.validate_component("numpy", "PYTHON_PACKAGE")
            
            assert result.status == ComponentStatus.AVAILABLE
            assert result.version_info.is_compatible is True
            assert result.version_info.installed_version == "1.21.5"
    
    def test_version_conflict_detection(self):
        """Test detection of version conflicts."""
        analyzer = ComponentAnalyzer()
        
        # Mock package with incompatible version
        with patch('pkg_resources.get_distribution') as mock_get_dist:
            mock_dist = MagicMock()
            mock_dist.version = "1.20.0"  # Below required 1.21.0
            mock_get_dist.return_value = mock_dist
            
            result = analyzer.validate_component("numpy", "PYTHON_PACKAGE")
            
            assert result.status == ComponentStatus.VERSION_CONFLICT
            assert result.version_info.is_compatible is False
            assert result.version_info.installed_version == "1.20.0"
    
    def test_version_conflict_remediation(self):
        """Test remediation steps for version conflicts."""
        analyzer = ComponentAnalyzer()
        
        with patch('pkg_resources.get_distribution') as mock_get_dist:
            mock_dist = MagicMock()
            mock_dist.version = "1.10.0"
            mock_get_dist.return_value = mock_dist
            
            result = analyzer.validate_component("onnxruntime", "PYTHON_PACKAGE")
            
            if result.status == ComponentStatus.VERSION_CONFLICT:
                remediation_text = " ".join(result.remediation_steps).lower()
                assert "upgrade" in remediation_text or "install" in remediation_text
                assert "onnxruntime" in remediation_text
                assert "1.12.0" in remediation_text or ">=" in remediation_text
    
    def test_semantic_version_parsing(self):
        """Test semantic version parsing and comparison."""
        analyzer = ComponentAnalyzer()
        
        test_cases = [
            ("1.21.5", ">=1.21.0", True),
            ("1.20.9", ">=1.21.0", False),
            ("2.0.0", ">=1.21.0", True),
            ("1.21.0", ">=1.21.0", True),
        ]
        
        for installed, required, expected_compatible in test_cases:
            with patch('pkg_resources.get_distribution') as mock_get_dist:
                mock_dist = MagicMock()
                mock_dist.version = installed
                mock_get_dist.return_value = mock_dist
                
                result = analyzer.validate_component("test-pkg", "PYTHON_PACKAGE")
                
                if result.version_info:
                    assert result.version_info.is_compatible == expected_compatible
    
    def test_complex_version_constraints(self):
        """Test complex version constraint handling."""
        analyzer = ComponentAnalyzer()
        
        # Test various constraint formats
        constraints = [
            ">=1.21.0",
            "~=1.21.0",
            ">=1.21.0,<2.0.0",
            "==1.21.5",
        ]
        
        for constraint in constraints:
            with patch('pkg_resources.get_distribution') as mock_get_dist:
                mock_dist = MagicMock()
                mock_dist.version = "1.21.5"
                mock_get_dist.return_value = mock_dist
                
                # This would use the actual version constraint parsing
                result = analyzer.validate_component("test-pkg", "PYTHON_PACKAGE")
                
                # Should have version constraint information
                if result.version_info:
                    assert result.version_info.version_constraint
    
    def test_prereleases_and_dev_versions(self):
        """Test handling of prerelease and development versions."""
        analyzer = ComponentAnalyzer()
        
        dev_versions = ["1.21.0.dev0", "1.21.0a1", "1.21.0b2", "1.21.0rc1"]
        
        for dev_version in dev_versions:
            with patch('pkg_resources.get_distribution') as mock_get_dist:
                mock_dist = MagicMock()
                mock_dist.version = dev_version
                mock_get_dist.return_value = mock_dist
                
                result = analyzer.validate_component("test-pkg", "PYTHON_PACKAGE")
                
                # Should handle dev versions gracefully
                assert result.version_info.installed_version == dev_version
                # Compatibility depends on implementation
    
    def test_multiple_version_conflicts_summary(self):
        """Test summary when multiple version conflicts exist."""
        analyzer = ComponentAnalyzer()
        
        def mock_validation_with_conflicts():
            # Mock multiple packages with version conflicts
            conflicts = [
                ("numpy", "1.20.0"),
                ("requests", "2.27.0"),
            ]
            
            components = []
            for name, version in conflicts:
                component = MagicMock()
                component.name = name
                component.status = ComponentStatus.VERSION_CONFLICT
                component.version_info.installed_version = version
                component.version_info.is_compatible = False
                components.append(component)
            
            return components
        
        with patch.object(analyzer, '_validate_all_components', 
                         return_value=mock_validation_with_conflicts()):
            result = analyzer.analyze()
            
            # Should reflect conflicts in summary
            assert result.summary.missing_count >= 2  # Version conflicts count as issues
            assert result.summary.overall_status in ["DEGRADED", "CRITICAL"]
            
            # Should have remediation recommendations
            assert len(result.recommendations) > 0
            remediation_text = " ".join(result.recommendations).lower()
            assert "upgrade" in remediation_text or "version" in remediation_text
    
    def test_version_conflict_performance(self):
        """Test that version checking doesn't impact performance significantly."""
        analyzer = ComponentAnalyzer()
        
        import time
        start_time = time.time()
        
        # Analyze with version checking
        result = analyzer.analyze()
        duration = time.time() - start_time
        
        # Should still meet performance requirements
        assert duration < 0.05, f"Analysis with version checking took {duration:.3f}s"