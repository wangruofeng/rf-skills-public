# rf-skills-public

[简体中文](README.md) · **English** · [Install](#install) · [MIT](LICENSE) · [v1.0.0](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

Four independently installable agent skills for documentation, app icons, web assets, and page visibility. This repository is private. Cloning requires access.

| Task | Skill | Requirements |
| --- | --- | --- |
| Make the purpose and first steps easy to find | [rf-github-readme-polish](skills/rf-github-readme-polish/SKILL.md) | A checkout and existing project materials |
| Investigate an oversized Dock icon | [rf-macos-app-icon](skills/rf-macos-app-icon/SKILL.md) | macOS, source artwork, project build tools |
| Export icons and a social card from one SVG | [rf-svg-site-assets](skills/rf-svg-site-assets/SKILL.md) | Python 3.10+ and librsvg |
| Toggle a dashboard entry on a static site | [rf-hidden-page](skills/rf-hidden-page/SKILL.md) | An editable site and a browser |

## Install

### 1. Ask your assistant (recommended)

Open your project in Codex or Claude Code and send this prompt. The assistant needs read access to this private GitHub repository.

> Install `rf-svg-site-assets` from https://github.com/wangruofeng/rf-skills-public in this project only. Keep any existing copy intact. Check that you can read `SKILL.md` and show me how to invoke the skill.

Choose another name from the table above or ask for all four skills.

### 2. Use the skills CLI

Run the [skills CLI](https://github.com/vercel-labs/skills) from your project root with Git, Node.js, npx and authorized Git credentials. List the skills, then choose one installation scope. Check for name conflicts before using `-y` to skip confirmation.

```sh
# List available skills
npx skills add wangruofeng/rf-skills-public --list

# Install only the web asset skill in this project
npx skills add wangruofeng/rf-skills-public --skill rf-svg-site-assets -a codex -y

# Current project, Codex (all four skills)
npx skills add wangruofeng/rf-skills-public -a codex -y

# Global, Claude Code (all four skills)
npx skills add wangruofeng/rf-skills-public -g -a claude-code -y
```

Use `-g` for all projects. Set `-a` to `codex` or `claude-code`. Start a new session and type `$rf-svg-site-assets` in Codex or `/rf-svg-site-assets` in Claude Code.

### 3. Install from source

If you already have a checkout, open its root directory.

```sh
git clone https://github.com/wangruofeng/rf-skills-public.git
cd rf-skills-public
```

On macOS or Linux, choose one command. Replace the path with an **existing project root**. For a single skill, use any name from the table.

```sh
# Install only the web asset skill
sh install.sh "/path/to/project" rf-svg-site-assets

# Or install all four in one pass
sh install.sh "/path/to/project"
```

The script checks the whole selection before copying files into the project's `.agents/skills/`. It stops on existing destinations or symlinked parent directories. It leaves global settings and external dependencies alone.

For manual installation, copy the desired folders from [skills](skills/) into `.agents/skills/` or into `.claude/skills/` for Claude Code. Keep scripts, templates, and references together. Start a fresh session in the target project. If a global copy already exists, point the agent at the project-local `SKILL.md`. Some instructions are in Chinese. You can request output in English.

## Examples

### Improve a README

> $rf-github-readme-polish Verify the start command against the source, then simplify the opening of both READMEs. Keep installation and license links. Flag unverified numbers and leave the changes local.

Check counts, screenshots, and relative links in both languages. Remove account details, tokens, and private paths from screenshots before sharing.

### Inspect a macOS icon

> $rf-macos-app-icon This app looks larger than its neighbors in the Dock. Check transparent margins, the bundled icon, and runtime overrides. Suggest a fix and preserve the original artwork.

See the [ICNS guide](skills/rf-macos-app-icon/references/icns.md) for classic icons. Compare the actual Dock icons at the same magnification.

### Generate web assets

> $rf-svg-site-assets Generate favicons, PWA icons, and a social card from the SVG logo. Use a preview folder, check dimensions, and list any page and manifest changes needed.

Try the [sample mark](examples/mark.svg) from the repository root. Install the converter with `brew install librsvg` on macOS or `sudo apt install librsvg2-bin` on Debian or Ubuntu.

```sh
python3 skills/rf-svg-site-assets/scripts/generate_site_assets.py \
  examples/mark.svg --output-dir .preview \
  --brand "Field Notes" --tagline "Ideas worth keeping" \
  --site-url https://example.com
```

Expect seven PNGs and one SVG, including a 1200 × 630 social card. Use a separate output directory. Rendering and validation finish before replacing previous results. Output symlinks and input collisions are rejected. Omit `--tagline` to leave the subtitle blank. Update page metadata and the manifest separately.

### Hide an entry point

> A visibility toggle cannot protect confidential data. Enforce authorization on the server.

> $rf-hidden-page Build a read-only dashboard with sample data. Enable it from /?admin=1 and disable it with /?admin=0. Test reloads, back navigation, and signing out across tabs.

The [sample script](skills/rf-hidden-page/assets/hidden-page.js) controls visibility and navigation. Anyone who knows the parameter can enable the page, and static files remain downloadable. Enforce access to private data and write operations on the server.

## Update or remove

Compare folders and back up local edits before replacing an installed skill manually. To uninstall, remove only the directories you installed.

## License

The installer copies the MIT license into every installed skill. When copying manually, include the [license](LICENSE) with each folder.

[MIT License](LICENSE) · © 2026 wangruofeng
