# Fork / 来源说明

本仓库是 **PromptLens** 的本地副本，上游项目为：

- 上游：`raojiacui/prompt-lens`
- 许可证：MIT，Copyright (c) 2026 yuyu（见 `LICENSE`）

本地副本可能包含个人部署配置、测试数据和界面调整，但**未逐项对比上游 diff**。
公开发布前建议：

1. 先 fork 上游，再把自己的改动作为 commit 提交；
2. 保留 `LICENSE` 和本说明；
3. 不把 `.env`、`.env.local`、数据库连接串、API Key 提交到仓库；
4. 如果本地改动较少，优先向上游提 PR，而不是另建一个同名仓库。

`.env.example` 只保留变量名，值已清空。