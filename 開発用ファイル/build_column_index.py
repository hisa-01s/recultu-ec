"""column/index.html（コラム一覧）の本文を、各記事のアイキャッチを横スクロールで並べる形に作り直す

使い方:
  python build_column_index.py            （site-file/開発用ファイル から実行）

- カテゴリは CATEGORIES の順に1セクションずつ並ぶ（「神社」「和服」「飾り」）
- 各記事の h1・アイキャッチ（*_00.webp）・更新日（article:modified_time）を記事の index.html から読む
- 記事は更新日の新しい順（同日はアイキャッチのある記事が先）。アイキャッチがない記事は「NO IMAGE」の枠を表示する
- 書き換えるのは本文（breadcrumb の後ろ〜entry-content の終わり）だけで、<head> はそのまま
"""
import html
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
INDEX = os.path.join(ROOT, 'column', 'index.html')

# (ディレクトリ, 見出し, 英字ラベル, アンカー)
CATEGORIES = [
    ('shrine', '神社', 'Shrine', 'shrine'),
    ('j-cloth', '和服', 'Kimono', 'j-cloth'),
    ('kazari', '飾り', 'Kazari', 'kazari'),
]

LEAD = ('神社のお参りの仕方、ご祈祷の受け方、初穂料ののし袋の書き方やお金の入れ方、'
        'お守りの種類と意味など神社参拝に役立つ知識と、和装の髪型や小物、和装の結婚式など'
        '着物にまつわる知識、髪飾りや和小物の選び方・使い方をまとめたコラムです。')

MARK_START = '<!-- col-index: build_column_index.py で生成 -->'
MARK_END = '<!-- /col-index -->'

CSS_LINK ="<link rel='stylesheet' id='column-index-css' href='css/column-index.css' media='all' />\n"


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def article_info(cat_dir, slug):
    page = read(os.path.join(ROOT, 'column', cat_dir, slug, 'index.html'))
    h1 = re.search(r'<h1 class="entry-title"[^>]*>(.*?)</h1>', page, re.S)
    title = re.sub(r'<[^>]+>', '', h1.group(1)).strip() if h1 else slug
    mod = re.search(r'article:modified_time" content="([\d-]+)', page) or \
        re.search(r'article:published_time" content="([\d-]+)', page)
    date = mod.group(1)[:10] if mod else ''
    # アイキャッチは asset/ の画像か、画像サーバー（https://image.re-cultu.com/...）の画像
    eye = re.search(r'<img [^>]*?src="(?:\.\./\.\./\.\./(asset/[^"]+)|(https://[^"]+))"[^>]*class="eye-catch-image', page)
    img = ('../' + eye.group(1) if eye.group(1) else eye.group(2)) if eye else ''
    return {'slug': slug, 'title': html.unescape(title), 'date': date, 'img': img}


def articles(cat_dir):
    base = os.path.join(ROOT, 'column', cat_dir)
    items = [article_info(cat_dir, d) for d in sorted(os.listdir(base))
             if os.path.isfile(os.path.join(base, d, 'index.html'))]
    # 更新日の新しい順。同じ日ならアイキャッチのある記事を先に（その中は名前順）
    items.sort(key=lambda a: not a['img'])
    return sorted(items, key=lambda a: a['date'], reverse=True)


def card(cat_dir, a):
    t = html.escape(a['title'])
    if a['img']:
        thumb = (f'<div class="thumb"><img src="{a["img"]}" alt="" width="1254" height="1254" '
                 f'loading="lazy" decoding="async"></div>')
    else:
        thumb = '<div class="thumb thumb-none"><span>NO IMAGE</span></div>'
    time = ''
    if a['date']:
        time = f'<time datetime="{a["date"]}">{a["date"].replace("-", ".")}更新</time>'
    return (f'<a href="{cat_dir}/{a["slug"]}/" class="col-card">{thumb}'
            f'<h3>{t}</h3>{time}</a>')


def build_body():
    nav = ''.join(f'<a href="#{anchor}">{name}</a>' for _, name, _, anchor in CATEGORIES)
    secs = []
    for cat_dir, name, en, anchor in CATEGORIES:
        cards = '\n'.join(card(cat_dir, a) for a in articles(cat_dir))
        secs.append(
            f'<section class="cat-sec" id="{anchor}">\n'
            f'<div class="cat-head"><h2>{name}</h2><p class="en">{en}</p></div>\n'
            f'<div class="col-grid">\n{cards}\n</div>\n</section>')
    return (f'<div class="col-index">\n'
            f'<div class="list-head"><p class="en">Column</p><h1>コラム</h1>'
            f'<p class="lead">{LEAD}</p></div>\n'
            f'<nav class="cat-nav" aria-label="カテゴリ">{nav}</nav>\n'
            f'<div class="col-list">\n' + '\n'.join(secs) + '\n</div>\n</div>')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    page = read(INDEX)

    # 本文：初回は <article> 全体、2回目以降は前回生成した一覧を置き換える
    body = f'{MARK_START}\n{build_body()}\n{MARK_END}'
    if MARK_START in page:
        start = page.index(MARK_START)
        end = page.index(MARK_END, start) + len(MARK_END)
    else:
        start = page.index('<article class="article')
        end = page.index('</article>', start) + len('</article>')
    page = page[:start] + body + page[end:]

    # パンくずの2階層目を「コラム」に
    page = re.sub(r'(<a href="\./" itemprop="item"><span itemprop="name" class="breadcrumb-caption">)[^<]*',
                  r'\1コラム', page, count=1)

    # 一覧用CSSを読み込む（未追加なら）
    if 'column-index-css' not in page:
        anchor = "<link rel='stylesheet' id='cocoon-child-keyframes-css'"
        page = page.replace(anchor, CSS_LINK + anchor, 1)

    with open(INDEX, 'w', encoding='utf-8', newline='') as f:
        f.write(page)
    for cat_dir, name, *_ in CATEGORIES:
        a = articles(cat_dir)
        print(f'{name}: {len(a)}記事（アイキャッチなし {sum(1 for x in a if not x["img"])}）')
    print('更新しました:', INDEX)


if __name__ == '__main__':
    main()
