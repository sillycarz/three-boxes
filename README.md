# Reflective Pause Core Library

A shared Python library providing toxicity checking and prompt generation for the Reflective Pause Bot system.

## Features

- **Toxicity Detection**: Multiple engine support (ONNX on-device, Google Perspective API)
- **CBT Prompt Generation**: Cognitive Behavioral Therapy question rotation with i18n support
- **Component Analysis**: Dependency validation and health monitoring system
- **Enhanced Language Support**: Regional variants (es-MX, zh-TW) with cultural adaptation
- **Decision Logging**: Anonymized analytics for user decisions
- **Strategy Pattern**: Pluggable toxicity detection engines
- **Performance Optimized**: <50ms latency for modal rendering, <100ms locale loading

## Installation

```bash
pip install reflectpause-core
```

Or from source:

```bash
git clone <repository-url>
cd reflectpause-core
pip install -e .
```

## Quick Start

```python
from reflectpause_core import check, generate_prompt, log_decision
from reflectpause_core.logging import DecisionType

# Check text toxicity
is_toxic = check("This is a test message")

# Generate localized CBT prompt
prompt_data = generate_prompt("en")
print(prompt_data.question)

# Generate enhanced prompt with regional variant
from reflectpause_core.i18n import generate_prompt_enhanced
enhanced_prompt = generate_prompt_enhanced("es-MX")  # Mexican Spanish
print(enhanced_prompt.title)

# Component analysis
from reflectpause_core.analysis import ComponentAnalyzer
analyzer = ComponentAnalyzer()
results = analyzer.analyze()
print(f"System health: {results.overall_status}")

# Log user decision
log_decision(DecisionType.CONTINUED_SENDING)
```

## Configuration

### ONNX Engine (Default)

```python
from reflectpause_core.toxicity import ONNXEngine

engine = ONNXEngine({
    'model_path': 'path/to/model.onnx',
    'max_sequence_length': 512
})
```

### Perspective API Engine

```python
from reflectpause_core.toxicity import PerspectiveAPIEngine

engine = PerspectiveAPIEngine({
    'api_key': 'your-api-key',
    'timeout': 10
})
```

## Supported Locales

**Standard Locales** (14 languages):
- English (`en`), Spanish (`es`), Chinese (`zh`), Vietnamese (`vi`)
- Arabic (`ar`), German (`de`), French (`fr`), Hindi (`hi`)
- Italian (`it`), Japanese (`ja`), Korean (`ko`), Dutch (`nl`)
- Portuguese (`pt`), Russian (`ru`)

**Regional Variants** (Enhanced):
- Mexican Spanish (`es-MX`) - Family-centered approach, informal tone
- Traditional Chinese (`zh-TW`) - Traditional values, family harmony
- Simplified Chinese (`zh-CN`) - Collective harmony, indirect communication

## Discord Bot Setup

A complete Discord bot implementation is available in the `discord_bot/` directory.

### Quick Start

1. **Create Discord Application**
   - Go to https://discord.com/developers/applications
   - Create a new application and bot user
   - Copy the bot token
   - Enable required permissions: Manage Messages, Send Messages, Read Message History

2. **Install and Configure**
   ```bash
   cd discord_bot
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env with your Discord token
   ```

3. **Run the Bot**
   ```bash
   python bot.py
   ```

### Features

- **Automatic Detection**: Monitors messages for toxicity using the core library
- **Private Reflection**: Sends CBT-inspired prompts via DM when toxic content is detected
- **User Choice**: Users can post anyway (✅), edit first (✏️), or cancel (❌)
- **Admin Commands**: `!pause enable/disable/status/config/stats`
- **Multi-language**: Supports 14+ languages with regional variants (es-MX, zh-TW, zh-CN)
- **Cultural Adaptation**: Culturally-appropriate prompts based on regional preferences
- **Component Health**: Built-in system health monitoring and dependency validation
- **Privacy-Focused**: No message content stored, only anonymized decisions
- **Docker Ready**: Includes Dockerfile and docker-compose.yml

### Admin Commands

```bash
!pause enable          # Enable bot for server
!pause disable         # Disable bot for server  
!pause status          # Check bot status & stats
!pause config          # View/change settings
!pause test <message>  # Test toxicity detection
!pause stats           # Detailed statistics
!pause language <code> # Set server language (en, es-MX, zh-TW, etc.)
!pause health          # Check component health status
```

### Configuration

```env
DISCORD_TOKEN=your_discord_bot_token_here
TOXICITY_THRESHOLD=0.7
USE_PERSPECTIVE_API=false
DEFAULT_LOCALE=en
```

### Docker Deployment

```bash
cd discord_bot
cp .env.example .env
# Edit .env with your settings
docker-compose up -d
```

See `discord_bot/README.md` for complete documentation.

## CLI Tools

The library includes command-line tools for system administration:

### Component Analysis
```bash
# Analyze all components
python -m reflectpause_core.analysis analyze

# Get JSON output
python -m reflectpause_core.analysis analyze --format json

# Validate specific component
python -m reflectpause_core.analysis validate numpy

# Check with verbose output
python -m reflectpause_core.analysis analyze --verbose
```

## Development

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black reflectpause_core/

# Type checking
mypy reflectpause_core/
```

## Performance Requirements

- Modal rendering: ≤50ms latency
- Bot DM round-trip: ≤250ms
- Cost-zero operation: <$10/month with on-device inference

## License

MIT License - see LICENSE file for details.