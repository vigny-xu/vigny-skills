# 贡献与维护规范

## 新增技能

1. 复制模板：`cp -r skills/_template skills/<skill-name>`
2. 编辑 `SKILL.md`：
   - `name` 与目录名完全一致，小写连字符
   - `description` 必须写清触发条件，这是被自动选择的唯一依据
3. 需要跑代码就放 `scripts/`，脚本要能单独执行，不要依赖未声明的环境
4. 长篇内容放 `references/`，在 `SKILL.md` 里用相对路径引用
5. 静态资源放 `assets/`

## 分支

- `main`：稳定可用
- `develop`：日常开发
- 单个技能的大改走 `feat/<skill-name>` 短分支

## 提交

`<type>(<scope>): <summary>`

- `feat(webpage-to-pdf): 支持目录页提取`
- `fix(difyctl): 修正 workflow 导出路径`
- `docs: 更新技能编写规范`

## 发布前自检

- [ ] `SKILL.md` frontmatter 完整
- [ ] `description` 能让人一眼判断「什么时候用」
- [ ] 脚本在干净环境下能跑通
- [ ] 没有把本地绝对路径、密钥、私有数据写进仓库
