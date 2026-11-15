# vigny-skills

公开技能仓库（骨架）。用于存放可分享、可复用的 Agent Skill。

> 当前为空目录结构，尚未放入任何技能。

## 目录结构

```
vigny-skills/
├── skills/                     # 所有技能，一个技能一个目录
│   └── _template/              # 新建技能时复制这个模板
│       ├── SKILL.md            # 必需：技能的入口定义
│       ├── scripts/            # 可执行脚本（Python / Bash / Node）
│       ├── references/         # 参考文档，按需加载，不占主上下文
│       ├── assets/             # 模板、图片、字体等静态资源
│       └── examples/           # 输入输出示例
├── shared/                     # 跨技能共享资源
│   ├── references/
│   ├── templates/
│   └── assets/
├── docs/                       # 仓库说明、贡献规范
└── tools/                      # 仓库维护脚本（结构校验）
```

## 一个技能的标准结构

| 路径 | 必需 | 说明 |
| --- | --- | --- |
| `SKILL.md` | 是 | 含 YAML frontmatter：`name`、`description` |
| `scripts/` | 否 | 需要执行的代码，入口脚本保持可直接运行 |
| `references/` | 否 | 长篇知识库、规范、清单，SKILL.md 里按需引用 |
| `assets/` | 否 | 模板文件、图片、示例数据 |
| `examples/` | 否 | 典型输入与期望输出 |

## 新建一个技能

```bash
cp -r skills/_template skills/<your-skill-name>
# 编辑 skills/<your-skill-name>/SKILL.md，填好 name 与 description
```

## 命名约定

- 技能目录名：小写 + 连字符，如 `webpage-to-pdf`
- `name` 字段与目录名保持一致
- `description` 写清「做什么」+「什么时候用」，这是被自动选中的唯一依据

## 校验

```bash
python tools/validate_skills.py
```

检查四项：

1. 每个技能目录必须存在 `SKILL.md`
2. `SKILL.md` 必须从第 1 行开始、并被 `---` 闭合的 YAML frontmatter
3. frontmatter 必须含 `name` 与 `description`
4. `name` 必须与目录名一致，且全小写

## License

MIT
