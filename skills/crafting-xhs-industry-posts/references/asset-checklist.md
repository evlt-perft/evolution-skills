# Asset Checklist

## Image Workflow

- Generate backgrounds with no text, letters, numbers, logos, or pseudo-text.
- Leave blank space for local overlays.
- Keep a consistent visual system across nine cards: type scale, colors, watermark, spacing, and numbered bullets.
- Overlay Chinese text locally with a known font.
- Use an account watermark such as `@财富进化论` if the user wants ownership branding.
- Export a standalone cover image file in addition to carousel cards. The cover can share the visual system, but it should be simpler and more clickable than card 1.
- For news-driven finance posts, include an evidence card near the front. Use a real screenshot/crop from a source page or a clearly labeled source card; never ask image generation to create a fake news screenshot.

## Cover Workflow

Use this section when the user asks for封面, 单独封面图, 爆款封面, 封面变体, or 封面QA.

- Cover size: `1080x1350` unless the user requests another ratio.
- Use a no-text generated background plus local text overlay.
- Keep cover text to: one small badge, one large hook, one short subtitle, watermark.
- Avoid stock names, source strips, footnotes, and long disclaimers on the cover.
- Save cover with an obvious name such as `topic_cover.png` or `topic_cover_boom.png`.
- If the user asks for "爆款/炸/更吸引", produce the boom cover first and optionally a lower-sensitivity backup.

## Evidence Screenshot Workflow

- Capture or crop only the source headline/date/source line and the minimum relevant excerpt. Avoid full article screenshots.
- Add local overlay text: `资料来源：<source>｜日期：<date>｜以原文为准`.
- If using a screenshot, keep enough browser/page context to look credible but not so much text that it becomes a copied article.
- If a source cannot be screenshotted, create a neutral source card with source name, date, title, and URL; label it `来源卡` so it is not mistaken for a screenshot.
- Save evidence crops in the output folder when used in final cards.

## Xiaohongshu Ratios

- Carousel cards: `1080x1350` is a practical 4:5 export.
- Video note: create a `1080x1920` 9:16 version when the user wants video publishing.
- A 4:5 video can work as reused carousel material, but 9:16 is better for full-screen vertical viewing.

## Video Workflow

- Use the final image cards as frames.
- Hold each card long enough to read and match the narration, usually 2.5-5 seconds.
- Export H.264 MP4 with `yuv420p` for compatibility.
- If converting 4:5 cards to 9:16, center the card and use a blurred/lightened background fill rather than cropping text.
- Include editable voiceover text in the copy pack when video is requested: compact narration, optional detailed narration, card-by-card timing, and short subtitle lines.
- If narration length and card count conflict, adjust `--seconds-per-card` or create pacing notes instead of forcing rushed narration.
- When the user asks for video, create the MP4 before final response. Prefer the bundled script:

```bash
python /Users/margin/.codex/skills/crafting-xhs-industry-posts/scripts/make_xhs_video.py \
  --cards "/absolute/output/dir/*_slide_*.png" \
  --out-9x16 "/absolute/output/dir/topic_video_9x16.mp4" \
  --out-4x5 "/absolute/output/dir/topic_video_4x5.mp4" \
  --seconds-per-card 3
```

- Use `--keep-frames "/absolute/output/dir/video_frames_9x16"` when keeping frame PNGs is useful for QA or debugging.
- If ffmpeg is unavailable, explain that the video step is blocked and deliver the cards/copy pack with the exact failure.

## Final QA

Run checks before claiming completion:

- All card dimensions are correct.
- Standalone cover image exists, is `1080x1350`, and remains readable as a thumbnail.
- Video dimensions, duration, codec, and pixel format are correct.
- Copy pack includes voiceover narration, subtitle lines, and timing notes when video is requested.
- Subtitle lines are short enough to fit on mobile and do not duplicate every on-screen bullet.
- Validate video with `ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,duration -of default=nw=1 <video.mp4>`.
- Text does not overflow or collide with images.
- Watermark is visible but does not compete with content.
- Evidence screenshot/source card is real or clearly labeled; it is not fabricated by image generation.
- The cover title is stronger than a generic topic label.
- The cover is not cluttered with stock pools, source lists, or dense disclaimers.
- Caption includes a risk statement and "非投资建议" where finance content is involved.
- Source links are included in the copy pack.
