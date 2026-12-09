# delighted_nova_skill

A skill that lets Claude build 3D scenes for you in Delightex Nova. Describe what you want in one sentence. Claude turns it into a five-part prompt (SCOPE / TARGET / BEHAVIOR / LIMIT / CHECK), builds it directly in your Nova project, and tests it automatically.

## Setup (Claude desktop app or claude.ai, about 5 minutes)

**Step-by-step guide with screenshots:** https://claude.ai/artifact/5ueP9G4avpLc5sZtsaHRGN

1. **Settings → Capabilities** → turn on **Create and edit files**.
2. **Plugins → Add → Add marketplace → Add from a repository**.
3. Type `NAKANO9331/delighted_nova_skill` → **Use** → **Sync** (leave *Sync automatically* off).
4. Click **Delightex nova** → **Add**. This installs the skill and the Nova connector together.
5. Click **Connect** next to *nova* and sign in to Nova.
6. Open a **new chat** and type: *I want the car to spin. Just write the prompt for me first.*
   You should see **Loaded skill delightex-nova** and a five-line prompt (01 SCOPE … 05 CHECK).

To get updates: **Plugins** → marketplace menu (**…**) → **Check for updates**.

---

## Other ways to install (optional)

### Upload the zip (if Add marketplace is not available)

1. Download [delightex-nova.zip](https://github.com/NAKANO9331/delighted_nova_skill/releases/latest/download/delightex-nova.zip) (do not unzip).
2. Upload it as a skill in Claude, then add the Nova connector from [delightex.com/nova/mcp](https://www.delightex.com/nova/mcp) → **Connect to Claude**.

### ChatGPT

1. Download the zip above and upload it under **Plugins → Skills → Add → Upload from your computer**.
2. Go to **Plugins**, search for "Delightex Nova", click **Install plugin**, and sign in to Nova.
3. Start a new chat.

### Claude Code (terminal, paid plan required)

```
/plugin marketplace add NAKANO9331/delighted_nova_skill
/plugin install delightex-nova@nova-skills
```

The plugin includes the Nova MCP connection. After installing, type `/mcp` → nova to sign in. If your terminal says `claude` is not found, see the [official setup guide](https://code.claude.com/docs/en/setup).

## Repo structure

```
delighted_nova_skill/
├── plugins/delightex-nova/
│   ├── .claude-plugin/plugin.json       Claude Code plugin info
│   ├── .mcp.json                        Built-in Nova MCP connection
│   └── skills/delightex-nova/           The skill (SKILL.md + references/)
├── .claude-plugin/marketplace.json      Claude Code marketplace list
├── .github/workflows/release.yml        Builds and publishes the zip when a version tag is pushed
└── scripts/build_zip.py                 Builds and checks the zip
```

The zip is not stored in the repo. GitHub Actions builds it and attaches it to the [Releases](https://github.com/NAKANO9331/delighted_nova_skill/releases) page.
