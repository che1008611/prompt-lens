# 素材与环境说明

## 已包含

- `demo_small.gif`、`demo.mp4`、`public/` 下的截图和演示素材。
- 这些文件用于展示功能，总体积约 28MB。

## 未包含

- `.env`、`.env.local`：含真实配置，已排除；请从 `.env.example` 复制后自行填写。
- `node_modules/`、`.next/`：依赖和构建产物，按 `pnpm install` 重新生成。
- 数据库内容、R2 对象、上传视频：不随仓库分发。

## 必需服务

- PostgreSQL / Supabase
- Cloudflare R2（或兼容 S3）
- AI 提供商 Key（智谱 / Gemini / OpenRouter / Kie 等）
- 可选：self-hosted FFmpeg 服务

## 注意

本仓库是上游 PromptLens 的本地副本，MIT 许可证见 `LICENSE`。发布前请确认本地改动与上游的差异，并删除所有真实密钥。