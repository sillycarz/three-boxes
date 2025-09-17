"""
Validator for system-level components and dependencies.

Handles validation of system requirements like Python interpreter,
system libraries, and OS-level dependencies.
"""

import platform
import subprocess
import sys
import time
from typing import Dict, List, Optional

from ..models import (
    ComponentInfo, ComponentType, ComponentStatus,
    ValidationDetails, VersionInfo
)


class SystemComponentValidator:
    """Validates system-level dependencies and components."""
    
    def __init__(self, timeout: float = 10.0):
        """Initialize validator with timeout for system calls."""
        self.timeout = timeout
    
    def validate(self, component_name: str, version_requirement: str = None) -> ComponentInfo:
        """
        Validate a system component.
        
        Args:
            component_name: Name of system component (e.g., "python", "git")
            version_requirement: Optional version requirement
            
        Returns:
            ComponentInfo with validation results
        """
        start_time = time.perf_counter()
        
        try:
            if component_name.lower() == "python":
                return self._validate_python_interpreter(version_requirement, start_time)
            elif component_name.lower() in ["git"]:
                return self._validate_command_line_tool(component_name, version_requirement, start_time)
            else:
                return self._validate_generic_system_component(component_name, version_requirement, start_time)
                
        except Exception as e:
            return self._create_error_result(component_name, str(e), start_time)
    
    def _validate_python_interpreter(self, version_requirement: str, start_time: float) -> ComponentInfo:
        """Validate Python interpreter version."""
        try:
            python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
            
            is_compatible = True
            if version_requirement:
                is_compatible = self._check_version_compatibility(python_version, version_requirement)
            
            duration = time.perf_counter() - start_time
            
            version_info = None
            if version_requirement:
                version_info = VersionInfo(
                    installed_version=python_version,
                    required_version=version_requirement,
                    is_compatible=is_compatible,
                    version_constraint=version_requirement
                )
            
            status = ComponentStatus.AVAILABLE if is_compatible else ComponentStatus.VERSION_CONFLICT
            remediation = []
            if not is_compatible:
                remediation = [
                    f"Upgrade Python: current {python_version}, required {version_requirement}",
                    "Consider using pyenv or conda for Python version management"
                ]
            
            return ComponentInfo(
                name="python",
                component_type=ComponentType.SYSTEM_DEPENDENCY,
                status=status,
                validation_details=ValidationDetails(
                    validation_method="sys.version_info",
                    performance_metrics={"validation_time": duration},
                    additional_info={
                        "platform": platform.platform(),
                        "python_implementation": platform.python_implementation()
                    }
                ),
                version_info=version_info,
                remediation_steps=remediation
            )
            
        except Exception as e:
            return self._create_error_result("python", str(e), start_time)
    
    def _validate_command_line_tool(self, tool_name: str, version_requirement: str, start_time: float) -> ComponentInfo:
        """Validate command-line tool availability."""
        try:
            # Check if command exists
            result = subprocess.run(
                [tool_name, "--version"],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            duration = time.perf_counter() - start_time
            
            if result.returncode == 0:
                # Tool available, try to extract version
                version_output = result.stdout + result.stderr
                installed_version = self._extract_version_from_output(version_output)
                
                is_compatible = True
                if version_requirement and installed_version:
                    is_compatible = self._check_version_compatibility(installed_version, version_requirement)
                
                version_info = None
                if version_requirement:
                    version_info = VersionInfo(
                        installed_version=installed_version,
                        required_version=version_requirement,
                        is_compatible=is_compatible,
                        version_constraint=version_requirement
                    )
                
                status = ComponentStatus.AVAILABLE if is_compatible else ComponentStatus.VERSION_CONFLICT
                remediation = []
                if not is_compatible:
                    remediation = [f"Update {tool_name} to meet requirement: {version_requirement}"]
                
                return ComponentInfo(
                    name=tool_name,
                    component_type=ComponentType.SYSTEM_DEPENDENCY,
                    status=status,
                    validation_details=ValidationDetails(
                        validation_method="subprocess_version_check",
                        performance_metrics={"validation_time": duration},
                        additional_info={"version_output": version_output.strip()[:200]}
                    ),
                    version_info=version_info,
                    remediation_steps=remediation
                )
            else:
                # Tool not found or error
                return ComponentInfo(
                    name=tool_name,
                    component_type=ComponentType.SYSTEM_DEPENDENCY,
                    status=ComponentStatus.MISSING,
                    validation_details=ValidationDetails(
                        validation_method="subprocess_version_check",
                        error_message=f"Command failed: {result.stderr}",
                        performance_metrics={"validation_time": duration}
                    ),
                    remediation_steps=[f"Install {tool_name} system package"]
                )
                
        except subprocess.TimeoutExpired:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=tool_name,
                component_type=ComponentType.SYSTEM_DEPENDENCY,
                status=ComponentStatus.ERROR,
                validation_details=ValidationDetails(
                    validation_method="subprocess_version_check",
                    error_message=f"Command timeout after {self.timeout}s",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Check {tool_name} installation and system performance"]
            )
            
        except FileNotFoundError:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=tool_name,
                component_type=ComponentType.SYSTEM_DEPENDENCY,
                status=ComponentStatus.MISSING,
                validation_details=ValidationDetails(
                    validation_method="subprocess_version_check",
                    error_message=f"Command not found: {tool_name}",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Install {tool_name}"]
            )
    
    def _validate_generic_system_component(self, component_name: str, 
                                         version_requirement: str, start_time: float) -> ComponentInfo:
        """Validate generic system component."""
        duration = time.perf_counter() - start_time
        
        # For generic components, we can only do basic checks
        environment_info = {
            "platform": platform.system(),
            "platform_version": platform.release(),
            "architecture": platform.machine()
        }
        
        return ComponentInfo(
            name=component_name,
            component_type=ComponentType.SYSTEM_DEPENDENCY,
            status=ComponentStatus.UNKNOWN,
            validation_details=ValidationDetails(
                validation_method="basic_system_info",
                performance_metrics={"validation_time": duration},
                additional_info=environment_info
            ),
            remediation_steps=[f"Manually verify {component_name} installation"]
        )
    
    def _extract_version_from_output(self, output: str) -> Optional[str]:
        """Extract version string from command output."""
        import re
        
        # Common version patterns
        patterns = [
            r'(\d+\.\d+\.\d+)',  # x.y.z
            r'(\d+\.\d+)',       # x.y
            r'v(\d+\.\d+\.\d+)', # vx.y.z
        ]
        
        for pattern in patterns:
            match = re.search(pattern, output)
            if match:
                return match.group(1)
        
        return None
    
    def _check_version_compatibility(self, installed: str, requirement: str) -> bool:
        """Check if installed version meets requirement."""
        try:
            # Simple version checking
            def parse_version(version_str):
                try:
                    return tuple(int(x) for x in version_str.split('.'))
                except:
                    return (0, 0, 0)
            
            if requirement.startswith(">="):
                required = parse_version(requirement[2:])
                return parse_version(installed) >= required
            elif requirement.startswith("=="):
                required = parse_version(requirement[2:])
                return parse_version(installed) == required
            elif requirement.startswith(">"):
                required = parse_version(requirement[1:])
                return parse_version(installed) > required
            else:
                # Default to >= for bare version
                required = parse_version(requirement)
                return parse_version(installed) >= required
                
        except Exception:
            # If parsing fails, assume compatible
            return True
    
    def _create_error_result(self, component_name: str, error_msg: str, start_time: float) -> ComponentInfo:
        """Create ComponentInfo for validation error."""
        duration = time.perf_counter() - start_time
        
        return ComponentInfo(
            name=component_name,
            component_type=ComponentType.SYSTEM_DEPENDENCY,
            status=ComponentStatus.ERROR,
            validation_details=ValidationDetails(
                validation_method="system_check",
                error_message=error_msg,
                performance_metrics={"validation_time": duration}
            ),
            remediation_steps=[f"Check {component_name} installation and system configuration"]
        )