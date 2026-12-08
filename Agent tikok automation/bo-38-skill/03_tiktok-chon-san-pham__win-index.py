#!/usr/bin/env python3
"""Win Index v2 calculator — TikTok Shop Affiliate product selection.

Usage:
  Interactive (asks each pillar):
      python3 win-index.py

  With arguments (percentages — see below):
      python3 win-index.py --pillars "75,90,75,75,75,60" --commission 9840
      python3 win-index.py --pillars "100,100,100,100,100,100" --commission 9840 --epm-assumption
      python3 win-index.py --pillars "75,,75,75,75,75" --commission 12600
      python3 win-index.py --pillars-points "25,18,13,13,11,3" --commission 9840

Pillars (in order, max points in brackets):
  1. Hoa hong ky vong       [30]
  2. Nhu cau va diem roi     [20]
  3. Kha nang chuyen doi     [15]
  4. Kha thi noi dung AI     [15]
  5. Shop va van hanh        [15]
  6. Canh tranh va do ben    [5]

How to enter pillar scores (UNAMBIGUOUS — one meaning per flag):
  --pillars "a,b,c,d,e,f"        Each value is a PERCENTAGE (0-100) of that
                                 pillar's max. Example: "75" for pillar 1
                                 (max 30) = 75% = 22.5 points. An empty value
                                 means N/A (no data): scored 0 as a lower
                                 bound, and the max achievable score is
                                 printed (see below).
  --pillars-points "a,b,c,..."  Each value is RAW POINTS for that pillar.
                                 Must not exceed the pillar's max, otherwise
                                 the script errors out. Use this ONLY when
                                 you mean raw points — never mix with %.

Each pillar is scored on the grid 0 / 25 / 50 / 75 / 100 (% of its max).
A value outside the grid is accepted but prints a WARNING — the grid is
the only accepted scale (SKILL.md 5.2).

Missing data (N/A): a pillar with no data scores 0 as a LOWER BOUND.
The script prints "diem toi da co the dat" = current total + the max
points of all N/A pillars (i.e. the total if the missing data turned out
to be perfect). Never average or guess missing data.

EPM (expected commission per 1,000 views):
  EPM = orders_per_1000_views * commission_per_order * (1 - return_rate)
  Default scenarios: 0.33 / 0.67 / 1.33 orders per 1,000 views.
  Use --orders-per-1000 to override the BASE scenario (low/high scale x0.5 / x2).

Decision labels (see SKILL.md section 5.3):
  >= 80, no red flag, enough evidence        -> VAO NGAY
  65-<80, or >=80 but EPM is only assumed,
  or >=80 but a red flag / missing evidence  -> TEST NHO
  50-<65                                      -> THEO DOI
  < 50                                        -> LOAI
"""

import argparse
import sys

PILLARS = [
    ("Hoa hong ky vong", 30),
    ("Nhu cau va diem roi", 20),
    ("Kha nang chuyen doi", 15),
    ("Kha thi noi dung AI", 15),
    ("Shop va van hanh", 15),
    ("Canh tranh va do ben", 5),
]

ALLOWED_LEVELS = (0, 25, 50, 75, 100)
BASE_ORDERS_PER_1000 = 0.67
LOW_FACTOR = 0.33 / 0.67
HIGH_FACTOR = 1.33 / 0.67


def warn_off_grid(name, pct):
    """Warn when a pillar percentage is outside the 0/25/50/75/100 grid."""
    if pct not in ALLOWED_LEVELS:
        print(f"Canh bao: tru {name} = {pct:g}% khong nam trong cac muc 0/25/50/75/100.", file=sys.stderr)


def parse_pillar_value(raw, max_points, name, mode):
    """Parse one pillar input. Return raw points, or None for N/A (empty).

    mode="percent": raw is a percentage (0-100) of the pillar max.
    mode="points":  raw is raw points and must not exceed the pillar max.
    An empty string means N/A (no data) — scored 0 as a lower bound.
    """
    raw = raw.strip()
    if raw == "":
        return None
    try:
        v = float(raw)
    except ValueError:
        raise ValueError(f"Tru {name}: '{raw}' khong phai so.")
    if v < 0:
        raise ValueError(f"Tru {name}: diem khong duoc am.")
    if mode == "percent":
        if v > 100:
            raise ValueError(f"Tru {name}: {v}% vuot qua 100%. Nhap % (0-100), hoac dung --pillars-points neu muon nhap diem tho.")
        warn_off_grid(name, v)
        return max_points * v / 100.0
    # mode == "points": raw points, must not exceed the pillar max.
    if v > max_points:
        raise ValueError(
            f"Tru {name}: diem tho {v} vuot qua toi da {max_points} cua tru. "
            f"Neu muon nhap % thi dung --pillars thay vi --pillars-points."
        )
    warn_off_grid(name, v / max_points * 100 if max_points else 0)
    return v


def parse_pillars(text, mode):
    parts = [p.strip() for p in text.split(",")]
    if len(parts) != len(PILLARS):
        raise ValueError(f"Can dung {len(PILLARS)} gia tri, cach nhau bang dau phay (nhan {len(parts)}).")
    scores = []
    for (name, max_points), raw in zip(PILLARS, parts):
        scores.append(parse_pillar_value(raw, max_points, name, mode))
    return scores


def ask_interactive():
    print("Nhap diem tung tru cot theo muc 0 / 25 / 50 / 75 / 100 (% diem toi da cua tru).")
    print("Nhap % (vi du: 75 = 75% diem toi da). Bo trong = N/A (khong co du lieu) -> tinh 0 (can duoi).")
    scores = []
    for name, max_points in PILLARS:
        while True:
            raw = input(f"  {name} (toi da {max_points} diem, nhap %): ").strip()
            if raw == "":
                print("  Bo trong -> ghi N/A = 0 (can duoi).")
                scores.append(None)
                break
            try:
                scores.append(parse_pillar_value(raw, max_points, name, "percent"))
                break
            except ValueError as e:
                print(f"  Loi: {e} Nhap lai.")
    return scores


def ask_yes_no(prompt):
    while True:
        ans = input(prompt + " (y/n): ").strip().lower()
        if ans in ("y", "yes", "co", "c"):
            return True
        if ans in ("n", "no", "khong", "k", ""):
            return False
        print("  Nhap y hoac n.")


def epm(orders_per_1000, commission, return_rate=0.0):
    return orders_per_1000 * commission * (1.0 - return_rate)


def decide(total, epm_assumption, red_flag=False, missing_evidence=False):
    """Decision label (SKILL.md 5.3). VAO NGAY requires ALL of: total >= 80,
    no red flag, enough key evidence (demand, commission, operations), and
    EPM backed by real data (not just an assumption)."""
    if total >= 80:
        if epm_assumption:
            return "TEST NHO (>=80 nhung EPM chi la gia dinh)"
        if red_flag:
            return "TEST NHO (>=80 nhung co red flag)"
        if missing_evidence:
            return "TEST NHO (>=80 nhung thieu chung cu quan trong)"
        return "VAO NGAY"
    if total >= 65:
        return "TEST NHO"
    if total >= 50:
        return "THEO DOI"
    return "LOAI"


def main():
    ap = argparse.ArgumentParser(description="Win Index v2 calculator — TikTok Shop Affiliate.")
    ap.add_argument("--pillars", help='Diem 6 tru dang PHAN TRAM (0-100) cua toi da tung tru, cach nhau bang dau phay, vi du: "75,75,75,75,75,75". O trong = N/A (thieu du lieu).')
    ap.add_argument("--pillars-points", dest="pillars_points",
                    help='Diem 6 tru dang DIEM THO, cach nhau bang dau phay, vi du: "25,18,13,13,11,3". Moi gia tri khong duoc vuot toi da cua tru do.')
    ap.add_argument("--commission", type=float, default=None,
                    help="Tien hoa hong du kien moi don (VND), vi du: 9840")
    ap.add_argument("--orders-per-1000", type=float, default=BASE_ORDERS_PER_1000,
                    help="Don/1000 view o kich ban co so (mac dinh 0.67)")
    ap.add_argument("--return-rate", type=float, default=0.0,
                    help="Ty le hoan/huy dang thap phan, vi du: 0.1 (=10%%). Mac dinh 0.")
    ap.add_argument("--epm-assumption", action="store_true",
                    help="EPM chi la gia dinh (chua co du lieu that) -> nhan >=80 ha xuong TEST NHO")
    ap.add_argument("--red-flag", action="store_true",
                    help="Co red flag (vi du: danh gia 1 sao gan day co loi nghiem trong) -> nhan >=80 ha xuong TEST NHO")
    ap.add_argument("--missing-evidence", action="store_true",
                    help="Thieu chung cu quan trong ve nhu cau / hoa hong / van hanh -> nhan >=80 ha xuong TEST NHO")
    args = ap.parse_args()

    if args.pillars and args.pillars_points:
        print("Loi: chi dung mot trong hai --pillars (phan tram) hoac --pillars-points (diem tho), khong dung ca hai.", file=sys.stderr)
        return 2

    try:
        if args.pillars:
            scores = parse_pillars(args.pillars, "percent")
            red_flag = args.red_flag
            missing_evidence = args.missing_evidence
        elif args.pillars_points:
            scores = parse_pillars(args.pillars_points, "points")
            red_flag = args.red_flag
            missing_evidence = args.missing_evidence
        else:
            scores = ask_interactive()
            red_flag = ask_yes_no("  Co red flag khong (vi du: danh gia 1 sao gan day co loi nghiem trong)?")
            missing_evidence = ask_yes_no("  Thieu chung cu quan trong ve nhu cau / hoa hong / van hanh?")
    except ValueError as e:
        print(f"Loi: {e}", file=sys.stderr)
        return 2

    # N/A pillars score 0 as a lower bound; max achievable adds their full max.
    total = sum(s for s in scores if s is not None)
    na_max = sum(max_points for (name, max_points), s in zip(PILLARS, scores) if s is None)
    max_achievable = total + na_max
    has_na = na_max > 0
    label = decide(total, args.epm_assumption, red_flag, missing_evidence)

    print("\n===== WIN INDEX v2 =====")
    for (name, max_points), s in zip(PILLARS, scores):
        if s is None:
            print(f"  {name:<24} {'N/A':>5}/{max_points:<3} (thieu du lieu -> 0 can duoi)")
        else:
            pct = s / max_points * 100 if max_points else 0
            print(f"  {name:<24} {s:>5.1f}/{max_points:<3} ({pct:.0f}%)")
    print(f"  {'TONG':<24} {total:>5.1f}/100")
    if has_na:
        print(f"  {'DIEM TOI DA CO THE DAT':<24} {max_achievable:>5.1f}/100 (neu du lieu thieu hoa ra tot)")
    print(f"  Nhan: {label}")
    if total >= 80 and args.epm_assumption:
        print("  Luu y: diem >= 80 nhung EPM chi la gia dinh -> ha xuong TEST NHO (muc 5.3).")
    if total >= 80 and red_flag:
        print("  Luu y: diem >= 80 nhung co red flag -> ha xuong TEST NHO (muc 5.3: VAO NGAY doi khong red flag).")
    if total >= 80 and missing_evidence:
        print("  Luu y: diem >= 80 nhung thieu chung cu quan trong -> ha xuong TEST NHO (muc 5.3: VAO NGAY doi du chung cu).")
    if 50 <= total < 65:
        print("  Luu y: THEO DOI — chua chot lam video chinh, chi dung lam du phong.")

    if args.commission is not None:
        base = args.orders_per_1000
        low = base * LOW_FACTOR
        high = base * HIGH_FACTOR
        print("\n===== EPM (hoa hong ky vong / 1000 view) =====")
        print(f"  Hoa hong/don: {args.commission:,.0f} VND | Ty le hoan/huy: {args.return_rate*100:.0f}%")
        print(f"  Thap  ({low:.2f} don/1000 view): {epm(low, args.commission, args.return_rate):,.0f} VND/1000 view")
        print(f"  Co so ({base:.2f} don/1000 view): {epm(base, args.commission, args.return_rate):,.0f} VND/1000 view")
        print(f"  Cao  ({high:.2f} don/1000 view): {epm(high, args.commission, args.return_rate):,.0f} VND/1000 view")
        if args.epm_assumption:
            print("  Luu y: EPM nay la GIA DINH stress-test (0.33/0.67/1.33), khong phai du bao.")
    else:
        print("\n(Bo qua EPM — chua nhap --commission.)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
