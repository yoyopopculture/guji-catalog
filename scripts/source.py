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
