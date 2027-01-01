---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-31
share: shareable
---

# Set up a private vault

1. Run `python create-vault.py NEW_DIRECTORY`. Copy blank templates to `99 System/Templates`. Keep this kit for the linked guides. Update the links in your private copies if you move them. Before you fill a copy, set share to personal, assign a stable ID and reset both dates.
2. Initialize Git inside the vault. Exclude caches, local settings and credentials. Review the first diff. Commit a clean baseline to a private history.
3. Give a headless VPS a private checkout. Assign one writer. If the Vault Keeper runs there, pause desktop edits during a write. Pull with `git pull --ff-only`. Stop on divergence. Commit only intended files.
4. Choose how devices get copies. Exclude Git metadata, local indexes and temporary files.
   - **GitHub-only:** GitHub is the master copy. Desktops use Git or the Obsidian Git plugin, pulling before every change and pushing after. Phones read notes through the GitHub app or the GitHub website. Do not rely on the Obsidian Git plugin on phones: its author calls mobile "very unstable" ([Obsidian Git: mobile support](https://github.com/Vinzent03/obsidian-git#mobile-support-experimental)).
   - **Obsidian Sync:** Use it when people need to edit notes in Obsidian on a phone. It costs $4 per user per month billed annually, or $5 billed monthly ([Obsidian pricing](https://obsidian.md/pricing)), and every user of a shared vault needs an active Sync subscription ([Obsidian: shared vaults](https://obsidian.md/help/sync/collaborate)). Let one desktop exchange commits with GitHub. Wait for sync to finish before a pull. On conflict, pause sync, preserve both versions and ask the owner to reconcile them.
5. Point a local QMD collection at the Markdown folders. Refresh the index after sync and test a known title. Keep the index private. Read the source before acting on a search result.
6. Version bot instructions and context in private Git history. Record the matching revision in the work log. Keep encrypted snapshots on separate storage. Test a restore in an empty directory.

## Configure the scripts

Use Python 3.12. Run the tools in `04-source-pipelines/scripts` with Python. Copy config.example.json outside the kit and set SECOND_BRAIN_CONFIG to the absolute path of that copy. Use absolute vault and inbox paths. Set the timezone to an IANA zone. Keep the inbox outside the vault. Use lowercase keys for projects and bot_labels. Each project maps to a pair of display label and relative log path or null as the second value. Store credentials only in the environment.

Create a private deny list from the example at the configured vault-relative path. Add private terms before running `check-shareable --strict-links`. Run `check-filenames` against the Git checkout. With no config, scripts use the current directory as the vault. Run `auto_file_vault_inbox.py --dry-run` before filing. Inspect held items and verify the destination.
