# RuoYi Docs Site

Standalone GitHub Pages site for the mirrored `doc.iocoder.cn` documentation.

## Local preview

```bash
python3 -m pip install --target /tmp/codex_mkdocs_deps -r requirements-docs.txt
python3 scripts/generate_mkdocs_config.py
PYTHONPATH=/tmp/codex_mkdocs_deps python3 -m mkdocs serve -a 127.0.0.1:8000
```

Then open `http://127.0.0.1:8000/ruoyi-docs-site/`.

## Deploy

This repository is configured to publish the site through GitHub Actions and GitHub Pages.
