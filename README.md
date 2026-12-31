# rf-skills-public

这里维护 4 个通用技能。仓库名中的 public 表示计划用途，当前 GitHub 仓库为私有。

将所需的 `skills/<名称>/` 目录复制到项目的 `.agents/skills/`，保留子目录。同名目录已存在时先比较内容。重新打开项目后按名称使用。

## [rf-github-readme-polish](skills/rf-github-readme-polish/SKILL.md)

使用目标仓库的现有资料，发布截图前检查隐私。

> $rf-github-readme-polish 用现有资料整理 README 首屏，保留安装说明和许可证。

## [rf-macos-app-icon](skills/rf-macos-app-icon/SKILL.md)

适用于 macOS，按目标项目准备 Xcode 和系统图标工具。

> $rf-macos-app-icon 检查应用图标在 Dock 中的透明留边，先给出修改建议。

## [rf-svg-site-assets](skills/rf-svg-site-assets/SKILL.md)

需要 Python 3 和 librsvg 提供的 rsvg-convert。

> $rf-svg-site-assets 根据项目里自有的 SVG 标志生成网站图标，核对尺寸和元数据。

## [rf-hidden-page](skills/rf-hidden-page/SKILL.md)

只控制入口显示。敏感数据和写操作必须另做服务端鉴权。

> $rf-hidden-page 用模拟数据做一个隐藏的只读统计页，检查关闭后刷新页面的表现。
