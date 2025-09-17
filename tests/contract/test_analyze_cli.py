"""
Contract tests for the analyze CLI command.

These tests validate the CLI interface matches the contract specification
defined in contracts/cli_interface.yaml.
"""

import json
import subprocess
import sys
from pathlib import Path


def test_analyze_command_exists():
    """Test that analyze command is available."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "analyze", "--help"
    ], capture_output=True, text=True)
    
    # This should succeed once implemented
    assert result.returncode == 0
    assert "analyze" in result.stdout.lower()


def test_analyze_default_text_output():
    """Test analyze command with default text output format."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "analyze"
    ], capture_output=True, text=True)
    
    # Should return 0 for healthy system
    assert result.returncode == 0
    
    # Should contain component status indicators
    assert "numpy" in result.stdout
    assert "onnxruntime" in result.stdout
    assert "requests" in result.stdout
    assert "HEALTHY" in result.stdout or "✓" in result.stdout


def test_analyze_json_output_format():
    """Test analyze command with JSON output format."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "analyze", "--format", "json"
    ], capture_output=True, text=True)
    
    assert result.returncode == 0
    
    # Should be valid JSON
    data = json.loads(result.stdout)
    
    # Should match contract schema
    assert "summary" in data
    assert "components" in data
    assert "recommendations" in data
    assert "analysis_metadata" in data
    
    # Summary should have required fields
    summary = data["summary"]
    assert "total_components" in summary
    assert "available_count" in summary  
    assert "missing_count" in summary
    assert "error_count" in summary
    assert "overall_status" in summary


def test_analyze_verbose_flag():
    """Test analyze command with verbose output."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "analyze", "--verbose"
    ], capture_output=True, text=True)
    
    assert result.returncode == 0
    
    # Verbose should include additional diagnostic info
    assert "Environment Information" in result.stdout or "validation_method" in result.stdout.lower()


def test_analyze_check_optional_flag():
    """Test analyze command with check-optional flag."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "analyze", "--check-optional"
    ], capture_output=True, text=True)
    
    assert result.returncode in [0, 2]  # 0 = all good, 2 = optional missing
    
    # Should include development dependencies
    output = result.stdout.lower()
    assert any(dev_tool in output for dev_tool in ["pytest", "black", "mypy"])


def test_analyze_performance_requirement():
    """Test that analyze command completes within 50ms requirement."""
    import time
    
    start_time = time.time()
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "analyze"
    ], capture_output=True, text=True)
    duration = time.time() - start_time
    
    # Should complete within 50ms for basic analysis
    assert duration < 0.05, f"Analysis took {duration:.3f}s, exceeds 50ms requirement"
    assert result.returncode == 0


def test_analyze_config_path_parameter():
    """Test analyze command with custom config path."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "analyze", "--config-path", "."
    ], capture_output=True, text=True)
    
    # Should work with current directory
    assert result.returncode == 0