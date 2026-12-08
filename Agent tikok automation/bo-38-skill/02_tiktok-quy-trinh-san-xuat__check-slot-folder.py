#!/usr/bin/env python3
"""
check-slot-folder.py — Kiểm tra folder slot có đủ file yêu cầu không,
thuộc skill Quy Trình Sản Xuất Video TikTok Shop.

Cách dùng:
    python3 scripts/check-slot-folder.py /đường/dẫn/đến/folder-slot [--stage pre|post]

Chế độ kiểm tra (theo cấu trúc folder trong SKILL.md mục 2.4/7.4):
    --stage pre  (mặc định): kiểm tra TRƯỚC QC — yêu cầu script.md,
        script-tagged.md, clip Flow, canh-tram/ + manifest-tram.md,
        final.mp4, product.md (file PDP). Phiếu QC (phieu-qc.md), SRT
        (final.srt) và bảng đồng bộ (bang-dong-bo.md) chưa có ở giai đoạn
        này là BÌNH THƯỜNG (chỉ ghi NOTE, không FAIL) vì chúng là KẾT QUẢ
        của QC — trước đây script yêu cầu phieu-qc.md ngay từ đầu nên
        luôn FAIL ở lần kiểm tra trước QC.
    --stage post: kiểm tra SAU QC — yêu cầu thêm phieu-qc.md, final.srt,
        bang-dong-bo.md (đủ bộ hồ sơ QC).

Kết quả: liệt kê file còn thiếu (nếu có) và kết luận folder đã đủ hay chưa.
Thoát với mã 0 nếu đủ, mã 1 nếu thiếu file bắt buộc.
"""

import argparse
import sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(
        description="Kiem tra folder slot co du file yeu cau khong.")
    ap.add_argument("folder", help="Duong dan den folder slot")
    ap.add_argument("--stage", choices=["pre", "post"], default="pre",
                    help="pre: kiem tra truoc QC (mac dinh); "
                         "post: kiem tra sau QC (doi them phieu-qc.md, "
                         "final.srt, bang-dong-bo.md)")
    args = ap.parse_args()

    folder = Path(args.folder)
    stage = args.stage
    print(f"Kiểm tra folder slot: {folder} (giai đoạn: {stage})")
    print("-" * 60)

    if not folder.is_dir():
        print(f"[FAIL] Không tìm thấy folder: {folder}")
        sys.exit(1)

    missing = []
    notes = []

    def check_file(label, path, required=True):
        ok = path.is_file()
        status = "PASS" if ok else ("FAIL" if required else "NOTE")
        print(f"[{status}] {label}: {path.name}")
        if not ok and required:
            missing.append(str(path))
        elif not ok:
            notes.append(str(path))
        return ok

    # --- Kịch bản ---
    check_file("Kịch bản trơn (cho Flow)", folder / "script.md")
    check_file("Kịch bản gắn tag (cho Antigravity)", folder / "script-tagged.md")

    # --- Clip Flow ---
    flow_clips = sorted(folder.glob("flow-canh-C*.mp4"))
    if flow_clips:
        print(f"[PASS] Clip Flow: {len(flow_clips)} file "
              f"({flow_clips[0].name} ... {flow_clips[-1].name})")
    else:
        print("[FAIL] Clip Flow: không tìm thấy file flow-canh-C*.mp4")
        missing.append("flow-canh-C*.mp4")

    # --- Cảnh trám ---
    tram_dir = folder / "canh-tram"
    if tram_dir.is_dir():
        tram_clips = sorted(tram_dir.glob("tram-*.mp4"))
        if tram_clips:
            print(f"[PASS] Cảnh trám: {len(tram_clips)} file "
                  f"({tram_clips[0].name} ... {tram_clips[-1].name})")
        else:
            print("[FAIL] Cảnh trám: thư mục canh-tram/ không có file tram-*.mp4")
            missing.append("canh-tram/tram-*.mp4")
        check_file("Manifest cảnh trám", tram_dir / "manifest-tram.md")
    else:
        print("[FAIL] Cảnh trám: không tìm thấy thư mục canh-tram/")
        missing.append("canh-tram/")
        missing.append("canh-tram/manifest-tram.md")

    # --- Final + PDP (file PDP có từ Bước 1, yêu cầu ở cả 2 giai đoạn) ---
    check_file("Video cuối", folder / "final.mp4")
    check_file("File PDP (thông tin trang sản phẩm)", folder / "product.md")

    # --- Hồ sơ QC: chỉ BẮT BUỘC ở giai đoạn post ---
    # Trước QC chúng là kết quả của QC nên chưa có là bình thường.
    post_only = (stage == "post")
    if post_only:
        check_file("Phiếu QC", folder / "phieu-qc.md")
        check_file("Phụ đề SRT (ASR có timestamp)", folder / "final.srt")
        check_file("Bảng đồng bộ giọng-hình", folder / "bang-dong-bo.md")
    else:
        for label, name in [
            ("Phiếu QC", "phieu-qc.md"),
            ("Phụ đề SRT (ASR có timestamp)", "final.srt"),
            ("Bảng đồng bộ giọng-hình", "bang-dong-bo.md"),
        ]:
            if (folder / name).is_file():
                print(f"[PASS] {label}: {name} (đã có sớm)")
            else:
                print(f"[NOTE] {label}: {name} — chưa có, bình thường "
                      f"trước QC (là kết quả của QC, kiểm tra ở --stage post).")
                notes.append(name)

    print("-" * 60)
    if missing:
        print(f"KẾT LUẬN: THIẾU {len(missing)} mục bắt buộc (giai đoạn {stage}):")
        for item in missing:
            print(f"  - {item}")
        sys.exit(1)
    if notes:
        print(f"KẾT LUẬN: ĐỦ file bắt buộc giai đoạn {stage} "
              f"({len(notes)} ghi chú).")
    else:
        print(f"KẾT LUẬN: ĐỦ — Folder slot có đầy đủ file yêu cầu "
              f"(giai đoạn {stage}).")
    sys.exit(0)


if __name__ == "__main__":
    main()
