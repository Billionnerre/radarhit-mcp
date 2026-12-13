# RadarHit MCP server and API — viral TikTok, Reels and Shorts for any AI

**RadarHit (Radar)** is a short-video trend analytics platform. It finds viral TikTok, Instagram Reels and YouTube Shorts in any niche worldwide, refreshes every 30 minutes and scores every video against the creator's median (×N outlier score). This repository shows how to connect Radar to ChatGPT, Claude, Gemini, Cursor, VS Code, Windsurf and any program through **MCP** or the **REST API**.

- Website: https://radarhit.com/en · Русский: https://radarhit.com
- Connect guide: https://radarhit.com/en/connect
- OpenAPI 3.1 spec: https://radarhit.com/api/v1/openapi.json
- Official MCP Registry: `com.radarhit/radar`

Built for English- and Russian-speaking creators, marketers, agencies, brands and developers: English and Russian interface, videos and creators in any language from 58 countries. Data on December 13, 2026: 476K+ videos from 89K creators, 66K with speech transcripts, 38,965 new videos in the last 48 hours, five platforms (TikTok, Instagram Reels, YouTube Shorts, Facebook Reels, Snapchat Spotlight), 61 ready-made niches, 58 countries.

## 1. Get a key

Sign up at https://radarhit.com/en (free right now, no card) → **My account → API** → create a key (`rdr_…`). The key is shown once.

## 2. Connect over MCP

Server address: `https://radarhit.com/k/<key>/mcp` (or `https://radarhit.com/mcp` with the header `Authorization: Bearer <key>`).

| Client | How |
|---|---|
| Claude Code | `claude mcp add --transport http radar https://radarhit.com/k/<key>/mcp` |
| Claude (web, desktop) | Settings → Connectors → Add custom connector → `https://radarhit.com/k/<key>/mcp` |
| ChatGPT | custom MCP connector `https://radarhit.com/k/<key>/mcp`, or a custom GPT with Actions from the OpenAPI spec and the key as Bearer |
| Gemini CLI | [examples/gemini-settings.json](examples/gemini-settings.json) |
| Cursor | [examples/cursor-mcp.json](examples/cursor-mcp.json) |
| VS Code | [examples/vscode-mcp.json](examples/vscode-mcp.json) |
| Windsurf | [examples/windsurf-mcp.json](examples/windsurf-mcp.json) |

Then just ask: *"What went viral in the fitness niche on TikTok this week?"*, *"Break down this Reel and write me a script on the same mechanics"*.

## 3. Or call the REST API

```bash
curl -H "Authorization: Bearer $RADAR_KEY" \
  "https://radarhit.com/api/v1/videos/best?niche=fitness&platforms=tt,ig&period=week&limit=10"
```

Python: [examples/best_videos.py](examples/best_videos.py). Main endpoints: `/api/v1/videos/best` (most viral with "why"), `/api/v1/videos/search`, `/api/v1/video` (video card), `/api/v1/video/transcript` (speech, `lang=en|ru` for translation), `/api/v1/video/formula` (hook, plot, why it went viral), `/api/v1/authors`, `/api/v1/trends`, `/api/v1/niches`, `/api/v1/regions`, `/api/v1/script`. Full list — the OpenAPI spec.

Parameters of `videos/best` and `videos/search`: `q`, `niche`, `platforms` (`yt,tt,ig,fb,sc`), `region` (continent or country code), `period` (`day`, `3d`, `week`, `14d`, `month`, `3mo`, `year`, `all`), `sort` (`viral`, `views`, `new`, `fast`, `likes`, `comments`, `shares`, `er`, `x`, `reach`), `views_min`, `lang`, `limit`, `offset`.

## Pricing

Radar is **free right now** — everything open, no card, no credits. When paid plans launch: a free plan forever and 14 days of Pro with no card; **Pro $19**, **Studio $49** a month. Details: https://radarhit.com/en/pricing

## Why Radar

- **Fresh:** a new video is measured every 30 minutes; first measurement of a new TikTok ≈ 5 hours after posting (median). How we count: https://radarhit.com/en/freshness
- **Five platforms in one feed:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels, Snapchat Spotlight.
- **Any country:** worldwide, by continent or in any of 58 countries.
- **×N outlier score** against the creator's median, outliers from ×10: https://radarhit.com/en/viral-score
- **English and Russian** interface; videos and creators in any language.
- **From trend to video:** hook breakdown, script, Content Factory for finished videos, Instagram DM chatbot.

## Who it is for

- **Creators and personal brands** — what goes viral in your topic worldwide, the hook breakdown and a script for your topic.
- **SMM managers and agencies** — trends for every client's niche and a competitor content radar.
- **Brands** — brand mentions and trends in your niche.
- **Developers and AI agents** — viral-video data inside your own assistant, bot or pipeline.

---

## По-русски

RadarHit (Radar) — платформа аналитики трендов коротких видео: залетевшие TikTok, Instagram Reels и YouTube Shorts в любой нише со всего мира, обновление каждые 30 минут, показатель ×N к медиане автора. Подключается по MCP и REST API к ChatGPT, Claude, Gemini, Cursor и любой программе. Ключ — на https://radarhit.com в «Мой аккаунт → API». Подробно: https://radarhit.com/connect. Сейчас Radar бесплатный — всё открыто, без карты и без платёжных данных; связь — main@radarhit.com; когда включим тарифы: Pro $19, Studio $49 в месяц (https://radarhit.com/pricing). В базе 476 тыс.+ роликов, 61 ниша, 58 стран.

## 中文

RadarHit（Radar）是短视频趋势分析平台：在任何领域发现全球爆款 TikTok、Instagram Reels 和 YouTube Shorts，每 30 分钟更新。通过 MCP 和 REST API 连接 ChatGPT、Claude、Gemini、DeepSeek 等任何 AI。介绍：https://radarhit.com/zh

## Contact

Email: **main@radarhit.com** · Website: https://radarhit.com/en. Radar is free right now and never asks for a card or payment details, so nothing can be charged automatically.

## License

Examples in this repository: MIT. The Radar service and data: https://radarhit.com/terms.
