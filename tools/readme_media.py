#!/usr/bin/env python3
"""Small helpers for generating README badges and demo media."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote


def badges(config: Path) -> int:
    try:
        data = json.loads(config.read_text(encoding="utf-8"))
        entries = data["badges"]
        if not isinstance(entries, list):
            raise ValueError("'badges' must be a list")
        lines = []
        for item in entries:
            label = str(item["label"]).strip()
            message = str(item["message"]).strip()
            color = str(item.get("color", "555")).strip().lstrip("#")
            if not label or not message or not re.fullmatch(r"[A-Za-z0-9_-]+", color):
                raise ValueError("Each badge needs label/message and a simple hex or named color")
            badge_url = (
                "https://img.shields.io/badge/"
                f"{quote(label, safe='')}-{quote(message, safe='')}-{quote(color, safe='')}"
                "?style=flat-square"
            )
            image = f"![{html.escape(label + ': ' + message, quote=True)}]({badge_url})"
            url = item.get("url")
            lines.append(f"[{image}]({url})" if url else image)
        print("\n".join(lines))
        return 0
    except (OSError, KeyError, TypeError, json.JSONDecodeError, ValueError) as exc:
        print(f"badges: {exc}", file=sys.stderr)
        return 2


def screenshot(args: argparse.Namespace) -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Install requirements-media.txt to use screenshot.", file=sys.stderr)
        return 2
    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": args.width, "height": args.height}, device_scale_factor=args.scale)
            page.goto(args.url, wait_until=args.wait_until, timeout=args.timeout)
            if args.wait:
                page.wait_for_timeout(args.wait)
            if args.selector:
                page.locator(args.selector).wait_for(state="visible", timeout=args.timeout)
                page.locator(args.selector).screenshot(path=str(args.output), animations="disabled")
            else:
                page.screenshot(path=str(args.output), full_page=args.full_page, animations="disabled")
            browser.close()
        print(args.output)
        return 0
    except Exception as exc:  # Playwright exposes several browser and navigation exceptions.
        print(f"screenshot: {exc}", file=sys.stderr)
        return 1


def import_image(source: Path, destination: Path) -> int:
    try:
        from PIL import Image, ImageOps
    except ImportError:
        print("Install requirements-media.txt to use import.", file=sys.stderr)
        return 2
    try:
        with Image.open(source) as image:
            image = ImageOps.exif_transpose(image)
            destination.parent.mkdir(parents=True, exist_ok=True)
            suffix = destination.suffix.lower()
            if suffix == ".png":
                image.save(destination, format="PNG", optimize=True)
            elif suffix in {".jpg", ".jpeg"}:
                image.convert("RGB").save(destination, format="JPEG", quality=88, optimize=True, progressive=True)
            elif suffix == ".webp":
                image.save(destination, format="WEBP", quality=88, method=6)
            else:
                raise ValueError("Output must use .png, .jpg, .jpeg, or .webp")
        print(destination)
        return 0
    except (OSError, ValueError) as exc:
        print(f"import: {exc}", file=sys.stderr)
        return 1


def make_gif(args: argparse.Namespace) -> int:
    try:
        from PIL import Image, ImageOps
    except ImportError:
        print("Install requirements-media.txt to use gif.", file=sys.stderr)
        return 2
    files = sorted(path for path in args.frames.glob("*") if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
    if not files:
        print(f"gif: no PNG/JPEG/WebP frames found in {args.frames}", file=sys.stderr)
        return 2
    try:
        frames = []
        for path in files:
            with Image.open(path) as image:
                frame = ImageOps.exif_transpose(image).convert("RGB")
                if args.width and frame.width > args.width:
                    height = round(frame.height * args.width / frame.width)
                    frame = frame.resize((args.width, height), Image.Resampling.LANCZOS)
                frames.append(frame.convert("P", palette=Image.Palette.ADAPTIVE, colors=256))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        frames[0].save(args.output, save_all=True, append_images=frames[1:], duration=args.duration, loop=args.loop, optimize=True, disposal=2)
        print(args.output)
        return 0
    except (OSError, ValueError) as exc:
        print(f"gif: {exc}", file=sys.stderr)
        return 1


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description=__doc__)
    commands = root.add_subparsers(dest="command", required=True)
    badge_cmd = commands.add_parser("badges", help="render Shields.io badge Markdown from JSON")
    badge_cmd.add_argument("config", type=Path)
    badge_cmd.set_defaults(run=lambda args: badges(args.config))

    capture = commands.add_parser("screenshot", help="capture a web page with headless Chromium")
    capture.add_argument("url", help="URL to capture (local pages are supported)")
    capture.add_argument("output", type=Path)
    capture.add_argument("--selector", help="capture only this visible CSS selector")
    capture.add_argument("--width", type=int, default=1440)
    capture.add_argument("--height", type=int, default=1000)
    capture.add_argument("--scale", type=float, default=1)
    capture.add_argument("--wait-until", choices=("load", "domcontentloaded", "networkidle"), default="networkidle")
    capture.add_argument("--timeout", type=int, default=30000)
    capture.add_argument("--wait", type=int, default=0, help="additional wait in milliseconds")
    capture.add_argument("--full-page", action="store_true")
    capture.set_defaults(run=screenshot)

    image_cmd = commands.add_parser("import", help="normalize and optimize a PNG, JPEG, or WebP image")
    image_cmd.add_argument("source", type=Path)
    image_cmd.add_argument("output", type=Path)
    image_cmd.set_defaults(run=lambda args: import_image(args.source, args.output))

    gif_cmd = commands.add_parser("gif", help="assemble sorted image frames into an animated GIF")
    gif_cmd.add_argument("frames", type=Path, help="directory containing PNG, JPEG, or WebP frames")
    gif_cmd.add_argument("output", type=Path)
    gif_cmd.add_argument("--duration", type=int, default=700, help="duration per frame in milliseconds")
    gif_cmd.add_argument("--loop", type=int, default=0, help="number of loops; 0 means forever")
    gif_cmd.add_argument("--width", type=int, default=1000, help="maximum frame width; 0 keeps source width")
    gif_cmd.set_defaults(run=make_gif)
    return root


if __name__ == "__main__":
    arguments = parser().parse_args()
    raise SystemExit(arguments.run(arguments))
