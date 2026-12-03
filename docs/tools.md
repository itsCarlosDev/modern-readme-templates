# README media tools

`tools/readme_media.py` provides four small commands for README assets. Python 3.9 or later is recommended. Install the optional packages with:

```bash
python -m pip install -r requirements-media.txt
python -m playwright install chromium
```

## Generate badges

Copy and edit [`configs/badges.example.json`](../configs/badges.example.json), then run:

```bash
python tools/readme_media.py badges configs/badges.example.json
```

The command prints Shields.io Markdown. A badge's optional `url` makes the image clickable. Replace example owner/repository placeholders before using the output.

## Capture a page

Capture a local or public web page using headless Chromium:

```bash
python tools/readme_media.py screenshot http://127.0.0.1:8000 /tmp/readme-demo.png --full-page
```

Use `--selector ".demo"` to capture a visible element, `--width` and `--height` for the viewport, and `--wait` for a short delay after navigation. Start the application yourself and check that the screenshot contains only content intended for publication. The command does not bypass login or supply credentials.

## Optimize an image

Convert and optimize a PNG, JPEG, or WebP image:

```bash
python tools/readme_media.py import /tmp/readme-demo.png docs/assets/demo.png
```

The output extension selects the format. Review the exported image and its contents before committing it.

## Assemble a demo GIF

Put frames in a directory with sortable names such as `01.png`, `02.png`, and `03.png`:

```bash
python tools/readme_media.py gif /tmp/readme-frames docs/assets/demo.gif --duration 700 --width 1000
```

Frames are read in filename order. Use concise sequences and review the resulting GIF for legibility and accidental private content.
