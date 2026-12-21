# ÔN TẬP CẤU TRÚC DỮ LIỆU VÀ GIẢI THUẬT

## I. QUY ĐỊNH

- Làm bài cá nhân bằng Python 3.10 trở lên.
- Sử dụng VS Code, Terminal/PowerShell, GitHub và pytest.
- Bài thi gồm 2 pha:
  - **Pha 1:** 60 phút đầu,
  - **Pha 2:** 30 phút cuối,
- Tạo repository public tên: `[Tên_Lớp]_CTDL-GT_H02`.
- Không sao chép bài của sinh viên khác.
- Chỉ sử dụng thư viện chuẩn Python và pytest.

## II. BỐI CẢNH

Bạn là lập trình viên mới tại hệ thống quản lý hỗ trợ kỹ thuật **TechCare** của một trường đại học.

Hệ thống đang quản lý các yêu cầu hỗ trợ kỹ thuật từ sinh viên và giảng viên.

Hiện tại, hệ thống có những chức năng:

1. Tiếp nhận yêu cầu hỗ trợ và đưa vào hàng chờ xử lý.
2. Quản lý danh sách yêu cầu đã tiếp nhận.
3. Cho phép hoàn tác và làm lại các thao tác quản lý yêu cầu.
4. Tính tổng chi phí sửa chữa bằng đệ quy.
5. Một số hàm xử lý dữ liệu đang tồn tại lỗi.

Nhiệm vụ của bạn là phân tích, hoàn thiện, sửa lỗi và kiểm thử các module trong thư mục `techcare`.

## III. MỤC TIÊU

**Pha 1:**

- Phân tích độ phức tạp thuật toán.
- Cài đặt hàng đợi bằng danh sách liên kết đơn.
- Triển khai chức năng Undo/Redo bằng hai Stack.
- Xây dựng hàm đệ quy.
- Phát hiện và sửa lỗi hàm kiểm tra chuỗi đối xứng.

**Pha 2:**

- Mở rộng hàng đợi với chức năng hủy yêu cầu hỗ trợ bất kỳ.
- Sử dụng AI để tham khảo giải pháp.
- Viết kiểm thử bằng pytest.
- Phân tích độ phức tạp và kiểm chứng các trường hợp biên.

## IV. CẤU TRÚC STARTER KIT

Giảng viên cung cấp thư mục:

```text
starter-kit/
├── bai_lam_pha1.md
├── bai_lam_pha2.md
└── techcare/
    ├── phan_tich.py
    ├── hang_doi.py
    ├── quan_ly_yeu_cau.py
    ├── de_quy.py
    ├── test_huy_yeu_cau.py
    ├── kiem_chung.py
    └── tu_kiem_tra.py
```

### Quy ước chung

- Chỉ viết code tại các vị trí có chú thích `# HOAN_THIEN`, `# PHA_2` hoặc `# SUA_LOI`.
- Không thay đổi tên file, tên lớp, tên hàm và thuộc tính đã được cung cấp.
- Được phép tạo thêm hàm phụ trong cùng file.
- Hàng đợi phải sử dụng Node liên kết qua `head`, `tail`, không được sử dụng `list` hoặc `deque` để lưu trữ bên trong.
- Các mã yêu cầu hỗ trợ là chuỗi, ví dụ: `TC001`, `TC002`, `TC003`.
- Các phương thức có sẵn trong starter-kit được phép sử dụng.

## V. YÊU CẦU NGHIỆP VỤ

---

# PHA 1 – KHÔNG SỬ DỤNG AI (60 PHÚT)

### Câu 1. Phân tích độ phức tạp thuật toán (12 điểm)

Mở file `phan_tich.py` (không sửa).

Trong file có ba hàm:

- `tim_yeu_cau(ds, ma)`: tìm vị trí yêu cầu hỗ trợ có mã tương ứng trong danh sách.
- `dem_yeu_cau_trung(ds)`: đếm số phần tử trùng nhau trong danh sách bằng cách so sánh các cặp phần tử.
- `kiem_tra_tat_ca(ds)`: kiểm tra tất cả yêu cầu trong danh sách có trạng thái `"completed"` hay không.

**Yêu cầu:**

Với mỗi hàm, hãy:

1. Xác định độ phức tạp thời gian trong trường hợp xấu nhất bằng Big-O.
2. Giải thích lý do dựa trên vòng lặp hoặc thao tác quyết định độ phức tạp.
3. Ghi câu trả lời vào `bai_lam_pha1.md`.

### Câu 2. Cài đặt hàng đợi bằng danh sách liên kết đơn (20 điểm)

Mở file `hang_doi.py`.

Hoàn thiện lớp `LinkedQueue`.

Hàng đợi hoạt động theo nguyên tắc **FIFO (First In First Out)**: yêu cầu đến trước được xử lý trước.

Các thuộc tính:

- `head`: Node đầu tiên.
- `tail`: Node cuối cùng.
- `_size`: số lượng phần tử hiện có.

Các phương thức `is_empty()`, `peek()` và `to_list()` đã được cung cấp.

**Yêu cầu:**

#### a. `enqueue(value)`

- Thêm một yêu cầu mới vào cuối hàng đợi.
- Nếu hàng đợi rỗng, `head` và `tail` cùng trỏ đến Node mới.
- Nếu hàng đợi đã có phần tử, liên kết Node mới vào sau `tail`.
- Cập nhật `tail`.
- Tăng `_size`.
- Độ phức tạp yêu cầu: $O(1)$.

#### b. `dequeue()`

- Lấy và trả về giá trị ở đầu hàng đợi.
- Cập nhật `head` sang Node tiếp theo.
- Giảm `_size`.
- Nếu lấy phần tử cuối cùng, phải cập nhật cả `head` và `tail` thành `None`.
- Nếu hàng đợi rỗng, phát sinh `IndexError("hàng đợi rỗng")`.
- Độ phức tạp yêu cầu: $O(1)$.

#### c. `size()`

- Trả về số lượng phần tử hiện tại trong hàng đợi với độ phức tạp $O(1)$.

### Câu 3. Quản lý yêu cầu với chức năng Hoàn tác (12 điểm)

Mở file `quan_ly_yeu_cau.py`.

Hoàn thiện lớp `QuanLyYeuCau`.

Lớp có hai thuộc tính:

- `ds_yeu_cau`: danh sách mã yêu cầu hỗ trợ.
- `_lich_su`: Stack lưu lịch sử thao tác.

Mỗi thao tác được ghi nhận như sau:

- Thêm yêu cầu: `("them", ma_yeu_cau)`.
- Xóa yêu cầu: `("xoa", ma_yeu_cau, vi_tri)`.

**Các phương thức:**

#### a. `them_yeu_cau(ma)`

- Thêm mã yêu cầu vào cuối danh sách.
- Ghi thao tác vào `_lich_su`.
- Trả về `True`.

#### b. `xoa_yeu_cau(ma)`

- Xóa lần xuất hiện đầu tiên của mã yêu cầu trong danh sách.
- Ghi lại thao tác xóa cùng vị trí ban đầu.
- Trả về `True` nếu xóa thành công.
- Trả về `False` nếu không tìm thấy mã.
- Nếu không tìm thấy, không được ghi lịch sử.

#### c. `hoan_tac()`

Lấy thao tác gần nhất từ `_lich_su` và khôi phục trạng thái danh sách:

- Nếu thao tác gần nhất là thêm: xóa mã vừa thêm khỏi cuối danh sách.
- Nếu thao tác gần nhất là xóa: chèn lại mã vào đúng vị trí ban đầu.
- Trả về mã yêu cầu được hoàn tác.
- Nếu Stack rỗng, trả về `None` và giữ nguyên danh sách.

### Câu 4. Chức năng Làm lại (13 điểm)

Tiếp tục hoàn thiện `quan_ly_yeu_cau.py`.

Sử dụng Stack `_lam_lai` đã được khai báo sẵn.

#### a. `hoan_tac()`

Sau khi hoàn tác thành công, đưa thao tác vừa lấy ra vào `_lam_lai`.

#### b. `lam_lai()`

Lấy thao tác gần nhất từ `_lam_lai` và thực hiện lại:

- Nếu thao tác là thêm: thêm mã yêu cầu vào cuối danh sách.
- Nếu thao tác là xóa: xóa mã yêu cầu tại vị trí đã lưu.
- Đưa thao tác vừa thực hiện trở lại `_lich_su`.
- Trả về mã yêu cầu được thực hiện lại.
- Nếu `_lam_lai` rỗng, trả về `None`.

#### c. Quy tắc quan trọng

- Khi có thao tác mới (thêm hoặc xóa yêu cầu), phải xóa toàn bộ lịch sử làm lại `_lam_lai`.
- Không gọi `them_yeu_cau()` hoặc `xoa_yeu_cau()` bên trong `lam_lai()`, vì các hàm này sẽ tự ghi lịch sử và xóa Stack làm lại.

**Ví dụ:**

```text
Thêm TC001
Thêm TC002
Hoàn tác
-> Danh sách: [TC001]

Làm lại
-> Danh sách: [TC001, TC002]

Hoàn tác
-> Danh sách: [TC001]

Thêm TC003
-> Danh sách: [TC001, TC003]

Làm lại
-> Kết quả: None
```

### Câu 5. Bài toán đệ quy (13 điểm)

Mở file `de_quy.py`.

#### a. Tính tổng chi phí sửa chữa

Hoàn thiện hàm:

```python
def tong_chi_phi(ds_chi_phi):
    pass
```

**Yêu cầu:**

- Tính tổng các chi phí trong danh sách bằng đệ quy.
- Không sử dụng vòng lặp `for`, `while`.
- Không sử dụng list comprehension.
- Không sử dụng `sum()`, `map()`, `reduce()`.

**Ví dụ:**

```python
tong_chi_phi([100, 200, 150])  # 450
tong_chi_phi([50])             # 50
tong_chi_phi([])               # 0
```

#### b. Sửa lỗi hàm kiểm tra mã yêu cầu đối xứng

Hàm `la_doi_xung(ma)` được cung cấp nhưng có lỗi ở một số trường hợp.

**Yêu cầu:**

1. Chạy thử với chuỗi đối xứng có độ dài chẵn.
2. Chạy thử với chuỗi đối xứng có độ dài lẻ.
3. Chạy thử với chuỗi rỗng.
4. Ghi lại một trường hợp gây lỗi, tên lỗi Python và nguyên nhân.
5. Sửa hàm để hoạt động chính xác với mọi chuỗi, kể cả chuỗi rỗng.

Chỉ được sửa phần trường hợp cơ sở, giữ nguyên cách triển khai đệ quy.

---

# PHA 2 – ĐƯỢC SỬ DỤNG AI (30 PHÚT)

### Câu 6. Hủy yêu cầu hỗ trợ khỏi hàng đợi (12 điểm)

Khách hàng có thể hủy yêu cầu hỗ trợ ngay cả khi yêu cầu đang nằm giữa hàng đợi.

Mở file `hang_doi.py`.

Hoàn thiện phương thức:

```python
def huy_yeu_cau(self, ma):
    pass
```

**Yêu cầu:**

1. Tìm Node đầu tiên có giá trị bằng `ma`.
2. Xóa Node đó khỏi hàng đợi.
3. Các yêu cầu còn lại phải giữ nguyên thứ tự.
4. Nếu tìm thấy, trả về `True`.
5. Nếu không tìm thấy hoặc hàng đợi rỗng, trả về `False`.
6. Cập nhật chính xác `head`, `tail`, `_size`.

Phải xử lý đầy đủ các trường hợp:

- Hủy yêu cầu ở đầu hàng.
- Hủy yêu cầu ở giữa hàng.
- Hủy yêu cầu ở cuối hàng.
- Hủy yêu cầu duy nhất.
- Hủy mã không tồn tại.
- Có nhiều yêu cầu trùng mã: chỉ xóa lần xuất hiện đầu tiên.

Sau khi hủy yêu cầu, các thao tác `enqueue()` và `dequeue()` vẫn phải hoạt động chính xác.

### Câu 7. Kiểm thử bằng pytest (7 điểm)

Mở file `test_huy_yeu_cau.py`.

Viết hai hàm kiểm thử:

#### a. `test_huy_yeu_cau_cuoi_hang`

- Tạo hàng đợi mới.
- Thêm ba yêu cầu.
- Hủy yêu cầu cuối cùng.
- Thêm một yêu cầu mới.
- Kiểm tra thứ tự các yêu cầu còn lại.
- Kiểm tra `tail` hoạt động chính xác thông qua các thao tác tiếp theo.

#### b. `test_huy_yeu_cau_dau_hang`

- Tạo hàng đợi mới.
- Thêm hai yêu cầu.
- Hủy yêu cầu đầu tiên.
- Kiểm tra giá trị trả về.
- Gọi `dequeue()` để xác nhận phần tử tiếp theo.

Chạy lệnh:

```bash
python -m pytest -q test_huy_yeu_cau.py
```

Ghi kết quả kiểm thử vào `bai_lam_pha2.md`.

### Câu 8. Kiểm chứng và phân tích (6 điểm)

#### a. Kiểm chứng

Chạy file `kiem_chung.py` (không sửa).

Chương trình sẽ kiểm tra các trường hợp:

- **TH1:** Hàng đợi rỗng.
- **TH2:** Hàng đợi chỉ có một phần tử và hủy phần tử đó.
- **TH3:** Hủy phần tử cuối hàng rồi thêm phần tử mới.
- **TH4:** Hủy mã không tồn tại.

**Yêu cầu:**

- Ghi lại kết quả thực tế.
- Đánh giá từng trường hợp Đúng/Sai.
- Nếu sai, giải thích nguyên nhân.

#### b. Phân tích độ phức tạp

Phương thức `huy_yeu_cau()` gồm hai bước:

1. Tìm Node cần hủy.
2. Gỡ Node khỏi danh sách liên kết.

Hãy xác định:

- Độ phức tạp thời gian xấu nhất của bước tìm kiếm.
- Độ phức tạp thời gian của bước gỡ Node khi đã biết Node đứng trước.
- Độ phức tạp tổng thể của `huy_yeu_cau()`.
- Nếu sử dụng danh sách liên kết đôi thì độ phức tạp tổng thể có giảm không? Giải thích.

### Câu 9. Nộp bài (5 điểm)

Sử dụng một repository duy nhất.

Cấu trúc sau khi hoàn thành:

```text
[Tên_Lớp]_CTDL-GT_H02/
├── bai_lam_pha1.md
├── bai_lam_pha2.md
└── techcare/
    ├── phan_tich.py
    ├── hang_doi.py
    ├── quan_ly_yeu_cau.py
    ├── de_quy.py
    ├── test_huy_yeu_cau.py
    ├── kiem_chung.py
    └── tu_kiem_tra.py
```

**Yêu cầu:**

- Commit lần 1 trước khi kết thúc phút 60.
- Commit lần 2 trước khi kết thúc phút 90.
- Commit lần 1 ghi chú: `Pha 1`.
- Commit lần 2 ghi chú: `Pha 2`.
- Nộp link repository lên hệ thống.
