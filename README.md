# rf-skills-public

**简体中文** · [English](README.en.md) · [安装](#安装) · [MIT](LICENSE) · [v1.0.0](CHANGELOG.md) · [贡献指南](CONTRIBUTING.md)

四个可以单独安装的编程助手技能，涵盖项目文档、应用图标、网站素材和页面入口。仓库目前为私有，仅获授权的用户可克隆。

| 想做的事 | 选择技能 | 准备工作 |
| --- | --- | --- |
| 让读者一眼找到项目用途和上手步骤 | [rf-github-readme-polish](skills/rf-github-readme-polish/SKILL.md) | 目标仓库和已有资料 |
| 检查应用图标在 Dock 里为什么显得偏大 | [rf-macos-app-icon](skills/rf-macos-app-icon/SKILL.md) | macOS、图标源文件和项目构建工具 |
| 从一份 SVG 导出网站图标和分享卡片 | [rf-svg-site-assets](skills/rf-svg-site-assets/SKILL.md) | Python 3.10+、librsvg |
| 给静态站点添加可开关的统计页入口 | [rf-hidden-page](skills/rf-hidden-page/SKILL.md) | 可修改的站点和浏览器 |

## 安装

### 1. 自然语言安装（推荐）

在目标项目里打开 Codex 或 Claude Code，直接发送下面这句话。仓库目前为私有，运行助手的环境需要有 GitHub 仓库读取权限。

> 请从 https://github.com/wangruofeng/rf-skills-public 安装 `rf-svg-site-assets` 到当前项目，保留已有的同名技能。安装后检查能否读取 `SKILL.md`，告诉我怎么调用。

也可以把技能名换成上表中的其他名称，或直接说“安装仓库里的全部四个技能”。

### 2. 使用 skills CLI

在目标项目根目录运行 [skills CLI](https://github.com/vercel-labs/skills)。需要 Git、Node.js、npx 和已授权的 Git 凭据。先查看列表，再任选一种安装范围。确认没有同名冲突后再使用 `-y` 跳过确认。

```sh
# 查看可用技能
npx skills add wangruofeng/rf-skills-public --list

# 只给当前项目安装网站素材技能
npx skills add wangruofeng/rf-skills-public --skill rf-svg-site-assets -a codex -y

# 当前项目，Codex，全部四个技能
npx skills add wangruofeng/rf-skills-public -a codex -y

# 全局，Claude Code，全部四个技能
npx skills add wangruofeng/rf-skills-public -g -a claude-code -y
```

`-g` 表示所有项目可用。按需将 `-a` 后的值换成 `codex` 或 `claude-code`。重新打开会话，在 Codex 输入 `$rf-svg-site-assets`，或在 Claude Code 输入 `/rf-svg-site-assets`。

### 3. 从本地源码安装

已有仓库副本时，直接进入仓库根目录。

```sh
git clone https://github.com/wangruofeng/rf-skills-public.git
cd rf-skills-public
```

macOS 或 Linux 用户可以二选一。把路径换成**已存在的目标项目根目录**。第二个参数使用表格里的技能名。

```sh
# 只安装网站素材技能
sh install.sh "/path/to/project" rf-svg-site-assets

# 或者一次安装全部四个
sh install.sh "/path/to/project"
```

脚本把技能复制到目标项目的 `.agents/skills/`。它会先检查整批文件，遇到同名入口或软链接父目录就停止，不会覆盖已有安装。它不安装外部依赖，也不改全局设置。

手动安装时，从 [skills](skills/) 复制需要的完整子目录到 `.agents/skills/`。使用 Claude Code 时可放在 `.claude/skills/`。保留目录里的脚本、模板和参考文件。重新打开目标项目，在 Codex 中输入下方示例。已有同名全局技能时，可让助手直接读取项目内的 `SKILL.md`。

## 使用示例

### 整理 README

> $rf-github-readme-polish 先从项目源码确认启动命令，再精简中英文 README 的首屏。保留安装说明和许可链接，列出无法验证的数字，先不要推送。

检查两种语言的统计、图片和相对链接。公开截图前先移除账号、令牌和个人路径。

### 检查 macOS 图标

> $rf-macos-app-icon 这个图标在 Dock 里比旁边的应用大一圈。先检查透明留边、实际打包的图标资源和运行时覆盖，再建议改法。暂时保留源文件。

[ICNS 指南](skills/rf-macos-app-icon/references/icns.md)适用于传统图标。验收时用相同 Dock 缩放比例比较实际效果。

### 生成网站素材

> $rf-svg-site-assets 从项目的 SVG 标志生成 favicon、PWA 图标和分享图。先写入预览目录，检查尺寸，再列出需要同步的页面和 manifest。

在本仓库根目录用[示例标志](examples/mark.svg)试跑。macOS 可用 `brew install librsvg` 安装转换器，Debian 或 Ubuntu 可用 `sudo apt install librsvg2-bin`。

```sh
python3 skills/rf-svg-site-assets/scripts/generate_site_assets.py \
  examples/mark.svg --output-dir .preview \
  --brand "Field Notes" --tagline "Ideas worth keeping" \
  --site-url https://example.com
```

预期得到 7 张 PNG 和 1 张 SVG，包括 1200 × 630 的分享图。请使用独立输出目录。全部文件生成并校验后才替换旧产物，输出软链接或源文件冲突会中止任务。省略 `--tagline` 时副标题留空。脚本只生成素材，页面标签和 manifest 需要另外更新。

### 隐藏页面入口

> 入口开关无法保护机密数据，服务端必须独立校验访问权限。

> $rf-hidden-page 用模拟数据做一个只读统计页。首页用 /?admin=1 开启，/?admin=0 关闭。测试刷新、浏览器后退和多标签页退出。

[示例脚本](skills/rf-hidden-page/assets/hidden-page.js)只控制入口和跳转。知道参数的人也能打开页面，静态资源仍可下载。私有数据和写入操作必须由服务端验证权限。

## 更新与移除

先比较新旧目录，备份自己的修改，再手动替换对应技能目录。卸载时只删除本次安装的目录，保留其他技能。

## 许可证

安装脚本会为每个技能复制一份 MIT 许可证。手动安装或再次分发时，请将[许可证](LICENSE)一并放入各技能目录。

[MIT License](LICENSE) · © 2026 wangruofeng
