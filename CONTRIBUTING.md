# 参与维护 · Contributing

需要 Python 3.10+、Node.js 20+ 和 rsvg-convert。图标验收另需 macOS。

1. 从独立分支开始。说明复现步骤、期望行为、改动范围和未验证的环境。
2. 调整技能入口或文件时，同步检查安装清单、两个 README、示例和相关测试。只使用可分享的虚构数据，别提交日志、私人路径、截图中的账号信息或令牌。
3. 在仓库根目录执行下方命令。提交前查看暂存差异。版本变更同步更新 VERSION 和 CHANGELOG.md。

```sh
python3 -m unittest discover -s tests -v
node --test tests/hidden-page.test.cjs
```

Use Python 3.10+, Node.js 20+, and rsvg-convert. Verify Dock icons separately on macOS.

1. Work on a branch. Include reproduction steps, expected behavior, scope, and untested environments.
2. Keep installer file lists, both READMEs, examples, and tests in sync. Use synthetic data. Exclude logs, personal paths, account details, and tokens.
3. Run the commands above from the repository root and inspect the staged changes. Keep VERSION and CHANGELOG.md in sync when bumping a release.
