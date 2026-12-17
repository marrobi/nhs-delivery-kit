---
applyTo: "app/**,frontend/**,mocks/**,tests/**,infra/**,scripts/**,.github/workflows/**,.github/dependabot.yml,.devcontainer/**,**/*.py,**/*.ts,**/*.tsx,**/*.js,**/*.jsx,**/*.tf,**/*.tfvars,**/Dockerfile*,**/*compose*.yml,**/*compose*.yaml,**/requirements*.txt,**/pyproject.toml,**/package.json,.gitignore,**/.env*,.github/actions/**,**/*.sh,**/*.sql,**/*.mjs,**/*.cjs"
---

# Coding Baseline

These rules apply to all code, whatever the organisational standards say. `org-standards.instructions.md` adds the organisation's own policies.

- Write clean, readable code with meaningful names — prefer clarity over cleverness
- Keep functions small and focused — one function, one job
- Use async I/O for I/O-bound operations where the framework supports it
- Handle errors explicitly — never swallow errors silently
- **No silent fallback values** — never provide fallback/default values for required configuration (env vars, URLs, secrets). Code must fail explicitly with a clear error when a dependency is missing. Read required settings in a way that fails when they are missing — for example `os.environ["VAR"]` in Python, not `os.environ.get("VAR", "default")`; in JavaScript, validate and throw instead of using `||` fallbacks.
- Use type annotations on all function signatures
- Use the linter and formatter that `tech-stack.instructions.md` names
- Write tests alongside implementation. The coverage thresholds are in `org-standards.instructions.md` and `testing.instructions.md`
