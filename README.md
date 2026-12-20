# Looply: Predictive reminders Website

Small static marketing and support website for Looply: Predictive reminders, an iPhone app for recurring things.

Looply's core promise:

> Remember what repeats.

The site is intentionally simple: plain HTML, one shared CSS file, no JavaScript, no frameworks, and no build step. It is ready to host on GitHub Pages.

## Asset versions

After changing local CSS or images, run `python3 tools/version_assets.py` before committing. Commit the updated HTML with the assets. Each URL uses a short content hash so unchanged files keep their cached versions.
