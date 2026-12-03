#!/usr/bin/env python3
"""Cham ban nhap copy landing page SaaS theo 8 cong cua skill saas-landing-page-copy.

Dung: python3 lp_score.py <tep.md>
Ma thoat: 0 khi tat ca cong dat, 1 khi con cong truot.
"""

import re
import sys
from pathlib import Path

BANNED = [
    "đột phá", "toàn diện", "mạnh mẽ", "vượt trội", "tiên tiến nhất", "tối tân",
    "tuyệt vời", "đỉnh cao", "hàng đầu", "tối ưu hóa", "nền tảng thông minh",
    "đồng hành cùng", "kiến tạo giá trị", "bức tranh toàn cảnh",
    "không ngừng nâng cao", "số một", "hệ sinh thái đỉnh cao",
]

BLOCKS = {
    "1 Man hinh dau": [],
    "2 Van de": ["vấn đề", "nỗi đau", "bạn vẫn", "tình trạng", "mất bao lâu"],
    "3 Co che": ["cách hoạt động", "ba bước", "quy trình", "cơ chế", "bước 1"],
    "4 Bang chung": ["khách hàng", "case", "đang chạy tại", "chứng nhận", "kết quả"],
    "5 Chi phi cham": ["chi phí", "mỗi năm", "mỗi tháng", "tốn", "thiệt hại"],
    "6 Gia tri vai tro": ["nếu bạn là", "vai trò", "dành cho", "trưởng nhóm"],
    "7 Phan doi": ["câu hỏi", "faq", "bao lâu", "có phải", "có nối được"],
    "8 Cam ket va nut": ["cam kết", "hoàn", "bảo đảm", "không đạt"],
}

CTA_WORDS = [
    "đăng ký", "dùng thử", "đặt lịch", "tải ", "bắt đầu", "liên hệ",
    "xem demo", "nhận báo giá", "chọn gói", "tạo tài khoản",
]


def strip_markup(text: str) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^\s{0,3}#{1,6}\s*", " ", text, flags=re.M)
    text = re.sub(r"[*_>|#~-]+", " ", text)
    return re.sub(r"[ \t]+", " ", text)


def tokens(text: str):
    return [t for t in re.split(r"\s+", text.strip()) if t]


def sentences(text: str):
    parts = re.split(r"(?<=[.!?…])\s+|\n{2,}", text)
    return [p.strip() for p in parts if len(tokens(p)) >= 3]


def main() -> int:
    if len(sys.argv) < 2:
        print("Dung: python3 lp_score.py <tep.md>")
        return 2
    path = Path(sys.argv[1])
    raw = path.read_text(encoding="utf-8")
    body = strip_markup(raw)
    toks = tokens(body)

    # Tiêu đề: H1 đầu tiên, hoặc dòng đậm đầu tiên
    m = re.search(r"^#\s+(.+)$", raw, flags=re.M)
    headline = m.group(1).strip() if m else ""
    if not headline:
        m = re.search(r"^\*\*(.+?)\*\*", raw, flags=re.M)
        headline = m.group(1).strip() if m else ""

    viet = len(re.findall(r"[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]", raw.lower()))
    ratio = viet / max(len(toks), 1)
    is_vi = ratio > 0.05
    lo, hi = (400, 1150) if is_vi else (250, 725)
    h_lo, h_hi = (1, 18) if is_vi else (1, 12)
    unit = "am tiet" if is_vi else "tu"

    numerals = re.findall(r"\d+(?:[.,]\d+)?\s*(?:%|triệu|tỷ|nghìn|giờ|ngày|tháng|năm|px|ms|lần|x)?", body)
    sents = sentences(body)
    avg_sent = sum(len(tokens(s)) for s in sents) / len(sents) if sents else 0
    max_sent = max((len(tokens(s)) for s in sents), default=0)

    low = raw.lower()
    second = len(re.findall(r"\bbạn\b", low)) + len(re.findall(r"anh/chị|quý khách", low))
    first = len(re.findall(r"chúng tôi|chúng em|công ty chúng", low))
    banned_hits = [w for w in BANNED if w in low]

    found, missing = [], []
    for name, keys in BLOCKS.items():
        ok = True if name.startswith("1 ") else any(k in low for k in keys)
        (found if ok else missing).append(name)

    has_cta = any(w in low for w in CTA_WORDS)

    gates = [
        ("1 Do dai", lo <= len(toks) <= hi, f"{len(toks)} token, nguong {lo}-{hi}"),
        ("2 Tieu de", h_lo <= len(tokens(headline)) <= h_hi, f"{len(tokens(headline))} {unit}, nguong {h_lo}-{h_hi}"),
        ("3 Con so", len(numerals) >= 5, f"{len(numerals)} con so"),
        ("4 Cau", avg_sent <= 20 and max_sent <= 40, f"trung binh {avg_sent:.1f}, dai nhat {max_sent}"),
        ("5 Dai tu", second >= first, f"ban {second} / chung toi {first}"),
        ("6 Tu cam", not banned_hits, ", ".join(banned_hits) if banned_hits else "khong co"),
        ("7 Du khoi", not missing, ", ".join(missing) if missing else "du 8 khoi"),
        ("8 Loi keu goi", has_cta, "co" if has_cta else "khong thay"),
    ]

    print(f"=== Cham diem: {path.name} ===\n")
    print(f"Tieu de: {headline[:80] or 'khong tim thay'}\n")
    print(f"{'Cong':18} {'Ket qua':9} Chi tiet")
    print("-" * 78)
    fails = 0
    for name, ok, detail in gates:
        if not ok:
            fails += 1
        print(f"{name:18} {'DAT' if ok else 'TRUOT':9} {detail}")
    print("-" * 78)
    print(f"\nTong: {len(gates) - fails}/{len(gates)} cong dat.")
    if fails:
        print("Chua chay quang cao. Sua het cong truot truoc.")
        return 1
    print("Du dieu kien chay. Chay mot bien the moi nhom traffic.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
