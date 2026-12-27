# china-school-id-photo-specs

> **Open Reference Specifications for Standard Student & Exam ID Photos (JSON) + Python DPI Converter + Excel Anti-Zero-Loss Text-Locked Template**

Maintained by [学籍拍照助手 (phkai.cn)](https://phkai.cn) under the MIT + NO CLAUDE License ([MITNC-1.0](./LICENSE), `SPDX-License-Identifier: LicenseRef-MITNC-1.0`).

## Included Assets

- [`README.md`](./README.md) — Chinese reference table, formula notes, and format troubleshooting guide.
- [`specs/china_id_photo_specs_2027.json`](./specs/china_id_photo_specs_2027.json) — Machine-readable JSON specifications (pixels, mm, DPI, and KB limits).
- [`scripts/mm_px_dpi_calc.py`](./scripts/mm_px_dpi_calc.py) — Zero-dependency Python script converting between physical millimeters (`mm`), pixel dimensions (`px`), and `DPI` (e.g., `26×32 mm @ 300 DPI => 307×378 px`).
- [`templates/学籍照采集名单防丢零模板_2027示范.xlsx`](./templates/) — Excel template with ID columns pre-formatted as text (`@`) to prevent scientific-notation truncation of 18-digit numbers (all sample rows use fictional test data).

## Disclaimer

All dimensions, DPI, and KB limits are public reference ranges. Always verify against the latest official notice for the current year.

## Links

- Project Homepage: https://phkai.cn
- Browser Local Checker: https://phkai.cn/web/photo-check/
