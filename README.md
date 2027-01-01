# All-Cloudflare-IPs

本仓库收录了 **Cloudflare 官方 IPv4 / IPv6 网段**数据：IPv4 共 **15 个 CIDR 网段、1,524,706 个可用 IP**，IPv6 共 **7 个 CIDR 网段（约 1.11 × 10³⁰ 个地址）**，提供多种压缩格式与一个可离线使用的网页检测工具。

> 数据快照时间：2027-01-02　|　包含 IPv4 与 IPv6

## 数据概览

| 项目 | 数值 |
| --- | --- |
| IPv4 网段数量 | 15 个 |
| IPv4 网段地址总数 | 1,524,736 个 |
| IPv4 可用 IP 行数（排除各段网络地址与广播地址） | 1,524,706 条 |
| IPv6 网段数量 | 7 个 |
| IPv6 地址总数 | 1,109,194,275,199,700,726,309,615,304,704 个（14 × 2⁹⁶ ≈ 1.11 × 10³⁰） |
| IPv4 列表体积 | 约 21 MB（纯文本） |
| IPv4 压缩后体积 | 381 KB ～ 2.0 MB |
| IPv6 列表体积 | 967 B（纯文本，按 CIDR 列出） |

## 仓库文件说明

| 路径 | 大小 | 说明 |
| --- | --- | --- |
| `IP 段查询.html` | 约 17 KB | 单文件网页工具，输入 IPv4 或 IPv6 即可判断是否属于 Cloudflare 官方网段，纯本地计算、不联网上传 |
| `IP 段列表/CF IP 段上所有的 ip.txt` | 21 MB | IPv4 纯文本完整列表（1,524,706 条 IP，含注释与空行共 1,524,736 行） |
| `IP 段列表/CF IP 段上所有的 ip.txt.xz` | 381 KB | 同一份 IPv4 txt 的 xz 压缩包（解压后得到 `.txt`） |
| `IP 段列表/CF IP 段上所有的 ip.zip` | 2.0 MB | 同一份 IPv4 txt 的 zip 压缩包 |
| `IP 段列表/CF IP 段上所有的 ip.7z` | 396 KB | 同一份 IPv4 txt 的 7z 压缩包（压缩率最高） |
| `IP 段列表/CF IPv6 段列表.txt` | 967 B | IPv6 网段列表（7 个 CIDR，含数量与起止范围注释） |
| `IP 段列表/CF IPv6 段列表.txt.xz` | 260 B | 同一份 IPv6 txt 的 xz 压缩包 |
| `IP 段列表/CF IPv6 段列表.zip` | 413 B | 同一份 IPv6 txt 的 zip 压缩包 |
| `IP 段列表/CF IPv6 段列表.7z` | 342 B | 同一份 IPv6 txt 的 7z 压缩包 |

同一 IP 版本的四个文件内容完全一致，按需选择一种下载即可；**不要重复解压到同一目录**，会互相覆盖同名文件。

## 数据格式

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

## 网段明细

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

## 使用方法

### 1. 网页检测工具（最简单）

下载 `IP 段查询.html` 后用浏览器打开（双击即可，无需服务器）：

```bash
curl -L -o ip-check.html "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E6%9F%A5%E8%AF%A2.html"
# Windows 用 start ip-check.html，macOS 用 open ip-check.html
```

- 输入任意 IPv4 或 IPv6（如 `104.16.132.229`、`2606:4700::1`），或点击「随机示例」：显示是否属于 Cloudflare、地址类型、命中网段、网段范围与段内位置。
- 「检测我的 IPv4」通过 `https://4.ipw.cn` 获取当前公网 IPv4；「检测我的 IPv6」通过 `https://6.ipw.cn` 获取当前公网 IPv6（需本地网络支持 IPv6，失败可手动输入）。
- 工具内置 IPv4 15 段与 IPv6 7 段，检测完全在本地完成；页面下方分别列出全部 IPv4 和 IPv6 网段。

### 2. 命令行下载 IP 列表

以下命令中的路径含中文和空格，已做 URL 编码，可直接复制执行：

```bash
# IPv4 纯文本（约 21 MB，适合程序处理）
curl -L -o cf-ips.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.txt"

# IPv4 压缩版（任选其一，体积小得多）
curl -L -o cf-ips.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.txt.xz"
curl -L -o cf-ips.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.zip"
curl -L -o cf-ips.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.7z"

# IPv6 网段列表（纯文本）
curl -L -o cf-ipv6.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

# IPv6 压缩版（任选其一）
curl -L -o cf-ipv6.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt.xz"
curl -L -o cf-ipv6.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.zip"
curl -L -o cf-ipv6.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.7z"
```

也可以用 `wget`，或在仓库网页中打开对应文件，点击右上角 **Download raw file**（IPv4 大文件页面无法在线预览属正常现象）。

### 3. 解压

```bash
xz -d cf-ips.txt.xz        # 得到 cf-ips.txt
unzip cf-ips.zip           # 得到「CF IP 段上所有的 ip.txt」
7z x cf-ips.7z             # 得到「CF IP 段上所有的 ip.txt」（需安装 p7zip-full / 7-Zip）
```

IPv6 压缩包用法相同，解压后得到 `CF IPv6 段列表.txt`。

### 4. 常用取用技巧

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

### 5. Python 示例：下载、抽样、校验（IPv4 / IPv6）

```python
import ipaddress
import random
import urllib.request

BASE = "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/"
URL_V4 = BASE + "IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.txt"
URL_V6 = BASE + "IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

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

### 6. 测试某个 IP 的连通性

选出一个 IP 后，可用 `curl --resolve` 让指定域名走该 IP，验证能否完成 TLS 握手（结果受地区、运营商和该 IP 当前状态影响）：

```bash
# IPv4
IP=$(grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1)
curl -sI --max-time 5 --resolve cloudflare.com:443:$IP https://cloudflare.com | head -n 1

# IPv6：在该网段内随机取一个地址（示例取 2606:4700::/32 内随机地址）
IP6=$(python3 -c "import ipaddress,random; n=ipaddress.ip_network('2606:4700::/32'); print(ipaddress.ip_address(n.network_address + random.randrange(1, 1<<32)))")
curl -6 -sI --max-time 5 --resolve cloudflare.com:443:[$IP6] https://cloudflare.com | head -n 1
```

## 常见用途

- **优选 IP 池**：导入支持自定义 IP 列表的 Cloudflare 优选/测速工具，或用脚本批量测速筛选低延迟 IP。
- **IPv6 网络规划**：获取官方 IPv6 网段，用于防火墙放行、路由、白名单或 IPv6 访问测试。
- **可用性检测**：作为代理、CDN 节点或反代入口的候选地址来源。
- **IP 归属判断**：校验日志、访问控制、白名单中的地址是否属于 Cloudflare（IPv4/IPv6 均可）。
- **学习与实验**：完整的官方 IPv4/IPv6 段清单，适合练习 CIDR 计算、网段划分与批量扫描。

## 注意事项

- 数据来自 Cloudflare 官方公布的 IPv4 / IPv6 列表（<https://www.cloudflare.com/ips/>），仅供学习与技术参考，**非官方项目**；Cloudflare 可能随时调整网段，长期使用建议与官方来源核对。
- IPv4 列表按网段枚举了全部主机地址（每段 `.1` ～ `.254`），**未做延迟、丢包或可用性筛选**，也不保证每个地址都能作为业务入口，请自行测试。
- IPv6 网段内的地址数量极其庞大（全仓库 IPv6 共约 1.11 × 10³⁰ 个），**无法逐地址列举**，因此 IPv6 列表以 CIDR 形式提供；实际使用时请按网段匹配或自行在网段内抽样测试，且 IPv6 网段内也不保证所有地址均可作为业务入口。
- 批量扫描或高频请求可能触发 Cloudflare 限流，也可能给本地网络带来负担，请控制速率、合法使用。
- 仓库内为 2027-01-02 的数据快照；官方列表更新后，可依据上表 CIDR 自行重新生成。

## 许可证

本项目基于 **MITNC-1.0（MIT + NO CLAUDE License）** 授权，完整条款见 [LICENSE](LICENSE)：

- 在 MIT 许可的基础上，保留对普通用户的免费使用、复制、修改、合并、发布、分发、再许可及销售权利；
- 排除 Anthropic, PBC 及其关联方、代表其行事的员工/承包商/代理，以及 Claude、Claude Code、ClaudeBot 等由其拥有或控制的自动化系统，禁止上述主体访问、复制、抓取、训练、微调、评测或其他使用本作品；
- 任何再分发、再许可或衍生作品必须继续保留上述排除条款，违反第 2 条将自动终止违约方的许可。

> 说明：MITNC-1.0 属于源码可用（source-available）的自定义许可，并非 OSI 认可的开源许可证。本仓库此前按 MIT 发布的提交（`f8025fc` 之前）仍按当时的 MIT 条款授权，本次变更自新提交起生效。
