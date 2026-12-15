"""kw_all/<記事名>/01_05.txt（Markdown本文）から column/kazari/<記事名>/index.html を生成する

使い方:
  python build_kazari_column.py 2026-12-11 bob_headband brooch_usage ...
  （site-file/開発用ファイル から実行。第1引数は公開日）

- ひな形は column/j-cloth/bag/index.html（Cocoon テーマの静的ページ）
- 差し替えるのは <title>・description・keywords・OGP・JSON-LD・パンくずのカテゴリ・h1・日付・本文
- アイキャッチと h2 画像は未設定（一覧では「NO IMAGE」になる）
- keywords は kw_all/<記事名>/URL の1行目（検索KW）
- 本文末尾に、同じ接頭辞（seijin_ など）の記事への「あわせて読みたい」を付ける
"""
import html
import json
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
KW_ALL = os.path.join(ROOT, '開発用ファイル', 'kw_all')
TEMPLATE = os.path.join(ROOT, 'column', 'j-cloth', 'bag', 'index.html')
OUT_DIR = os.path.join(ROOT, 'column', 'kazari')
CAT_NAME, CAT_ANCHOR = '飾り', 'kazari'
SITE = '和もの【りかると】'


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def inline(s):
    return html.escape(s, quote=False)


def md_to_html(lines):
    """本文（# タイトルとリードを除いた部分）を Cocoon のブロック HTML に変換し、目次も返す"""
    out, toc = [], []
    i, h2n, h3n = 0, 0, 0
    while i < len(lines):
        l = lines[i].rstrip()
        if not l:
            i += 1
            continue
        if l.startswith('## '):
            h2n += 1
            h3n = 0
            t = l[3:].strip()
            toc.append((f's{h2n}', t, []))
            out.append(f'\n<h2 class="wp-block-heading"><span id="s{h2n}">{inline(t)}</span></h2>\n')
            i += 1
        elif l.startswith('### '):
            h3n += 1
            t = l[4:].strip()
            toc[-1][2].append((f's{h2n}-{h3n}', t))
            out.append(f'\n<h3 class="wp-block-heading"><span id="s{h2n}-{h3n}">{inline(t)}</span></h3>\n')
            i += 1
        elif l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.fullmatch(r':?-+:?', c) for c in r)]
            th = ''.join(f'<th>{inline(c)}</th>' for c in head)
            trs = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body)
            out.append(f'<figure class="wp-block-table"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></figure>')
        elif re.match(r'- ', l) or re.match(r'\d+\. ', l):
            ordered = bool(re.match(r'\d+\. ', l))
            pat = r'\d+\. ' if ordered else r'- '
            items = []
            while i < len(lines) and re.match(pat, lines[i]):
                items.append(re.sub('^' + pat, '', lines[i].rstrip()))
                i += 1
            tag = 'ol' if ordered else 'ul'
            lis = '\n'.join(f'<li>{inline(x)}</li>' for x in items)
            out.append(f'<{tag} class="wp-block-list">\n{lis}\n</{tag}>')
        else:
            out.append(f'<p class="wp-block-paragraph">{inline(l)}</p>')
            i += 1
    return '\n'.join(out), toc


def toc_html(toc):
    lis = []
    for sid, t, subs in toc:
        sub = ''.join(f'<li><a href="#{s}" tabindex="0">{inline(x)}</a></li>' for s, x in subs)
        lis.append(f'<li><a href="#{sid}" tabindex="0">{inline(t)}</a>' + (f'<ol>{sub}</ol>' if sub else '') + '</li>')
    return ('<div class="toc tnt-number toc-center tnt-number border-element" id="toc"><input checked="" '
            'class="toc-checkbox" id="toc-checkbox-1" type="checkbox"/><label class="toc-title" '
            'for="toc-checkbox-1">目次</label><div class="toc-content"><ol class="toc-list open">'
            + ''.join(lis) + '</ol></div></div>')


def parse(slug):
    md = read(os.path.join(KW_ALL, slug, '01_05.txt')).splitlines()
    title = md[0].lstrip('#').strip()
    first_h2 = next(i for i, l in enumerate(md) if l.startswith('## '))
    lead = [l.strip() for l in md[1:first_h2] if l.strip()]
    body, toc = md_to_html(md[first_h2:])
    kw = read(os.path.join(KW_ALL, slug, 'URL')).splitlines()[0].strip()
    desc = next((l for l in lead if l.startswith('この記事では')), lead[-1])
    return {'slug': slug, 'title': title, 'lead': lead, 'body': body, 'toc': toc, 'kw': kw, 'desc': desc}


def related(slug, all_items):
    pre = slug.split('_')[0]
    same = [a for a in all_items if a['slug'] != slug and a['slug'].split('_')[0] == pre]
    if len(same) < 2:
        idx = [a['slug'] for a in all_items].index(slug)
        for d in (1, -1, 2, -2):
            a = all_items[(idx + d) % len(all_items)]
            if a['slug'] != slug and a not in same:
                same.append(a)
            if len(same) >= 2:
                break
    lis = '\n'.join(f'<li><a href="../{a["slug"]}/">{inline(a["title"].split("｜")[0])}</a></li>' for a in same[:3])
    return ('<div class="wp-block-cocoon-blocks-icon-box memo-box common-icon-box block-box"><div class="icon-box-content">'
            f'<p class="wp-block-paragraph">あわせて読みたい</p>\n<ul class="wp-block-list">\n{lis}\n</ul></div></div>')


def build(a, date, all_items, tpl):
    t_esc = html.escape(a['title'])
    d_esc = html.escape(a['desc'])
    kw = ', '.join(dict.fromkeys([a['kw'].replace('　', ' ')] + a['kw'].replace('　', ' ').split()))
    page = tpl
    page = re.sub(r'<title>.*?</title>', f'<title>{t_esc} | {SITE}</title>', page, count=1)
    page = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + d_esc, page, count=1)
    page = re.sub(r'(<meta name="keywords" content=")[^"]*', lambda m: m.group(1) + html.escape(kw), page, count=1)
    for p in ('og', 'twitter'):
        page = re.sub(rf'(<meta property="{p}:description" content=")[^"]*', lambda m: m.group(1) + d_esc, page, count=1)
        page = re.sub(rf'(<meta property="{p}:title" content=")[^"]*', lambda m: m.group(1) + t_esc, page, count=1)
    page = re.sub(r'(article:(?:published|modified)_time" content=")[\d-]+', rf'\g<1>{date}', page)
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": a['title'],
                     "description": a['desc'], "inLanguage": "ja", "datePublished": date, "dateModified": date},
                    ensure_ascii=False)
    page = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: f'<script type="application/ld+json">{ld}</script>', page, count=1)
    # パンくず 3階層目
    page = page.replace('<a href="../../#j-cloth" itemprop="item"><span itemprop="name" class="breadcrumb-caption">和服</span>',
                        f'<a href="../../#{CAT_ANCHOR}" itemprop="item"><span itemprop="name" class="breadcrumb-caption">{CAT_NAME}</span>', 1)
    page = re.sub(r'(<h1 class="entry-title" itemprop="headline">).*?(</h1>)', lambda m: m.group(1) + t_esc + m.group(2), page, count=1, flags=re.S)
    # アイキャッチなし
    page = re.sub(r'\s*<div class="eye-catch-wrap">.*?</figure>\s*</div>\n', '\n', page, count=1, flags=re.S)
    page = re.sub(r'(<meta itemprop="datePublished" content=")[\d-]+(">)[\d.]+', rf'\g<1>{date}\g<2>{date.replace("-", ".")}', page, count=1)
    # 本文
    start = page.index('<div class="entry-content cf" itemprop="mainEntityOfPage">')
    start = page.index('\n', start) + 1
    end = page.index('\n      </div>\n\n      <footer class="article-footer', start)
    lead = '\n'.join(f'<p class="wp-block-paragraph">{inline(x)}</p>' for x in a['lead'])
    content = f'{lead}\n\n{toc_html(a["toc"])}\n{a["body"]}\n\n{related(a["slug"], all_items)}\n\n'
    page = page[:start] + content + page[end:]
    return page


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    date, slugs = sys.argv[1], sys.argv[2:]
    tpl = read(TEMPLATE)
    items = [parse(s) for s in slugs]
    for a in items:
        d = os.path.join(OUT_DIR, a['slug'])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8', newline='') as f:
            f.write(build(a, date, items, tpl))
        print(a['slug'], a['title'])


if __name__ == '__main__':
    main()
