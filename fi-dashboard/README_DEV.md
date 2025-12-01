# Developer Guide - FI Dashboard

## Project Structure

- **Project root:** `fi-dashboard/`
- **Dependency file:** `pyproject.toml` (NOT `requirements.txt`)
- **Database initialization:** `backend/db/init_db.py`

## Setup & Commands

All commands must be run from the `fi-dashboard/` directory.

### 1. Navigate to Project Directory
```powershell
cd C:\Users\samue\Desktop\my_finance_app\fi-dashboard
```

### 2. Create/Sync Virtual Environment
```powershell
uv sync
```

### 3. Initialize Database
```powershell
uv run python backend/db/init_db.py
```

### 4. Run Tests
```powershell
uv run pytest
```

### 5. Run the Reflex App
```powershell
uv run reflex run
```

The app will be available at `http://localhost:3000`.

## Common Issues

- **"Could not open requirements file"**: You're in the wrong directory. Use `cd fi-dashboard` first.
- **"Failed to spawn: reflex/pytest"**: Same issue - ensure you're in `fi-dashboard/`.
- **"can't open file backend/db/init_db.py"**: Run from `fi-dashboard/`, not from `my_finance_app/`.
