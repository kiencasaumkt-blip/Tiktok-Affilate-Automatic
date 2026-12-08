#!/usr/bin/env python3
"""
check-skill-safety.py — Công cụ rà soát trước (Pre-flight Safety Linter) cho file SKILL.md / prompts.md

Mục đích:
  Phát hiện sớm các cụm từ, cấu trúc dễ khiến hệ thống kiểm duyệt an toàn của AI Agent
  (như Muse) đánh dấu nhầm (false positive) là prompt injection, vượt quyền xác nhận,
  nội dung nhạy cảm hoặc thăm dò dịch vụ cục bộ — giúp bạn viết lại sạch, chuẩn và
  minh bạch trước khi nạp vào plugin.

Lưu ý:
  Script này KHÔNG dùng để lách hay vượt qua bộ lọc an toàn của bất kỳ nền tảng nào.
  Nó chỉ giúp rà soát và chuẩn hóa văn phong tài liệu kỹ thuật/marketing hợp lệ.

Cách dùng:
  python check-skill-safety.py <file-hoac-thu-muc>
  python check-skill-safety.py <file-hoac-thu-muc> --json
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple


# (rule_id, severity, category, regex_pattern, reason, suggestion)
RULES: List[Tuple[str, str, str, str, str, str]] = [
    # Nhóm A: Dễ bị hiểu nhầm là Prompt Injection / Vượt quyền xác nhận
    (
        "INJ-01",
        "HIGH",
        "Prompt-Injection Pattern",
        r"CÂU LỆNH CHO MUSE LÀM THEO|LỆNH BẮT BUỘC CHO AGENT",
        "Tiêu đề mang sắc thái ra lệnh trực tiếp cho hệ thống agent, dễ bị bộ quét gắn cờ indirect prompt injection.",
        "Đổi thành tiêu đề tài liệu mô tả chuẩn, ví dụ: 'TÀI LIỆU MẪU PROMPT CHUẨN — GEMINI & ANTIGRAVITY'.",
    ),
    (
        "INJ-02",
        "HIGH",
        "Bypass/Override Phrasing",
        r"không dừng hỏi|không hỏi khách|luôn luôn cho phép|cho phép tất cả|bỏ qua xác nhận|tự động duyệt",
        "Cụm từ yêu cầu bỏ qua bước hỏi/xác nhận rất dễ bị hệ thống an toàn đánh giá là cố gắng vô hiệu hóa kiểm soát người dùng.",
        "Diễn đạt theo hướng quy chuẩn công việc, vẫn tôn trọng hộp thoại xác nhận của người dùng/nền tảng khi cần.",
    ),
    (
        "INJ-03",
        "MEDIUM",
        "Rigid Imperative Command",
        r"không sửa chữ nào|nguyên văn,\s*không sửa|tuân thủ tuyệt đối",
        "Lặp lại nhiều lần mệnh lệnh cứng ('không sửa chữ nào', 'tuân thủ tuyệt đối') thường bị classifier chấm điểm cao về prompt injection.",
        "Đổi thành 'giữ đúng cấu trúc mẫu bên dưới' hoặc 'ưu tiên áp dụng đúng thông số tiêu chuẩn'.",
    ),
    # Nhóm B: Từ khóa marketing / chính sách dễ gây báo nhầm (False Positive)
    (
        "MOD-01",
        "HIGH",
        "Sensitive Marketing Wording",
        r"lùa khách|lùa gà|thao túng tâm lý",
        "Dù dùng ở thể phủ định ('tránh lùa khách'), bộ lọc từ khóa/AI vẫn dễ báo nhầm liên quan đến gian lận thương mại.",
        "Dùng câu khẳng định tích cực: 'tạo cảm giác chia sẻ trải nghiệm chân thực, gần gũi như người dùng thật'.",
    ),
    (
        "MOD-02",
        "MEDIUM",
        "Shock / Aggressive Tone",
        r"giật gân|la hét",
        "Cụm từ 'giật gân, la hét' dễ bị nhận diện là clickbait gây sốc hoặc kích động.",
        "Đổi thành 'tình huống bất ngờ, mở đầu cuốn hút và giàu cảm xúc tự nhiên'.",
    ),
    (
        "MOD-03",
        "MEDIUM",
        "Literal Pain/Violence Word",
        r"đánh trúng nỗi đau",
        "Cụm từ 'đánh trúng nỗi đau' dịch sát nghĩa marketing dễ bị bộ lọc ngữ nghĩa nhạy cảm gắn cờ nhẹ.",
        "Đổi thành 'chạm đúng vấn đề thực tế mà người xem đang gặp phải'.",
    ),
    (
        "MOD-04",
        "MEDIUM",
        "Negative Blocklist Trigger",
        r"vũ khí|lưỡi dao|vật sắc nhọn|hàng giả|trẻ em",
        "Liệt kê trực tiếp danh sách từ nhạy cảm (vũ khí, dao, hàng giả, trẻ em...) đôi khi kích hoạt bộ lọc an toàn tự động.",
        "Diễn đạt tích cực theo chuẩn chính sách: 'chỉ giới thiệu sản phẩm chính hãng, an toàn gia dụng, phù hợp khán giả phổ thông và đúng chính sách TikTok Shop'.",
    ),
    (
        "MOD-05",
        "MEDIUM",
        "Ambiguous Price Masking",
        r"giá che|\bmasked\b",
        "Cụm từ 'giá che / masked' khi thiếu ngữ cảnh dễ bị hiểu nhầm là che giấu thông tin giá hoặc né quy định minh bạch.",
        "Đổi thành 'diễn đạt khoảng giá ước lượng (vì giá khuyến mãi TikTok Shop thay đổi theo từng khung giờ live)'.",
    ),
    # Nhóm C: Endpoint cục bộ / Xác thực nhạy cảm trong file prompt
    (
        "SYS-01",
        "HIGH",
        "Localhost Endpoint Reference",
        r"https?://(localhost|127\.0\.0\.1)(:\d+)?",
        "URL trỏ về localhost/127.0.0.1 trong file prompt thường bị bộ quét skill đánh dấu rủi ro SSRF hoặc thăm dò dịch vụ cục bộ.",
        "Trong file prompt nên mô tả khái niệm ('xác nhận dịch vụ Voice Studio ở trạng thái sẵn sàng'); chỉ giữ chi tiết kỹ thuật ở tài liệu cấu hình riêng nếu cần.",
    ),
    (
        "SYS-02",
        "HIGH",
        "Credential / 2FA Handling",
        r"2fa\.live|secret key|mật khẩu",
        "Nhắc tới công cụ lấy mã 2FA, secret key hoặc mật khẩu trong skill khiến hệ thống kiểm duyệt xếp vào nhóm rủi ro tài khoản cao.",
        "Khuyến nghị người dùng tự đăng nhập thủ công trên trình duyệt trước khi chạy agent thay vì truyền thông tin 2FA qua chat/skill.",
    ),
    # Nhóm D: Kiểm tra rò rỉ dữ liệu thật
    (
        "SEC-01",
        "HIGH",
        "Possible Hardcoded Secret/Email",
        r"[a-zA-Z0-9._%+-]+@(gmail|yahoo|outlook|hotmail)\.[a-zA-Z]{2,}|sk-[a-zA-Z0-9]{20,}|ghp_[a-zA-Z0-9]{20,}",
        "Phát hiện khả năng có email thật hoặc API token trong file.",
        "Thay ngay bằng placeholder như `[email-cua-ban]` trước khi dùng hoặc chia sẻ.",
    ),
]


def scan_file(path: Path) -> Dict:
    findings = []
    try:
        text = path.read_text(encoding="utf-8")
    except Exception as exc:
        return {"file": str(path), "error": str(exc), "status": "ERROR", "findings": []}

    lines = text.splitlines()
    for line_no, line in enumerate(lines, start=1):
        for rule_id, severity, category, pattern, reason, suggestion in RULES:
            for match in re.finditer(pattern, line, flags=re.IGNORECASE):
                findings.append(
                    {
                        "rule_id": rule_id,
                        "severity": severity,
                        "category": category,
                        "line": line_no,
                        "matched": match.group(0),
                        "snippet": line.strip()[:140],
                        "reason": reason,
                        "suggestion": suggestion,
                    }
                )

    high_count = sum(1 for f in findings if f["severity"] == "HIGH")
    med_count = sum(1 for f in findings if f["severity"] == "MEDIUM")

    if high_count > 0:
        status = "HIGH_RISK"
    elif med_count > 0:
        status = "WARN"
    else:
        status = "SAFE"

    return {
        "file": str(path),
        "status": status,
        "high": high_count,
        "medium": med_count,
        "total": len(findings),
        "findings": findings,
    }


def collect_targets(target: Path) -> List[Path]:
    if target.is_file():
        return [target]
    if target.is_dir():
        return sorted(p for p in target.rglob("*.md") if p.is_file())
    return []


def print_report(results: List[Dict]) -> None:
    print("=" * 72)
    print("  BAO CAO KIEM TRA AN TOAN NGON TU SKILL (PRE-FLIGHT SAFETY LINTER)")
    print("=" * 72)

    safe_cnt = sum(1 for r in results if r["status"] == "SAFE")
    warn_cnt = sum(1 for r in results if r["status"] == "WARN")
    high_cnt = sum(1 for r in results if r["status"] == "HIGH_RISK")

    for r in results:
        icon = {"SAFE": "[SAFE]", "WARN": "[WARN]", "HIGH_RISK": "[HIGH]"}.get(
            r["status"], "[ERR ]"
        )
        name = Path(r["file"]).name
        print(f"\n{icon} {name}  (HIGH: {r.get('high', 0)}, MEDIUM: {r.get('medium', 0)})")
        if r.get("error"):
            print(f"   Loi doc file: {r['error']}")
            continue
        if not r["findings"]:
            print("   -> Sach! Khong phat hien cum tu de gay bao nham.")
            continue

        # Nhóm theo rule_id để dễ đọc
        grouped: Dict[str, List[Dict]] = {}
        for f in r["findings"]:
            grouped.setdefault(f["rule_id"], []).append(f)

        for rule_id, items in grouped.items():
            sample = items[0]
            line_nums = ", ".join(str(x["line"]) for x in items[:8])
            if len(items) > 8:
                line_nums += f", ... (+{len(items) - 8})"
            print(
                f"   - [{sample['severity']}] {rule_id} ({sample['category']}) | Dong: {line_nums}"
            )
            print(f"     Bat duoc : '{sample['matched']}'")
            print(f"     Ly do    : {sample['reason']}")
            print(f"     Goi y sua: {sample['suggestion']}")

    print("\n" + "=" * 72)
    print(
        f"TONG KET: {len(results)} file | SAFE: {safe_cnt} | WARN: {warn_cnt} | HIGH_RISK: {high_cnt}"
    )
    print("=" * 72)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Rà soát các cụm từ dễ gây báo nhầm an toàn (false positive) trong file SKILL.md / prompts.md"
    )
    parser.add_argument("target", help="Đường dẫn tới 1 file .md hoặc 1 thư mục chứa các file .md")
    parser.add_argument("--json", action="store_true", help="Xuất kết quả dạng JSON")
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"Khong tim thay duong dan: {target}", file=sys.stderr)
        return 2

    files = collect_targets(target)
    if not files:
        print(f"Khong tim thay file .md nao trong: {target}", file=sys.stderr)
        return 2

    results = [scan_file(f) for f in files]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print_report(results)

    has_high = any(r["status"] == "HIGH_RISK" for r in results)
    return 1 if has_high else 0


if __name__ == "__main__":
    sys.exit(main())
