import os
from PIL import Image, ImageDraw, ImageFont

import auto_seo_publisher as seo
import daily_pdca_engine as pdca

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_CARDS_DIR = os.path.join(ROOT_DIR, "static", "cards")
DOCS_CARDS_DIR = os.path.join(ROOT_DIR, "docs", "cards")

FONT_CANDIDATES = [
    "C:/Windows/Fonts/meiryob.ttc",
    "C:/Windows/Fonts/YuGothB.ttc",
    "C:/Windows/Fonts/meiryo.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
]


def _pick_font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except Exception:
                continue
    return ImageFont.load_default()


def _wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int, max_lines: int = 4) -> list:
    lines = []
    cur = ""
    for ch in text.replace("\n", " "):
        test = cur + ch
        if draw.textlength(test, font=font) <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = ch
            if len(lines) >= max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    elif cur and len(lines) == max_lines and lines:
        last = lines[-1]
        if len(last) > 2:
            lines[-1] = last[:-2] + "…"
    return lines


def build_card_png(topic: dict, out_paths: list) -> None:
    W, H = 1080, 1080
    img = Image.new("RGB", (W, H), "#0f172a")
    draw = ImageDraw.Draw(img)

    # Subtle top-bottom accent gradient bars
    draw.rectangle([0, 0, W, 14], fill="#38bdf8")
    draw.rectangle([0, H - 14, W, H], fill="#fbbf24")

    # Main inner card
    card_rect = [52, 54, W - 52, H - 54]
    draw.rounded_rectangle(card_rect, radius=32, fill="#1e293b", outline="#38bdf8", width=4)

    slug = topic.get("slug", "")
    if slug.startswith("topic-zh-"):
        badge_txt = "AI代写核查指南｜3秒识破外包敷衍交稿"
    elif slug.startswith("topic-en-"):
        badge_txt = "JAPANESE AI AUDIT｜3-SECOND RED FLAGS"
    else:
        badge_txt = "AI真贋チェック保存版｜3秒見抜きポイント"

    f_badge = _pick_font(28)
    f_title = _pick_font(46)
    f_sec = _pick_font(28)
    f_item = _pick_font(31)
    f_foot = _pick_font(22)

    # Red warning pill badge
    pill_w = min(W - 140, int(draw.textlength(badge_txt, font=f_badge)) + 64)
    draw.rounded_rectangle([96, 98, 96 + pill_w, 162], radius=32, fill="#dc2626")
    draw.text((128, 112), badge_txt, font=f_badge, fill="#ffffff")

    # Main Headline
    h1 = topic.get("h1", "")
    title_lines = _wrap_text(draw, h1, f_title, W - 200, max_lines=3)
    y = 194
    for idx, line in enumerate(title_lines):
        color = "#fbbf24" if idx == len(title_lines) - 1 else "#f8fafc"
        draw.text((96, y), line, font=f_title, fill=color)
        y += 66

    # Divider
    y = max(y + 18, 415)
    draw.line([(96, y), (W - 96, y)], fill="#334155", width=3)
    y += 26

    # Sub-label
    sub_label = "該当したらChatGPT丸投げ・業者テンプレのサイン ▼"
    if slug.startswith("topic-zh-"):
        sub_label = "符合任意1条即为AI敷衍/复制粘贴高风险信号："
    elif slug.startswith("topic-en-"):
        sub_label = "If any signal below triggers, audit immediately:"
    draw.text((96, y), sub_label, font=f_sec, fill="#38bdf8")
    y += 54

    # 3 Checklist boxes
    checklist = topic.get("checklist", [])[:3]
    box_bottom_limit = H - 175
    available_h = max(320, box_bottom_limit - y)
    box_gap = 18
    each_h = min(140, (available_h - box_gap * max(0, len(checklist) - 1)) // max(1, len(checklist)))

    for idx, item in enumerate(checklist):
        bx0, by0 = 96, y
        bx1, by1 = W - 96, y + each_h
        draw.rounded_rectangle([bx0, by0, bx1, by1], radius=18, fill="#0f172a", outline="#475569", width=2)
        draw.text((bx0 + 22, by0 + 18), f"0{idx+1}", font=f_sec, fill="#38bdf8")
        item_lines = _wrap_text(draw, item, f_item, (bx1 - bx0) - 108, max_lines=2)
        iy = by0 + 16
        for ln in item_lines:
            draw.text((bx0 + 82, iy), ln, font=f_item, fill="#e2e8f0")
            iy += 44
        y = by1 + box_gap

    # Bottom footer bar
    foot_y0 = H - 142
    draw.rounded_rectangle([96, foot_y0, W - 96, H - 82], radius=16, fill="#0284c7")
    foot_txt = "AI見抜きくん Pro｜ブラウザ内完結・外部保存ゼロ（無料診断はリプ欄 ▼）"
    if slug.startswith("topic-zh-"):
        foot_txt = "AI見抜きくん Pro｜浏览器本地零上传检测（免费工具见评论区）"
    elif slug.startswith("topic-en-"):
        foot_txt = "AI見抜きくん Pro｜Zero-Trust Browser Detector (Link in Reply)"
    fw = draw.textlength(foot_txt, font=f_foot)
    draw.text(((W - fw) / 2, foot_y0 + 17), foot_txt, font=f_foot, fill="#ffffff")

    for p in out_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        img.save(p, format="PNG", optimize=True)


def generate_all_cards() -> int:
    topics = list(seo.SEO_TOPICS)
    existing = {t["slug"] for t in topics}
    for cand in pdca.EXPANSION_POOL:
        if cand["slug"] not in existing:
            topics.append(cand)
            existing.add(cand["slug"])

    count = 0
    for t in topics:
        slug_base = t["slug"].replace(".html", "")
        paths = [
            os.path.join(STATIC_CARDS_DIR, f"{slug_base}.png"),
            os.path.join(DOCS_CARDS_DIR, f"{slug_base}.png"),
        ]
        build_card_png(t, paths)
        count += 1
    return count


if __name__ == "__main__":
    n = generate_all_cards()
    print(f"Generated {n} social cards in static/cards and docs/cards.")
