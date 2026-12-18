# Top Frame Plugins

> ## ⚠️ For the upcoming Top Frame 5.0 update
>
> **These plugins are for Top Frame 5.0, which is not released yet. They do not work with
> Top Frame 3.0.1 or any earlier version at the moment** — the plugin store, the `data`
> permission and the runner they rely on ship with 5.0. This repository is published early so
> the 33 plugins can be reviewed while 5.0 is being finished.

**33 plugins**, all bundled with Top Frame 5.0 and listed in its in-app **plugin store**
(Settings › Plugins). Every one of them is **verified**: each passes `scripts/plugin-lint.sh`
(the same script CI runs on every bundled plugin — manifest rules, entry syntax, a real run
under the app's sandbox, output rows the app can parse, and no secret-looking output) and each
carries the store metadata (quality 1–5, measured per-run RAM, category and icon).

- **They add 0 MB to Top Frame.** A plugin is a short-lived script that runs and exits; the
  RAM figure below is the peak of one measured run of that script, not memory the app keeps.
- **Compatible with each other and easy to remove.** Ids are unique, every plugin installs
  side by side with the rest, and Remove (in the store detail page or the manager) deletes the
  script, saved environment values and history in one click.
- **Not verified by Top Frame:** anything you write or copy in from outside this repository
  or the 5.0 store. Those are your own responsibility.

## Installing (once Top Frame 5.0 is out)

Open **Settings › Plugins**: the store lists every plugin here with search, categories, a
detail page (preview, facts and its README) and one-click **Install** / **Reinstall** /
**Remove**. A plugin stays switched off until you enable it.

From a terminal, with the 5.0 CLI:

```console
$ topframe plugin install plugins/thermal
$ topframe plugin enable thermal
```

## Checking a plugin yourself

```console
$ scripts/plugin-lint.sh plugins/thermal
```

## The plugins

| Plugin | id | Category | Quality | RAM per run | Refresh | What it does |
| --- | --- | --- | --- | --- | --- | --- |
| [Ask My Mac](ask-my-mac/) | `ask-my-mac` | ai | ★★★☆☆ 3/5 | ~3 MB | 15 min | Ask plain-language questions about your own recorded history (battery, DVR, disk), answered by a local model or your own API key. |
| [Battery health](battery-health/) | `battery-health` | battery | ★★★★★ 5/5 | ~3 MB | 60 s | Battery health percentage and cycle count from the IO Registry, with charge level in the dropdown. |
| [Battery plus](battery-plus/) | `battery-plus` | battery | ★★★★★ 5/5 | ~3 MB | 60 s | Charge, health, cycles, battery temperature and charger watts from the IO Registry, plus the overnight drain Top Frame recorded over time. |
| [Backup age](backup-age/) | `backup-age` | data | ★★★☆☆ 3/5 | ~3 MB | 1 h | How old the newest restic snapshot or rsync target is, with the repository string, never a password. |
| [Crypto price](crypto-price/) | `crypto-price` | data | ★★★★☆ 4/5 | ~6 MB | 5 min | BTC or ETH price with its 24-hour move in the bar, both coins and the reading time in the dropdown. CoinGecko, no key. |
| [Daylight](daylight/) | `daylight` | data | ★★★★☆ 4/5 | ~3 MB | 1 h | Sunrise, sunset and the daylight left today for one city, from Open-Meteo. The bar is the daylight remaining. |
| [Hacker News](hackernews/) | `hackernews` | data | ★★★★★ 5/5 | ~6 MB | 10 min | Top Hacker News story: its score in the menu bar, the top five with points and comments in the dropdown. |
| [Moon phase](moon-phase/) | `moon-phase` | data | ★★★★★ 5/5 | ~3 MB | 6 h | Tonight's moon phase and illumination, and the dates of the next new and full moon, computed locally. |
| [RSS unread](rss-unread/) | `rss-unread` | data | ★★★☆☆ 3/5 | ~3 MB | 15 min | Items in an RSS 2.0 or Atom feed: the count in the menu bar, the latest titles and dates in the dropdown. |
| [Stocks watch](stocks-watch/) | `stocks-watch` | data | ★★★★☆ 4/5 | ~6 MB | 5 min | A watchlist of tickers with price and day change; the first ticker's move is the bar. Yahoo chart JSON, no key. |
| [GitHub CI](github-ci/) | `github-ci` | developer | ★★★☆☆ 3/5 | ~3 MB | 5 min | The latest GitHub Actions run for one repository: status, conclusion and branch. |
| [GitHub notifications](github-notifications/) | `github-notifications` | developer | ★★★☆☆ 3/5 | ~3 MB | 5 min | Unread GitHub notification count for the token's account, read from the notifications API. |
| [JSON API value](json-api/) | `json-api` | developer | ★★★☆☆ 3/5 | ~3 MB | 2 min | Fetch any JSON URL and show the value at a dot-path, with an optional unit suffix. |
| [Outdated Homebrew formulae](brew-outdated/) | `brew-outdated` | developer | ★★★★☆ 4/5 | ~297 MB | 6 h | How many Homebrew formulae are behind, served from a 6-hour cache because brew is slow. |
| [Running containers](docker-ps/) | `docker-ps` | developer | ★★★☆☆ 3/5 | ~3 MB | 60 s | How many Docker containers are running, with up to three names. |
| [Local addresses](network-interfaces/) | `network-interfaces` | network | ★★★★★ 5/5 | ~3 MB | 60 s | The Mac's local IPv4/IPv6 addresses per active interface, plus the default gateway and its interface. |
| [Port check](port-check/) | `port-check` | network | ★★★☆☆ 3/5 | ~5 MB | 60 s | Whether host:port accepts a TCP connection, with the latency of the last check and the previous two. |
| [Public IP](public-ip/) | `public-ip` | network | ★★★★★ 5/5 | ~6 MB | 5 min | Your public IP address, and whether a VPN or tunnel interface is up. |
| [Tailscale](tailscale-status/) | `tailscale-status` | network | ★★★★☆ 4/5 | ~5 MB | 60 s | Whether Tailscale is up, with online and offline peer counts and the tailnet name. |
| [Firewall state](firewall-state/) | `firewall-state` | security | ★★★★★ 5/5 | ~3 MB | 5 min | macOS application firewall state: global on/off, stealth mode and block-all, read without root. |
| [Pi-hole blocked queries](pihole-stats/) | `pihole-stats` | security | ★★★☆☆ 3/5 | ~3 MB | 5 min | Queries blocked today on a Pi-hole, with the blocked share and whether blocking is on. |
| [System integrity](sip-status/) | `sip-status` | security | ★★★★★ 5/5 | ~3 MB | 1 h | System Integrity Protection and Gatekeeper state, read from csrutil and spctl without root. |
| [TLS expiry](tls-expiry/) | `tls-expiry` | security | ★★★★☆ 4/5 | ~8 MB | 6 h | Days until the TLS certificate for one host expires, read from the live handshake. |
| [Chip and cores](cpu-arch/) | `cpu-arch` | system | ★★★★★ 5/5 | ~3 MB | 1 h | The Mac's chip, architecture, CPU core split and installed memory, read from sysctl and uname. |
| [Disk free space](disk-free/) | `disk-free` | system | ★★★★★ 5/5 | ~8 MB | 60 s | Free space on the boot volume and disk SMART status, with a plain warning row below 10% free. |
| [Disk throughput](iostat-disk/) | `iostat-disk` | system | ★★★★★ 5/5 | ~3 MB | 30 s | Live read/write throughput for the boot disk, sampled over one second with iostat. |
| [Fan speed](fan-speed/) | `fan-speed` | system | ★★★★☆ 4/5 | ~3 MB | 60 s | Fan RPM when this Mac exposes it without root, and an honest row when it does not. |
| [GPU load](gpu-load/) | `gpu-load` | system | ★★★★★ 5/5 | ~4 MB | 30 s | GPU utilisation, core count and in-use memory from the IO Registry, no root and no network. |
| [Memory pressure](memory-pressure/) | `memory-pressure` | system | ★★★★★ 5/5 | ~3 MB | 60 s | System-wide memory free percentage from memory_pressure, with wired, compressed and app memory from vm_stat. |
| [Swap used](swap-used/) | `swap-used` | system | ★★★★★ 5/5 | ~3 MB | 60 s | Swap file usage from sysctl, with cumulative swap-in and swap-out counters from vm_stat. |
| [Thermal](thermal/) | `thermal` | system | ★★★★★ 5/5 | ~4 MB | 60 s | Thermal pressure and CPU temperature from what macOS exposes without root, printing not reported when a sensor is absent. |
| [Uptime and load](uptime-load/) | `uptime-load` | system | ★★★★★ 5/5 | ~4 MB | 15 s | Uptime, load average and the busiest process by CPU, with an honest row when the sandbox blocks ps. |
| [macOS version](macos-version/) | `macos-version` | system | ★★★★★ 5/5 | ~4 MB | 1 h | The macOS version and build from sw_vers, plus the Darwin kernel version. |

Categories: ai 1, battery 2, data 7, developer 5, network 4, security 4, system 10.

## Layout

Each folder is one plugin: `plugin.json` (the manifest), an executable entry point (a shell
or JS script) and a `README.md` describing what it shows, its permissions and its limits.
`scripts/plugin-lint.sh` is the verifier; `.github/workflows/lint.yml` runs it on every plugin
on each push.
