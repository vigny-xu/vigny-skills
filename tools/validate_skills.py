#!/usr/bin/env python3
"""校验 skills/ 下每个技能目录的结构。

用法:
    python tools/validate_skills.py

检查项:
    1. 每个技能目录存在 SKILL.md
    2. SKILL.md 有可解析的 YAML frontmatter
    3. frontmatter 含 name / description
    4. name 与目录名一致
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
SKIP = {"_template"}


def parse_frontmatter(text: str) -> dict[str, str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None

    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None

    data: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip().strip("'\"")
    return data


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"FAIL  skills/ 目录不存在: {SKILLS_DIR}")
        return 1

    errors: list[str] = []
    checked = 0

    for skill_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        name = skill_dir.name
        if name in SKIP or name.startswith("."):
            continue

        checked += 1
        skill_md = skill_dir / "SKILL.md"

        if not skill_md.is_file():
            errors.append(f"{name}: 缺少 SKILL.md")
            continue

        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if fm is None:
            errors.append(f"{name}: SKILL.md frontmatter 缺失或未闭合（首行必须是 ---，且需再次以 --- 闭合）")
            continue

        for key in ("name", "description"):
            if not fm.get(key):
                errors.append(f"{name}: frontmatter 缺少 {key}")

        declared = fm.get("name")
        if declared and declared != name:
            errors.append(f"{name}: frontmatter name='{declared}' 与目录名不一致")

        if declared and not declared.replace("-", "").replace("_", "").isalnum():
            errors.append(f"{name}: frontmatter name 只能包含小写字母、数字、连字符")

        if declared and declared != declared.lower():
            errors.append(f"{name}: frontmatter name 必须全小写")

    if errors:
        print(f"检查 {checked} 个技能，发现 {len(errors)} 个问题：")
        for e in errors:
            print(f"  FAIL  {e}")
        return 1

    print(f"检查 {checked} 个技能，全部通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
