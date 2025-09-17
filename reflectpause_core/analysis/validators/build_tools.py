"""
Validator for build tools and development dependencies.
"""

import subprocess
import time
from ..models import ComponentInfo, ComponentType, ComponentStatus, ValidationDetails


class BuildToolValidator:
    """Validates build tools and development dependencies."""
    
    def __init__(self, timeout: float = 10.0):
        self.timeout = timeout
    
    def validate(self, tool_name: str, version_requirement: str = None) -> ComponentInfo:
        """Validate build tool availability."""
        start_time = time.perf_counter()
        
        try:
            # Try different ways to check tool
            if tool_name in ["pytest", "black", "mypy", "flake8"]:
                return self._validate_python_tool(tool_name, version_requirement, start_time)
            else:
                return self._validate_system_tool(tool_name, version_requirement, start_time)
                
        except Exception as e:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=tool_name,
                component_type=ComponentType.BUILD_TOOL,
                status=ComponentStatus.ERROR,
                validation_details=ValidationDetails(
                    validation_method="tool_check",
                    error_message=str(e),
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Install {tool_name}"]
            )
    
    def _validate_python_tool(self, tool_name: str, version_requirement: str, start_time: float) -> ComponentInfo:
        """Validate Python-based development tool."""
        try:
            # Try importing the tool
            __import__(tool_name)
            duration = time.perf_counter() - start_time
            
            return ComponentInfo(
                name=tool_name,
                component_type=ComponentType.BUILD_TOOL,
                status=ComponentStatus.AVAILABLE,
                validation_details=ValidationDetails(
                    validation_method="python_import",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[]
            )
            
        except ImportError:
            # Try command line version
            try:
                result = subprocess.run([tool_name, "--version"], 
                                      capture_output=True, text=True, timeout=self.timeout)
                duration = time.perf_counter() - start_time
                
                if result.returncode == 0:
                    return ComponentInfo(
                        name=tool_name,
                        component_type=ComponentType.BUILD_TOOL,
                        status=ComponentStatus.AVAILABLE,
                        validation_details=ValidationDetails(
                            validation_method="command_check",
                            performance_metrics={"validation_time": duration}
                        ),
                        remediation_steps=[]
                    )
                
            except (subprocess.TimeoutExpired, FileNotFoundError):
                pass
            
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=tool_name,
                component_type=ComponentType.BUILD_TOOL,
                status=ComponentStatus.MISSING,
                validation_details=ValidationDetails(
                    validation_method="python_import",
                    error_message=f"{tool_name} not installed",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Install {tool_name}: pip install {tool_name}"]
            )
    
    def _validate_system_tool(self, tool_name: str, version_requirement: str, start_time: float) -> ComponentInfo:
        """Validate system build tool."""
        try:
            result = subprocess.run([tool_name, "--version"], 
                                  capture_output=True, text=True, timeout=self.timeout)
            duration = time.perf_counter() - start_time
            
            if result.returncode == 0:
                return ComponentInfo(
                    name=tool_name,
                    component_type=ComponentType.BUILD_TOOL,
                    status=ComponentStatus.AVAILABLE,
                    validation_details=ValidationDetails(
                        validation_method="command_check",
                        performance_metrics={"validation_time": duration}
                    ),
                    remediation_steps=[]
                )
            else:
                return ComponentInfo(
                    name=tool_name,
                    component_type=ComponentType.BUILD_TOOL,
                    status=ComponentStatus.MISSING,
                    validation_details=ValidationDetails(
                        validation_method="command_check",
                        error_message=f"Command failed: {result.stderr}",
                        performance_metrics={"validation_time": duration}
                    ),
                    remediation_steps=[f"Install {tool_name}"]
                )
                
        except FileNotFoundError:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=tool_name,
                component_type=ComponentType.BUILD_TOOL,
                status=ComponentStatus.MISSING,
                validation_details=ValidationDetails(
                    validation_method="command_check",
                    error_message=f"Command not found: {tool_name}",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Install {tool_name}"]
            )