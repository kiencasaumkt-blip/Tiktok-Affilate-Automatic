#!/usr/bin/env python3
"""verify-final.py — Kiểm tra final.mp4 đúng chuẩn xuất (bản đã chốt).

Bản script DUY NHẤT dùng chung cho toàn bộ bộ plugin TikTok Shop
Affiliate (skill Làm Antigravity + skill Quy trình sản xuất).

Kiểm tra (theo thông số xuất video trong SKILL.md):
  - Container MP4, codec video H.264, độ phân giải 1080x1920 (9:16).
  - FPS 30, CFR (avg fps khớp r_frame_rate).
  - Pixel format yuv420p, color space BT.709, SDR.
  - Bitrate video 12–18 Mbps (15 Mbps ±20%) — NGOÀI KHOẢNG LÀ FAIL.
    Chỉ dùng bitrate của TRACK VIDEO, không dùng bit_rate tổng của
    file làm fallback (đó là bitrate tổng video + audio).
  - Codec âm thanh AAC-LC, 44.1 kHz, stereo, 192–200 kbps.
    THẤP hơn 192 kbps là NOTE, không phải FAIL, khi giọng rõ và ASR
    đầy đủ (Final-QC quyết định). CAO hơn 200 kbps là NOTE khác —
    kiểm tra lại render.
  - faststart (moov trước mdat).
  - Thời lượng 30–45 giây.
  - Kích thước file hợp lý: không 0; trên 128 MB là NOTE (cần bản
    đăng riêng nếu vượt giới hạn tải thực tế; giữ master).

LƯU Ý: script PASS KHÔNG có nghĩa là đạt QC đầy đủ — script chỉ kiểm
tra thông số kỹ thuật, không kiểm tra LUFS, text preset (Stroke +
Shadow), LUT, nhân vật cố định, đồng bộ giọng-hình. Vẫn phải QC thủ
công đủ 6 cổng Final-QC. Script PASS chỉ có nghĩa là "đủ điều kiện
chuyển sang Final-QC", không phải "ĐẠT — SẴN SÀNG ĐĂNG".

Cách dùng:
  python3 verify-final.py final.mp4
  python3 verify-final.py final.mp4 --decode   # thêm kiểm tra decode bằng ffmpeg -xerror

Yêu cầu: máy đã cài ffprobe (và ffmpeg cho cờ --decode).
Mã thoát: 0 = PASS (có NOTE vẫn PASS), 1 = FAIL, 2 = lỗi đầu vào.
"""

import argparse
import json
import subprocess
import sys


def run(cmd, timeout=60):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return None


def ffprobe(path):
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    if r is None or r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)
    except ValueError:
        return None


def check_faststart(path):
    """faststart = atom 'moov' nằm trước atom 'mdat'.

    Đi dọc các box MP4 ở cấp cao nhất (đọc header 8 byte rồi nhảy qua
    bằng kích thước box) thay vì chỉ đọc 8 MB đầu: file KHÔNG faststart
    có 'moov' ở CUỐI file, đọc 8 MB đầu sẽ không thấy moov và kết luận
    sai thành "không xác định được" thay vì FAIL."""
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(0)
            pos = 0
            moov_pos = mdat_pos = None
            while pos + 8 <= size:
                f.seek(pos)
                header = f.read(8)
                if len(header) < 8:
                    break
                box_size = int.from_bytes(header[:4], "big")
                box_type = header[4:8]
                if box_type == b"moov" and moov_pos is None:
                    moov_pos = pos
                elif box_type == b"mdat" and mdat_pos is None:
                    mdat_pos = pos
                if moov_pos is not None and mdat_pos is not None:
                    break
                if box_size == 1:  # largesize 64-bit
                    ext = f.read(8)
                    box_size = int.from_bytes(ext, "big") if len(ext) == 8 else 0
                elif box_size == 0:  # box kéo dài tới cuối file
                    break
                if box_size < 8:
                    break
                pos += box_size
    except OSError:
        return None
    if moov_pos is None:
        return None
    if mdat_pos is None:
        return True
    return moov_pos < mdat_pos


def fps_of(rate):
    try:
        num, den = rate.split("/")
        return float(num) / float(den) if float(den) else 0.0
    except (ValueError, ZeroDivisionError):
        return 0.0


def main():
    ap = argparse.ArgumentParser(description="Kiểm tra final.mp4 đúng chuẩn xuất.")
    ap.add_argument("file", help="File final.mp4 đã tải về máy")
    ap.add_argument("--decode", action="store_true",
                    help="Thêm kiểm tra decode bằng ffmpeg -xerror")
    args = ap.parse_args()

    issues = []
    notes = []
    path = args.file

    info = ffprobe(path)
    if info is None:
        print(f"Lỗi: ffprobe không đọc được {path} — file không phải video hợp lệ hoặc ffprobe chưa cài.", file=sys.stderr)
        return 2

    fmt = info.get("format", {})
    streams = info.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)

    print(f"===== KẾT QUẢ KIỂM TRA: {path} =====")

    # --- Container ---
    fmt_name = fmt.get("format_name", "")
    if "mp4" in fmt_name:
        print(f"[PASS] Container: {fmt_name}")
    else:
        issues.append(f"Container '{fmt_name}', yêu cầu MP4.")
        print(f"[FAIL] Container: {fmt_name} (yêu cầu MP4)")

    # --- Kích thước file ---
    size = int(fmt.get("size", 0) or 0)
    print(f"  Kích thước file: {size / 1024 / 1024:.1f} MB")
    if size == 0:
        issues.append("File rỗng (0 byte).")
        print("[FAIL] Kích thước file: 0 byte")
    elif size > 128 * 1024 * 1024:
        notes.append(f"File {size / 1024 / 1024:.1f} MB > 128 MB — cần bản đăng riêng (final-dang-vXX.mp4) nếu vượt giới hạn tải thực tế; giữ master.")
        print(f"[NOTE] Kích thước file: {size / 1024 / 1024:.1f} MB > 128 MB")
    else:
        print(f"[PASS] Kích thước file: {size / 1024 / 1024:.1f} MB (≤ 128 MB)")

    # --- Video ---
    if video is None:
        issues.append("Không có stream video.")
        print("[FAIL] Không có stream video.")
    else:
        codec = video.get("codec_name")
        w, h = video.get("width"), video.get("height")
        avg = fps_of(video.get("avg_frame_rate", "0/0"))
        rfr = fps_of(video.get("r_frame_rate", "0/0"))
        pix = video.get("pix_fmt")
        color = video.get("color_space", "")
        vbr = int(video.get("bit_rate", 0) or 0)
        print(f"  Video: {codec} {w}x{h}, avg {avg:.2f}fps / r {rfr:.2f}fps, {pix}, "
              f"color {color or '?'}, bitrate {vbr / 1e6:.2f} Mbps")

        if codec != "h264":
            issues.append(f"Video codec là '{codec}', yêu cầu H.264.")
            print(f"[FAIL] Codec video: {codec} (yêu cầu h264)")
        else:
            print("[PASS] Codec video: h264")

        if (w, h) != (1080, 1920):
            issues.append(f"Độ phân giải {w}x{h}, yêu cầu 1080x1920 (9:16).")
            print(f"[FAIL] Độ phân giải: {w}x{h} (yêu cầu 1080x1920)")
        else:
            print("[PASS] Độ phân giải: 1080x1920")

        if not (29.5 <= avg <= 30.5):
            issues.append(f"FPS trung bình {avg:.2f}, yêu cầu 30fps.")
            print(f"[FAIL] FPS: {avg:.2f} (yêu cầu 30)")
        else:
            print(f"[PASS] FPS: {avg:.2f}")

        if abs(avg - rfr) > 0.5:
            issues.append(f"FPS không phải CFR (avg {avg:.2f} != r {rfr:.2f}) — yêu cầu CFR.")
            print(f"[FAIL] CFR: avg {avg:.2f} != r {rfr:.2f} (yêu cầu CFR)")
        else:
            print("[PASS] CFR (avg fps khớp r_frame_rate)")

        if pix != "yuv420p":
            issues.append(f"Pixel format '{pix}', yêu cầu yuv420p.")
            print(f"[FAIL] Pixel format: {pix} (yêu cầu yuv420p)")
        else:
            print("[PASS] Pixel format: yuv420p")

        if color and color != "bt709":
            issues.append(f"Color space '{color}', yêu cầu BT.709.")
            print(f"[FAIL] Color space: {color} (yêu cầu BT.709)")
        elif color:
            print("[PASS] Color space: BT.709")
        else:
            notes.append("Không đọc được color space — bỏ qua kiểm tra BT.709.")
            print("[NOTE] Color space: không đọc được, bỏ qua")

        # Bitrate video: CHỈ dùng bitrate của track video.
        # KHÔNG dùng format.bit_rate làm fallback — đó là bitrate TỔNG
        # (video + audio) nên sẽ làm sai lệch kết quả.
        if vbr:
            mbps = vbr / 1e6
            if 12.0 <= mbps <= 18.0:  # 15 Mbps ±20%
                print(f"[PASS] Bitrate video: {mbps:.2f} Mbps (yêu cầu ~15, cho phép 12–18)")
            else:
                issues.append(f"Bitrate video {mbps:.2f} Mbps ngoài khoảng cho phép 12–18 Mbps (mục tiêu 15 Mbps) — kiểm tra lại render.")
                print(f"[FAIL] Bitrate video: {mbps:.2f} Mbps (yêu cầu ~15, cho phép 12–18)")
        else:
            notes.append("Không đọc được bitrate của track video, bỏ qua kiểm tra bitrate video.")
            print("[NOTE] Bitrate video: không đọc được, bỏ qua")

    # --- Audio ---
    if audio is None:
        issues.append("Không có stream audio — video phải có giọng đọc Voice Studio.")
        print("[FAIL] Không có stream audio.")
    else:
        acodec = audio.get("codec_name")
        rate = audio.get("sample_rate")
        ch = audio.get("channels")
        abr = int(audio.get("bit_rate", 0) or 0)
        print(f"  Audio: {acodec} {rate}Hz, {ch} kênh, bitrate {abr / 1000:.0f} kbps")

        if acodec != "aac":
            issues.append(f"Audio codec '{acodec}', yêu cầu AAC-LC.")
            print(f"[FAIL] Codec âm thanh: {acodec} (yêu cầu aac)")
        else:
            print("[PASS] Codec âm thanh: aac")

        if str(rate) != "44100":
            issues.append(f"Audio sample rate {rate}Hz, yêu cầu 44100Hz.")
            print(f"[FAIL] Tần số mẫu: {rate}Hz (yêu cầu 44100)")
        else:
            print("[PASS] Tần số mẫu: 44100Hz")

        if ch != 2:
            issues.append(f"Audio {ch} kênh, yêu cầu stereo (2 kênh).")
            print(f"[FAIL] Kênh âm thanh: {ch} (yêu cầu 2 = stereo)")
        else:
            print("[PASS] Kênh âm thanh: stereo (2 kênh)")

        # So sánh theo kbps làm tròn (±0.5 kbps): encoder đặt 192k thường
        # cho ra 191975 bps — vẫn là 192 kbps, không phải "dưới mục tiêu".
        kbps = abr / 1000 if abr else 0
        if abr and kbps < 191.5:
            notes.append(f"Audio bitrate {kbps:.0f} kbps dưới mục tiêu 192–200 kbps — NOTE (không phải FAIL) khi giọng rõ và ASR đầy đủ; Final-QC quyết định.")
            print(f"[NOTE] Bitrate âm thanh: {kbps:.0f} kbps (mục tiêu 192–200) — THẤP hơn mục tiêu: GHI CHÚ, không phải FAIL khi giọng rõ và ASR đầy đủ.")
        elif abr and kbps > 200.5:
            notes.append(f"Audio bitrate {kbps:.0f} kbps trên mục tiêu 192–200 kbps — kiểm tra lại render, có thể render sai thông số.")
            print(f"[NOTE] Bitrate âm thanh: {kbps:.0f} kbps (mục tiêu 192–200) — CAO hơn mục tiêu: kiểm tra lại render.")
        elif abr:
            print(f"[PASS] Bitrate âm thanh: {kbps:.0f} kbps (yêu cầu 192–200)")
        else:
            notes.append("Không đọc được bitrate âm thanh, bỏ qua.")
            print("[NOTE] Bitrate âm thanh: không đọc được, bỏ qua")

    # --- Thời lượng ---
    try:
        dur = float(fmt.get("duration", 0) or 0)
    except ValueError:
        dur = 0
    print(f"  Thời lượng: {dur:.1f}s")
    if not (30 <= dur <= 45):
        issues.append(f"Thời lượng {dur:.1f}s, yêu cầu 30–45s.")
        print(f"[FAIL] Thời lượng: {dur:.1f}s (yêu cầu 30–45s)")
    else:
        print(f"[PASS] Thời lượng: {dur:.1f}s")

    # --- faststart ---
    fs = check_faststart(path)
    if fs is True:
        print("  [✓] faststart (moov trước mdat).")
    elif fs is False:
        issues.append("Không có faststart (mdat trước moov) — video sẽ chờ tải hết mới phát; cần render lại với faststart.")
        print("[FAIL] faststart: mdat trước moov (yêu cầu moov trước mdat)")
    else:
        notes.append("Không xác định được faststart (không tìm thấy moov trong 8 MB đầu) — kiểm tra lại bằng ffprobe -show_format.")
        print("[NOTE] faststart: không xác định được (không tìm thấy moov trong 8 MB đầu)")

    # --- Decode (tùy chọn) ---
    if args.decode:
        r = run(["ffmpeg", "-v", "error", "-xerror", "-i", path, "-f", "null", "-"], timeout=180)
        if r is None:
            notes.append("Không chạy được ffmpeg decode (ffmpeg chưa cài hoặc timeout).")
            print("[NOTE] Decode: không chạy được ffmpeg (chưa cài hoặc timeout)")
        elif r.returncode != 0:
            issues.append(f"Decode lỗi: {r.stderr.strip()[:200]}")
            print(f"[FAIL] Decode lỗi: {r.stderr.strip()[:200]}")
        else:
            print("  [✓] Decode không lỗi (ffmpeg -xerror).")

    print("-" * 60)
    for n in notes:
        print(f"  [!] NOTE: {n}")
    if issues:
        for msg in issues:
            print(f"  [X] {msg}")
        print(f"=> KẾT LUẬN: FAIL ({len(issues)} lỗi) — gửi Antigravity fix (tính vào 2 lượt fix).")
        print("   Lưu ý: script PASS không có nghĩa là đạt QC đầy đủ — vẫn phải QC thủ công đủ 6 cổng Final-QC.")
        return 1
    if notes:
        print(f"=> KẾT LUẬN: PASS với {len(notes)} ghi chú — final đúng chuẩn xuất, chuyển sang Final-QC.")
    else:
        print("=> KẾT LUẬN: PASS — final đúng chuẩn xuất, chuyển sang Final-QC.")
    print("   Lưu ý: script PASS không có nghĩa là đạt QC đầy đủ — vẫn phải QC thủ công đủ 6 cổng Final-QC.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
