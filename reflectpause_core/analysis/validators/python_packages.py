"""
Validator for Python packages and dependencies.

Handles validation of pip-installable packages including version checking
and import verification.
"""

import importlib.util
import time
from typing import Optional

# Simple version checking without packaging dependency
def parse_version(version_str):
    """Simple version parser that returns tuple of integers."""
    try:
        return tuple(int(x) for x in version_str.split('.'))
    except:
        return (0, 0, 0)

def check_version_constraint(installed, constraint):
    """Simple version constraint checking."""
    try:
        if constraint.startswith(">="):
            required = parse_version(constraint[2:])
            return parse_version(installed) >= required
        elif constraint.startswith("=="):
            required = parse_version(constraint[2:])
            return parse_version(installed) == required
        elif constraint.startswith(">"):
            required = parse_version(constraint[1:])
            return parse_version(installed) > required
        else:
            # Default to >= for bare versions
            required = parse_version(constraint)
            return parse_version(installed) >= required
    except:
        return True  # If parsing fails, assume compatible

from ..models import (
    ComponentInfo, ComponentType, ComponentStatus,
    ValidationDetails, VersionInfo, create_missing_component, create_available_component
)


class PythonPackageValidator:
    """Validates Python package dependencies."""
    
    def __init__(self, timeout: float = 5.0):
        """Initialize validator with timeout for operations."""
        self.timeout = timeout
    
    def validate(self, package_name: str, requirement_spec: str = None) -> ComponentInfo:
        """
        Validate a Python package dependency.
        
        Args:
            package_name: Name of the package to validate
            requirement_spec: Version requirement (e.g., ">=1.21.0")
            
        Returns:
            ComponentInfo with validation results
        """
        start_time = time.perf_counter()
        
        try:
            # Check if package can be imported
            spec = importlib.util.find_spec(package_name)
            if spec is None:
                return self._create_missing_package(package_name, requirement_spec, start_time)
            
            # Package exists, now check version if required
            if requirement_spec:
                return self._validate_version(package_name, requirement_spec, start_time)
            else:
                return self._create_available_package(package_name, None, None, start_time)
                
        except Exception as e:
            return self._create_error_result(package_name, str(e), start_time)
    
    def _validate_version(self, package_name: str, requirement_spec: str, start_time: float) -> ComponentInfo:
        """Validate package version against requirements."""
        try:
            # Try to get installed version
            installed_version = self._get_installed_version(package_name)
            
            if installed_version is None:
                # Package exists but version unknown
                return self._create_available_package(package_name, None, requirement_spec, start_time)
            
            # Check version compatibility
            is_compatible = self._check_version_compatibility(installed_version, requirement_spec)
            
            if is_compatible:
                return self._create_available_package(package_name, installed_version, requirement_spec, start_time)
            else:
                return self._create_version_conflict(package_name, installed_version, requirement_spec, start_time)
                
        except Exception as e:
            # Version checking failed but package exists
            return self._create_available_package(package_name, None, requirement_spec, start_time, 
                                               error_msg=f"Version check failed: {e}")
    
    def _get_installed_version(self, package_name: str) -> Optional[str]:
        """Get installed version of package."""
        try:
            import pkg_resources
            distribution = pkg_resources.get_distribution(package_name)
            return distribution.version
        except:
            # Fallback methods could be added here
            return None
    
    def _check_version_compatibility(self, installed: str, requirement_spec: str) -> bool:
        """Check if installed version meets requirement specification."""
        return check_version_constraint(installed, requirement_spec)
    
    def _create_missing_package(self, package_name: str, requirement_spec: str, start_time: float) -> ComponentInfo:
        """Create ComponentInfo for missing package."""
        duration = time.perf_counter() - start_time
        
        remediation = [f"Install {package_name}: pip install {package_name}"]
        if requirement_spec:
            remediation = [f"Install {package_name}: pip install '{package_name}{requirement_spec}'"]
        
        return ComponentInfo(
            name=package_name,
            component_type=ComponentType.PYTHON_PACKAGE,
            status=ComponentStatus.MISSING,
            validation_details=ValidationDetails(
                validation_method="importlib.util.find_spec",
                error_message=f"Package '{package_name}' not found",
                performance_metrics={"validation_time": duration}
            ),
            remediation_steps=remediation
        )
    
    def _create_available_package(self, package_name: str, installed_version: str, 
                                requirement_spec: str, start_time: float, error_msg: str = None) -> ComponentInfo:
        """Create ComponentInfo for available package."""
        duration = time.perf_counter() - start_time
        
        version_info = None
        if requirement_spec:
            version_info = VersionInfo(
                installed_version=installed_version,
                required_version=requirement_spec,
                is_compatible=True,
                version_constraint=requirement_spec
            )
        
        return ComponentInfo(
            name=package_name,
            component_type=ComponentType.PYTHON_PACKAGE,
            status=ComponentStatus.AVAILABLE,
            validation_details=ValidationDetails(
                validation_method="import_check",
                error_message=error_msg,
                performance_metrics={"validation_time": duration}
            ),
            version_info=version_info,
            remediation_steps=[]
        )
    
    def _create_version_conflict(self, package_name: str, installed_version: str,
                               requirement_spec: str, start_time: float) -> ComponentInfo:
        """Create ComponentInfo for version conflict."""
        duration = time.perf_counter() - start_time
        
        version_info = VersionInfo(
            installed_version=installed_version,
            required_version=requirement_spec,
            is_compatible=False,
            version_constraint=requirement_spec
        )
        
        remediation = [
            f"Upgrade {package_name}: pip install --upgrade '{package_name}{requirement_spec}'",
            f"Current version: {installed_version}, required: {requirement_spec}"
        ]
        
        return ComponentInfo(
            name=package_name,
            component_type=ComponentType.PYTHON_PACKAGE,
            status=ComponentStatus.VERSION_CONFLICT,
            validation_details=ValidationDetails(
                validation_method="version_check",
                error_message=f"Version conflict: installed {installed_version}, required {requirement_spec}",
                performance_metrics={"validation_time": duration}
            ),
            version_info=version_info,
            remediation_steps=remediation
        )
    
    def _create_error_result(self, package_name: str, error_msg: str, start_time: float) -> ComponentInfo:
        """Create ComponentInfo for validation error."""
        duration = time.perf_counter() - start_time
        
        return ComponentInfo(
            name=package_name,
            component_type=ComponentType.PYTHON_PACKAGE,
            status=ComponentStatus.ERROR,
            validation_details=ValidationDetails(
                validation_method="import_check",
                error_message=error_msg,
                performance_metrics={"validation_time": duration}
            ),
            remediation_steps=[f"Check {package_name} installation and permissions"]
        )