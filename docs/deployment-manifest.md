# CleanPaths Deployment Manifest

> 一个项目一份 Deployment Manifest（skill: cloudflare-deployment-manifest）。
> 部署前朗读本表；任何一行与上次不同，停下来找原因。字段全部实证填写，虚位=该组件不存在。

## 项目拓扑（2026-12-03 实证更新）

| 角色 | 生产域名 | Pages Project / Worker | 源码目录 | 构建产物 |
|------|----------|------------------------|----------|----------|
| 前端 + API（单体 Pages） | **https://cleanpaths.io** | `cleanpaths`（Direct Upload，**无 Git 集成，push ≠ 上线**） | `/home/ubuntu/projects/cleanpaths`（Next.js `output:'export'`） | `out/` |

- **别名**：`cleanpaths.pages.dev` + 每次部署 `https://<8位hash>.cleanpaths.pages.dev`（验收探针可用别名，生产结论一律以 cleanpaths.io 口径）
- **Workers / R2 / D1**：零独立 Worker、零 wrangler.toml（grep 实证）。Functions（`functions/{api,admin,_middleware.js}`）随 Pages 同包部署，路由见 `out/_routes.json`（include `/api/*`, `/admin/*`，其余全静态）
- **Functions bindings**：本仓库无配置文件声明；若存在 KV/D1 绑定系 dashboard 手配，变更前先 CF dashboard 核对，勿按"仓库里没有"推断为零

## 部署链路（唯一合法路径）

```
真源三方一致 → npm run gate（audit pin + 路由矩阵 + 占位符零残留）
→ deploy.sh（内部顺序：scripts/deploy-gate.sh byte-diff design-source/ vs 外部真源
  /home/ubuntu/demand-signals/2026-09-22-format-friction/design-handoff-v1/pages/
  → npm run build → wrangler pages deploy out --project-name=cleanpaths --branch=main --commit-dirty=true）
```

- **token**：`/home/ubuntu/.cloudflare/api-token.pages`（Pages deploy 专用；deploy.sh 自读）。**坑（9109 复踩）**：shell 环境若残留旧 token，`env -u CLOUDFLARE_API_TOKEN` 后再跑
- **ACCOUNT_ID**：`f58e8bcc20041940f19e962f5ebb213c`（deploy.sh 未显式传，wrangler 单账号自解析）
- **内容管线**：`design-source/pages/*/code.html` = 真源 → `npm run extract` 生成 `src/content/pages/*.ts`（GENERATED，禁手改）→ 改真源必须双写镜像外部 truth 目录，否则 deploy-gate 拒建
- **pin 纪律**：改任何冻结串 → `design-source/build/audit.py` 同步 +pin；gate 红 = 未过闸

## 部署前强制检查（压缩版，全量见 skill）

1. `cd /home/ubuntu/projects/cleanpaths && git log --oneline -3` —— 确认在本仓库（多项目 deploy.sh 跑错先例 2026-10-10）
2. 所有本地克隆 `git log origin/main..HEAD --oneline` 非空 = 有未 push commit，先裁再部署（生产回滚事故先例 2026-10-27，work/ 副本已废弃，真源唯一=本仓库）
3. `npm run gate` 全绿；`out/` 将由 build 重建，无需手动 rm
4. GSC 指数动作（URL inspection/请求编入索引）：服务器无凭据，只能 boss GSC UI 手动做，勿假完成

## 部署后验证最小集

1. 生产首页 200 + 新版本串在场（curl -o 落盘后 grep -o|wc -l，禁 stdout 直读大页——50KB 截断假象教训 12-03）
2. `/api/feedback` 405/可达（Functions 在线）；`/admin/feedback` 需 X-Admin-Key（key 在 boss 侧 `~/.cleanpaths/admin.env`）
3. PT 抽 1 页零波及；visual:regression 若因页面高度变化预期红 → 核销后 `visual:update-baseline` 重锚（P1-5 先例）
4. 回报带 deployment ID（`<hash>.cleanpaths.pages.dev`）
5. **IndexNow 推送新增 URL**（工单 2026-12-09）：扩页上线后跑 `node scripts/push-indexnow.mjs <新URL1> <新URL2> ...` 增量推送（key 在 docs/indexnow.env；聚合端点对 Bing/Yandex/Naver 同时生效；验收 200/202，证据落 docs/evidence/）。全量重推也可（`node scripts/push-indexnow.mjs` 读 out/sitemap.xml，幂等无害）。

## 更新记录

- 2026-12-03 首建（OD-12 收尾，boss 裁「补」）：字段自 skill 拓扑速查（2026-10-27 实证）+ 12 月批次教训（9109 token env、curl 截断口径、visual 重锚）合并；Functions bindings 条目如实标注未声明状态
