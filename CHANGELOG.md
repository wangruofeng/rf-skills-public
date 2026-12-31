# 变更记录 · Changelog

## 1.0.0 · 2026-12-31

- 网站素材改为先生成和验证再替换，拒绝源文件冲突，修复 XML 转义和技能名称。移除预设品牌文案，明确隐藏页的权限边界。
- 安装脚本为每个技能附带 MIT 许可证，新增安装回归测试和只读权限的持续集成检查。

- Stage and validate web assets before replacement, reject source collisions, fix escaping and the skill name, and remove hardcoded promotional copy. Document the limits of hidden pages.
- Include the MIT license with each installed skill and test installation in CI with read-only repository permissions.
