# Tasks: Enhanced Language Support (Mandarin & Spanish)

**Input**: Design documents from `/specs/002-i18n-language-support/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → Extract: Python 3.8+, reflectpause_core library, JSON locale files
   → Structure: Single project enhancement
2. Load design documents:
   → data-model.md: RegionalLocale, CulturalContext, UserLanguagePreference entities
   → contracts/: 5 enhanced API endpoints  
   → research.md: Regional variants focus (es-MX, zh-TW, zh-CN)
   → quickstart.md: 10 integration test scenarios
3. Generate tasks by category:
   → Setup: Regional locale structure, enhanced API modules
   → Tests: Contract tests for 5 endpoints, integration tests for scenarios
   → Core: Model classes, enhanced generation functions, preference system
   → Integration: Cultural validation, performance optimization
   → Polish: Quality metrics, backward compatibility validation
4. Apply task rules:
   → Different files = [P] parallel execution
   → Enhancement of existing system (reflectpause_core)
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001-T035)
6. Target: <100ms locale loading, <200ms total performance
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Paths assume existing reflectpause_core structure

## Phase 3.1: Setup
- [ ] T001 Create regional locale directory structure in reflectpause_core/prompts/locales/regional/
- [ ] T002 Initialize enhanced language module reflectpause_core/i18n/__init__.py
- [ ] T003 [P] Configure cultural validation tools and quality metrics framework

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**

### Contract Tests (API Endpoints)
- [ ] T004 [P] Contract test generate_prompt_with_region in tests/contract/test_enhanced_prompt_generation.py
- [ ] T005 [P] Contract test set_user_language_preference in tests/contract/test_user_preferences.py
- [ ] T006 [P] Contract test get_available_regional_locales in tests/contract/test_regional_locales.py
- [ ] T007 [P] Contract test detect_language_enhanced in tests/contract/test_enhanced_detection.py
- [ ] T008 [P] Contract test validate_cultural_context in tests/contract/test_cultural_validation.py

### Integration Tests (Quickstart Scenarios)
- [ ] T009 [P] Integration test regional locale variants in tests/integration/test_regional_variants.py
- [ ] T010 [P] Integration test cultural context application in tests/integration/test_cultural_context.py
- [ ] T011 [P] Integration test user preference persistence in tests/integration/test_preference_persistence.py
- [ ] T012 [P] Integration test enhanced language detection in tests/integration/test_enhanced_detection.py
- [ ] T013 [P] Integration test cultural appropriateness validation in tests/integration/test_cultural_validation.py
- [ ] T014 [P] Integration test Discord bot language switching in tests/integration/test_discord_integration.py
- [ ] T015 [P] Integration test CLI multilingual support in tests/integration/test_cli_multilingual.py
- [ ] T016 [P] Integration test performance validation in tests/integration/test_performance_requirements.py
- [ ] T017 [P] Integration test translation quality verification in tests/integration/test_translation_quality.py
- [ ] T018 [P] Integration test backward compatibility in tests/integration/test_backward_compatibility.py

## Phase 3.3: Core Implementation (ONLY after tests are failing)

### Data Models
- [ ] T019 [P] RegionalLocale model in reflectpause_core/i18n/models/regional_locale.py
- [ ] T020 [P] CulturalContext model in reflectpause_core/i18n/models/cultural_context.py
- [ ] T021 [P] UserLanguagePreference model in reflectpause_core/i18n/models/user_preferences.py
- [ ] T022 [P] LanguageQualityMetric model in reflectpause_core/i18n/models/quality_metrics.py
- [ ] T023 [P] FormalityLevel, ApproachStyle, DirectnessLevel enums in reflectpause_core/i18n/models/enums.py

### Enhanced Language Functions
- [ ] T024 generate_prompt_enhanced function in reflectpause_core/i18n/enhanced_generator.py
- [ ] T025 detect_language_enhanced function in reflectpause_core/i18n/enhanced_detector.py
- [ ] T026 User preference management functions in reflectpause_core/i18n/preference_manager.py
- [ ] T027 Cultural context validation functions in reflectpause_core/i18n/cultural_validator.py
- [ ] T028 Regional locale management functions in reflectpause_core/i18n/regional_manager.py

### Locale Data Files
- [ ] T029 [P] Mexican Spanish (es-MX) locale file in reflectpause_core/prompts/locales/regional/es-MX.json
- [ ] T030 [P] Traditional Chinese (zh-TW) locale file in reflectpause_core/prompts/locales/regional/zh-TW.json
- [ ] T031 [P] Simplified Chinese (zh-CN) locale file in reflectpause_core/prompts/locales/regional/zh-CN.json

## Phase 3.4: Integration
- [ ] T032 Integrate enhanced functions with existing reflectpause_core.generate_prompt()
- [ ] T033 Update Discord bot integration for regional locale support
- [ ] T034 Enhance CLI with multilingual help and regional options

## Phase 3.5: Polish
- [ ] T035 [P] Performance optimization to maintain <100ms locale loading requirement
- [ ] T036 [P] Quality metrics tracking system implementation
- [ ] T037 [P] Cultural appropriateness validation with native speaker framework
- [ ] T038 [P] Update documentation with enhanced language features
- [ ] T039 Backward compatibility validation with existing 14-language system
- [ ] T040 Execute complete quickstart.md validation

## Dependencies
- Setup (T001-T003) before tests
- All contract tests (T004-T008) before implementation (T019-T034)
- All integration tests (T009-T018) before implementation
- Models (T019-T023) before services (T024-T028)
- Locale files (T029-T031) before integration (T032-T034)
- Implementation complete before polish (T035-T040)

## Parallel Example
```
# Phase 3.2: Launch all contract tests together:
Task: "Contract test generate_prompt_with_region in tests/contract/test_enhanced_prompt_generation.py"
Task: "Contract test set_user_language_preference in tests/contract/test_user_preferences.py"
Task: "Contract test get_available_regional_locales in tests/contract/test_regional_locales.py"
Task: "Contract test detect_language_enhanced in tests/contract/test_enhanced_detection.py"
Task: "Contract test validate_cultural_context in tests/contract/test_cultural_validation.py"

# Phase 3.3: Launch all model creation together:
Task: "RegionalLocale model in reflectpause_core/i18n/models/regional_locale.py"
Task: "CulturalContext model in reflectpause_core/i18n/models/cultural_context.py"
Task: "UserLanguagePreference model in reflectpause_core/i18n/models/user_preferences.py"
Task: "LanguageQualityMetric model in reflectpause_core/i18n/models/quality_metrics.py"
Task: "FormalityLevel, ApproachStyle, DirectnessLevel enums in reflectpause_core/i18n/models/enums.py"
```

## Notes
- [P] tasks = different files, no dependencies
- Focus on enhancing existing Spanish (es) and Chinese (zh) support
- Regional variants: es-MX, zh-TW, zh-CN prioritized  
- Maintain performance: <100ms locale loading, <200ms total
- Cultural sensitivity validation required
- Backward compatibility with existing 14-language system
- Verify tests fail before implementing

## Task Generation Rules
*Applied during main() execution*

1. **From Contracts** (5 endpoints):
   - generate_prompt_with_region → contract test + implementation
   - set_user_language_preference → contract test + implementation
   - get_available_regional_locales → contract test + implementation
   - detect_language_enhanced → contract test + implementation
   - validate_cultural_context → contract test + implementation
   
2. **From Data Model** (6 entities):
   - RegionalLocale → model creation [P]
   - CulturalContext → model creation [P] 
   - UserLanguagePreference → model creation [P]
   - LanguageQualityMetric → model creation [P]
   - Enums (3 types) → enum definitions [P]
   
3. **From User Stories** (10 quickstart scenarios):
   - Regional variants → integration test [P]
   - Cultural context → integration test [P]
   - User preferences → integration test [P]  
   - Enhanced detection → integration test [P]
   - Cultural validation → integration test [P]
   - Discord integration → integration test [P]
   - CLI multilingual → integration test [P]
   - Performance validation → integration test [P]
   - Translation quality → integration test [P]
   - Backward compatibility → integration test [P]

4. **Ordering**:
   - Setup → Contract Tests → Integration Tests → Models → Services → Integration → Polish
   - TDD: All tests must fail before implementation begins

## Validation Checklist
*GATE: Checked before task execution*

- [x] All contracts have corresponding tests (T004-T008)
- [x] All entities have model tasks (T019-T023)
- [x] All quickstart scenarios have integration tests (T009-T018)
- [x] All tests come before implementation (T004-T018 before T019+)
- [x] Parallel tasks truly independent ([P] tasks use different files)
- [x] Each task specifies exact file path
- [x] No task modifies same file as another [P] task
- [x] Performance requirements specified (<100ms, <200ms)
- [x] Cultural sensitivity requirements included
- [x] Backward compatibility validation included