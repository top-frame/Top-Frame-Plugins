# Writing a Top Frame plugin

A Top Frame plugin is a folder with a `plugin.json` manifest and one executable entry point. Top Frame runs
the entry point on a timer and draws its output as a menu-bar title and a dropdown. This guide covers the
manifest, the output format, the sandbox, and how to test and submit a plugin.

Start from `template/` (a minimal, working plugin) and check your work with `scripts/plugin-lint.sh`. Where
this guide and the app disagree, the app wins: the parser is `src-tauri/src/plugins.rs` in the main Top Frame
repository.

## Deliverable

A folder named after the plugin's `id`:

- `plugin.json`: the manifest (below).
- The entry point (for example `run.sh`, `status.py`, `thing.js`). It must be executable (`chmod +x`) and start
  with a `#!` line.
- Optional helper files beside it. Symlinks are refused at install.
- `README.md`: what the plugin shows, its permissions and its limits. The store detail page shows it.

## The manifest

`plugin.json` is one JSON object.

| Field | Required | Rule |
| --- | --- | --- |
| `id` | yes | `A-Z`, `a-z`, `0-9`, `-`, `_`; at most 64 characters; must equal the folder name. |
| `name` | yes | Not blank; at most 120 characters. |
| `entry` | yes | Relative path to the entry point. No leading `/`, no `..`, no symlink. |
| `description` | no | One line, at most 280 characters, no control characters. |
| `refreshSeconds` | no | 15 to 86400. Default 60. How often the app may run the plugin while enabled. |
| `timeoutSeconds` | no | 1 to 30. Default 10. The whole process group is killed after this. |
| `environment` | no | Up to 32 names matching `A-Z`, `0-9`, `_` (1 to 64 characters). See the blocked list below. |
| `permissions` | no | `{"network": bool, "data": bool}`. Both default to false. |
| `render` | no | `menu-bar`, `dashboard` or `both`. Default `both`. |
| `urlScheme` | no | One custom scheme (2 to 32 lowercase characters, starts with a letter). Not `http`, `https`, `file`, `data`, `javascript`, `blob`, `topframe`, `topframe-lid`. |
| `open` | no | An `http(s)` link, or the `urlScheme` you declared. What the Settings Open button launches. |
| `guide` | no | An `http(s)` link to your README or docs. |

Store metadata (shown on the store cards; required for plugins in this catalog):

| Field | Rule |
| --- | --- |
| `category` | One of: `system`, `battery`, `network`, `developer`, `security`, `data`, `ai`. |
| `icon` | One line-icon name from the list below. Unknown names are drawn as the generic `plug` icon, and `build-index.py` rejects them. |
| `quality` | Whole number 1 to 5: how well the plugin works out of the box (5 means a local read with nothing to set up). |
| `ramMb` | Peak memory of one run in MB, measured with `/usr/bin/time -l`. Positive, at most 2048. |

Example:

```json
{
  "id": "build-status",
  "name": "Build status",
  "description": "Latest CI status for the main branch",
  "entry": "status.sh",
  "refreshSeconds": 60,
  "timeoutSeconds": 5,
  "environment": ["BUILD_LABEL"],
  "permissions": { "network": false, "data": false },
  "render": "both",
  "urlScheme": "buildstatus",
  "open": "https://ci.example.com/builds",
  "guide": "https://example.com/build-status/readme",
  "quality": 4,
  "ramMb": 3,
  "category": "developer",
  "icon": "wrench"
}
```

### Blocked environment names

The app sets these itself, so a plugin must not declare them: `PATH`, `HOME`, `SHELL`, `IFS`, `ENV`, `BASH_ENV`,
`ZDOTDIR`, `CDPATH`, `GIT_CONFIG`, `PYTHONPATH`, `PYTHONHOME`, `NODE_OPTIONS`, `PERL5OPT`, `RUBYOPT`, `TMPDIR`,
`TMP`, `TEMP`, `TOPFRAME_CACHE`, `TOPFRAME_CONFIG_DIR`, `XDG_CACHE_HOME`, and anything starting with `DYLD_`,
`LD_` or `GIT_CONFIG_`.

## Output format

Stdout is the whole interface.

- The **first line** is the menu-bar title, drawn as-is and clipped at 24 characters.
- A line that is exactly `---` starts the dropdown.
- Every other line is a **row**: `Title | key=value | key=value`.
- Fields split on the literal ` | ` (space, pipe, space). Do not put a bare ` | ` in a title; use ` · ` instead.
- Known keys: `color`, `font`, `size`, `href`, `bash`, `refresh`, `terminal`, `alternate`, `dropdown`, `trim`,
  `sfimage`, `image`, `length`, `ansi`, and `paramN`. Any other key is dropped.
- `href` must be `http(s)://`, or the one scheme in `urlScheme`. Anything else is a dead row.
- Titles are trimmed, control characters are stripped, empty titles are skipped.
- At most 500 lines are read and at most 250 rows are drawn.
- Stderr is kept for the health inspector and never shown.

Worked example:

```
Build 42
---
main branch · passed · 3m ago
Open build | href=https://ci.example.com/builds/42
```

Exit 0 whenever you printed rows, even if a source was unavailable. A non-zero exit looks like a crash.

## Permissions and the sandbox

Every run is wrapped in `sandbox-exec` with `(deny default)`. The app fixes the environment: `PATH` is
`/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin:/usr/local/bin`, and `HOME`, `TMPDIR`, `TMP`, `TEMP`,
`TOPFRAME_CACHE` and `XDG_CACHE_HOME` all point at the cache directory.

- **Reads:** `/System`, `/usr` (which covers `/usr/local`), `/bin`, `/sbin`, `/dev`, the Homebrew `bin`, `lib`,
  `opt` and `Cellar` prefixes, the plugin's own folder, `/private/etc/ssl`, the resolver and hosts files, and the
  timezone database.
- **Writes:** only `$TOPFRAME_CACHE` and `/dev/null`. Everything else is read-only, including `/tmp` and your home folder.
- **Network:** sockets (loopback included) exist only with `"permissions": {"network": true}`.
- **Data:** `"permissions": {"data": true}` gives read-only access to Top Frame's own recordings, and
  `$TOPFRAME_CONFIG_DIR` points there. A plugin can never rewrite that history.
- **Timeout:** the process group is killed at `timeoutSeconds`. A timeout or fatal signal pauses the plugin.
- **Fail closed:** exit code 71 with `sandbox-exec:` on stderr means the sandbox blocked the plugin. There is no retry without the sandbox.
- **Linux and Windows:** there is no `sandbox-exec`, so plugins do not run there. There is no unsandboxed fallback.

A plugin that only works without a sandbox is broken. Test under the sandbox (the lint script does this for you).

## Environment fields

Each name you declare in `environment` is a setting the user fills in under Settings > Plugins. Read it from the
environment, never hard-code it. Every declared value is **redacted** from your output, so never echo a setting
back as a row: it will read `[redacted]`. Print a derived value instead. Never print a token, key or password.

If a value is unset or unreadable, print `not reported` (or a short reason). Never print a placeholder that looks
like a real reading. A missing source is a row, not a crash.

## Categories

`system`, `battery`, `network`, `developer`, `security`, `data`, `ai`

## Icon names

Use one of these line-icon names for `icon`. The list is `scripts/icons.txt`, generated from the app's icon set:

`more`, `bolt`, `gauge`, `globe`, `list`, `sliders`, `cpu`, `mem`, `gpu`, `disk`, `net`, `wifi`, `batt`, `temp`, `bt`, `clock`, `gear`, `pause`, `play`, `laptop`, `power`, `bell`, `eyeoff`, `archive`, `info`, `menubar`, `activity`, `plug`, `pin`, `search`, `palette`, `keyboard`, `music`, `wrench`, `eye`, `heart`, `gift`, `chat`, `box`, `coin`, `sun`, `fan`, `shield`, `news`, `moon`, `lock`, `chart`, `link`, `code`

## Testing your plugin

```sh
chmod +x run.sh          # the entry must be executable
sh -n run.sh             # or: node --check, python3 -m py_compile
scripts/plugin-lint.sh my-plugin    # from the repo root, on your plugin folder
python3 scripts/build-index.py      # rebuild index.json (fails on a bad icon or missing metadata)
python3 scripts/check-no-emoji.py   # no emoji anywhere in the repo
```

`plugin-lint.sh` checks the manifest the way the app parses it, runs the entry with the app's fixed `PATH` and
cache-shaped `HOME`, checks every row against the output grammar, fails on secret-shaped output, and re-runs
the entry under a sandbox profile that mirrors the app's allowlist. It must print `OK <id>`. It cannot grant
the `data` permission, so a data-only failure there is expected; test that path by hand. It also cannot set
your declared environment values, so test the configured paths by hand as well.

## Submitting a plugin

1. Fork the repo and create a branch.
2. Add your folder at the top level, named after the plugin's `id`, with `plugin.json`, the entry point and `README.md`.
3. Run the checks above. All must pass.
4. Commit `index.json` (the rebuilt catalog) together with your plugin.
5. Open a pull request. The PR template lists the checklist: lint passes, README, no emoji, index rebuilt.

CI runs the same lint on every plugin and the template, checks for emoji, and fails if `index.json` is out of date.
See `CONTRIBUTING.md` for the rest of the process.
