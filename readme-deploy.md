# getnanobanana3 — 部署与上线手册

站点已经建好，是**纯静态站**：没有框架、没有构建依赖、没有服务端代码。Vercel 直接托管那个目录即可。

## 目录

```
getnanobanana3/
├── index.html                 首页
├── what-is-nano-banana-3/     定义页（SEO 主入口）
├── svg-layering/              ★ 分层 SVG 编辑器（核心钩子）
├── prompts/                   提示词库（8 条）
│   ├── svg-layered-poster/    你那张 VIBE 海报的完整配方
│   ├── image-to-svg/
│   └── transparent-stickers/
├── pricing/                   成本计算器
├── vs/nano-banana-pro/        对比页
├── api/                       开发者指南
├── templates/                 免费模板包下载
├── 404.html  robots.txt  sitemap.xml  vercel.json
└── assets/                    css / js / svg / 图片 / 下载包
```

`_build/`、`_test/`、`shots/`、`*.py` 已在 `.vercelignore` 里，不会上传。

## 本地预览

```powershell
cd getnanobanana3
python -m http.server 8765
# 打开 http://127.0.0.1:8765
```

必须用 HTTP 预览，不要双击 HTML——站内用的是 `/assets/...` 绝对路径，`file://` 下样式会丢。

## 部署到 Vercel

方式一（命令行，推荐）：

```powershell
npm i -g vercel
cd getnanobanana3
vercel            # 第一次会问项目名，选 getnanobanana3
vercel --prod     # 出正式域名
```

方式二：Vercel 控制台 → Add New → Project → 把这个目录拖进去（不要拖父目录，否则会上传整个 workspace）。

部署后先看 `https://<项目>.vercel.app`，确认首页、`/svg-layering/` 的编辑器能点字改字。

## 域名

1. 注册 `getnanobanana3.com`（目前没有绑定，站内 canonical / OG / sitemap 都写的这个域名）。
2. Vercel → Project → Settings → Domains → 添加 `getnanobanana3.com` 和 `www`。
3. 按 Vercel 给的记录配 DNS：`A @ 76.76.21.21`、`CNAME www cname.vercel-dns.com`。
4. 在 Vercel 把 `www` 301 到主域（或反过来，保持 canonical 一致）。

**如果你最后用的是别的域名**，改一个地方再重新生成即可：

```powershell
# _build/components.py 第一行区域
DOMAIN = "https://getnanobanana3.com"
python _build/build.py
```

## 上线后 48 小时

1. Google Search Console 验证域名 → 提交 `https://getnanobanana3.com/sitemap.xml`。
2. 用 URL Inspection 手动请求抓取首页、`/svg-layering/`、`/prompts/`、`/what-is-nano-banana-3/`。
3. Bing Webmaster / IndexNow 推一遍（Bing 收录对 AI 搜索引用有帮助）。
4. 发外链：X 上发一条“我把 Nano Banana 3 返回的 SVG 做成了双击改字的编辑器”+ 截图，链到 `/svg-layering/`；Reddit 找 r/generativeAI、r/StableDiffusion 相关帖自然回复，别贴了就跑。
5. 48 小时后查 `site:getnanobanana3.com` 收录数，没收录先查 robots / canonical，别急着买外链。

## 变现位置（预留）

- 页脚 affiliate 声明已经写好，还没放链接；以后在 `/api/` 和 `/pricing/` 加 API 服务商链接最自然。
- `/templates/` 现在是免费包，想收费就换成 Gumroad / Lemon Squeezy 的结账链接，其余不用动。
- 邮件列表：页脚可加一个订阅框（Buttondown / ConvertKit），但**不要**在没有后端的情况下放假表单。

## 内容维护

所有文案在 `_build/content_*.py` 里，改完跑：

```powershell
python _build/build.py      # 会顺手跑链接、锚点、嵌套 <a>、meta 长度检查
```

检查必须全绿再部署。事实底稿在 `FACTS.md`，来源和核对日期都在里面；Google 改价格时改 `content_pricing.py` 的表格和计算器常量（`assets/app.js` 顶部的 `TOKENS` / `IMG_RATE`）。

## 风险提示

- **不是官方站**：全站已声明 independent / not affiliated with Google。不要在任何地方暗示官方关联。
- **Nano Banana 是 Google 的非正式模型代号**，用它做站名/域名属于常见蹭词做法，但有被投诉的风险；域名和站名能不能长期用，由你判断。
- 价格和参数会变。页面上已标注“checked 9 December 2026”，改名/改价后请同步更新日期。
