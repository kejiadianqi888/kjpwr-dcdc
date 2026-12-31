# dcdc.kjpwr.com — 山东科嘉电气 DC/DC 直流变换电源站

DC24V～DC2000V 直流升压/降压变换电源静态站（中英双语），GitHub Pages 托管，自定义域名 `dcdc.kjpwr.com`。

- 生成器：`scripts/build.py`（`site_core.py` / `build_zh.py` / `build_en.py` / `build_seo.py` / `build_seo_content.py`）
- 内容数据：`content/dcdc.py`、`content/dcdc_extra.py`、`content/dcdc_extra_products.py`、`content/dcdc_seo_zh.py`、`content/dcdc_seo_en.py`、`content/images.json`
- 页面：首页、812 个电压组合页（中英各 812）+ 32 个关键词补充电压产品页（中英各 32）、行业应用 8、技术资料 7+14 篇中文/9 篇英文专题文章、新闻、案例、FAQ、电压矩阵、选型工具、下载等共 1836 页
- 关键词自动分类：`scripts/classify_keywords.py`（读取关键词总表 CSV，按 已有精准页 / 新增产品页 / 新增文章页 分类，映射写入 `data/keyword_content_map.json`）
- 自动扩词与发布：`scripts/auto_expand_publish.py`（读取 `content/auto_product_bank.json` 与 `content/auto_article_bank.json`（如存在），按未发布项追加到 `data/auto_content.json`，生成 `data/auto_expanded_keywords.csv` 与 `data/auto_expand_state.json`；默认每批 24 个产品电压组合、4 篇中文专题、2 篇英文专题，可重复执行继续发布剩余组合；内容结构遵循 `superseo-skills` 与 `geo-seo-claude` 的直接回答、参数/步骤表、FAQ、内链和 TechArticle/FAQPage 口径）
- 当前自动扩词批次：24 个新电压组合（中英各 24 个产品页）+ 4 篇中文专题文章 + 2 篇英文专题文章，新增关键词 512 条
- 每日自动发文：`.github/workflows/daily.yml` 每天 00:17 UTC 运行 `scripts/daily_publish.py 10`，写入 `data/news_auto.json` 并触发重建
- 构建部署：`.github/workflows/build.yml`（拉图 → WebP 优化 → 构建 → SEO 自检 → IndexNow 推送 → GitHub Pages 部署）

上线前置：
1. 西部数码 DNS：添加 CNAME 记录 `dcdc` → `kejiadianqi888.github.io`
2. 仓库 Settings → Pages：Source = GitHub Actions，Custom domain = `dcdc.kjpwr.com`，勾选 Enforce HTTPS

## 相关站点

- 公司产品站：https://demo.sdkjdq.com/
- 频率转换知识库（50Hz/60Hz、400Hz、电压转换）：https://a.kjpwr.com/
- 船用岸电 / 变频电源：https://andian.kjpwr.com/
- 特殊频率（100-2000Hz）电源：https://freq.kjpwr.com/

