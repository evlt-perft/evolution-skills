#!/usr/bin/env python3
"""Create Xiaohongshu-ready MP4 videos from final carousel card images."""

from __future__ import annotations

import argparse
import glob
import json
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

from PIL import Image, ImageFilter


TARGET_9X16 = (1080, 1920)


def natural_key(path: Path) -> list[object]:
    parts: list[object] = []
    cur = ""
    for ch in path.name:
        if ch.isdigit():
            cur += ch
        else:
            if cur:
                parts.append(int(cur))
                cur = ""
            parts.append(ch)
    if cur:
        parts.append(int(cur))
    return parts


def load_cards(pattern: str) -> list[Path]:
    cards = [Path(p) for p in glob.glob(pattern)]
    cards = sorted(cards, key=natural_key)
    if not cards:
        raise SystemExit(f"No card images matched: {pattern}")
    for card in cards:
        if not card.exists():
            raise SystemExit(f"Missing card image: {card}")
    return cards


def center_crop_resize(im: Image.Image, target_w: int, target_h: int) -> Image.Image:
    im = im.convert("RGB")
    src_w, src_h = im.size
    target_ratio = target_w / target_h
    src_ratio = src_w / src_h
    if src_ratio > target_ratio:
        new_w = int(src_h * target_ratio)
        left = (src_w - new_w) // 2
        im = im.crop((left, 0, left + new_w, src_h))
    else:
        new_h = int(src_w / target_ratio)
        top = (src_h - new_h) // 2
        im = im.crop((0, top, src_w, top + new_h))
    return im.resize((target_w, target_h), Image.Resampling.LANCZOS)


def create_9x16_frame(card_path: Path, out_path: Path, card_width: int) -> None:
    card = Image.open(card_path).convert("RGB")
    target_w, target_h = TARGET_9X16
    bg = center_crop_resize(card.filter(ImageFilter.GaussianBlur(32)), target_w, target_h)
    wash = Image.new("RGBA", TARGET_9X16, (245, 248, 250, 128))
    bg = Image.alpha_composite(bg.convert("RGBA"), wash)

    card_w = min(card_width, target_w)
    card_h = int(card_w * card.height / card.width)
    card = card.resize((card_w, card_h), Image.Resampling.LANCZOS)
    x = (target_w - card_w) // 2
    y = (target_h - card_h) // 2

    shadow = Image.new("RGBA", TARGET_9X16, (0, 0, 0, 0))
    shadow.putalpha(0)
    bg.alpha_composite(shadow)
    bg.paste(card, (x, y))
    bg.convert("RGB").save(out_path, quality=96)


def create_4x5_frame(card_path: Path, out_path: Path) -> None:
    card = Image.open(card_path).convert("RGB")
    card.save(out_path, quality=96)


def frame_rate_for_seconds(seconds_per_card: float) -> str:
    if seconds_per_card <= 0:
        raise SystemExit("--seconds-per-card must be positive")
    rate = Fraction(1, 1) / Fraction(str(seconds_per_card))
    rate = rate.limit_denominator(1000)
    return f"{rate.numerator}/{rate.denominator}"


def run_ffmpeg(input_pattern: str, out_path: Path, seconds_per_card: float, fps: int) -> None:
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg is required to create the video")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg",
        "-y",
        "-framerate",
        frame_rate_for_seconds(seconds_per_card),
        "-i",
        input_pattern,
        "-vf",
        f"fps={fps},format=yuv420p",
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-crf",
        "18",
        "-movflags",
        "+faststart",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)


def probe_video(path: Path) -> dict[str, str]:
    if not shutil.which("ffprobe"):
        return {}
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=codec_name,width,height,pix_fmt,r_frame_rate,duration",
        "-of",
        "json",
        str(path),
    ]
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    data = json.loads(result.stdout)
    streams = data.get("streams") or []
    return streams[0] if streams else {}


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Xiaohongshu MP4 videos from image cards.")
    parser.add_argument("--cards", required=True, help="Glob for ordered card PNG/JPG files, e.g. 'outputs/topic/*_slide_*.png'")
    parser.add_argument("--out-9x16", help="Output 1080x1920 MP4 path for video-note publishing")
    parser.add_argument("--out-4x5", help="Output 1080x1350 MP4 path using the cards directly")
    parser.add_argument("--seconds-per-card", type=float, default=3.0)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--card-width", type=int, default=972, help="Width of centered card inside 9:16 video")
    parser.add_argument("--keep-frames", help="Optional directory to keep generated 9:16 frames")
    args = parser.parse_args()

    if not args.out_9x16 and not args.out_4x5:
        raise SystemExit("Provide --out-9x16 and/or --out-4x5")

    cards = load_cards(args.cards)
    produced: list[Path] = []

    if args.out_9x16:
        if args.keep_frames:
            frame_dir = Path(args.keep_frames)
            frame_dir.mkdir(parents=True, exist_ok=True)
            cleanup = None
        else:
            cleanup = tempfile.TemporaryDirectory(prefix="xhs_video_frames_")
            frame_dir = Path(cleanup.name)
        try:
            for i, card in enumerate(cards, 1):
                create_9x16_frame(card, frame_dir / f"frame_{i:02d}.png", args.card_width)
            run_ffmpeg(str(frame_dir / "frame_%02d.png"), Path(args.out_9x16), args.seconds_per_card, args.fps)
            produced.append(Path(args.out_9x16))
        finally:
            if cleanup:
                cleanup.cleanup()

    if args.out_4x5:
        with tempfile.TemporaryDirectory(prefix="xhs_video_cards_") as tmp:
            frame_dir = Path(tmp)
            for i, card in enumerate(cards, 1):
                create_4x5_frame(card, frame_dir / f"frame_{i:02d}.png")
            run_ffmpeg(str(frame_dir / "frame_%02d.png"), Path(args.out_4x5), args.seconds_per_card, args.fps)
            produced.append(Path(args.out_4x5))

    for video in produced:
        info = probe_video(video)
        summary = ", ".join(f"{k}={v}" for k, v in info.items()) if info else "created"
        print(f"{video}: {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
