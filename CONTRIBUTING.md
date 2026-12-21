# Contributing

Thanks for writing a plugin for Top Frame. This repository is the public catalog of plugins that ship in the
in-app plugin store.

## Before you start

- Read [docs/WRITING-A-PLUGIN.md](docs/WRITING-A-PLUGIN.md): the manifest, the output format, the sandbox and the checks.
- Copy [template/](template/) to start a plugin. It lints clean as it is.
- Open an issue with the plugin idea template if you want to discuss it first.

## Pull requests

1. Fork the repo and branch from `main`.
2. Add or change one plugin folder per PR where you can. Each folder is named after its `id`.
3. Run the checks locally:

   ```sh
   scripts/plugin-lint.sh <plugin-folder>
   python3 scripts/check-no-emoji.py
   python3 scripts/build-index.py
   ```

   Every plugin must print `OK <id>`. Commit the regenerated `index.json`.
4. Update the plugin's `README.md` if behaviour, permissions or environment fields changed.
5. Do not use emoji anywhere: not in files, not in plugin output.
6. Open the PR and fill in the checklist. CI runs the same checks and must be green before merge.

## Rules for plugins in this catalog

- No secrets in output or in the repository. Read secrets only from declared `environment` values.
- Degrade honestly: print `not reported` rather than an invented value.
- Request `network` or `data` permissions only when the plugin needs them, and say why in its README.
- Keep runs short: one run, one print, exit. No daemons, no sleeping.
- Licence: contributions are accepted under the GNU GPL-3.0 (see [LICENSE](LICENSE)).

## Reporting problems

Use the bug report template for a plugin that misbehaves. For a security issue, do not open a public issue;
report it privately to the maintainers of the Top Frame app.
