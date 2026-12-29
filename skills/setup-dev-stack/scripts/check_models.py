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

PYYAML_REQUIRED_MSG = "PyYAML required: pip install pyyaml"

YAML_TRUTHY = frozenset({"true", "yes", "on", "y"})
YAML_FALSY = frozenset({"false", "no", "off", "n"})

_SLUG_TOKEN_SEP = re.compile(r"[-_.\[\]=,\s]+")
_BRACKET_FAST_RE = re.compile(
    r"\[\s*fast\s*=\s*([^]]*?)\s*\]",
    re.IGNORECASE,
)


class PyYAMLRequired(Exception):
    pass


class CheckError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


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


def _bracket_fast_disallowed(slug: str) -> bool:
    for m in _BRACKET_FAST_RE.finditer(slug):
        raw = _strip_quotes(m.group(1).strip())
        if raw.lower() in YAML_FALSY:
            continue
        if is_yaml_true(raw):
            return True
        if raw:
            return True
    return False


def _fast_token_in_slug(slug: str) -> bool:
    base = re.sub(r"\[[^\]]*\]", "", slug)
    for part in _SLUG_TOKEN_SEP.split(base):
        if part and part.lower() == "fast":
            return True
    return False


def model_slug_is_fast(slug: Any) -> bool:
    if not isinstance(slug, str):
        return False
    text = _strip_quotes(slug).strip()
    if not text:
        return False
    if _bracket_fast_disallowed(text):
        return True
    return _fast_token_in_slug(text)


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


if yaml is not None:

    def _construct_unique_mapping(
        loader: yaml.SafeLoader,
        node: yaml.nodes.MappingNode,
        deep: bool = False,
    ) -> dict:
        loader.flatten_mapping(node)
        mapping: dict[Any, Any] = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=False)
            if key in mapping:
                raise yaml.constructor.ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    f"duplicate key: {key!r}",
                    key_node.start_mark,
                )
            mapping[key] = loader.construct_object(value_node, deep=deep)
        return mapping

    class UniqueKeyLoader(yaml.SafeLoader):
        pass

    UniqueKeyLoader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
        _construct_unique_mapping,
    )


def check_text(raw: str) -> None:
    if yaml is None:
        raise PyYAMLRequired(PYYAML_REQUIRED_MSG)
    try:
        data = yaml.load(raw, Loader=UniqueKeyLoader)
    except yaml.constructor.ConstructorError as e:
        raise CheckError(f"invalid yaml: {e}") from e
    except yaml.YAMLError as e:
        raise CheckError(f"invalid yaml: {e}") from e
    if data is not None:
        walk(data)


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
    except PyYAMLRequired as e:
        print(str(e), file=sys.stderr)
        return 2
    except CheckError as e:
        print(e.message, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())