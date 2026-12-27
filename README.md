<!-- markdownlint-configure-file {"MD013": false, "MD041": false, "MD033": {"allowed_elements": ["a", "b", "br", "code", "details", "h1", "h2", "img", "p", "picture", "source", "sub", "summary"]}} -->

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/art/cover-still.webp">
    <img src="docs/assets/art/cover.gif" width="100%" alt="A punk hyena bursts through a red television holding a clapperboard. The Agent-Youtube title and the circular CalvoDev mark sit on the cream paper to the left.">
  </picture>
  <br>
  <sub>Google Flow AI collage with locally set type, a moving paper scrap and play-symbol glint, and the CalvoDev logo. <a href="docs/assets/art/cover-still.webp">Still cover</a>.</sub>
</p>

<h1 align="center">Agent-Youtube</h1>

<p align="center"><b>Draft and check your YouTube content before you publish.</b></p>

<p align="center">
  A Gentle Shell subagent for Pi that drafts scripts, checks titles and thumbnails, and builds chapters from recordings. It bundles the youtube-agent-skill pack and registers TubeMaster for authenticated channel operations.
</p>

<p align="center">
  <a href="#license"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-a31e37?style=for-the-badge&amp;labelColor=1a1020"></a>
  <a href="#the-eleven-skills"><img alt="11 skills" src="https://img.shields.io/badge/11%20skills-FF0033?style=for-the-badge&amp;labelColor=1a1020"></a>
  <a href="#tubemaster-oauth"><img alt="MCP: TubeMaster" src="https://img.shields.io/badge/MCP-TubeMaster-FF0033?style=for-the-badge&amp;labelColor=1a1020"></a>
  <img alt="Gentle Shell / Pi subagent" src="https://img.shields.io/badge/Gentle%20Shell%20%2F%20Pi-subagent-423139?style=for-the-badge&amp;labelColor=1a1020">
  <img alt="Claude Code skills" src="https://img.shields.io/badge/Claude%20Code-skills-423139?style=for-the-badge&amp;labelColor=1a1020">
  <img alt="Python 3 tools: no third-party Python dependencies" src="https://img.shields.io/badge/Python%203%20tools-no%20deps-a31e37?style=for-the-badge&amp;labelColor=1a1020">
  <a href="docs/methodology.md#real-installation-and-demo"><img alt="Status: local demo verified" src="https://img.shields.io/badge/status-local%20demo%20verified-8f263c?style=for-the-badge&amp;labelColor=1a1020"></a>
</p>

<p align="center">
  <a href="#what-it-does">What it does</a> ·
  <a href="#the-eleven-skills">The eleven skills</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#tubemaster-oauth">TubeMaster OAuth</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#safety">Safety</a> ·
  <a href="#testing">Testing</a> ·
  <a href="#methodology">Methodology</a> ·
  <a href="#uninstall">Uninstall</a> ·
  <a href="#credits">Credits</a> ·
  <a href="#license">License</a> ·
  <a href="#community">Community</a>
</p>

> [!NOTE]
> Agent-Youtube requires your explicit confirmation before it publishes, uploads (even privately), or makes any other change to a channel. Drafting and local checks don't need Google OAuth.

<a name="what-it-does"></a>
<h2 align="center">What it does</h2>

<p align="center">
  <img src="docs/assets/art/what-it-does.webp" width="540" alt="A coral octopus in headphones trims a film strip, sketches a thumbnail, and holds a stopwatch.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

Give the agent an idea, a draft, or a recording. It can score hooks, lint a title and thumbnail pair, or draft timestamped chapters. The terminal-style screenshots below were rendered from recorded results. Click a preview to read it at full size.

<p align="center">
  <a href="docs/assets/hookscore.png"><picture>
    <source media="(max-width: 600px)" srcset="docs/assets/captures/hookscore-mobile.png">
    <img src="docs/assets/captures/hookscore.png" width="680" alt="Hook score breakdown ending in a verdict of 67, WORKABLE.">
  </picture></a>
  <br>
  <sub>In the recorded demo, <code>hookscore.py</code> rated the revised hook 67 (WORKABLE) and identified specificity as its weakest property.</sub>
</p>

<p align="center">
  <a href="docs/assets/title.png"><picture>
    <source media="(max-width: 600px)" srcset="docs/assets/captures/title-mobile.png">
    <img src="docs/assets/captures/title.png" width="680" alt="Title and thumbnail lint output: 98 out of 100, with a warning about mobile truncation.">
  </picture></a>
  <br>
  <sub>In the same demo, <code>title.py</code> scored the selected pair 98/100 and warned about mobile truncation.</sub>
</p>

<details>
<summary>Recorded demo: first pass and revision</summary>

<p align="center">
  <a href="docs/assets/demo.png"><picture>
    <source media="(max-width: 600px)" srcset="docs/assets/captures/demo-mobile.png">
    <img src="docs/assets/captures/demo.png" width="680" alt="Drafting demo excerpt with five hook scores, the revision, and the selected title and thumbnail.">
  </picture></a>
  <br>
  <sub>The live demo notes show the first pass, the revised ranking, and the final title and thumbnail pair. Nothing was published.</sub>
</p>

</details>

<a name="the-eleven-skills"></a>
<h2 align="center">The eleven skills</h2>

<p align="center">
  <img src="docs/assets/art/eleven-skills.webp" width="540" alt="Eleven red and cream robots pose with film equipment: cameras, lights, a boom mic, a reel, and a clapperboard.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

Use these names to ask for a specific skill when delegating. The agent reads the relevant `SKILL.md` before acting. See its [routing table](agents/agent-youtube.md) for the installed paths.

| Skill command | What it does | Python tool |
| --- | --- | --- |
| `yt-audit` | Audits a channel or diagnoses growth. | |
| `yt-chapters` | Writes and validates timestamped chapters. | `chapters.py` |
| `yt-comment` | Triages comments and drafts replies. | |
| `yt-edit` | Makes a timecoded edit list from a recording. | `deadair.py` |
| `yt-package` | Pairs a title with a thumbnail and checks both. | `title.py` |
| `yt-plan` | Builds a weekly or monthly publishing calendar. | |
| `yt-retention` | Diagnoses viewer drop-offs from a Studio export. | `retention.py` |
| `yt-script` | Writes a script and scores its hooks. | `hookscore.py` |
| `yt-seo` | Drafts descriptions, tags, and search-facing copy. | |
| `yt-shorts` | Finds and scripts Shorts from a longer video. | |
| `yt-viral` | Finds niche outliers and explains what worked. | `swipe.py` |

<details>
<summary>Recorded Pi skill discovery</summary>

<p align="center">
  <a href="docs/assets/skills.png"><picture>
    <source media="(max-width: 600px)" srcset="docs/assets/captures/skills-mobile.png">
    <img src="docs/assets/captures/skills.png" width="680" alt="The eleven installed Pi skill paths.">
  </picture></a>
  <br>
  <sub>The real-home check found all 11 skills in the Pi skill directory.</sub>
</p>

</details>

<a name="how-it-works"></a>
<h2 align="center">How it works</h2>

<p align="center">
  <img src="docs/assets/art/how-it-works.webp" width="540" alt="A yellow marble stops at a red gate watched by a bulldog after a paper track past a funnel, scales, and scissors.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

In Pi, Agent-Youtube reads the creator's voice profile and routes the request to the relevant skill. The agent can prepare and check drafts without Google OAuth. It uses TubeMaster for authenticated channel operations, and the operator install requires explicit confirmation before any channel change.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/workflow-dark.svg">
    <img src="docs/assets/workflow-light.svg" width="397" alt="Delegate in Pi, read the voice profile and skill, prepare and check a draft. For an optional channel change, confirm it before using TubeMaster.">
  </picture>
  <br>
  <sub>The drafting and approval flow, rendered from <a href="docs/assets/src/workflow/agent-youtube.workflow.json">the Archify source</a>.</sub>
</p>

For public listings and metadata the agent uses `yt-dlp`; for transcripts and frames it uses `watch-video`. Claude Code gets its own copies of the skills. The subagent and MCP registration are installed in Gentle Shell.

<a name="getting-started"></a>
<h2 align="center">Getting started</h2>

<p align="center">
  <img src="docs/assets/art/getting-started.webp" width="540" alt="A penguin in goggles fuels a rocket shaped like a red movie camera.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

You need Linux or macOS, Bash 4 or newer, Git, Python 3, Node.js 20.9 or newer, and npm. The installer checks Git, Python 3, npm, and the Node.js version before it changes anything. On macOS the system Bash is 3.2; install Bash 4 or newer (`brew install bash`) and run the scripts with it. To invoke the subagent, use Pi with Gentle Shell and access to a model.

```bash
git clone https://github.com/CalvoDevs/agent-youtube ~/p/agent-youtube
cd ~/p/agent-youtube
bash install.sh
```

Fill in `~/.claude/youtube/voice.md` with your audience, voice, and claims policy. Start a new Pi session and check that `agent-youtube` appears in the subagent list. For video analysis, have `watch-video` and its `video-watcher` skill installed; `yt-dlp` is used for public listings and metadata. The installer does not install those tools or either host application.

<details>
<summary>What the installer changes</summary>

| Default location | Change |
| --- | --- |
| `~/p/agent-youtube/vendor/` | Checks out the two pinned upstream repos at detached commits and runs `npm ci` (or `npm install` without a lockfile) in `vendor/tubemaster/`. `vendor/` is gitignored. |
| `~/.agents/skills/` and `~/.claude/skills/` | Copies all 11 `yt-*` skills to both locations. A skill you edited is not overwritten unless you pass `--force`, which first moves it to `<skill>.bak.<timestamp>`. |
| `~/.claude/youtube/voice.md` | Copies the template only if the path does not already exist. |
| `~/.gentle-shell/agent/agents/agent-youtube.md` | Renders the subagent definition with your resolved voice path and Pi skills directory. A modified file is kept unless you pass `--force`. |
| `~/.gentle-shell/agent/mcp.json` | Adds the `tubemaster` stdio entry, which runs `npm run mcp:video-metadata` from the TubeMaster checkout. The `npm` command is registered by absolute path, so GUI sessions without your shell's `PATH` still find it. |
| `~/.gentle-shell/agent/subagents.json` | Adds the `agent-youtube` profile: the model from `AGENT_YOUTUBE_MODEL` (omitted by default, so your configured default applies) and the effort (`high` by default). |
| `~/.gentle-shell/agent/agent-youtube.manifest.json` | Records exactly what was installed, including a hash of each copied skill, so upgrades and uninstalls know what is still unmodified. |

### Options and environment

`bash install.sh --help` lists everything below. `--force` overwrites entries, skills, and the agent file you modified; each is backed up first.

| Variable | Effect |
| --- | --- |
| `AGENT_YOUTUBE_MODEL` | Model for the agent. Unset: the key is omitted and your default applies. |
| `AGENT_YOUTUBE_EFFORT` | `low`, `medium`, `high` (default), or `max`. Written as `thinking` in the agent frontmatter and `effort` in `subagents.json`; both always carry the same value. |
| `AGENT_YOUTUBE_OPERATOR` | `1` adds the mutating TubeMaster tools (see below). |
| `VENDOR_DIR`, `PI_SKILLS_DIR`, `CLAUDE_SKILLS_DIR`, `CLAUDE_YOUTUBE_DIR`, `GENTLE_AGENT_DIR` | Override destinations. A relative `VENDOR_DIR` is resolved against the current directory. |
| `YT_SKILL_REPO`, `TUBEMASTER_REPO` | Alternate Git sources for the pinned repos. |
| `SKIP_NPM=1` | Skip the npm step. |

The voice path and skills directory in the agent prompt come from the resolved `CLAUDE_YOUTUBE_DIR` and `PI_SKILLS_DIR`. If `watch-video` or `yt-dlp` is missing the installer warns on stderr, and the agent says so and works from what you provide.

### Read-only and operator installs

The default install gives the agent only read-only TubeMaster tools, so drafting workflows cannot upload, publish, or delete. To allow channel changes, reinstall with `AGENT_YOUTUBE_OPERATOR=1 bash install.sh`. The agent still asks for your explicit confirmation before any change.

### Upgrades and local edits

Install validates the configs before it creates or clones anything, so a rejected install changes nothing. A symlinked agent file is never written through: `--force` replaces the link itself. Reinstall upgrades entries that still match the manifest, leaves unchanged ones alone, and stops with guidance if you modified an entry, a skill, or the agent file. The check happens before the vendor checkout moves to a new pin, so an upstream bump alone never counts as your edit. Rerun with `--force` to overwrite; the originals are kept as `<name>.bak.<timestamp>` (config files get `<name>.json.bak.<UTC timestamp>` beside the configured path, and the file's mode is preserved).

Config files must be plain JSON. Comments and trailing commas are not supported; the installer stops with a clear error and changes nothing.

</details>

### Install with an AI assistant

```text
In a Linux or macOS shell, check for Bash 4+, Git, Python 3, Node.js 20.9+ and npm.
Ask before cloning https://github.com/CalvoDevs/agent-youtube or running its installer.
Clone to ~/p/agent-youtube and use bash install.sh from that checkout with default
read-only permissions. The installer pins youtube-agent-skill and TubeMaster.
Keep my existing files and configs; do not use --force or sign in to Google.
Report the installer result and ask me to confirm that agent-youtube appears in
a new Pi session. Leave the creator voice profile for me to fill in.
```

<a name="tubemaster-oauth"></a>
<h2 align="center">TubeMaster OAuth</h2>

<p align="center">
  <img src="docs/assets/art/tubemaster.webp" width="540" alt="A badger locksmith holds a gold key beside a vault door with a film reel at its center.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

Follow [TubeMaster's getting-started guide at the pinned revision](https://github.com/Gentleman-Programming/tubemaster/blob/a8497dcd50630c701c5dae5e5e17dfcc9e6819e9/docs/getting-started.md) to set up Google OAuth and create `vendor/tubemaster/.env.local` locally. Then sign in yourself:

```bash
cd ~/p/agent-youtube/vendor/tubemaster
npm run cli:video-metadata -- auth login
npm run cli:video-metadata -- auth whoami
```

The installer registers the MCP server without signing in. The server can list its tools before login; that list does not verify account or channel access. Use the upstream guide to select the expected write channel before proposing a channel change.

<a name="usage"></a>
<h2 align="center">Usage</h2>

<p align="center">
  <img src="docs/assets/art/usage.webp" width="540" alt="A coral squid on a skateboard films itself on a ramp made of film strip.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

After [installing](#getting-started), ask the main agent in Pi to delegate a request by name. The first example returns scored hooks and a title/thumbnail check; it does not touch your channel.

> Delegate to `agent-youtube`: score five opening hooks for a video about using AI coding agents for 30 days. Then lint a title and thumbnail pair. Draft only.
>
> Delegate to `agent-youtube`: use this recording to draft timestamped chapters. Cite the timestamps and tell me if you only had the transcript.

<details>
<summary>Run the Python tools directly</summary>

These examples use the default Pi skill directory. The same tools are in the Claude Code copies.

```bash
(cd "$HOME/.agents/skills/yt-script" && \
  python3 hookscore.py --hook "Before you let an agent touch your repo, here is what 30 days of it did to mine.")

(cd "$HOME/.agents/skills/yt-package" && \
  python3 title.py --title "I Let AI Agents Write Every Line for 30 Days" --thumb "HOW BAD?")
```

</details>

<a name="safety"></a>
<h2 align="center">Safety</h2>

<p align="center">
  <img src="docs/assets/art/safety.webp" width="540" alt="A goose crossing guard raises a blank paddle in front of a cannon filled with film cans.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

The agent must show the proposed change, target account and channel, and affected items before asking for explicit confirmation. That rule covers uploads (even private ones), publishing, metadata changes, scheduling, and other channel mutations. If any detail changes, the agent must ask again. A tool confirmation token does not count as user approval. The agent is instructed to keep TubeMaster's channel, preview, and confirmation checks in place. Comment replies are drafts for you to post.

The agent must cite metric sources, label estimates, and say when data is missing. It must not invent numbers, read credentials, or use cookies or login with `yt-dlp`. Hook and title scores are local heuristics, not YouTube analytics.

<a name="testing"></a>
<h2 align="center">Testing</h2>

<p align="center">
  <img src="docs/assets/art/testing.webp" width="540" alt="A frog crash-test dummy sends a TV toward a wall of pillows while a mouse takes notes.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

Provide local Git clones containing the pinned upstream commits and run from the project checkout:

```bash
YT_SKILL_REPO=/path/to/youtube-agent-skill \
TUBEMASTER_REPO=/path/to/tubemaster \
bash tests/test_install.sh
```

The test creates temporary home and vendor directories and skips npm. It verifies `--help` and usage errors, pre-flight failures (using stub tools on `PATH`), pinned checkouts, both sets of skills against the list in `config/paths.sh`, a fresh install without existing configs, idempotent reinstall, modified-skill refusal and `--force` backups, uninstall preservation and warnings, a missing vendor checkout, and a relative `VENDOR_DIR`. The Python side runs with `python3 -m unittest discover -s tests -p 'test_*.py'`.

<details>
<summary>Installer test screenshot: three passing checks</summary>

<p align="center">
  <a href="docs/assets/install-test.png"><picture>
    <source media="(max-width: 600px)" srcset="docs/assets/captures/install-test-mobile.png">
    <img src="docs/assets/captures/install-test.png" width="680" alt="Three passing installer checks from a temporary home, with npm skipped.">
  </picture></a>
  <br>
  <sub>Recorded installer output from an earlier test run. See <a href="docs/methodology.md#installer-integration-test">the test scope</a>.</sub>
</p>

</details>

<a name="methodology"></a>
<h2 align="center">Methodology</h2>

[How Agent-Youtube was built and verified](docs/methodology.md) separates the temporary-home test from the real installation and drafting demo. It also shows how the original screenshots were rendered. See the [capture manifest](docs/assets/src/captures.md) for the README copies and the [art manifest](docs/assets/src/arte/README.md) for the new cover.

<a name="uninstall"></a>
<h2 align="center">Uninstall</h2>

```bash
cd ~/p/agent-youtube
bash uninstall.sh
```

Uninstall removes the JSON entries recorded in the manifest and backs up the configs it changes. It removes a skill only if it is a real directory identical to the hash the installer recorded in the manifest (the vendor copy is used only when no hash was recorded, so a missing or moved `vendor/` does not block it), and the agent file only if it still matches what was installed; it then removes `agents/` only if that is left empty. Modified or symlinked skills, a symlinked or modified agent file are kept. Each item is reported on stdout as `removed`, `unchanged`, `skipped (modified)`, or `skipped (symlink)`, and every skipped path is listed on stderr with its reason. When anything was kept, the final message says "some items were kept" (the exit code is still 0). Uninstall also keeps the voice profile, Git checkouts, backups, and unrelated entries. Use the same path overrides as the install, if any.

<a name="credits"></a>
<h2 align="center">Credits</h2>

<p align="center">
  <img src="docs/assets/art/credits.webp" width="540" alt="Five animals bow under theater spotlights between red film-strip curtains.">
  <br>
  <sub>AI illustration from Google Flow.</sub>
</p>

### Upstream projects

- [youtube-agent-skill](https://github.com/jakeschincariol/youtube-agent-skill), by Jake Schincariol ([MIT](https://github.com/jakeschincariol/youtube-agent-skill/blob/a2feb2104981a375ffd4f87ee04f4f5344ac43c6/LICENSE)): the eleven skills and their Python tools, pinned to [a2feb21](https://github.com/jakeschincariol/youtube-agent-skill/tree/a2feb2104981a375ffd4f87ee04f4f5344ac43c6).
- [TubeMaster](https://github.com/Gentleman-Programming/tubemaster), by Gentleman Programming ([MIT](https://github.com/Gentleman-Programming/tubemaster/blob/a8497dcd50630c701c5dae5e5e17dfcc9e6819e9/LICENSE)): the MCP server and OAuth CLI, pinned to [a8497dc](https://github.com/Gentleman-Programming/tubemaster/tree/a8497dcd50630c701c5dae5e5e17dfcc9e6819e9).

### Artwork and documentation

- [Google Flow](https://labs.google/fx/tools/flow), by Google ([service terms](https://policies.google.com/terms); artwork license not verified): the AI cover collage and section illustrations. See the [art manifest](docs/assets/src/arte/README.md) for prompts, outputs and local edits.
- [CalvoDev](https://github.com/CalvoDevs) supplied original artwork (separate brand terms): the cover mark and Discord welcome illustration.
- [Noto Sans](https://github.com/notofonts/latin-greek-cyrillic), by the Noto contributors ([SIL OFL 1.1](https://github.com/notofonts/latin-greek-cyrillic/blob/main/OFL.txt)): the cover lettering.
- [Archify](https://github.com/tt-a1i/archify), by tt-a1i ([Apache-2.0](https://github.com/tt-a1i/archify/blob/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/LICENSE)): the light and dark workflow exports.
- [Creative Stack](https://github.com/CalvoDevs/Creative-stack), by CalvoDev ([MIT](docs/assets/src/workflow/style-workflow.py)): the compact workflow styling pass.
- [Post-GitHub](https://github.com/CalvoDevs/post-github), by CalvoDev ([MIT](https://github.com/CalvoDevs/post-github/blob/main/LICENSE)): the README layout, diagram export recipe and documentation checks.
- [Shields.io](https://shields.io/), by the Shields contributors (dual-licensed under [MIT](https://github.com/badges/shields/blob/master/LICENSE-MIT) and [Apache-2.0](https://github.com/badges/shields/blob/master/LICENSE-APACHE)): the header badges.

<a name="license"></a>
<h2 align="center">License</h2>

Agent-Youtube is released under the [MIT License](LICENSE). The upstream checkouts retain their own licenses and notices. The CalvoDev brand artwork and Flow illustrations are separate from the code license.

<a name="community"></a>
<h2 align="center">Community</h2>

Join [Discord](https://discord.gg/gbRjqCsv7), watch [YouTube](https://www.youtube.com/@Calvo-Dev), read the [Wiki](https://wiki.rdktech.us/), or find [CalvoDev on GitHub](https://github.com/CalvoDevs).

<p align="center">
  <a href="https://discord.gg/gbRjqCsv7"><img src="docs/brand/calvodev-community.jpg" width="600" alt="CalvoDev Discord welcome artwork with a cyan circuit-board portrait."></a>
  <br>
  <sub>Discord welcome artwork supplied by CalvoDev.</sub>
</p>
