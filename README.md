# example-plugin（示例插件）

Maizer 插件 Registry 的**管线试点插件**，平台 linux/amd64。它只实现健康检查端点，不提供任何实际 AI 能力，用途是走通「插件仓库 Release → Registry 发现/验包 → 签名目录 → 服务端 安装」这条链路（总修订计划阶段二）。

## 包结构（Maizer ZIP，schema_version=1）

ZIP 根目录即包根目录，内容来自 `src/`：

- `manifest.json`：符合 `maizer_nasapp/docs/expand-manifest-spec.md` 的 Manifest 契约（`kind=expand`、`mode=managed`）
- `server.py`：最小服务，只实现 `GET /model/status`，明确返回 `not_ready`（无模型）
- `icon.png`：图标

## 已知限制（重要）

现行 服务端 的插件 `type` 只认业务类型（FaceDetect / ImageTextToVector / GeoDetect），没有通用示例类型。本插件的 `type` 用 FaceDetect 占位，**只能用于 Release 与 Registry 链路验证，不要装到生产 服务端 上当人脸服务使用**。服务端 安装验收（阶段三）前，应先在 `maizer_nasapp` 的 `config.GetPluginType` 中增加示例类型，再把本插件的 type 改过去并发新版本。

## 发版

打 tag `v<MAJOR.MINOR.PATCH>`（去掉 v 必须与 manifest.version 完全相同，拒绝 `+build`），`.github/workflows/release.yml` 会构建 ZIP 与 `release-assets.json` 并发布 Release。本地构建：`scripts/build.sh`，产物在 `dist/`。
