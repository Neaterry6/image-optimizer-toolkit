# 🖼️ Image Optimizer Toolkit

[![CI](https://github.com/Neaterry6/image-optimizer-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/image-optimizer-toolkit/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

Image optimizer toolkit — batch resize, compress and convert images.

Part of the open-source toolkit by [Neaterry6](https://github.com/Neaterry6): [site-crawl-auditor](https://github.com/Neaterry6/site-crawl-auditor) · [web-security-checker](https://github.com/Neaterry6/web-security-checker) · [authorized-pentest-toolkit](https://github.com/Neaterry6/authorized-pentest-toolkit) · [web-scraper-toolkit](https://github.com/Neaterry6/web-scraper-toolkit) · [static-site-builder](https://github.com/Neaterry6/static-site-builder) · [api-tester-cli](https://github.com/Neaterry6/api-tester-cli) · [image-optimizer-toolkit](https://github.com/Neaterry6/image-optimizer-toolkit) · [dev-utils-cli](https://github.com/Neaterry6/dev-utils-cli)

## ✨ Features

- **Batch** resize (max width, aspect kept), compress (quality), convert (JPG/PNG/WebP)
- **Recursive** folder support with structure preserved
- **Pillow when available**, honest copy-fallback with a clear note when it is not
- Per-file and total **bytes saved** report

## 📦 Install

Requires Python 3.10+. No third-party dependencies required.

```bash
git clone https://github.com/Neaterry6/image-optimizer-toolkit
cd image-optimizer-toolkit
pip install -e .
```

## 🚀 Usage

```bash
image-optimizer-toolkit photos/ -o optimized/ --max-width 1600 --quality 82 --format webp --recursive
```

Run `image-optimizer-toolkit --help` for every option.

## ⚖️ Responsible use

Only use this tool on sites, APIs, files and systems you own or have explicit permission to work with. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
