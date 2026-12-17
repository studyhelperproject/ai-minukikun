import json
import os
import time
from datetime import datetime

import requests
from dotenv import load_dotenv

import auto_seo_publisher as seo

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
THREADS_QUEUE_PATH = os.path.join(ROOT_DIR, "threads_posts_ready.json")
THREADS_PUBLISHED_LOG = os.path.join(ROOT_DIR, "threads_published_log.json")
APP_URL = "https://studyhelperproject.github.io/ai-minukikun/"
MAIN_PAID_NOTE_URL = "https://note.com/safe_swift4998/n/na1af72c84723"

PRIORITY_SLUGS = [
    "topic-lancers-seo",
    "topic-youtube-script",
    "topic-gakuchika-es",
    "topic-pairs-line",
    "topic-zh-japanese-ai-audit",
    "topic-en-japanese-ai-audit",
    "topic-konkatsu-profile",
    "topic-mercari-fake",
    "topic-seo-agency-audit",
    "topic-youtube-shorts-script",
    "topic-salon-review-fake",
    "topic-mercari-description",
    "topic-line-openchat-scam",
    "topic-instagram-invest-dm",
    "topic-kindle-kdp-book",
    "topic-translation-deepl-audit",
]

# 人間らしい「体験談・驚き・問いかけ」本投稿（URLゼロでリーチ最大化）＋リプライ誘導の特化フック
CUSTOM_VIRAL_HOOKS = {
    "topic-seo-agency-audit": (
        "月額10万円で外注したSEO記事、納品されたWordファイルのプロパティ見たら「編集保存回数：1回」だった時の絶望感よ…。\n\n"
        "ChatGPTの出力をそのままコピペしてCtrl+S押しただけの原稿って、文章の「1文ごとの長さ」が全部40〜60文字で不自然に揃ってるんですよね。\n\n"
        "発注してる側のみなさん、納品記事のAI丸投げチェックってどうやって見抜いてますか？\n\n"
        "（3秒でWord保存回数とAI確率を調べる無料チェック方法はリプ欄に置きました👇）",
        "SEO記事・外注原稿のAI丸投げ＆Word編集回数1回チェッカー（登録不要・ブラウザ完結で情報漏洩ゼロ）👇\n"
        f"{APP_URL}?tab=document&sample=cw_article\n\n"
        "※差し戻し・返金交渉テンプレ18種＋監査証明書PDF出力パスはこちら：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-youtube-shorts-script": (
        "YouTubeの解説動画台本を1本5,000円で外注したら、「まず第一に〜」「一方で〜が不可欠です」って完全にChatGPT丸投げの台本が納品されて震えた。\n\n"
        "AI台本って視聴維持率がボロボロになるし、チャンネル収益化リスクにも直結するのに、感情的に指摘すると「自分で書きました！」って言い逃れされるんですよね…。\n\n"
        "応募時のチャット文と納品台本の「文体のズレ（漢字率・文長）」を数値で突きつけたら一発で認めてくれました。\n\n"
        "無料チェッカーはリプ欄に貼っておきます👇",
        "YouTube台本・外注ライターの「応募時チャット vs 納品原稿」文体比較＆AI丸投げ判定ツール👇\n"
        f"{APP_URL}?tab=stylometry&sample=stylometry_case\n\n"
        "※角を立てずに修正・キャンセル交渉できるコピペ文面集はこちら：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-salon-review-fake": (
        "数十万円するスクールやオンラインサロンの「絶賛口コミブログ」、複数の別アカウントのレビューを文体解析にかけてみたら、漢字率と文長のリズムが90%以上一致した。\n\n"
        "「最初は不安でしたが、丁寧なサポートのおかげで〜」って全部ChatGPTで作ったサクラ投稿だったのか…。\n\n"
        "高額商材に申し込む前に、口コミの真贋チェックだけは絶対やった方がいい。ツールはリプ欄に置きます👇",
        "口コミ・レビューのAIサクラ自作自演＆文体一致度チェッカー（1日1回無料・登録不要）👇\n"
        f"{APP_URL}?tab=messenger&sample=cw_article\n\n"
        "※詳細解説ガイド：\n"
        f"{APP_URL}topic-salon-review-fake.html",
    ),
    "topic-mercari-description": (
        "最近メルカリで「洗練されたデザインで様々なシーンで活躍します」「状態は良好です」みたいな説明文の出品、めちゃくちゃ増えてません？\n\n"
        "実際に商品を手元に持ってない無在庫転売業者や詐欺アカウントが、AI出品文＋ネット拾い画像（EXIFなし）で量産してるケースがかなり多いです。\n\n"
        "買う前に説明文と出品画像を3秒チェックするだけでハズレ取引を防げます。無料ツールはリプ欄へ👇",
        "メルカリ出品文のAIテンプレ率＆出品画像の圧縮誤差（ELA）実写チェックツール👇\n"
        f"{APP_URL}?tab=photo_report\n\n"
        "※無在庫業者を一撃で炙り出す確認コメントテンプレ集：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-line-openchat-scam": (
        "投資や副業のLINEオプチャにいる『サクラアカウント』、一発で見分けるチェックリスト📌\n\n"
        "AIボットが量産する偽の体験談コメントには3つの共通点があります：\n"
        "① 別の人なのに1文の長さが45〜60字で均一すぎる\n"
        "②『先生』『仕組み化』しか言わず具体的な銘柄・取引所名が出ない\n"
        "③ 雑談と長文報告で「漢字率」が10%以上急変する\n\n"
        "被害を防ぐお守り代わりに保存（いいね）して見返してください🙏",
        "怪しい勧誘DM・サクラ発言の「AI脚本率＆文体一致度」を3秒でチェックする無料ツール（外部送信ゼロ）👇\n"
        f"{APP_URL}?tab=messenger&sample=scam_dm\n\n"
        "※業者を角を立てずに撃退する返信テンプレ集はこちら：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-instagram-invest-dm": (
        "インスタDMで「素敵な投稿ですね！お仕事何されてるんですか？」から投資話へ誘導してくるAI業者を一撃で退散させる魔法の1文📌\n\n"
        "【これ送ると99%返事が止まります】\n"
        "「親族が金融庁の金融商品取引コンプライアンス審査を担当していて、個人紹介や未登録投資は規約上一切禁止されてるんです💦 純粋な趣味の話だけなら嬉しいです！」\n\n"
        "怪しいDMが来た時のために保存して使ってください✍️",
        "DM文面のAI脚本チェック＆アイコン画像のスマホ撮影EXIF（AI美女生成か実写か）真贋検査ツール👇\n"
        f"{APP_URL}?tab=messenger&sample=scam_dm\n\n"
        "※詳細チェックリスト解説：\n"
        f"{APP_URL}topic-instagram-invest-dm.html",
    ),
    "topic-civil-service-essay": (
        "就活ES・昇進論文・小論文で『ChatGPT丸投げ感』を一瞬で消す【AI禁止ワード置換表4選】📌\n\n"
        "❌『まず第一に』➔ ⭕『最初は』\n"
        "❌『一方で〜という課題も存在する』➔ ⭕『ただ、〜という壁があった』\n"
        "❌『〜することが不可欠である』➔ ⭕『だからこそ〜が必要だった』\n"
        "❌『総じて・結論として』➔ ⭕（削って現場の失敗談や具体数字を入れる）\n\n"
        "提出前の推敲チェック用に保存おすすめです✍️",
        "自分のES・小論文の『AI判定確率(%)』と『どの文がAIっぽく見えているか』を提出前にブラウザ内チェック（情報漏洩ゼロ）👇\n"
        f"{APP_URL}?tab=stylometry&sample=ai_es\n\n"
        "※『人間味リライト7大法則』完全版はこちら：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-kindle-kdp-book": (
        "Kindle(KDP)や長文記事を外注するとき、絶対に確認すべき『Wordファイル(.docx)の隠れた証拠』📌\n\n"
        "2万文字以上の原稿なのに、ファイル内部の『編集保存回数（リビジョン）』が【1回】しか残っていない場合、ChatGPT等で出力した文章を丸ごとコピペして1回だけ保存した証拠になります。\n\n"
        "無申告AI本のBANリスクを防ぐため、検収の常識として覚えておいてください✍️",
        "Word(.docx)の保存回数1回（一括コピペ納品）を1秒で検出＆監査証明書PDFを出力できる無料ツール👇\n"
        f"{APP_URL}?tab=document&sample=cw_article\n\n"
        "※外注先へそのまま送れる返金・修正交渉テンプレ集：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-translation-deepl-audit": (
        "英語・中国語翻訳の外注納品で『人間翻訳と偽ったDeepL・ChatGPT直訳』を3秒で見破る3つの特徴📌\n\n"
        "①『このツールはあなたに時間を節約させます』のような英語直訳の無生物主語が残っている\n"
        "② 普段の連絡チャットより漢字率が高く1文の文字数が異常に揃っている\n"
        "③ Word(.docx)の編集履歴が『保存回数1回』のまま\n\n"
        "翻訳ディレクション時の検収メモとして保存どうぞ✍️",
        "納品された翻訳原稿(.docx/.txt)と普段の連絡文を比較し、AI直訳・コピペ確率を数値化する無料監査ツール👇\n"
        f"{APP_URL}?tab=document&sample=stylometry_case\n\n"
        "※差し戻し交渉文面＆監査レポートPDF機能：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-ec-product-copy": (
        "SNS広告や激安通販サイトで『詐欺サイト・偽物販売ページ』を見抜く3秒チェック📌\n\n"
        "最近増えているAI自動生成ショップには特徴があります：\n"
        "① 商品説明に「日々の生活をワンランク上へ導く洗練された逸品」など具体仕様のない美辞麗句が多い\n"
        "② 会社概要・利用規約まで商品説明と全く同じAI文体リズム\n"
        "③ 商品画像にスマホ撮影のEXIF情報がなく指や文字が微妙に不自然\n\n"
        "クレカ入力前の自衛用に保存（いいね）おすすめです🛡️",
        "怪しい通販LPの商品説明文＆商品画像をブラウザ内だけで3秒チェックできる無料真贋ツール👇\n"
        f"{APP_URL}?tab=messenger&sample=cw_article\n\n"
        "※詳しい見分け方ガイド：\n"
        f"{APP_URL}topic-ec-product-copy.html",
    ),
    "topic-fukugyou-scam": (
        "「スマホで簡単・動画を見るだけで日給2万円」系タスク副業のLINE誘導を99%見抜く特徴📌\n\n"
        "① 最初はPayPay数百円を本当に払って信用させた後、高額タスクのために『先に保証金・認証費用を振り込んで』と言ってくる\n"
        "② 案内文の日本語がChatGPT翻訳調で不自然に丁寧\n"
        "③ 個人名義や毎回違う海外口座・電子マネー払いを指定してくる\n\n"
        "身近な人が引っかかる前に注意喚起として保存（いいね）どうぞ🙏",
        "副業案内メッセージの「AI詐欺スクリプト危険度(%)」を3秒診断できる無料チェックツール（サーバー保存ゼロ）👇\n"
        f"{APP_URL}?tab=messenger&sample=scam_dm\n\n"
        "※詳細チェックリスト：\n"
        f"{APP_URL}topic-fukugyou-scam.html",
    ),
    "topic-pr-outsourcing-check": (
        "広報記事やプレスリリースの外注で、一番危険な『ChatGPT要約丸投げ原稿』の見抜き方📌\n\n"
        "取材音声の文字起こしを渡したのに、\n"
        "・『革新的な価値を提供し』『業界のさらなる発展に寄与してまいります』のような空疎な漢語だらけ\n"
        "・Wordファイルの編集保存回数が【1回】だけ\n\n"
        "これが出たら人間が推敲せず一括貼り付けしている濃厚なサインです✍️",
        "未公開プレスリリースもサーバー送信一切なしでWord履歴・AI率チェックできる無料ツール👇\n"
        f"{APP_URL}?tab=document&sample=cw_article\n\n"
        "※角を立てずに修正依頼できる交渉テンプレ集：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-internal-survey-ai": (
        "クラウドワークス等でアンケート・体験談を集める人へ。最近『報酬目当てのChatGPTコピペ回答』が激増しています📌\n\n"
        "無効回答の見抜き方：\n"
        "① 別名義なのに全員『メリットとしては〜、一方で改善点としては〜』と同じ二段構え\n"
        "② 指定文字数(300字)を満たす一般論ばかりで、実際の画面操作や固有の不満がゼロ\n"
        "③ 結びが『今後のさらなる発展に期待します』\n\n"
        "調査データ汚染を防ぐメモとして保存どうぞ👇",
        "アンケート回答やモニター文章のAI生成率・文体一致度を3秒監査できるツール（外部送信なし）👇\n"
        f"{APP_URL}?tab=stylometry&sample=cw_article\n\n"
        "※不正回答への客観的修正・非承認連絡テンプレ：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
}


def _build_threads_pair_for_topic(topic: dict) -> tuple:
    """
    Meta/Threadsアルゴリズム最適化済みの「2連ツリー投稿」ペア (本投稿テキスト[URLなし], リプライテキスト[URLあり]) を生成。
    本投稿から外部URLと定型bot見出しを排除し、会話・共感・問いかけフックでリーチとエンゲージメントを最大化する。
    """
    slug = topic.get("slug", "")
    slug_base = slug.replace(".html", "")
    if slug_base in CUSTOM_VIRAL_HOOKS:
        main_txt, reply_txt = CUSTOM_VIRAL_HOOKS[slug_base]
        if "リプ欄" not in main_txt:
            suffix = "\n（※無料3秒チェッカー＆交渉テンプレはリプ欄👇）"
            if len(main_txt) + len(suffix) <= 495:
                main_txt = main_txt + suffix
            else:
                main_txt = main_txt[: 495 - len(suffix) - 1] + "…" + suffix
        return main_txt[:495], reply_txt[:495]

    h1 = topic.get("h1", "")
    checklist = topic.get("checklist", [])
    point1 = checklist[0] if checklist else topic.get("desc", "")
    point2 = checklist[1] if len(checklist) > 1 else ""
    cta_query = f"?tab={topic.get('cta_tab', 'messenger')}&sample={topic.get('sample_key', 'scam_dm')}"
    tool_url = f"{APP_URL}{cta_query}"

    if slug == "topic-zh-japanese-ai-audit.html":
        main_txt = (
            "做日本亚马逊或手游出海的朋友，有没有遇到过花高价请的日本写手/翻译，交上来的日语文案居然是直接拿ChatGPT敷衍生成的？\n\n"
            f"其实不懂日语也能3秒识破：\n・{point1[:90]}\n"
            + (f"・{point2[:80]}\n" if point2 else "")
            + "\n大家平时都是怎么审核外包日语质量的？免费检测工具放在评论区👇"
        )
        reply_txt = (
            "无需懂日语，浏览器本地3秒检测外包日文AI代写＆Word保存1次铁证👇\n"
            f"{APP_URL}topic-zh-japanese-ai-audit.html\n\n"
            "※含18套可直接复制的日语拒收与退款谈判模板（note支持国际信用卡）：\n"
            "https://note.com/safe_swift4998/n/nbaeef3309977"
        )
    elif slug == "topic-en-japanese-ai-audit.html":
        main_txt = (
            "If you hire freelance Japanese writers or localization agencies, how do you verify they didn't just paste your brief into ChatGPT or DeepL?\n\n"
            f"Even without reading Japanese, two forensic signals give it away instantly:\n• {point1[:100]}\n"
            + (f"• {point2[:90]}\n" if point2 else "")
            + "\nFree browser-only Japanese AI detector linked in the reply below 👇"
        )
        reply_txt = (
            "Zero-trust browser detector for outsourced Japanese content & Word Revision=1 check 👇\n"
            f"{APP_URL}topic-en-japanese-ai-audit.html\n\n"
            "Includes business-grade Japanese rejection/refund templates:\n"
            "https://note.com/safe_swift4998/n/n7e81ed27af4b"
        )
    else:
        point3 = checklist[2] if len(checklist) > 2 else ""
        main_txt = (
            f"これ地味に怖いんですが、最近の「{h1[:42]}」まわりの文章ってパッと見じゃ人間かChatGPTか分からなくなってますよね…。\n\n"
            "見分ける時の一番確実なサインがこの3つ👇\n"
            f"① {point1[:85]}\n"
            + (f"② {point2[:75]}\n" if point2 else "")
            + (f"③ {point3[:70]}\n" if point3 else "")
            + "\nあとで見返して見抜けるように保存（いいね）推奨✍️\n"
            + "（※無料3秒チェッカー＆差し戻しテンプレはリプ欄👇）"
        )
        reply_txt = (
            f"登録不要・外部サーバー送信ゼロで今すぐ3秒真贋チェックできます👇\n{tool_url}\n\n"
            "※差し戻し・交渉テンプレ18種＋Pro全機能コード：\n"
            "🪙 ワンコイン版(¥500)：https://note.com/safe_swift4998/n/nc01f29891fed\n"
            f"👑 総合パス(¥980)：{MAIN_PAID_NOTE_URL}"
        )

    return main_txt[:495], reply_txt[:495]


DEBATE_THREADS_POSTS = [
    {
        "slug": "debate-matching-01",
        "title": "【議論】マッチングアプリ2通目で即LINE誘導＋丁寧すぎる敬語はブロックする？",
        "topic_tag": "マッチングアプリ",
        "text": (
            "マッチングアプリで知り合った人から、まだ2往復目なのに\n"
            "「普段アプリ開かないのでLINEに移動しませんか？」\n"
            "と丁寧すぎる長文敬語が来たら、正直どうしますか？\n\n"
            "A：様子見でLINEを教える\n"
            "B：AI業者・投資詐欺を疑って即ブロックする\n\n"
            "※同じ相手の文章が「AIスクリプト」か3秒で判定できるツールはリプ欄に置きました👇"
        ),
        "reply_text": (
            f"無料・登録不要でメッセージのAI業者確率を3秒判定できます👇\n{APP_URL}?tab=messenger&sample=scam_dm\n\n"
            "※角を立てずに業者か本物か見極めるカマかけ返信テンプレ集：\n"
            "🪙 ワンコイン版(¥500)：https://note.com/safe_swift4998/n/nbb1854050855\n"
            f"👑 総合パス(¥980)：{MAIN_PAID_NOTE_URL}"
        ),
        "target_url": f"{APP_URL}topic-pairs-line.html",
    },
    {
        "slug": "debate-writer-01",
        "title": "【議論】外注ライターの納品記事がWord保存回数1回＆ChatGPT臭い時、全額差し戻す？",
        "topic_tag": "Webライター",
        "text": (
            "Web記事を発注して納品されたWordファイルのプロパティを見たら「編集保存回数：1回」で、文末もChatGPT丸出しの「〜が不可欠です」「総じて〜」だらけだった時、どう対応しますか？\n\n"
            "A：お金を払って自分で全部書き直す\n"
            "B：客観的な証拠を出して修正・キャンセル交渉する\n\n"
            "※Word編集1回の証拠とAI判定を一撃で出せる無料チェッカーはリプ欄👇"
        ),
        "reply_text": (
            f"Word(.docx)の保存回数1回検知＆AI文体監査（ブラウザ内完結・情報漏洩ゼロ）👇\n{APP_URL}?tab=document&sample=cw_article\n\n"
            "※外注先が言い逃れできない検収差し戻し＆返金交渉テンプレ集：\n"
            "🪙 ワンコイン版(¥500)：https://note.com/safe_swift4998/n/nc01f29891fed\n"
            f"👑 総合パス(¥980)：{MAIN_PAID_NOTE_URL}"
        ),
        "target_url": f"{APP_URL}topic-lancers-seo.html",
    },
    {
        "slug": "debate-mercari-01",
        "title": "【議論】メルカリで「実物写真を追加してください」と聞いて無反応なら無在庫確定？",
        "topic_tag": "メルカリ",
        "text": (
            "メルカリで商品説明が明らかにAIテンプレ文（具体的な傷や購入時期の記載ゼロ）の出品者に対して「別角度の実物写真見せてください」とコメントしたら無言スルーされた件。\n\n"
            "これって無在庫転売・詐欺出品と見てスルーが正解ですか？皆さんはこういう出品どう見分けてます？\n\n"
            "※出品文AI度＆画像EXIF/ELAを3秒で調べるツールはリプ欄👇"
        ),
        "reply_text": (
            f"出品画像のスマホ撮影EXIF有無・AI生成ヒートマップ（ELA）解析ツール👇\n{APP_URL}?tab=photo_report\n\n"
            "※無在庫業者を一撃で炙り出す確認コメントテンプレ集：\n"
            "🪙 ワンコイン版(¥500)：https://note.com/safe_swift4998/n/n17eb8de71055\n"
            f"👑 総合パス(¥980)：{MAIN_PAID_NOTE_URL}"
        ),
        "target_url": f"{APP_URL}topic-mercari-description.html",
    },
    {
        "slug": "debate-matching-02",
        "title": "婚活アプリのプロフィール文がChatGPT代筆だったら会う前にナシ？",
        "topic_tag": "マッチングアプリ",
        "text": (
            "婚活アプリでやり取りしてる相手、自己紹介文はめちゃくちゃ論理的で誠実なのに、メッセージだけ急に砕けすぎて別人の日本語になる現象に遭遇した人います？\n\n"
            "AIでプロフや初回挨拶だけ綺麗に代筆してもらうのってアリ派？ナシ派？\n\n"
            "（※「普段の会話」と「長文プロフ」が同一人物か文体指紋で照合できるツールはリプ欄👇）"
        ),
        "reply_text": (
            f"2つの文章の漢字率・文長リズムから「本人作かAI代筆か」を3秒監査👇\n{APP_URL}?tab=stylometry&sample=stylometry_case\n\n"
            "※婚活AI代筆見極めガイド＆ワンコインパス(¥500)：\n"
            "https://note.com/safe_swift4998/n/n0a3584f77250"
        ),
        "target_url": f"{APP_URL}topic-konkatsu-profile.html",
    },
    {
        "slug": "debate-writer-02",
        "title": "YouTube台本外注でAI生成を少し言い換えただけの納品は契約違反？",
        "topic_tag": "Webライター",
        "text": (
            "YouTube解説動画の台本外注で「ChatGPTの出力を語尾だけ変えて納品してくるライター」が急増してるけど、発注者側からするとこれってアウトですか？セーフですか？\n\n"
            "視聴維持率ガタ落ちするし重複判定リスクもあるから、納品前の文体チェックが必須になってきてる…\n\n"
            "（※応募時チャットと納品台本のズレを数値化するツールはリプ欄👇）"
        ),
        "reply_text": (
            f"応募文面と納品台本の文体乖離を数値化する無料チェッカー👇\n{APP_URL}?tab=stylometry&sample=stylometry_case\n\n"
            "※YouTube台本AI丸投げの差し戻しテンプレ(¥500)：\n"
            "https://note.com/safe_swift4998/n/n53dc9f139953"
        ),
        "target_url": f"{APP_URL}topic-youtube-script.html",
    },
    {
        "slug": "debate-jobhunt-01",
        "title": "就活ESのガクチカにChatGPT使うのって人事は実際どこまでバレてる？",
        "topic_tag": "就活",
        "text": (
            "就活のESやガクチカ作成、生成AIを使う学生が当たり前になってきたけど、人事側もAI検知チェックを入れ始めてるの知ってますか？\n\n"
            "「まず第一に」「再現性を持って貢献」が入ってると即AI判定されるらしいけど、添削レベルならアリ？丸投げは絶対落ちる？\n\n"
            "（※提出前に自分のESのAI疑惑％を調べる無料チェッカーはリプ欄👇）"
        ),
        "reply_text": (
            f"提出前にES・ガクチカのAI疑惑スコアと危険箇所をセルフチェック（外部保存ゼロ）👇\n{APP_URL}?tab=stylometry&sample=ai_es\n\n"
            "※AIっぽさを消すリライト法則＆面接深掘り対策(¥500)：\n"
            "https://note.com/safe_swift4998/n/nfc9a0752197f"
        ),
        "target_url": f"{APP_URL}topic-gakuchika-es.html",
    },
    {
        "slug": "debate-matching-03",
        "title": "アプリの初回メッセージで褒めちぎり＋不思議な縁を感じるは業者確定？",
        "topic_tag": "マッチングアプリ",
        "text": (
            "「プロフィールを拝見して、とても誠実で素敵な方だなと思いました😊 価値観に不思議な縁を感じます」\n\n"
            "こういう映画の翻訳みたいな綺麗な日本語が初回メッセで飛んできたら、100%ロマンス詐欺かAI自動返信ボットだと思って身構えますよね…？\n\n"
            "（※詐欺スクリプト警戒度を3秒で判定できるツールはリプ欄👇）"
        ),
        "reply_text": (
            f"LINE誘導・ロマンス詐欺スクリプト危険度(%)をブラウザ内で3秒判定👇\n{APP_URL}?tab=messenger&sample=scam_dm\n\n"
            f"👑 撃退・見極めテンプレ集(¥980)：{MAIN_PAID_NOTE_URL}"
        ),
        "target_url": f"{APP_URL}topic-sns-romance.html",
    },
    {
        "slug": "debate-writer-03",
        "title": "記事単価1円以下で「ChatGPT禁止」って発注側が言うのは無理がある？",
        "topic_tag": "Webライター",
        "text": (
            "クラウドソーシング界隈でよく見る議論：\n"
            "文字単価0.5円以下の案件で「ChatGPT丸投げ禁止・リサーチ必須」と求めるのは発注側のわがまま？それとも規約違反のコピペ納品をするライターが悪い？\n\n"
            "どちらの意見も多いですが、検収トラブルを減らす客観的な判断基準についてリプ欄に置いてます👇"
        ),
        "reply_text": (
            f"発注者・ライター双方が客観スコアで品質確認できるゼロトラスト監査ツール👇\n{APP_URL}?tab=document&sample=cw_article\n\n"
            "🪙 外注検収・品質合意用テンプレート(¥500)：\n"
            "https://note.com/safe_swift4998/n/nc01f29891fed"
        ),
        "target_url": f"{APP_URL}lp-crowdworks.html",
    },
    {
        "slug": "debate-jobhunt-02",
        "title": "大学の課題レポート、AI使用が教授にバレる決定的な瞬間っていつ？",
        "topic_tag": "就活",
        "text": (
            "大学の期末レポートで「ChatGPTで書いた学生」が教授に一発でバレる一番の理由、文章の内容じゃなくて『Wordファイルの編集履歴（保存1回）』と『普段のリアクションペーパーとの文体差』らしい。\n\n"
            "正直、AIチェックって大学側やりすぎだと思う？それとも当然？\n\n"
            "（※自分のレポートがAI判定されないか事前チェックする無料ツールはリプ欄👇）"
        ),
        "reply_text": (
            f"提出前にWord(.docx)保存回数とAI判定率をローカルチェック（外部送信なし）👇\n{APP_URL}?tab=document&sample=ai_es\n\n"
            f"👑 人間味リライト7大法則＆全機能解除パス(¥980)：{MAIN_PAID_NOTE_URL}"
        ),
        "target_url": f"{APP_URL}topic-univ-report.html",
    },
    {
        "slug": "debate-matching-04",
        "title": "美女アイコンのSNS DM「投資や暗号資産に興味ありますか？」のAI確率",
        "topic_tag": "マッチングアプリ",
        "text": (
            "Xやインスタで雰囲気イケメン・美女アイコンから「こんにちは！普段のお仕事は何をされていますか？😊」とDMが来た時、画像と文面の両方をフォレンジック解析にかけると9割以上が「EXIF欠損のAI生成画像＋ChatGPT自動文面」になる。\n\n"
            "皆さんは最近こういうAIアカウントのDMどれくらい届きます？\n\n"
            "（※アイコン画像のELA実写/AI解析ツールはリプ欄👇）"
        ),
        "reply_text": (
            f"相手のアイコン画像をアップロードしてAI生成ヒートマップ(ELA)を見る👇\n{APP_URL}?tab=photo_report\n\n"
            f"👑 投資・ロマンス詐欺撃退テンプレ集(¥980)：{MAIN_PAID_NOTE_URL}"
        ),
        "target_url": f"{APP_URL}topic-instagram-invest-dm.html",
    },
    {
        "slug": "debate-writer-04",
        "title": "SEOメディアのAI記事大量投下ってGoogle検索順位にまだ効く？落ちる？",
        "topic_tag": "Webライター",
        "text": (
            "自社メディアを運営してる方に聞きたい：\n"
            "「ChatGPTで作った記事を無修正で大量公開」するのと、「ライターの一次体験入り記事だけを厳選公開」するの、最近のGoogleアップデート後の順位推移ってどうですか？\n\n"
            "AIコピペ記事でドメイン評価落とさないための事前検収ツールをリプ欄に置いておきます👇"
        ),
        "reply_text": (
            f"公開前に納品記事の「バースト性（文長揺らぎCV）」とAI率を監査👇\n{APP_URL}?tab=stylometry&sample=cw_article\n\n"
            "🪙 SEO外注監査用ワンコインパス(¥500)：\n"
            "https://note.com/safe_swift4998/n/nc01f29891fed"
        ),
        "target_url": f"{APP_URL}topic-seo-agency-audit.html",
    },
    {
        "slug": "debate-mercari-02",
        "title": "フリマ出品のAI自動生成説明文機能って買う側からすると正直ありがたい？邪魔？",
        "topic_tag": "メルカリ",
        "text": (
            "フリマアプリの「AIが商品説明文を自動作成してくれる機能」、出品者には便利だけど買う側からすると『使用感や傷のリアルな記載が一切ない綺麗なテンプレ文』ばかりになって余計買いにくくないですか？\n\n"
            "AI出品テンプレと悪質無在庫業者を見分けるチェックリスト＆画像診断ツールはリプ欄👇"
        ),
        "reply_text": (
            f"出品画像の圧縮誤差(ELA)＆商品説明AI度チェックツール👇\n{APP_URL}?tab=photo_report\n\n"
            f"👑 無在庫見極め確認コメントテンプレ集(¥980)：{MAIN_PAID_NOTE_URL}"
        ),
        "target_url": f"{APP_URL}lp-mercari.html",
    },
    {
        "slug": "debate-matching-05",
        "title": "「叔父がアナリストで暗号資産の配当が…」が1発でアウトだと分かる理由",
        "topic_tag": "マッチングアプリ",
        "text": (
            "ロマンス詐欺アカウントのテンプレで「実は叔父が金融アナリストで」「AI配当の資産運用レクチャーを受けていて」が何年も使われ続けてるの、なぜ変えないんだろう？\n\n"
            "ChatGPTで文面だけ毎回収めても、誘導ワードのパターンは隠せないんですよね…\n\n"
            "（※怪しい長文DMの業者スコアを3秒判定できるツールはリプ欄👇）"
        ),
        "reply_text": (
            f"詐欺誘導スクリプト警戒度チェッカー（登録不要・端末内解析）👇\n{APP_URL}?tab=messenger&sample=scam_dm\n\n"
            "🪙 マッチングアプリ業者対策ガイド(¥500)：\n"
            "https://note.com/safe_swift4998/n/nbb1854050855"
        ),
        "target_url": f"{APP_URL}lp-matching.html",
    },
    {
        "slug": "debate-writer-05",
        "title": "部下の「日報・週報」が毎日ChatGPT出力だったら上司として指摘する？スルーする？",
        "topic_tag": "Webライター",
        "text": (
            "新人や部下から提出される日報・研修レポートが、毎日『本日の業務を通じて課題の可視化が不可欠であると再認識いたしました』みたいに完全ChatGPT出力だったら、上司として注意しますか？効率化と割り切りますか？\n\n"
            "（普段のチャット文とレポートの文体乖離を比較できる無料ツールはリプ欄👇）"
        ),
        "reply_text": (
            f"普段のSlack/LINE文と提出日報の文体乖離(AI代筆率)を比較👇\n{APP_URL}?tab=stylometry&sample=stylometry_case\n\n"
            f"👑 全機能アンロックパス(¥980)：{MAIN_PAID_NOTE_URL}"
        ),
        "target_url": f"{APP_URL}topic-daily-report.html",
    },
    {
        "slug": "debate-jobhunt-03",
        "title": "推薦入試・奨学金エッセイの「AI代筆疑惑」、自分で書いたのに誤検知されない対策",
        "topic_tag": "就活",
        "text": (
            "自分の言葉で一生懸命書いたのに、文章が真面目で整いすぎてるせいでAIチェッカーに『AI確率80%』と誤判定される悲劇が起きてるの知ってました？\n\n"
            "一文の長さに緩急（短い文と長い文のミックス）をつけるだけでAI誤検知は劇的に減ります。\n\n"
            "（※提出前に『AI誤検知リスク』を無料テストできるツールはリプ欄👇）"
        ),
        "reply_text": (
            f"提出前の文章の「文長揺らぎ(CV)」とAI判定スコアをセルフチェック👇\n{APP_URL}?tab=stylometry&sample=ai_es\n\n"
            "🪙 誤検知回避リライト解説＆チェックパス(¥500)：\n"
            "https://note.com/safe_swift4998/n/n0d8acbad0e15"
        ),
        "target_url": f"{APP_URL}topic-scholarship-essay.html",
    },
]


def generate_threads_post_queue(topics: list = None) -> list:
    """全SEOトピック42本＋二択議論型15本＝計57本のThreads 2連ツリー投稿キューを生成"""
    if topics is None:
        topics = list(seo.SEO_TOPICS)
        if len(topics) <= 20:
            try:
                import daily_pdca_engine as pdca_mod

                existing = {t["slug"] for t in topics}
                for cand in pdca_mod.EXPANSION_POOL:
                    if cand["slug"] not in existing:
                        topics.append(cand)
                        existing.add(cand["slug"])
            except Exception:
                pass

    def _priority_key(t):
        sb = t["slug"].replace(".html", "")
        return (0, PRIORITY_SLUGS.index(sb)) if sb in PRIORITY_SLUGS else (1, sb)

    ordered_topics = sorted(topics, key=_priority_key)

    base_queue = []
    for t in ordered_topics:
        slug_base = t["slug"].replace(".html", "")
        main_text, reply_text = _build_threads_pair_for_topic(t)
        base_queue.append(
            {
                "slug": slug_base,
                "title": t.get("h1", ""),
                "topic_tag": _select_threads_topic_tag(slug_base),
                "char_count": len(main_text),
                "text": main_text[:495],
                "reply_text": reply_text[:495],
                "target_url": f"{APP_URL}{t['slug']}",
                "checkout_url": MAIN_PAID_NOTE_URL,
            }
        )

    debate_items = []
    for d in DEBATE_THREADS_POSTS:
        txt = d["text"][:495]
        rtxt = d["reply_text"][:495]
        debate_items.append(
            {
                "slug": d["slug"],
                "title": d["title"],
                "topic_tag": d["topic_tag"],
                "char_count": len(txt),
                "text": txt,
                "reply_text": rtxt,
                "target_url": d["target_url"],
                "checkout_url": MAIN_PAID_NOTE_URL,
            }
        )

    # 先頭3本の議論型を最優先枠へ差し込み、残り12本を後ろへ連結（計57本）
    combined = debate_items[:3] + base_queue + debate_items[3:]
    queue = []
    for idx, entry in enumerate(combined, 1):
        queue.append({"index": idx, **entry})

    with open(THREADS_QUEUE_PATH, "w", encoding="utf-8") as f:
        json.dump(queue, f, ensure_ascii=False, indent=2)

    return queue


def _parse_threads_cookie_str(raw_cookie: str) -> dict:
    cookies = {}
    raw = (raw_cookie or "").strip()
    if not raw:
        return cookies
    if "=" not in raw:
        cookies["sessionid"] = raw
        return cookies
    for part in raw.split(";"):
        if "=" in part:
            k, v = part.strip().split("=", 1)
            if k.strip():
                cookies[k.strip()] = v.strip()
    return cookies


def has_threads_auth() -> dict:
    access_token = os.getenv("THREADS_ACCESS_TOKEN", "").strip()
    user_id = os.getenv("THREADS_USER_ID", "").strip()
    raw_cookie = os.getenv("THREADS_SESSION_COOKIE", "").strip()
    if access_token and user_id:
        return {"configured": True, "auth_type": "official_api"}
    if raw_cookie:
        cookies = _parse_threads_cookie_str(raw_cookie)
        if cookies.get("sessionid"):
            return {"configured": True, "auth_type": "session_cookie"}
    return {"configured": False, "auth_type": None}


def _select_threads_topic_tag(slug: str) -> str:
    """Threads公式APIの topic_tag パラメータ用（1〜50文字、ピリオド・アンパサンド禁止）"""
    s = (slug or "").lower()
    if any(k in s for k in ("lancers", "crowdworks", "seo", "pr-", "translation", "kindle")):
        return "Webライター"
    if any(k in s for k in ("youtube", "tiktok")):
        return "動画編集"
    if any(k in s for k in ("pairs", "konkatsu", "romance", "counseling")):
        return "マッチングアプリ"
    if any(k in s for k in ("gakuchika", "univ", "book", "scholarship", "nursing", "civil", "programming")):
        return "就活"
    if any(k in s for k in ("mercari", "ec-")):
        return "メルカリ"
    if "zh-" in s:
        return "跨境电商"
    if "en-" in s:
        return "Localization"
    if any(k in s for k in ("salon", "openchat", "instagram", "giveaway", "fukugyou")):
        return "副業"
    return "ChatGPT"


def _publish_official_threads_item(
    user_id: str,
    access_token: str,
    text: str,
    reply_to_id: str = None,
    topic_tag: str = None,
    image_url: str = None,
    _allow_text_fallback: bool = True,
) -> dict:
    """単一のThreads投稿（画像付きIMAGE または テキストTEXT・リプライ）を作成・待機・リトライ付きで公開"""
    use_image = (reply_to_id is None) and bool(image_url)
    media_type = "IMAGE" if use_image else "TEXT"
    create_data = {
        "media_type": media_type,
        "text": text[:495],
        "access_token": access_token,
    }
    if use_image:
        create_data["image_url"] = image_url
    if reply_to_id:
        create_data["reply_to_id"] = reply_to_id
    elif topic_tag:
        create_data["topic_tag"] = topic_tag

    r_create = requests.post(
        f"https://graph.threads.net/v1.0/{user_id}/threads",
        data=create_data,
        timeout=15,
    )
    if r_create.status_code not in (200, 201) and "topic_tag" in create_data:
        create_data.pop("topic_tag", None)
        r_create = requests.post(
            f"https://graph.threads.net/v1.0/{user_id}/threads",
            data=create_data,
            timeout=15,
        )
    if r_create.status_code not in (200, 201):
        if use_image and _allow_text_fallback:
            return _publish_official_threads_item(
                user_id,
                access_token,
                text,
                reply_to_id=reply_to_id,
                topic_tag=topic_tag,
                image_url=None,
                _allow_text_fallback=False,
            )
        return {"ok": False, "method": "official_api", "media_type": media_type, "step": "create", "status": r_create.status_code, "error": r_create.text[:250]}

    creation_id = r_create.json().get("id")
    if not creation_id:
        if use_image and _allow_text_fallback:
            return _publish_official_threads_item(
                user_id,
                access_token,
                text,
                reply_to_id=reply_to_id,
                topic_tag=topic_tag,
                image_url=None,
                _allow_text_fallback=False,
            )
        return {"ok": False, "method": "official_api", "media_type": media_type, "step": "no_creation_id", "error": r_create.text[:250]}

    # コンテナ処理完了待ち＋最大3回リトライ（画像処理時間も含め十分な待機）
    last_err = None
    for attempt in range(3):
        time.sleep((6 if use_image else 4) + attempt * 3)
        r_pub = requests.post(
            f"https://graph.threads.net/v1.0/{user_id}/threads_publish",
            data={
                "creation_id": creation_id,
                "access_token": access_token,
            },
            timeout=15,
        )
        if r_pub.status_code in (200, 201):
            post_id = r_pub.json().get("id")
            permalink = None
            try:
                r_meta = requests.get(
                    f"https://graph.threads.net/v1.0/{post_id}",
                    params={"fields": "id,permalink,timestamp", "access_token": access_token},
                    timeout=10,
                )
                if r_meta.status_code == 200:
                    permalink = r_meta.json().get("permalink")
            except Exception:
                pass
            return {
                "ok": True,
                "method": "official_api",
                "media_type": media_type,
                "image_url": image_url if use_image else None,
                "post_id": post_id,
                "permalink": permalink,
                "status_code": r_pub.status_code,
            }
        last_err = f"HTTP {r_pub.status_code}: {r_pub.text[:200]}"

    if use_image and _allow_text_fallback:
        fb = _publish_official_threads_item(
            user_id,
            access_token,
            text,
            reply_to_id=reply_to_id,
            topic_tag=topic_tag,
            image_url=None,
            _allow_text_fallback=False,
        )
        fb["image_fallback_reason"] = last_err
        return fb

    return {"ok": False, "method": "official_api", "media_type": media_type, "step": "publish_retry_exhausted", "error": last_err}


def post_to_threads(post_text: str, reply_text: str = None, topic_tag: str = None, image_url: str = None) -> dict:
    """
    Meta公式Threads API（方式A：図解画像＋URLなしフック＋topic_tag ＋ 自動リプライ[URLあり]の2連ツリー投稿）
    またはブラウザセッションCookie API（方式B）でThreadsへ投稿
    """
    access_token = os.getenv("THREADS_ACCESS_TOKEN", "").strip()
    user_id = os.getenv("THREADS_USER_ID", "").strip()

    # 方式A: Meta公式 Threads Publishing API
    if access_token and user_id:
        try:
            main_res = _publish_official_threads_item(
                user_id,
                access_token,
                post_text,
                topic_tag=topic_tag,
                image_url=image_url,
            )
            if not main_res.get("ok"):
                return main_res

            # 2投稿目（URL付きリプライ）を自動接続して2連ツリー化
            if reply_text and main_res.get("post_id"):
                reply_res = _publish_official_threads_item(
                    user_id, access_token, reply_text, reply_to_id=main_res["post_id"]
                )
                main_res["reply_ok"] = reply_res.get("ok", False)
                main_res["reply_post_id"] = reply_res.get("post_id")
                main_res["reply_permalink"] = reply_res.get("permalink")
                if not reply_res.get("ok"):
                    main_res["reply_error"] = reply_res.get("error")
            return main_res
        except Exception as e:
            return {"ok": False, "method": "official_api", "error": str(e)}

    # 方式B: WebセッションCookie API (fallback)
    raw_cookie = os.getenv("THREADS_SESSION_COOKIE", "").strip()
    cookies = _parse_threads_cookie_str(raw_cookie)
    if not cookies.get("sessionid"):
        return {"ok": False, "method": "none", "error": "THREADS_ACCESS_TOKEN or THREADS_SESSION_COOKIE not configured"}

    csrf_token = cookies.get("csrftoken", "")
    ds_user_id = cookies.get("ds_user_id", "")
    if not ds_user_id and "%3A" in cookies["sessionid"]:
        ds_user_id = cookies["sessionid"].split("%3A", 1)[0]
    elif not ds_user_id and ":" in cookies["sessionid"]:
        ds_user_id = cookies["sessionid"].split(":", 1)[0]

    upload_id = str(int(time.time() * 1000))
    combined = (post_text + "\n\n" + (reply_text or ""))[:495]
    payload_dict = {
        "text_post_app_info": json.dumps({"reply_control": 0}),
        "timezone_offset": "32400",
        "source_type": "4",
        "caption": combined,
        "upload_id": upload_id,
        "publish_mode": "text_post",
    }
    if ds_user_id:
        payload_dict["_uid"] = ds_user_id

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "X-IG-App-ID": "238260118697367",
        "X-CSRFToken": csrf_token,
        "X-Requested-With": "XMLHttpRequest",
        "Origin": "https://www.threads.net",
        "Referer": "https://www.threads.net/",
        "Content-Type": "application/x-www-form-urlencoded",
    }

    try:
        signed_body = f"SIGNATURE.{json.dumps(payload_dict, ensure_ascii=False)}"
        r_web = requests.post(
            "https://www.threads.net/api/v1/media/configure_text_only_post/",
            cookies=cookies,
            headers=headers,
            data={"signed_body": signed_body},
            timeout=15,
        )
        if r_web.status_code in (200, 201):
            resp_json = r_web.json()
            media = resp_json.get("media", {})
            return {
                "ok": resp_json.get("status") == "ok" or bool(media.get("pk")),
                "method": "session_cookie",
                "post_id": media.get("pk") or media.get("id"),
                "code": media.get("code"),
                "status_code": r_web.status_code,
            }
        return {"ok": False, "method": "session_cookie", "status_code": r_web.status_code, "error": r_web.text[:250]}
    except Exception as e:
        return {"ok": False, "method": "session_cookie", "error": str(e)}


def fetch_threads_live_insights() -> dict:
    """Threads公式APIから公開済み全投稿のViews・Likes・Replies・Repostsを実測集計"""
    access_token = os.getenv("THREADS_ACCESS_TOKEN", "").strip()
    if not access_token or not os.path.exists(THREADS_PUBLISHED_LOG):
        return {"authenticated": False, "total_views": 0, "total_likes": 0, "total_replies": 0, "top_posts": []}

    try:
        with open(THREADS_PUBLISHED_LOG, "r", encoding="utf-8") as f:
            published_log = json.load(f)
    except Exception:
        return {"authenticated": False, "total_views": 0, "total_likes": 0, "total_replies": 0, "top_posts": []}

    total_views = 0
    total_likes = 0
    total_replies = 0
    total_reposts = 0
    posts_stats = []

    for slug, info in published_log.items():
        pid = info.get("post_id")
        if not pid:
            continue
        try:
            r = requests.get(
                f"https://graph.threads.net/v1.0/{pid}/insights",
                params={"metric": "views,likes,replies,reposts,quotes", "access_token": access_token},
                timeout=10,
            )
            if r.status_code != 200:
                continue
            data = r.json().get("data", [])
            m = {x["name"]: x["values"][0]["value"] for x in data if x.get("values")}
            v = int(m.get("views", 0))
            l = int(m.get("likes", 0))
            rep = int(m.get("replies", 0))
            rp = int(m.get("reposts", 0))
            total_views += v
            total_likes += l
            total_replies += rep
            total_reposts += rp
            posts_stats.append(
                {
                    "slug": slug,
                    "permalink": info.get("permalink"),
                    "views": v,
                    "likes": l,
                    "replies": rep,
                    "reposts": rp,
                }
            )
        except Exception:
            continue

    posts_stats.sort(key=lambda x: (x["views"], x["likes"]), reverse=True)
    return {
        "authenticated": True,
        "posts_measured": len(posts_stats),
        "total_views": total_views,
        "total_likes": total_likes,
        "total_replies": total_replies,
        "total_reposts": total_reposts,
        "top_posts": posts_stats[:5],
    }


def run_threads_auto_syndication(max_posts_per_run: int = 1, topics: list = None, use_image_card: bool = False) -> dict:
    queue = generate_threads_post_queue(topics=topics)

    published_log = {}
    if os.path.exists(THREADS_PUBLISHED_LOG):
        try:
            with open(THREADS_PUBLISHED_LOG, "r", encoding="utf-8") as f:
                published_log = json.load(f)
        except Exception:
            published_log = {}

    auth = has_threads_auth()
    if not auth["configured"]:
        return {
            "mode": "queue_ready_awaiting_auth",
            "api_authenticated": False,
            "queued_total": len(queue),
            "published_total": len(published_log),
            "newly_published": 0,
            "last_error": None,
            "message": f"Threads認証待ち（投稿キュー全{len(queue)}本生成済 / 公開済 {len(published_log)}本・THREADS_SESSION_COOKIE または Meta公式API設定待ち）",
        }

    results = []
    posted_count = 0
    last_error = None
    for item in queue:
        if item["slug"] in published_log:
            continue
        t_tag = item.get("topic_tag") or _select_threads_topic_tag(item["slug"])
        local_card = os.path.join(ROOT_DIR, "docs", "cards", f"{item['slug']}.png")
        img_url = f"{APP_URL}cards/{item['slug']}.png" if (use_image_card and os.path.exists(local_card)) else None
        res = post_to_threads(item["text"], reply_text=item.get("reply_text"), topic_tag=t_tag, image_url=img_url)
        results.append({"slug": item["slug"], "topic_tag": t_tag, **res})
        if res.get("ok"):
            published_log[item["slug"]] = {
                "published_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "method": res.get("method"),
                "media_type": res.get("media_type", "TEXT"),
                "image_url": res.get("image_url"),
                "post_id": res.get("post_id"),
                "permalink": res.get("permalink"),
                "reply_post_id": res.get("reply_post_id"),
                "reply_permalink": res.get("reply_permalink"),
                "topic_tag": t_tag,
                "format": "2_step_tree_image_card_with_topic_tag" if res.get("media_type") == "IMAGE" else "2_step_tree_no_url_hook_with_topic_tag",
                "code": res.get("code"),
                "title": item["title"],
            }
            with open(THREADS_PUBLISHED_LOG, "w", encoding="utf-8") as f:
                json.dump(published_log, f, ensure_ascii=False, indent=2)
            posted_count += 1
            if posted_count >= max_posts_per_run:
                break
            time.sleep(2.0)
        else:
            last_error = res.get("error") or str(res)
            break

    insights = fetch_threads_live_insights()

    return {
        "mode": f"threads_{auth['auth_type']}_live",
        "api_authenticated": True,
        "queued_total": len(queue),
        "published_total": len(published_log),
        "newly_published": posted_count,
        "last_error": last_error,
        "insights": insights,
        "results": results,
        "message": (
            f"Threads 2連ツリー自動投稿稼働中（公開済: {len(published_log)}本 / 今回新規: {posted_count}本 / "
            f"累計Views: {insights.get('total_views', 0)} / Likes: {insights.get('total_likes', 0)}"
            + (f" / エラー: {last_error[:60]}" if last_error else "")
            + "）"
        ),
    }


if __name__ == "__main__":
    out = run_threads_auto_syndication(max_posts_per_run=1)
    print(json.dumps(out, ensure_ascii=False, indent=2))
