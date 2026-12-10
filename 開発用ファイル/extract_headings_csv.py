"""各ディレクトリの URL.csv（rank,url,title）、なければ URL.txt / URL（1行1URL、
「順位<TAB>URL」形式も可）にあるURLから h2 / h3 を抽出し、
同じディレクトリに 00_01_YYYYMMDD.csv を保存する

使い方:
  python extract_headings_csv.py kw_all/midlife_weight kw_all/muscle_gain ...

出力列: 順位,タイトル,URL,文字数,見出し数,見出しレベル,見出し
  （見出しが取れなかったURLは 見出しレベル 空欄・見出し に理由を入れて1行出力）
"""
import csv
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

import requests
from bs4 import BeautifulSoup

HEADING_TAGS = ['h2', 'h3']
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                  '(KHTML, like Gecko) Chrome/130.0 Safari/537.36'
}


def clean(text):
    return ' '.join(text.split())


def extract(url):
    """(ページタイトル, 本文文字数, [(tag, text), ...]) を返す"""
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    r.encoding = r.apparent_encoding
    soup = BeautifulSoup(r.text, 'html.parser')
    page_title = clean(soup.title.get_text()) if soup.title else ''
    for tag in soup(['script', 'style', 'noscript', 'template']):
        tag.decompose()

    root = soup.body or soup
    for candidate in (soup.find('article'), soup.find('main')):
        if candidate and candidate.find('h2'):
            root = candidate
            break

    chars = len(''.join(root.get_text().split()))
    headings = [(h.name, clean(h.get_text())) for h in root.find_all(HEADING_TAGS)]
    return page_title, chars, [(n, t) for n, t in headings if t]


def process(row):
    rank, url, title = row['rank'], row['url'], row['title']
    try:
        page_title, chars, headings = extract(url)
        title = title or page_title
    except Exception as e:  # noqa: BLE001
        return [[rank, title, url, '', 0, '', f'（取得エラー: {type(e).__name__}）']]
    if not headings:
        return [[rank, title, url, chars, 0, '', '（h2/h3なし）']]
    return [[rank, title, url, chars, len(headings), n, t] for n, t in headings]


def read_urls(d):
    csv_path = os.path.join(d, 'URL.csv')
    if os.path.exists(csv_path):
        with open(csv_path, encoding='utf-8-sig', newline='') as f:
            return [r for r in csv.DictReader(f) if r.get('url', '').startswith('http')]
    for name in ('URL.txt', 'URL'):
        path = os.path.join(d, name)
        if os.path.exists(path):
            break
    else:
        raise FileNotFoundError(f'{d}: URL.csv / URL.txt / URL がありません')
    rows = []
    with open(path, encoding='utf-8-sig') as f:
        for line in f:
            line = line.strip()
            m = re.fullmatch(r'(\d+)\.\s+(https?://.+)', line)  # 「1. https://...」形式
            if m:
                rank, url = m.group(1), m.group(2).strip()
                # 省略URL（...）や注記付き（（←...））の行は取得しない
                if '...' in url or '（' in url:
                    print(f'{d}: スキップ（注記/省略付きURL）: {line[:80]}')
                    continue
                rows.append({'rank': rank, 'url': url, 'title': ''})
                continue
            parts = line.split('	')
            url = parts[-1].strip()
            if not url.startswith('http'):
                continue
            rank = parts[0].strip() if len(parts) > 1 else str(len(rows) + 1)
            rows.append({'rank': rank, 'url': url, 'title': ''})
    return rows


def run_dir(d, out_name):
    rows = read_urls(d)
    with ThreadPoolExecutor(max_workers=10) as ex:
        results = list(ex.map(process, rows))
    out = os.path.join(d, out_name)
    with open(out, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['順位', 'タイトル', 'URL', '文字数', '見出し数', '見出しレベル', '見出し'])
        for block in results:
            w.writerows(block)
    ok = sum(1 for b in results if b[0][5])
    print(f'{d}: {ok}/{len(rows)} URLで見出し取得 → {out}')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    out_name = f'00_01_{date.today():%Y%m%d}.csv'
    for d in sys.argv[1:]:
        run_dir(d, out_name)


if __name__ == '__main__':
    main()
