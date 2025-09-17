"""
Contract tests for the validate CLI command.

These tests validate the single component validation interface
matches the contract specification.
"""

import json
import subprocess
import sys


def test_validate_command_exists():
    """Test that validate command is available."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "validate", "--help"
    ], capture_output=True, text=True)
    
    assert result.returncode == 0
    assert "validate" in result.stdout.lower()


def test_validate_requires_component_name():
    """Test that validate command requires component name argument."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "validate"
    ], capture_output=True, text=True)
    
    # Should fail without component name
    assert result.returncode != 0
    assert "component" in result.stderr.lower() or "required" in result.stderr.lower()


def test_validate_existing_component():
    """Test validate command with existing component."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "validate", "numpy"
    ], capture_output=True, text=True)
    
    # Should succeed for numpy (core dependency)
    assert result.returncode == 0
    
    # Should contain component info
    assert "numpy" in result.stdout
    assert "AVAILABLE" in result.stdout or "✓" in result.stdout


def test_validate_missing_component():
    """Test validate command with missing component."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "validate", "nonexistent-package-xyz"
    ], capture_output=True, text=True)
    
    # Should fail for missing component
    assert result.returncode == 1
    
    # Should indicate missing status
    assert "MISSING" in result.stdout or "not found" in result.stdout.lower()


def test_validate_json_output():
    """Test validate command with JSON output."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "validate", "numpy", "--format", "json"
    ], capture_output=True, text=True)
    
    assert result.returncode == 0
    
    # Should be valid JSON matching ComponentInfo schema
    data = json.loads(result.stdout)
    
    # Should match ComponentInfo contract
    assert "name" in data
    assert "component_type" in data
    assert "status" in data
    assert "validation_details" in data
    assert "remediation_steps" in data
    
    assert data["name"] == "numpy"
    assert data["status"] == "AVAILABLE"


def test_validate_with_component_type_hint():
    """Test validate command with component type specification."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "validate", "numpy", 
        "--component-type", "PYTHON_PACKAGE"
    ], capture_output=True, text=True)
    
    assert result.returncode == 0
    assert "numpy" in result.stdout


def test_validate_system_dependency():
    """Test validate command with system dependency."""
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "validate", "python",
        "--component-type", "SYSTEM_DEPENDENCY"
    ], capture_output=True, text=True)
    
    # Python should be available in test environment
    assert result.returncode == 0
    assert "python" in result.stdout.lower()


def test_validate_performance_single_component():
    """Test that single component validation is fast."""
    import time
    
    start_time = time.time()
    result = subprocess.run([
        sys.executable, "-m", "reflectpause_core.analysis", "validate", "numpy"
    ], capture_output=True, text=True)
    duration = time.time() - start_time
    
    # Single component should be even faster than full analysis
    assert duration < 0.01, f"Single validation took {duration:.3f}s, should be <10ms"
    assert result.returncode == 0