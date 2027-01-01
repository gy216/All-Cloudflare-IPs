#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
api.py —— 本地 Cloudflare IP 判断 API（仅使用 Python 3 标准库，无需安装任何依赖）。

启动：
    python3 api.py                        # 默认监听 http://127.0.0.1:8000
    python3 api.py --host 0.0.0.0 --port 9000

接口：
    GET  /                                   API 索引
    GET  /api/v1/health                      健康检查与数据统计
    GET  /api/v1/ranges                      全部 IPv4 / IPv6 网段及数量
    GET  /api/v1/check?ip=104.16.132.229     判断单个 IP（也支持 /api/v1/check/<ip>）
    POST /api/v1/check                       JSON: {"ip": "..."}
    POST /api/v1/check-batch                 JSON: {"ips": ["...", "..."]}（最多 1000 个）

对任意 IP 返回：
    - 是否属于 Cloudflare，以及命中的 CIDR、范围、总数、位置
    - 地址格式（压缩/展开/整数/十六进制/反向解析名）
    - ipaddress 标准属性（私有、全局、环回、链路本地、组播、保留、未指定等）
    - 命中的特殊地址段（RFC 1918、CGNAT、文档示例、6to4、Teredo、ULA 等）
    - IPv6 内嵌 IPv4（IPv4-mapped / 6to4 / Teredo）信息
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import sys
import traceback
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

API_VERSION = "1.0.0"
MAX_BODY_BYTES = 1 << 20  # 1 MB
MAX_BATCH_IPS = 1000

# Cloudflare 官方 IPv4 网段（15 段，与仓库列表一致）
CF_CIDRS_V4 = [
    "173.245.48.0/20",
    "103.21.244.0/22",
    "103.22.200.0/22",
    "103.31.4.0/22",
    "141.101.64.0/18",
    "108.162.192.0/18",
    "190.93.240.0/20",
    "188.114.96.0/20",
    "197.234.240.0/22",
    "198.41.128.0/17",
    "162.158.0.0/15",
    "104.16.0.0/13",
    "104.24.0.0/14",
    "172.64.0.0/13",
    "131.0.72.0/22",
]

# Cloudflare 官方 IPv6 网段（7 段，与仓库列表一致）
CF_CIDRS_V6 = [
    "2400:cb00::/32",
    "2606:4700::/32",
    "2803:f800::/32",
    "2405:b500::/32",
    "2405:8100::/32",
    "2a06:98c0::/29",
    "2c0f:f248::/32",
]

# 常见特殊地址段（按从具体到宽泛的顺序匹配，全部命中项都会被返回）
SPECIAL_RANGES_V4 = [
    ("0.0.0.0/8", "本网络（This network，仅作源地址，RFC 1122）"),
    ("10.0.0.0/8", "RFC 1918 私有地址"),
    ("100.64.0.0/10", "运营商级 NAT（CGNAT，RFC 6598）"),
    ("127.0.0.0/8", "环回地址（Loopback）"),
    ("169.254.0.0/16", "链路本地地址（Link-Local）"),
    ("172.16.0.0/12", "RFC 1918 私有地址"),
    ("192.0.0.0/24", "IETF 协议分配（RFC 6890）"),
    ("192.0.2.0/24", "文档示例（TEST-NET-1，RFC 5737）"),
    ("192.88.99.0/24", "6to4 中继任播（已废弃，RFC 7526）"),
    ("192.168.0.0/16", "RFC 1918 私有地址"),
    ("198.18.0.0/15", "网络设备基准测试（RFC 2544）"),
    ("198.51.100.0/24", "文档示例（TEST-NET-2，RFC 5737）"),
    ("203.0.113.0/24", "文档示例（TEST-NET-3，RFC 5737）"),
    ("224.0.0.0/4", "组播地址（Multicast）"),
    ("240.0.0.0/4", "保留地址（Reserved，供未来使用）"),
    ("255.255.255.255/32", "受限广播地址"),
]

SPECIAL_RANGES_V6 = [
    ("::/128", "未指定地址（Unspecified）"),
    ("::1/128", "环回地址（Loopback）"),
    ("::ffff:0:0/96", "IPv4 映射地址（IPv4-mapped）"),
    ("64:ff9b::/96", "NAT64 知名前缀（RFC 6052）"),
    ("64:ff9b:1::/48", "本地 NAT64 前缀（RFC 8215）"),
    ("100::/64", "丢弃前缀（Discard-Only，RFC 6666）"),
    ("2001::/32", "Teredo 隧道（RFC 4380）"),
    ("2001:2::/48", "基准测试（Benchmarking，RFC 5180）"),
    ("2001:db8::/32", "文档示例（Documentation，RFC 3849）"),
    ("2001:10::/28", "ORCHID（已废弃，RFC 4843）"),
    ("2001:20::/28", "ORCHIDv2（RFC 7343）"),
    ("2002::/16", "6to4 隧道（RFC 3056）"),
    ("fc00::/7", "唯一本地地址（ULA，RFC 4193）"),
    ("fe80::/10", "链路本地地址（Link-Local）"),
    ("fec0::/10", "站点本地地址（已废弃，RFC 3879）"),
    ("ff00::/8", "组播地址（Multicast）"),
]

NETS4 = [(cidr, ipaddress.ip_network(cidr)) for cidr in CF_CIDRS_V4]
NETS6 = [(cidr, ipaddress.ip_network(cidr)) for cidr in CF_CIDRS_V6]
SPECIAL4 = [(cidr, ipaddress.ip_network(cidr), label) for cidr, label in SPECIAL_RANGES_V4]
SPECIAL6 = [(cidr, ipaddress.ip_network(cidr), label) for cidr, label in SPECIAL_RANGES_V6]

TOTAL_CF_V4 = sum(n.num_addresses for _, n in NETS4)
TOTAL_CF_V6 = sum(n.num_addresses for _, n in NETS6)


def _json_safe(value):
    """把 ipaddress 可能返回的特殊对象转成 JSON 友好的值。"""
    if value is None or isinstance(value, (bool, int, str)):
        return value
    if isinstance(value, (list, tuple)):
        return [_json_safe(v) for v in value]
    return str(value)


def _match_special(addr) -> list:
    table = SPECIAL4 if addr.version == 4 else SPECIAL6
    hits = []
    for cidr, net, label in table:
        if addr in net:
            hits.append({"cidr": cidr, "label": label})
    return hits


def _match_cloudflare(addr):
    """返回 (is_cloudflare, info, matched_cidr)。"""
    nets = NETS4 if addr.version == 4 else NETS6
    for cidr, net in nets:
        if addr in net:
            first_int = int(net.network_address)
            last_int = int(net.broadcast_address)
            addr_int = int(addr)
            total = net.num_addresses
            offset = addr_int - first_int
            position = offset + 1
            info = {
                "family": "IPv4" if addr.version == 4 else "IPv6",
                "matched_cidr": cidr,
                "network_address": str(net.network_address),
                "last_address": str(net.broadcast_address),
                "prefix_length": net.prefixlen,
                "total_addresses": str(total),
                "offset_from_first": str(offset),
                "position_in_range": str(position),
                "position_percent": f"{(offset * 100 / total):.8f}%",
            }
            if addr.version == 4:
                info["note"] = "total_addresses 为该 CIDR 全部地址数（含网络地址与广播地址）；仓库 txt 列表按惯例省略这两者。"
            else:
                info["note"] = "IPv6 无广播地址概念，total_addresses 为 2^(128-prefix) 个地址。"
            return True, info, cidr
    return False, None, None


def check_ip(raw_ip: str) -> dict:
    """
    检查单个 IP，返回结构化字典。
    调用者需保证 raw_ip 合法，否则抛出 ValueError。
    """
    if not isinstance(raw_ip, str):
        raise ValueError("IP 必须是字符串")
    raw = raw_ip.strip()
    if not raw:
        raise ValueError("IP 不能为空")
    if (raw.startswith("[") and raw.endswith("]")) or (raw.startswith("<") and raw.endswith(">")):
        raw = raw[1:-1].strip()
    if "/" in raw:
        raise ValueError("看起来是 CIDR 网段；本接口只判断单个 IP，全部网段请访问 /api/v1/ranges")
    if "%" in raw:
        raise ValueError("不支持带区域 ID（%zone）的 IPv6 地址")

    try:
        addr = ipaddress.ip_address(raw)
    except ValueError:
        raise ValueError(f"不是合法的 IPv4 或 IPv6 地址：{raw_ip!r}")

    is_v4 = addr.version == 4
    is_cf, cf_info, matched_cidr = _match_cloudflare(addr)
    specials = _match_special(addr)

    properties = {
        "is_private": addr.is_private,
        "is_global": addr.is_global,
        "is_loopback": addr.is_loopback,
        "is_link_local": addr.is_link_local,
        "is_multicast": addr.is_multicast,
        "is_reserved": addr.is_reserved,
        "is_unspecified": addr.is_unspecified,
    }

    formats = {
        "compressed": addr.compressed,
        "exploded": addr.exploded,
        "integer": str(int(addr)),
        "hex": hex(int(addr)),
        "reverse_pointer": addr.reverse_pointer,
        "cidr": str(ipaddress.ip_network((addr, addr.max_prefixlen))),
    }

    embedded = None
    if not is_v4:
        properties["is_site_local"] = addr.is_site_local
        properties["ipv4_mapped"] = str(addr.ipv4_mapped) if addr.ipv4_mapped else None
        properties["sixtofour"] = str(addr.sixtofour) if addr.sixtofour else None
        if addr.teredo:
            properties["teredo"] = {"server": str(addr.teredo[0]), "client": str(addr.teredo[1])}
        else:
            properties["teredo"] = None
        embedded = {
            "ipv4_mapped": properties["ipv4_mapped"],
            "sixtofour": properties["sixtofour"],
            "teredo": properties["teredo"],
        }
        # 若内嵌了 IPv4，顺便判断该 IPv4 是否属于 Cloudflare
        inner = None
        if addr.ipv4_mapped:
            inner = addr.ipv4_mapped
        elif addr.sixtofour:
            inner = addr.sixtofour
        if inner is not None:
            inner_hit = any(inner in net for _, net in NETS4)
            embedded["embedded_ipv4_is_cloudflare"] = inner_hit
            embedded["embedded_ipv4_cloudflare_cidr"] = next(
                (cidr for cidr, net in NETS4 if inner in net), None
            )

    # 人类可读的一句话结论
    if is_v4:
        if is_cf:
            summary = (
                f"{addr.compressed} 是 Cloudflare IPv4 地址，命中 {matched_cidr}，"
                f"位于该网段第 {cf_info['position_in_range']} 个（共 {cf_info['total_addresses']} 个地址）。"
            )
        else:
            summary = f"{addr.compressed} 不是 Cloudflare IPv4 地址。"
    else:
        if is_cf:
            summary = (
                f"{addr.compressed} 是 Cloudflare IPv6 地址，命中 {matched_cidr}，"
                f"位于该网段第 {cf_info['position_in_range']} 个（共 {cf_info['total_addresses']} 个地址）。"
            )
        else:
            summary = f"{addr.compressed} 不是 Cloudflare IPv6 地址。"

    result = {
        "ok": True,
        "query": raw_ip,
        "input_normalized": raw,
        "normalized": addr.compressed,
        "version": addr.version,
        "family": "IPv4" if is_v4 else "IPv6",
        "is_cloudflare": is_cf,
        "cloudflare": cf_info,
        "special_ranges": specials,
        "properties": properties,
        "formats": formats,
        "embedded": embedded,
        "summary": summary,
    }
    if specials:
        labels = "、".join(s["label"] for s in specials)
        result["summary"] += f" 特殊属性：{labels}。"
    return result


def batch_check(ips) -> dict:
    if not isinstance(ips, list):
        raise ValueError('"ips" 必须是字符串数组')
    if not ips:
        raise ValueError('"ips" 不能为空')
    if len(ips) > MAX_BATCH_IPS:
        raise ValueError(f"一次最多查询 {MAX_BATCH_IPS} 个 IP，当前 {len(ips)} 个")
    results = []
    for item in ips:
        if not isinstance(item, str):
            results.append({
                "ok": False,
                "input": item,
                "error": {"code": "INVALID_TYPE", "message": "数组元素必须是字符串"},
            })
            continue
        try:
            results.append(check_ip(item))
        except ValueError as exc:
            results.append({
                "ok": False,
                "input": item,
                "error": {"code": "INVALID_IP", "message": str(exc)},
            })
    return {
        "ok": True,
        "count": len(results),
        "valid": sum(1 for r in results if r.get("ok")),
        "invalid": sum(1 for r in results if not r.get("ok")),
        "cloudflare": sum(1 for r in results if r.get("is_cloudflare")),
        "results": results,
    }


def api_index() -> dict:
    return {
        "ok": True,
        "name": "All-Cloudflare-IPs API",
        "version": API_VERSION,
        "description": "判断任意 IPv4 / IPv6 是否属于 Cloudflare，并返回该地址的全部可推导属性。",
        "endpoints": [
            {"method": "GET", "path": "/", "description": "本索引"},
            {"method": "GET", "path": "/api/v1/health", "description": "健康检查与数据统计"},
            {"method": "GET", "path": "/api/v1/ranges", "description": "全部 Cloudflare IPv4 / IPv6 网段"},
            {"method": "GET", "path": "/api/v1/check?ip=<IP>", "description": "判断单个 IP"},
            {"method": "GET", "path": "/api/v1/check/<IP>", "description": "判断单个 IP（路径写法）"},
            {"method": "POST", "path": "/api/v1/check", "description": 'JSON 请求体 {"ip": "<IP>"}'},
            {"method": "POST", "path": "/api/v1/check-batch", "description": f'JSON 请求体 {{"ips": [...]}}，最多 {MAX_BATCH_IPS} 个'},
        ],
        "example": "curl 'http://127.0.0.1:8000/api/v1/check?ip=2606:4700::1'",
    }


def ranges_payload() -> dict:
    def dump(nets, family):
        items = []
        for cidr, net in nets:
            items.append({
                "cidr": cidr,
                "family": family,
                "first_address": str(net.network_address),
                "last_address": str(net.broadcast_address),
                "prefix_length": net.prefixlen,
                "total_addresses": str(net.num_addresses),
            })
        return items

    return {
        "ok": True,
        "ipv4": {
            "count": len(NETS4),
            "total_addresses": str(TOTAL_CF_V4),
            "total_usable_lines_in_repo_list": str(TOTAL_CF_V4 - 2 * len(NETS4)),
            "ranges": dump(NETS4, "IPv4"),
        },
        "ipv6": {
            "count": len(NETS6),
            "total_addresses": str(TOTAL_CF_V6),
            "ranges": dump(NETS6, "IPv6"),
        },
    }


def health_payload() -> dict:
    return {
        "ok": True,
        "status": "healthy",
        "service": "All-Cloudflare-IPs API",
        "version": API_VERSION,
        "time_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ipv4_ranges": len(NETS4),
        "ipv4_total_addresses": str(TOTAL_CF_V4),
        "ipv4_usable_lines_in_repo_list": str(TOTAL_CF_V4 - 2 * len(NETS4)),
        "ipv6_ranges": len(NETS6),
        "ipv6_total_addresses": str(TOTAL_CF_V6),
        "python_version": sys.version.split()[0],
    }


class APIError(Exception):
    def __init__(self, status: int, code: str, message: str):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message


class Handler(BaseHTTPRequestHandler):
    server_version = f"CloudflareIPAPI/{API_VERSION}"
    protocol_version = "HTTP/1.1"

    # ---------- helpers ----------
    def _send(self, status: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _err(self, status: int, code: str, message: str, extra: dict | None = None):
        payload = {"ok": False, "error": {"code": code, "message": message}}
        if extra:
            payload.update(extra)
        self._send(status, payload)

    def _read_json_body(self) -> dict:
        length_raw = self.headers.get("Content-Length")
        try:
            length = int(length_raw or 0)
        except ValueError:
            raise APIError(400, "BAD_CONTENT_LENGTH", "Content-Length 无效")
        if length <= 0:
            raise APIError(400, "EMPTY_BODY", "请求体为空，请发送 JSON")
        if length > MAX_BODY_BYTES:
            raise APIError(413, "BODY_TOO_LARGE", f"请求体超过 {MAX_BODY_BYTES} 字节限制")
        data = self.rfile.read(length)
        try:
            payload = json.loads(data.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise APIError(400, "INVALID_JSON", f"请求体不是合法 JSON：{exc}")
        if not isinstance(payload, dict):
            raise APIError(400, "INVALID_JSON", "请求体必须是 JSON 对象")
        return payload

    # ---------- HTTP methods ----------
    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Content-Length", "0")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        try:
            parsed = urlparse(self.path)
            path = parsed.path.rstrip("/") or "/"
            query = parse_qs(parsed.query)

            if path in ("/", "/api", "/api/v1"):
                self._send(200, api_index())
                return
            if path == "/api/v1/health":
                self._send(200, health_payload())
                return
            if path == "/api/v1/ranges":
                self._send(200, ranges_payload())
                return
            if path == "/api/v1/check":
                ips = query.get("ip")
                if not ips or not ips[0].strip():
                    raise APIError(400, "MISSING_IP", "缺少查询参数 ip，例如 /api/v1/check?ip=104.16.132.229")
                try:
                    self._send(200, check_ip(ips[0]))
                except ValueError as exc:
                    raise APIError(400, "INVALID_IP", str(exc))
                return
            if path.startswith("/api/v1/check/"):
                raw = unquote(path[len("/api/v1/check/"):]).strip()
                if not raw:
                    raise APIError(400, "MISSING_IP", "路径中缺少 IP")
                try:
                    self._send(200, check_ip(raw))
                except ValueError as exc:
                    raise APIError(400, "INVALID_IP", str(exc))
                return
            raise APIError(404, "NOT_FOUND", f"未知路径：{path}，可访问 / 查看接口列表")
        except APIError as exc:
            self._err(exc.status, exc.code, exc.message)
        except Exception:
            traceback.print_exc(file=sys.stderr)
            self._err(500, "INTERNAL_ERROR", "服务器内部错误")

    def do_POST(self):
        try:
            parsed = urlparse(self.path)
            path = parsed.path.rstrip("/") or "/"
            if path not in ("/api/v1/check", "/api/v1/check-batch"):
                raise APIError(404, "NOT_FOUND", f"未知路径：{path}，可访问 / 查看接口列表")
            payload = self._read_json_body()

            if path == "/api/v1/check":
                if "ip" not in payload:
                    raise APIError(400, "MISSING_IP", '请求体需要包含 "ip" 字段')
                try:
                    result = check_ip(payload["ip"])
                except ValueError as exc:
                    raise APIError(400, "INVALID_IP", str(exc))
                self._send(200, result)
                return

            if "ips" not in payload:
                raise APIError(400, "MISSING_IPS", '请求体需要包含 "ips" 数组字段')
            try:
                result = batch_check(payload["ips"])
            except ValueError as exc:
                raise APIError(400, "INVALID_REQUEST", str(exc))
            self._send(200, result)
        except APIError as exc:
            self._err(exc.status, exc.code, exc.message)
        except Exception:
            traceback.print_exc(file=sys.stderr)
            self._err(500, "INTERNAL_ERROR", "服务器内部错误")

    def log_message(self, fmt, *args):
        sys.stderr.write("[%s] %s - %s\n" % (
            datetime.now().strftime("%H:%M:%S"), self.address_string(), fmt % args
        ))


def run(host: str, port: int):
    server = ThreadingHTTPServer((host, port), Handler)
    base = f"http://{host}:{port}"
    print(f"All-Cloudflare-IPs API v{API_VERSION} 已启动")
    print(f"  监听地址 : {base}")
    print(f"  接口索引 : {base}/")
    print(f"  单个查询 : {base}/api/v1/check?ip=104.16.132.229")
    print(f"  IPv6 示例: {base}/api/v1/check?ip=2606:4700::1")
    print(f"  全部网段 : {base}/api/v1/ranges")
    print(f"  健康检查 : {base}/api/v1/health")
    print("按 Ctrl+C 停止服务")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n正在停止服务……")
    finally:
        server.server_close()


def main(argv=None):
    parser = argparse.ArgumentParser(description="All-Cloudflare-IPs 本地 IP 判断 API（Python 标准库实现）")
    parser.add_argument("--host", default="127.0.0.1", help="监听地址（默认 127.0.0.1；局域网访问用 0.0.0.0）")
    parser.add_argument("--port", type=int, default=8000, help="监听端口（默认 8000）")
    args = parser.parse_args(argv)
    run(args.host, args.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())
