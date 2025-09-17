# Data Model: Enhanced Language Support System

**Feature**: 002-i18n-language-support  
**Date**: 2025-09-17  
**Source**: Functional requirements FR-001 through FR-007

## Core Entities

### RegionalLocale
**Purpose**: Represents specific regional language variants with cultural adaptations.

**Attributes**:
- `locale_code: str` - Standard locale code (e.g., "es-MX", "zh-TW")
- `base_language: str` - Base language code (e.g., "es", "zh")
- `region_code: str` - ISO region code (e.g., "MX", "TW")
- `display_name: str` - Human-readable name (e.g., "Spanish (Mexico)")
- `cultural_context: CulturalContext` - Cultural adaptation settings
- `translation_data: LocaleTranslationData` - Translated content
- `is_active: bool` - Whether this regional variant is enabled

**Validation Rules**:
- Locale code must follow ISO format (language-region)
- Base language must exist in supported languages list
- Display name must be provided for user selection
- Cultural context required for regional variants

**Relationships**:
- Belongs to a base language (es, zh)
- Contains translation data and cultural context
- Can have multiple regional variants per base language

### CulturalContext
**Purpose**: Contains cultural adaptation settings for appropriate content delivery.

**Attributes**:
- `formality_level: FormalityLevel` - Communication style preference
- `approach_style: ApproachStyle` - Individual vs collective cultural approach  
- `family_inclusion: bool` - Whether to include family-oriented questions
- `spiritual_awareness: bool` - Consideration of spiritual/religious elements
- `directness_preference: DirectnessLevel` - Cultural communication directness
- `regional_terms: Dict[str, str]` - Region-specific terminology mappings

**Validation Rules**:
- Formality level must be valid enum value
- Approach style must align with cultural research
- Regional terms must be validated by native speakers

### FormalityLevel (Enum)
**Purpose**: Defines appropriate level of formality for cultural context.

**Values**:
- `FORMAL` - Formal address and language structures
- `INFORMAL` - Casual, friendly communication style
- `MIXED` - Context-dependent formality level
- `REGIONAL_DEFAULT` - Use regional cultural norm

### ApproachStyle (Enum)
**Purpose**: Categorizes cultural approaches to mental health and reflection.

**Values**:
- `INDIVIDUALISTIC` - Focus on personal reflection and self-analysis
- `COLLECTIVE` - Include community and family perspectives
- `FAMILY_CENTERED` - Emphasize family harmony and relationships
- `BALANCED` - Blend individual and collective approaches

### DirectnessLevel (Enum)
**Purpose**: Cultural preference for direct vs indirect communication.

**Values**:
- `DIRECT` - Straightforward, explicit questioning
- `INDIRECT` - Gentle, nuanced approach
- `CULTURAL_NORM` - Follow regional communication patterns

### LocaleTranslationData
**Purpose**: Contains all translated content for a specific locale variant.

**Attributes**:
- `title: str` - Main reflection prompt title
- `cbt_questions: List[str]` - List of CBT reflection questions
- `reflection_prompt: str` - Introduction to reflection process
- `continue_text: str` - Button/action text for continuing
- `cancel_text: str` - Button/action text for canceling
- `cultural_questions: List[str]` - Culturally-adapted additional questions
- `regional_phrases: Dict[str, str]` - Region-specific expressions

**Validation Rules**:
- All required fields must be non-empty
- CBT questions list must contain at least 5 questions
- Cultural appropriateness must be validated by native speakers
- Translation quality must be reviewed by mental health professionals

### UserLanguagePreference
**Purpose**: Stores and manages user's language and cultural preferences.

**Attributes**:
- `user_id: str` - Unique user identifier
- `preferred_locale: str` - User's preferred locale code
- `fallback_language: str` - Backup language if preferred unavailable
- `auto_detect_enabled: bool` - Whether to auto-detect from content
- `cultural_preferences: CulturalPreferences` - User's cultural settings
- `last_updated: datetime` - When preferences were last modified

**Validation Rules**:
- User ID must be unique and non-empty
- Preferred locale must exist in available locales
- Fallback language must be supported
- Cultural preferences must be valid

### CulturalPreferences
**Purpose**: User-specific cultural adaptation preferences.

**Attributes**:
- `formality_preference: FormalityLevel` - User's preferred communication style
- `approach_preference: ApproachStyle` - Preferred cultural approach
- `include_family_context: bool` - Whether to include family-oriented questions
- `spiritual_considerations: bool` - Include spiritual/religious sensitivity
- `regional_variant_preference: Optional[str]` - Specific regional variant preference

### LanguageQualityMetric
**Purpose**: Tracks translation quality and user satisfaction for continuous improvement.

**Attributes**:
- `locale_code: str` - Locale being measured
- `translation_accuracy_score: float` - Professional translation rating (0.0-1.0)
- `cultural_appropriateness_score: float` - Cultural sensitivity rating (0.0-1.0)
- `user_satisfaction_score: float` - User feedback rating (0.0-1.0)
- `native_speaker_validated: bool` - Whether native speaker reviewed
- `cbt_professional_validated: bool` - Whether CBT professional reviewed
- `last_review_date: datetime` - Most recent quality review date

**Validation Rules**:
- All scores must be between 0.0 and 1.0
- Validation flags must reflect actual review status
- Review dates must be tracked for quality assurance

## Enhanced Locale System Architecture

### Locale Resolution Process
```
User Request → Check User Preferences → 
Auto-detect if enabled → Apply Cultural Context → 
Select Regional Variant → Return Culturally-Appropriate Content
```

### Data Flow
1. **User Input**: Content or explicit locale selection
2. **Preference Check**: Query user's stored language preferences
3. **Detection**: Auto-detect language from content if enabled
4. **Cultural Mapping**: Apply cultural context and regional adaptations
5. **Content Selection**: Choose appropriate translation with cultural context
6. **Delivery**: Return culturally-adapted content

## Regional Locale Mapping

### Spanish Variants
- `es` (Generic Spanish) → Base implementation
- `es-MX` (Mexican Spanish) → Family-centered, informal approach
- `es-AR` (Argentinian Spanish) → Direct communication, psychoanalytic influence
- `es-ES` (Peninsular Spanish) → Formal approach, individual focus

### Chinese Variants
- `zh` (Generic Chinese) → Base implementation
- `zh-CN` (Simplified Chinese) → Collective harmony approach, indirect communication
- `zh-TW` (Traditional Chinese) → Traditional values integration, family honor considerations

## Compatibility and Migration

### Backward Compatibility
- Existing `es` and `zh` locales remain fully functional
- New regional variants extend rather than replace base locales
- API maintains same interface with optional regional parameters

### Data Migration
- No migration required for existing locale data
- New fields added as optional extensions
- Graceful degradation when regional variants unavailable

## Performance Considerations

### Lazy Loading Strategy
- Base locales loaded on first request
- Regional variants loaded on-demand
- Cultural context cached for performance

### Memory Management
- Efficient storage of regional variations
- Shared base content between variants
- Optimized lookup for cultural context

## Quality Assurance Framework

### Validation Pipeline
1. **Technical Validation**: JSON structure, required fields
2. **Linguistic Review**: Native speaker validation
3. **Cultural Appropriateness**: Cultural expert review  
4. **CBT Effectiveness**: Mental health professional validation
5. **User Testing**: Regional user feedback collection

### Continuous Improvement
- User satisfaction tracking per locale
- A/B testing for cultural adaptations
- Regular professional review cycles
- Community feedback integration

## Integration Points

### Existing System Integration
- Extends current `reflectpause_core.prompts` module
- Compatible with existing language detection system
- Integrates with Discord bot language switching
- Maintains CLI interface compatibility

### New Integration Requirements
- User preference storage system
- Cultural context application logic
- Regional variant selection algorithm
- Quality metrics tracking system