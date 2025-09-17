# Data Model: Component Analysis System

**Feature**: 001-component-analysis  
**Date**: 2025-09-17  
**Source**: Functional requirements FR-001 through FR-007

## Core Entities

### ComponentInfo
**Purpose**: Represents a single component (dependency, service, or system requirement) and its validation status.

**Attributes**:
- `name: str` - Component identifier (e.g., "onnxruntime", "python")
- `component_type: ComponentType` - Classification of component type
- `status: ComponentStatus` - Current availability status
- `version_info: VersionInfo` - Version-related information
- `validation_details: ValidationDetails` - Detailed validation results
- `remediation_steps: List[str]` - Actions to resolve issues

**Validation Rules**:
- Name must be non-empty string
- Status must be valid ComponentStatus enum value
- Version info required for versioned components
- Remediation steps required when status indicates failure

**State Transitions**:
- UNKNOWN → CHECKING → {AVAILABLE, MISSING, ERROR}
- Status transitions are unidirectional during single analysis run

### ComponentType (Enum)
**Purpose**: Categorizes different types of components for appropriate validation strategies.

**Values**:
- `PYTHON_PACKAGE` - pip-installable Python packages
- `SYSTEM_DEPENDENCY` - System-level requirements (Python interpreter, system libraries)
- `EXTERNAL_SERVICE` - Network-accessible services (APIs, databases)
- `MODEL_FILE` - ONNX models or other data files
- `BUILD_TOOL` - Development and build utilities

### ComponentStatus (Enum)
**Purpose**: Represents the availability status of a component.

**Values**:
- `AVAILABLE` - Component is present and functional
- `MISSING` - Component is not installed/available
- `VERSION_CONFLICT` - Component present but wrong version
- `ERROR` - Validation failed due to system error
- `UNKNOWN` - Status not yet determined
- `CHECKING` - Validation in progress

### VersionInfo
**Purpose**: Encapsulates version-related information for components.

**Attributes**:
- `installed_version: Optional[str]` - Currently installed version
- `required_version: str` - Version requirement specification
- `is_compatible: bool` - Whether installed version meets requirements
- `version_constraint: str` - Constraint format (e.g., ">=1.12.0")

**Validation Rules**:
- Required version must follow semantic versioning patterns
- Compatibility check required when both versions present

### ValidationDetails
**Purpose**: Contains detailed information about the validation process and results.

**Attributes**:
- `validation_method: str` - How validation was performed
- `error_message: Optional[str]` - Error details if validation failed
- `performance_metrics: Dict[str, float]` - Timing and performance data
- `additional_info: Dict[str, Any]` - Component-specific validation data

### AnalysisResult
**Purpose**: Aggregates results from analyzing multiple components.

**Attributes**:
- `components: List[ComponentInfo]` - Individual component results
- `summary: AnalysisSummary` - High-level analysis statistics
- `recommendations: List[str]` - Prioritized remediation actions
- `analysis_metadata: AnalysisMetadata` - Context about the analysis run

**Relationships**:
- Contains multiple ComponentInfo entities
- References single AnalysisSummary
- References single AnalysisMetadata

### AnalysisSummary
**Purpose**: Provides aggregate statistics across all analyzed components.

**Attributes**:
- `total_components: int` - Total number of components analyzed
- `available_count: int` - Components with AVAILABLE status
- `missing_count: int` - Components with MISSING status
- `error_count: int` - Components with ERROR status
- `overall_status: OverallStatus` - Combined health status

**Validation Rules**:
- Counts must sum to total_components
- All counts must be non-negative
- Overall status derived from component status distribution

### OverallStatus (Enum)
**Purpose**: High-level health assessment of all components.

**Values**:
- `HEALTHY` - All critical components available
- `DEGRADED` - Some optional components missing
- `CRITICAL` - Critical components missing
- `ERROR` - System errors prevent full analysis

### AnalysisMetadata
**Purpose**: Contextual information about the analysis execution.

**Attributes**:
- `timestamp: datetime` - When analysis was performed
- `analysis_duration: float` - Total execution time in seconds
- `environment_info: Dict[str, str]` - Python version, OS, etc.
- `analysis_scope: List[ComponentType]` - Which component types were checked

## Entity Relationships

```
AnalysisResult
├── summary: AnalysisSummary
├── metadata: AnalysisMetadata
└── components: List[ComponentInfo]
    ├── component_type: ComponentType
    ├── status: ComponentStatus
    ├── version_info: VersionInfo
    └── validation_details: ValidationDetails
```

## Data Flow

1. **Input**: Project configuration files (pyproject.toml, requirements.txt)
2. **Processing**: ComponentAnalyzer creates ComponentInfo entities
3. **Validation**: Each component validated according to its type
4. **Aggregation**: Results combined into AnalysisResult
5. **Output**: Structured data for CLI or JSON formatting

## Persistence

**Approach**: No persistent storage required - analysis results are generated on-demand and returned immediately.

**Serialization**: All entities must support JSON serialization for CLI output formatting.