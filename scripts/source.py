"""Extract short catalogue fields from public Shuge HTML, without downloading media."""

import hashlib
import html
import re
import unicodedata
from urllib.parse import urlsplit


def uid(url):
    return hashlib.sha256(url.encode()).hexdigest()[:16]


def text(value):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", value)).split())


def normal(s):
    return "".join(unicodedata.normalize("NFC", s).split())


def short(v, limit):
    if not v or len(v) > limit:
        return False
    return not re.search(
        r"https?://|www\.|[\\\\<>@]|(?:密码|密碼|提取码|提取碼|下载|下載|加入|网盘|網盤|扫码|掃碼|訂閱|訂購|微信)|^[-+=]|[0-9]{10,}",
        v,
        re.I,
    )


def detail(raw, expected):
    """Only first-party public bibliography. Ignore comments, downloads and editorial prose."""
    s = raw.split('id="comments"')[0]
    url = html.unescape(re.search(r'<link rel="canonical" href="([^"]+)"', s)[1])
    if url != expected or not re.fullmatch(
        r"https://(?:www\.shuge\.org/view|old\.shuge\.org/ebook)/[^/?#]+/", url
    ):
        raise ValueError("canonical URL mismatch")
    title = (
        text(re.search(r"<title>(.*?)</title>", s, re.S)[1]).split(" – 书格")[0].strip()
    )
    if not title:
        raise ValueError("missing title")
    out = {}
    if urlsplit(url).hostname == "www.shuge.org":
        groups = {
            "responsibility": ("责任人信息", "编著信息", "拍摄者", "绘者信息"),
            "imprint": (
                "刊印信息",
                "出版信息",
                "绘制信息",
                "书写信息",
                "拍摄信息",
                "写绘信息",
            ),
            "holding": ("收藏来源",),
            "rights_note": ("版权协议",),
        }
        blocks = re.findall(
            r'<div [^>]*itemprop="headline"[^>]*>([^<>]+)</div></header><div [^>]*itemprop="text"[^>]*>(.*?)</div>',
            s,
            re.S,
        )
        for field, names in groups.items():
            vals = []
            for heading, body in blocks:
                if text(heading) not in names:
                    continue
                val = text(re.sub(r"<sup\b[^>]*>.*?</sup>", " ", body, flags=re.S))
                if short(val, 95) and val not in vals:
                    vals.append(val)
            if vals:
                out[field] = "；".join(vals)
    else:
        # Old site prints compact bibliographic statements near the format field.
        vals = []
        for header in re.split(r"文件格式[：:]", s)[:-1]:
            labels = re.findall(
                r"(?:文件名|书名|文件夹名|文件名称|文件夹名称)[：:]([^<\n]+)",
                header[-500:],
            )
            if labels:
                v = text(labels[-1])
                if short(v, 150) and v not in vals:
                    vals.append(v)
        if vals:
            out["legacy_statement"] = "；".join(vals[:4])
    return title, out


def notes(raw, row):
    """Derive catalogue notes from public page metadata, excluding comments and links."""
    page = raw.split('id="comments"')[0]
    author = re.search(r"撰自(?:\s*<[^>]+>)*\s*([^<\n|]+)", page)
    byline = text(author[1]) if author else ""
    meta = re.search(r'<meta name="description" content="([^"]+)"', page)
    labels = text(meta[1]).split(",") if meta else []
    labels.extend(text(tag) for tag in re.findall(r'<a [^>]*rel="tag"[^>]*>(.*?)</a>', page))
    excluded = {"书格", "书格（旧版）", "有品格的数字图书馆", "有品格的数字古籍图书馆", "专业的书籍", "要看图多的"}
    tags = list(dict.fromkeys(t.strip() for t in labels
                              if t.strip() not in excluded and short(t.strip(), 38)))
    # Only fixed types of physical evidence. A page may cover multiple editions.
    layout = []
    for label, body in re.findall(
        r'<div [^>]*itemprop="headline"[^>]*>([^<>]+)</div></header><div [^>]*itemprop="text"[^>]*>(.*?)</div>',
        page, re.S,
    ):
        if text(label) in ("行款版式", "形制尺寸"):
            layout.append(text(re.sub(r"<sup\b[^>]*>.*?</sup>", " ", body, flags=re.S)))
    intro = next((p[:450] for p in (text(p) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", page, re.S))
                  if len(p) > 32 and not re.search("撰自|评论|浏览器|反馈此页|下载地址", p)), "")
    cues = []
    for passage in [intro] + layout:
        cues.extend(re.findall(
            r"(?:每半[叶頁页]|半[叶頁页]|每[叶頁页]|全书共?|全套共?|全卷共?|凡|共计|合计|总计|计有|每集分|插图|版画)"
            r"\s*[一二三四五六七八九十百千零〇两廿卅0-9]{1,10}\s*(?:册|卷|集|幅|开|页|帧|轴|行|出|方印)"
            r"|(?:白口|黑口|单鱼尾|双鱼尾|左右双边|四周双边|四周单边|经折装|蝴蝶装|包背装|线装|折装|卷轴装|册页装|绢本|纸本|绫本|皮纸|竹纸|宣纸|水墨|设色|木刻版画|套色印刷|彩色套印|朱墨套印)",
            passage,
        ))
    features = list(dict.fromkeys(cues))
    titles = list(dict.fromkeys(t for t in re.findall(r"《([^《》]{2,26})》", intro)
                                if normal(t) != normal(row["source_title"]) and short(t, 26)))
    out = {}
    if short(byline, 35):
        out["source_byline"] = byline
    if tags:
        out["source_keywords"] = "、".join(tags)
    if features:
        out["source_features"] = "、".join(features)
    # The description is a finding aid, not a transcription of the site's essay.
    parts = []
    terms = list(dict.fromkeys(re.findall(
        r"山水画|山水图|人物画|肖像画|花鸟画|浮世绘|版画|工笔|写意|写真|摄影|插图|图谱|图解|篆刻|印章|书法|行书|草书|篆书|楷书|隶书|拓本|碑刻|题跋|摹本|抄本|手稿|稿本|木刻|活字|刻本|影印|佛教|道教|儒学|礼制|易学|佛经|戏曲|戏剧|小说|传奇|诗歌|词集|诗集|文集|诗文|笔记|类书|字典|韵书|经学|音韵|训诂|金石|考证|传记|游记|史书|地理|方志|地方志|舆图|地图|海防|兵法|军事|建筑|园林|花道|茶道|历法|天文|算术|数学|医学|医药|本草|方剂|针灸|农学|农事|植物|动物",
        intro,
    )))
    if terms:
        parts.append("介紹中提及" + "、".join(terms[:6]))
    extra = [t for t in tags if t not in terms[:6] and t != row["source_title"]]
    if extra:
        parts.append("書格索引詞有" + "、".join(extra[:6]))
    if titles:
        parts.append("介紹中另見" + "、".join("《" + t + "》" for t in titles[:4]))
    if features:
        parts.append("著錄所見的數量或形制線索有" + "、".join(features[:8]))
    if row.get("legacy_statement") and not features and not titles:
        volumes = re.findall(r"(?:^|[.。· ])([一二三四五六七八九十百千零〇两廿卅0-9]{1,8}(?:册|卷|集|幅|轴|帧|编))", row["legacy_statement"])
        if volumes:
            parts.append("舊版書目標有" + "、".join(dict.fromkeys(volumes)))
    if row.get("item_period") and row["item_period"] != "待考":
        parts.append("本庫記錄的" + row["item_label"] + "年代為" + row["item_period"])
    parts.append(f"本庫已對照 {row['item_count']} 件原件" if row["item_count"] else "本庫暫僅收錄公開書目")
    out["description"] = "《" + row["source_title"] + "》" + "。".join(parts) + "。"
    return out
