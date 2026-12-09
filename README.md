# UV Demo: Legacy Migration

This is a **legacy Python project** with `requirements.txt` that you'll clone during Demo 3.

## What's Here

- `requirements.txt` - Traditional pip-style dependencies (pinned versions)
- `transform.py` - Simple pandas data transformation script
- No `pyproject.toml` (yet!)
- No virtual environment management

## Demo 3: Migrating from requirements.txt

**Scenario**: You have an existing project using `requirements.txt` and want to adopt UV gradually.

### Option A: Quick migration (immediate)
```powershell
git clone https://github.com/YOUR-ORG/uv-demo-legacy.git
cd uv-demo-legacy
uv pip install -r requirements.txt
uv run python transform.py
```

**What happens**:
- Creates `.venv` with requirements.txt packages
- `uv run` works exactly like before
- No `pyproject.toml` needed yet

### Option B: Full migration (when ready)
```powershell
uv init
uv add pandas
uv sync
uv run python transform.py
```

Creates new `pyproject.toml` and can retire requirements.txt.

## Takeaway

No forced cutover. Keep using requirements.txt while you adopt UV. Migrate gradually at your pace.
