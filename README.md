# Family Kodi rollout — sideload + central update server

## The model
One-time setup per Fire Stick (10 minutes, in person or talked through by phone).
After that, you publish addon updates to your repo server once, and every stick
pulls them automatically when Kodi checks for updates. No house calls.

## Per-stick one-time setup (Fire OS models only — see device warning below)
1. Settings > My Fire TV > About > click the device name 7 times to unlock Developer Options.
2. Developer Options > Install unknown apps > turn ON for Downloader (install Downloader from the Amazon Appstore first).
3. Open Downloader, enter code 250931 (TroyPoint Toolbox), install Kodi 21.3 Omega (32-bit for most sticks).
4. In Kodi: Settings > System > Add-ons > enable "Unknown sources".
5. Add your repo as a source (File Manager > Add source > your host URL), then
   Add-ons > Install from zip file > repository.neilfamily-1.0.0.zip.
6. Install your addons from "Install from repository > Neil Family Repo".
   Turn ON auto-update (Settings > System > Add-ons > Updates > Install updates automatically).

## Publishing an update (your side, ~2 minutes)
1. Drop the updated addon source folder into addons_src/<addon.id>/ (bump the version in its addon.xml).
2. Run: python3 build_repo.py
3. Upload the repo/ folder contents to your host. Done — sticks pick it up on their next update check.

## Hosting options
- Free static hosting: GitHub Pages or Netlify (perfect fit; the repo is just files).
- A $5/month VPS if you want your own domain.
- A home NAS works for sticks in your house (LAN/SMB); family in other homes need the public host.
Replace YOUR-HOST.example.com in repository.neilfamily/addon.xml with your real host before zipping.

## Device warning — buy the right sticks
Amazon's newest sticks run Vega OS (Linux, not Android) and CANNOT sideload at all — no workaround:
Fire TV Stick 4K Select (2025), Fire TV Stick HD (2026), Fire TV Stick 4K 3rd Gen (2026).
Buy Fire OS models while they last: Fire TV Stick 4K Max, 4K Plus, or Fire TV Cube.
Amazon says every future stick will be Vega, so stock up on Fire OS models for family now.

## Notes
- Kodi itself (the APK) does not auto-update through Amazon. Major Kodi updates mean re-running
  Downloader on each stick — rare (once a year-ish), and the Toolbox makes it a 2-minute job.
- Debrid/VPN accounts (Real-Debrid, TorBox, Surfshark) are per-household by IP — each family
  home needs its own sub if they use one. Surfshark allows unlimited devices on one account,
  but debrid services enforce single-IP use.
- Amazon has begun blocking some apps it flags as unlicensed-content tools at install/launch
  on Fire OS. Kodi itself is a general media player, but keep the Downloader route in your
  pocket and expect this to tighten over time.

## GitHub hosting setup (done Dec 3, 2026)
Live at https://waitandsee4.github.io/kodi-family-repo/ (repo: github.com/waitandsee4/kodi-family-repo).
Publishing updates: drop the addon folder into addons_src/, push to main.
The workflow rebuilds addons.xml and redeploys Pages automatically. Sticks pull on next check.

## What's in the Neil Family Repo (Dec 3, 2026)
The family repo carries the official repository installers for Neil's lineup, so every
stick installs the same sources and each addon keeps updating from its own developer:
- Diggz Repository — Diggz Xenon build via Chef Wizard (Program add-ons)
- Umbrella Repository — Umbrella (movies/TV, debrid)
- kodifitzwell Repository — POV (movies/TV, debrid)
- The Crew Repo — The Crew + Daddylive
- arkane14 Repository — DLTV (DaddyLive's maintained successor, live sports/TV)
- The Red Repo — Red Light (Fen Light's maintained successor; Fen Light itself was pulled by its dev)
- CocoScrapers Repository — scraper module Umbrella and Red Light need (Program add-ons > CocoScrapers Module)
- Loop Repository — The Loop (live sports schedules, Fight Zone, replays)
- Magnetic Repo — Mad Titan Sports (live sports, replays, highlights)
- Chains Repository — The Chains (all-in-one; Chain Reaction's successor), The Gears, Ghost, Homelander
- JewRepo — Scrubs V2 (free-links movies/TV, no debrid needed)
- a4kSubtitles Repository — A4K Subtitles (subtitle finder)
- cMaN's Wizard Repository — EZ Maintenance+ (cache/package cleanup)

Fresh-stick install order: install repository.neilfamily-1.0.0.zip, then from Neil Family Repo
install each repository above, then install the addons from their own repos. Trakt and debrid
sign-ins are per stick (authorize inside each addon).
