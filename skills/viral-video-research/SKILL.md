---
name: viral-video-research
description: Find short videos that went viral in a niche, explain why they worked, and turn one into a script. Use when the user asks what is trending on TikTok, Instagram Reels or YouTube Shorts, wants outlier videos, wants competitors' best videos, or needs a script based on a proven video.
---

# Viral video research with RadarHit

Uses the RadarHit MCP server (`https://radarhit.com/mcp`). If a tool call asks for sign-in, tell the user to sign in to RadarHit; a free account is enough to start.

## Find

1. Get the niche, platform, country and period from the request. If the niche is unclear, call `niche_list` and offer the closest ones.
2. For "what went viral", call `best_videos` or `viral_top`. For a topic in the user's own words, call `find_videos`. For what is taking off right now, call `trending_now`.
3. Show a short table: link, creator, views, ×N (how many times the video beat its creator's usual views), age.

A high ×N from a small creator says more about the idea than a big number of views from a famous one. Point these out.

## Explain

1. Call `video_details` for the numbers and `video_transcript` for the speech.
2. Call `video_formula` for the hook, plot and scenes.
3. Say what carried the video: the hook, the format, the topic or the creator's own audience. Separate what the data shows from your own guess.

## Write

1. Ask for the user's topic and language if they are missing.
2. Call `write_script`, or write the script yourself from the breakdown.
3. Keep the structure and the pace of the source video. Do not copy its wording.

## Limits

- Numbers are measured on a schedule, not live. Give the time of the measurement when it matters.
- The free plan includes a few tries with `find_videos`, `best_videos`, `video_details` and `video_transcript`; Pro and Studio open the rest. When a tool reports a limit, tell the user instead of retrying.
