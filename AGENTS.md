# NHS Service — Copilot Coding Agent Context

## Rules

Follow `.github/copilot-instructions.md`: the quality expectations, Working with People and the rules in other files. The technology choices are in `.github/instructions/tech-stack.instructions.md`.

- **Do not create or update documentation files** (README, markdown docs, MKdocs, ADRs, etc.) unless the user explicitly requests it. Focus on code, tests, and infrastructure.

## Project Description

This is an NHS digital service built with GitHub Copilot agents. The service follows the NHS Design System and GDS Service Standard, deployed to Azure using Terraform.

The team delivers it in a 2-day workshop or over several weeks. See `.github/instructions/delivery-mode.instructions.md` for the mode and the schedule, and `docs/README.md` for the phases.

## Repository Structure

```
├── app/                    # Backend application (see tech-stack.instructions.md)
│   ├── routers/            # API route modules
│   ├── middleware/          # Application middleware
│   └── main.py             # App entrypoint
├── frontend/               # Frontend application (see tech-stack.instructions.md)
│   ├── src/
│   │   ├── components/     # UI components (NHS Design System)
│   │   ├── pages/          # Page components
│   │   └── App.tsx         # Root component
│   ├── package.json
│   └── vite.config.ts
├── user_stories/           # User stories generated from journeys (design phase)
│   ├── story-NNN-slug.md   # One file per story with acceptance criteria
│   └── backlog.md          # Slice plan: slices, goals, dependencies, and the GitHub issue number of each slice that has one
├── mocks/                  # External mock services listed in docs/adr/001-dependency-strategy.md (never in app/)
├── scripts/
│   └── export-diagrams.sh  # Export .drawio and .mmd diagrams to PNG
├── tests/
│   ├── unit/               # Backend unit tests
│   ├── integration/        # API integration tests
│   ├── e2e/                # Browser tests
│   └── performance/        # Load tests
├── infra/                  # Terraform configuration
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── terraform.tfvars
├── discovery/
│   └── inputs/             # Existing work the team brings in (documents, designs, code). Agents read it only
├── docs/
│   ├── README.md           # Kit overview: phases, agents and skills
│   ├── playbooks/          # 2-day workshop and multi-week playbooks
│   ├── alpha-readiness-issues/ # Hardening and assessment issue files
│   ├── architecture/       # High-level design and architecture diagrams
│   ├── adr/                # One Architectural Decision Record for each decision (ADR-001: dependency strategy)
│   ├── packs/              # Stakeholder packs: discovery playback, show and tell, milestone
│   ├── clinical-safety/    # DCB0129 hazard log, safety case
│   └── dpia/               # Data Protection Impact Assessment
├── .github/
│   ├── agents/             # Custom Copilot agents
│   ├── instructions/       # Auto-applied coding instructions
│   ├── skills/             # Agent skills (SKILL.md folders)
│   └── workflows/          # GitHub Actions
├── AGENTS.md               # This file — Copilot Coding Agent context
├── requirements.txt        # Backend dependencies
└── .gitignore
```

## Build, Test, and Lint Commands

```bash
# Install backend dependencies
pip install -r requirements.txt

# Install frontend dependencies
cd frontend && npm ci && cd ..

# Run the backend locally
uvicorn app.main:app --reload --port 8000

# Run the frontend dev server
cd frontend && npm run dev

# Run backend tests
pytest

# Run unit tests only
pytest tests/unit/

# Run integration tests only
pytest tests/integration/

# Run E2E tests
pytest tests/e2e/ --browser chromium

# Run backend linter
ruff check . && ruff format --check .

# Run frontend linter
cd frontend && npm run lint

# Terraform
cd infra && terraform init && terraform plan

# Validate the CI workflow locally (nektos/act, installed by the Dev Container)
act pull_request --workflows .github/workflows/ci.yml

# Export diagrams to PNG (draw.io and Mermaid)
scripts/export-diagrams.sh docs/architecture
```


