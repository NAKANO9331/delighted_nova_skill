# delighted_nova_skill

A skill that lets Claude build 3D scenes for you in Delightex Nova. Describe what you want in one sentence. Claude turns it into a five-part prompt (SCOPE / TARGET / BEHAVIOR / LIMIT / CHECK), builds it directly in your Nova project, and tests it automatically.

## Setup (Claude desktop app, about 5 minutes)

Everything is done by clicking inside the Claude desktop app. No terminal or commands needed.

### 1. Download the skill

Download **[delightex-nova.zip](https://github.com/NAKANO9331/delighted_nova_skill/releases/latest/download/delightex-nova.zip)**.

**Do not unzip it.**

### 2. Upload the skill to Claude

1. Open the Claude desktop app. Click your profile picture (bottom left) → **Settings → Capabilities**, and make sure **Code execution and file creation** is turned on.
2. Go to **Customize → Skills** and click **+ → Create skill → Upload a skill**.
3. Select the `delightex-nova.zip` you just downloaded.
4. Check that **delightex-nova** appears in the list and its toggle is on.

### 3. Connect Nova

1. In your browser, open [delightex.com/nova/mcp](https://www.delightex.com/nova/mcp). On the **Claude** tab, click **Connect to Claude**.
2. Claude opens the "Add custom connector" screen with the name `Delightex Nova` and the URL `https://mcp.nova.delightex.com/mcp` already filled in. Leave the other options as they are and click **Add**.
3. Sign in to your Nova account on the page that opens and click Allow.

### 4. Start a new chat and test

Open a **new chat** in Claude's regular **Chat** view and type:

> I want the car to spin. Just write the prompt for me first.

If Claude replies with a five-line prompt from 01 SCOPE to 05 CHECK, the setup worked.

Use the regular Chat view, not the Code tab. The Code tab cannot see skills you upload in Customize.

---

## Other ways to install (optional)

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
