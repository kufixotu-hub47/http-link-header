"""RFC 8288 HTTP Link header parser for cursor and page pagination."""
from __future__ import annotations

import re

_LINK_PART_RE = re.compile(r'<([^>]+)>\s*((?:;\s*[^,;]+)*)')
_PARAM_RE = re.compile(r';\s*([a-zA-Z0-9_-]+)=("([^"]*)"|([^;\s]+))')


def parse_link_header(header_value: str) -> dict[str, str]:
    relations: dict[str, str] = {}
    if not header_value:
        return relations
    for part_match in _LINK_PART_RE.finditer(header_value):
        url = part_match.group(1).strip()
        params_raw = part_match.group(2) or ""
        for p_match in _PARAM_RE.finditer(params_raw):
            key = p_match.group(1).lower()
            val = p_match.group(3) if p_match.group(3) is not None else p_match.group(4)
            if key == "rel":
                for rel_name in val.split():
                    relations[rel_name] = url
    return relations
