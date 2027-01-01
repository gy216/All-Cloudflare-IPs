#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_ipv6.py —— 在本地生成 Cloudflare 全部 IPv6 地址的纯文本列表。

⚠️ 强烈警告：
  Cloudflare 官方 7 个 IPv6 网段合计 14 × 2^96 ≈ 1.11 × 10^30 个地址。
  把它们逐个写成文本在物理上不可能完成：
    - 按每行最长 40 字节估算，完整文件约 4.4 × 10^31 字节（约 4.4 × 10^19 TB）；
    - 即使每秒写入 100 万行，也需要约 3.5 × 10^16 年（约 250 万倍宇宙年龄）。
  正常机器上的实际结局只会是磁盘被写满或被中断。
  脚本因此默认做磁盘空间检查，空间不足时直接拒绝运行（除非显式加 --force）。

  推荐用法：
    - 只生成一部分做样本：  python3 generate_ipv6.py --limit 1000000
    - 只生成某个网段：      python3 generate_ipv6.py --cidr 2606:4700::/32 --limit 100000
    - 日常使用请直接下载仓库里的 CIDR 列表（CF IPv6 段列表.txt）做网段匹配。

用法：
  python3 generate_ipv6.py [-o OUTPUT] [--limit N] [--cidr CIDR ...] [--yes] [--force]
"""

import argparse
import ipaddress
import os
import shutil
import sys
import time
from datetime import datetime, timezone

# Cloudflare 官方 IPv6 网段（与仓库内 CF IPv6 段列表.txt 保持一致）
CF_IPV6_CIDRS = [
    "2400:cb00::/32",
    "2606:4700::/32",
    "2803:f800::/32",
    "2405:b500::/32",
    "2405:8100::/32",
    "2a06:98c0::/29",
    "2c0f:f248::/32",
]

# 每行最长 39 个字符（8 段 × 4 位十六进制 + 7 个冒号）+ 1 个换行符
MAX_BYTES_PER_LINE = 40
# 每秒百万行的假设，仅用于估算耗时
LINES_PER_SECOND_ASSUMPTION = 1_000_000
# 宇宙年龄（年），用于对比耗时
UNIVERSE_AGE_YEARS = 1.38e10
BATCH_LINES = 65536


def format_v6(n: int) -> str:
    """将 128 位整数格式化为 8 段 IPv6 字符串（小写、省略前导零、不使用 :: 压缩）。"""
    return ":".join(
        f"{(n >> shift) & 0xFFFF:x}"
        for shift in (112, 96, 80, 64, 48, 32, 16, 0)
    )


def human_bytes(n: int) -> str:
    """把字节数格式化为易读单位（基于 1024）。"""
    units = ["B", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB", "RB", "QB"]
    value = float(n)
    idx = 0
    while value >= 1024 and idx < len(units) - 1:
        value /= 1024
        idx += 1
    return f"{value:,.2f} {units[idx]}"


def human_years(seconds: float) -> str:
    """把秒数换算为「年」的描述。"""
    years = seconds / (365.25 * 86400)
    return f"{years:,.0f} 年（约 {years / UNIVERSE_AGE_YEARS:,.0f} 倍宇宙年龄）"


def parse_args():
    parser = argparse.ArgumentParser(
        description="在本地生成 Cloudflare IPv6 地址的纯文本列表（完整生成几乎不可能完成，请谨慎使用）。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "示例：\n"
            "  python3 generate_ipv6.py --limit 1000000\n"
            "  python3 generate_ipv6.py --cidr 2606:4700::/32 --limit 100000 -o 2606-sample.txt\n"
            "  python3 generate_ipv6.py --help\n"
        ),
    )
    parser.add_argument(
        "-o", "--output",
        default="CF IPv6 段上所有的 ip.txt",
        help="输出文件路径（默认：CF IPv6 段上所有的 ip.txt）",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        metavar="N",
        help="最多生成前 N 个地址（强烈建议设置；不设置表示生成全部，几乎不可能完成）",
    )
    parser.add_argument(
        "--cidr",
        action="append",
        default=None,
        metavar="CIDR",
        help="只生成指定网段（可重复指定）。必须是内置的 Cloudflare IPv6 网段之一",
    )
    parser.add_argument(
        "--yes",
        action="store_true",
        help="跳过交互式确认（用于脚本/自动化）",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="即使预计体积超过当前可用磁盘空间也继续写入（风险自负，可能写满磁盘）",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    if args.limit is not None and args.limit <= 0:
        print("错误：--limit 必须是正整数。", file=sys.stderr)
        return 1

    # 选择并校验网段
    selected = CF_IPV6_CIDRS if not args.cidr else args.cidr
    nets = []
    for cidr in selected:
        try:
            net = ipaddress.ip_network(cidr, strict=True)
        except ValueError:
            print(f"错误：无效的 CIDR：{cidr}", file=sys.stderr)
            return 1
        if net.version != 6:
            print(f"错误：{cidr} 不是 IPv6 网段。", file=sys.stderr)
            return 1
        if str(net) not in CF_IPV6_CIDRS:
            print(
                f"错误：{cidr} 不在内置的 Cloudflare IPv6 网段中。\n"
                f"可用网段：{', '.join(CF_IPV6_CIDRS)}",
                file=sys.stderr,
            )
            return 1
        nets.append(net)

    total_available = sum(1 << (128 - n.prefixlen) for n in nets)
    to_write = total_available if args.limit is None else min(total_available, args.limit)

    is_full = args.limit is None
    est_bytes = to_write * MAX_BYTES_PER_LINE
    est_seconds = to_write / LINES_PER_SECOND_ASSUMPTION

    out_path = os.path.abspath(os.path.expanduser(args.output))
    out_dir = os.path.dirname(out_path) or "."
    if not os.path.isdir(out_dir):
        print(f"错误：输出目录不存在：{out_dir}", file=sys.stderr)
        return 1

    free_bytes = shutil.disk_usage(out_dir).free

    print("=" * 72, file=sys.stderr)
    if is_full:
        print("⚠️  警告：你选择了生成【全部】IPv6 地址（未设置 --limit）！", file=sys.stderr)
    else:
        print("ℹ️  将按 --limit 生成部分 IPv6 地址。", file=sys.stderr)
    print(f"  网段数量：{len(nets)}", file=sys.stderr)
    print(f"  本次计划写入：{to_write:,} 行（可选地址共 {total_available:,} 个）", file=sys.stderr)
    print(f"  预计文件大小：约 {est_bytes:,} 字节（{human_bytes(est_bytes)}）", file=sys.stderr)
    print(f"  预计耗时（按每秒 100 万行估算）：{human_years(est_seconds)}", file=sys.stderr)
    print(f"  当前输出目录可用空间：{free_bytes:,} 字节（{human_bytes(free_bytes)}）", file=sys.stderr)
    print(f"  输出文件：{out_path}", file=sys.stderr)
    if is_full:
        print(
            "\n  ⚠️  完整生成全部 IPv6 地址在物理上不可能完成：\n"
            "      全量约 1.11 × 10^30 行、4.4 × 10^31 字节，远超人类现有任何存储总量；\n"
            "      即使每秒写 100 万行也要约 3.5 × 10^16 年。\n"
            "      继续运行只会把磁盘写满或被中断。请优先使用 --limit / --cidr 生成子集，\n"
            "      或直接使用仓库里的 CIDR 列表（CF IPv6 段列表.txt）做网段匹配。",
            file=sys.stderr,
        )
    print("=" * 72, file=sys.stderr)

    # 磁盘空间保护：预计体积超过可用空间时中止
    if est_bytes > free_bytes and not args.force:
        print(
            "\n错误：预计写入体积超过当前可用磁盘空间，已中止，未创建任何文件。\n"
            "  如只想生成一部分，请使用 --limit N（例如 --limit 1000000）或 --cidr 限定网段；\n"
            "  如确实要继续完整写入（极可能写满磁盘），请加 --force 重新运行。",
            file=sys.stderr,
        )
        return 2

    # 交互确认
    if not args.yes:
        if not sys.stdin.isatty():
            print("\n错误：非交互式环境下运行，请加 --yes 以确认。", file=sys.stderr)
            return 1
        print("\n如确认继续（可随时按 Ctrl+C 中断，已写入内容会保留），请输入 YES：", file=sys.stderr)
        try:
            answer = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n已取消。", file=sys.stderr)
            return 130
        if answer != "YES":
            print("未输入 YES，已取消。", file=sys.stderr)
            return 130

    written = 0
    started = time.time()
    last_report = started
    interrupted = False

    try:
        with open(out_path, "w", encoding="utf-8", newline="\n", buffering=1 << 20) as out:
            out.write(
                "# Cloudflare IPv6 全部地址（由 generate_ipv6.py 生成）\n"
                f"# 生成时间（UTC）：{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}\n"
                "# 说明：每行一个 IPv6 地址（8 段十六进制、小写、省略前导零、未使用 :: 压缩）\n"
                "# 本次计划写入行数：{:,}{}\n".format(
                    to_write, "" if is_full else f"（--limit {args.limit}，非完整列表）"
                )
            )

            remaining = to_write
            for net in nets:
                if remaining <= 0:
                    break
                start = int(net.network_address)
                net_count = 1 << (128 - net.prefixlen)
                take = min(net_count, remaining)
                last = start + take - 1

                out.write(
                    f"\n# {net}  ({net_count} addresses = 2^{128 - net.prefixlen}, "
                    f"{format_v6(start)} ~ {format_v6(int(net.broadcast_address))})\n"
                )
                if take < net_count:
                    out.write(f"# 本次仅生成该网段前 {take:,} 个地址（截至 {format_v6(last)}）\n")

                offset = 0
                while offset < take:
                    stop = min(offset + BATCH_LINES, take)
                    out.write(
                        "".join(format_v6(start + j) + "\n" for j in range(offset, stop))
                    )
                    written += stop - offset
                    offset = stop
                    now = time.time()
                    if now - last_report >= 2.0:
                        elapsed = now - started
                        rate = written / elapsed if elapsed > 0 else 0
                        print(
                            f"\r  已写入 {written:,} 行，速度约 {rate:,.0f} 行/秒（Ctrl+C 中断）",
                            end="", file=sys.stderr, flush=True,
                        )
                        last_report = now
                remaining -= take

    except KeyboardInterrupt:
        interrupted = True
    except OSError as exc:
        print(f"\n错误：写入文件失败：{exc}", file=sys.stderr)
        interrupted = True
    finally:
        elapsed = time.time() - started
        size = os.path.getsize(out_path) if os.path.exists(out_path) else 0
        print(
            f"\n{'已中断' if interrupted else '完成'}："
            f"写入 {written:,} 行，文件 {size:,} 字节（{human_bytes(size)}），"
            f"耗时 {elapsed:,.2f} 秒，输出：{out_path}",
            file=sys.stderr,
        )

    if interrupted:
        return 130
    if is_full and written < total_available:
        print(
            f"提示：完整生成远未完成（{written:,} / {total_available:,}）。"
            "建议改用 --limit 或直接使用 CIDR 列表。",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
