# GitHub 上传步骤（仓库尚未创建）

把下面命令中的 `<你的用户名>` 换成你的 GitHub 用户名，在 PowerShell 或 Git Bash 中依次执行。

## 1. 在 GitHub 网页端创建仓库

- 仓库名建议：`graph-counterexample-agent`
- 不要勾选 "Initialize this repository with a README"（本地已有 README）
- License 可选 MIT（Moonshine 原仓库自带 LICENSE，请保留）

## 2. 连接本地仓库并推送

```bash
cd C:/Users/Lenovo/Desktop/graph-counterexample-agent
git remote add origin https://github.com/<你的用户名>/graph-counterexample-agent.git
git branch -M main
git push -u origin main
```

如果推送时要求登录：使用 GitHub Personal Access Token 作为密码（在 GitHub → Settings → Developer settings → Personal access tokens 生成，勾选 repo 权限）。不要把 token 写进任何文件。

## 3. 提交前检查

```bash
git status --short
git check-ignore .env moonshine-home/config/credentials.json
```

确认 `.env` 与凭据文件被忽略，`logs/iteration_log.jsonl`、`results/iteration_summary.md`、`results/report_draft.docx`、代码文件都在版本控制中。

## 4. 生成并提交 PDF

`results/report_draft.docx` 是报告草稿。用 Word 打开后选择「另存为 → PDF」，保存到 `results/report.pdf`，然后：

```bash
git add results/report.pdf
git commit -m "Add iteration report PDF"
git push
```

## 5. 关于 API key

`.env.example` 只是模板，不含真实密钥。配置 DeepSeek 时把 key 写入本机 `.env` 或 Moonshine 的运行时配置，不要提交到 GitHub。
