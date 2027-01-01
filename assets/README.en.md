> ⚠️ **Note:** This README is an AI translation and may not be updated in time. For the latest information, please switch to the [Chinese README](../README.md).
> <sub>该 README 为 AI 翻译，可能不及时更新，如需使用请切换到中文。</sub>

<div align="center">
  <img src="../assets/banner.svg" alt="All-Cloudflare-IPs — the complete official Cloudflare IPv4 / IPv6 ranges" width="100%">
</div>

<p align="center">
  <img src="../assets/badge-ipv4.svg" alt="IPv4: 15 ranges · 1,524,706 IPs">
  <img src="../assets/badge-ipv6.svg" alt="IPv6: 7 ranges · 1.11×10³⁰ addresses">
  <img src="../assets/badge-license.svg" alt="Code license: MITNC-1.1">
  <img src="../assets/badge-data.svg" alt="Data license: CC BY-SA 4.0">
  <img src="../assets/badge-docs.svg" alt="Docs license: CC BY 4.0">
  <img src="../assets/badge-deps.svg" alt="External dependencies: 0">
</p>

<p align="center">
  <b>Complete official Cloudflare IPv4 / IPv6 ranges</b> · offline lookup · multi-format packages · zero dependencies · includes a fun little checker page and a local API
</p>

<p align="center">
  🌐 <a href="../README.md">简体中文</a> · <b>English</b> · <a href="README.ja.md">日本語</a>
</p>

> Data snapshot: 2027-01-02　|　Includes IPv4 and IPv6　|　For learning and technical reference only; not an official Cloudflare project

## 🚀 Quick Start

1. **Just want the IPv4 address list?** → Open the raw TXT link directly: [CF IPv4 list.txt](https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt) (~21 MB; if that is too large, grab the xz / zip / 7z package in the same folder).
2. **Want to run a local API?** → See the [local API tutorial](#api-tutorial): `python3 api.py` starts it with a single command and checks whether an IP belongs to Cloudflare plus every locally derivable property.
3. **Want every single IPv6 address?** → Impossible. See [Why can't I get all IPv6 addresses?](#ipv6-why) (~1.11 × 10³⁰ addresses; the full list would be ~4.4 × 10³¹ bytes as text).
4. **Just want to check whether an IP is Cloudflare?** → Download `IP 段查询.html` and double-click it in a browser; enter an IPv4 / IPv6 address offline. Details in [Web checker](#web-check).
5. **Only want the IPv6 range list?** → Open [CF IPv6 ranges.txt](https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt) (7 CIDR lines, 967 B).
6. **Want to know which datacenter serves an IP?** → You cannot tell from the IP alone; see [Which datacenter is this IP in?](#colo-check) for the reason and how to check.
7. **Want to generate a batch of IPv6 sample addresses yourself?** → Run `python3 generate_ipv6.py --limit 1000000` (always use `--limit`; generating the full list is infeasible — see the [warning](#ipv6-why)).

## ✨ What is this?

This repository collects **official Cloudflare IPv4 / IPv6 range data**: **15 IPv4 CIDR ranges with 1,524,706 usable IPs**, and **7 IPv6 CIDR ranges (~1.11 × 10³⁰ addresses)**. Besides plain txt and xz / zip / 7z packages, it ships with a single-file offline web checker and an explanation that pokes fun at the sheer size of IPv6.

## 🎁 What's in the repository

| Path | Size | Description |
| --- | --- | --- |
| `IP 段查询.html` | ~17 KB | Single-file web tool: enter an IPv4 or IPv6 address to check whether it belongs to an official Cloudflare range. Fully local computation, nothing uploaded |
| `IP 段列表/IPv4/CF IPv4 段列表.txt` | 21 MB | Full plain-text IPv4 list (1,524,706 IPs; 1,524,736 lines including comments and blank lines) |
| `IP 段列表/IPv4/CF IPv4 段列表.txt.xz` | 373 KB | xz archive of the same IPv4 txt (extracts to `.txt`) |
| `IP 段列表/IPv4/CF IPv4 段列表.zip` | 2.9 MB | zip archive of the same IPv4 txt |
| `IP 段列表/IPv4/CF IPv4 段列表.7z` | 395 KB | 7z archive of the same IPv4 txt (best compression) |
| `IP 段列表/IPv6/CF IPv6 段列表.txt` | 967 B | IPv6 range list (7 CIDRs with count and start/end comments) |
| `IP 段列表/IPv6/CF IPv6 段列表.txt.xz` | 260 B | xz archive of the same IPv6 txt |
| `IP 段列表/IPv6/CF IPv6 段列表.zip` | 413 B | zip archive of the same IPv6 txt |
| `IP 段列表/IPv6/CF IPv6 段列表.7z` | 342 B | 7z archive of the same IPv6 txt |
| `generate_ipv6.py` | ~12 KB | Python script that expands IPv6 ranges address by address locally (astronomical size if run in full — read the warning below first) |
| `api.py` | ~21 KB | Local IP-check HTTP API (standard library only) returning Cloudflare membership, matched range, and every derivable property of an address |
| `assets/` | ~320 KB | Banner, badges, tech-stack illustration, preview screenshot and translated READMEs used by the docs |
| `LICENSE` | 9 KB | Full text of MITNC-1.1 (MIT + No Capture License) for code, incl. license-scope note |
| `LICENSE-DATA` | 21 KB | Full text of CC BY-SA 4.0 (plus a note that self-generated TXT files are your own) for data files under `IP 段列表/` |
| `LICENSE-DOCS` | 19 KB | Full text of CC BY 4.0 for README and documents/illustrations under `assets/` |

The four files for each IP version have identical content; download whichever format you need. **Do not extract different archives into the same directory** — same-named files will overwrite each other.

## 🖼️ Preview of the checker page

<p align="center">
  <img src="../assets/preview.png" alt="Screenshot of the IP range checker: 2606:4700::1 entered, showing “It is a Cloudflare IPv6 address” and the matched range" width="600">
</p>

Download `IP 段查询.html` and double-click to open it in a browser: enter any IPv4 / IPv6 address and it immediately tells you whether it belongs to Cloudflare, which range it hits, and its position inside that range. **Everything runs locally — no uploads, no network calls, no frontend libraries.**

## 🧪 Tech stack

<p align="center">
  <img src="../assets/tech-stack.svg" alt="Tech stack: HTML/CSS/JS, Python 3 standard library, xz/zip/7z, Markdown, Git and GitHub" width="100%">
</p>

- **Checker page**: plain HTML + CSS + vanilla JavaScript — no framework, no build step, no `node_modules`; one 17 KB file.
- **Generator script**: `generate_ipv6.py` uses only the Python 3 standard library (`ipaddress`, `argparse`, `shutil`, etc.).
- **Local API**: `api.py` uses only the standard library (`http.server` / `ThreadingHTTPServer`), no Flask / FastAPI; one command turns the repo into an IP lookup service.
- **Packaging**: the same txt is offered in xz, zip and 7z; the smallest is only 260 B (IPv6) / 373 KB (IPv4).
- **Docs**: Markdown + hand-written SVG illustrations, no external image host; renders completely offline.

## 📦 Data overview

| Item | Value |
| --- | --- |
| IPv4 ranges | 15 |
| Total IPv4 addresses in ranges | 1,524,736 |
| Usable IPv4 IP lines (excluding network & broadcast addresses of each range) | 1,524,706 |
| IPv6 ranges | 7 |
| Total IPv6 addresses | 1,109,194,275,199,700,726,309,615,304,704 (14 × 2⁹⁶ ≈ 1.11 × 10³⁰) |
| IPv4 list size | ~21 MB (plain text) |
| IPv6 list size | 967 B (plain text, CIDR form) |

### IPv4 (15 ranges, 1,524,706 usable IPs)

| CIDR | IP count | Range |
| --- | ---: | --- |
| `173.245.48.0/20` | 4,094 | 173.245.48.1 – 173.245.63.254 |
| `103.21.244.0/22` | 1,022 | 103.21.244.1 – 103.21.247.254 |
| `103.22.200.0/22` | 1,022 | 103.22.200.1 – 103.22.203.254 |
| `103.31.4.0/22` | 1,022 | 103.31.4.1 – 103.31.7.254 |
| `141.101.64.0/18` | 16,382 | 141.101.64.1 – 141.101.127.254 |
| `108.162.192.0/18` | 16,382 | 108.162.192.1 – 108.162.255.254 |
| `190.93.240.0/20` | 4,094 | 190.93.240.1 – 190.93.255.254 |
| `188.114.96.0/20` | 4,094 | 188.114.96.1 – 188.114.111.254 |
| `197.234.240.0/22` | 1,022 | 197.234.240.1 – 197.234.243.254 |
| `198.41.128.0/17` | 32,766 | 198.41.128.1 – 198.41.255.254 |
| `162.158.0.0/15` | 131,070 | 162.158.0.1 – 162.159.255.254 |
| `104.16.0.0/13` | 524,286 | 104.16.0.1 – 104.23.255.254 |
| `104.24.0.0/14` | 262,142 | 104.24.0.1 – 104.27.255.254 |
| `172.64.0.0/13` | 524,286 | 172.64.0.1 – 172.71.255.254 |
| `131.0.72.0/22` | 1,022 | 131.0.72.1 – 131.0.75.254 |

### IPv6 (7 ranges, 14 × 2⁹⁶ ≈ 1.11 × 10³⁰ addresses)

| CIDR | Addresses | Range |
| --- | ---: | --- |
| `2400:cb00::/32` | 2⁹⁶ | 2400:cb00:: – 2400:cb00:ffff:ffff:ffff:ffff:ffff:ffff |
| `2606:4700::/32` | 2⁹⁶ | 2606:4700:: – 2606:4700:ffff:ffff:ffff:ffff:ffff:ffff |
| `2803:f800::/32` | 2⁹⁶ | 2803:f800:: – 2803:f800:ffff:ffff:ffff:ffff:ffff:ffff |
| `2405:b500::/32` | 2⁹⁶ | 2405:b500:: – 2405:b500:ffff:ffff:ffff:ffff:ffff:ffff |
| `2405:8100::/32` | 2⁹⁶ | 2405:8100:: – 2405:8100:ffff:ffff:ffff:ffff:ffff:ffff |
| `2a06:98c0::/29` | 2⁹⁹ | 2a06:98c0:: – 2a06:98c7:ffff:ffff:ffff:ffff:ffff:ffff |
| `2c0f:f248::/32` | 2⁹⁶ | 2c0f:f248:: – 2c0f:f248:ffff:ffff:ffff:ffff:ffff:ffff |

<a name="colo-check"></a>

## 🏢 Which datacenter is this IP in? — You cannot tell from the IP

> **Bottom line: you cannot determine which datacenter an IP belongs to from the IP itself.** This repo's range list only tells you “this IP belongs to Cloudflare”; it cannot tell you which city or building it is in. The same Cloudflare IP may be served from completely different datacenters depending on network and time.

<p align="center">
  <img src="../assets/anycast.svg" alt="Anycast and BGP diagram: the same IP prefix is announced by many datacenters worldwide; a client request is routed by BGP to one of them" width="100%">
</p>

### Why can't it be determined? Anycast + BGP

- Cloudflare runs an **Anycast** network: the same IP prefix (e.g. `104.16.0.0/13`) is **announced via BGP simultaneously by a large number of edge datacenters worldwide**. An IP is not fixed to one machine or one datacenter — the same IP can be handled in many datacenters. More precisely, many machines announce the same set of IPs, rather than one machine “owning” many IPs.
- Which datacenter your request reaches is chosen by your ISP based on **BGP routing**: usually the network-closest / best path, affected by peering and interconnection, congestion, and Cloudflare's traffic engineering. It is **not necessarily the geographically nearest datacenter**, and traffic may cross provinces or even countries.
- Therefore there is no fixed “IP → datacenter” mapping: the same IP can be served by different datacenters for different users or at different times, and one datacenter serves many different Cloudflare IPs. So this repo cannot (and need not) label a datacenter for each IP.

### So how do I know which datacenter my request landed in?

What you can check is **which datacenter handled this particular request**, not a fixed owner of the IP:

1. Visit `/cdn-cgi/trace` under any Cloudflare-proxied domain:
   ```bash
   curl -s https://www.cloudflare.com/cdn-cgi/trace | grep colo
   # Example output: colo=LAX
   ```
   You can also use your own Cloudflare domain: `https://your-domain/cdn-cgi/trace`. The `colo=` field is a **three-letter datacenter code** using the IATA airport code.
2. Or read the `cf-ray` response header — the last three letters are the same datacenter code:
   ```bash
   curl -sI https://www.cloudflare.com | grep -i cf-ray
   # Example output: cf-ray: 8a1b2c3d4e5f6a7b-LAX
   ```
3. Search that three-letter code (IATA airport code table, Wikipedia, or any search engine) to find the city / region. Common examples:

   | colo code | Airport / region |
   | --- | --- |
   | `SJC` | San Jose, USA |
   | `LAX` | Los Angeles, USA |
   | `HKG` | Hong Kong, China |
   | `NRT` | Tokyo Narita, Japan |
   | `SIN` | Singapore |
   | `FRA` | Frankfurt, Germany |
   | `LHR` | London Heathrow, UK |

> Note: `colo` only represents the datacenter your traffic was routed to **this time**; it can change with network or time (even consecutive requests from the same user may land in different datacenters). Cloudflare does not allow pinning an ordinary site to a specific datacenter. Also, `ip=` in the trace response is your own egress IP, not the IP being queried. `api.py` has no datacenter field either, because it genuinely cannot be derived from the IP.

## 📄 Data format

### IPv4: address-by-address enumeration

The file is grouped by range. Each range starts with a `#` comment line giving the CIDR, IP count and start/end addresses, ranges are separated by blank lines, and every other line is one IPv4 address in ascending numeric order.

```text

# 173.245.48.0/20  (4094 IPs, 173.245.48.1 ~ 173.245.63.254)
173.245.48.1
173.245.48.2
173.245.48.3
...
173.245.63.254

# 103.21.244.0/22  (1022 IPs, 103.21.244.1 ~ 103.21.247.254)
103.21.244.1
...
```

Skip lines starting with `#` and blank lines to get the pure IPv4 list.

### IPv6: listed as CIDR ranges

A single IPv6 `/32` already contains 2⁹⁶ ≈ 7.9 × 10²⁸ addresses; **enumerating every address is impossible for both storage and use** (the space needed to write all IPv6 addresses far exceeds the number of atoms in the observable universe). So IPv6 keeps the same comment style as IPv4, but each data line is a CIDR range — 7 lines in total — ready for firewalls, routing, proxy configuration or programmatic matching.

```text

# 2400:cb00::/32  (79228162514264337593543950336 addresses = 2^96, 2400:cb00:: ~ 2400:cb00:ffff:ffff:ffff:ffff:ffff:ffff)
2400:cb00::/32

# 2606:4700::/32  (79228162514264337593543950336 addresses = 2^96, 2606:4700:: ~ 2606:4700:ffff:ffff:ffff:ffff:ffff:ffff)
2606:4700::/32
...
```

If you really need to **expand IPv6 addresses one by one** into a txt file locally, use `generate_ipv6.py` at the repo root — but please read the warning in section 5 “Generating a txt of all IPv6 addresses” first.

## 🚀 Usage

<a name="web-check"></a>

### 1. Web checker (easiest)

Download `IP 段查询.html` and open it in a browser (double-click; no server needed):

```bash
curl -L -o ip-check.html "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E6%9F%A5%E8%AF%A2.html"
# On Windows: start ip-check.html; on macOS: open ip-check.html
```

- Enter any IPv4 or IPv6 address (e.g. `104.16.132.229`, `2606:4700::1`), or click “Random example”: it shows whether it belongs to Cloudflare, the address family, matched range, range bounds and position inside the range.
- “Check my IPv4” fetches your public IPv4 via `https://4.ipw.cn`; “Check my IPv6” fetches your public IPv6 via `https://6.ipw.cn` (requires IPv6 on your local network; enter manually if it fails).
- The tool embeds all 15 IPv4 ranges and 7 IPv6 ranges; checks are fully local. All IPv4 and IPv6 ranges are listed at the bottom of the page.

<a name="api-tutorial"></a>

### 2. Local API service (Python, zero dependencies)

`api.py` is a ready-to-run HTTP API using only the Python 3 standard library (`http.server`) — no Flask / FastAPI or any other dependency. Once started, it tells you whether any IP belongs to Cloudflare and returns every piece of information that can be derived locally:

```bash
python3 api.py                             # listens on http://127.0.0.1:8000 by default
python3 api.py --host 0.0.0.0 --port 9000   # allow LAN access / change port
```

| Method & path | Description |
| --- | --- |
| `GET /` | API index and endpoint list |
| `GET /api/v1/health` | Health check and data statistics |
| `GET /api/v1/ranges` | All IPv4 / IPv6 ranges, totals, start/end addresses |
| `GET /api/v1/check?ip=<IP>` | Check a single IP (also supports `/api/v1/check/<IP>`) |
| `POST /api/v1/check` | JSON: `{"ip": "2606:4700::1"}` |
| `POST /api/v1/check-batch` | JSON: `{"ips": ["104.16.0.1", "8.8.8.8"]}`, up to 1000 per request |

```bash
# Check an IPv4 address
curl -s 'http://127.0.0.1:8000/api/v1/check?ip=104.16.132.229'

# Check an IPv6 address
curl -s 'http://127.0.0.1:8000/api/v1/check?ip=2606:4700::1'

# Batch check
curl -s -X POST 'http://127.0.0.1:8000/api/v1/check-batch' \
  -H 'Content-Type: application/json' \
  -d '{"ips": ["104.16.0.1", "8.8.8.8", "2606:4700::1"]}'
```

Returned JSON (excerpt; actual response has more fields; `summary` is in Chinese):

```json
{
  "ok": true,
  "query": "2606:4700::1",
  "normalized": "2606:4700::1",
  "version": 6,
  "family": "IPv6",
  "is_cloudflare": true,
  "cloudflare": {
    "family": "IPv6",
    "matched_cidr": "2606:4700::/32",
    "network_address": "2606:4700::",
    "last_address": "2606:4700:ffff:ffff:ffff:ffff:ffff:ffff",
    "prefix_length": 32,
    "total_addresses": "79228162514264337593543950336",
    "position_in_range": "2"
  },
  "special_ranges": [],
  "properties": {
    "is_private": false, "is_global": true, "is_loopback": false,
    "is_link_local": false, "is_multicast": false, "is_reserved": false,
    "is_unspecified": false, "is_site_local": false
  },
  "formats": {
    "compressed": "2606:4700::1",
    "exploded": "2606:4700:0000:0000:0000:0000:0000:0001",
    "integer": "50543257672059871404715951523469721601",
    "hex": "0x26064700000000000000000000000001",
    "reverse_pointer": "1.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.7.4.6.0.6.2.ip6.arpa",
    "cidr": "2606:4700::1/128"
  },
  "summary": "2606:4700::1 是 Cloudflare IPv6 地址，命中 2606:4700::/32，位于该网段第 2 个（共 79228162514264337593543950336 个地址）。"
}
```

Beyond “is it Cloudflare?”, the API tries to derive everything it can about the address:

- **Membership & position**: Cloudflare membership (IPv4 / IPv6), matched CIDR, range start/end, prefix length, total addresses, offset and position in the range, percentage;
- **Formats**: compressed / exploded forms, decimal integer, hex, reverse pointer (`in-addr.arpa` / `ip6.arpa`), `/32` or `/128` form;
- **Standard flags**: private, global, loopback, link-local, multicast, reserved, unspecified, site-local, etc.;
- **Special ranges**: RFC 1918 private, CGNAT, loopback, link-local, documentation (TEST-NET-1/2/3, `2001:db8::/32`), benchmarking, 6to4, Teredo, NAT64, ULA, multicast and more — multiple matches may be returned;
- **Embedded IPv4 in IPv6**: `IPv4-mapped`, `6to4` and `Teredo` addresses have their embedded IPv4 extracted, plus a check of whether that IPv4 belongs to Cloudflare;
- **Error handling**: invalid IPs, empty parameters, CIDR ranges, `%zone` addresses, malformed JSON and oversized bodies return clear error codes and Chinese messages; all responses include CORS headers for direct browser use.

> Tip: the API listens on `127.0.0.1` only (local machine) by default; add `--host 0.0.0.0` explicitly to expose it to other LAN devices.

### 3. Download lists from the command line

Paths contain Chinese characters and spaces, so they are URL-encoded below; copy and run directly:

```bash
# IPv4 plain text (~21 MB, best for programs)
curl -L -o cf-ips.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

# IPv4 compressed (pick one, much smaller)
curl -L -o cf-ips.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt.xz"
curl -L -o cf-ips.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.zip"
curl -L -o cf-ips.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.7z"

# IPv6 range list (plain text)
curl -L -o cf-ipv6.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

# IPv6 compressed (pick one)
curl -L -o cf-ipv6.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt.xz"
curl -L -o cf-ipv6.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.zip"
curl -L -o cf-ipv6.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.7z"
```

You can also use `wget`, or open the file on GitHub and click **Download raw file** (large IPv4 files cannot be previewed in the browser, which is normal).

### 4. Extraction

```bash
xz -d cf-ips.txt.xz        # yields cf-ips.txt
unzip cf-ips.zip           # yields "CF IPv4 段列表.txt"
7z x cf-ips.7z             # yields "CF IPv4 段列表.txt" (requires p7zip-full / 7-Zip)
```

IPv6 archives work the same way and extract to `CF IPv6 段列表.txt`. Under `IP 段列表/`, files are grouped into `IPv4/` and `IPv6/` subfolders; the four formats of the same file have identical content.

### 5. ⚠️ Generating a txt of “all IPv6 addresses” (use with extreme care)

`generate_ipv6.py` at the repo root (Python 3 standard library only) expands IPv6 ranges **address by address** into a plain-text file. Default output is `CF IPv6 段上所有的 ip.txt`, one IPv6 address per line (8 hextets, lowercase, leading zeros omitted, no `::` compression — parseable by `ipaddress` and other tools).

> **⚠️ Important warning: fully generating every IPv6 address is physically impossible**
>
> Cloudflare's 7 IPv6 ranges total **1,109,194,275,199,700,726,309,615,304,704 ≈ 1.11 × 10³⁰** addresses:
>
> - At up to 40 bytes per line, the complete file would be ~**4.4 × 10³¹ bytes** (~4.4 × 10¹⁹ TB), far beyond all existing storage on Earth;
> - Even at 1,000,000 lines per second, it would take ~**3.5 × 10¹⁶ years** (~2.5 million times the age of the universe);
> - A real run will only fill your disk or get interrupted — **it will never “finish”**.
>
> Built-in guards: it checks free disk space first and aborts without creating a file if the estimate exceeds it; full mode requires explicit `--force` and manually typing `YES` interactively. **Do not attempt a full run on a primary disk or production machine.**

For daily use, generate only a subset with `--limit` or `--cidr` (fast, bounded size):

```bash
# First 1,000,000 IPv6 addresses (~25 MB, takes a few seconds)
python3 generate_ipv6.py --limit 1000000

# First 100,000 addresses of 2606:4700::/32 into a custom file
python3 generate_ipv6.py --cidr 2606:4700::/32 --limit 100000 -o 2606-sample.txt

# Show all options
python3 generate_ipv6.py --help
```

| Option | Description |
| --- | --- |
| `-o, --output PATH` | Output file path; default `CF IPv6 段上所有的 ip.txt` |
| `--limit N` | Generate at most the first N addresses (**strongly recommended**; omitting it means “all”, which is practically impossible) |
| `--cidr CIDR` | Generate only one built-in Cloudflare IPv6 range; may be repeated |
| `--yes` | Skip the interactive confirmation (for scripts/automation) |
| `--force` | Bypass the disk-space guard and keep writing (at your own risk; may fill the disk) |

- By default it asks you to type `YES` in the terminal (including `--limit` mode); use `--yes` for scripts/automation.
- Writes are streamed with little memory; press `Ctrl+C` anytime — written data is kept, and the terminal reports line count, file size and path.
- Default output name is `CF IPv6 段上所有的 ip.txt` (an expanded full IPv6 file, distinct from the CIDR-style `CF IPv6 段列表.txt` in the repo). The repo **does not** contain this full file (too large and impossible to finish); only local generation can produce it.
- The repo-provided `CF IPv6 段列表.txt` remains a 7-line CIDR list; prefer it for range matching, firewall allow-lists and ownership checks — no need to generate an address-by-address file.

### 6. Common recipes

```bash
# IPv4: strip comments and blank lines to get 1,524,706 pure IP lines
grep -v '^#' cf-ips.txt | grep -v '^$' > cf-ips-clean.txt

# IPv4: pick a random IP
grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1

# IPv4: first 100 IPs
grep -v '^#' cf-ips.txt | grep -v '^$' | head -n 100

# Check whether an IPv4 address is in the list (exact line match)
grep -qxF '104.16.132.229' cf-ips.txt && echo "Cloudflare IP" || echo "Not in list"

# IPv6: print all CIDRs (7 lines)
grep -v '^#' cf-ipv6.txt | grep -v '^$'

# Check whether an IPv6 address belongs to Cloudflare (match line by line; no expansion needed)
IP6='2606:4700::1'
grep -v '^#' cf-ipv6.txt | grep -v '^$' | while read -r net; do
  python3 -c "import ipaddress,sys; sys.exit(0 if ipaddress.ip_address('$IP6') in ipaddress.ip_network('$net') else 1)" && echo "matched $net"
done
```

### 7. Python example: download, sample, validate (IPv4 / IPv6)

```python
import ipaddress
import random
import urllib.request

BASE = "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/"
URL_V4 = BASE + "IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"
URL_V6 = BASE + "IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

def load_lines(url):
    text = urllib.request.urlopen(url, timeout=60).read().decode("utf-8")
    return [line.strip() for line in text.splitlines()
            if line.strip() and not line.startswith("#")]

# IPv4: per-address list, great for random sampling
ips = load_lines(URL_V4)
print(f"IPv4 total {len(ips)} IPs, sample: {random.sample(ips, 5)}")

# IPv6: CIDR list, 7 ranges
cidrs6 = load_lines(URL_V6)
nets6 = [ipaddress.ip_network(c) for c in cidrs6]
print(f"IPv6 total {len(nets6)} ranges: {cidrs6}")

# Check Cloudflare membership (validate IPv4 against CIDRs; faster than scanning 1.5M lines)
CIDRS4 = [
    "173.245.48.0/20", "103.21.244.0/22", "103.22.200.0/22", "103.31.4.0/22",
    "141.101.64.0/18", "108.162.192.0/18", "190.93.240.0/20", "188.114.96.0/20",
    "197.234.240.0/22", "198.41.128.0/17", "162.158.0.0/15", "104.16.0.0/13",
    "104.24.0.0/14", "172.64.0.0/13", "131.0.72.0/22",
]
nets4 = [ipaddress.ip_network(c) for c in CIDRS4]

def is_cloudflare(addr):
    ip = ipaddress.ip_address(addr)
    nets = nets4 if ip.version == 4 else nets6
    return any(ip in n for n in nets)

for addr in ("104.16.132.229", "2606:4700::1", "2400:cb00:1::1"):
    print(addr, "->", is_cloudflare(addr))
```

### 8. Test connectivity to an IP

Pick an IP and use `curl --resolve` so a hostname connects through that IP, checking whether a TLS handshake succeeds (results depend on region, ISP and the IP's current state):

```bash
# IPv4
IP=$(grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1)
curl -sI --max-time 5 --resolve cloudflare.com:443:$IP https://cloudflare.com | head -n 1

# IPv6: pick a random address inside 2606:4700::/32
IP6=$(python3 -c "import ipaddress,random; n=ipaddress.ip_network('2606:4700::/32'); print(ipaddress.ip_address(n.network_address + random.randrange(1, 1<<32)))")
curl -6 -sI --max-time 5 --resolve cloudflare.com:443:[$IP6] https://cloudflare.com | head -n 1
```

## 🎉 Fun facts

- Fun fact 1: `IP 段查询.html` is only 17 KB, yet packs dual-stack IPv4 / IPv6 CIDR matching and 128-bit BigInt math with zero third-party libraries.
- Fun fact 2: `api.py` is also a single file using only the standard library — `python3 api.py` turns the repo into a local IP lookup service.
- Fun fact 3: IPv6 has enough addresses to give each of the world's 8 billion people about **1.39 × 10²⁰** addresses.
- Fun fact 4: `generate_ipv6.py --limit 1000000` finishes in seconds, while a “full” run takes 2.5 million universe-ages — don't try it.

<a name="ipv6-why"></a>

## 🔬 Why can't I get all IPv6 addresses? — How big IPv6 really is

<p align="center">
  <img src="../assets/ipv6-scale.svg" alt="IPv6 scale comparison: IPv4 ~4.3 billion addresses; Cloudflare IPv6 ~1.11×10^30; as txt ~4.4×10^31 bytes" width="100%">
</p>

Cloudflare's IPv6 space contains **1,109,194,275,199,700,726,309,615,304,704** addresses. Even at 1,000,000 lines per second, writing one address per line would take ~**3.5 × 10¹⁶ years**, about 2.5 million times the age of the universe. That is why IPv6 is provided as CIDR ranges and why `generate_ipv6.py` refuses to run unbounded by default — it is not lazy, it is physically impossible.

## ⚠️ Notes

- Data comes from Cloudflare's official IPv4 / IPv6 lists (<https://www.cloudflare.com/ips/>); for learning and technical reference only, **not an official project**. Cloudflare may change ranges at any time; verify against official sources for long-term use.
- The IPv4 list enumerates all host addresses of each range (`.1` – `.254` per range), with **no latency, packet-loss or availability filtering**; not every address is guaranteed to work as a service endpoint — test it yourself.
- IPv6 ranges are astronomically large (~1.11 × 10³⁰ addresses in total), so they **cannot be listed address by address**; the repo provides IPv6 as CIDR ranges. Match by range in practice, and note that not every IPv6 address in a range is a usable service endpoint either. For address samples, run `generate_ipv6.py` with `--limit` / `--cidr` to generate only a subset (a full run is infeasible; see the warning in section 5).
- Bulk scanning or high-frequency requests may trigger Cloudflare rate limits and burden local networks; control your rate and use legally.
- This repository is a data snapshot of 2027-01-02; when the official lists change, regenerate from the CIDR table above.

## 📜 Licenses

This project uses different licenses for different kinds of content:

| Content | Scope | License |
| --- | --- | --- |
| Code | Program source written by the author: `api.py`, `generate_ipv6.py`, `IP 段查询.html` | **MITNC-1.1** (MIT + No Capture License) · [LICENSE](../LICENSE) |
| Data | All IP range TXT files and `.txt.xz` / `.zip` / `.7z` archives under `IP 段列表/` | **CC BY-SA 4.0** (Attribution-ShareAlike 4.0 International) · [LICENSE-DATA](../LICENSE-DATA) |
| Docs & illustrations | `README.md`, and the original illustrations, badges, preview images and translated docs under `assets/` | **CC BY 4.0** (Attribution 4.0 International) · [LICENSE-DOCS](../LICENSE-DOCS) |

### Code: MITNC-1.1

<p>
  <img src="../assets/badge-license.svg" alt="Code license: MITNC-1.1">
</p>

This project is licensed under **MITNC-1.1 (MIT + No Capture License, SPDX: `LicenseRef-MITNC-1.1`)**; see [LICENSE](../LICENSE) for the full text:

- Built on the MIT license, granting ordinary users the rights to use, copy, modify, merge, publish, distribute, sublicense and sell the work free of charge;
- **No Capture exclusion (behavior-based; names no company):** an entity is an Excluded Party if its Controlled Group trains, post-trains or commissions training of a general-purpose or foundation AI model on publicly available third-party works, and for that model, its family or successors either:
  - **Asymmetric Research Restriction**: offers a public model that blocks or materially degrades lawful scientific, software, defensive-security or AI/ML research (including pretraining, architecture, tokenizer, optimizer or scaling) by policy, classifier or capability cap, while keeping an internal or privileged model free of that restriction; or
  - **Asymmetric VIP Gating**: offers or deploys a general-purpose frontier model or capability tier only to an invitation-only, discretionarily vetted, government-selected or exclusive partner group, while withholding substantially equivalent capabilities from the public on practically obtainable, non-discriminatory published terms;
- Exclusion applies only to the triggering conduct of those entities and to cloud distributors, marketplaces or hosting intermediaries while hosting, fine-tuning, evaluating, operating or commercially distributing a triggering model/service, or supplying its training/evaluation data (never unrelated products, open-source teams or non-Excluded customer workloads). Safe harbors include publicly releasing unrestricted weights, narrow safeguards, legal/sanctions/export controls, one non-commercial pre-release/red-team window of up to 90 days, strictly internal models, academic peer-review checkpoints up to 180 days before publication, and single-client vertical models. Prospective rights resume automatically after 30 consecutive days of publicly verifiable cure;
- Redistributed, sublicensed or derivative Covered Artifacts (including datasets, synthetic corpora, benchmarks and fine-tuned weights) must retain the copyright notice, the full license (Sections 1 and 2), the SPDX identifier and attribution/rights-management information, and remain subject to Section 2; breaching Section 1 or 2 terminates the breaching party's license.

### Data: CC BY-SA 4.0

<p>
  <img src="../assets/badge-data.svg" alt="Data license: CC BY-SA 4.0">
</p>

All IP range TXT files and their `.txt.xz` / `.zip` / `.7z` archives under `IP 段列表/` are licensed under **CC BY-SA 4.0**: the copyright remains with the author, and you may freely use, copy, modify and redistribute them (including commercially) as long as you give appropriate credit (the repository or author), link to the license, and indicate whether changes were made; if you distribute modified derivative data, it must remain under the same CC BY-SA 4.0 license. The data is compiled from Cloudflare's publicly published IP ranges; please comply with Cloudflare's applicable terms when using it.

> **Do not want to comply with CC BY-SA 4.0?** You can run the Python code in this repository yourself (e.g. `python3 generate_ipv6.py --limit ...`, or expand the CIDR constants in `api.py` with your own script) to regenerate a TXT file locally — **the TXT file you generate yourself belongs to you, requires no authorization, and is not subject to CC BY-SA 4.0**. However, the code itself (`api.py`, `generate_ipv6.py`, `IP 段查询.html`, etc.) remains licensed under MITNC-1.1; comply with MITNC-1.1 when using the code.

### Docs & illustrations: CC BY 4.0

<p>
  <img src="../assets/badge-docs.svg" alt="Docs license: CC BY 4.0">
</p>

`README.md` (including `assets/README.en.md` and `assets/README.ja.md`) and the original illustrations, badges, preview images and other documents under `assets/` are licensed under **CC BY 4.0**: you may copy, modify, distribute and use them commercially, provided you keep attribution (the repository name or link) and indicate whether changes were made.

> MITNC-1.1 is a source-available custom license, not an OSI-approved open-source license. Commits previously released under MIT (before `f8025fc`) remain under the MIT terms of that time; snapshots released under MITNC-1.0 remain under MITNC-1.0; MITNC-1.1 applies from this commit onward.

## ⭐ Finally

If this repo saved you time, just hit **Star** — don't worry, a Star does not consume IPv6 address space.

<p align="center"><sub>Made with ⚡, SVG, and a healthy respect for 2¹²⁸.</sub></p>
