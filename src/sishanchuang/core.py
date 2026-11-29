"""四扇窗核心算子。铭文：一墙四窗，同体异彩。"""
from __future__ import annotations
from typing import Any, Dict, List

WINDOWS = ("philosophy", "theory", "code", "achievement")


def render(windows: Dict[str, str]) -> Dict[str, Any]:
    """把四窗内容组织为一面墙。缺窗如实标注，不补造。"""
    wall = {w: windows.get(w, "") for w in WINDOWS}
    missing = [w for w in WINDOWS if not wall[w]]
    return {"wall": wall, "complete": not missing, "missing": missing}

DISPATCH = {"render": render}
TOOLS_META = {"render": {"desc": "四扇窗同墙渲染", "schema": {"type": "object", "properties": {"windows": {"type": "object"}}, "required": ["windows"]}}}
