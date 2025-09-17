# Reflective Pause Core - Claude Code Context

**Project**: reflectpause-core  
**Created**: 2025-09-17  
**Last updated**: 2025-09-17

## Project Overview

Python library providing toxicity checking and prompt generation for Reflective Pause Bot system, with focus on privacy-preserving mental health interventions in online communications.

## Active Technologies

- Python 3.8+ (supports 3.8-3.11 per pyproject.toml)
- numpy>=1.21.0 + onnxruntime>=1.12.0 + requests>=2.28.0 (001-component-analysis)

## Project Structure

```
reflectpause_core/
├── cache/
├── config/  
├── logging/
├── metrics/
├── prompts/
│   └── locales/
└── toxicity/

tests/
discord_bot/
specs/
├── 001-component-analysis/
│   ├── spec.md
│   ├── plan.md
│   ├── research.md
│   ├── data-model.md
│   ├── quickstart.md
│   └── contracts/
```

## Key Commands

```bash
# Testing and validation
pytest
black reflectpause_core/
mypy reflectpause_core/
ruff check .

# Component analysis (new feature)
python -m reflectpause_core.analysis analyze
python -m reflectpause_core.analysis analyze --format json
python -m reflectpause_core.analysis validate <component>
```

## Development Guidelines

**Python**: Follow standard conventions with type hints, black formatting, pytest testing
**Performance**: <50ms latency for modal rendering, <250ms bot DM round-trip
**Privacy**: No message content storage, only anonymized decisions
**Cost**: <$10/month operation with on-device inference preferred

## Recent Changes

- 001-component-analysis: Added Python 3.8+ + component validation system

## Manual Context

<!-- MANUAL ADDITIONS START -->
Current feature: Component analysis system for dependency validation
Focus: Library health monitoring and automated dependency checking
Testing approach: TDD with contract-first design
Performance target: <50ms analysis completion
<!-- MANUAL ADDITIONS END -->