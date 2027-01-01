"""cssho.dev のページを作る。 python build.py で index.html と ja/index.html を書き出す。

リポジトリを足す時は FEATURED か GROUPS に 1 件足して、作り直す。
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
GH = "https://github.com/cssho/"

T = {
    "en": {
        "title": "cssho — apps, libraries and developer tools",
        "desc": "Open-source work by cssho: Android apps, .NET and Python libraries, VS Code extensions and a badge service.",
        "lead": "I'm an independent developer. I make Android apps, small libraries and tools for other developers, "
                "and publish the source on GitHub. This page lists the public repositories.",
        "featured": "Now",
        "source": "Source",
        "footer": "The source code is on GitHub. See each repository for its license.",
        "other_lang": ("日本語", "/ja/"),
    },
    "ja": {
        "title": "cssho — アプリ、ライブラリ、開発者向けの道具",
        "desc": "cssho が公開しているオープンソース: Android アプリ、.NET と Python のライブラリ、VS Code の拡張機能、バッジのサービス。",
        "lead": "個人で開発をしています。Android アプリ、小さなライブラリ、開発者向けの道具を作り、"
                "ソースコードを GitHub で公開しています。このページは、公開しているリポジトリの一覧です。",
        "featured": "いま作っているもの",
        "source": "ソース",
        "footer": "ソースコードは GitHub にあります。ライセンスは各リポジトリにあります。",
        "other_lang": ("English", "/"),
    },
}

# kind, name, description, tags, links[(label key or text, url)], wide
# name_html は、名前に <wbr> を入れる時だけ書く。
FEATURED = [
    {
        "repo": "Kledotron",
        "name": "KLEDOTRON",
        "kind": {"en": "Android app", "ja": "Android アプリ"},
        "desc": {
            "en": "A semi-modular synthesizer that turns the changes around you into music. Tilt, light, "
                  "Wi-Fi signal and device load become modulation sources, and you patch them to the sound "
                  "by drawing lines with your finger.",
            "ja": "身の回りの変化を音楽に変える、セミモジュラーのシンセサイザー。傾き、明るさ、Wi-Fi の電波、"
                  "端末の負荷がモジュレーションの元になり、指で線を引いて音につなぎます。",
        },
        "tags": ["Kotlin", "Jetpack Compose", "Rust", "GPL-3.0"],
        "links": [({"en": "Website", "ja": "サイト"}, {"en": "https://kledotron.cssho.dev/", "ja": "https://kledotron.cssho.dev/ja/"})],
        "wide": True,
    },
    {
        "repo": "VSMarketplaceBadges",
        "name": "VSMarketplaceBadges",
        "kind": {"en": "Web service", "ja": "Web サービス"},
        "desc": {
            "en": "Badges for Visual Studio Marketplace extensions. It serves an extension's version, installs "
                  "and rating as an image you drop into a README. Running since 2016, first as VSMarketplaceBadge.",
            "ja": "Visual Studio Marketplace の拡張機能のバッジ。バージョン、インストール数、評価を、"
                  "README に貼れる画像で返します。2016 年に VSMarketplaceBadge として始め、今も動かしています。",
        },
        "tags": [".NET 10", "AWS Lambda", "CloudFront", "Terraform"],
        "links": [("vsmarketplacebadges.dev", "https://vsmarketplacebadges.dev")],
        "wide": True,
    },
    {
        "repo": "mimamori-timer",
        "name": {"en": "Mimamori Timer", "ja": "見守りタイマー"},
        "kind": {"en": "Android app", "ja": "Android アプリ"},
        "desc": {
            "en": "A parental control app that limits daily screen time on a child's device. It is made to run "
                  "alongside Google Family Link and keeps the limit in place after a restart.",
            "ja": "子どもの端末の、1 日の利用時間を制限するアプリ。Google ファミリー リンクと一緒に使い、"
                  "端末を再起動した後も制限を保ちます。",
        },
        "tags": ["Java", "Android", "MIT"],
        "links": [],
    },
    {
        "repo": "ZipConvertCustomerBarCode",
        "name": "ZipConvertCustomerBarCode",
        "name_html": "ZipConvertCustomer<wbr>BarCode",  # 折り返す位置
        "kind": {"en": ".NET library", "ja": ".NET ライブラリ"},
        "desc": {
            "en": "Generates Japan Post customer barcodes from a postal code and an address. The demo runs the "
                  "library itself in the browser with WebAssembly.",
            "ja": "郵便番号と住所から、郵便物用のカスタマバーコードを作ります。デモは、このライブラリを "
                  "WebAssembly でそのままブラウザーで動かしています。",
        },
        "tags": ["C#", "NuGet", "WebAssembly", "MIT"],
        "links": [
            ({"en": "Demo", "ja": "デモ"}, "https://cssho.github.io/ZipConvertCustomerBarCode/"),
            ("NuGet", "https://www.nuget.org/packages/ZipConvertCustomerBarCode"),
        ],
    },
    {
        "repo": "md-condition",
        "name": "md-condition",
        "kind": {"en": "Python library", "ja": "Python ライブラリ"},
        "desc": {
            "en": "An extension to Python-Markdown that adds conditional compilation: wrap parts of a document "
                  "in #if / #else / #endif comments and choose what to render with symbols.",
            "ja": "Python-Markdown の拡張。文書の一部を #if / #else / #endif のコメントで囲み、"
                  "シンボルで出力する所を切り替えます。",
        },
        "tags": ["Python", "PyPI"],
        "links": [("PyPI", "https://pypi.org/project/md-condition/")],
    },
]

# (repo, description {en, ja}, stack, year of last update)
GROUPS = [
    ({"en": "Talks", "ja": "発表"}, [
        ("XOGPRedirect", {
            "en": "Slides and a local web service from a lightning talk at VS Code Meetup #28",
            "ja": "VS Code Meetup #28 の LT のスライドと、ローカルで動かす Web サービス"}, "C# · Marp", 2024),
        ("vscode-meetup-lt-20200219", {
            "en": "Slides from VS Code Meetup #3 on using the Marketplace's extension search API",
            "ja": "VS Code Meetup #3 のスライド。Marketplace の拡張機能を検索する API の使い方。"}, "Marp", 2020),
    ]),
    # GitHub でアーカイブしたリポジトリは、ここにまとめる。新しい順。
    ({"en": "Archived", "ja": "アーカイブ済み"}, [
        ("TwShow", {
            "en": "A web app that plays images from Twitter as a slideshow",
            "ja": "Twitter の画像をスライドショーで見る Web アプリ"}, "Node.js", 2023),
        ("SqlExecutor", {
            "en": "Runs SQL statements against MySQL or PostgreSQL in one batch, packaged as a container image",
            "ja": "MySQL か PostgreSQL に、SQL をまとめて実行する。コンテナー イメージで配る。"}, "C#", 2022),
        ("SlackWebhook", {
            "en": "A small Slack webhook client, installed as a .NET tool",
            "ja": "Slack の Webhook に投稿する小さなクライアント。.NET ツールとして入れる。"}, "C#", 2020),
        ("vscode-svgviewer", {
            "en": "SVG Viewer for VS Code: preview SVG files, export PNG and copy data URIs",
            "ja": "VS Code の拡張機能 SVG Viewer。SVG のプレビュー、PNG への書き出し、data URI のコピー。"}, "TypeScript", 2019),
        ("GenerateQR", {
            "en": "A Windows app that makes QR codes for social media accounts",
            "ja": "SNS のアカウントの QR コードを作る Windows アプリ"}, "C#", 2018),
        ("datauri-to-clipboard", {
            "en": "Converts an image file to a data URI and copies it to the clipboard",
            "ja": "画像ファイルを data URI に変えて、クリップボードにコピーする。"}, "Node.js", 2017),
        ("vscode-lite-server", {
            "en": "A VS Code extension that starts and stops lite-server from the editor",
            "ja": "エディターから lite-server を起動、停止する VS Code の拡張機能"}, "TypeScript", 2016),
        ("vscode-teratail", {
            "en": "A VS Code extension for reading questions from the Japanese Q&A site teratail",
            "ja": "Q&A サイト teratail の質問をエディターで読む VS Code の拡張機能"}, "TypeScript", 2016),
        ("teratailApiClient", {
            "en": "teratail API client for .NET",
            "ja": ".NET 用の teratail API クライアント"}, "C#", 2016),
        ("simple-chat", {
            "en": "A chat client and server built with Electron, with notifications, a message log and a member list",
            "ja": "Electron で作ったチャットのクライアントとサーバー。通知、メッセージの履歴、参加者の一覧がある。"}, "Electron", 2015),
        ("node-teratail", {
            "en": "teratail API client for Node.js",
            "ja": "Node.js 用の teratail API クライアント"}, "Node.js", 2015),
    ]),
]

ARCHIVED = {repo for repo, *_ in GROUPS[-1][1]}

SHIELDS = "https://img.shields.io/"


STATUS = {
    "ci": {"en": "CI status", "ja": "CI の状態"},
    "build": {"en": "Build status", "ja": "ビルドの状態"},
    "deploy": {"en": "Deploy status", "ja": "デプロイの状態"},
}


def workflow(repo, file, branch, kind="ci"):
    base = f"{GH}{repo}/actions/workflows/{file}"
    return (STATUS[kind], f"{base}/badge.svg?branch={branch}", base)


def nuget(package):
    url = f"https://www.nuget.org/packages/{package}"
    return [({"en": "NuGet version", "ja": "NuGet のバージョン"}, f"{SHIELDS}nuget/v/{package}", url),
            ({"en": "NuGet downloads", "ja": "NuGet のダウンロード数"}, f"{SHIELDS}nuget/dt/{package}", url)]


# repo: [(alt {en, ja}, image, link)]
# alt は画像の中身ではなく、何のバッジかを書く。ライセンスはタグにあるので、バッジにしない。
BADGES = {
    "VSMarketplaceBadges": [workflow("VSMarketplaceBadges", "deploy-lambda.yml", "master", "deploy")],
    "mimamori-timer": [workflow("mimamori-timer", "ci.yml", "main")],
    "ZipConvertCustomerBarCode": [workflow("ZipConvertCustomerBarCode", "build.yml", "master", "build"),
                                  *nuget("ZipConvertCustomerBarCode")],
    "md-condition": [workflow("md-condition", "pythonapp.yml", "master"),
                     ({"en": "PyPI version", "ja": "PyPI のバージョン"},
                      f"{SHIELDS}pypi/v/md-condition", "https://pypi.org/project/md-condition/"),
                     ({"en": "PyPI downloads per month", "ja": "PyPI の月間ダウンロード数"},
                      "https://static.pepy.tech/badge/md-condition/month", "https://pepy.tech/project/md-condition")],
}


def badges(repo, lang):
    if repo in ARCHIVED or repo not in BADGES:
        return ""
    return '<span class="badges">' + "".join(
        f'<a href="{escape(link)}"><img src="{escape(img)}" alt="{escape(alt[lang])}" height="20" loading="lazy"></a>'
        for alt, img, link in BADGES[repo]) + "</span>"


def tr(value, lang):
    return value[lang] if isinstance(value, dict) else value


def card(item, lang):
    t = T[lang]
    links = [(tr(label, lang), tr(url, lang)) for label, url in item["links"]]
    links.append((t["source"], GH + item["repo"]))
    name = item.get("name_html") or escape(tr(item["name"], lang))
    badge = badges(item["repo"], lang)
    badge = f"          {badge}\n" if badge else ""
    return f"""      <article class="card{' wide' if item.get('wide') else ''}">
        <span class="kind">{escape(tr(item['kind'], lang))}</span>
        <h3>{name}</h3>
        <p>{escape(tr(item['desc'], lang))}</p>
        <div class="foot">
{badge}          <ul class="tags">{''.join(f'<li>{escape(x)}</li>' for x in item['tags'])}</ul>
          <div class="links">{''.join(f'<a href="{escape(u)}">{escape(l)}</a>' for l, u in links)}</div>
        </div>
      </article>"""


def group(title, rows, lang):
    items = "\n".join(
        f"""        <li{' class="archived"' if repo in ARCHIVED else ''}>
          <span class="name"><a href="{GH}{repo}">{escape(repo)}</a></span>
          <span class="desc">{escape(desc[lang])}{badges(repo, lang)}</span>
          <span class="meta">{escape(stack)} · {year}</span>
        </li>"""
        for repo, desc, stack, year in rows
    )
    return f"""    <section>
      <h2>{escape(title[lang])}</h2>
      <ul class="rows">
{items}
      </ul>
    </section>"""


def page(lang):
    t = T[lang]
    css = "style.css" if lang == "en" else "../style.css"
    other_label, other_href = t["other_lang"]
    here = "/" if lang == "en" else "/ja/"
    cards = "\n".join(card(x, lang) for x in FEATURED)
    groups = "\n".join(group(title, rows, lang) for title, rows in GROUPS)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{escape(t['title'])}</title>
<meta name="description" content="{escape(t['desc'])}">
<link rel="canonical" href="https://cssho.dev{here}">
<link rel="alternate" hreflang="en" href="https://cssho.dev/">
<link rel="alternate" hreflang="ja" href="https://cssho.dev/ja/">
<meta property="og:title" content="{escape(t['title'])}">
<meta property="og:description" content="{escape(t['desc'])}">
<meta property="og:url" content="https://cssho.dev{here}">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%231b1a17'/%3E%3Ctext x='16' y='22' font-family='monospace' font-weight='700' font-size='18' text-anchor='middle' fill='%23f08a5d'%3Ec_%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{css}">
</head>
<body>
<div class="wrap">
  <header class="top">
    <span>cssho.dev</span>
    <nav>
      <a href="{here}" aria-current="page">{'English' if lang == 'en' else '日本語'}</a>
      <a href="{other_href}" lang="{'ja' if lang == 'en' else 'en'}">{other_label}</a>
    </nav>
  </header>
  <main>
    <div class="hero">
      <h1>cssho<span>_</span></h1>
      <p>{escape(t['lead'])}</p>
      <ul>
        <li><a href="https://github.com/cssho">github.com/cssho</a></li>
        <li><a href="mailto:contact@cssho.dev">contact@cssho.dev</a></li>
      </ul>
    </div>
    <section>
      <h2>{escape(t['featured'])}</h2>
      <div class="cards">
{cards}
      </div>
    </section>
{groups}
  </main>
  <footer>
    <span>© 2026 cssho</span>
    <span>{escape(t['footer'])}</span>
  </footer>
</div>
</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "ja").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(page("en"), encoding="utf-8", newline="\n")
    (ROOT / "ja" / "index.html").write_text(page("ja"), encoding="utf-8", newline="\n")
    print("wrote index.html, ja/index.html")
