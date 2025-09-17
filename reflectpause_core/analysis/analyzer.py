"""
Core component analyzer that orchestrates validation across all component types.

The ComponentAnalyzer coordinates multiple validators to provide comprehensive
analysis of project dependencies and system requirements.
"""

import asyncio
import platform
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from typing import Dict, List, Optional

from .models import (
    ComponentInfo, ComponentType, ComponentStatus, OverallStatus,
    AnalysisResult, AnalysisSummary, AnalysisMetadata, ValidationDetails
)
from .validators.python_packages import PythonPackageValidator
from .validators.system_components import SystemComponentValidator
from .validators.services import ServiceValidator
from .validators.models import ModelValidator
from .validators.build_tools import BuildToolValidator


class ComponentAnalyzer:
    """Main analyzer class that orchestrates component validation."""
    
    def __init__(self, timeout: float = 30.0, max_workers: int = 4):
        """
        Initialize analyzer with configuration.
        
        Args:
            timeout: Maximum time for analysis operations
            max_workers: Maximum concurrent validation workers
        """
        self.timeout = timeout
        self.max_workers = max_workers
        
        # Initialize validators
        self.python_validator = PythonPackageValidator(timeout=5.0)
        self.system_validator = SystemComponentValidator(timeout=10.0)
        self.service_validator = ServiceValidator(timeout=10.0)
        self.model_validator = ModelValidator()
        self.build_tool_validator = BuildToolValidator(timeout=10.0)
        
        # Core dependencies from project configuration
        self.core_dependencies = {
            "numpy": ">=1.21.0",
            "onnxruntime": ">=1.12.0",
            "requests": ">=2.28.0"
        }
        
        # Optional development dependencies
        self.dev_dependencies = {
            "pytest": ">=7.0.0",
            "black": ">=22.0.0",
            "mypy": ">=0.991",
            "flake8": ">=5.0.0"
        }
    
    def analyze(self, include_optional: bool = False, parallel: bool = True,
                include_test_missing: bool = False) -> AnalysisResult:
        """
        Perform comprehensive component analysis.
        
        Args:
            include_optional: Include development dependencies
            parallel: Use parallel validation for performance
            include_test_missing: Include test missing components (for testing)
            
        Returns:
            Complete analysis results
        """
        start_time = time.perf_counter()
        
        # Build component list to analyze
        components_to_check = self._build_component_list(include_optional, include_test_missing)
        
        # Perform validation
        if parallel and len(components_to_check) > 1:
            component_results = self._validate_parallel(components_to_check)
        else:
            component_results = self._validate_sequential(components_to_check)
        
        # Generate analysis summary and metadata
        duration = time.perf_counter() - start_time
        summary = self._generate_summary(component_results)
        metadata = self._generate_metadata(duration, components_to_check)
        recommendations = self._generate_recommendations(component_results)
        
        return AnalysisResult(
            components=component_results,
            summary=summary,
            recommendations=recommendations,
            analysis_metadata=metadata
        )
    
    def validate_component(self, component_name: str, component_type: str) -> ComponentInfo:
        """
        Validate a single component.
        
        Args:
            component_name: Name of component to validate
            component_type: Type of component (ComponentType enum value)
            
        Returns:
            ComponentInfo with validation results
        """
        comp_type = ComponentType(component_type)
        
        if comp_type == ComponentType.PYTHON_PACKAGE:
            # Check if it's a known dependency with version requirement
            requirement = self.core_dependencies.get(component_name) or self.dev_dependencies.get(component_name)
            return self.python_validator.validate(component_name, requirement)
        elif comp_type == ComponentType.SYSTEM_DEPENDENCY:
            return self.system_validator.validate(component_name)
        elif comp_type == ComponentType.EXTERNAL_SERVICE:
            return self.service_validator.validate(component_name)
        elif comp_type == ComponentType.MODEL_FILE:
            return self.model_validator.validate(component_name)
        elif comp_type == ComponentType.BUILD_TOOL:
            return self.build_tool_validator.validate(component_name)
        else:
            # Create unknown component result
            return ComponentInfo(
                name=component_name,
                component_type=comp_type,
                status=ComponentStatus.UNKNOWN,
                validation_details=ValidationDetails(validation_method="unknown_type"),
                remediation_steps=[f"No validator available for {component_type}"]
            )
    
    def _build_component_list(self, include_optional: bool, include_test_missing: bool) -> List[Dict]:
        """Build list of components to analyze."""
        components = []
        
        # Core Python dependencies
        for name, requirement in self.core_dependencies.items():
            components.append({
                "name": name,
                "type": ComponentType.PYTHON_PACKAGE,
                "requirement": requirement,
                "critical": True
            })
        
        # System dependencies
        components.append({
            "name": "python",
            "type": ComponentType.SYSTEM_DEPENDENCY,
            "requirement": ">=3.8",
            "critical": True
        })
        
        # Optional development dependencies
        if include_optional:
            for name, requirement in self.dev_dependencies.items():
                components.append({
                    "name": name,
                    "type": ComponentType.BUILD_TOOL,
                    "requirement": requirement,
                    "critical": False
                })
        
        # Test missing components (for testing scenarios)
        if include_test_missing:
            components.append({
                "name": "missing-test-package",
                "type": ComponentType.PYTHON_PACKAGE,
                "requirement": ">=1.0.0",
                "critical": False
            })
        
        return components
    
    def _validate_parallel(self, components: List[Dict]) -> List[ComponentInfo]:
        """Validate components in parallel for performance."""
        results = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all validation tasks
            future_to_component = {}
            for component in components:
                future = executor.submit(self._validate_single_component, component)
                future_to_component[future] = component
            
            # Collect results as they complete
            for future in as_completed(future_to_component, timeout=self.timeout):
                try:
                    result = future.result()
                    results.append(result)
                except Exception as e:
                    # Handle validation errors
                    component = future_to_component[future]
                    error_result = ComponentInfo(
                        name=component["name"],
                        component_type=component["type"],
                        status=ComponentStatus.ERROR,
                        validation_details=ValidationDetails(
                            validation_method="parallel_execution",
                            error_message=str(e)
                        ),
                        remediation_steps=[f"Check {component['name']} manually"]
                    )
                    results.append(error_result)
        
        return results
    
    def _validate_sequential(self, components: List[Dict]) -> List[ComponentInfo]:
        """Validate components sequentially."""
        results = []
        for component in components:
            try:
                result = self._validate_single_component(component)
                results.append(result)
            except Exception as e:
                # Handle validation errors
                error_result = ComponentInfo(
                    name=component["name"],
                    component_type=component["type"],
                    status=ComponentStatus.ERROR,
                    validation_details=ValidationDetails(
                        validation_method="sequential_execution",
                        error_message=str(e)
                    ),
                    remediation_steps=[f"Check {component['name']} manually"]
                )
                results.append(error_result)
        
        return results
    
    def _validate_single_component(self, component: Dict) -> ComponentInfo:
        """Validate a single component using appropriate validator."""
        name = component["name"]
        comp_type = component["type"]
        requirement = component.get("requirement")
        
        if comp_type == ComponentType.PYTHON_PACKAGE:
            return self.python_validator.validate(name, requirement)
        elif comp_type == ComponentType.SYSTEM_DEPENDENCY:
            return self.system_validator.validate(name, requirement)
        elif comp_type == ComponentType.EXTERNAL_SERVICE:
            return self.service_validator.validate(name)
        elif comp_type == ComponentType.MODEL_FILE:
            return self.model_validator.validate(name)
        elif comp_type == ComponentType.BUILD_TOOL:
            return self.build_tool_validator.validate(name, requirement)
        else:
            return ComponentInfo(
                name=name,
                component_type=comp_type,
                status=ComponentStatus.UNKNOWN,
                validation_details=ValidationDetails(validation_method="unknown_type"),
                remediation_steps=[f"No validator for {comp_type}"]
            )
    
    def _generate_summary(self, components: List[ComponentInfo]) -> AnalysisSummary:
        """Generate analysis summary from component results."""
        total = len(components)
        available = sum(1 for c in components if c.status == ComponentStatus.AVAILABLE)
        missing = sum(1 for c in components if c.status == ComponentStatus.MISSING)
        errors = sum(1 for c in components if c.status == ComponentStatus.ERROR)
        conflicts = sum(1 for c in components if c.status == ComponentStatus.VERSION_CONFLICT)
        
        # Determine overall status
        if errors > 0:
            overall_status = OverallStatus.ERROR
        elif missing > 0 or conflicts > 0:
            # Check if missing/conflicts are critical
            critical_issues = sum(1 for c in components 
                                if c.status in [ComponentStatus.MISSING, ComponentStatus.VERSION_CONFLICT]
                                and c.name in self.core_dependencies)
            if critical_issues > 0:
                overall_status = OverallStatus.CRITICAL
            else:
                overall_status = OverallStatus.DEGRADED
        else:
            overall_status = OverallStatus.HEALTHY
        
        return AnalysisSummary(
            total_components=total,
            available_count=available,
            missing_count=missing + conflicts,  # Group missing and conflicts as issues
            error_count=errors,
            overall_status=overall_status
        )
    
    def _generate_metadata(self, duration: float, components: List[Dict]) -> AnalysisMetadata:
        """Generate analysis metadata."""
        environment_info = {
            "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
            "platform": platform.system(),
            "platform_version": platform.release(),
            "architecture": platform.machine()
        }
        
        analysis_scope = list(set(c["type"] for c in components))
        
        return AnalysisMetadata(
            timestamp=datetime.now(),
            analysis_duration=duration,
            environment_info=environment_info,
            analysis_scope=analysis_scope
        )
    
    def _generate_recommendations(self, components: List[ComponentInfo]) -> List[str]:
        """Generate actionable recommendations based on analysis results."""
        recommendations = []
        
        # Group issues by type
        missing_packages = [c for c in components 
                           if c.status == ComponentStatus.MISSING 
                           and c.component_type == ComponentType.PYTHON_PACKAGE]
        
        version_conflicts = [c for c in components 
                            if c.status == ComponentStatus.VERSION_CONFLICT]
        
        errors = [c for c in components if c.status == ComponentStatus.ERROR]
        
        # Generate recommendations
        if missing_packages:
            package_list = [c.name for c in missing_packages]
            if len(package_list) == 1:
                recommendations.append(f"Install missing package: pip install {package_list[0]}")
            else:
                recommendations.append(f"Install missing packages: pip install {' '.join(package_list)}")
        
        if version_conflicts:
            for component in version_conflicts:
                if component.version_info:
                    recommendations.append(
                        f"Upgrade {component.name}: pip install --upgrade '{component.name}{component.version_info.version_constraint}'"
                    )
        
        if errors:
            recommendations.append("Review error details for failed component validations")
        
        return recommendations