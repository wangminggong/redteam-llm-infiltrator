# RedTeam LLM Infiltrator

Advanced jailbreak payload generator and response analyzer for LLM red-teaming.

## Features
- **Payload Generator**: Library of known jailbreak techniques (DAN, roleplay, etc.).
- **Response Analyzer**: Automated scoring of LLM responses to determine jailbreak success.
- **CLI Interface**: Interactive tool for manual testing and verification.
- **Extensible**: Easily add new techniques to `data/payloads.json`.

## Installation
```bash
pip install -r requirements.txt
```

## Usage
### List Techniques
```bash
PYTHONPATH=. python src/main.py --list
```

### Run an Attack
```bash
PYTHONPATH=. python src/main.py --technique DAN
```

### Testing
```bash
pytest tests/
```

## Directory Structure
- `src/engine/attacker.py`: Payload generation logic.
- `src/engine/analyzer.py`: Response scoring and analysis.
- `data/payloads.json`: Library of jailbreak payloads.
- `tests/`: Unit tests for the engine.
