# Quickstart: Enhanced Language Support (Mandarin & Spanish)

**Feature**: Enhanced Language Support for Mandarin and Spanish  
**Purpose**: Validate enhanced language features through integration testing

## Prerequisites

- Python 3.8+ installed
- reflectpause-core project with existing language support
- Enhanced language features implemented
- Terminal access

## Current State Validation

### Step 0: Verify Existing Language Support
```bash
# Confirm current Spanish and Chinese support
cd /path/to/reflectpause-core

python3 -c "
import reflectpause_core
print('Current Spanish support:', reflectpause_core.generate_prompt('es').title)
print('Current Chinese support:', reflectpause_core.generate_prompt('zh').title)
print('Available locales:', reflectpause_core.get_available_locales())
"

# Expected output:
# Current Spanish support: Tómate un momento para reflexionar
# Current Chinese support: 花点时间反思一下
# Available locales: ['ar', 'de', 'en', 'es', 'fr', 'hi', 'it', 'ja', 'ko', 'nl', 'pt', 'ru', 'vi', 'zh']
```

**Success Criteria**: Both Spanish and Chinese are already functional in the base system.

## Enhanced Features Testing

### Step 1: Regional Locale Variants
```bash
# Test enhanced regional locale support
python3 -c "
import reflectpause_core

# Test Mexican Spanish variant
try:
    es_mx_prompt = reflectpause_core.generate_prompt_enhanced('es-MX')
    print('✓ Mexican Spanish:', es_mx_prompt.title)
    print('  Cultural context:', es_mx_prompt.applied_cultural_context)
except Exception as e:
    print('⚠ Mexican Spanish not yet implemented:', str(e))

# Test Traditional Chinese variant  
try:
    zh_tw_prompt = reflectpause_core.generate_prompt_enhanced('zh-TW')
    print('✓ Traditional Chinese:', zh_tw_prompt.title)
    print('  Regional variant:', zh_tw_prompt.regional_variant)
except Exception as e:
    print('⚠ Traditional Chinese not yet implemented:', str(e))
"
```

**Success Criteria**: Regional variants provide culturally-appropriate adaptations with metadata.

### Step 2: Cultural Context Application
```bash
# Test cultural context customization
python3 -c "
import reflectpause_core
from reflectpause_core.models import CulturalContext, FormalityLevel, ApproachStyle

# Test family-centered approach for Mexican Spanish
cultural_context = CulturalContext(
    formality_level=FormalityLevel.INFORMAL,
    approach_style=ApproachStyle.FAMILY_CENTERED,
    family_inclusion=True,
    spiritual_awareness=True
)

try:
    prompt = reflectpause_core.generate_prompt_with_cultural_context(
        locale='es-MX', 
        cultural_context=cultural_context
    )
    print('✓ Cultural adaptation successful')
    print('  Questions adapted for family context:', len([q for q in prompt.cbt_questions if 'familia' in q.lower()]))
except Exception as e:
    print('⚠ Cultural context not yet implemented:', str(e))
"
```

**Success Criteria**: Cultural context influences question selection and phrasing appropriately.

### Step 3: User Preference Persistence
```bash
# Test user language preference system
python3 -c "
import reflectpause_core

# Set user preferences
try:
    preferences = reflectpause_core.UserLanguagePreference(
        user_id='test_user_123',
        preferred_locale='es-MX',
        fallback_language='es',
        auto_detect_enabled=True
    )
    
    result = reflectpause_core.set_user_preferences('test_user_123', preferences)
    print('✓ User preferences saved:', result.success)
    
    # Test preference retrieval
    retrieved = reflectpause_core.get_user_preferences('test_user_123')
    print('✓ Preferences retrieved:', retrieved.preferred_locale)
    
except Exception as e:
    print('⚠ User preferences not yet implemented:', str(e))
"
```

**Success Criteria**: User preferences are stored and retrieved correctly.

### Step 4: Enhanced Language Detection
```bash
# Test improved language detection with regional variants
python3 -c "
import reflectpause_core

test_texts = [
    ('¡Órale, qué padre está esto!', 'es-MX'),  # Mexican Spanish slang
    ('這個真的很棒耶！', 'zh-TW'),  # Traditional Chinese
    ('Esto está genial, tío.', 'es-ES'),  # Peninsular Spanish
    ('这真的很棒！', 'zh-CN')  # Simplified Chinese
]

for text, expected_variant in test_texts:
    try:
        result = reflectpause_core.detect_language_enhanced(text)
        print(f'✓ Text: \"{text}\"')
        print(f'  Detected: {result.detected_language}')
        print(f'  Regional variant: {result.recommended_regional_variant}')
        print(f'  Confidence: {result.confidence_score:.2f}')
        print()
    except Exception as e:
        print(f'⚠ Enhanced detection failed for \"{text}\": {e}')
"
```

**Success Criteria**: Enhanced detection identifies appropriate regional variants with high confidence.

### Step 5: Cultural Appropriateness Validation
```bash
# Test cultural validation system
python3 -c "
import reflectpause_core

test_cases = [
    ('Think about your individual goals', 'zh-CN'),  # Individual focus in collective culture
    ('Consider your family\\'s feelings', 'es-MX'),  # Family-centered approach
    ('Reflect on your personal achievements', 'es-AR')  # Individual reflection
]

for content, locale in test_cases:
    try:
        validation = reflectpause_core.validate_cultural_context(content, locale)
        print(f'Content: \"{content}\" for {locale}')
        print(f'  Appropriate: {validation.is_appropriate}')
        print(f'  Score: {validation.appropriateness_score:.2f}')
        if validation.cultural_issues:
            print(f'  Issues: {len(validation.cultural_issues)}')
        print()
    except Exception as e:
        print(f'⚠ Cultural validation failed: {e}')
"
```

**Success Criteria**: Cultural validation identifies inappropriate content and suggests adaptations.

## Integration Testing

### Step 6: Discord Bot Integration
```bash
# Test Discord bot language switching (if implemented)
# This would be tested in Discord environment
echo "Discord Bot Testing:"
echo "1. Set server language to Spanish: !language es-MX"
echo "2. Test toxic content detection with Mexican Spanish"
echo "3. Verify culturally-appropriate prompts are delivered"
echo "4. Switch to Traditional Chinese: !language zh-TW"
echo "5. Test with Traditional Chinese content"
```

**Success Criteria**: Discord bot respects language settings and delivers appropriate regional content.

### Step 7: CLI Multilingual Support
```bash
# Test CLI with enhanced language support
python3 -m reflectpause_core.analysis analyze --help-lang es
python3 -m reflectpause_core.analysis validate numpy --locale es-MX

# Expected: Help text and output in Spanish
```

**Success Criteria**: CLI provides localized help and messages in appropriate language variants.

### Step 8: Performance Validation
```bash
# Test performance with enhanced features
python3 -c "
import time
import reflectpause_core

# Test regional locale loading performance
start_time = time.time()
for locale in ['es-MX', 'es-AR', 'zh-TW', 'zh-CN']:
    try:
        prompt = reflectpause_core.generate_prompt_enhanced(locale)
        print(f'✓ Loaded {locale}: {len(prompt.cbt_questions)} questions')
    except Exception as e:
        print(f'⚠ Failed to load {locale}: {e}')

duration = time.time() - start_time
print(f'Total loading time: {duration:.3f}s')

if duration < 0.2:  # Should be under 200ms
    print('✓ Performance requirement met')
else:
    print('⚠ Performance may need optimization')
"
```

**Success Criteria**: Enhanced features maintain performance requirements (<200ms total load time).

## Quality Assurance Testing

### Step 9: Translation Quality Verification
```bash
# Verify translation quality scores
python3 -c "
import reflectpause_core

enhanced_locales = ['es-MX', 'es-AR', 'zh-TW', 'zh-CN']

for locale in enhanced_locales:
    try:
        quality = reflectpause_core.get_locale_quality_metrics(locale)
        print(f'{locale} Quality Metrics:')
        print(f'  Translation accuracy: {quality.translation_accuracy_score:.2f}')
        print(f'  Cultural appropriateness: {quality.cultural_appropriateness_score:.2f}')
        print(f'  Native speaker validated: {quality.native_speaker_validated}')
        print()
    except Exception as e:
        print(f'⚠ Quality metrics not available for {locale}: {e}')
"
```

**Success Criteria**: All enhanced locales have quality scores >0.8 and native speaker validation.

### Step 10: Backward Compatibility Verification
```bash
# Ensure existing functionality still works
python3 -c "
import reflectpause_core

# Test existing functions still work
try:
    # Original API should still work
    es_prompt = reflectpause_core.generate_prompt('es')
    zh_prompt = reflectpause_core.generate_prompt('zh')
    
    print('✓ Backward compatibility maintained')
    print('  Spanish title:', es_prompt.title)
    print('  Chinese title:', zh_prompt.title)
    
    # Original detection should still work
    detected = reflectpause_core.detect_language_from_text('Hola mundo')
    print('  Detection still works:', detected)
    
except Exception as e:
    print('❌ Backward compatibility broken:', str(e))
"
```

**Success Criteria**: All existing functionality continues to work without changes.

## Expected Outputs Summary

| Test Scenario | Expected Result | Success Indicator |
|---------------|----------------|-------------------|
| Regional Variants | es-MX, zh-TW prompts with cultural context | Culturally-appropriate content |
| Cultural Context | Family-centered vs individual approaches | Different question sets |
| User Preferences | Persistent language settings | Correct preference retrieval |
| Enhanced Detection | Regional variant identification | >90% accuracy with confidence scores |
| Cultural Validation | Appropriateness scoring | Issues flagged with suggestions |
| Performance | <200ms load time for all variants | Fast, responsive system |
| Quality Metrics | >0.8 scores, native validation | Professional quality translations |
| Backward Compatibility | Existing functions work unchanged | No breaking changes |

## Troubleshooting

### Common Issues
1. **Regional variant not found**: Verify locale files exist in `reflectpause_core/prompts/locales/`
2. **Cultural context not applied**: Check cultural context validation and enum values
3. **Performance degradation**: Monitor memory usage and consider lazy loading optimization
4. **Translation quality issues**: Verify native speaker validation completed

### Validation Commands
```bash
# Check enhanced locale file structure
find reflectpause_core/prompts/locales -name "*-*.json"

# Verify cultural context data integrity
python3 -c "
import json
import os

for file in os.listdir('reflectpause_core/prompts/locales'):
    if '-' in file:  # Regional variant
        with open(f'reflectpause_core/prompts/locales/{file}') as f:
            data = json.load(f)
            print(f'{file}: {\"cultural_context\" in data}')
"
```

## Success Metrics

This quickstart validates the enhanced language support when:
- [ ] Regional variants (es-MX, zh-TW) provide culturally-appropriate content
- [ ] Cultural context influences question selection and phrasing
- [ ] User preferences are stored and applied consistently  
- [ ] Enhanced detection identifies regional variants accurately
- [ ] Cultural validation flags inappropriate content
- [ ] Performance requirements are maintained (<200ms)
- [ ] Quality metrics show >0.8 scores with native speaker validation
- [ ] Backward compatibility is preserved for existing functionality
- [ ] Discord bot integration works with regional settings
- [ ] CLI provides multilingual support for enhanced features