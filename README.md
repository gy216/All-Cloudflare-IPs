# All-Cloudflare-IPs

本仓库收录了 **Cloudflare 官方 IPv4 网段**内的全部 IP 地址，共 **15 个 CIDR 网段、1,524,706 个可用 IP**，并提供多种压缩格式与一个离线可用的网页检测工具。

> 数据快照时间：2027-01-02　|　仅包含 IPv4

## 数据概览

| 项目 | 数值 |
| --- | --- |
| IPv4 网段数量 | 15 个 |
| 网段地址总数 | 1,524,736 个 |
| 可用 IP 行数（排除各段网络地址与广播地址） | 1,524,706 条 |
| 列表体积 | 约 21 MB（纯文本） |
| 压缩后体积 | 381 KB ～ 2.0 MB |

## 仓库文件说明

| 路径 | 大小 | 说明 |
| --- | --- | --- |
| `IP 段查询.html` | 12 KB | 单文件网页工具，输入任意 IPv4 即可判断是否属于 Cloudflare 官方网段，纯本地计算、不联网上传 |
| `IP 段列表/CF IP 段上所有的 ip.txt` | 21 MB | 纯文本完整列表（1,524,706 条 IP，含注释与空行共 1,524,736 行） |
| `IP 段列表/CF IP 段上所有的 ip.txt.xz` | 381 KB | 同一份 txt 的 xz 压缩包（解压后得到 `.txt`） |
| `IP 段列表/CF IP 段上所有的 ip.zip` | 2.0 MB | 同一份 txt 的 zip 压缩包 |
| `IP 段列表/CF IP 段上所有的 ip.7z` | 396 KB | 同一份 txt 的 7z 压缩包（压缩率最高） |

四个列表文件内容完全一致，按需选择一种下载即可；**不要重复解压到同一目录**，会互相覆盖同名文件。

## 数据格式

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

解析时跳过以 `#` 开头的行和空行即可得到纯 IP 列表。

## 网段明细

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
| **合计** | **1,524,706** | — |

## 使用方法

### 1. 网页检测工具（最简单）

下载 `IP 段查询.html` 后用浏览器打开（双击即可，无需服务器）：

```bash
curl -L -o ip-check.html "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E6%9F%A5%E8%AF%A2.html"
# Windows 用 start ip-check.html，macOS 用 open ip-check.html
```

- 输入 IP 或点击「随机示例」：显示是否属于 Cloudflare、命中网段、段内位置。
- 点击「检测我的 IP」：通过 `https://4.ipw.cn` 获取当前公网 IPv4 再判断；若接口不可用，可手动输入。
- 工具内置 15 个网段，检测完全在本地完成；页面还列出了全部网段及范围。

### 2. 命令行下载 IP 列表

以下命令中的路径含中文和空格，已做 URL 编码，可直接复制执行：

```bash
# 纯文本（约 21 MB，适合程序处理）
curl -L -o cf-ips.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.txt"

# 压缩版（任选其一，体积小得多）
curl -L -o cf-ips.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.txt.xz"
curl -L -o cf-ips.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.zip"
curl -L -o cf-ips.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.7z"
```

也可以用 `wget`，或在仓库网页中打开对应文件，点击右上角 **Download raw file**（大文件页面无法在线预览属正常现象）。

### 3. 解压

```bash
xz -d cf-ips.txt.xz        # 得到 cf-ips.txt
unzip cf-ips.zip           # 得到「CF IP 段上所有的 ip.txt」
7z x cf-ips.7z             # 得到「CF IP 段上所有的 ip.txt」（需安装 p7zip-full / 7-Zip）
```

### 4. 常用取用技巧

```bash
# 去掉注释行和空行，得到 1,524,706 行的纯 IP 列表
grep -v '^#' cf-ips.txt | grep -v '^$' > cf-ips-clean.txt

# 随机抽一个 IP
grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1

# 取前 100 个 IP
grep -v '^#' cf-ips.txt | grep -v '^$' | head -n 100

# 判断某个 IP 是否在列表中（精确匹配某一行）
grep -qxF '104.16.132.229' cf-ips.txt && echo "是 Cloudflare IP" || echo "不在列表中"
```

### 5. Python 示例：下载、抽样、校验

```python
import ipaddress
import random
import urllib.request

URL = ("https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/"
       "IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/CF%20IP%20%E6%AE%B5%E4%B8%8A%E6%89%80%E6%9C%89%E7%9A%84%20ip.txt")

# 读取并过滤注释、空行（本地文件可直接用 open(...) 读取）
text = urllib.request.urlopen(URL, timeout=60).read().decode("utf-8")
ips = [line.strip() for line in text.splitlines()
       if line.strip() and not line.startswith("#")]
print(f"共 {len(ips)} 个 IP")

# 随机抽取 5 个
sample = random.sample(ips, 5)
print(sample)

# 判断一个 IP 是否属于 Cloudflare（直接按 CIDR 校验，比查列表更快）
nets = [ipaddress.ip_network(c) for c in (
    "173.245.48.0/20", "103.21.244.0/22", "103.22.200.0/22", "103.31.4.0/22",
    "141.101.64.0/18", "108.162.192.0/18", "190.93.240.0/20", "188.114.96.0/20",
    "197.234.240.0/22", "198.41.128.0/17", "162.158.0.0/15", "104.16.0.0/13",
    "104.24.0.0/14", "172.64.0.0/13", "131.0.72.0/22",
)]
ip = ipaddress.ip_address("104.16.132.229")
print(ip, any(ip in n for n in nets))
```

### 6. 测试某个 IP 的连通性

选出一个 IP 后，可用 `curl --resolve` 让指定域名走该 IP，验证能否完成 TLS 握手（结果受地区、运营商和该 IP 当前状态影响）：

```bash
IP=$(grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1)
curl -sI --max-time 5 --resolve cloudflare.com:443:$IP https://cloudflare.com | head -n 1
```

## 常见用途

- **优选 IP 池**：导入支持自定义 IP 列表的 Cloudflare 优选/测速工具，或用脚本批量测速筛选低延迟 IP。
- **可用性检测**：作为代理、CDN 节点或反代入口的候选地址来源。
- **IP 归属判断**：校验日志、访问控制、白名单中的地址是否属于 Cloudflare。
- **学习与实验**：完整的官方 IPv4 段清单，适合练习 CIDR 计算、网段划分与批量扫描。

## 注意事项

- 数据来自 Cloudflare 官方公布的 IPv4 列表，仅供学习与技术参考，**非官方项目**；Cloudflare 可能随时调整网段，长期使用建议与官方来源（<https://www.cloudflare.com/ips/>）核对。
- 列表按网段枚举了全部主机地址（每段 `.1` ～ `.254`），**未做延迟、丢包或可用性筛选**，也不保证每个地址都能作为业务入口，请自行测试。
- 仅包含 IPv4，不含 IPv6。
- 批量扫描或高频请求可能触发 Cloudflare 限流，也可能给本地网络带来负担，请控制速率、合法使用。
- 仓库内为 2027-01-02 的数据快照；官方列表更新后，可依据上表 CIDR 自行重新生成。

## 许可证

本项目基于 **MITNC-1.0（MIT + NO CLAUDE License）** 授权，完整条款见 [LICENSE](LICENSE)：

- 在 MIT 许可的基础上，保留对普通用户的免费使用、复制、修改、合并、发布、分发、再许可及销售权利；
- 排除 Anthropic, PBC 及其关联方、代表其行事的员工/承包商/代理，以及 Claude、Claude Code、ClaudeBot 等由其拥有或控制的自动化系统，禁止上述主体访问、复制、抓取、训练、微调、评测或其他使用本作品；
- 任何再分发、再许可或衍生作品必须继续保留上述排除条款，违反第 2 条将自动终止违约方的许可。

> 说明：MITNC-1.0 属于源码可用（source-available）的自定义许可，并非 OSI 认可的开源许可证。本仓库此前按 MIT 发布的提交（`6ff55ce` 及更早）仍按当时的 MIT 条款授权，本次变更自新提交起生效。
