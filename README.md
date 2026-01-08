# Fake Identity Generator (Python CLI)

A fully offline Python CLI application that generates realistic but completely fake identities.

## Features

- **100% Offline** - No external APIs, network requests, or third-party services
- **Privacy-First** - All data generated locally, no analytics or tracking
- **Deterministic** - Seeded random generation for reproducible identities
- **Cross-Platform** - Works on Windows, Linux, and macOS
- **Single Script** - Can be packaged into a single executable with PyInstaller

## Installation

### Prerequisites

Python 3.8 or higher

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Optional: Create Executable

```bash
pip install pyinstaller
pyinstaller --onefile --name fake-identity-generator main.py
```

The executable will be in `dist/fake-identity-generator` (or `.exe` on Windows)

## Usage

```bash
# Generate identity (text output to console)
python main.py generate

# Generate with seed for reproducibility
python main.py generate --seed 12345

# Export to file
python main.py generate --output identity.txt

# JSON format
python main.py generate --format json --output identity.json

# Both formats
python main.py generate --format both --output identity
```

## Generated Data

The generator creates complete identity profiles including:
- Personal information (name, address, phone, birthday)
- Online identity (username, email, password)
- Physical attributes
- Employment details
- Financial information (clearly labeled as FAKE)
- Interests and hobbies
- And much more

## Disclaimer

All generated data is fake and intended for privacy, testing, or fictional use only.



