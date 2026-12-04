# Khuôn nội dung 5 Slide (`present_outline.md`)

Điền số liệu thực tế ở Task 7 rồi xuất ra `present.pdf` nộp lên Drive nhóm.

---

## Slide 1 · Dữ liệu & Pre-label
- **Nguồn 10 clip (200 frame):** `...` tự quay · `...` dashcam người thân · `...` Creative Commons (`...` video đã loại vì `...`)
- **Phân bố cảnh:** `...` giao lộ có đèn · `...` vạch rõ · `...` hẻm/vạch mờ · `...` nhiều biển · `...` đêm/mưa
- **Pre-label (`...`):** Giữ `...%` · Sửa `...%` · Xoá `...%` · Bỏ sót `...` track · ID switch ban đầu `...`

---

## Slide 2 · Quy trình & Phân vai (Round 1 → Round 2)
- **Round 1:** Minh (Annotator 1 + Pre-label/IAA) · Nhung (Data lead + Annotator 2) · Hiền (Guideline owner + Reviewer)
- **Round 2 (Đổi vai Task 6):** Minh (Reviewer kiểm mẫu) · Nhung (Guideline owner) · Hiền (Sửa/kiểm theo v1 & tổng hợp QC)

---

## Slide 3 · Độ đồng thuận `v0 → v1` (Overlap `c01`, `c02`)
| Chỉ số | v0 | v1 | Ngưỡng tham chiếu |
|---|---:|---:|---|
| F1 (`IoU ≥ 0.5`) | | | Càng gần 1 càng tốt |
| Độ lệch vạch TB (`px`) | | | `≤ 5 px` |
| Cohen's kappa | | | `≥ 0.8` |
| ID switch | | | Càng thấp càng tốt |
| Flicker | | | `0` |

---

## Slide 4 · 2 Edge Case tiêu biểu & Form sửa Guideline
- **Ca 1 (`c... f...`, mã form `CR-...` — Coach: `...`):** Quy tắc cũ → Quy tắc mới *(kèm ảnh đã làm mờ biển số/mặt người/GPS)*
- **Ca 2 (`c... f...`, mã form `CR-...` — Coach: `...`):** Quy tắc cũ → Quy tắc mới *(kèm ảnh đã làm mờ biển số/mặt người/GPS)*

---

## Slide 5 · Kiểm mẫu QC 2, Quyết định & 1 Bài học
- **Mẫu kiểm (`≥ 60` nhãn):** `...` nhãn · Lỗi nặng: `...` · Lỗi chính: `...%` · Lỗi nhẹ: `...` · Mã `QCD`: `...`
- **Quyết định bàn giao:** **`Release / Hold / Rework`** — Lý do: `...`
- **1 Bài học lớn nhất của nhóm:** `...`
