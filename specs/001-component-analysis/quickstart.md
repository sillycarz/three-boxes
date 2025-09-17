# Quickstart: Component Analysis

**Feature**: Component Analysis and Dependency Validation  
**Purpose**: Validate this quickstart serves as integration test for the component analysis feature

## Prerequisites

- Python 3.8+ installed
- reflectpause-core project cloned/downloaded
- Terminal access

## Quick Validation Test

### Step 1: Basic Analysis
```bash
# Navigate to project root
cd /path/to/reflectpause-core

# Run component analysis
python -m reflectpause_core.analysis analyze

# Expected output (text format):
# Component Analysis Results
# ========================
# ✓ numpy (1.21.5) - Available
# ✓ onnxruntime (1.12.1) - Available  
# ✓ requests (2.28.2) - Available
# ✓ python (3.9.7) - Available
# 
# Summary: 4/4 components available (HEALTHY)
```

**Success Criteria**: Command completes with exit code 0, all core dependencies marked as available.

### Step 2: JSON Output Format
```bash
# Get structured JSON output
python -m reflectpause_core.analysis analyze --format json

# Expected JSON structure:
{
  "summary": {
    "total": 4,
    "available": 4,
    "missing": 0,
    "errors": 0,
    "overall_status": "HEALTHY"
  },
  "components": [...],
  "recommendations": [],
  "analysis_metadata": {
    "timestamp": "2025-09-17T...",
    "analysis_duration": 0.045,
    "environment_info": {...}
  }
}
```

**Success Criteria**: Valid JSON output with all required fields present.

### Step 3: Verbose Analysis
```bash
# Include detailed diagnostic information
python -m reflectpause_core.analysis analyze --verbose

# Expected additional output:
# Validation Details:
# - numpy: Import test passed (0.002s)
# - onnxruntime: Import + basic inference test passed (0.012s)
# - requests: HTTP client test passed (0.003s)
# 
# Environment Information:
# - Python: 3.9.7
# - Platform: Linux-5.4.0
# - Architecture: x86_64
```

**Success Criteria**: Additional diagnostic information displayed without errors.

### Step 4: Optional Dependencies Check
```bash
# Include development dependencies
python -m reflectpause_core.analysis analyze --check-optional

# Expected output includes dev tools:
# ✓ pytest (7.2.0) - Available
# ✓ black (22.10.0) - Available
# ✓ mypy (0.991) - Available
# ✓ flake8 (5.0.4) - Available
```

**Success Criteria**: Development dependencies are analyzed and reported.

### Step 5: Single Component Validation
```bash
# Validate specific component
python -m reflectpause_core.analysis validate onnxruntime

# Expected output:
# Component: onnxruntime
# Status: AVAILABLE
# Version: 1.12.1 (requires >=1.12.0)
# Validation: Import and basic model loading test passed
```

**Success Criteria**: Single component validation works correctly.

## Error Scenarios Testing

### Missing Dependency Simulation
```bash
# Temporarily rename a package to simulate missing dependency
# (This test would be implemented in actual test suite)
# Expected behavior: 
# - Exit code 1 for missing critical dependencies
# - Clear error message and remediation steps
# - JSON output maintains structure even with errors
```

### Version Conflict Simulation  
```bash
# Test version requirement checking
# Expected behavior:
# - Detect version mismatches
# - Provide specific upgrade/downgrade recommendations
# - Maintain performance requirements (<50ms analysis)
```

## Integration with Existing Project

### Development Workflow Integration
```bash
# Add to development scripts
# Add to package.json or Makefile:
make check-deps:
    python -m reflectpause_core.analysis analyze --check-optional
```

### CI/CD Integration
```yaml
# Example GitHub Actions integration
- name: Validate Dependencies  
  run: |
    python -m reflectpause_core.analysis analyze --format json | \
    jq '.summary.overall_status' | grep -q "HEALTHY"
```

## Performance Validation

### Latency Requirements
```bash
# Test performance requirement (<50ms)
time python -m reflectpause_core.analysis analyze

# Expected: real time < 0.050s for basic analysis
```

### Concurrent Analysis
```bash
# Test parallel component validation
python -m reflectpause_core.analysis analyze --verbose 2>&1 | \
  grep "Validation time" | head -5

# Expected: Multiple components validated concurrently
```

## Expected Outputs Summary

| Test Scenario | Exit Code | Key Indicators |
|---------------|-----------|----------------|
| All deps available | 0 | "HEALTHY" status, all components ✓ |
| Optional missing | 2 | "DEGRADED" status, remediation steps |
| Critical missing | 1 | "CRITICAL" status, clear error msgs |
| System error | 1 | "ERROR" status, diagnostic information |

## Troubleshooting

### Common Issues
1. **ImportError**: Missing reflectpause_core package
   - Solution: Install in development mode: `pip install -e .`

2. **ModuleNotFoundError**: Analysis module not found
   - Solution: Verify Python path includes package

3. **Permission Error**: Cannot access system information  
   - Solution: Check file permissions on project directory

### Validation Commands
```bash
# Verify installation
python -c "import reflectpause_core.analysis; print('OK')"

# Check module structure
python -m reflectpause_core.analysis --help

# Verify test data availability
ls -la tests/fixtures/
```

## Success Metrics

This quickstart validates the component analysis feature when:
- [ ] All CLI commands execute without system errors
- [ ] JSON output is well-formed and complete
- [ ] Analysis completes within performance requirements (<50ms)
- [ ] Missing dependency scenarios are handled gracefully
- [ ] Remediation recommendations are actionable
- [ ] Integration with existing project workflows is seamless