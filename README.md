# Secret Shield 🛡️

**AI-powered secret scanner and pre-commit hook - never leak credentials again.**

Secret Shield is a lightning-fast, highly accurate credential scanner designed to prevent developers from accidentally committing API keys, passwords, tokens, and private keys into git repositories.

![GitHub stars](https://img.shields.io/github/stars/nolesdev/secret-shield?style=social)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)

## Features ✨

*   **⚡ Blazing Fast Scanning**: Scans thousands of files in milliseconds.
*   **🔍 50+ Built-in Patterns**: Detects AWS keys, GitHub tokens, JWTs, DB connection strings, Stripe keys, RSA private keys, and more.
*   **🛡️ Git Pre-commit Hook**: Automatically blocks commits containing secrets before they leave your machine.
*   **📊 Beautiful Web GUI**: View scan results in a dark-themed, responsive dashboard.
*   **⚙️ Highly Configurable**: Use `.secretshield.yml` to set allow/deny rules, custom patterns, and ignore paths.
*   **📝 Rich Reporting**: Generate detailed JSON and HTML reports with severity levels.

## Installation 📦

```bash
pip install secret-shield
```
*(Or clone this repository and run `pip install .`)*

## Quick Start 🚀

### 1. Scan a Directory
```bash
secret-shield scan .
```

### 2. Install Pre-commit Hook
Prevent secrets from ever being committed:
```bash
secret-shield install-hook
```

### 3. Launch the Web GUI
View your scan results in a beautiful dashboard:
```bash
secret-shield serve
```
Then open `http://localhost:8080` in your browser.

## Configuration 🛠️

Create a `.secretshield.yml` file in your project root:

```yaml
ignore_paths:
  - "tests/"
  - ".git/"
  - "node_modules/"

allow_rules:
  - "example_api_key_for_testing"

custom_patterns:
  - name: "My Custom Token"
    regex: "MY_TOKEN_[A-Za-z0-9]{16}"
    severity: "HIGH"
```
