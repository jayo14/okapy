<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/Framework-Django-success" alt="Django">
  <img src="https://img.shields.io/badge/Framework-FastAPI-informational" alt="FastAPI">
  <img src="https://img.shields.io/badge/Framework-Flask-lightgrey" alt="Flask">
</p>

# okepy

> **okepy — the production toolkit for Python backends and AI coding agents.**

`okepy` is a developer and agent infrastructure layer for creating, evolving, validating, and maintaining Python backend projects.

```bash
uvx okepy create
```

## 1. Install

```bash
pip install okepy
```

No install needed:
```bash
uvx okepy create
pipx run okepy create
```

### One-line install from GitHub (latest release)

macOS / Linux:
```bash
curl -fsSL https://raw.githubusercontent.com/Okapi-Labs/okepy/main/scripts/install.sh | bash
```

Windows (PowerShell):
```powershell
irm https://raw.githubusercontent.com/Okapi-Labs/okepy/main/scripts/install.ps1 | iex
```

## 2. Core Commands

### `okepy create` — Scaffold a new project

Run the interactive wizard:
```bash
okepy create
```

Or non-interactive:
```bash
okepy create --name myapi --framework django --type api --defaults
```

### `okepy init` — Adopt okepy in an existing project

Inspect an existing repository and generate a structured project profile with maturity score and recommendations:

```bash
cd my-existing-project
okepy init
```

Output machine-readable JSON:
```bash
okepy init --json
```

### `okepy context` — Generate AI agent context

Generate high-quality context files (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/okepy.mdc`, `.codex/instructions.md`) to guide AI coding agents:

```bash
okepy context
okepy context --agent claude
okepy context --agent cursor
okepy context --agent all
```

### `okepy skill` — Manage and install agent skills

List, inspect, and install official AI Agent Skills (`okepy skill list`, `okepy skill show`, `okepy skill path`, `okepy skill install`):

```bash
okepy skill list
okepy skill show okepy
okepy skill path okepy
okepy skill install --agent claude
okepy skill install --agent cursor --dry-run
```


### `okepy doctor` — Diagnose and safely remediate project health

Diagnose project health and automatically remediate low-risk issues safely:

```bash
okepy doctor
okepy doctor --fix
okepy doctor --fix --dry-run
```

### `okepy add <feature>` — Add modular capabilities

Add features like `auth`, `jwt`, `postgres`, `redis`, `celery`, `docker`, `github_actions` idempotently:

```bash
okepy add redis
okepy add celery
okepy add docker --dry-run
```

### `okepy remove <feature>` — Remove capabilities safely

Safely remove modular features with dependency checks and file safety guarantees:

```bash
okepy remove redis
okepy remove docker --dry-run
```

### `okepy diff` & `okepy apply` — Declarative project configuration (`okepy.yaml`)

Define desired project state in `okepy.yaml`:

```yaml
project:
  name: my-api
  framework: fastapi

database:
  engine: postgres

auth:
  provider: jwt

infrastructure:
  redis: true
  celery: true
  docker: true
```

Compare desired vs actual state:
```bash
okepy diff
okepy diff --json
```

Reconcile state:
```bash
okepy apply
okepy apply --dry-run
```

---

## Features

| Category | Features |
|----------|----------|
| Auth | Email/password, JWT, refresh tokens, Google OAuth, GitHub OAuth, magic link, OTP |
| Database | PostgreSQL, MySQL, SQLite |
| Infrastructure | Redis, Celery, Docker, Docker Compose |
| Storage | AWS S3, Cloudinary |
| Docs | Swagger, ReDoc |
| Quality | Pytest, logging, GitHub Actions |

## AI Agent Skill

`okepy` includes an official [Agent Skill](skills/okepy/SKILL.md) that teaches AI coding agents (Antigravity/AGY, Claude Code, Cursor, Codex) to use `okepy` as their Python backend infrastructure tool.

See [docs/agent-skill-setup.md](docs/agent-skill-setup.md) for installation and configuration instructions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT

