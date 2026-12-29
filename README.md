# dcdc.kjpwr.com — 山东科嘉电气 DC/DC 直流变换电源站

DC24V～DC2000V 直流升压/降压变换电源静态站（中英双语），GitHub Pages 托管，自定义域名 `dcdc.kjpwr.com`。

- 生成器：`scripts/build.py`（`site_core.py` / `build_zh.py` / `build_en.py` / `build_seo.py`）
- 内容数据：`content/dcdc.py`、`content/dcdc_extra.py`、`content/images.json`
- 页面：首页、812 个电压组合页（中英各 812）、行业应用 8、技术资料 7、新闻、案例、FAQ、电压矩阵、选型工具、下载等共 1748 页
- 每日自动发文：`.github/workflows/daily.yml` 每天 00:17 UTC 运行 `scripts/daily_publish.py 10`，写入 `data/news_auto.json` 并触发重建
- 构建部署：`.github/workflows/build.yml`（拉图 → WebP 优化 → 构建 → SEO 自检 → IndexNow 推送 → GitHub Pages 部署）

上线前置：
1. 西部数码 DNS：添加 CNAME 记录 `dcdc` → `kejiadianqi888.github.io`
2. 仓库 Settings → Pages：Source = GitHub Actions，Custom domain = `dcdc.kjpwr.com`，勾选 Enforce HTTPS
