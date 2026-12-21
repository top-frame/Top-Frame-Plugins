# Top Frame Plugins

Plugins for **Top Frame 5.0**, the macOS menu bar app. Top Frame 5.0 is in public beta; download it from
[the Top Frame releases page](https://github.com/top-frame/top-frame/releases).

**34 plugins**, listed in the in-app plugin store (Settings › Plugins). Every one passes
`scripts/plugin-lint.sh`, the same check CI runs: manifest rules, entry syntax, a real run under the app's
sandbox, output rows the app can parse, and no secret-looking output. Each carries store metadata: quality
(1 to 5), measured RAM per run, category and icon.

- **They add no memory to Top Frame.** A plugin is a short script that runs and exits. The RAM column is the peak of one run.
- **Install side by side, remove cleanly.** Ids are unique. Remove deletes the script, saved environment values and history.
- **Plugins you write yourself are your own responsibility.** Top Frame verifies only what this repository and the store ship.

## Install

Either way, a plugin stays switched off until you enable it.

- **In the app:** open Settings › Plugins and install from the store. Each plugin has a detail page with a preview and its README.
- **From a terminal:**

  ```console
  $ topframe plugin install thermal
  $ topframe plugin enable thermal
  ```

  `topframe plugin install <folder>` takes a plugin folder from this repository (for example `thermal`).

## Plugins

| Plugin | id | Category | Quality | RAM per run | Refresh | Icon | What it does |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Ask My Mac](ask-my-mac/) | `ask-my-mac` | ai | 3/5 | ~3 MB | 15 min | `chat` | Ask plain-language questions about your own recorded history (battery, DVR, disk), answered by a local model or your own API key. |
| [Top Frame Detect](topframe-detect/) | `topframe-detect` | ai | 4/5 | ~3 MB | 1 min | `eye` | Whether Top Frame Detect, the offline AI text and image detector, is installed, with links to get it and read how it works. |
| [Backup age](backup-age/) | `backup-age` | data | 3/5 | ~3 MB | 1 h | `archive` | How old the newest restic snapshot or rsync target is, with the repository string, never a password. |
| [Battery health](battery-health/) | `battery-health` | battery | 5/5 | ~3 MB | 1 min | `batt` | Battery health percentage and cycle count from the IO Registry, with charge level in the dropdown. |
| [Battery plus](battery-plus/) | `battery-plus` | battery | 5/5 | ~3 MB | 1 min | `batt` | Charge, health, cycles, battery temperature and charger watts from the IO Registry, plus the overnight drain Top Frame recorded over time. |
| [Outdated Homebrew formulae](brew-outdated/) | `brew-outdated` | developer | 4/5 | ~297 MB | 6 h | `box` | How many Homebrew formulae are behind, served from a 6-hour cache because brew is slow. |
| [Chip and cores](cpu-arch/) | `cpu-arch` | system | 5/5 | ~3 MB | 1 h | `cpu` | The Mac's chip, architecture, CPU core split and installed memory, read from sysctl and uname. |
| [Crypto price](crypto-price/) | `crypto-price` | data | 4/5 | ~6 MB | 5 min | `coin` | BTC or ETH price with its 24-hour move in the bar, both coins and the reading time in the dropdown. CoinGecko, no key. |
| [Daylight](daylight/) | `daylight` | data | 4/5 | ~3 MB | 1 h | `sun` | Sunrise, sunset and the daylight left today for one city, from Open-Meteo. The bar is the daylight remaining. |
| [Disk free space](disk-free/) | `disk-free` | system | 5/5 | ~8 MB | 1 min | `disk` | Free space on the boot volume and disk SMART status, with a plain warning row below 10% free. |
| [Running containers](docker-ps/) | `docker-ps` | developer | 3/5 | ~3 MB | 1 min | `box` | How many Docker containers are running, with up to three names. |
| [Fan speed](fan-speed/) | `fan-speed` | system | 4/5 | ~3 MB | 1 min | `fan` | Fan RPM when this Mac exposes it without root, and an honest row when it does not. |
| [Firewall state](firewall-state/) | `firewall-state` | security | 5/5 | ~3 MB | 5 min | `shield` | macOS application firewall state: global on/off, stealth mode and block-all, read without root. |
| [GitHub CI](github-ci/) | `github-ci` | developer | 3/5 | ~3 MB | 5 min | `wrench` | The latest GitHub Actions run for one repository: status, conclusion and branch. |
| [GitHub notifications](github-notifications/) | `github-notifications` | developer | 3/5 | ~3 MB | 5 min | `bell` | Unread GitHub notification count for the token's account, read from the notifications API. |
| [GPU load](gpu-load/) | `gpu-load` | system | 5/5 | ~4 MB | 30 s | `gpu` | GPU utilisation, core count and in-use memory from the IO Registry, no root and no network. |
| [Hacker News](hackernews/) | `hackernews` | data | 5/5 | ~6 MB | 10 min | `news` | Top Hacker News story: its score in the menu bar, the top five with points and comments in the dropdown. |
| [Disk throughput](iostat-disk/) | `iostat-disk` | system | 5/5 | ~3 MB | 30 s | `activity` | Live read/write throughput for the boot disk, sampled over one second with iostat. |
| [JSON API value](json-api/) | `json-api` | developer | 3/5 | ~3 MB | 2 min | `code` | Fetch any JSON URL and show the value at a dot-path, with an optional unit suffix. |
| [macOS version](macos-version/) | `macos-version` | system | 5/5 | ~4 MB | 1 h | `laptop` | The macOS version and build from sw_vers, plus the Darwin kernel version. |
| [Memory pressure](memory-pressure/) | `memory-pressure` | system | 5/5 | ~3 MB | 1 min | `mem` | System-wide memory free percentage from memory_pressure, with wired, compressed and app memory from vm_stat. |
| [Moon phase](moon-phase/) | `moon-phase` | data | 5/5 | ~3 MB | 6 h | `moon` | Tonight's moon phase and illumination, and the dates of the next new and full moon, computed locally. |
| [Local addresses](network-interfaces/) | `network-interfaces` | network | 5/5 | ~3 MB | 1 min | `net` | The Mac's local IPv4/IPv6 addresses per active interface, plus the default gateway and its interface. |
| [Pi-hole blocked queries](pihole-stats/) | `pihole-stats` | security | 3/5 | ~3 MB | 5 min | `shield` | Queries blocked today on a Pi-hole, with the blocked share and whether blocking is on. |
| [Port check](port-check/) | `port-check` | network | 3/5 | ~5 MB | 1 min | `plug` | Whether host:port accepts a TCP connection, with the latency of the last check and the previous two. |
| [Public IP](public-ip/) | `public-ip` | network | 5/5 | ~6 MB | 5 min | `globe` | Your public IP address, and whether a VPN or tunnel interface is up. |
| [RSS unread](rss-unread/) | `rss-unread` | data | 3/5 | ~3 MB | 15 min | `news` | Items in an RSS 2.0 or Atom feed: the count in the menu bar, the latest titles and dates in the dropdown. |
| [System integrity](sip-status/) | `sip-status` | security | 5/5 | ~3 MB | 1 h | `lock` | System Integrity Protection and Gatekeeper state, read from csrutil and spctl without root. |
| [Stocks watch](stocks-watch/) | `stocks-watch` | data | 4/5 | ~6 MB | 5 min | `chart` | A watchlist of tickers with price and day change; the first ticker's move is the bar. Yahoo chart JSON, no key. |
| [Swap used](swap-used/) | `swap-used` | system | 5/5 | ~3 MB | 1 min | `gauge` | Swap file usage from sysctl, with cumulative swap-in and swap-out counters from vm_stat. |
| [Tailscale](tailscale-status/) | `tailscale-status` | network | 4/5 | ~5 MB | 1 min | `link` | Whether Tailscale is up, with online and offline peer counts and the tailnet name. |
| [Thermal](thermal/) | `thermal` | system | 5/5 | ~4 MB | 1 min | `temp` | Thermal pressure and CPU temperature from what macOS exposes without root, printing not reported when a sensor is absent. |
| [TLS expiry](tls-expiry/) | `tls-expiry` | security | 4/5 | ~8 MB | 6 h | `lock` | Days until the TLS certificate for one host expires, read from the live handshake. |
| [Uptime and load](uptime-load/) | `uptime-load` | system | 5/5 | ~4 MB | 15 s | `clock` | Uptime, load average and the busiest process by CPU, with an honest row when the sandbox blocks ps. |

Categories: ai 2, battery 2, data 7, developer 5, network 4, security 4, system 10.

## Writing a plugin

- Guide: [docs/WRITING-A-PLUGIN.md](docs/WRITING-A-PLUGIN.md) covers the manifest, the output format, the sandbox and the checks.
- Starter: [template/](template/) is a minimal plugin that lints clean. Copy it and rename the folder to your plugin's id.
- Check it: `scripts/plugin-lint.sh <plugin-folder>` must print `OK <id>`.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. The PR checklist covers lint, the README,
no emoji and a rebuilt `index.json`. Ideas and bugs have issue templates.

## Repository layout

- `<plugin>/`: one folder per plugin, with `plugin.json`, an executable entry point, and a `README.md`.
- `template/`: the starter plugin.
- `index.json`: the catalog the store reads, generated by `scripts/build-index.py`.
- `scripts/`: `plugin-lint.sh` (per-plugin verifier), `build-index.py` (rebuilds `index.json`, checks icons and metadata),
  `check-no-emoji.py` (no emoji in the repo), `icons.txt` (the valid icon names).
- `docs/`: the plugin guide.
- `.github/`: the CI workflow, PR template and issue templates.

## License

GNU General Public License v3.0. See [LICENSE](LICENSE).
