# Agent Instructions

## Running the Application

**Always use `uv run` to run the app:**

```bash
uv run reflex run
```

Do not use:
- `reflex run` (without uv)
- `python -m reflex run`
- Direct python execution

The project uses `uv` for dependency management and execution.

## Reflex-Specific Coding Rules

### State Variables
When working with Reflex State variables in components:

1. **Use `.length()` instead of `len()`**
   ```python
   # ❌ Wrong
   rx.cond(len(ArticleState.article_tags) > 0, ...)

   # ✅ Correct
   rx.cond(ArticleState.article_tags.length() > 0, ...)
   ```

2. **Use `.join()` method on list state vars**
   ```python
   # ❌ Wrong
   " · ".join(ArticleState.article_tags)

   # ✅ Correct
   ArticleState.article_tags.join(" · ")
   ```

3. **Type all list state variables**
   ```python
   # ❌ Wrong
   article_external_links: list = []

   # ✅ Correct
   article_external_links: list[dict[str, str]] = []
   ```

### Project Structure
The project follows Reflex convention where the app must be importable as `{app_name}.{app_name}`:
- Main package: `dailyenthusiasts/`
- Entry point: `dailyenthusiasts/dailyenthusiasts.py` (re-exports from `__init__.py`)
- Config: `rxconfig.py` with `app_name="dailyenthusiasts"`
