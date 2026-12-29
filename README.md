<p align="center"><img width="100%" src="banner.svg" alt="Lowpoint · WelOPC / JARVIS-OS / Yudun"></p>

<p align="center"><b>简体中文</b>　 /　 <a href="README_EN.md">English</a></p>

## 你好，我是 Lowpoint

我做的三个开源项目，起点都是工作中反复遇到的问题：每天的 AI 新闻里哪些值得看？隔了几天，助手还能接着上次的进度工作吗？训练模型之前，哪些样本值得再看一眼？

<p align="center"><a href="https://github.com/lowpoint01/welopc.com"><img width="32%" src="assets/welopc.svg" alt="WelOPC"></a> <a href="https://github.com/lowpoint01/JARVIS-OS"><img width="32%" src="assets/jarvis.svg" alt="JARVIS-OS"></a> <a href="https://github.com/lowpoint01/yudun"><img width="32%" src="assets/yudun.svg" alt="语盾 Yudun"></a></p>

## 01　[WelOPC](https://github.com/lowpoint01/welopc.com) · AI 信息雷达与工作流

同一条模型发布经常会被多个渠道转述。WelOPC 把 RSS、GitHub 和技术社区的报道合并去重，整理成日报，再从中筛选适合独立开发者的工具。

[场景包演示](https://github.com/lowpoint01/welopc.com/blob/main/docs/readme/demo.gif) · [采集与筛选](https://github.com/lowpoint01/welopc.com/tree/main/app/src/ecom_research) · [工作台源码](https://github.com/lowpoint01/welopc.com/tree/main/app/frontend-vue)

### WelOPC 的 6 个 npm 包

- **安装工具**
  - [WelOPC CLI](https://github.com/lowpoint01/ai-welopc-cli) · 为 Agent 工作区安装场景指南和清单　[npm ↗](https://www.npmjs.com/package/@ai-welopc/cli)
  - [WelOPC Classic](https://github.com/lowpoint01/welopc-cli) · 配置 AI 热点追踪与自媒体选题　[npm ↗](https://www.npmjs.com/package/welopc-cli)
- **内容创作**
  - [Content Factory](https://github.com/lowpoint01/ai-welopc-opc-content-factory) · 整理图文素材，预演公众号草稿导入　[npm ↗](https://www.npmjs.com/package/@ai-welopc/opc-content-factory)
  - [Writing Method](https://github.com/lowpoint01/ai-welopc-writing-method-scene-pack) · 把实测笔记整理为可复验的文章　[npm ↗](https://www.npmjs.com/package/@ai-welopc/writing-method-scene-pack)
- **视频制作**
  - [Try-On Studio](https://github.com/lowpoint01/ai-welopc-opc-womenswear-tryon-video-factory) · 规划服装试穿镜头，估算视频生成成本　[npm ↗](https://www.npmjs.com/package/@ai-welopc/opc-womenswear-tryon-video-factory)
  - [Drama Agent](https://github.com/lowpoint01/welopc-opc-drama-agent) · 用角色卡、分镜和混音计划衔接短剧制作　[npm ↗](https://www.npmjs.com/package/welopc-opc-drama-agent)

## 02　[JARVIS-OS](https://github.com/lowpoint01/JARVIS-OS) · 本地个人助手

“这个项目用 pnpm，明天下午提醒我跑测试。”这句话里有一个长期偏好和一个有时限的任务。JARVIS-OS 将记忆、提醒和工具审批分开处理，也支持语音交互。

[模拟对话演示](https://github.com/lowpoint01/JARVIS-OS/blob/main/docs/readme/demo.gif) · [长期记忆](https://github.com/lowpoint01/JARVIS-OS/tree/main/src/memory) · [工具审批](https://github.com/lowpoint01/JARVIS-OS/tree/main/src/safety)

## 03　[语盾 Yudun](https://github.com/lowpoint01/yudun) · 训练数据筛查与复核

同一句话在两个数据源里被标成不同类别时，先看原文再做决定。语盾在本机排列复核优先级，支持可逆隔离、人工复核和版本化导出。演示使用虚构数据，展示了恢复一条记录后保留集的变化。

[实机演示](https://github.com/lowpoint01/yudun/blob/main/docs/readme/demo.gif) · [筛查逻辑](https://github.com/lowpoint01/yudun/blob/main/app/core.py) · [复核流程](https://github.com/lowpoint01/yudun/blob/main/app/review_sessions.py)

## 技术栈

<p align="center"><img src="assets/typescript.svg" width="23%" alt="typescript"> <img src="assets/nodedotjs.svg" width="23%" alt="nodedotjs"> <img src="assets/python.svg" width="23%" alt="python"> <img src="assets/sqlite.svg" width="23%" alt="sqlite"></p>

<p align="center"><img src="assets/vuedotjs.svg" width="23%" alt="vuedotjs"> <img src="assets/vite.svg" width="23%" alt="vite"> <img src="assets/vitest.svg" width="23%" alt="vitest"> <img src="assets/pandas.svg" width="23%" alt="pandas"></p>

## 开源数据

![Public repositories, stars, forks and language mix](assets/stats.svg)

仓库、Star 和 Fork 统计覆盖全部公开仓库。语言占比只计算 WelOPC、JARVIS-OS 和语盾三个主仓库的代码字节。 [每周更新记录](https://github.com/lowpoint01/lowpoint01/actions/workflows/stats.yml)

---

有使用场景或改进建议？欢迎在对应项目里交流，涉及数据时请使用虚构样本。

[WelOPC Issues](https://github.com/lowpoint01/welopc.com/issues) · [JARVIS-OS Issues](https://github.com/lowpoint01/JARVIS-OS/issues) · [Yudun Issues](https://github.com/lowpoint01/yudun/issues)
