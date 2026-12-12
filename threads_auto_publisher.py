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
        "副業や投資のLINEオープンチャットで「先生のおかげで今月も利益出ました！感謝しかありません！」って投稿してる別々の人たち、文章を文体比較ツールにかけたら全部同じAIボットだった話。\n\n"
        "最近のサクラは全員口調が微妙に違うけど、句読点と文長の均一性（バースト性）までは隠せないんですよね…。\n\n"
        "怪しいDMや勧誘文を3秒で診断できるツールをリプ欄に置いておきます👇",
        "LINE・SNSの副業勧誘・投資詐欺スクリプト3秒判定ツール（外部サーバー送信ゼロ）👇\n"
        f"{APP_URL}?tab=messenger&sample=scam_dm\n\n"
        "※業者を安全に撃退するカマかけ返信テンプレ集はこちら：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-instagram-invest-dm": (
        "インスタのDMで「素敵な世界観ですね😊 普段お仕事は何されてるんですか？」から始まって3日後に投資話してくるアカウント、あれ全部ChatGPTの自動スクリプトなんですよね。\n\n"
        "試しにプロフ画像をELA解析にかけたら、スマホ撮影のEXIF情報がゼロで完全にAI生成画像だった。\n\n"
        "DM文面もアイコン画像も3秒で真贋チェックできるツールをリプ欄に置きました👇",
        "インスタDMのAI業者スクリプト＆AI美女アイコン真贋チェッカー（登録不要）👇\n"
        f"{APP_URL}?tab=messenger&sample=scam_dm\n\n"
        "※詳細ガイド：\n"
        f"{APP_URL}topic-instagram-invest-dm.html",
    ),
    "topic-civil-service-essay": (
        "昇進論文や公務員の小論文、ChatGPTに下書き作らせた人の答案って採点官からすると一発でバレるらしい。\n\n"
        "理由は「まず第一に」「一方で〜も課題として存在します」「不可欠である」の3点セットと、すべての文が50文字前後で綺麗に揃いすぎてるから。\n\n"
        "提出前に自分の文章の『AIっぽさ（％）』と『文長のリズム』だけセルフチェックしておくと安心です。リプ欄にツール貼っておきます👇",
        "小論文・昇進論文・ESのAI判定セルフチェック（入力データはブラウザ内完結・外部保存ゼロ）👇\n"
        f"{APP_URL}?tab=stylometry&sample=ai_es\n\n"
        "※AI検知アルゴリズムを突破する『人間味リライト7大法則』はこちら：\n"
        f"{MAIN_PAID_NOTE_URL}",
    ),
    "topic-kindle-kdp-book": (
        "Kindle（KDP）の電子書籍を2万円で外注したら、2万文字なのにWordの保存回数が「1回」だった件。\n\n"
        "AI一括生成の原稿をそのまま出版すると、Amazonから無申告スパム扱いでアカウントごとBANされるリスクがあるから本当に笑えない…。\n\n"
        "検収前にWordファイル(.docx)をドロップするだけで編集履歴とAI率を監査できるツールをリプ欄に置いておきます👇",
        "Word(.docx)「保存回数1回＝一括コピペ」検知＆AI丸投げ監査ツール👇\n"
        f"{APP_URL}?tab=document&sample=cw_article\n\n"
        "※外注先への返金交渉テンプレ＆監査証明書PDF出力パス：\n"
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
        main_txt = (
            f"最近ほんと増えてる「{h1[:48]}」問題。\n\n"
            "人間が書いた文章か、ChatGPT丸投げ・業者テンプレかを見抜くときに一番わかりやすい特徴がこれ👇\n"
            f"・{point1[:90]}\n"
            + (f"・{point2[:75]}\n" if point2 else "")
            + "\nみなさんも「これAIっぽいな…」ってモヤっとした経験ありますか？\n"
            "（ブラウザ内だけで3秒判定できる無料ツールはリプ欄に置きました👇）"
        )
        reply_txt = (
            f"登録不要・外部サーバー保存ゼロで今すぐ3秒判定できます👇\n{tool_url}\n\n"
            f"※詳しい見抜き方＆証拠テンプレはこちら：\n{APP_URL}{slug}"
        )

    return main_txt[:495], reply_txt[:495]


def generate_threads_post_queue(topics: list = None) -> list:
    """全SEOトピックのThreads 2連ツリー投稿キュー（500文字以内）をCVR優先順で生成し threads_posts_ready.json に保存"""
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

    queue = []
    for idx, t in enumerate(ordered_topics, 1):
        slug_base = t["slug"].replace(".html", "")
        main_text, reply_text = _build_threads_pair_for_topic(t)
        queue.append(
            {
                "index": idx,
                "slug": slug_base,
                "title": t.get("h1", ""),
                "char_count": len(main_text),
                "text": main_text,
                "reply_text": reply_text,
                "target_url": f"{APP_URL}{t['slug']}",
                "checkout_url": MAIN_PAID_NOTE_URL,
            }
        )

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
) -> dict:
    """単一のThreads投稿（またはリプライ）を作成・待機・リトライ付きで確実に公開"""
    create_data = {
        "media_type": "TEXT",
        "text": text[:495],
        "access_token": access_token,
    }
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
        return {"ok": False, "method": "official_api", "step": "create", "status": r_create.status_code, "error": r_create.text[:250]}

    creation_id = r_create.json().get("id")
    if not creation_id:
        return {"ok": False, "method": "official_api", "step": "no_creation_id", "error": r_create.text[:250]}

    # コンテナ処理完了待ち＋最大3回リトライ（一時的な処理中エラーによるサイレント失敗を防止）
    last_err = None
    for attempt in range(3):
        time.sleep(4 + attempt * 3)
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
                "post_id": post_id,
                "permalink": permalink,
                "status_code": r_pub.status_code,
            }
        last_err = f"HTTP {r_pub.status_code}: {r_pub.text[:200]}"

    return {"ok": False, "method": "official_api", "step": "publish_retry_exhausted", "error": last_err}


def post_to_threads(post_text: str, reply_text: str = None, topic_tag: str = None) -> dict:
    """
    Meta公式Threads API（方式A：本投稿[URLなし＋topic_tag]＋自動リプライ[URLあり]の2連ツリー投稿）
    またはブラウザセッションCookie API（方式B）でThreadsへ投稿
    """
    access_token = os.getenv("THREADS_ACCESS_TOKEN", "").strip()
    user_id = os.getenv("THREADS_USER_ID", "").strip()

    # 方式A: Meta公式 Threads Publishing API
    if access_token and user_id:
        try:
            main_res = _publish_official_threads_item(user_id, access_token, post_text, topic_tag=topic_tag)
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


def run_threads_auto_syndication(max_posts_per_run: int = 1, topics: list = None) -> dict:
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
        t_tag = _select_threads_topic_tag(item["slug"])
        res = post_to_threads(item["text"], reply_text=item.get("reply_text"), topic_tag=t_tag)
        results.append({"slug": item["slug"], "topic_tag": t_tag, **res})
        if res.get("ok"):
            published_log[item["slug"]] = {
                "published_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "method": res.get("method"),
                "post_id": res.get("post_id"),
                "permalink": res.get("permalink"),
                "reply_post_id": res.get("reply_post_id"),
                "reply_permalink": res.get("reply_permalink"),
                "topic_tag": t_tag,
                "format": "2_step_tree_no_url_hook_with_topic_tag",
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
