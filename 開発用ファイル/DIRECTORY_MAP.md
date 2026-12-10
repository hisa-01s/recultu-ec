# re-cultu.com ディレクトリマップ

作成日: 2026-11-27 ／ 更新日: 2026-12-10（全75ページに Search Console 所有権確認タグを追加したことを追記、`開発用ファイル/` の構成を directorymap・contentsmap01/02 フォルダに合わせて更新。directory_map／contents_map／contents_map02 の 20261210 版を作成：神社コラム8記事の h2 画像を実ページに合わせて更新、kw_all に追加された未作成記事29件を追加） ／ 対象: `site-file/`（ドメイン: https://re-cultu.com/）

サイトは2つの部分でできています。

- **静的サイト（メディア部分）**: 各ディレクトリの `index.html` が1ページ。全75ページ。WordPress（Cocoon テーマ）から書き出した静的 HTML です。
- **EC サイト `/ec/`**: WordPress + WooCommerce のサイト本体（PHP）。商品ページ・カート・マイアカウントはここで動的に生成されます。

> `sitemap.xml` の75件と、ローカルにある `index.html` の75件は完全に一致しています（2026-12-10 確認）。静的ページどうしのリンク切れはありません。
> 全75ページの `<head>` に Google Search Console の所有権確認タグ（`google-site-verification`）が入っています（2026-12-09 追加）。

---

## 1. ページ構成（URL ツリー）

```
/                                   トップ「和もの【りかると】」
├── about/                          りかるとの理念
│
├── cloth/                          布・和紙（カテゴリトップ）
│   ├── fundoshi/                   ふんどし
│   ├── j-pattern/                  和柄一覧
│   └── tenugui/                    手ぬぐい
│       ├── azuma/                  手ぬぐいで作るあずま袋の制作ガイド
│       ├── how-to/                 手ぬぐいの多様な使い方ガイド
│       └── roll/                   手ぬぐいのスタイリッシュな巻き方
│
├── j-cloth/                        和服（カテゴリトップ）
│   ├── j-cloth/                    日本の和服・着物の変遷と主要な種類
│   ├── wedding/                    和装の結婚式ガイド
│   └── happi/                      法被
│       └── how-to-wear/            法被の着方完全ガイド
│
├── kazari/                         飾り物・アクセサリー（カテゴリトップ）
│   ├── kanzashi/                   簪（かんざし）の通販          ★EC商品リンクあり
│   │   ├── history/                かんざしの歴史と文化
│   │   └── how/                    簪の挿し方完全ガイド          ★EC商品リンクあり
│   └── pirece/                     和風ピアス・和装ピアス・和柄ピアス ★EC商品リンクあり
│
├── plate/                          木札・プレート（カテゴリトップ）
│   └── senja/                      千社札
│       └── what/                   千社札とは？意味・歴史・楽しみ方
│
├── season/                         シーズン（カテゴリトップ）
│   └── ichiryu/                    一粒万倍日とは？2026年はいつ？
│
├── column/                         コラム一覧（神社・和服・飾りの3セクション、サムネイル付き）
│   ├── css/column-index.css        コラム一覧専用スタイル
│   ├── j-cloth/                    和服コラム記事（7記事・各記事アイキャッチ＋h2画像あり）
│   │                               ※ 一覧ページなし。スタイルは shrine/css/style.css を共用
│   │   ├── hair_fifty/             和装 50代の髪型（旧 /j-cloth/hair-fifty/ から301リダイレクト）
│   │   ├── bag/                    和装バッグの選び方
│   │   ├── bra/                    和装ブラとは
│   │   ├── hairpin/                和装の髪飾りの選び方
│   │   ├── hairstyle/              和装の髪型ガイド
│   │   ├── wedding_hair/           和装結婚式の髪型
│   │   └── wedding_photo/          和装ウエディングフォトの相場と選び方
│   ├── kazari/                     飾りコラム記事（29記事・アイキャッチ／h2画像は未設定）
│   │                               ※ 一覧ページなし。スタイルは shrine/css/style.css を共用
│   │                               ※ 生成: 開発用ファイル/build_kazari_column.py（kw_all/<記事名>/01_05.txt から）
│   │   ├── bob_headband/           ボブのカチューシャアレンジ
│   │   ├── brooch_usage/           ブローチの使い方
│   │   ├── failure_recovery/       失敗したときの立ち直り方
│   │   ├── graduation_elementary/  小学生の卒業式の髪型
│   │   ├── graduation_mother/      卒業式の母親の髪型は何もしないでもいい？ボブ・ロング別の簡単アレンジと整え方
│   │   ├── haircomb_usage/         ヘアコームの使い方
│   │   ├── hakama_accessory/       卒業式の袴に合う髪飾りの選び方
│   │   ├── hakama_elementary/      小学生の袴に合う髪型
│   │   ├── hakama_obi/             袴の帯飾りの選び方とつけ方
│   │   ├── hakama_short/           ショートヘアの袴ヘア
│   │   ├── japanese_colors/        色の和名一覧
│   │   ├── kamakura_experience/    鎌倉の体験スポットおすすめ
│   │   ├── kamakura_zakka/         鎌倉のおすすめ雑貨屋さん
│   │   ├── kanzashi_gift/          かんざしのプレゼント
│   │   ├── kanzashi_shorthair/     短い髪でもかんざしは使える？ボブ・ショート・ミディアム別の挿し方とアレンジ
│   │   ├── kindergarten_teacher/   卒園式の保育士の髪型
│   │   ├── seijin_photoshoot/      成人式の前撮りの髪型
│   │   ├── seijin_ribbon/          成人式のリボン髪飾り
│   │   ├── seijin_shorthair/       成人式の髪飾り ショートヘア編
│   │   ├── seijin_tsumami/         成人式のつまみ細工の髪飾り
│   │   ├── seijin_white/           成人式の白い髪飾り
│   │   ├── shichigosan_3yo/        七五三3歳の髪飾り
│   │   ├── taisho_clothes/         大正ロマンの服とは？女性・男性の服装の特徴と現代風コーデ・レンタルの楽しみ方
│   │   ├── taisho_hairstyle/       大正ロマンの髪型
│   │   ├── wedding_fukusa/         結婚式の袱紗（ふくさ）男性編
│   │   ├── wedding_hairaccessory/  結婚式参列の髪飾り（ヘアアクセ）マナー
│   │   ├── wedding_kimono/         結婚式の着物マナー
│   │   ├── wedding_manners/        結婚式お呼ばれの髪型マナー
│   │   └── yukata_coordinate/      おしゃれな浴衣コーデのコツ
│   └── shrine/                     神社コラム記事（43記事）
│       │                           ※ /column/shrine/ は /column/ へ301リダイレクト
│       ├── css/style.css           コラム記事共通スタイル（神社・和服）
│       │
│       │  ── 参拝の基本（5） ──
│       ├── shrine_visit/           神社のお参りの仕方
│       ├── visit_attire/           神社に行く時の服装
│       ├── newyear_hours/          初詣のおすすめの時間帯
│       ├── newyear_visit/          初詣の参拝の仕方
│       ├── prayer_words/           神社でお参りするときの言葉
│       │
│       │  ── ご祈祷・お祓い（5） ──
│       ├── prayer_ritual/          ご祈祷（御祈祷）とは
│       ├── purification_meaning/   お祓いとは
│       ├── household_safety/       家内安全とは
│       ├── misfortune_removal/     厄払いとは（2027年厄年早見表）
│       ├── site_purification/      清祓（きよはらい）とは
│       │
│       │  ── 初穂料・のし袋（13） ──
│       ├── offering_meaning/       初穂料の読み方・意味
│       ├── envelope_writing/       初穂料の封筒・のし袋の書き方
│       ├── money_insert/           初穂料のお金の入れ方
│       ├── offering_handover/      初穂料の渡し方
│       ├── purification_envelope/  お祓いののし袋の書き方
│       ├── evil_warding/           厄払いの初穂料の書き方
│       ├── car_purification/       車のお祓いの初穂料
│       ├── safe_delivery/          安産祈願の初穂料
│       ├── shichigosan_offering/   七五三の初穂料
│       ├── tamagushi_fee/          玉串料の金額相場と書き方
│       ├── thanks_visit/           神社のお礼参りの金額
│       ├── donation_envelope/      御寄付の封筒の書き方
│       ├── membership_fee/         護持会費の封筒の書き方
│       │
│       │  ── お守り（7） ──
│       ├── amulet_meaning/         お守りの意味
│       ├── amulet_types/           お守りの種類一覧
│       ├── amulet_colors/          お守りの色の意味一覧
│       ├── substitute_amulet/      身代わりお守りとは
│       ├── victory_amulet/         勝守（かちまもり）とは
│       ├── morioka_hachiman/       盛岡八幡宮のお守り
│       ├── ishikiri_amulet/        石切神社のお守りの種類
│       │
│       │  ── 神社の知識（7） ──
│       ├── shrine_history/         神社の歴史
│       ├── shrine_fox/             神社のきつねの意味
│       ├── omikuji_hankyo/         おみくじの半凶とは
│       ├── divine_blessing/        ご利益とは
│       ├── shinmei_meaning/        神明とは
│       ├── sacred_forest/          神社の杜（鎮守の杜）とは
│       ├── shrine_talisman/        神符とは
│       │
│       │  ── 地域ガイド（福岡ほか）（6） ──
│       ├── fukuoka_yakubarai/      福岡で厄払いができる神社
│       ├── fukuoka_fortune/        福岡の金運の神社
│       ├── fukuoka_wishes/         福岡で願いが叶うといわれる神社
│       ├── fukuoka_chinowa/        福岡の茅の輪くぐり
│       ├── shrine_association/     福岡県神社庁とは
│       └── keigo_park/             警固公園安全安心センター
│
└── ec/                             EC サイト（WordPress / WooCommerce）
    ├── cart/                       お買い物カゴ（動的・クロール除外）
    ├── my-account/                 マイアカウント（動的・クロール除外）
    ├── checkout/                   購入手続き（動的・クロール除外）
    └── product/                    商品ページ（動的）
        ├── sakuramai/  kokucho/  aocho/          ← かんざし系ページ・トップから
        └── pirece-momo/  pirece-yellow/  pirece-mizu/  pirece-aotsuru/  ← ピアスページから
```

### ページ数の内訳

| セクション | パス | ページ数 |
|---|---|---|
| トップ・理念 | `/`, `/about/` | 2 |
| 布・和紙 | `/cloth/` | 7 |
| 和服 | `/j-cloth/` | 5 |
| 飾り物・アクセサリー | `/kazari/` | 5 |
| 木札・プレート | `/plate/` | 3 |
| シーズン | `/season/` | 2 |
| コラム（神社・和服・飾り） | `/column/`, `/column/shrine/`, `/column/j-cloth/`, `/column/kazari/` | 80（一覧1＋記事79） |
| **合計** | | **75** |

---

## 2. ファイル・フォルダ構成（リポジトリ）

```
site-file/
├── index.html              トップページ
├── sitemap.xml             静的75ページのサイトマップ
├── robots.txt              /ec/ の管理画面・カート・決済などをクロール除外
├── .htaccess             index.html 付きURL→ディレクトリURL、/column/shrine/→/column/、
│                           /j-cloth/hair-fifty/→/column/j-cloth/hair_fifty/ の301リダイレクト
├── README.md
├── .git/                   Git リポジトリ
├── .gitignore              wp-config.php・WooCommerce ログなどを除外
├── .claude/launch.json     ローカル確認用サーバー（python http.server :8765）
│
├── about/ cloth/ j-cloth/ kazari/ plate/ season/ column/
│                           ↑ 各ページの index.html（上記ツリー参照）
│
├── asset/                  記事のアイキャッチ・本文画像（約370ファイル）
│   │                       命名: column_shrine_<記事名>_NN.webp / column_j-cloth_<記事名>_NN.webp
│   │                       （_00 がアイキャッチ、_01〜 が h2 画像）
│   └── _backup/            記事の内容に合わず使わなくなった画像の保管場所
│
├── wp-content/             静的ページが読み込む共通アセット
│   ├── themes/
│   │   ├── cocoon-master/        親テーマ（CSS・JS・Font Awesome・icomoon・baguetteBox）
│   │   │   └── skins/skin-fuwari-mirucha/   使用中のスキン
│   │   └── cocoon-child-master/  子テーマ（style.css・javascript.js）
│   ├── plugins/
│   │   ├── smart-slider-3/       トップのスライダー用 JS/CSS
│   │   └── google-site-kit/      計測用 JS
│   └── uploads/                  画像（2025/12, 2026/01, 03, 09, 10, slider2）
│
├── wp-includes/            WordPress コアの共通 CSS/JS（jQuery、block-library など）
│
├── 開発用ファイル/          制作用の作業フォルダ（公開対象外）
│   ├── DIRECTORY_MAP.md    このファイル
│   ├── directorymap/       ページ別の一覧 directory_map_YYYYMMDD*.csv（KW・検索数・画像の有無など、日付ごとに版を保存）
│   ├── contentsmap01/      コンテンツマップ contents_map_YYYYMMDD.csv（ディレクトリマップから作成）
│   ├── contentsmap02/      コンテンツマップ02 contents_map02_YYYYMMDD.csv（URL・KW・検索数・第1〜3階層・kw_all ファイル）
│   ├── kw_all/             キーワード別の SEO 調査・記事素材（00_*.csv 見出し抽出、01_* 記事案など）
│   │                       （ページ未作成のテーマは各マップに「（未作成）」行として記載。2026-12-10 時点で31件）
│   ├── A01〜A04*.md        SEO記事制作の手順書（kw_all の素材から構成・本文を作る指示）
│   ├── *product_ideas_*.csv  商品アイデアの調査結果（2026-11-07）
│   └── *.py                見出し抽出・コラム一覧生成・ラッコ DL・SERP 取得などのスクリプト
│                           （ログイン情報を含む rakko_dl*.py は .gitignore で除外）
│
└── ec/                     EC サイト本体（WordPress 一式・PHP）
    ├── wp-admin/           管理画面
    ├── wp-includes/        WordPress コア
    ├── wp-config.php       DB 接続情報（.gitignore で除外）
    └── wp-content/
        ├── plugins/        woocommerce, woocommerce-payments, woocommerce-services,
        │                   woocommerce-square, woo-stripe-payment,
        │                   stripe-tax-for-woocommerce, google-site-kit
        ├── themes/         cocoon-master / cocoon-child-master ほか
        │                   （storefront, twentytwenty* 系, hestia, alberta,
        │                    arilewp, fukasawa, yith-proteo）
        ├── languages/  uploads/  upgrade/
```

### ファイル数のめやす

- 全体: 約2万3千ファイル（うち約1万9千が `ec/` 内の WordPress・プラグイン）
- 静的サイトのページ: `index.html` × 75
- `ec/` は PHP が約1万3千ファイルで、大半は WooCommerce と Google Site Kit のプラグインです。

---

## 3. 補足・気づいた点

- **グローバルナビ**: ヘッダーのメニュー（`#navi`）とスマホ用ドロワー（`.menu-drawer`）は項目なし（2026-12-06 に HOME・コラムを削除）です。ヘッダー右上にマイアカウント・カートのアイコンがあり、カテゴリやコラムへの導線はページ本文とトップから張られています。
- **静的 → EC の導線**: 商品ページ（`/ec/product/...`）へリンクしているのは `index.html`, `kazari/kanzashi/`, `kazari/kanzashi/how/`, `kazari/pirece/` の4ページだけです。
- **リンク表記ゆれ**: `/ec/product/pirece-aotsuru` は、末尾スラッシュあり・なしの両方の書き方でリンクされています。WordPress 側でリダイレクトされるので動作はしますが、揃えておくと無難です。
- **スペル**: `kazari/pirece/` は「pierce（ピアス）」の綴りと違いますが、公開中の URL なので変えるならリダイレクトの設定が必要です。
- **URL の重複**: `j-cloth/j-cloth/` は親ディレクトリと同じ名前になっています。
- **コラム一覧のタイトル**: `/column/` は神社・和服の2セクションになりましたが、`<title>` は「神社参拝ガイド｜…」のままです。和服を含む表現にするか検討の余地があります。
- **未使用のテーマ**: `ec/wp-content/themes/` には使っていないテーマが多く残っています（使用中は Cocoon）。
