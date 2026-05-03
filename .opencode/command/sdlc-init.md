# Init - Initialize New Project

Run this command to scaffold a new project with agentic-sdlc.

## Usage

```
/init my-project
```

Or via CLI:
```bash
agentic-sdlc init my-project
```

## What It Creates

```
my-project/
├── src/my_project/
│   └── __init__.py
├── tests/
│   ├── unit/
│   └── integration/
├── docs/
│   └── adr/
├── .opencode/
│   └── command/
├── .specify/
│   └── memory/
│       └── constitution.md
├── AGENTS.md
├── CONTEXT.md
├── pyproject.toml
└── README.md
```

## Template Files

The framework writes sensible defaults for:
- `constitution.md` - Project principles
- `AGENTS.md` - Agent instructions
- `CONTEXT.md` - Domain language template
- `pyproject.toml` - Python project config

## Customization

After initialization, customize:
1. `CONTEXT.md` - Add your domain terms
2. `AGENTS.md` - Adjust agent instructions
3. `constitution.md` - Set your principles
