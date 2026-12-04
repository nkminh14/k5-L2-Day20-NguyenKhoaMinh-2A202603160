# Nhật ký thay đổi Guideline (`changelog.md`)

Theo dõi lịch sử nâng cấp quy tắc từ `guideline_v0` sang `guideline_v1`. Mọi sửa đổi quy tắc gán nhãn đều đi qua Form đề xuất (`CR`) tại [`reports/change_requests.csv`](../reports/change_requests.csv).

## Lịch sử phiên bản

### `v1.0` — Dự thảo cập nhật sau phân tích Edge Case (`2026-12-04`)

| STT | Mã form (`cr_id`) | Người đề xuất | Bằng chứng (`clip`, `frame`) | Loại ca khó | Nội dung cập nhật vào Guideline v1 |
|---:|---|---|---|---|---|
| 1 | `CR-nhom02-01` | Nguyễn Khoa Minh | `c01 f00–f19` | Loại B (Quy tắc chưa rõ) | Không gộp bảng đếm ngược tách rời vào box `traffic_light`; giữ nguyên `color` qua các frame bị chói đèn pha tạm thời để chặn lỗi `flicker` (`QCV-22`). |
| 2 | `CR-nhom02-02` | Nguyễn Khoa Minh | `c01 f05–f19`, `c02 f00–f16` | Loại B (Quy tắc chưa rõ) | Tách quy tắc riêng cho vùng tĩnh `crosswalk`: còn thấy `≥ 2` vạch định vị (che `≤ 80%`) thì giữ duy nhất 1 polygon + bật `occluded = 1` suốt clip (chặn lỗi `ID switch` `QCV-21`). |
| 3 | `CR-nhom02-03` | Nguyễn Khoa Minh | `c02 f00–f19`, `c07 f00–f09` | Loại B (Quy tắc chưa rõ) | Quy định biển tròn viền đỏ trên dầm cầu thuộc `sign_group = prohibition` (QCVN 41) và tách biển phụ khỏi box biển chính. |
| 4 | *(Ghi chú dữ liệu)* | Vũ Thị Nhung | `c03, c04, c05, c10` | Loại C & D (Cảnh tối / Lỗi dữ liệu) | Bổ sung vào Vùng không gán: watermark `/ CUA BAC GATE` (`c03`), bóng hộp giấy trên kính (`c04`), dòng giờ/GPS (`c04, c05, c10`) và vùng tối ngoài đèn pha (`c10`). |

### `v0.1` — Khởi tạo Task 1 (`2026-12-04`)

- Khảo sát 10 clip (`c01`–`c10`), chọn 5 lớp chính (`lane`, `drivable`, `traffic_light`, `traffic_sign`, `crosswalk`) và thiết lập cấu hình nhãn chuẩn [`cvat/labels.json`](../cvat/labels.json).
- Đưa ra 5 quy tắc video ban đầu, vùng không gán và 4 câu hỏi phân vân cần kiểm chứng.
