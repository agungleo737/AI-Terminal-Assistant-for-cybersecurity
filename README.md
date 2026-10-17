# AI Terminal Assistant for Cybersecurity

An AI-powered terminal assistant project designed to explore how Large Language Models (LLMs) can support cybersecurity workflows through a command-line interface.

The project aims to provide an interactive assistant for cybersecurity-related questions, technical guidance, and security tool workflows.

> **Project Status: Work in Progress**
>
> This project is currently under development. Features, architecture, and setup instructions may change as development progresses.

## Overview

AI Terminal Assistant for Cybersecurity is an experimental project that combines AI capabilities with cybersecurity tooling concepts. The goal is to make security-related information and workflows easier to explore from the terminal.

## Planned Goals

- Provide an interactive AI assistant through a terminal interface.
- Support cybersecurity learning and technical explanations.
- Explore LLM integrations for security-related tasks.
- Organize project knowledge and supporting information.
- Develop a modular architecture for future features.

*The goals listed above describe the project's direction and do not imply that every feature is already implemented.*

## Technology Stack

The repository currently includes dependencies and configuration related to:

- **Python** — primary development language.
- **LangChain** — LLM application components.
- **ChromaDB** — vector storage capabilities for potential retrieval workflows.
- **Groq** — integration with supported language models.
- **Google Gen AI** — integration with Google's generative AI services.
- **HTTPX** — HTTP client functionality.
- **Python Dotenv** — environment variable management.

The final set of technologies and their roles may evolve during development.

## Repository Structure

```text
AI-Terminal-Assistant-for-cybersecurity/
├── Core/              # Core application components
├── .env.example       # Example environment configuration
├── .gitignore         # Git exclusion rules
├── requirements.txt   # Python dependencies
└── README.md          # Project documentation
```

## Requirements

Before setting up the project, prepare:

- Python compatible with the project's dependencies.
- pip, Python's package installer.
- Git.
- API credentials for the providers required by the implemented features.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/agungleo737/AI-Terminal-Assistant-for-cybersecurity.git
cd AI-Terminal-Assistant-for-cybersecurity
```

### 2. Create a virtual environment

**Windows:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / Kali Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`.

**Windows:**

```powershell
Copy-Item .env.example .env
```

**Linux / Kali Linux:**

```bash
cp .env.example .env
```

Open `.env` and configure the API credentials required by the application.

Keep API keys private. Never commit a real `.env` file or expose credentials in source code.

### 5. Run the application

The entry point and execution command are still being finalized. Check the Python files inside `Core/` for the current entry point and usage instructions.

```bash
python path/to/entry_point.py
```

Replace the example path with the actual entry-point file once it has been established.

## Security and Responsible Use

This project is intended for cybersecurity education, research, and authorized security work.

- Use security tools only on systems you own or have explicit permission to test.
- Review AI-generated commands before executing them.
- Do not expose API keys, credentials, or sensitive system information.
- Treat AI-generated security advice as assistance that requires independent verification.

## Development Status

This project is actively being developed. Current priorities include refining the application architecture, validating dependencies, improving setup instructions, and completing the assistant's intended workflows.

Contributions, suggestions, and constructive feedback are welcome.

## Author

**Agung Leo**

- GitHub: [@agungleo737](https://github.com/agungleo737)
- Repository: [AI Terminal Assistant for Cybersecurity](https://github.com/agungleo737/AI-Terminal-Assistant-for-cybersecurity)

## License

No license has been specified yet. Usage and redistribution terms should be defined before the project is distributed as open source.
