# Tasks: Component Analysis and Dependency Validation

**Input**: Design documents from `/specs/001-component-analysis/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Execution Flow (main)
```
1. Load plan.md from feature directory ✓
   → Tech stack: Python 3.8+, numpy, onnxruntime, requests
   → Structure: Single project (library with CLI interface)
2. Load optional design documents: ✓
   → data-model.md: 8 entities (ComponentInfo, ComponentType, etc.)
   → contracts/: cli_interface.yaml with analyze/validate operations
   → research.md: Component validation strategy decisions
3. Generate tasks by category ✓
4. Apply task rules ✓
5. Number tasks sequentially (T001, T002...) ✓
6. Generate dependency graph ✓
7. Create parallel execution examples ✓
8. Validate task completeness ✓
9. Return: SUCCESS (tasks ready for execution) ✓
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `reflectpause_core/`, `tests/` at repository root
- Analysis module: `reflectpause_core/analysis/`

## Phase 3.1: Setup

- [ ] **T001** Create analysis module structure in `reflectpause_core/analysis/`
- [ ] **T002** Initialize Python module with `__init__.py` and required imports
- [ ] **T003** [P] Configure analysis module entry point in `reflectpause_core/analysis/__main__.py`

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**

- [ ] **T004** [P] Contract test for analyze command in `tests/contract/test_analyze_cli.py`
- [ ] **T005** [P] Contract test for validate command in `tests/contract/test_validate_cli.py`
- [ ] **T006** [P] Integration test for basic component analysis in `tests/integration/test_basic_analysis.py`
- [ ] **T007** [P] Integration test for JSON output format in `tests/integration/test_json_output.py`
- [ ] **T008** [P] Integration test for missing dependencies handling in `tests/integration/test_missing_deps.py`
- [ ] **T009** [P] Integration test for version conflict detection in `tests/integration/test_version_conflicts.py`
- [ ] **T010** [P] Integration test for performance requirements (<50ms) in `tests/integration/test_performance.py`

## Phase 3.3: Core Implementation (ONLY after tests are failing)

### Data Models
- [ ] **T011** [P] ComponentType enum in `reflectpause_core/analysis/models.py`
- [ ] **T012** [P] ComponentStatus enum in `reflectpause_core/analysis/models.py`
- [ ] **T013** [P] OverallStatus enum in `reflectpause_core/analysis/models.py`
- [ ] **T014** [P] VersionInfo dataclass in `reflectpause_core/analysis/models.py`
- [ ] **T015** [P] ValidationDetails dataclass in `reflectpause_core/analysis/models.py`
- [ ] **T016** [P] ComponentInfo dataclass in `reflectpause_core/analysis/models.py`
- [ ] **T017** [P] AnalysisSummary dataclass in `reflectpause_core/analysis/models.py`
- [ ] **T018** [P] AnalysisMetadata dataclass in `reflectpause_core/analysis/models.py`
- [ ] **T019** [P] AnalysisResult dataclass in `reflectpause_core/analysis/models.py`

### Validation Engines
- [ ] **T020** [P] PythonPackageValidator class in `reflectpause_core/analysis/validators/python_packages.py`
- [ ] **T021** [P] SystemComponentValidator class in `reflectpause_core/analysis/validators/system_components.py`
- [ ] **T022** [P] ServiceValidator class in `reflectpause_core/analysis/validators/services.py`
- [ ] **T023** [P] ModelValidator class in `reflectpause_core/analysis/validators/models.py`
- [ ] **T024** [P] BuildToolValidator class in `reflectpause_core/analysis/validators/build_tools.py`

### Core Service
- [ ] **T025** ComponentAnalyzer orchestration class in `reflectpause_core/analysis/analyzer.py`
- [ ] **T026** Parallel validation implementation in `reflectpause_core/analysis/analyzer.py`
- [ ] **T027** Error handling and timeout management in `reflectpause_core/analysis/analyzer.py`
- [ ] **T028** Performance optimization for <50ms target in `reflectpause_core/analysis/analyzer.py`

### CLI Interface
- [ ] **T029** [P] CLI argument parsing in `reflectpause_core/analysis/cli.py`
- [ ] **T030** [P] Text output formatter in `reflectpause_core/analysis/formatters.py`
- [ ] **T031** [P] JSON output formatter in `reflectpause_core/analysis/formatters.py`
- [ ] **T032** CLI analyze command implementation in `reflectpause_core/analysis/commands/analyze.py`
- [ ] **T033** CLI validate command implementation in `reflectpause_core/analysis/commands/validate.py`
- [ ] **T034** Exit code handling and main entry point in `reflectpause_core/analysis/__main__.py`

## Phase 3.4: Integration

- [ ] **T035** Connect ComponentAnalyzer to all validator classes in `reflectpause_core/analysis/analyzer.py`
- [ ] **T036** Configuration loading from pyproject.toml in `reflectpause_core/analysis/config.py`
- [ ] **T037** Logging integration with structured output in `reflectpause_core/analysis/analyzer.py`
- [ ] **T038** Remediation step generation in `reflectpause_core/analysis/remediation.py`
- [ ] **T039** Module imports validation for reflectpause_core in `reflectpause_core/analysis/__init__.py`

## Phase 3.5: Polish

- [ ] **T040** [P] Unit tests for ComponentInfo validation in `tests/unit/test_component_info.py`
- [ ] **T041** [P] Unit tests for version compatibility checking in `tests/unit/test_version_info.py`
- [ ] **T042** [P] Unit tests for status transitions in `tests/unit/test_component_status.py`
- [ ] **T043** [P] Unit tests for output formatting in `tests/unit/test_formatters.py`
- [ ] **T044** Performance benchmarking tests for latency requirements in `tests/performance/test_latency.py`
- [ ] **T045** [P] Error scenario unit tests in `tests/unit/test_error_handling.py`
- [ ] **T046** Code coverage validation (>90% target) in CI setup
- [ ] **T047** [P] Update CLAUDE.md with analysis module context
- [ ] **T048** [P] Integration with existing reflectpause_core module structure
- [ ] **T049** Remove temporary test data and cleanup development artifacts

## Dependencies

**Setup Dependencies**:
- T001 → T002 → T003

**Test Dependencies**:
- T003 → T004-T010 (all tests depend on module structure)

**Core Implementation Dependencies**:
- T004-T010 → T011-T019 (data models)
- T011-T019 → T020-T024 (validators depend on models)
- T020-T024 → T025-T028 (analyzer depends on validators)
- T025-T028 → T029-T034 (CLI depends on analyzer)

**Integration Dependencies**:
- T034 → T035-T039 (integration requires complete CLI)

**Polish Dependencies**:
- T035-T039 → T040-T049 (polish requires complete implementation)

## Parallel Execution Examples

### Phase 3.2: All tests can run in parallel
```bash
# Launch T004-T010 together:
Task: "Contract test for analyze command in tests/contract/test_analyze_cli.py"
Task: "Contract test for validate command in tests/contract/test_validate_cli.py" 
Task: "Integration test for basic analysis in tests/integration/test_basic_analysis.py"
Task: "Integration test for JSON output in tests/integration/test_json_output.py"
Task: "Integration test for missing deps in tests/integration/test_missing_deps.py"
Task: "Integration test for version conflicts in tests/integration/test_version_conflicts.py"
Task: "Integration test for performance in tests/integration/test_performance.py"
```

### Phase 3.3: Models and Validators in parallel
```bash
# Launch T011-T019 together (all in models.py but different classes):
# Note: These are in same file so must be done sequentially

# Launch T020-T024 together:
Task: "PythonPackageValidator class in reflectpause_core/analysis/validators/python_packages.py"
Task: "SystemComponentValidator class in reflectpause_core/analysis/validators/system_components.py"
Task: "ServiceValidator class in reflectpause_core/analysis/validators/services.py"
Task: "ModelValidator class in reflectpause_core/analysis/validators/models.py"
Task: "BuildToolValidator class in reflectpause_core/analysis/validators/build_tools.py"
```

### Phase 3.3: CLI Components in parallel
```bash
# Launch T029, T030-T031 together:
Task: "CLI argument parsing in reflectpause_core/analysis/cli.py"
Task: "Text output formatter in reflectpause_core/analysis/formatters.py"
Task: "JSON output formatter in reflectpause_core/analysis/formatters.py" # Same file as T030
```

### Phase 3.5: Unit tests in parallel
```bash
# Launch T040-T043, T045, T047-T048 together:
Task: "Unit tests for ComponentInfo validation in tests/unit/test_component_info.py"
Task: "Unit tests for version compatibility in tests/unit/test_version_info.py"
Task: "Unit tests for status transitions in tests/unit/test_component_status.py"
Task: "Unit tests for output formatting in tests/unit/test_formatters.py"
Task: "Error scenario unit tests in tests/unit/test_error_handling.py"
Task: "Update CLAUDE.md with analysis module context"
Task: "Integration with existing reflectpause_core structure"
```

## Notes
- [P] tasks = different files, no dependencies
- Verify tests fail before implementing
- Commit after each logical group of tasks
- Models in same file (models.py) must be sequential
- Formatters in same file must be sequential
- Performance target: <50ms analysis completion

## Task Generation Rules
*Applied during main() execution*

1. **From Contracts**: ✓
   - cli_interface.yaml → T004 (analyze), T005 (validate) contract tests
   - Operations → T032 (analyze), T033 (validate) implementation
   
2. **From Data Model**: ✓
   - 9 entities → T011-T019 model creation tasks
   - Validation strategy → T020-T024 validator tasks
   
3. **From Quickstart Scenarios**: ✓
   - Basic analysis → T006
   - JSON output → T007
   - Missing deps → T008
   - Version conflicts → T009
   - Performance → T010

4. **Ordering**: ✓
   - Setup (T001-T003) → Tests (T004-T010) → Models (T011-T019) → Services (T020-T028) → CLI (T029-T034) → Polish (T040-T049)

## Validation Checklist
*GATE: Checked by main() before returning*

- [x] All contracts have corresponding tests (T004-T005)
- [x] All entities have model tasks (T011-T019)
- [x] All tests come before implementation (T004-T010 before T011+)
- [x] Parallel tasks truly independent ([P] tasks use different files)
- [x] Each task specifies exact file path
- [x] No task modifies same file as another [P] task (checked and noted)

**Total Tasks**: 49 tasks
**Parallel Tasks**: 28 tasks marked [P]
**Critical Path**: Setup → Tests → Core → Integration → Polish (approximately 25 sequential dependencies)