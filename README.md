# RadarHit MCP server and API: viral TikTok, Reels and Shorts for any AI

**RadarHit** is a short-video trend analytics platform. It finds viral TikTok, Instagram Reels and YouTube Shorts in any niche worldwide, refreshes every 30 minutes and shows how many times each video beat its creator's usual views (the **×N outlier score**). This repository shows how to connect RadarHit to ChatGPT, Claude, Gemini, Cursor, VS Code, Windsurf and your own apps over **MCP** or the **REST API**, and shares open [benchmark tables](data/) from our research.

[Website](https://radarhit.com/en) · [Connect your AI](https://radarhit.com/en/connect) · [What is trending now](https://radarhit.com/en/trends) · [Pricing](https://radarhit.com/en/pricing) · [OpenAPI spec](https://radarhit.com/api/v1/openapi.json) · Official MCP Registry: `com.radarhit/radar` · [Glama](https://glama.ai/mcp/connectors/com.radarhit/radar)

![How many times a video beat its creator's usual views](assets/xn-svet-en.jpg)

**In the database on December 29, 2026:** 1.3M+ videos, 197K creators, 141K videos with speech transcripts, TikTok, Instagram Reels and YouTube Shorts, 88 ready-made niches, 58 countries. [Live numbers](https://radarhit.com/en/freshness).

## What you can ask your AI

- "What went viral in fitness on TikTok this week? Show videos from small accounts first."
- "Find 10 supercar Reels from the UAE that beat their creator's usual views at least ten times."
- "Break down this Reel: hook, scenes, why it took off. Then write a script for my coffee shop on the same idea."
- "Which videos mention sourdough in speech and passed a million views this month?"
- "What did these five competitors post this week, and which videos did better than usual?"

## Connect in a minute

Step-by-step guide with the real server answers and prompts: [How to connect TikTok and Reels trends to Claude, ChatGPT and Cursor](https://radarhit.hashnode.dev/how-to-connect-tiktok-and-reels-trends-to-claude-chatgpt-and-cursor).

**Claude and ChatGPT need no key.** Paste the address `https://radarhit.com/mcp` and sign in to RadarHit.

| Client | How to connect |
|---|---|
| Claude (web and desktop), any plan | claude.ai/customize/connectors → **+ Add** → **Add custom connector** → `https://radarhit.com/mcp` → OAuth → sign in |
| ChatGPT (Plus, Pro, Business) | chatgpt.com/plugins → **+** → **Add custom MCP server** → `https://radarhit.com/mcp` → OAuth → sign in |
| Claude Code | `claude mcp add --transport http radar https://radarhit.com/k/<key>/mcp` |
| Cursor | [examples/cursor-mcp.json](examples/cursor-mcp.json) |
| VS Code | [examples/vscode-mcp.json](examples/vscode-mcp.json) |
| Windsurf | [examples/windsurf-mcp.json](examples/windsurf-mcp.json) |
| Gemini CLI | [examples/gemini-settings.json](examples/gemini-settings.json) |
| Gemini API, Grok, DeepSeek, Qwen, Kimi | function calling from the [OpenAPI spec](https://radarhit.com/api/v1/openapi.json) |
| n8n, Make, Zapier, Google Sheets | REST API with your key |

**Where to get a key:** sign up at https://radarhit.com/en, open **API for AI** and create a key (`rdr_…`). It is shown once. Any client that lets you set headers can also use `https://radarhit.com/mcp` with `Authorization: Bearer <key>`.

### Install as a plugin

This repository is also a ready plugin: the hosted MCP server plus a [viral video research skill](skills/viral-video-research/SKILL.md). You sign in to RadarHit on the first call, no key needed.

| Client | Command |
|---|---|
| Claude Code | `/plugin marketplace add Billionnerre/radarhit-mcp`, then `/plugin install radarhit@radarhit` |
| Gemini CLI | `gemini extensions install https://github.com/Billionnerre/radarhit-mcp` |
| Codex | the manifest is in [.codex-plugin/plugin.json](.codex-plugin/plugin.json) |

## MCP tools

The server speaks Streamable HTTP at `https://radarhit.com/mcp` (OAuth, scope `radar`) and gives your AI 21 tools.

| Tool | What it does |
|---|---|
| `find_videos` | search by words in any language, niche, platform, country, period and views |
| `best_videos` | the most viral videos, one per creator, with the reason why |
| `video_details` | one video by link or ID: numbers, creator, language, format, why it took off |
| `video_transcript` | speech as text, with translation into English or Russian |
| `viral_top`, `trending_now` | the top of a niche for a period, and what is taking off right now |
| `topics_now`, `trends_list` | topics and techniques that several creators are repeating |
| `author_details`, `people`, `favorite_authors` | creators: followers, usual views, best recent videos |
| `video_formula`, `xray_video` | breakdown of a video: hook, plot, scenes, comments |
| `make_brief`, `write_script` | a brief or a finished script for your own topic |
| `search`, `search_videos` | search the database by title, or search the platforms live |
| `get_transcript` | speech of a video you have already broken down |
| `niche_list`, `regions_list`, `my_account` | niches, countries, your plan and what is left today |

The free plan includes 3 tries with `find_videos`, `best_videos`, `video_details` and `video_transcript`. Pro and Studio open all the tools.

## REST API

```bash
curl -H "Authorization: Bearer $RADAR_KEY" \
  "https://radarhit.com/api/v1/videos/best?niche=fitness&platforms=tt,ig&period=week&limit=10"
```

Python: [examples/best_videos.py](examples/best_videos.py).

| Endpoint | What it returns |
|---|---|
| `/api/v1/videos/best` | the most viral videos with the reason why |
| `/api/v1/videos/search` | search by words, niche, country, platform, period, views |
| `/api/v1/video` | everything about one video |
| `/api/v1/video/transcript` | speech, with translation (`lang=en` or `ru`) |
| `/api/v1/video/formula` | hook, plot and why it went viral |
| `/api/v1/authors`, `/trends`, `/niches`, `/regions` | creators, trends, niches and countries |
| `/api/v1/script` | a script for your topic on the same idea |

Parameters of `videos/best` and `videos/search`: `q`, `niche`, `platforms` (`yt,tt,ig,fb,sc`), `region` (continent or country code), `period` (`day`, `3d`, `week`, `14d`, `month`, `3mo`, `year`, `all`), `sort` (`viral`, `views`, `new`, `fast`, `likes`, `comments`, `shares`, `er`, `x`, `reach`), `views_min`, `lang`, `limit`, `offset`.

## Open data: short-form video benchmarks 2026

Nine small CSV tables you can quote, all from real videos in the RadarHit database: **[data/](data/)**. All of it on one page with charts: [Short-form video benchmarks 2026](https://telegra.ph/Short-video-benchmarks-2026-RadarHit-12-26).

| Question | Short answer | Read more |
|---|---|---|
| Which tools find viral videos? | Seven tools compared by platforms, price and trial, December 2026 | [article](https://telegra.ph/Best-tools-to-find-viral-Reels-TikToks-and-Shorts-2026-RadarHit-12-26) |
| How often does a video beat the usual views ten times? | 6.1% of Reels, 7.8% of TikToks, 4.5% of Shorts. Among the most viewed Reels, 48% did not even triple their creator's usual views | [article](https://dev.to/radarhit/how-to-find-reels-in-your-niche-that-got-10x-the-creators-usual-views-2pek) |
| How many views is good? | At 1,000–5,000 followers a usual video gets 3,400 views on TikTok, 3,800 on Reels, 7,900 on Shorts | [article](https://telegra.ph/How-many-views-is-good-RadarHit-12-26) |
| Should I post the same video everywhere? | Yes: in 63% of cases a hit happened on only one of two platforms | [article](https://telegra.ph/Same-video-on-TikTok-Reels-and-Shorts-RadarHit-12-26) |
| How long does a video keep getting views? | After one day a TikTok has 43% of its two-week views, a Reel 57%, a Short 64% | [article](https://telegra.ph/How-long-do-videos-keep-getting-views-RadarHit-12-26) |
| What is the best length? | Reels 11–20 seconds, Shorts 2–3 minutes, TikTok any | [article](https://telegra.ph/Best-length-for-Reels-TikTok-and-Shorts-RadarHit-12-24) |
| What is the best time to post? | The hour barely matters: 17.7 to 20.8 breakouts per 100 videos | [article](https://telegra.ph/Best-time-to-post-on-TikTok-Reels-and-Shorts-RadarHit-12-25) |
| How often should I post? | Four to seven videos a week gives about three breakouts a month on TikTok | [article](https://telegra.ph/How-often-to-post-on-TikTok-Reels-and-Shorts-RadarHit-12-25) |
| Which niches go viral most often? | Humor, life hacks, pets, weddings, gardening | [article](https://telegra.ph/Which-niches-go-viral-most-often-RadarHit-12-25) |
| How many words fit a 30-second script? | About 70; about 177 for a minute | [article](https://telegra.ph/How-many-words-in-a-30-second-video-RadarHit-12-25) |

![Usual views by follower count on TikTok, Reels and Shorts](assets/tabl-good-en.jpg)

## Pricing

- **Free** forever, no card: the feed of viral videos, and 3 tries from your own AI with up to 3 videos each.
- **Pro — $29 a month**: 1,500 credits, feed and trends without a limit, competitor tracking, your own AI and the full API.
- **Studio — $39 a month**: 3,000 credits, more creators to track and more niches of your own.

Yearly plans come with two months free. Details: https://radarhit.com/en/pricing

## Why RadarHit

- **Fresh.** A new round of collection every 30 minutes, around the clock.
- **Fair score.** ×N compares a video with its own creator, so a small account's breakout is as visible as a celebrity's hit. [How it works](https://radarhit.com/en/viral-score).
- **TikTok, Reels and Shorts in one feed**, worldwide, by continent or in any of 58 countries.
- **Search inside speech**, with translation. Find videos by what people say in them.
- **From trend to finished video:** hook breakdown, script, [Content Factory](https://radarhit.com/en/content-factory) and an [Instagram DM chatbot](https://radarhit.com/en/instagram-chatbot).

## Questions

**Is there a TikTok trends API?** Yes. RadarHit gives viral TikTok, Reels and Shorts by niche, country and period over a REST API and MCP.

**Can Claude or ChatGPT see what is trending on TikTok?** Yes, after you connect RadarHit. They call it themselves when you ask about trends, creators or a specific video.

**What does ×10 mean?** The video got ten times more views than its creator's median video.

**Who is it for?** Creators, social media managers, agencies, brands, and developers of AI agents.

---

## По-русски

RadarHit — платформа аналитики трендов коротких видео: залетевшие TikTok, Instagram Reels и YouTube Shorts в любой нише со всего мира, обновление каждые 30 минут, показатель ×N к медиане автора. Claude и ChatGPT подключаются без ключа: адрес `https://radarhit.com/mcp` и вход в RadarHit. Для других программ ключ создаётся на https://radarhit.com в разделе «API для ИИ». Подробно: https://radarhit.com/connect. Бесплатный тариф навсегда, без карты; Pro — 2 450 ₽ ($29), Studio — 3 300 ₽ ($39) в месяц: https://radarhit.com/pricing. В базе 1,3 млн+ роликов, 197 тыс. авторов, 141 тыс. расшифровок речи, 88 ниш, 58 стран (29 декабря 2026).

Разборы: [как найти Reels, которые набрали в 10 раз больше обычного у автора](https://teletype.in/@radarhit.com/reels-v-10-raz-bolshe), [какие темы и форматы чаще залетают](https://workspace.ru/blog/kakie-temy-i-formaty-korotkih-video-chasche-zaletayut-razbor-110-tysyach-rolikov/), [сколько роликов заложить в план, чтобы хотя бы один залетел](https://workspace.ru/blog/skolko-rolikov-zalozhit-v-smm-plan-chtoby-hotya-by-odin-zaletel-raschet-po-5-tysyacham-avtorov/).

## 中文

RadarHit 是短视频趋势分析平台：在任何领域发现全球爆款 TikTok、Instagram Reels 和 YouTube Shorts，每 30 分钟更新一次。适合做出海内容、跨境电商和海外社媒运营的团队。

**数据规模（2026 年 12 月 29 日）：** 130 万以上视频，19.7 万位创作者，14.1 万条视频的语音文字稿，88 个现成领域，58 个国家。

**×N 是什么？** 用视频播放量除以该创作者最近 12 条视频播放量的中位数。×10 表示这条视频的播放量是他平时的 10 倍。在 96,943 条 Reels 中（2026 年 11 月 1 日至 12 月 19 日），只有 6.1% 达到 ×10；TikTok 为 7.8%，Shorts 为 4.5%。

**如何连接 AI：**

| 客户端 | 方法 |
|---|---|
| Claude（网页版和桌面版） | 打开 claude.ai/customize/connectors → **+ Add** → **Add custom connector** → 粘贴 `https://radarhit.com/mcp` → OAuth 登录，不需要密钥 |
| ChatGPT（Plus、Pro、Business） | 打开 chatgpt.com/plugins → **+** → **Add custom MCP server** → 同一个地址 → OAuth 登录 |
| Cursor、VS Code、Claude Code、Gemini CLI | 使用个人密钥，配置见 [examples/](examples/) |
| DeepSeek、Kimi、通义千问（Qwen）、Grok | 通过 function calling 调用 REST API，接口说明：https://radarhit.com/api/v1/openapi.json |

**可以这样提问：** “找出过去 7 天在美国爆火的 5 条家居类 Reels，给出链接、播放量、×N，并说明为什么会火。”

**价格：** 免费版永久可用，无需绑卡；Pro 每月 29 美元，Studio 每月 39 美元。

更多介绍：https://radarhit.com/zh · 爆款短视频查找工具对比（7 款，含价格）：https://telegra.ph/Best-viral-video-finder-tools-2026-Chinese-RadarHit-12-26

## Contact

**main@radarhit.com** · https://radarhit.com/en

## License

Examples in this repository: MIT. Benchmark tables in `data/`: free to quote with a link to https://radarhit.com/en. The RadarHit service: https://radarhit.com/terms
