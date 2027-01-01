<div align="center">
  <img src="assets/banner.svg" alt="All-Cloudflare-IPs —— Cloudflare 官方 IPv4 / IPv6 网段全集" width="100%">
</div>

<p align="center">
  <img src="assets/badge-ipv4.svg" alt="IPv4：15 段 · 1,524,706 个 IP">
  <img src="assets/badge-ipv6.svg" alt="IPv6：7 段 · 1.11×10³⁰ 个地址">
  <img src="assets/badge-license.svg" alt="代码许可：MITNC-1.1">
  <img src="assets/badge-data.svg" alt="数据许可：CC BY-SA 4.0">
  <img src="assets/badge-docs.svg" alt="文档许可：CC BY 4.0">
  <img src="assets/badge-deps.svg" alt="外部依赖：0">
</p>

<p align="center">
  <b>Cloudflare 官方 IPv4 / IPv6 网段全集</b> · 离线可查 · 多格式打包 · 零依赖 · 自带一个有点好玩的检测页和本地 API
</p>

> 数据快照时间：2027-01-02　|　包含 IPv4 与 IPv6　|　仅供学习与技术参考，非 Cloudflare 官方项目

<p align="center">
  🌐 <b>简体中文</b> · <a href="assets/README.en.md">English</a> · <a href="assets/README.ja.md">日本語</a>
</p>

## 🚀 快速开始

1. **只想要 IPv4 地址列表** → 直接打开 TXT 直链：[CF IPv4 段列表.txt](https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt)（约 21 MB；嫌大可以下同目录下的 xz / zip / 7z 压缩版）。
2. **想做一个本地 API** → 看 [本地 API 教程](#api-tutorial)：`python3 api.py` 一条命令启动，可查询 IP 是否属于 Cloudflare 及其全部可推导属性。
3. **想获取所有 IPv6 地址** → 那不可能，见 [为什么不能获取所有 IPv6？](#ipv6-why)（约 1.11 × 10³⁰ 个地址，完整写成 txt 约 4.4 × 10³¹ 字节）。
4. **只想判断一个 IP 是不是 Cloudflare** → 下载 `IP 段查询.html` 用浏览器双击打开，离线输入 IPv4 / IPv6 即可查询，详见 [网页检测工具](#web-check)。
5. **只想要 IPv6 网段列表** → 直接打开 [CF IPv6 段列表.txt](https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt)（7 行 CIDR，967 B）。
6. **想知道某个 IP 在哪个机房** → 光看 IP 判断不了，原因与查询方法见 [IP 是哪个机房的？](#colo-check)。
7. **想自己生成一批 IPv6 地址样本** → 运行 `python3 generate_ipv6.py --limit 1000000`（务必带 `--limit`，完整生成不可行，见 [警告](#ipv6-why)）。

## ✨ 这是什么

本仓库收录了 **Cloudflare 官方 IPv4 / IPv6 网段**数据：IPv4 共 **15 个 CIDR 网段、1,524,706 个可用 IP**，IPv6 共 **7 个 CIDR 网段（约 1.11 × 10³⁰ 个地址）**。除了 txt 与 xz / zip / 7z 压缩包，还附赠一个单文件网页检测工具和一段专门和 IPv6 体积开玩笑的说明。

## 🎁 仓库里有什么

| 路径 | 大小 | 说明 |
| --- | --- | --- |
| `IP 段查询.html` | 约 17 KB | 单文件网页工具，输入 IPv4 或 IPv6 即可判断是否属于 Cloudflare 官方网段，纯本地计算、不联网上传 |
| `IP 段列表/IPv4/CF IPv4 段列表.txt` | 21 MB | IPv4 纯文本完整列表（1,524,706 条 IP，含注释与空行共 1,524,736 行） |
| `IP 段列表/IPv4/CF IPv4 段列表.txt.xz` | 373 KB | 同一份 IPv4 txt 的 xz 压缩包（解压后得到 `.txt`） |
| `IP 段列表/IPv4/CF IPv4 段列表.zip` | 2.9 MB | 同一份 IPv4 txt 的 zip 压缩包 |
| `IP 段列表/IPv4/CF IPv4 段列表.7z` | 395 KB | 同一份 IPv4 txt 的 7z 压缩包（压缩率最高） |
| `IP 段列表/IPv6/CF IPv6 段列表.txt` | 967 B | IPv6 网段列表（7 个 CIDR，含数量与起止范围注释） |
| `IP 段列表/IPv6/CF IPv6 段列表.txt.xz` | 260 B | 同一份 IPv6 txt 的 xz 压缩包 |
| `IP 段列表/IPv6/CF IPv6 段列表.zip` | 413 B | 同一份 IPv6 txt 的 zip 压缩包 |
| `IP 段列表/IPv6/CF IPv6 段列表.7z` | 342 B | 同一份 IPv6 txt 的 7z 压缩包 |
| `generate_ipv6.py` | 约 12 KB | 本地逐地址生成 IPv6 列表的 Python 脚本（完整生成体量天文级，务必先看下文警告） |
| `api.py` | 约 21 KB | 本地 IP 判断 HTTP API（仅用标准库），返回是否 Cloudflare、归属网段及地址的全部可推导属性 |
| `assets/` | 约 400 KB | README 使用的横幅、徽章、技术栈插图、检测页预览图，以及英文 / 日文翻译 README |
| `assets/README.en.md` | 约 30 KB | English README（AI 翻译，可能滞后于中文版） |
| `assets/README.ja.md` | 约 36 KB | 日本語 README（AI 翻訳、中国語版より遅れる場合あり） |
| `LICENSE` | 9 KB | MITNC-1.1（MIT + No Capture License）许可证全文，适用于代码（含许可范围说明） |
| `LICENSE-DATA` | 21 KB | CC BY-SA 4.0 全文（附“自行生成 TXT 归自己所有”提示），适用于 `IP 段列表/` 下的数据文件 |
| `LICENSE-DOCS` | 19 KB | CC BY 4.0 全文，适用于 README 与 `assets/` 下的文档和插图 |

同一 IP 版本的四个文件内容完全一致，按需选择一种下载即可；**不要重复解压到同一目录**，会互相覆盖同名文件。

## 🖼️ 先看一眼检测页

<p align="center">
  <img src="assets/preview.png" alt="IP 段查询页面的界面截图：输入 2606:4700::1，显示「是 Cloudflare IPv6」及命中网段" width="600">
</p>

下载 `IP 段查询.html` 后用浏览器双击打开即可使用：输入任意 IPv4 / IPv6，立刻告诉你是否属于 Cloudflare、命中哪个网段、在网段里的第几个位置。**检测完全在本地完成，不上传、不联网、不依赖任何前端库。**

## 🧪 技术栈

<p align="center">
  <img src="assets/tech-stack.svg" alt="技术栈：HTML/CSS/JS、Python 3 标准库、xz/zip/7z、Markdown、Git 与 GitHub" width="100%">
</p>

- **检测页**：纯 HTML + CSS + 原生 JavaScript，无框架、无构建步骤、无 `node_modules`，一个文件 17 KB。
- **生成脚本**：`generate_ipv6.py` 只用 Python 3 标准库（`ipaddress`、`argparse`、`shutil` 等）。
- **本地 API**：`api.py` 只用标准库（`http.server` / `ThreadingHTTPServer`），无需 Flask / FastAPI，一条命令把仓库变成 IP 查询服务。
- **数据打包**：同一份 txt 同时提供 xz、zip、7z 三种格式，最小仅 260 B（IPv6） / 373 KB（IPv4）。
- **文档**：Markdown + 手写 SVG 插图，不依赖外部图床，离线也能完整显示。

## 📦 数据一览

| 项目 | 数值 |
| --- | --- |
| IPv4 网段数量 | 15 个 |
| IPv4 网段地址总数 | 1,524,736 个 |
| IPv4 可用 IP 行数（排除各段网络地址与广播地址） | 1,524,706 条 |
| IPv6 网段数量 | 7 个 |
| IPv6 地址总数 | 1,109,194,275,199,700,726,309,615,304,704 个（14 × 2⁹⁶ ≈ 1.11 × 10³⁰） |
| IPv4 列表体积 | 约 21 MB（纯文本） |
| IPv6 列表体积 | 967 B（纯文本，按 CIDR 列出） |

### IPv4（15 段，共 1,524,706 个可用 IP）

| CIDR | IP 数量 | 范围 |
| --- | ---: | --- |
| `173.245.48.0/20` | 4,094 | 173.245.48.1 ～ 173.245.63.254 |
| `103.21.244.0/22` | 1,022 | 103.21.244.1 ～ 103.21.247.254 |
| `103.22.200.0/22` | 1,022 | 103.22.200.1 ～ 103.22.203.254 |
| `103.31.4.0/22` | 1,022 | 103.31.4.1 ～ 103.31.7.254 |
| `141.101.64.0/18` | 16,382 | 141.101.64.1 ～ 141.101.127.254 |
| `108.162.192.0/18` | 16,382 | 108.162.192.1 ～ 108.162.255.254 |
| `190.93.240.0/20` | 4,094 | 190.93.240.1 ～ 190.93.255.254 |
| `188.114.96.0/20` | 4,094 | 188.114.96.1 ～ 188.114.111.254 |
| `197.234.240.0/22` | 1,022 | 197.234.240.1 ～ 197.234.243.254 |
| `198.41.128.0/17` | 32,766 | 198.41.128.1 ～ 198.41.255.254 |
| `162.158.0.0/15` | 131,070 | 162.158.0.1 ～ 162.159.255.254 |
| `104.16.0.0/13` | 524,286 | 104.16.0.1 ～ 104.23.255.254 |
| `104.24.0.0/14` | 262,142 | 104.24.0.1 ～ 104.27.255.254 |
| `172.64.0.0/13` | 524,286 | 172.64.0.1 ～ 172.71.255.254 |
| `131.0.72.0/22` | 1,022 | 131.0.72.1 ～ 131.0.75.254 |

### IPv6（7 段，共 14 × 2⁹⁶ ≈ 1.11 × 10³⁰ 个地址）

| CIDR | 地址数量 | 范围 |
| --- | ---: | --- |
| `2400:cb00::/32` | 2⁹⁶ | 2400:cb00:: ～ 2400:cb00:ffff:ffff:ffff:ffff:ffff:ffff |
| `2606:4700::/32` | 2⁹⁶ | 2606:4700:: ～ 2606:4700:ffff:ffff:ffff:ffff:ffff:ffff |
| `2803:f800::/32` | 2⁹⁶ | 2803:f800:: ～ 2803:f800:ffff:ffff:ffff:ffff:ffff:ffff |
| `2405:b500::/32` | 2⁹⁶ | 2405:b500:: ～ 2405:b500:ffff:ffff:ffff:ffff:ffff:ffff |
| `2405:8100::/32` | 2⁹⁶ | 2405:8100:: ～ 2405:8100:ffff:ffff:ffff:ffff:ffff:ffff |
| `2a06:98c0::/29` | 2⁹⁹ | 2a06:98c0:: ～ 2a06:98c7:ffff:ffff:ffff:ffff:ffff:ffff |
| `2c0f:f248::/32` | 2⁹⁶ | 2c0f:f248:: ～ 2c0f:f248:ffff:ffff:ffff:ffff:ffff:ffff |

<a name="colo-check"></a>

## 🏢 IP 是哪个机房的？——光看 IP 判断不了

> **结论先说：无法根据一个 IP 判断它属于哪个机房 / 数据中心。** 本仓库的网段列表只能告诉你「这个 IP 属于 Cloudflare」，不能告诉你它在哪个城市、哪栋楼。同一个 Cloudflare IP，从不同网络、不同时间去访问，落到的机房可能完全不同。

<p align="center">
  <img src="assets/anycast.svg" alt="Anycast 与 BGP 示意图：同一个 IP 前缀在全球多个机房同时宣告，客户端请求被 BGP 路由到其中一个机房" width="100%">
</p>

### 为什么无法判断？Anycast + BGP

- Cloudflare 使用 **Anycast（任播）** 网络：同一个 IP 前缀（例如 `104.16.0.0/13`）会被全球大量边缘机房**同时用 BGP 宣告**。并不是「一个 IP 固定放在某一台机器 / 某个机房」，而是「同一个 IP 在很多机房都能被接住」；更准确地说，是很多机器同时宣告同一批 IP，而不是一台机器「拥有」很多 IP。
- 你的请求具体去哪个机房，由你的运营商（ISP）依据 **BGP 路由** 选择：通常选网络层面最近 / 最优的节点，受运营商互联与对等关系、网络拥塞、Cloudflare 流量工程等因素影响，**不一定是地理上最近的机房**，也可能跨省甚至跨国。
- 因此「IP → 机房」并不存在固定的对应关系：同一个 IP 对不同用户、在不同时间可能由不同机房处理；同一个机房也会同时服务大量不同的 Cloudflare IP。所以本仓库无法（也没有必要）为每个 IP 标注机房。

### 那怎么知道自己这次落到了哪个机房？

能查的是「**你这次请求**被哪个机房处理」，而不是这个 IP 的固定归属：

1. 访问任意由 Cloudflare 代理的域名下的 `/cdn-cgi/trace`：
   ```bash
   curl -s https://www.cloudflare.com/cdn-cgi/trace | grep colo
   # 输出示例：colo=LAX
   ```
   也可以换成你自己的 Cloudflare 域名：`https://你的域名/cdn-cgi/trace`。返回的 `colo=` 后面就是**三字机房代码**，使用的是 IATA 机场三字码。
2. 或者直接看响应头里的 `cf-ray`，末尾三字同样是机房代码：
   ```bash
   curl -sI https://www.cloudflare.com | grep -i cf-ray
   # 输出示例：cf-ray: 8a1b2c3d4e5f6a7b-LAX
   ```
3. 拿这三字码去搜索（IATA 机场代码表、维基百科或搜索引擎均可），就能知道对应的城市 / 地区。常见示例：

   | colo 代码 | 对应机场 / 地区 |
   | --- | --- |
   | `SJC` | 美国圣何塞（San Jose） |
   | `LAX` | 美国洛杉矶（Los Angeles） |
   | `HKG` | 中国香港（Hong Kong） |
   | `NRT` | 日本东京成田（Narita） |
   | `SIN` | 新加坡（Singapore） |
   | `FRA` | 德国法兰克福（Frankfurt） |
   | `LHR` | 英国伦敦希思罗（London Heathrow） |

> 提醒：`colo` 只代表**这一次**从你的网络出去被路由到的机房，换网络、换时间段都可能变化（同一用户连续请求也可能落到不同机房）；Cloudflare 不支持为普通站点指定或固定某个机房。另外 `trace` 返回的 `ip=` 是你自己的出口 IP，不是被查询的目标 IP。`api.py` 也不提供机房字段，因为从 IP 本身确实算不出来。

## 📄 数据格式

### IPv4：逐地址枚举

文件按网段分组，每个网段前有一行 `#` 注释写明 CIDR、IP 数量与起止范围，段与段之间以空行分隔，其余每行一个 IPv4 地址（已按数值升序排列）。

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

解析时跳过以 `#` 开头的行和空行即可得到纯 IPv4 列表。

### IPv6：按 CIDR 网段列出

IPv6 单个 `/32` 网段就包含 2⁹⁶ ≈ 7.9 × 10²⁸ 个地址，**全量逐地址枚举在存储和使用上都不可能**（写满所有 IPv6 地址需要的空间远超宇宙原子总数），因此 IPv6 列表与 IPv4 采用相同的注释风格，但每行数据是一个 CIDR 网段，共 7 行，可直接用于防火墙、路由、代理配置或程序匹配。

```text

# 2400:cb00::/32  (79228162514264337593543950336 addresses = 2^96, 2400:cb00:: ~ 2400:cb00:ffff:ffff:ffff:ffff:ffff:ffff)
2400:cb00::/32

# 2606:4700::/32  (79228162514264337593543950336 addresses = 2^96, 2606:4700:: ~ 2606:4700:ffff:ffff:ffff:ffff:ffff:ffff)
2606:4700::/32
...
```

如果确实需要在本地把 IPv6 地址**逐个展开**成 txt，可使用仓库根目录的 `generate_ipv6.py`，但请务必先阅读下文第 5 节「生成包含全部 IPv6 地址的 txt」中的警告。

## 🚀 使用方法

<a name="web-check"></a>

### 1. 网页检测工具（最简单）

下载 `IP 段查询.html` 后用浏览器打开（双击即可，无需服务器）：

```bash
curl -L -o ip-check.html "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E6%9F%A5%E8%AF%A2.html"
# Windows 用 start ip-check.html，macOS 用 open ip-check.html
```

- 输入任意 IPv4 或 IPv6（如 `104.16.132.229`、`2606:4700::1`），或点击「随机示例」：显示是否属于 Cloudflare、地址类型、命中网段、网段范围与段内位置。
- 「检测我的 IPv4」通过 `https://4.ipw.cn` 获取当前公网 IPv4；「检测我的 IPv6」通过 `https://6.ipw.cn` 获取当前公网 IPv6（需本地网络支持 IPv6，失败可手动输入）。
- 工具内置 IPv4 15 段与 IPv6 7 段，检测完全在本地完成；页面下方分别列出全部 IPv4 和 IPv6 网段。

<a name="api-tutorial"></a>

### 2. 本地 API 服务（Python，零依赖）

仓库里的 `api.py` 是一个即开即用的 HTTP API，只使用 Python 3 标准库（`http.server`），不用安装 Flask / FastAPI 等任何依赖。启动后即可通过接口判断任意 IP 是否属于 Cloudflare，并顺带返回该地址能在本地推导出的全部信息：

```bash
python3 api.py                             # 默认监听 http://127.0.0.1:8000
python3 api.py --host 0.0.0.0 --port 9000   # 允许局域网访问 / 换端口
```

| 方法与路径 | 说明 |
| --- | --- |
| `GET /` | API 索引与接口列表 |
| `GET /api/v1/health` | 健康检查与数据统计 |
| `GET /api/v1/ranges` | 返回全部 IPv4 / IPv6 网段、地址总数与起止范围 |
| `GET /api/v1/check?ip=<IP>` | 判断单个 IP（也支持 `/api/v1/check/<IP>` 路径写法） |
| `POST /api/v1/check` | JSON：`{"ip": "2606:4700::1"}` |
| `POST /api/v1/check-batch` | JSON：`{"ips": ["104.16.0.1", "8.8.8.8"]}`，单次最多 1000 个 |

```bash
# 判断一个 IPv4
curl -s 'http://127.0.0.1:8000/api/v1/check?ip=104.16.132.229'

# 判断一个 IPv6
curl -s 'http://127.0.0.1:8000/api/v1/check?ip=2606:4700::1'

# 批量判断
curl -s -X POST 'http://127.0.0.1:8000/api/v1/check-batch' \
  -H 'Content-Type: application/json' \
  -d '{"ips": ["104.16.0.1", "8.8.8.8", "2606:4700::1"]}'
```

返回的 JSON（节选，实际字段更全）：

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

除了「是不是 Cloudflare」，接口还会尽量把 IP 能判断的都判断一遍：

- **归属与位置**：是否属于 Cloudflare（IPv4 / IPv6）、命中哪个 CIDR、网段起止地址、前缀长度、总地址数、段内偏移与位置、所在百分比；
- **地址格式**：压缩 / 完整展开写法、十进制整数、十六进制、反向解析指针（`in-addr.arpa` / `ip6.arpa`）、`/32` 或 `/128` 形式；
- **标准属性**：是否私有、全局、环回、链路本地、组播、保留、未指定、站点本地等；
- **特殊网段识别**：RFC 1918 私有地址、CGNAT、环回、链路本地、文档示例（TEST-NET-1/2/3、`2001:db8::/32`）、基准测试、6to4、Teredo、NAT64、ULA、组播等，可同时命中多项；
- **IPv6 内嵌 IPv4**：`IPv4-mapped`、`6to4`、`Teredo` 地址会解析出内嵌的 IPv4，并额外判断该 IPv4 是否属于 Cloudflare；
- **错误处理**：非法 IP、空参数、CIDR 网段、带 `%zone` 的地址、非法 JSON、超长请求体等都会返回明确的错误码与中文提示；所有响应带 CORS 头，前端页面可直接调用。

> 提示：API 默认只监听 `127.0.0.1`（仅本机可访问）；如需给局域网其他设备使用，再显式加 `--host 0.0.0.0`。

### 3. 命令行下载 IP 列表

以下命令中的路径含中文和空格，已做 URL 编码，可直接复制执行：

```bash
# IPv4 纯文本（约 21 MB，适合程序处理）
curl -L -o cf-ips.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

# IPv4 压缩版（任选其一，体积小得多）
curl -L -o cf-ips.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt.xz"
curl -L -o cf-ips.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.zip"
curl -L -o cf-ips.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.7z"

# IPv6 网段列表（纯文本）
curl -L -o cf-ipv6.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

# IPv6 压缩版（任选其一）
curl -L -o cf-ipv6.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt.xz"
curl -L -o cf-ipv6.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.zip"
curl -L -o cf-ipv6.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.7z"
```

也可以用 `wget`，或在仓库网页中打开对应文件，点击右上角 **Download raw file**（IPv4 大文件页面无法在线预览属正常现象）。

### 4. 解压

```bash
xz -d cf-ips.txt.xz        # 得到 cf-ips.txt
unzip cf-ips.zip           # 得到「CF IPv4 段列表.txt」
7z x cf-ips.7z             # 得到「CF IPv4 段列表.txt」（需安装 p7zip-full / 7-Zip）
```

IPv6 压缩包用法相同，解压后得到 `CF IPv6 段列表.txt`。`IP 段列表/` 下按协议分为 `IPv4/` 与 `IPv6/` 两个子文件夹，同名文件的四种格式内容完全一致。

### 5. ⚠️ 生成包含「全部 IPv6 地址」的 txt（务必谨慎）

仓库根目录提供了 `generate_ipv6.py`（仅依赖 Python 3 标准库），可以把 IPv6 网段**逐个地址**展开成纯文本文件，默认输出 `CF IPv6 段上所有的 ip.txt`，每行一个 IPv6 地址（8 段十六进制、小写、省略前导零、未使用 `::` 压缩，可直接被 `ipaddress` 等工具解析）。

> **⚠️ 重要警告：完整生成全部 IPv6 地址在物理上不可能完成**
>
> Cloudflare 的 7 个 IPv6 网段合计 **1,109,194,275,199,700,726,309,615,304,704 ≈ 1.11 × 10³⁰** 个地址：
>
> - 按每行最长 40 字节估算，完整文件约 **4.4 × 10³¹ 字节**（约 4.4 × 10¹⁹ TB），远超人类现有任何存储总量；
> - 即使每秒写入 100 万行，也需要约 **3.5 × 10¹⁶ 年**（约为宇宙年龄的 250 万倍）；
> - 实际运行只会把磁盘写满或被中途中断，**永远等不到“完成”**。
>
> 脚本已内置保护：默认检查可用磁盘空间，预计体积超过可用空间会直接中止且不创建任何文件；完整模式必须显式加 `--force`，并在交互中手动输入 `YES` 才会开始写入。**请不要在主力磁盘或生产机器上尝试完整生成。**

日常请只用 `--limit` 或 `--cidr` 生成需要的子集（速度快、体积可控）：

```bash
# 生成前 100 万个 IPv6 地址（约 25 MB，几秒钟完成）
python3 generate_ipv6.py --limit 1000000

# 只生成 2606:4700::/32 网段的前 10 万个地址到指定文件
python3 generate_ipv6.py --cidr 2606:4700::/32 --limit 100000 -o 2606-sample.txt

# 查看全部参数
python3 generate_ipv6.py --help
```

| 参数 | 说明 |
| --- | --- |
| `-o, --output PATH` | 输出文件路径，默认 `CF IPv6 段上所有的 ip.txt` |
| `--limit N` | 最多生成前 N 个地址（**强烈建议设置**；不设置 = 生成全部，几乎不可能完成） |
| `--cidr CIDR` | 只生成某个内置的 Cloudflare IPv6 网段，可重复指定 |
| `--yes` | 跳过交互式确认（脚本/自动化用） |
| `--force` | 跳过磁盘空间保护继续写入（风险自负，可能写满磁盘） |

- 默认都会在终端要求输入 `YES` 确认（包括 `--limit` 模式）；脚本或自动化场景可加 `--yes` 跳过确认。
- 生成过程流式写入，不会占用大量内存；运行中可按 `Ctrl+C` 中断，已写入的内容会保留，终端会显示已写行数、文件大小和输出路径。
- 默认输出文件名为 `CF IPv6 段上所有的 ip.txt`（表示逐地址生成的完整 IPv6 文件，与仓库里 CIDR 格式的 `CF IPv6 段列表.txt` 区分开）。仓库**不包含**这个完整文件（体积原因，且无法生成完），只能在本地运行脚本得到。
- 仓库直接提供的 `CF IPv6 段列表.txt` 仍是 7 行 CIDR 列表；日常做网段匹配、防火墙放行、判断 IP 归属时请优先用它，无需生成逐地址文件。

### 6. 常用取用技巧

```bash
# IPv4：去掉注释行和空行，得到 1,524,706 行的纯 IP 列表
grep -v '^#' cf-ips.txt | grep -v '^$' > cf-ips-clean.txt

# IPv4：随机抽一个 IP
grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1

# IPv4：取前 100 个 IP
grep -v '^#' cf-ips.txt | grep -v '^$' | head -n 100

# 判断某个 IPv4 是否在列表中（精确匹配某一行）
grep -qxF '104.16.132.229' cf-ips.txt && echo "是 Cloudflare IP" || echo "不在列表中"

# IPv6：取出全部 CIDR（共 7 行）
grep -v '^#' cf-ipv6.txt | grep -v '^$'

# 判断某个 IPv6 是否属于 Cloudflare（按 CIDR 逐行匹配，无需展开全部地址）
IP6='2606:4700::1'
grep -v '^#' cf-ipv6.txt | grep -v '^$' | while read -r net; do
  python3 -c "import ipaddress,sys; sys.exit(0 if ipaddress.ip_address('$IP6') in ipaddress.ip_network('$net') else 1)" && echo "命中 $net"
done
```

### 7. Python 示例：下载、抽样、校验（IPv4 / IPv6）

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

# IPv4：逐地址列表，可随机抽样
ips = load_lines(URL_V4)
print(f"IPv4 共 {len(ips)} 个 IP，示例：{random.sample(ips, 5)}")

# IPv6：CIDR 列表，共 7 个网段
cidrs6 = load_lines(URL_V6)
nets6 = [ipaddress.ip_network(c) for c in cidrs6]
print(f"IPv6 共 {len(nets6)} 个网段：{cidrs6}")

# 判断地址是否属于 Cloudflare（IPv4 直接按 CIDR 校验，比遍历 150 万行快得多）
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

### 8. 测试某个 IP 的连通性

选出一个 IP 后，可用 `curl --resolve` 让指定域名走该 IP，验证能否完成 TLS 握手（结果受地区、运营商和该 IP 当前状态影响）：

```bash
# IPv4
IP=$(grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1)
curl -sI --max-time 5 --resolve cloudflare.com:443:$IP https://cloudflare.com | head -n 1

# IPv6：在该网段内随机取一个地址（示例取 2606:4700::/32 内随机地址）
IP6=$(python3 -c "import ipaddress,random; n=ipaddress.ip_network('2606:4700::/32'); print(ipaddress.ip_address(n.network_address + random.randrange(1, 1<<32)))")
curl -6 -sI --max-time 5 --resolve cloudflare.com:443:[$IP6] https://cloudflare.com | head -n 1
```

## 🎉 小彩蛋

- 彩蛋 1：`IP 段查询.html` 只有 17 KB，却自带 IPv4 / IPv6 双栈 CIDR 匹配和 128 位 BigInt 计算，没用任何第三方库。
- 彩蛋 2：`api.py` 同样只有一个文件、只用标准库，`python3 api.py` 就能把仓库变成一个本地 IP 查询服务。
- 彩蛋 3：IPv6 地址总量够全球 80 亿人每人分到约 **1.39 × 10²⁰** 个。
- 彩蛋 4：`generate_ipv6.py --limit 1000000` 只要几秒钟，但“完整生成”要 250 万倍宇宙年龄——建议别试。

<a name="ipv6-why"></a>

## 🔬 为什么不能获取所有 IPv6？——IPv6 到底有多大？

<p align="center">
  <img src="assets/ipv6-scale.svg" alt="IPv6 规模对比：IPv4 约 43 亿个地址；Cloudflare IPv6 约 1.11×10^30 个；写成 txt 约 4.4×10^31 字节" width="100%">
</p>

Cloudflare IPv6 共 **1,109,194,275,199,700,726,309,615,304,704** 个地址；就算每秒写 100 万行，把每个地址写成一行也要约 **3.5 × 10¹⁶ 年**，约为宇宙年龄的 250 万倍。这就是为什么仓库里 IPv6 以 CIDR 形式提供，而 `generate_ipv6.py` 默认拒绝无限制运行——它真的不是不努力，是物理上做不到。

## ⚠️ 注意事项

- 数据来自 Cloudflare 官方公布的 IPv4 / IPv6 列表（<https://www.cloudflare.com/ips/>），仅供学习与技术参考，**非官方项目**；Cloudflare 可能随时调整网段，长期使用建议与官方来源核对。
- IPv4 列表按网段枚举了全部主机地址（每段 `.1` ～ `.254`），**未做延迟、丢包或可用性筛选**，也不保证每个地址都能作为业务入口，请自行测试。
- IPv6 网段内的地址数量极其庞大（全仓库 IPv6 共约 1.11 × 10³⁰ 个），**无法逐地址列举**，因此仓库提供的 IPv6 列表以 CIDR 形式给出；实际使用时请按网段匹配，且 IPv6 网段内也不保证所有地址均可作为业务入口。如需逐地址样本，可运行 `generate_ipv6.py` 并配合 `--limit` / `--cidr` 只生成一部分（完整生成不可行，详见第 5 节警告）。
- 批量扫描或高频请求可能触发 Cloudflare 限流，也可能给本地网络带来负担，请控制速率、合法使用。
- 仓库内为 2027-01-02 的数据快照；官方列表更新后，可依据上表 CIDR 自行重新生成。

## 📜 授权协议

本项目按内容类型采用不同的许可证：

| 内容 | 范围 | 许可证 |
| --- | --- | --- |
| 代码 | 作者编写的程序源码：`api.py`、`generate_ipv6.py`、`IP 段查询.html` | **MITNC-1.1**（MIT + No Capture License）· [LICENSE](LICENSE) |
| 数据 | `IP 段列表/` 下所有 IP 段 TXT 文件及 `.txt.xz` / `.zip` / `.7z` 压缩包 | **CC BY-SA 4.0**（署名-相同方式共享 4.0 国际）· [LICENSE-DATA](LICENSE-DATA) |
| 文档与插图 | `README.md`、`assets/` 下的原创插图、徽章、预览图与翻译文档 | **CC BY 4.0**（署名 4.0 国际）· [LICENSE-DOCS](LICENSE-DOCS) |

### 代码：MITNC-1.1

<p>
  <img src="assets/badge-license.svg" alt="代码许可：MITNC-1.1">
</p>

本项目基于 **MITNC-1.1（MIT + No Capture License，SPDX：`LicenseRef-MITNC-1.1`）** 授权，完整条款见 [LICENSE](LICENSE)：

- 在 MIT 许可的基础上，保留对普通用户的免费使用、复制、修改、合并、发布、分发、再许可及销售权利；
- **No Capture 排除条款（按行为判定，不点名任何公司）**：若某实体及其控制集团用公开的第三方作品训练 / 后训练 / 委托训练通用或基础 AI 模型，并且对该模型或其家族、后续版本存在以下任一行为，则该实体属于排除对象：
  - **不对称研究限制**：公开模型通过策略、分类器或能力上限阻止或实质削弱合法的科研、软件、防御性安全或 AI/ML 研究（含预训练、架构、分词器、优化器、扩展规律等），而内部或特权模型不受该限制；
  - **不对称 VIP 门控**：将通用前沿模型或能力档位仅向邀请制、任意审核、政府挑选或独家伙伴提供，却不以可实际获得的非歧视公开条款向公众提供实质等价的能力；
- 排除范围仅针对上述主体的相关行为，以及为其托管、微调、评测、运行或商业分发触发该等限制的模型 / 服务、或向其提供训练 / 评测数据的云服务商、应用市场与托管中介（不影响其无关产品、开源团队或非排除客户负载）；并设有安全港（公开无限制权重、窄范围安全措施、法律 / 制裁 / 出口管制、最多 90 天的非商业预发布 / 红队窗口、严格内部模型、发表前 180 天内的学术同行评审检查点、单客户垂直模型等）；停止触发行为并公开可验证地连续改正 30 天后，前瞻性授权自动恢复；
- 再分发、再许可或衍生作品（Covered Artifacts，含数据集、合成语料、基准测试、微调权重等）须保留版权声明、完整许可证（含第 1、2 条）、SPDX 标识与归属 / 权利管理信息，并继续受第 2 条约束；违反第 1 或第 2 条将终止违约方的许可。

### 数据：CC BY-SA 4.0

<p>
  <img src="assets/badge-data.svg" alt="数据许可：CC BY-SA 4.0">
</p>

`IP 段列表/` 目录下的所有 IP 段 TXT 文件及其压缩包（`.txt` / `.txt.xz` / `.zip` / `.7z`）采用 **CC BY-SA 4.0** 授权：著作权仍归作者所有，你可以自由使用、复制、修改、分发（含商用），只需署名（注明来源仓库或作者）、附上许可证链接、说明是否做过修改；如果你分发的是修改后的衍生数据，须继续采用相同的 CC BY-SA 4.0 协议。数据整理自 Cloudflare 官方公开的 IP 段列表，使用时请自行遵守 Cloudflare 的相关条款。

> **不想遵守 CC BY-SA 4.0？** 你可以自己运行仓库里的 Python 代码（如 `python3 generate_ipv6.py --limit ...`，或依照 `api.py` 中的网段常量自行展开）在本地重新生成一份 TXT 文件——**你自己运行代码生成的那份 TXT 归你所有，不需要授权，也不受 CC BY-SA 4.0 约束**。但代码本身（`api.py`、`generate_ipv6.py`、`IP 段查询.html` 等）仍受 MITNC-1.1 约束，使用代码时请遵守 MITNC-1.1。

### 文档与插图：CC BY 4.0

<p>
  <img src="assets/badge-docs.svg" alt="文档许可：CC BY 4.0">
</p>

`README.md`（含 `assets/README.en.md`、`assets/README.ja.md`）以及 `assets/` 下的原创插图、徽章、预览图等文档采用 **CC BY 4.0** 授权：可自由复制、修改、分发与商用，但须保留署名（注明本仓库名称或链接），并说明是否做过修改。

> 说明：MITNC-1.1 属于源码可用（source-available）的自定义许可，并非 OSI 认可的开源许可证。本仓库此前按 MIT 发布的提交（`f8025fc` 之前）仍按当时的 MIT 条款授权；按 MITNC-1.0 发布的快照仍适用 MITNC-1.0；自本次提交起适用 MITNC-1.1。

## ⭐ 最后

如果这个仓库帮你省了时间，点个 **Star** 就行——放心，Star 不会占用 IPv6 地址空间。

<p align="center"><sub>Made with ⚡, SVG, and a healthy respect for 2¹²⁸.</sub></p>
