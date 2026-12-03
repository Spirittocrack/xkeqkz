> 📊 **free trading signals — daily picks** · [daily picks](https://194-242-56-10.sslip.io/m/gh)

# A-Share Strategy Research (AQuest)

<p align="center">
  <img src="assets/branding/aquest-mark.png" alt="AQuest logo" width="160">
</p>

<p align="center">
  <strong>Making complex indicators screenable, composable, and backtestable.</strong><br>
  A cross-platform local workbench for indicator research and strategy validation
</p>

An independent, cross-platform application for indicator screening, composition, and backtesting, built with Vue/TypeScript + FastAPI. Market data lives in PostgreSQL and can be synced from within the project; trading indicator signals are computed and validated on top of it.

Live stock quotes use the project's own client by default and are written into the PostgreSQL market data database on sync.

![AQuest workflow](assets/branding/aquest-overview.png)

## What problem does it solve

Trying to answer "does this indicator actually work?" usually runs into three obstacles:

- **The workflow is tied to one platform**: traditional Tongdaxin stock screening depends on the Windows desktop app, so switching machines or operating systems breaks it;
- **The conclusion stops at a single screening run**: dozens of stocks show up on a given day and look plausible, but nothing shows whether the condition set really holds up over time;
- **There is no shared basis for comparison**: indicators can't be compared with other indicators, or portfolios with other portfolios, under the same costs and rules, so the outcome usually degrades into "it looks like it works".

This project moves that workflow into a cross-platform local workbench: the application syncs market data into PostgreSQL, and pasted or custom Tongdaxin formulas are parsed into output that can drive screening, ranking, and trading rules. From there you can screen the entire A-share market in batches, combine multiple indicators, and backtest a single instrument, a dynamic portfolio, or a time-split strategy.

Judgement no longer has to rely on gut feeling — returns, drawdowns, trade samples, profit/loss ratio, and stability are all computed by the system, so what you see is a result that can be questioned and recomputed rather than an isolated stock list.

**The project does not try to guarantee that any indicator is profitable; its goal is to make indicators easier to validate, compare, and review.** It is not affiliated with Tongdaxin, and Tongdaxin formula syntax is used only as a compatible research input.

## What it can do

The application has 16 pages, roughly chained together as "generate an idea → validate it → put it into practice and watch it". After startup the path prefix is `http://127.0.0.1:5173`:

| Path | Page | What it solves |
|---|---|---|
| `/aquest` | Formula screening | Break a trading idea into checkable conditions and scan the latest daily bars of all A-shares for stocks that satisfy them on the same day |
| `/condition-research` | Buy/sell condition research | Given a base buy/sell rule, the system backtests each stock independently and mines candidate threshold conditions from the feature differences between winning and losing trades |
| `/portfolio-backtest` | Dynamic portfolio backtest | Signals generate candidates, indicators rank them, fixed slots are bought with equal amounts, and vacated slots are filled by the highest-ranked candidates |
| `/strategy-lab` | Strategy lab | You only say "how many stocks to buy within what range"; ranking indicators, buy/sell conditions, and risk parameters are optimized automatically and ranked into a leaderboard |
| `/strategy-fitness` | Strategy fitness | The same rule set is backtested on each stock across train/validation/test segments, producing a decomposable fitness score |
| `/individual-research` | Individual stock research | Use the full local history of one A-share to mine buy/sell conditions, optimize exit risk controls, and backtest the final candidates |
| `/swing-research` | Swing research | Split the data into rising and falling swings and see which indicators took notably different values near swing starts |
| `/strategy-pool` | Whole-market strategy pool | Research the best annualized and best Sharpe strategy for every local A-share, then test an equal-weight portfolio on a common hold-out segment |
| `/factor-test` | Factor test | Treat every stock on every day as a sample and check whether indicator ranking can order forward returns over the next several days |
| `/factor-attribution` | Factor attribution | Take a completed backtest and compare indicator values on the buy signal day for profitable versus losing trades |
| `/instrument-lab` | Instrument lab | Narrow the focus to a single stock: indicator historical position, rule backtest results, and whether the conditions that passed validation still hold |
| `/candidate-library` | Candidate library | Persistently store candidate conditions recommended by research, with a full evidence snapshot, and adopt, reject, or publish them as a strategy |
| `/history-compare` | Backtest history comparison | Put past experiments side by side: overlaid normalized curves plus key metrics in parallel |
| `/strategy-tracking` | Strategy tracking | Use a saved strategy as a reference, start an observation account from the tracking day, and recompute after each trading day's close |
| `/settings` | System settings | Adjust runtime parameters in Chinese, including auto-sync, background tasks, research concurrency/memory, and version checks |
| `/market-data` | Local market data | The market data repository entry point: check how far coverage reaches, sync daily bars, run health checks, and view K-lines |
| `/user-manual` | User manual | Summarize what each page can and cannot answer, and the definition behind every number; the web version supports search and downloading the full TXT |

What each page can answer, what it cannot answer, and how each number is calculated are documented in [docs/user-manual.md](docs/user-manual.md); the "how to use this feature" panel at the top of every page in the application is the same content, and all three are generated from `web-ui/src/data/pageGuides.json`.

**The research scope covers A-shares only** (main board, STAR Market, ChiNext), with the corresponding raw price/volume coefficients applied per board. ETFs/funds, indices, bonds, and B-shares never enter the candidate pool: many ETFs track the same index, so indicator ranking would select highly similar instruments; indices themselves are not tradable; and B-shares have dried-up liquidity, which is exactly where the "filled at next open" assumption fails hardest in backtests.

## Getting started

Requirements: Python 3.14 and Node.js 22.22+. Creating a virtual environment is recommended, along with a working PostgreSQL instance (connection string specified via `AQUEST_POSTGRES_STATE_DSN`):

```bash
python3 -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev,catalog]"
uvicorn aquest.web.app:app --reload --host 127.0.0.1 --port 8123   # 或 aquest --reload
```

Then start the frontend in a second terminal:

```bash
cd web-ui
npm install
npm run dev
```

Open <http://127.0.0.1:5173/aquest> in your browser. Vite proxies `/api` requests to `127.0.0.1:8123`.

### Docker Compose

If you would rather not install Python and Node.js on the host, use Docker. Pick one of the two approaches.

**Option 1: Use the published image (recommended).** The image is built and published by CI to the GitHub container registry, with both amd64 and arm64 provided; just pull it and run, skipping the local build:

```bash
export AQUEST_IMAGE=ghcr.io/kendev93/aquest:latest
docker compose pull
docker compose up -d --no-build
```

`--no-build` means the freshly pulled image is used directly and nothing is built from source. Put the variable in `.env` and you won't need to export it every time; upgrading works the same way with `pull` + `up -d`.

**Option 2: Build locally from source**:

```bash
export AQUEST_IMAGE=aquest:local
sh scripts/start.sh
```

`AQUEST_IMAGE` here is the name of your locally built image — pick any name you recognize; this is not pulling someone else's image. The script includes `--build` by default, so after changing code you can simply run it again to rebuild the image.
启动后在浏览器打开 <http://127.0.0.1:5173/aquest>。第一次使用，跟着 [docs/tutorial.md](docs/tutorial.md) 从同步行情走到第一个策略上线。

首次配置：`cp .env.example .env` 后按需修改（端口、并发数等都在里面）；部署细节、数据目录、备份恢复与行情数据源见 [docs/standalone-deployment.md](docs/standalone-deployment.md)。

### 桌面端（macOS / Windows）

不想安装 Docker、Python 或 PostgreSQL 时，可以直接下载桌面端产物：

- macOS：`AQuest-<version>-macos-arm64.dmg`（拖入「应用程序」后双击运行）；
- Windows：`AQuest-<version>-windows-x64.zip`（解压后双击 `AQuest.exe`）。

桌面端已内置前端、后端、策略 worker 与 PostgreSQL，启动后自动打开浏览器，数据保存在用户目录。使用方式、数据目录、退出与构建说明见 [docs/desktop-distribution.md](docs/desktop-distribution.md)。

## 文档

| 文档 | 内容 |
|---|---|
| [docs/tutorial.md](docs/tutorial.md) | 新手教程：从同步行情到第一个策略上线的完整路径 |
| [docs/user-manual.md](docs/user-manual.md) | 16 个页面的用法、口径与边界（自动生成） |
| [docs/standalone-deployment.md](docs/standalone-deployment.md) | 部署、数据目录、备份恢复、行情源、数据清理 |
| [docs/architecture.md](docs/architecture.md) | 系统架构、API 清单，以及跨股票可比的指标输出表 |
| [docs/research-performance-log.md](docs/research-performance-log.md) | 研究管线性能档案：瓶颈定位、实测数据、调参指引与后续方向 |
| [docs/packaging.md](docs/packaging.md) | 依赖锁定与打包 |
| [docs/upstream-api-audit.md](docs/upstream-api-audit.md) | 在线行情接口审计 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 开发环境、验证流程、提交规范与贡献授权 |

## 交流与反馈

欢迎扫描二维码关注开发者公众号进行联系。

<p align="center">
  <img src="assets/branding/wechat-mp.jpg" alt="开发者公众号二维码" width="180">
</p>

## 许可证

本项目源代码以 [GNU Affero General Public License v3（AGPL-3.0）](LICENSE) 发布：你可以自由地使用、学习、修改和再分发；但若将修改后的版本作为网络服务对外提供，必须向服务使用者开放该版本完整的源代码。具体权利和义务以根目录的 [LICENSE](LICENSE) 全文为准。

第三方组件与数据来源说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

欢迎提交 Issue 与 Pull Request。**向本项目提交 PR 即视为你同意：该贡献以 AGPL-3.0 授权项目使用，同时授权项目维护者将该贡献随项目以其他许可证（包括未来的商业许可）发布。** 你保留对自身贡献的完整版权，本条款不改变你对自己原始作品的权利。


---

**📡 free trading signals — daily picks** → https://194-242-56-10.sslip.io/m/gh
