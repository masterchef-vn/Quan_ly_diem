# Quản lý điểm học tập (Python Tkinter)

Ứng dụng desktop nhỏ viết bằng **Python + tkinter** (khoảng 110 dòng, một file duy nhất): nhập điểm các môn học, tự quy đổi sang điểm chữ và điểm hệ 4, tính GPA và xếp loại học lực theo thang điểm của PTIT.

> Đây là dự án học tập cá nhân, **không phải công cụ chính thức của PTIT**. Kết quả chỉ để tham khảo, hãy đối chiếu với bảng điểm chính thức của trường.

<!-- Thêm ảnh chụp màn hình: lưu thành screenshot.png cùng thư mục rồi bỏ dấu chú thích ở dòng dưới -->
<!-- ![Ảnh chụp màn hình](screenshot.png) -->

## Tính năng

- Thêm môn học: tên môn, số tín chỉ, điểm hệ 10 (gõ `7,5` hay `7.5` đều được). Nhấn Enter cũng thêm được.
- Xoá một hoặc nhiều môn đã chọn (có hỏi xác nhận).
- Bảng hiển thị điểm chữ và điểm hệ 4 của từng môn; môn điểm F hiện màu đỏ.
- Hiện tổng tín chỉ, GPA hệ 10, GPA hệ 4 và xếp loại học lực.
- Kiểm tra dữ liệu nhập: tín chỉ phải là số nguyên dương, điểm phải từ 0 đến 10.
- Dữ liệu tự lưu vào `diem.json`, mở lại vẫn còn.

## Yêu cầu và cách chạy

- Python 3.9 trở lên, có `tkinter`. Không cần cài thư viện ngoài.
- Windows và macOS: Python tải từ [python.org](https://www.python.org/downloads/) đã có sẵn tkinter (khi cài trên Windows nhớ giữ mục *tcl/tk and IDLE*). Ubuntu/Debian: `sudo apt install python3-tk`.

```bash
git clone https://github.com/masterchef-vn/Quan_ly_diem.git
cd Quan_ly_diem/python_project
python quan_ly_diem.py

```

## Cấu trúc mã nguồn

Toàn bộ mã nằm trong `quan_ly_diem.py`:

| Thành phần | Vai trò |
|---|---|
| `SCALE`, `RANKS` | Bảng thang điểm và bảng xếp loại học lực (sửa hai bảng này nếu trường khác quy định khác) |
| `convert(score)` | Đổi điểm hệ 10 sang (điểm chữ, điểm hệ 4) |
| `rank(gpa4)` | Xếp loại học lực theo GPA hệ 4 |
| `class App` | Cửa sổ chính |
| `App.load` / `App.save` | Đọc và ghi `diem.json` |
| `App.build` | Dựng giao diện: form nhập, bảng điểm, nút xoá, dòng tóm tắt |
| `App.add` / `App.delete` | Thêm và xoá môn học |
| `App.refresh` | Vẽ lại bảng và tính lại GPA |

## Thang điểm

| Điểm hệ 10 | Điểm chữ | Hệ 4 |
|---|---|---|
| 9,0 – 10 | A+ | 4,0 |
| 8,5 – dưới 9,0 | A | 3,7 |
| 8,0 – dưới 8,5 | B+ | 3,5 |
| 7,0 – dưới 8,0 | B | 3,0 |
| 6,5 – dưới 7,0 | C+ | 2,5 |
| 5,5 – dưới 6,5 | C | 2,0 |
| 5,0 – dưới 5,5 | D+ | 1,5 |
| 4,0 – dưới 5,0 | D | 1,0 |
| Dưới 4,0 | F | 0,0 |

Xếp loại học lực theo GPA hệ 4: Xuất sắc 3,60 – 4,00 · Giỏi 3,20 – dưới 3,60 · Khá 2,50 – dưới 3,20 · Trung bình 2,00 – dưới 2,50 · Yếu 1,00 – dưới 2,00 · Kém dưới 1,00.

Nguồn: [tài liệu chương trình đào tạo của PTIT](https://apiquanlydaotao.ptit.edu.vn/documents/fileUpload-1659077070890-chuong_trinh_dao_tao_khmt__final_ban_hanh_.pdf) và [lược trích quy chế của PTIT](https://ptit.edu.vn/giaovu/wp-content/uploads/2021/10/Luoc-trich-1-so-quy-dinh-lien-quan-den-sinh-vien.pdf).

## Lưu ý và giới hạn

- Tài liệu gốc ghi D+ là "5,0 đến 5,5" (trùng mốc 5,5 với C). Dự án hiểu D+ là 5,0 – dưới 5,5.
- Mọi điểm từ 8,5 đến dưới 9,0 đều quy thành A (3,7), nên một bảng điểm toàn khoảng 8,5 vẫn ra GPA hệ 4 là 3,7 và được xếp Xuất sắc. Đó là đặc điểm của thang 4 theo bậc, không phải lỗi tính toán.
- GPA hiển thị làm tròn 2 chữ số, còn xếp loại dựa trên giá trị chưa làm tròn, nên ở sát mốc (ví dụ 3,599) có thể thấy số hiển thị là 3,60 nhưng xếp loại vẫn là Giỏi.
- Nếu `diem.json` bị hỏng, ứng dụng bắt đầu với danh sách trống và lần lưu tiếp theo sẽ ghi đè file đó. Hãy sao lưu file nếu dữ liệu quan trọng.
- Chưa xử lý: môn học lại, môn điều kiện, học phần không tính vào GPA, việc hạ bậc xếp hạng tốt nghiệp (do điểm F vượt 5% tín chỉ hoặc bị kỷ luật), và chưa chia theo học kỳ.

## Dữ liệu cá nhân

Điểm của bạn được lưu trong `diem.json` cạnh `quan_ly_diem.py`. File này nằm trong `.gitignore` nên **không** bị đưa lên GitHub.

## Hướng phát triển

- [ ] Thêm cột học kỳ và tính GPA từng kỳ
- [ ] Sửa thông tin một môn đã nhập
- [ ] Sắp xếp bảng khi bấm vào tiêu đề cột
- [ ] Xuất danh sách ra CSV
- [ ] Nhập GPA mục tiêu và tính điểm cần đạt ở các môn còn lại
