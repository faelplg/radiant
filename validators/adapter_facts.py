"""Discover adapters and read their model maps and harness facts."""

import json

from dispatch_formats import CAPABILITIES, validate_provides

ADAPTER_FILES = ("README.md", "capabilities.json", "provides.json")


def adapter_directories(root):
    return sorted(path for path in (root / "adapters").iterdir() if path.is_dir())


def discover_adapters(root, errors=None):
    """Only directories holding all three required files are adapters.

    Repository checks may collect incomplete-directory diagnostics too, without
    treating those directories as adapters for routing or rendering.
    """
    adapters = {}
    for path in adapter_directories(root):
        missing = [name for name in ADAPTER_FILES if not (path / name).is_file()]
        if not missing:
            adapters[path.name] = path
        elif errors is not None:
            errors.extend(f"adapters/{path.name}/{name}: adapter without required file" for name in missing)
    return adapters


def read_adapter(path, requirements):
    """Return a validated model map and facts, naming the source on failure."""
    mapping = path / "capabilities.json"
    try:
        models = json.loads(mapping.read_text(encoding="utf-8"))
        if (not isinstance(models, dict) or set(models) != set(CAPABILITIES)
                or not all(isinstance(value, str) and value.strip() for value in models.values())):
            raise ValueError(f"must map {CAPABILITIES} to non-empty model IDs")
    except ValueError as error:
        raise ValueError(f"adapters/{path.name}/{mapping.name}: {error}") from error
    declaration = path / "provides.json"
    try:
        facts = json.loads(declaration.read_text(encoding="utf-8"))
        errors = validate_provides(facts, requirements, path)
        if errors:
            raise ValueError("; ".join(errors))
    except ValueError as error:
        raise ValueError(f"adapters/{path.name}/{declaration.name}: {error}") from error
    return dict(facts, models=models)


def load_adapters(root, requirements, errors=None):
    """Read complete adapters; optionally collect errors for the repository gate."""
    result = {}
    for name, path in discover_adapters(root, errors).items():
        try:
            result[name] = read_adapter(path, requirements)
        except (OSError, ValueError) as error:
            if errors is None:
                raise
            errors.append(str(error))
    return result
