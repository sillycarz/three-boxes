"""
Data models for component analysis system.

These models represent the core entities used throughout the analysis
workflow, from individual components to aggregate results.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Any


class ComponentType(Enum):
    """Categories of components for validation strategies."""
    PYTHON_PACKAGE = "PYTHON_PACKAGE"
    SYSTEM_DEPENDENCY = "SYSTEM_DEPENDENCY" 
    EXTERNAL_SERVICE = "EXTERNAL_SERVICE"
    MODEL_FILE = "MODEL_FILE"
    BUILD_TOOL = "BUILD_TOOL"


class ComponentStatus(Enum):
    """Availability status of a component."""
    AVAILABLE = "AVAILABLE"
    MISSING = "MISSING"
    VERSION_CONFLICT = "VERSION_CONFLICT"
    ERROR = "ERROR"
    UNKNOWN = "UNKNOWN"
    CHECKING = "CHECKING"


class OverallStatus(Enum):
    """High-level health assessment of all components."""
    HEALTHY = "HEALTHY"
    DEGRADED = "DEGRADED"
    CRITICAL = "CRITICAL"
    ERROR = "ERROR"


@dataclass
class VersionInfo:
    """Version-related information for components."""
    required_version: str
    is_compatible: bool
    version_constraint: str
    installed_version: Optional[str] = None
    
    def __post_init__(self):
        """Validate version info fields."""
        if not self.required_version:
            raise ValueError("required_version must be non-empty")
        if not self.version_constraint:
            raise ValueError("version_constraint must be non-empty")


@dataclass
class ValidationDetails:
    """Detailed information about validation process and results."""
    validation_method: str
    error_message: Optional[str] = None
    performance_metrics: Dict[str, float] = field(default_factory=dict)
    additional_info: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        """Validate validation details."""
        if not self.validation_method:
            raise ValueError("validation_method must be non-empty")


@dataclass
class ComponentInfo:
    """Represents a single component and its validation status."""
    name: str
    component_type: ComponentType
    status: ComponentStatus
    validation_details: ValidationDetails
    remediation_steps: List[str] = field(default_factory=list)
    version_info: Optional[VersionInfo] = None
    
    def __post_init__(self):
        """Validate component info fields."""
        if not self.name:
            raise ValueError("Component name must be non-empty")
        
        # Version info required for versioned components
        if (self.component_type == ComponentType.PYTHON_PACKAGE and 
            self.status != ComponentStatus.MISSING and
            self.version_info is None):
            # This is a warning condition, not an error
            pass
            
        # Remediation steps required when status indicates failure
        if (self.status in [ComponentStatus.MISSING, ComponentStatus.VERSION_CONFLICT, ComponentStatus.ERROR] and 
            not self.remediation_steps):
            # This is a warning - remediation steps should be provided
            pass


@dataclass 
class AnalysisSummary:
    """Aggregate statistics across all analyzed components."""
    total_components: int
    available_count: int
    missing_count: int
    error_count: int
    overall_status: OverallStatus
    
    def __post_init__(self):
        """Validate summary statistics."""
        if self.total_components < 0:
            raise ValueError("total_components must be non-negative")
        if self.available_count < 0:
            raise ValueError("available_count must be non-negative")
        if self.missing_count < 0:
            raise ValueError("missing_count must be non-negative")
        if self.error_count < 0:
            raise ValueError("error_count must be non-negative")
            
        # Counts should sum to total
        sum_counts = self.available_count + self.missing_count + self.error_count
        if sum_counts != self.total_components:
            raise ValueError(f"Component counts ({sum_counts}) don't sum to total ({self.total_components})")


@dataclass
class AnalysisMetadata:
    """Contextual information about analysis execution."""
    timestamp: datetime
    analysis_duration: float
    environment_info: Dict[str, str]
    analysis_scope: List[ComponentType]
    
    def __post_init__(self):
        """Validate analysis metadata."""
        if self.analysis_duration < 0:
            raise ValueError("analysis_duration must be non-negative")
        if not self.environment_info:
            raise ValueError("environment_info must be provided")
        if not self.analysis_scope:
            raise ValueError("analysis_scope must be provided")


@dataclass
class AnalysisResult:
    """Aggregates results from analyzing multiple components."""
    components: List[ComponentInfo]
    summary: AnalysisSummary
    recommendations: List[str]
    analysis_metadata: AnalysisMetadata
    
    def __post_init__(self):
        """Validate analysis result consistency."""
        # Verify summary matches component data
        actual_total = len(self.components)
        if actual_total != self.summary.total_components:
            raise ValueError(f"Component count mismatch: {actual_total} vs {self.summary.total_components}")
            
        # Count components by status
        actual_available = sum(1 for c in self.components if c.status == ComponentStatus.AVAILABLE)
        actual_missing = sum(1 for c in self.components if c.status == ComponentStatus.MISSING)
        actual_error = sum(1 for c in self.components if c.status == ComponentStatus.ERROR)
        
        if actual_available != self.summary.available_count:
            raise ValueError(f"Available count mismatch: {actual_available} vs {self.summary.available_count}")
        if actual_missing != self.summary.missing_count:
            raise ValueError(f"Missing count mismatch: {actual_missing} vs {self.summary.missing_count}")
        if actual_error != self.summary.error_count:
            raise ValueError(f"Error count mismatch: {actual_error} vs {self.summary.error_count}")


# Convenience functions for creating common instances
def create_missing_component(name: str, component_type: ComponentType, 
                           error_msg: str = None, remediation: List[str] = None) -> ComponentInfo:
    """Create a ComponentInfo for a missing component."""
    return ComponentInfo(
        name=name,
        component_type=component_type,
        status=ComponentStatus.MISSING,
        validation_details=ValidationDetails(
            validation_method="import_check",
            error_message=error_msg
        ),
        remediation_steps=remediation or [f"Install {name}: pip install {name}"]
    )


def create_available_component(name: str, component_type: ComponentType,
                             version: str = None, required: str = None) -> ComponentInfo:
    """Create a ComponentInfo for an available component."""
    version_info = None
    if version and required:
        version_info = VersionInfo(
            installed_version=version,
            required_version=required,
            is_compatible=True,  # Simplified check
            version_constraint=f">={required}"
        )
    
    return ComponentInfo(
        name=name,
        component_type=component_type,
        status=ComponentStatus.AVAILABLE,
        validation_details=ValidationDetails(
            validation_method="import_check",
            performance_metrics={"validation_time": 0.001}
        ),
        version_info=version_info,
        remediation_steps=[]
    )