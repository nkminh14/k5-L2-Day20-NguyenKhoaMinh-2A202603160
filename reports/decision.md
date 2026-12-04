# Quyết định Bàn giao Lô dữ liệu (`decision.md`)

## Memo Quyết định (Đúng mẫu 5 dòng — Mục 7)

```text
Nhóm: Nhóm 02 (Nguyễn Khoa Minh, Vũ Thị Nhung, Cao Thị Thúy Hiền)   Guideline: v1 (dự thảo chờ duyệt 3 CR)   Ngày: 2026-12-04   Dữ liệu: 10 clip / 200 frame (0 tự quay, 0 dashcam có xác nhận, 10 YouTube chờ xác minh CC BY)
Mẫu kiểm: Dừng gán nhãn & không nộp data theo hướng dẫn Lab Coach · lỗi nặng: 1 (QCD-25 nguồn dữ liệu) · lỗi chính: 0 (đã chặn QCD-26) · lỗi nhẹ: 0 (QCD-27 đạt 200/200 frame 1280 px)
Đồng thuận (2 overlap clip c01, c02): Chưa xuất XML gán nhãn do tạm dừng ở bước kiểm duyệt nguồn dữ liệu; đã hoàn thiện công cụ iaa_video.py và đề xuất nâng cấp Guideline v0 → v1 qua 3 Form CR (CR-nhom02-01..03).
Quyết định: Hold — lý do: Áp dụng quy tắc số 1, 2 và 4 của Mục 7 (vướng mã QCD-25 thiếu xác minh giấy phép CC BY trên nguồn video mạng, chưa đủ mẫu ≥ 60 nhãn và 3 Form CR đang chờ coach duyệt).
Rủi ro còn lại: Nếu thay bằng 10 video tự quay / CC BY hợp lệ mới nhưng giữ cảnh giao lộ ban đêm và gầm cầu đông xe máy, người gán cần tuân thủ nghiêm 3 quy tắc mới của Guideline v1 (CR-nhom02-01..03) và che GPS/biển số (QCD-26).
```

---

## Bảng đối chiếu Quy tắc Ra quyết định (xét đúng thứ tự 1 → 5 tại Mục 7)

| Thứ tự | Điều kiện kiểm tra theo bài Lab | Ngưỡng chuẩn | Trạng thái thực tế của Nhóm 02 | Kết luận theo quy tắc |
|---:|---|---|---|---|
| 1 | Số lượng nhãn kiểm mẫu từ clip riêng (`c03`–`c10`) | `≥ 60 nhãn` | Tạm dừng bước gán nhãn & không nộp dữ liệu theo hướng dẫn của Lab Coach | Chưa bàn giao (`Hold`) |
| 2 | Lỗi mức **nặng** (riêng `QCD-25` về nguồn & giấy phép) | `0 lỗi` | Phát hiện **`QCD-25`**: nguồn YouTube chưa xác minh đủ giấy phép `CC BY` & nghi ngờ trùng video gốc ở nhóm cảnh đêm | **`Hold`** *(đúng quy định Mục 7 & Mục 9: thiếu thông tin nguồn sau 10:05 → ghi `QCD-25` và quyết định `Hold`, gỡ dữ liệu khỏi gói nộp)* |
| 3 | Bảo vệ quyền riêng tư (`QCD-26`) & Quy cách kỹ thuật (`QCD-27`) | Không lộ PII/GPS; 200 frame `1280 px` | Đã gỡ toàn bộ ảnh khỏi GitHub repo, không chèn ảnh vi phạm vào slide (`0` lỗi `QCD-26`); 200/200 frame đạt chuẩn `1280 px`, `0` frame trùng (`0` lỗi `QCD-27`) | **Đạt** |
| 4 | Ca chưa rõ / Form đề xuất (`CR`) đang chờ Coach duyệt | `0 form chờ` | `3 form` (`CR-nhom02-01..03`) đã soạn đầy đủ, trạng thái `Pending` chờ Coach duyệt trên Google Form lớp | **`Hold`** *(khớp quy tắc số 4 Mục 7)* |
| 5 | **Quyết định cuối cùng** | `Release / Hold / Rework` | Chốt **`Hold`** đến khi bổ sung nguồn dữ liệu hợp lệ và Coach duyệt xong các Form CR | **`Hold`** |
