# china-school-id-photo-specs

> **Open Reference Specifications for Standard Student & Exam ID Photos (JSON) + Python DPI Converter + Excel Anti-Zero-Loss Text-Locked Template**

Maintained by [学籍拍照助手 (phkai.cn)](https://phkai.cn) under the MIT License.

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
# china-school-id-photo-specs

> **Open Reference Specifications for China School Student ID Photos (National Student Registry 2.0 / High School & College Entrance Exams / NTCE / Campus Access Control Face Recognition) + Python DPI Converter + Excel Anti-Zero-Loss Roster Template**

Maintained by [学籍拍照助手 (phkai.cn)](https://phkai.cn) under the MIT License.

## Included Assets

- [`README.md`](./README.md) — Complete Chinese reference table & practical guide for teachers and campus photography teams.
- [`specs/china_id_photo_specs_2027.json`](./specs/china_id_photo_specs_2027.json) — Machine-readable JSON specifications (pixels, mm, DPI, file size KB limits, background color & naming conventions).
- [`scripts/mm_px_dpi_calc.py`](./scripts/mm_px_dpi_calc.py) — Zero-dependency Python script converting between physical millimeters (`mm`), pixel dimensions (`px`), and `DPI` (e.g., `26×32 mm @ 300 DPI => 307×378 px`).
- [`templates/学籍照采集名单防丢零模板_2027示范.xlsx`](./templates/) — Ready-to-use Excel roster template with Column C pre-formatted as text (`@`) to prevent scientific-notation truncation of 18-digit student ID numbers (all sample rows use fictional test data).

## Disclaimer

All dimensions, DPI, KB limits, and background specs are public reference ranges. Always verify against your local provincial education authority or school notice for the current year.

## Official Website

- Homepage: https://phkai.cn
- Windows Desktop Edition & Tutorials: https://phkai.cn/web/pc/
