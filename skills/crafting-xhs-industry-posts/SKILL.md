---
name: crafting-xhs-industry-posts
description: Use when turning an industry-chain investment or business topic into a Xiaohongshu-style content package, especially when source evidence, publish-safe finance wording, standalone cover images, carousel images, vertical video, voiceover narration, captions, hashtags, or watchlists are needed.
---

# Crafting XHS Industry Posts

## Overview

Create a sourced Xiaohongshu content package from an industry-chain topic. Treat the work as research plus packaging: first verify the industry logic, then convert it into a scroll-stopping but publish-safe title, standalone cover image, evidence-backed carousel script, generated visual assets, vertical video, editable voiceover narration, caption, tags, and a reusable source trail.

## Workflow

1. **Clarify the content angle.** Identify the target industry, the current catalyst, the audience level, the publishing format, and whether stock tickers should be masked as short names such as `中X股份`.
2. **Research before packaging.** Search recent primary or reputable sources for the catalyst, supply-demand logic, industry-chain structure, cost drivers, and risk factors. Keep source links for the final copy.
3. **Build the investment logic.** Separate upstream materials/equipment, midstream manufacturing, downstream demand, beneficiaries, and verification signals. Mark what is verified versus inferred.
4. **Prepare evidence and publish-safety.** For finance or news-driven topics, read `references/xhs-publish-safety.md`. Include at least one source evidence card or screenshot crop when source access allows; never fabricate a news screenshot.
5. **Write the viral hook.** Prefer a concrete catalyst plus number or named platform over a generic industry title, but avoid direct buy/sell or guaranteed-return language. Read `references/xhs-content-templates.md` when drafting titles, cover variants, and nine-card structure.
6. **Design the standalone cover.** Create a separate `1080x1350` cover image file, not just carousel card 1. Keep it simple: one explosive hook, one short subtitle or badge, no stock pool, no dense source strip unless the user explicitly asks. For sensitive finance posts, include a clean "boom" cover and a lower-sensitivity backup cover.
7. **Draft the carousel.** Use one idea per card. Default order: cover hook, evidence/news screenshot, what happened, industry-chain map, bottom logic, beneficiaries by segment, watchlist if needed, tracking signals, conclusion and risks.
8. **Write the editing voiceover.** When the user asks for video or a full package, include a spoken Chinese narration script for editing: a 30-60 second compact version, optional 60-90 second detailed version, card-by-card timing, and short subtitle lines. Read `references/xhs-content-templates.md` for narration templates.
9. **Generate visuals safely.** Use Imagen or image generation for clean no-text backgrounds. Add all Chinese text, numbers, source screenshots, stock names, watermarks, and disclaimers locally with deterministic rendering.
10. **Create final assets.** Export the standalone cover image and 4:5 image cards for Xiaohongshu carousel. If the user asks for video, directly generate a 9:16 MP4 from the final cards before finishing; do not stop at image export or a video plan. Add account watermark when requested. Read `references/asset-checklist.md` before final delivery.
11. **Validate before final.** Check cover dimensions/readability, image dimensions, video dimensions/duration/codec, text fit, watermark placement, source links, evidence card, voiceover timing, subtitle length, and whether the copy avoids direct buy/sell advice.

## Output Contract

Deliver these items when the user asks for the full workflow:

- A standalone cover image file, preferably `1080x1350`, with a strong but publish-safe hook.
- Nine image cards, preferably `1080x1350` for 4:5 carousel.
- At least one evidence/source card for news-driven finance topics, using a real source screenshot/crop or a clearly labeled source card.
- `1080x1920` video when the user asks for video or full landing assets. Use `scripts/make_xhs_video.py` from this skill to create it from the final cards when possible.
- A markdown copy pack with title options, caption/description, nine-card script, video voiceover narration, subtitle/timing notes, watchlist, hashtags, risk statement, and source links.
- A concise final note explaining which file to use for carousel versus video publishing.

## Rules

- Do not let image generation render Chinese text, financial numbers, stock names, or disclaimers. Generate clean backgrounds, then overlay text locally.
- Do not present masked stock names as recommendations. Use language such as "关注池", "研究线索", and "不构成买卖建议".
- Do not write captions or titles that read like荐股, guaranteed returns, or trading instructions. Prefer "产业链观察", "研究线索", "跟踪指标", and "我理解的底层逻辑".
- Do not put stock pools, long source lists, footnotes, or dense explanations on the standalone cover. Put source evidence on card 2/3 and stock observations later.
- Do not use generic titles when a stronger catalyst exists. Prefer "Rubin一块板要1.2万颗MLCC？" over "MLCC产业链拆解".
- Do not hide weak evidence. If a catalyst is from one source or market rumor, say so and lower confidence.
- Do not fabricate screenshots, news pages, stock charts, filings, or source logos. Use real screenshots/crops when available; otherwise create a text source card and label it clearly.
- Keep screenshots and preview sheets in the output folder when useful, but final deliverables should be easy to identify.
- When a video is requested, include an actual MP4 deliverable and ffprobe-style validation details in the final QA. If video creation fails, report the command/error and still deliver the cards and copy pack.
- When video is requested, include editable voiceover text in the copy pack. Do not simply repeat on-screen bullets; explain transitions, evidence boundaries, and what the viewer should track next.
- Keep voiceover publish-safe: no direct buy/sell instruction, no guaranteed outcome, no unsupported claims, and no more confidence than the sources justify.

## Common Mistakes

| Mistake | Fix |
| --- | --- |
| Generic cover title | Use a named catalyst, number, contradiction, or "why now" hook. |
| Treating card 1 as the only cover | Export a separate cover image file and QA it as a thumbnail. |
| Cluttered cover with stock lists/source strips | Keep cover to one hook plus one short subtitle/badge; move details inside. |
| AI-generated Chinese text in images | Generate no-text backgrounds and overlay text locally. |
| Only listing stocks | Explain chain position, verification signals, and risks. |
| Treating all price hikes alike | Separate high-end structural tightness from low-end inventory cycles. |
| No publish guidance | Tell the user which images/video ratios are best for Xiaohongshu. |
| Saying video is "optional" after the user requested it | Generate the MP4 from the final cards with `scripts/make_xhs_video.py` and validate it. |
| Content feels like AI-generated荐股 | Add evidence card, reduce stock-density, use first-person observation, and replace "买谁/受益股" with "研究线索/跟踪指标". |
| Video has no usable editing script | Add timestamped narration, short subtitle lines, and card-by-card pacing notes to the copy pack. |

## References

- For viral title formulas, nine-card structure, video narration templates, stock-watchlist language, and caption patterns, read `references/xhs-content-templates.md`.
- For publish-safe finance wording, evidence screenshots, and low-sensitivity alternatives, read `references/xhs-publish-safety.md`.
- For image, video, watermark, and final QA requirements, read `references/asset-checklist.md`.
