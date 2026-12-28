#!/usr/bin/env python3
"""Validate runtime.yaml against no-fast rules. See models.md."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]

YAML_TRUTHY = frozenset({"true", "yes", "on", "y"})
YAML_FALSY = frozenset({"false", "no", "off", "n"})

# -fast as a variant segment, or fast as terminal slug token (not inside another word).
_FAST_SLUG_RE = re.compile(
    r"(?:-fast(?:$|[^a-z0-9])|(?:^|[-_/])fast$)",
    re.IGNORECASE,
)


def _strip_quotes(s: str) -> str:
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    return s


def is_yaml_true(value: Any) -> bool:
    if value is True:
        return True
    if value is False or value is None:
        return False
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        v = _strip_quotes(value).strip().lower()
        if v in YAML_TRUTHY:
            return True
        if v in YAML_FALSY:
            return False
    return False


def model_slug_is_fast(slug: Any) -> bool:
    if not isinstance(slug, str):
        return False
    text = _strip_quotes(slug).strip()
    if not text:
        return False
    if text.lower() == "fast":
        return True
    return _FAST_SLUG_RE.search(text) is not None


class CheckError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


def walk(node: Any) -> None:
    if isinstance(node, dict):
        for key, val in node.items():
            key_s = str(key)
            if key_s == "fast" and is_yaml_true(val):
                raise CheckError("fast: true is not allowed")
            if key_s == "model" and model_slug_is_fast(val):
                raise CheckError("model slug contains fast")
            walk(val)
    elif isinstance(node, list):
        for item in node:
            walk(item)


def check_text(raw: str) -> None:
    if yaml is not None:
        try:
            data = yaml.safe_load(raw)
        except yaml.YAMLError as e:
            raise CheckError(f"invalid yaml: {e}") from e
        if data is not None:
            walk(data)
        return
    _check_text_fallback(raw)


def _check_text_fallback(raw: str) -> None:
    """When PyYAML is missing: line-wise heuristics + flow-map scan."""
    for line in raw.splitlines():
        stripped = line.split("#", 1)[0]
        if not stripped.strip():
            continue
        # Whole key `fast` only (not breakfast, fastlane).
        m = re.search(
            r"""(?:^|[{,]\s*)["']?fast["']?\s*:\s*"""
            r"""([^,}\s#]+|["'][^"']*["'])""",
            stripped,
            re.IGNORECASE,
        )
        if m:
            val = m.group(1)
            if is_yaml_true(val):
                raise CheckError("fast: true is not allowed")
        # Block-style model:
        m_model = re.search(
            r"""^\s*model\s*:\s*(\S+)""",
            stripped,
            re.IGNORECASE,
        )
        if m_model and model_slug_is_fast(m_model.group(1)):
            raise CheckError("model slug contains fast")
    for m in re.finditer(
        r"""model\s*:\s*([^,}\s#]+|["'][^"']*["'])""",
        raw,
        re.IGNORECASE,
    ):
        if model_slug_is_fast(m.group(1)):
            raise CheckError("model slug contains fast")


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print("usage: check_models.py <runtime.yaml>", file=sys.stderr)
        return 2
    path = Path(args[0])
    if not path.is_file():
        print(f"usage: check_models.py <runtime.yaml> (missing: {path})", file=sys.stderr)
        return 2
    try:
        check_text(path.read_text(encoding="utf-8"))
    except CheckError as e:
        print(e.message, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())