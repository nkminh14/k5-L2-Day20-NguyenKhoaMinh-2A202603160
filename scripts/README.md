# Công cụ Hỗ trợ Bài Lab (`scripts/` — Mục 11)

Các script dưới đây chỉ sử dụng thư viện chuẩn của Python 3 và lệnh `ffmpeg` trên máy (không cần cài thêm thư viện ngoài cho phần xử lý dữ liệu và kiểm nhãn):

| Script | Dùng ở | Chức năng & Lệnh chạy mẫu |
|---|---|---|
| [`make_clips.py`](make_clips.py) | Task 0 | Đọc `sources.csv`, cắt 4s @ 5fps → 20 frame rộng 1280 px (`%03d`), tạo `contact_sheet.jpg`:<br>`python scripts/make_clips.py --sources sources.csv --raw-dir raw --frames-dir frames --team nhom` |
| [`check_dataset.py`](check_dataset.py) | Task 0, Task 6 | Kiểm 10 clip × 20 frame, rộng 1280 px, tên & thứ tự frame, frame trùng, đủ cột & giấy phép (`QCD-25`, `QCD-27`):<br>`python scripts/check_dataset.py --sources sources.csv --frames-dir frames --team nhom` |
| [`prelabel_acceptance.py`](prelabel_acceptance.py) | Task 2 | Đối chiếu XML pre-label với XML đã sửa, đếm giữ / sửa / xoá / bỏ sót & ID switch:<br>`python scripts/prelabel_acceptance.py --prelabel exports/pre.xml --edited cvat_export/nhom_c03_Minh.xml` |
| [`iaa_video.py`](iaa_video.py) | Task 4, Task 6 | Tính `F1`, độ lệch đường vạch (`px`), `Cohen's kappa`, `ID switch`, `flicker` và ghi vào `reports/agreement.csv`:<br>`python scripts/iaa_video.py --ann1 cvat_export/nhom_c01_Hien.xml --ann2 cvat_export/nhom_c01_Nhung.xml --clip c01 --round v0 --append-csv reports/agreement.csv` |
| [`check_tracks.py`](check_tracks.py) | Task 3, Task 6 | Tự kiểm nhanh các lỗi `QCV-21…24` (nghi ngờ đổi ID, flicker thuộc tính, hình giật `> 10 px`, track đứt quãng):<br>`python scripts/check_tracks.py --xml cvat_export/nhom_c03_Minh.xml` |
| [`gold_compare.py`](gold_compare.py) | Task 6 | Tính `F1` so với `team-gold` và xét quy tắc `Release` / `Hold` / `Rework` theo `reports/qc2_sheet.csv`:<br>`python scripts/gold_compare.py --gold cvat_export/nhom_c01_team_gold.xml --pred cvat_export/nhom_c01_Hien.xml --sample-size 60` |

> **Nhật ký thực thi của nhóm:** Ghi thêm phiên bản model pre-label thực tế và các lệnh đã chạy vào cuối file này trong quá trình làm Task 2, Task 4, Task 6.
