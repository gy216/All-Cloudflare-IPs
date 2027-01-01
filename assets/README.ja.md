> ⚠️ **注意：** この README は AI による翻訳であり、最新の情報が反映されていない場合があります。最新の内容をご利用になる場合は [中国語版 README](../README.md) に切り替えてください。
> <sub>该 README 为 AI 翻译，可能不及时更新，如需使用请切换到中文。</sub>

<div align="center">
  <img src="../assets/banner.svg" alt="All-Cloudflare-IPs —— Cloudflare 公式 IPv4 / IPv6 網段の完全版" width="100%">
</div>

<p align="center">
  <img src="../assets/badge-ipv4.svg" alt="IPv4：15 個の網段・1,524,706 個の IP">
  <img src="../assets/badge-ipv6.svg" alt="IPv6：7 個の網段・1.11×10³⁰ 個のアドレス">
  <img src="../assets/badge-license.svg" alt="コードライセンス：MITNC-1.1">
  <img src="../assets/badge-data.svg" alt="データライセンス：CC BY-SA 4.0">
  <img src="../assets/badge-docs.svg" alt="ドキュメントライセンス：CC BY 4.0">
  <img src="../assets/badge-deps.svg" alt="外部依存：0">
</p>

<p align="center">
  <b>Cloudflare 公式 IPv4 / IPv6 網段の完全版</b> · オフラインで検索可能 · 複数形式でパッケージ化 · 依存ゼロ · 遊べるチェックページとローカル API 付き
</p>

<p align="center">
  🌐 <a href="../README.md">简体中文</a> · <a href="README.en.md">English</a> · <b>日本語</b>
</p>

> データスナップショット：2027-01-02　|　IPv4 と IPv6 を収録　|　学習・技術参考のためのもので、Cloudflare 公式プロジェクトではありません

## 🚀 クイックスタート

1. **IPv4 アドレス一覧がほしいだけ** → TXT の直リンクを開くだけ：[CF IPv4 段列表.txt](https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt)（約 21 MB。大きい場合は同じフォルダの xz / zip / 7z 圧縮版をどうぞ）。
2. **ローカル API を作りたい** → [ローカル API チュートリアル](#api-tutorial) へ：`python3 api.py` のワンコマンドで起動し、IP が Cloudflare かどうかと、ローカルで導出できるすべての属性を返します。
3. **すべての IPv6 アドレスを取得したい** → それは不可能です。[なぜすべての IPv6 アドレスを取得できない？](#ipv6-why) を参照（約 1.11 × 10³⁰ 個、txt にすると約 4.4 × 10³¹ バイト）。
4. **ある IP が Cloudflare かだけ知りたい** → `IP 段查询.html` をダウンロードしてブラウザでダブルクリックするだけ。オフラインで IPv4 / IPv6 を入力して検索できます。詳しくは [Web チェックツール](#web-check) を参照。
5. **IPv6 の網段一覧だけほしい** → [CF IPv6 段列表.txt](https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt) を直接開く（CIDR 7 行、967 B）。
6. **ある IP がどのデータセンターか知りたい** → IP だけでは判別できません。理由と調べ方は [この IP はどのデータセンター？](#colo-check) を参照。
7. **IPv6 アドレスのサンプルを自分で生成したい** → `python3 generate_ipv6.py --limit 1000000` を実行（必ず `--limit` を付けること。全体生成は不可能なので [警告](#ipv6-why) を参照）。

## ✨ これは何？

このリポジトリは **Cloudflare 公式の IPv4 / IPv6 網段データ** を収録しています：IPv4 は **15 個の CIDR 網段、1,524,706 個の利用可能 IP**、IPv6 は **7 個の CIDR 網段（約 1.11 × 10³⁰ 個のアドレス）**。txt と xz / zip / 7z の圧縮パッケージに加えて、単一ファイルのオフライン Web チェックツールと、IPv6 の膨大さをネタにした解説も同梱しています。

## 🎁 リポジトリの内容

| パス | サイズ | 説明 |
| --- | --- | --- |
| `IP 段查询.html` | 約 17 KB | 単一ファイルの Web ツール。IPv4 または IPv6 を入力すると Cloudflare 公式網段かどうかを判定。完全ローカル計算でアップロードなし |
| `IP 段列表/IPv4/CF IPv4 段列表.txt` | 21 MB | IPv4 プレーンテキスト完全一覧（1,524,706 個の IP、コメントと空行込みで 1,524,736 行） |
| `IP 段列表/IPv4/CF IPv4 段列表.txt.xz` | 373 KB | 同じ IPv4 txt の xz 圧縮版（展開すると `.txt`） |
| `IP 段列表/IPv4/CF IPv4 段列表.zip` | 2.9 MB | 同じ IPv4 txt の zip 圧縮版 |
| `IP 段列表/IPv4/CF IPv4 段列表.7z` | 395 KB | 同じ IPv4 txt の 7z 圧縮版（圧縮率最高） |
| `IP 段列表/IPv6/CF IPv6 段列表.txt` | 967 B | IPv6 網段一覧（7 個の CIDR、件数と範囲のコメント付き） |
| `IP 段列表/IPv6/CF IPv6 段列表.txt.xz` | 260 B | 同じ IPv6 txt の xz 圧縮版 |
| `IP 段列表/IPv6/CF IPv6 段列表.zip` | 413 B | 同じ IPv6 txt の zip 圧縮版 |
| `IP 段列表/IPv6/CF IPv6 段列表.7z` | 342 B | 同じ IPv6 txt の 7z 圧縮版 |
| `generate_ipv6.py` | 約 12 KB | IPv6 網段を 1 アドレスずつローカルで展開する Python スクリプト（全体生成は天文学的な規模。まず下の警告を参照） |
| `api.py` | 約 21 KB | ローカル IP 判定 HTTP API（標準ライブラリのみ）。Cloudflare 所属、該当網段、アドレスの導出可能な全属性を返す |
| `assets/` | 約 320 KB | README 用のバナー、バッジ、技術スタック図、チェックページのプレビュー画像、翻訳 README |
| `LICENSE` | 9 KB | MITNC-1.1（MIT + No Capture License）ライセンス全文。コードに適用（ライセンス範囲の注記付き） |
| `LICENSE-DATA` | 21 KB | CC BY-SA 4.0 の全文（自分で生成した TXT は自分のものという注記付き）。`IP 段列表/` 配下のデータファイルに適用 |
| `LICENSE-DOCS` | 19 KB | CC BY 4.0 の全文。README と `assets/` 配下のドキュメント・図版に適用 |

同一 IP バージョンの 4 ファイルは内容が完全に同一です。必要な形式を 1 つ選んでダウンロードしてください。**同じディレクトリに複数展開しないでください**（同名ファイルが上書きされます）。

## 🖼️ チェックページのプレビュー

<p align="center">
  <img src="../assets/preview.png" alt="IP 段查询ページのスクリーンショット：2606:4700::1 を入力すると「Cloudflare IPv6 である」と一致した網段が表示される" width="600">
</p>

`IP 段查询.html` をダウンロードし、ブラウザでダブルクリックして開くだけ：任意の IPv4 / IPv6 を入力すると、Cloudflare に属するか、どの網段にヒットしたか、網段内の何番目かを即座に表示します。**チェックはすべてローカルで完結し、アップロードも通信も不要、フロントエンドライブラリも使いません。**

## 🧪 技術スタック

<p align="center">
  <img src="../assets/tech-stack.svg" alt="技術スタック：HTML/CSS/JS、Python 3 標準ライブラリ、xz/zip/7z、Markdown、Git と GitHub" width="100%">
</p>

- **チェックページ**：HTML + CSS + 素の JavaScript のみ。フレームワークなし、ビルド手順なし、`node_modules` なし、1 ファイル 17 KB。
- **生成スクリプト**：`generate_ipv6.py` は Python 3 標準ライブラリのみ使用（`ipaddress`、`argparse`、`shutil` など）。
- **ローカル API**：`api.py` も標準ライブラリのみ（`http.server` / `ThreadingHTTPServer`）。Flask / FastAPI 不要、ワンコマンドでリポジトリが IP 検索サービスになります。
- **データパッケージ**：同じ txt を xz、zip、7z の 3 形式で提供。最小はわずか 260 B（IPv6）/ 373 KB（IPv4）。
- **ドキュメント**：Markdown + 手書き SVG イラスト。外部画像ホスト不要で、オフラインでも完全に表示できます。

## 📦 データ概要

| 項目 | 値 |
| --- | --- |
| IPv4 網段数 | 15 |
| IPv4 網段の総アドレス数 | 1,524,736 |
| IPv4 利用可能 IP 行数（各網段のネットワークアドレスとブロードキャストアドレスを除外） | 1,524,706 |
| IPv6 網段数 | 7 |
| IPv6 総アドレス数 | 1,109,194,275,199,700,726,309,615,304,704（14 × 2⁹⁶ ≈ 1.11 × 10³⁰） |
| IPv4 リストサイズ | 約 21 MB（プレーンテキスト） |
| IPv6 リストサイズ | 967 B（プレーンテキスト、CIDR 形式） |

### IPv4（15 網段、合計 1,524,706 個の利用可能 IP）

| CIDR | IP 数 | 範囲 |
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

### IPv6（7 網段、合計 14 × 2⁹⁶ ≈ 1.11 × 10³⁰ 個のアドレス）

| CIDR | アドレス数 | 範囲 |
| --- | ---: | --- |
| `2400:cb00::/32` | 2⁹⁶ | 2400:cb00:: – 2400:cb00:ffff:ffff:ffff:ffff:ffff:ffff |
| `2606:4700::/32` | 2⁹⁶ | 2606:4700:: – 2606:4700:ffff:ffff:ffff:ffff:ffff:ffff |
| `2803:f800::/32` | 2⁹⁶ | 2803:f800:: – 2803:f800:ffff:ffff:ffff:ffff:ffff:ffff |
| `2405:b500::/32` | 2⁹⁶ | 2405:b500:: – 2405:b500:ffff:ffff:ffff:ffff:ffff:ffff |
| `2405:8100::/32` | 2⁹⁶ | 2405:8100:: – 2405:8100:ffff:ffff:ffff:ffff:ffff:ffff |
| `2a06:98c0::/29` | 2⁹⁹ | 2a06:98c0:: – 2a06:98c7:ffff:ffff:ffff:ffff:ffff:ffff |
| `2c0f:f248::/32` | 2⁹⁶ | 2c0f:f248:: – 2c0f:f248:ffff:ffff:ffff:ffff:ffff:ffff |

<a name="colo-check"></a>

## 🏢 この IP はどのデータセンター？——IP だけでは判別できません

> **結論：1 つの IP から、それがどのデータセンターに属するかは判断できません。** このリポジトリの網段一覧でわかるのは「この IP は Cloudflare に属する」ことだけで、どの都市・どの建物かはわかりません。同じ Cloudflare IP でも、ネットワークや時間によって処理されるデータセンターが全く異なることがあります。

<p align="center">
  <img src="../assets/anycast.svg" alt="Anycast と BGP の図：同じ IP プレフィックスを世界中の複数データセンターが同時に広告し、クライアントのリクエストは BGP でいずれかのデータセンターへルーティングされる" width="100%">
</p>

### なぜ判断できないのか？Anycast + BGP

- Cloudflare は **Anycast** ネットワークを採用しています：同じ IP プレフィックス（例：`104.16.0.0/13`）が、世界中の多数のエッジデータセンターから**同時に BGP で広告**されます。「1 つの IP が特定のマシン / データセンターに固定されている」のではなく、「同じ IP が多くのデータセンターで受けられる」状態です。正確には、1 台のマシンが多くの IP を持つというより、多くのマシンが同じ IP 群を同時に広告しています。
- リクエストがどのデータセンターに向かうかは、ISP が **BGP ルーティング** に基づいて選びます。通常はネットワーク的に最も近い / 最適なノードですが、ISP の相互接続やピアリング、輻輳、Cloudflare のトラフィックエンジニアリングの影響を受け、**地理的に最も近いとは限らず**、県や国をまたぐこともあります。
- したがって「IP → データセンター」に固定の対応関係はありません。同じ IP でもユーザーや時間によって処理するデータセンターが変わり、1 つのデータセンターが多数の Cloudflare IP を処理します。このリポジトリが IP ごとにデータセンターを記録できない（する必要もない）のはこのためです。

### では、今回自分がどのデータセンターに届いたかはどう調べる？

調べられるのは「**今回のリクエスト**を処理したデータセンター」であり、IP の固定の所属先ではありません：

1. Cloudflare でプロキシされた任意のドメインの `/cdn-cgi/trace` にアクセスします：
   ```bash
   curl -s https://www.cloudflare.com/cdn-cgi/trace | grep colo
   # 出力例：colo=LAX
   ```
   自分の Cloudflare ドメインに置き換えても構いません：`https://あなたのドメイン/cdn-cgi/trace`。返却される `colo=` の後ろが**3 文字のデータセンターコード**で、IATA 空港コードが使われています。
2. またはレスポンスヘッダーの `cf-ray` を確認します。末尾の 3 文字が同じデータセンターコードです：
   ```bash
   curl -sI https://www.cloudflare.com | grep cf-ray
   # 出力例：cf-ray: 8a1b2c3d4e5f6a7b-LAX
   ```
3. その 3 文字コードを検索（IATA 空港コード表、Wikipedia、検索エンジンなど）すれば、対応する都市 / 地域がわかります。よくある例：

   | colo コード | 空港 / 地域 |
   | --- | --- |
   | `SJC` | アメリカ・サンノゼ（San Jose） |
   | `LAX` | アメリカ・ロサンゼルス（Los Angeles） |
   | `HKG` | 中国香港（Hong Kong） |
   | `NRT` | 日本・東京成田（Narita） |
   | `SIN` | シンガポール（Singapore） |
   | `FRA` | ドイツ・フランクフルト（Frankfurt） |
   | `LHR` | イギリス・ロンドン・ヒースロー（London Heathrow） |

> 注意：`colo` は**今回**あなたのネットワークからルーティングされたデータセンターを表すだけで、ネットワークや時間帯が変われば変化します（同じユーザーの連続リクエストでも別のデータセンターになることがあります）。Cloudflare は通常のサイトを特定のデータセンターに固定する機能を提供していません。また `trace` が返す `ip=` は自分の出口 IP であり、検索対象の IP ではありません。`api.py` にもデータセンターのフィールドはありません。IP 自体からは本当に算出できないからです。

## 📄 データ形式

### IPv4：アドレスを 1 つずつ列挙

ファイルは網段ごとにまとめられています。各網段の前には `#` コメント行があり、CIDR・IP 数・開始 / 終了アドレスが書かれています。網段の間は空行で区切られ、それ以外の各行が 1 つの IPv4 アドレスです（数値の昇順）。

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

`#` で始まる行と空行をスキップすれば、純粋な IPv4 一覧が得られます。

### IPv6：CIDR 網段として列挙

IPv6 は 1 つの `/32` 網段だけで 2⁹⁶ ≈ 7.9 × 10²⁸ 個のアドレスを含み、**全アドレスを 1 つずつ列挙することは保存の面でも利用の面でも不可能**です（すべての IPv6 アドレスを書き出すのに必要な容量は宇宙の原子数よりはるかに大きい）。そのため IPv6 は IPv4 と同じコメント形式を保ちつつ、データ行が CIDR 網段になっています（全 7 行）。ファイアウォール、ルーティング、プロキシ設定、プログラムのマッチングにそのまま使えます。

```text

# 2400:cb00::/32  (79228162514264337593543950336 addresses = 2^96, 2400:cb00:: ~ 2400:cb00:ffff:ffff:ffff:ffff:ffff:ffff)
2400:cb00::/32

# 2606:4700::/32  (79228162514264337593543950336 addresses = 2^96, 2606:4700:: ~ 2606:4700:ffff:ffff:ffff:ffff:ffff:ffff)
2606:4700::/32
...
```

どうしても IPv6 アドレスを** 1 つずつ展開**した txt をローカルで作りたい場合は、リポジトリ直下の `generate_ipv6.py` を使えますが、必ず下の第 5 節「すべての IPv6 アドレスを含む txt を生成する」の警告を読んでください。

## 🚀 使い方

<a name="web-check"></a>

### 1. Web チェックツール（一番簡単）

`IP 段查询.html` をダウンロードし、ブラウザで開きます（ダブルクリックだけでサーバー不要）：

```bash
curl -L -o ip-check.html "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E6%9F%A5%E8%AF%A2.html"
# Windows は start ip-check.html、macOS は open ip-check.html
```

- 任意の IPv4 / IPv6（例：`104.16.132.229`、`2606:4700::1`）を入力するか「ランダム例」をクリックすると、Cloudflare に属するか、アドレス種別、一致した網段、網段の範囲と位置を表示します。
- 「自分の IPv4 を検出」は `https://4.ipw.cn` で現在のグローバル IPv4 を取得し、「自分の IPv6 を検出」は `https://6.ipw.cn` で IPv6 を取得します（ローカルネットワークの IPv6 対応が必要。失敗時は手入力可）。
- ツールには IPv4 15 網段と IPv6 7 網段が内蔵され、チェックは完全にローカルで行われます。ページ下部に全ての IPv4 / IPv6 網段が表示されます。

<a name="api-tutorial"></a>

### 2. ローカル API サービス（Python、依存ゼロ）

`api.py` は Python 3 標準ライブラリ（`http.server`）だけで動く、すぐ使える HTTP API です。Flask / FastAPI などのインストールは不要です。起動すると、任意の IP が Cloudflare に属するかを判定し、そのアドレスからローカルで導出できる情報をすべて返します：

```bash
python3 api.py                             # 既定では http://127.0.0.1:8000 で待ち受け
python3 api.py --host 0.0.0.0 --port 9000   # LAN に公開 / ポート変更
```

| メソッドとパス | 説明 |
| --- | --- |
| `GET /` | API インデックスとエンドポイント一覧 |
| `GET /api/v1/health` | ヘルスチェックとデータ統計 |
| `GET /api/v1/ranges` | 全 IPv4 / IPv6 網段、総アドレス数、開始 / 終了アドレス |
| `GET /api/v1/check?ip=<IP>` | 単一 IP を判定（`/api/v1/check/<IP>` のパス形式も可） |
| `POST /api/v1/check` | JSON：`{"ip": "2606:4700::1"}` |
| `POST /api/v1/check-batch` | JSON：`{"ips": ["104.16.0.1", "8.8.8.8"]}`、1 回最大 1000 件 |

```bash
# IPv4 を判定
curl -s 'http://127.0.0.1:8000/api/v1/check?ip=104.16.132.229'

# IPv6 を判定
curl -s 'http://127.0.0.1:8000/api/v1/check?ip=2606:4700::1'

# 一括判定
curl -s -X POST 'http://127.0.0.1:8000/api/v1/check-batch' \
  -H 'Content-Type: application/json' \
  -d '{"ips": ["104.16.0.1", "8.8.8.8", "2606:4700::1"]}'
```

返却される JSON（抜粋。実際にはさらに多くのフィールドがあり、`summary` は中国語です）：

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

「Cloudflare かどうか」に加えて、IP から判断できることをできる限り返します：

- **所属と位置**：Cloudflare か（IPv4 / IPv6）、一致した CIDR、網段の開始 / 終了、プレフィックス長、総アドレス数、オフセットと位置、百分率；
- **アドレス形式**：圧縮 / 完全展開、10 進整数、16 進、逆引きポインタ（`in-addr.arpa` / `ip6.arpa`）、`/32` や `/128` 形式；
- **標準属性**：プライベート、グローバル、ループバック、リンクローカル、マルチキャスト、予約、未指定、サイトローカルなど；
- **特殊網段の判定**：RFC 1918 プライベート、CGNAT、ループバック、リンクローカル、ドキュメント用（TEST-NET-1/2/3、`2001:db8::/32`）、ベンチマーク、6to4、Teredo、NAT64、ULA、マルチキャストなど。複数該当する場合も返します；
- **IPv6 に埋め込まれた IPv4**：`IPv4-mapped`、`6to4`、`Teredo` から埋め込み IPv4 を取り出し、その IPv4 が Cloudflare に属するかも判定；
- **エラー処理**：不正な IP、空パラメータ、CIDR 網段、`%zone` 付きアドレス、不正 JSON、巨大なリクエストは明確なエラーコードと中国語メッセージを返します。全レスポンスに CORS ヘッダー付きで、ブラウザから直接呼び出せます。

> ヒント：API は既定で `127.0.0.1` のみ待ち受けます（ローカル専用）。LAN 内の他端末から使う場合のみ `--host 0.0.0.0` を明示的に指定してください。

### 3. コマンドラインで IP リストをダウンロード

以下のパスは中国語と空白を含むため URL エンコード済みです。そのままコピーして実行できます：

```bash
# IPv4 プレーンテキスト（約 21 MB、プログラム処理向き）
curl -L -o cf-ips.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

# IPv4 圧縮版（いずれか 1 つ、サイズはぐっと小さい）
curl -L -o cf-ips.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt.xz"
curl -L -o cf-ips.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.zip"
curl -L -o cf-ips.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv4/CF%20IPv4%20%E6%AE%B5%E5%88%97%E8%A1%A8.7z"

# IPv6 網段一覧（プレーンテキスト）
curl -L -o cf-ipv6.txt "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt"

# IPv6 圧縮版（いずれか 1 つ）
curl -L -o cf-ipv6.txt.xz  "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.txt.xz"
curl -L -o cf-ipv6.zip    "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.zip"
curl -L -o cf-ipv6.7z     "https://raw.githubusercontent.com/gy216/All-Cloudflare-IPs/main/IP%20%E6%AE%B5%E5%88%97%E8%A1%A8/IPv6/CF%20IPv6%20%E6%AE%B5%E5%88%97%E8%A1%A8.7z"
```

`wget` でも可能ですし、リポジトリの Web 画面でファイルを開き右上の **Download raw file** をクリックしても取得できます（IPv4 の大きなファイルはブラウザでプレビューできないのが正常です）。

### 4. 展開

```bash
xz -d cf-ips.txt.xz        # cf-ips.txt が得られる
unzip cf-ips.zip           # 「CF IPv4 段列表.txt」が得られる
7z x cf-ips.7z             # 「CF IPv4 段列表.txt」が得られる（p7zip-full / 7-Zip が必要）
```

IPv6 の圧縮ファイルも同じで、展開すると `CF IPv6 段列表.txt` が得られます。`IP 段列表/` は `IPv4/` と `IPv6/` のサブフォルダに分かれており、同名ファイルの 4 形式は内容が完全に一致します。

### 5. ⚠️ 「すべての IPv6 アドレス」を含む txt の生成（細心の注意を）

リポジトリ直下の `generate_ipv6.py`（Python 3 標準ライブラリのみ）は、IPv6 網段を** 1 アドレスずつ**プレーンテキストに展開します。既定の出力は `CF IPv6 段上所有的 ip.txt` で、1 行に 1 つの IPv6 アドレス（8 桁の 16 進グループ、小文字、先頭ゼロ省略、`::` 圧縮なし、`ipaddress` などでそのまま解釈可能）です。

> **⚠️ 重要な警告：すべての IPv6 アドレスを完全に生成するのは物理的に不可能です**
>
> Cloudflare の 7 つの IPv6 網段は合計 **1,109,194,275,199,700,726,309,615,304,704 ≈ 1.11 × 10³⁰** 個のアドレスを持ちます：
>
> - 1 行最大 40 バイトで見積もると、完全なファイルは約 **4.4 × 10³¹ バイト**（約 4.4 × 10¹⁹ TB）で、人類が持つどのストレージ総量もはるかに超えます；
> - 毎秒 100 万行書き込めても約 **3.5 × 10¹⁶ 年**（宇宙の年齢の約 250 万倍）かかります；
> - 実際に走らせてもディスクが埋まるか途中で中断されるだけで、**「完了」には永遠に到達しません**。
>
> スクリプトには保護機能があります：まず空き容量を確認し、見積もりが空き容量を超えればファイルを作らずに中止します。完全モードは `--force` を明示し、対話で `YES` を手入力した場合のみ書き込みを開始します。**メインディスクや本番マシンで完全生成を試さないでください。**

日常的には `--limit` か `--cidr` で必要なサブセットだけを生成してください（高速でサイズも抑えられます）：

```bash
# 先頭 100 万個の IPv6 アドレスを生成（約 25 MB、数秒で完了）
python3 generate_ipv6.py --limit 1000000

# 2606:4700::/32 網段の先頭 10 万個だけを指定ファイルへ
python3 generate_ipv6.py --cidr 2606:4700::/32 --limit 100000 -o 2606-sample.txt

# すべての引数を表示
python3 generate_ipv6.py --help
```

| 引数 | 説明 |
| --- | --- |
| `-o, --output PATH` | 出力ファイルパス。既定は `CF IPv6 段上所有的 ip.txt` |
| `--limit N` | 先頭 N 個まで生成（**強く推奨**；未指定 = 全部生成で、ほぼ達成不可能） |
| `--cidr CIDR` | 内蔵の Cloudflare IPv6 網段 1 つだけを生成。複数指定可 |
| `--yes` | 対話確認をスキップ（スクリプト / 自動化用） |
| `--force` | 空き容量の保護を無視して書き込みを続行（自己責任、ディスクを満杯にする恐れ） |

- 既定では（`--limit` 時も）ターミナルで `YES` の入力を求められます。スクリプト / 自動化では `--yes` を付けてください。
- ストリーミング書き込みでメモリを大量に使いません。実行中に `Ctrl+C` で中断でき、書き込んだ内容は保持されます。ターミナルには行数、ファイルサイズ、出力先が表示されます。
- 既定の出力ファイル名は `CF IPv6 段上所有的 ip.txt`（1 アドレスずつ展開した完全 IPv6 ファイルで、リポジトリの CIDR 形式 `CF IPv6 段列表.txt` とは区別）。リポジトリはこの完全ファイルを**含みません**（サイズの理由と、生成し終わらないため）。ローカルでスクリプトを実行して得るしかありません。
- リポジトリが直接提供する `CF IPv6 段列表.txt` は 7 行の CIDR 一覧のままです。網段マッチング、ファイアウォール許可、IP 所属判定にはこちらを優先してください。1 アドレスずつ生成する必要はありません。

### 6. よく使うレシピ

```bash
# IPv4：コメント行と空行を除去し、1,524,706 行の純粋な IP 一覧を得る
grep -v '^#' cf-ips.txt | grep -v '^$' > cf-ips-clean.txt

# IPv4：ランダムに 1 個取得
grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1

# IPv4：先頭 100 個の IP
grep -v '^#' cf-ips.txt | grep -v '^$' | head -n 100

# IPv4 が一覧にあるか（行の完全一致）
grep -qxF '104.16.132.229' cf-ips.txt && echo "Cloudflare IP" || echo "Not in list"

# IPv6：すべての CIDR を取り出す（全 7 行）
grep -v '^#' cf-ipv6.txt | grep -v '^$'

# IPv6 が Cloudflare に属するか（CIDR を 1 行ずつ照合、全展開不要）
IP6='2606:4700::1'
grep -v '^#' cf-ipv6.txt | grep -v '^$' | while read -r net; do
  python3 -c "import ipaddress,sys; sys.exit(0 if ipaddress.ip_address('$IP6') in ipaddress.ip_network('$net') else 1)" && echo "matched $net"
done
```

### 7. Python サンプル：ダウンロード、サンプリング、判定（IPv4 / IPv6）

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

# IPv4：1 アドレスずつの一覧、ランダムサンプリングに最適
ips = load_lines(URL_V4)
print(f"IPv4 total {len(ips)} IPs, sample: {random.sample(ips, 5)}")

# IPv6：CIDR 一覧、全 7 網段
cidrs6 = load_lines(URL_V6)
nets6 = [ipaddress.ip_network(c) for c in cidrs6]
print(f"IPv6 total {len(nets6)} ranges: {cidrs6}")

# Cloudflare 所属判定（IPv4 は CIDR で照合、150 万行の走査よりずっと高速）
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

### 8. ある IP への接続性テスト

IP を 1 つ選び、`curl --resolve` で指定ドメインをその IP に向けて TLS ハンドシェイクできるか確認します（結果は地域、 ISP、その IP の現状に依存します）：

```bash
# IPv4
IP=$(grep -v '^#' cf-ips.txt | grep -v '^$' | shuf -n 1)
curl -sI --max-time 5 --resolve cloudflare.com:443:$IP https://cloudflare.com | head -n 1

# IPv6：網段内からランダムに 1 つ（例：2606:4700::/32 内）
IP6=$(python3 -c "import ipaddress,random; n=ipaddress.ip_network('2606:4700::/32'); print(ipaddress.ip_address(n.network_address + random.randrange(1, 1<<32)))")
curl -6 -sI --max-time 5 --resolve cloudflare.com:443:[$IP6] https://cloudflare.com | head -n 1
```

## 🎉 小ネタ

- ネタ 1：`IP 段查询.html` はわずか 17 KB なのに、IPv4 / IPv6 デュアルスタックの CIDR マッチングと 128 ビット BigInt 計算を内蔵。サードパーティライブラリはゼロ。
- ネタ 2：`api.py` も単一ファイル・標準ライブラリのみ。`python3 api.py` でリポジトリがローカル IP 検索サービスに変わります。
- ネタ 3：IPv6 の総アドレス数は、世界 80 億人に 1 人あたり約 **1.39 × 10²⁰** 個ずつ配れる量です。
- ネタ 4：`generate_ipv6.py --limit 1000000` は数秒で終わりますが、「完全生成」は宇宙の年齢の 250 万倍かかります——試さないでください。

<a name="ipv6-why"></a>

## 🔬 なぜすべての IPv6 アドレスを取得できない？——IPv6 はどれくらい大きい？

<p align="center">
  <img src="../assets/ipv6-scale.svg" alt="IPv6 の規模比較：IPv4 は約 43 億個、Cloudflare IPv6 は約 1.11×10^30 個、txt にすると約 4.4×10^31 バイト" width="100%">
</p>

Cloudflare の IPv6 は合計 **1,109,194,275,199,700,726,309,615,304,704** 個のアドレスを持ちます。毎秒 100 万行書き出しても、1 アドレス 1 行にすると約 **3.5 × 10¹⁶ 年**、宇宙の年齢の約 250 万倍かかります。だからこのリポジトリは IPv6 を CIDR 形式で提供し、`generate_ipv6.py` も既定で無制限実行を拒否するのです。手を抜いているのではなく、物理的に不可能なだけです。

## ⚠️ 注意事項

- データは Cloudflare 公式が公開している IPv4 / IPv6 リスト（<https://www.cloudflare.com/ips/>）に基づくもので、学習・技術参考用です。**公式プロジェクトではありません**。Cloudflare は網段を随時変更するため、長期利用時は公式情報と照合してください。
- IPv4 リストは各網段の全ホストアドレス（各網段 `.1` ～ `.254`）を列挙しており、**遅延、パケットロス、可用性のふるい分けは行っていません**。すべてのアドレスがサービス入口として使える保証はなく、ご自身でテストしてください。
- IPv6 網段のアドレス数は天文学的に膨大（合計約 1.11 × 10³⁰ 個）で、**1 アドレスずつ列挙できません**。そのため IPv6 は CIDR 形式で提供しています。実際には網段マッチングを使い、IPv6 網段内の全アドレスが業務用入口として使える保証もありません。1 アドレスずつのサンプルが必要なら `generate_ipv6.py` に `--limit` / `--cidr` を付けて一部だけ生成してください（完全生成は不可能。第 5 節の警告を参照）。
- 一括スキャンや高頻度リクエストは Cloudflare のレート制限を誘発したり、ローカルネットワークに負担をかけたりする恐れがあります。速度を抑えて合法的に利用してください。
- リポジトリ内は 2027-01-02 のデータスナップショットです。公式リストが更新されたら、上の CIDR 表に基づいて再生成してください。

## 📜 ライセンス

本プロジェクトは内容の種類ごとに異なるライセンスを採用しています：

| 内容 | 対象 | ライセンス |
| --- | --- | --- |
| コード | 作者が記述したプログラムソース：`api.py`、`generate_ipv6.py`、`IP 段查询.html` | **MITNC-1.1**（MIT + No Capture License）· [LICENSE](../LICENSE) |
| データ | `IP 段列表/` 配下のすべての IP 網段 TXT ファイルと `.txt.xz` / `.zip` / `.7z` 圧縮ファイル | **CC BY-SA 4.0**（表示-継承 4.0 国際）· [LICENSE-DATA](../LICENSE-DATA) |
| ドキュメント・図版 | `README.md`、および `assets/` 配下のオリジナル図版・バッジ・プレビュー画像・翻訳ドキュメント | **CC BY 4.0**（表示 4.0 国際）· [LICENSE-DOCS](../LICENSE-DOCS) |

### コード：MITNC-1.1

<p>
  <img src="../assets/badge-license.svg" alt="コードライセンス：MITNC-1.1">
</p>

本プロジェクトは **MITNC-1.1（MIT + No Capture License、SPDX：`LicenseRef-MITNC-1.1`）** でライセンスされています。全文は [LICENSE](../LICENSE) を参照：

- MIT ライセンスをベースに、一般ユーザーに無償での使用、コピー、変更、マージ、公開、配布、サブライセンス、販売の権利を認めます；
- **No Capture 排除条項（行為ベースで、特定企業を指名しません）**：ある実体とその支配グループが、公開された第三者作品を用いて汎用または基盤 AI モデルを学習・事後学習・委託学習し、そのモデルやそのファミリー・後継版について次のいずれかに該当する場合、その実体は排除対象になります：
  - **非対称な研究制限**：公開モデルが方針・分類器・能力上限によって、合法的な科学・ソフトウェア・防御的セキュリティ・AI/ML 研究（事前学習、アーキテクチャ、トークナイザー、最適化、スケーリングを含む）を妨げ、または実質的に低下させる一方、内部または特権モデルにはその制限がない；
  - **非対称な VIP ゲート**：汎用フロンティアモデルや能力階層を招待制・任意審査制・政府選定・独占パートナーにのみ提供し、実質的に同等の能力を、実際に取得可能で差別のない公開条件では一般に提供しない；
- 排除は上記実体の該当行為、および該当モデル・サービスをホスト・ファインチューニング・評価・運用・商業配布するクラウド／マーケットプレイス／ホスティング仲介者、または学習・評価データを提供する者に限られます（無関係な製品、オープンソースチーム、非排除の顧客ワークロードは対象外）。セーフハーバーとして、無制限ウェイトの公開、狭義の安全措置、法令・制裁・輸出管理、最長 90 日の非商業プレリリース／レッドチーム期間、厳格に内部のモデル、公表前最長 180 日の学術査読チェックポイント、単一顧客の垂直モデルなどが設けられています。公的に検証可能な是正を 30 日連続で行うと、将来の権利が自動的に回復します；
- 再配布・サブライセンス・派生 Covered Artifact（データセット、合成コーパス、ベンチマーク、微調整済みウェイトを含む）は、著作権表示、ライセンス全文（第 1・2 条）、SPDX 識別子、帰属・権利管理情報を保持し、第 2 条に従う必要があります。第 1 条または第 2 条に違反すると、違反者のライセンスは終了します。

### データ：CC BY-SA 4.0

<p>
  <img src="../assets/badge-data.svg" alt="データライセンス：CC BY-SA 4.0">
</p>

`IP 段列表/` 配下のすべての IP 網段 TXT ファイルおよびその圧縮ファイル（`.txt` / `.txt.xz` / `.zip` / `.7z`）は **CC BY-SA 4.0** でライセンスされています：著作権は著者に留保され、適切なクレジット（リポジトリ名または著者名）の表示、ライセンスへのリンク、変更の有無の明示を条件に、自由に使用・コピー・変更・再配布（商用を含む）できます。変更した派生データを配布する場合は、同じ CC BY-SA 4.0 ライセンスを継続して適用する必要があります。データは Cloudflare 公式が公開している IP 網段リストを整理したもので、利用時は Cloudflare の関連規約に従ってください。

> **CC BY-SA 4.0 に従いたくない場合：** 本リポジトリの Python コード（例：`python3 generate_ipv6.py --limit ...`、または `api.py` 内の CIDR 定数を独自スクリプトで展開）を自分で実行し、ローカルで TXT ファイルを再生成できます——**自分で実行して生成した TXT ファイルは自分のもので、許可は不要、CC BY-SA 4.0 の適用も受けません**。ただしコード自体（`api.py`、`generate_ipv6.py`、`IP 段查询.html` など）は MITNC-1.1 のままなので、コードを使う際は MITNC-1.1 に従ってください。

### ドキュメント・図版：CC BY 4.0

<p>
  <img src="../assets/badge-docs.svg" alt="ドキュメントライセンス：CC BY 4.0">
</p>

`README.md`（`assets/README.en.md`、`assets/README.ja.md` を含む）および `assets/` 配下のオリジナル図版・バッジ・プレビュー画像などのドキュメントは **CC BY 4.0** でライセンスされています：コピー、変更、配布、商用利用が可能ですが、署名（本リポジトリ名またはリンク）を保持し、変更の有無を明示する必要があります。

> 説明：MITNC-1.1 はソースアベイラブル（source-available）のカスタムライセンスであり、OSI 認定のオープンソースライセンスではありません。以前に MIT で公開されたコミット（`f8025fc` より前）は当時の MIT 条項のまま、MITNC-1.0 で公開されたスナップショットは MITNC-1.0 のまま、本コミット以降は MITNC-1.1 が適用されます。

## ⭐ 最後に

このリポジトリがお役に立ったら **Star** をどうぞ——ご安心ください、Star は IPv6 のアドレス空間を消費しません。

<p align="center"><sub>Made with ⚡, SVG, and a healthy respect for 2¹²⁸.</sub></p>
