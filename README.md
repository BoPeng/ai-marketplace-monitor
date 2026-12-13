![AI Marketplace Monitor](docs/AIMM_neutral.png)

<div align="center">

[![PyPI - Version](https://img.shields.io/pypi/v/ai-marketplace-monitor.svg)](https://pypi.python.org/pypi/ai-marketplace-monitor)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/ai-marketplace-monitor.svg)](https://pypi.python.org/pypi/ai-marketplace-monitor)
[![Tests](https://github.com/BoPeng/ai-marketplace-monitor/workflows/tests/badge.svg)](https://github.com/BoPeng/ai-marketplace-monitor/actions?workflow=tests)
[![Codecov](https://codecov.io/gh/BoPeng/ai-marketplace-monitor/branch/main/graph/badge.svg)](https://codecov.io/gh/BoPeng/ai-marketplace-monitor)
[![Read the Docs](https://readthedocs.org/projects/ai-marketplace-monitor/badge/)](https://ai-marketplace-monitor.readthedocs.io/)
[![PyPI - License](https://img.shields.io/pypi/l/ai-marketplace-monitor.svg)](https://pypi.python.org/pypi/ai-marketplace-monitor)

[![Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)
[![Contributor Covenant](https://img.shields.io/badge/Contributor%20Covenant-2.1-4baaaa.svg)](https://www.contributor-covenant.org/version/2/1/code_of_conduct/)

</div>

An intelligent tool that monitors marketplace listings (**Facebook Marketplace** in this classic version, and **eBay** and more through the modular [aimm-core](https://github.com/BoPeng/aimm-core) packages) using AI to help you find the best deals. Get instant notifications when items matching your criteria are posted, with AI-powered analysis of each listing.

**📚 [Read the Full Documentation](https://ai-marketplace-monitor.readthedocs.io/)**

> **This is the classic, single-package AIMM, and its development has stopped (0.10.17 is the last release).** AIMM continues as a core with plugins: [aimm-core](https://github.com/BoPeng/aimm-core), with a package for each marketplace, AI service and notification channel. Its [documentation](https://ai-marketplace-monitor.readthedocs.io/) replaces the classic documentation, which stays [at the 0.10.16 release](https://github.com/BoPeng/ai-marketplace-monitor/tree/v0.10.16/docs). New features go to the modular packages only.

**☁️ [Try it hosted on UnitySVC](https://unitysvc.com/services/labs/aimm-unitysvc)**: nothing to install. UnitySVC runs AIMM for you in a container of its own, for **$15 a month, about $0.50 a day, billed by the minute** while it runs, so you can stop it when you are not searching. The AI that rates the listings and the notifications are billed at their own prices. It is for personal use, and scheduled searches are at least 30 minutes apart.

AIMM runs in a terminal or in its web UI, which starts with it:

**Command line**: each search, the listings it skips or excludes, and the AI's verdict on each new listing

![AIMM searching in a terminal](docs/search_in_action.png)

**Web UI**: the config editor, the Assistant chat that sets AIMM up for you and answers questions about what it found, and the listings AIMM evaluated with their AI ratings; it also shows the live log and AIMM's browser when Facebook asks for a check (see [Web UI](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/webui.md))

![The AIMM web UI](docs/webui_screenshot.png)

Example notification from PushBullet:

```
Found 1 new gopro from facebook
[Great deal (5)] Go Pro hero 12
$180, Houston, TX
https://facebook.com/marketplace/item/1234567890
AI: Great deal; A well-priced, well-maintained camera meets all search criteria, with extra battery and charger. Seller is reputable, rated 5.0 out of 5 by 37 buyers.
```

## What's New

- **AIMM is now modular**: AIMM was rebuilt as a small core, [aimm-core](https://github.com/BoPeng/aimm-core), with a package for each marketplace, AI service and notification channel that you install only when you need it (`pip install "aimm-core[community]"`). This classic, single-package AIMM is frozen at 0.10.17, and new features go to the modular packages. See the [documentation](https://ai-marketplace-monitor.readthedocs.io/).
- **eBay search**: the [aimm-ebay](https://github.com/unitysvc-labs/aimm-ebay) package searches eBay through its official API, with no browser. It is not part of classic AIMM, and it needs the App ID and Cert ID of your own eBay developer account, or the [hosted version on UnitySVC](https://unitysvc.com/services/labs/aimm-unitysvc).
- **Runs on your NAS or home server**: install AIMM on Unraid, TrueNAS SCALE, CasaOS, ZimaOS, Cosmos or Portainer from its template, or on a Synology or QNAP NAS with Docker, so it searches around the clock. See [Run with Docker](#run-with-docker).
- **Seller reputation**: AIMM evaluates each seller, from how long they have been on Facebook, their listings and sales, their rating and what buyers say in reviews, and the AI identifies unreliable and malicious sellers automatically: new accounts, dealers posing as private sellers, bait listings, no-shows. Its rating and notifications tell you why. See [Seller information](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/configuration-guide.rst).
- **Guided Facebook login**: AIMM types your Facebook username and password, then waits for you to complete any CAPTCHA or security code before it searches. In Docker, the web UI shows a banner with an **Open browser** button. See [Run the Monitor](#run-the-monitor).
- **AI-assisted configuration**: `aimm configure` guides users through AI services, marketplace searches, items, notifications, regions, translations, and monitor settings without hand-writing TOML.
- **UnitySVC for AI and notifications**: Use one [UnitySVC](https://unitysvc.com/) key for almost arbitrary AI models, email and 100+ notification channels. See [What you need](#what-you-need).
- **Built-in Web UI**: Edit config, add AI backends, and monitor live logs from your browser — starts automatically with the monitor. See [Web UI documentation](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/webui.md).

**Table of Contents:**

- [What's New](#whats-new)
- [✨ Key Features](#-key-features)
- [🚀 Quick Start](#-quick-start)
- [💡 Example Usage](#-example-usage)
- [📚 Documentation](#-documentation)
- [🤝 Contributing](#-contributing)
- [📜 License](#-license)
- [💬 Support](#-support)
- [🙏 Credits](#-credits)

## ✨ Key Features

🔍 **Smart Search**

- Search multiple products using keywords
- Filter by price and location
- Exclude irrelevant results and spammers
- Support for different Facebook Marketplace layouts

🤖 **AI-Powered**

- Intelligent listing evaluation
- Smart recommendations
- AI-assisted configuration editing with `aimm configure` and the Web UI Assistant
- Almost arbitrary AI models through [UnitySVC](https://unitysvc.com/), plus OpenAI, Anthropic, DeepSeek, Gemini, and Ollama
- AI CLIs signed in with a subscription, such as Claude Code (`claude -p`), instead of an API key
- Self-hosted model option through Ollama

📱 **Notifications**

- 100+ notification channels through [UnitySVC](https://unitysvc.com/)
- PushBullet, PushOver, Telegram, and Ntfy notifications
- HTML email notifications with images
- Customizable notification levels
- Repeated notification options
- Optional daily digest (`digest_at`) of searches, matches and rejected listings: the full digest by email, or a short summary on a phone channel

🖥️ **Web UI**

- Built-in config editor with TOML syntax highlighting
- Live log streaming and filtering
- A **Listings** table of every listing AIMM evaluated, with its AI rating and why it was notified, rejected, or excluded
- Add, edit, and delete config sections from your browser
- No password required on localhost

🌎 **Location Support**

- Multi-city search
- Pre-defined regions (USA, Canada, etc.)
- Customizable search radius
- Flexible seller location filtering

## 🚀 Quick Start

> **⚠️ Legal Notice**: Facebook's terms prohibit automated data collection without authorization. This tool was developed for personal, hobbyist use only. You are solely responsible for ensuring compliance with platform terms and applicable laws.

### What you need

Classic AIMM searches **Facebook Marketplace** only. eBay search is in the modular [aimm-ebay](https://github.com/unitysvc-labs/aimm-ebay) package and is not part of classic AIMM. It uses eBay's official API, so it needs no browser, but you must either [join the eBay Developers Program](https://developer.ebay.com) and create your own App ID and Cert ID, or use the [hosted version on UnitySVC](https://unitysvc.com/services/labs/aimm-unitysvc), which does not need your own eBay keys. Facebook Marketplace search needs a Facebook account for AIMM to log in with (`FACEBOOK_USERNAME` and `FACEBOOK_PASSWORD`) and a browser that AIMM controls (installed with `playwright install`). To rate listings and to tell you about them, it uses three external services: an AI, email, and phone or chat alerts. You can set them up in one of two ways:

**1. With UnitySVC (recommended).** One API key (`UNITYSVC_API_KEY`) covers all three: AI models paid per use, free email to your UnitySVC address or through your own mail server, and alerts to Discord, Slack, Telegram, Pushover, SMS and 100+ other channels. Accounts you already have, such as an OpenAI key or a Telegram bot, are saved once in UnitySVC instead of in AIMM's configuration. UnitySVC is run by the maintainer of AIMM; [Why UnitySVC](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/README.md#why-unitysvc) explains how it works.

```mermaid
flowchart LR
    aimm["AIMM<br/>one key: UNITYSVC_API_KEY"]

    subgraph unitysvc["UnitySVC"]
        smtp["SMTP gateway"]
        api["API gateway"]
    end

    aimm -- "email" --> smtp
    aimm -- "notification (msg)" --> api
    aimm -- "AI request" --> api

    smtp -- "smtp-to-mailbox" --> mailbox["Your UnitySVC<br/>email address"]
    smtp -- "smtp-relay (BYOK)" --> ownsmtp["Your SMTP server<br/>Gmail, Outlook, ..."]
    api -- "msg-to-discord, ... (BYOK)" --> chat["Your Discord, Slack,<br/>Telegram, Pushover, ..."]
    api -- "llm pool" --> llm["Vision models, chosen<br/>by tier: fast, balanced, ..."]
    api -- "AI (BYOK)" --> aiown["Your OpenAI, Anthropic,<br/>Gemini, ... account"]
```

**2. Without UnitySVC.** Set up each service with its own provider: OpenAI, Anthropic, Gemini, DeepSeek or a local Ollama for AI; Gmail or any other mail server for email; Telegram, Pushbullet, Pushover or ntfy for alerts. Each needs its own account, with its key or password in your configuration or environment.

- **The default configuration** uses UnitySVC for all three. Its phone alerts reach only your inbox on the UnitySVC website until you choose a destination of your own in UnitySVC, such as your Discord, Slack, Telegram or Pushover.
- **Mix and match.** Each service is set up on its own, so you can, for example, use UnitySVC email with your own OpenAI key.
- `aimm configure` sets up any of these for you.

### Installation

> **Requires Python 3.10 or higher.** Check your version with `python --version`. If your system default is older, use `pip3.10` (or `pip3.11`, `pip3.12`, etc.) instead of `pip`, or create a virtual environment with the correct version.

```bash
pip install ai-marketplace-monitor
playwright install
```

### Configure with AI

Most users do not need to write a configuration file by hand. Set one AI provider
key, then let `aimm configure` create or update `~/.ai-marketplace-monitor/config.toml`
through a guided conversation:

```bash
export OPENAI_API_KEY='your_openai_key'
# or: export ANTHROPIC_API_KEY='your_anthropic_key'
# or: export UNITYSVC_API_KEY='your_unitysvc_key'

# aimm searches only while logged in to Facebook
export FACEBOOK_USERNAME='you@example.com'
export FACEBOOK_PASSWORD='your_facebook_password'

aimm configure
```

AIMM reads your Facebook username and password from `FACEBOOK_USERNAME` and
`FACEBOOK_PASSWORD` (or from `username` and `password` in
`[marketplace.facebook]`). They are required: AIMM does not search without
logging in.

`aimm configure` checks or creates the AI setup first, then asks what you want to
configure: marketplace searches, items to watch, notifications, regions,
translations, or monitor settings. It explains proposed changes and asks before
writing them.

You can also jump directly to one section:

```bash
aimm configure ai
aimm configure marketplace
aimm configure item.gopro
```

Here is a real session that adds an item. `aimm configure` starts with a summary of what is
already configured and what is still missing, drafts the item from one plain-language request,
and shows the change before writing it:

```text
$ aimm configure
Using [ai.anthropic].
Thinking...
AIMM: Hi! You have two AI services (Anthropic, and UnitySVC with qwen3.7-flash), a Facebook
Marketplace search around Houston, and notifications to you (user "me") via UnitySVC. The one thing
still missing is an item to search for, so aimm can't monitor anything yet. Want to start by adding
one?

You can say things like "I want to add an item" (e.g. "watch for a GoPro under $200"), "update my
marketplace settings", or "what can I configure?".
You: I want to watch for an action camera: a GoPro Hero 9 or newer, a DJI Osmo Action 3 or newer,
or an Insta360 X3, X4 or Ace Pro. Used is fine if it works, with no water damage and no scratched
lens. Preferably under $250. Same Houston area, check every 30 minutes.
Thinking...
Thinking...
Thinking...
Thinking...
New item "action_camera": GoPro Hero 9+, DJI Osmo Action 3+, Insta360 X3/X4/Ace Pro; used OK if
working, no water damage or scratched lens; max $250; checked every 30 minutes; Houston area (20
miles) from your existing marketplace.

 [item.action_camera]
 request = "Watch for an action camera (GoPro Hero 9+, DJI Osmo Action 3+, Insta360 X3/X4/Ace Pro),
 used OK if working, no water damage or scratched lens, preferably under $250, in the Houston area,
 checked every 30 minutes."
 search_phrases = ["gopro hero", "dji osmo action", "insta360 x3", "insta360 x4", "insta360 ace pro",
 "action camera"]
 description = "Action camera: GoPro Hero 9 or newer, DJI Osmo Action 3 or newer, or Insta360 X3,
 X4 or Ace Pro. Used is fine if it works. No water damage and no scratched lens."
 keywords = ["gopro", "go pro", "dji", "osmo", "insta360"]
 max_price = "250"
 search_interval = "30m"

 (a diff of ~/.ai-marketplace-monitor/config.toml follows)

Write these changes? [Y/n] y
Saved ~/.ai-marketplace-monitor/config.toml.
Thinking...
AIMM: I've saved the action camera item. It covers GoPro Hero 9+, DJI Osmo Action 3+ and Insta360
X3/X4/Ace Pro. It accepts used cameras that work, with no water damage or scratched lens. The price
limit is $250, and it's checked every 30 minutes in your Houston area (20 miles). I set the price as
a hard limit. I can't make it a soft preference.

Is there anything else you'd like to change?
You: No, that's all. Thanks.
Thinking...
AIMM: All done. Enjoy the hunt!
Your configuration is saved, but nothing is searching yet: run `aimm run` to start monitoring (a
monitor that is already running picks up the change on its own).
```

### Run the Monitor

```bash
aimm
```

What happens next:

1. AIMM opens a browser window, goes to Facebook, and types your username and
   password.
2. If Facebook asks for a CAPTCHA or a security code, complete it in that
   window. AIMM waits as long as it takes (the web UI shows a "waiting for
   Facebook login" banner) and reminds you in the log every few minutes.
   If Facebook keeps asking for CAPTCHAs, turn on two-factor authentication
   for your Facebook account, so that you confirm the login on your phone
   instead (see [Troubleshooting](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/troubleshooting.rst)).
3. Once you are logged in, AIMM searches Facebook Marketplace and notifies you
   of matching items. If Facebook logs it out later, it waits for you the same
   way.
4. AIMM saves the Facebook session, so the next time it starts it is still
   logged in, without a new login, CAPTCHA or security code.

A web UI also starts automatically at [http://127.0.0.1:8467](http://127.0.0.1:8467) for editing config and monitoring logs — see [Web UI Guide](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/webui.md). `aimm` is the same as `aimm run`; `ai-marketplace-monitor` provides the same interface.

**You never need to restart AIMM to change your configuration.** Save the config file, in the web UI, with `aimm configure` or in any editor, and the running monitor picks up the change on its own: after the current search it reloads the configuration and searches all items with it. The **⏸** button in the web UI stops the monitor only when you need its browser to yourself, and **▶** starts it again.

AIMM always shows its browser, because Facebook may ask you to complete a CAPTCHA or a security code. To run AIMM on a server, a NAS or another machine without a screen, use the [Docker image](#run-with-docker): it has a virtual display, and the web UI shows you its browser when you need it.

### Run with Docker

A prebuilt image on GitHub Container Registry runs AIMM on a server, a NAS or macOS. It has a virtual display, and the web UI shows you its browser when Facebook asks for a CAPTCHA or a security code.

```bash
docker run -d --name aimm \
  -p 8467:8467 \
  -v "$HOME/.ai-marketplace-monitor:/data" \
  -e FACEBOOK_USERNAME -e FACEBOOK_PASSWORD \
  -e UNITYSVC_API_KEY \
  --restart unless-stopped \
  ghcr.io/bopeng/ai-marketplace-monitor:latest
```

`UNITYSVC_API_KEY` needs a [UnitySVC](https://unitysvc.com/) account and an API key you create there; see [What you need](#what-you-need).

Then open [http://localhost:8467](http://localhost:8467) and sign in with your Facebook username and password, the values of `FACEBOOK_USERNAME` and `FACEBOOK_PASSWORD`. If Facebook asks for a check, click **Open browser** in the banner of the web UI and complete it there; searches start once you are logged in.

The [Docker installation guide](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst) ([source](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/docker-installation.md)) covers the ways to run the image, from the container engine itself to NAS and home-server systems:

- [Docker](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst), the container engine: `docker run`, as above, starts the container from the command line.
- [Docker Compose](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst), Docker's tool for declarative configuration: the container is described in `docker-compose.yml`, with its settings in a `.env` file (both in [`docker-compose/`](docker-compose/)), and `docker compose up -d` creates it the same way every time.
- [Portainer](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst), a web interface for managing Docker containers and Compose stacks: point its **App Templates** at a community template list that includes AIMM, and deploy AIMM from there.
- [Synology](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst) and [QNAP](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst) NAS run containers in their own apps, Container Manager and Container Station, so AIMM runs on your NAS around the clock with the same Compose file.
- [Unraid](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst): add AIMM's template, then create the container from it under **Docker › Add Container**.
- [TrueNAS SCALE](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst): add AIMM as a custom app with **Install via YAML** and our configuration file, [`deploy/truenas/install-via-yaml.yaml`](deploy/truenas/install-via-yaml.yaml).
- [CasaOS and ZimaOS](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst): import AIMM's template with **Custom Install**.
- [Cosmos](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst): import AIMM's template under **ServApps**.

The guide also covers running behind a [reverse proxy](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst), [updates](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/installation.rst), and running AIMM commands in the container.

## 💡 Example Usage

These are examples of configuration sections that `aimm configure` can create or
update for you. Advanced users can still edit the TOML file directly.

**Find GoPro cameras under $300:**

```toml
[item.gopro]
search_phrases = 'Go Pro Hero'
keywords = "('Go Pro' OR gopro) AND (11 OR 12 OR 13)"
min_price = 100
max_price = 300
```

**Search nationwide with shipping:**

```toml
[item.rare_item]
search_phrases = 'vintage collectible'
search_region = 'usa'
delivery_method = 'shipping'
seller_locations = []
```

**AI-powered filtering:**

```toml
[ai.openai]
api_key = 'your_openai_key'

[item.camera]
description = '''High-quality DSLR camera in good condition.
Exclude listings with water damage or missing parts.'''
rating = 5  # Only notify for great deals (default: 4+)
```

**Alerts on your phone and by email, plus a daily digest:**

```toml
[user.me]
email = 'me@gmail.com'
notify_with = ['notification.unitysvc', 'email.gmail']

[notification.unitysvc]
unitysvc_api_key = '${UNITYSVC_API_KEY}'

[email.gmail]
smtp_username = 'me@gmail.com'  # the password is GMAIL_SMTP_PASSWORD
# every morning at 8: a summary of everything aimm did in the last 24 hours
digest_at = '08:00'
```

## 📚 Documentation

For detailed information on setup and advanced features, see the comprehensive documentation:

- **[📖 Full Documentation](https://ai-marketplace-monitor.readthedocs.io/)** - Complete guide and reference
- **[🚀 Quick Start Guide](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/quickstart.rst)** - Get up and running in 10 minutes
- **[🔍 Features Overview](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/features.rst)** - Complete feature list
- **[📱 Usage Guide](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/usage.rst)** - Command-line options and tips
- **[🔧 Configuration Guide](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/configuration-guide.rst)** - Notifications, AI prompts, multi-location search
- **[⚙️ Configuration Reference](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/configuration.rst)** - Complete configuration reference
- **[🖥️ Web UI Guide](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/webui.md)** - Built-in web interface for config editing and monitoring

### Key Topics Covered in Documentation

**Notification Setup:**

- UnitySVC notification catalog with 100+ channels, plus Email (SMTP), PushBullet, PushOver, Telegram, and Ntfy
- Multi-user configurations
- HTML email templates

**AI Integration:**

- AI-assisted configuration editing with `aimm configure`
- UnitySVC access to almost arbitrary AI models, plus OpenAI, DeepSeek, Gemini, Anthropic, and Ollama setup
- Custom prompt configuration
- Rating thresholds and filtering

**Advanced Search:**

- Multi-city and region search
- Currency conversion
- Keyword filtering with Boolean logic
- Searching through a proxy

**Configuration:**

- TOML file structure
- Environment variables
- Multiple marketplace support
- Language/translation support

## 🤝 Contributing

Contributions are welcome! Here are some ways you can contribute:

- 🐛 Report bugs and issues
- 💡 Suggest new features
- 🔧 Submit pull requests
- 📚 Improve documentation
- 🏪 Add support for new marketplaces
- 🌍 Add support for new regions and languages
- 🤖 Add support for new AI providers
- 📱 Add new notification methods

Please read our [Contributing Guidelines](https://github.com/BoPeng/ai-marketplace-monitor/blob/v0.10.16/docs/contributing.rst) before submitting a Pull Request.

## 📜 License

This project is licensed under the **Affero General Public License (AGPL)**. For the full terms and conditions, please refer to the official [GNU AGPL v3](https://www.gnu.org/licenses/agpl-3.0.en.html).

## 💬 Support

We provide multiple ways to access support and contribute to AI Marketplace Monitor:

- 💬 [Discord](https://discord.gg/2GJhstD7av) - Ask questions, share your searches, and hear about new releases (no GitHub account needed)
- 📖 [Documentation](https://ai-marketplace-monitor.readthedocs.io/) - Comprehensive guides and instructions
- 🤝 [Discussions](https://github.com/BoPeng/ai-marketplace-monitor/discussions) - Community support and ideas
- 🐛 [Issues](https://github.com/BoPeng/ai-marketplace-monitor/issues) - Bug reports and feature requests
- 💖 [Become a sponsor](https://github.com/sponsors/BoPeng) - Support development
- 💰 [Donate via PayPal](https://www.paypal.com/donate/?hosted_button_id=3WT5JPQ2793BN) - Alternative donation method

**Important Note:** Due to time constraints, priority support is provided to sponsors and donors. For general questions, please join us on [Discord](https://discord.gg/2GJhstD7av) or use GitHub Discussions; report bugs as GitHub Issues.

## 🙏 Credits

- Some of the code was copied from [facebook-marketplace-scraper](https://github.com/passivebot/facebook-marketplace-scraper).
- Region definitions were copied from [facebook-marketplace-nationwide](https://github.com/gmoz22/facebook-marketplace-nationwide/), which is released under an MIT license as of Jan 2025.
- This package was created with [Cookiecutter](https://github.com/cookiecutter/cookiecutter) and the [cookiecutter-modern-pypackage](https://github.com/fedejaure/cookiecutter-modern-pypackage) project template.
