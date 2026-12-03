<p align="center">
  <img src="docs/assets/banner.svg" width="100%" alt="Modern README Templates — clear, considered starting points for project documentation" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-7C8CFF?style=flat-square" alt="MIT license" /></a>
  <img src="https://img.shields.io/badge/templates-2-45C9A5?style=flat-square" alt="Two available templates" />
  <img src="https://img.shields.io/badge/status-v0.1.0%20preview-F2B866?style=flat-square" alt="Early preview" />
</p>

<p align="center">
  <a href="#templates">Templates</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="docs/tools.md">Media tools</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

Modern README Templates is an open source collection of **clean, visual, reusable README starting points**. Choose a layout, replace the sample content with your project details, and keep the result focused on what visitors need to know.

## Templates

| Template | Best for | File |
| --- | --- | --- |
| Minimal Showcase | Small libraries, personal projects, and focused tools | [`templates/minimal-showcase.md`](templates/minimal-showcase.md) |
| Hackathon Showcase | Event projects that need a clear story, team credits, and demo links | [`templates/hackathon-showcase.md`](templates/hackathon-showcase.md) |

These are Markdown source files, ready to copy into a project as `README.md`. Replace every `{{placeholder}}`, remove sections you do not need, and keep claims accurate.

## Quick start

1. Pick a template from the table above.
2. Copy it into your project as `README.md`.
3. Replace placeholders, links, badges, and example images.
4. Preview the Markdown on GitHub and check every link and image.

To use the badge helper, install its optional dependencies and create a small JSON configuration:

```bash
python -m pip install -r requirements-media.txt
python tools/readme_media.py badges configs/badges.example.json
```

The command prints Markdown image badges that you can paste into your README. See the [media tools guide](docs/tools.md) for badges, screenshots, image import, and GIFs.

## Design principles

- **Readable first:** clear hierarchy, short sections, and useful links.
- **Visual with purpose:** banners, screenshots, and badges should explain or identify the project.
- **Easy to adapt:** plain Markdown and optional media helpers.
- **Honest by default:** examples are marked, roadmap items are not presented as available features, and project-specific details stay with their owners.

## Roadmap

Planned ideas, subject to change:

- [ ] Web Application
- [ ] Artificial Intelligence
- [ ] Research Project
- [ ] Developer Tools / CLI
- [ ] Video Game
- [ ] Project-specific banner generation
- [ ] Template preview gallery

Automatic screenshots and demo GIF creation are available through the media helper. The template preview gallery and project-specific banner generator are planned work.

## Contributing

Contributions and template ideas are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

## License

Released under the [MIT License](LICENSE).
