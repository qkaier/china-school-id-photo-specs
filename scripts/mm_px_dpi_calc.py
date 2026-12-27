#!/usr/bin/env python3
"""Universal mm <-> px <-> DPI calculator for standard ID / school photos (MITNC-1.0 License)."""
import argparse


def mm_to_px(mm: float, dpi: int) -> int:
    return round(mm / 25.4 * dpi)


def px_to_mm(px: int, dpi: int) -> float:
    return round(px / dpi * 25.4, 2)


def main():
    ap = argparse.ArgumentParser(description="证件照毫米(mm)与像素(px)/DPI双向换算工具")
    ap.add_argument("--mm", nargs=2, type=float, metavar=("W_MM", "H_MM"), help="输入宽 高(毫米)，如 --mm 26 32")
    ap.add_argument("--px", nargs=2, type=int, metavar=("W_PX", "H_PX"), help="输入宽 高(像素)，如 --px 307 378")
    ap.add_argument("--dpi", type=int, default=300, help="目标 DPI，默认 300")
    args = ap.parse_args()

    if args.mm:
        w_px, h_px = mm_to_px(args.mm[0], args.dpi), mm_to_px(args.mm[1], args.dpi)
        print(f"{args.mm[0]}×{args.mm[1]} mm @ {args.dpi} DPI  =>  {w_px}×{h_px} px")
    elif args.px:
        w_mm, h_mm = px_to_mm(args.px[0], args.dpi), px_to_mm(args.px[1], args.dpi)
        print(f"{args.px[0]}×{args.px[1]} px @ {args.dpi} DPI  =>  {w_mm}×{h_mm} mm")
    else:
        for name, w, h in [("学籍网2.0(26×32mm)", 26, 32), ("标准一寸(25×35mm)", 25, 35), ("小二寸(33×48mm)", 33, 48)]:
            print(f"{name} @ {args.dpi} DPI  =>  {mm_to_px(w, args.dpi)}×{mm_to_px(h, args.dpi)} px")


if __name__ == "__main__":
    main()
