# Quyết định Bàn giao Lô dữ liệu (`decision.md`)

## Memo Quyết định (Đúng mẫu 5 dòng — Mục 7)

```text
Nhóm: ...   Guideline: v1   Ngày: ...   Dữ liệu: ... clip / ... frame (... tự quay, ... dashcam người thân, ... Creative Commons)
Mẫu kiểm: ... nhãn (≥ 60) · lỗi nặng: ... · lỗi chính: ...% · lỗi nhẹ: ... · lỗi dữ liệu (QCD): ...
Đồng thuận (2 overlap clip): F1 ... → ..., kappa ... → ..., ID switch ... → ...
Quyết định: Release / Hold / Rework — lý do: ...
Rủi ro còn lại: ...
```

---

## Bảng kiểm quy tắc ra quyết định (xét đúng thứ tự 1 → 5)

| Thứ tự | Điều kiện kiểm tra | Ngưỡng | Kết quả thực tế của nhóm | Hành động bắt buộc nếu vi phạm |
|---:|---|---|---|---|
| 1 | Số lượng nhãn kiểm mẫu từ các clip riêng (`c03`–`c10`) | `≥ 60 nhãn` | `... nhãn` | Kiểm thêm cho đủ `≥ 60` trước khi kết luận |
| 2 | Số lỗi mức **nặng** (bao gồm `QCD-25`) | `0 lỗi` | `... lỗi` | **Rework** *(riêng `QCD-25` chỉ do thiếu thông tin nguồn → **Hold**)* |
| 3 | Tỉ lệ lỗi mức **chính** trên tổng số nhãn đã kiểm | `≤ 5.0%` | `...% (.../...)` | Vượt `5%` → **Rework** |
| 4 | Số ca khó / Form đề xuất (`CR`) còn đang chờ coach duyệt | `0 form chờ` | `... form` | Còn ca chờ duyệt → **Hold** |
| 5 | Đạt toàn bộ 4 điều kiện trên | Đạt | `...` | **Release** |

## Tham chiếu nhanh Mã lỗi Mở rộng (Phiếu QC 2 — Day 20)

- **Mã lỗi Video (`QCV`):**
  - `QCV-21` (**chính** — ID): Một vật giữ một ID suốt clip; không gộp hai vật vào một ID.
  - `QCV-22` (**chính** — Thuộc tính): Không `flicker`; thuộc tính chỉ đổi khi ngoài thực tế đổi.
  - `QCV-23` (**nhẹ** — Hình vẽ): Đường vạch, vùng không giật `> 10 px` giữa hai frame liền nhau (khi không do xe di chuyển).
  - `QCV-24` (**chính** — Vòng đời track): Track bắt đầu/kết thúc đúng lúc vật vào/ra hình; bị che đánh dấu `occluded`.
- **Mã lỗi Dữ liệu (`QCD` — kiểm trên toàn bộ `sources.csv` và `frames/`):**
  - `QCD-25` (**nặng** — Nguồn): Mỗi clip có dòng `sources.csv` hợp lệ kèm giấy phép hoặc đồng ý của chủ xe.
  - `QCD-26` (**chính** — Quyền riêng tư): Ảnh đưa ra ngoài nhóm (slide, form, bảng chung) đã làm mờ biển số, mặt người và che tọa độ GPS.
  - `QCD-27` (**nhẹ** — Quy cách): Đúng 20 frame/clip, rộng 1280 px, đặt tên `%03d` đúng mẫu, đúng thứ tự, không có frame trùng.
- **Mã lỗi nền tảng:** Giữ nguyên `QC1-01…QC1-12` (Day 11) và `QC2-13…QC2-20` (Bài giảng Day 20). Ghi chi tiết từng lỗi phát hiện vào [`reports/qc2_sheet.csv`](qc2_sheet.csv).
