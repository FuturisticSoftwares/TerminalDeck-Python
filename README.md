# TerminalDeck-Python

![TerminalDeck-Python Social Preview](assets/image-assets/og-social-preview.png)

**Official Repository:** <https://github.com/FuturisticSoftwares/TerminalDeck-Python>  
**Organization:** FuturisticSoftwares (`Team White Hat`)  
**Founder & Owner:** Cabin Castle (`PinoyUnknown`)

## Included Demo Media, Store Assets & HUD Icons
- **Store Showcase Banner:** `assets/store-assets/store-banner.png`
- **HD Demo Video (MP4):** `assets/demo/terminaldeck-python-demo.mp4`
- **Brand Logo (SVG + PNGs):** `assets/icons-logos/logo-terminaldeck-python.svg` & `assets/icons-logos/logo-terminaldeck-python-512.png`
- **Telemetry HUD Icons (SVG + PNG):** `assets/icons-logos/hud-svg/` & `assets/icons-logos/hud-png/`

## Overview
**TerminalDeck-Python** is the Python 3 CLI & diagnostic automation toolkit for **FS-OS // TerminalDeck** and **CyberDeckOS**. It provides fast native host hardware inspection, local network interface enumeration, passive TLS/DNS diagnostics, and JSON telemetry export compatible with both Windows PowerShell and Debian Linux.

## Quick Start
```bash
cd TerminalDeck-Python
python terminaldeck_cli.py sysinfo
python terminaldeck_cli.py net
python terminaldeck_cli.py json
```

## Optional Dependencies
Standard library only by default (`python >= 3.10`). See `requirements.txt` for optional `psutil` & `rich` enhancements.
