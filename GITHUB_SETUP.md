# GitHub 上传步骤（仓库尚未创建）

把下面命令中的 `<你的用户名>` 换成你的 GitHub 用户名，在 PowerShell 或 Git Bash 中依次执行。

## 1. 在 GitHub 网页端创建仓库

1. 打开 https://github.com 并登录（没有账号先注册）。
2. 点右上角 **+** → **New repository**，或直接访问 https://github.com/new 。
3. **Owner** 选你自己的账号；**Repository name** 填 `graph-counterexample-agent`。
4. 可见性选 **Public**（作业展示方便）或 Private 均可。
5. **重要**：下面三个勾选项都不要勾——
   - Add a README file
   - Add .gitignore
   - Choose a license
   
   本地已有 README，Moonshine 基座自带 LICENSE，网页端再勾选会产生冲突。
6. 点击 **Create repository**。
7. 创建成功后页面会显示仓库地址（形如 `https://github.com/<你的用户名>/graph-counterexample-agent.git`），复制它备用。

> 如果已经初始化并推送过代码，这一步不需要在本地执行 `git init`——本地仓库已有两次提交。

## 2. 连接本地仓库并推送

```bash
cd C:/Users/Lenovo/Desktop/graph-counterexample-agent
git remote add origin https://github.com/zzx2351366/graphcounterexample-agent.git
git branch -M main
git push -u origin main
```

> 当前本地仓库已配置好以上 remote，分支为 `main`，已有 3 次提交；只需执行最后一行 `git push -u origin main`。首次推送时 Git Credential Manager 会弹出 GitHub 登录窗口，按提示用浏览器登录即可。

如果推送时要求登录：
- 弹窗里 Username 填 GitHub 用户名，Password 填 **Personal Access Token（PAT）**，不是网页登录密码。
- PAT 生成路径：GitHub 右上角头像 → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token (classic) → 勾选 `repo` 权限 → Generate token。**Token 只显示一次，立即复制保存。**
- 也可以安装 GitHub Desktop 用图形界面登录，免去命令行认证。
- 不要把 token 写进任何文件；Windows 凭据管理器会记住它。

如果创建仓库时误勾选了 README：先在网页端删除自动生成的 README，再执行上面的推送命令；或在本地执行
`git pull origin main --allow-unrelated-histories` 合并后再 `git push`。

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
