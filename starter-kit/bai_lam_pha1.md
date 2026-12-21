# BÀI LÀM PHA 1 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên: Nguyễn Khánh Hoàng**
- **Lớp: CNTT04**
- **Link repository:**
- **Hệ điều hành (Windows/macOS): Window**
- **Phiên bản Python (gõ `python --version`):Python 3.14.4**

## Câu 1. Phân tích độ phức tạp thuật toán


| Hàm              | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                             |
| ----------------- | --------------------------------------- | -------------------------------------------------------------- |
| tim_yeu_cau       | O(N)                                    | Duyệt qua từng phần tử để tìm mã trong danh sách      |
| dem_yeu_cau_trung | O(n^2)                                  | Hai vòng lặp lồng nhau so sánh mọi cặp phần tử         |
| kiem_tra_tat_ca   | O(N)                                    | Duyệt lần lượt từng yêu cầu để kiểm tra trạng thái |

## Câu 2. Cài đặt hàng đợi bằng danh sách liên kết đơn

> Chấm trực tiếp trên file `techcare/hang_doi.py`. Đánh dấu `[x]` vào các mục đã hoàn thành.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X]  size

## Câu 3. Quản lý yêu cầu với chức năng Hoàn tác

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [ ]  them_yeu_cau
- [ ]  xoa_yeu_cau
- [ ]  hoan_tac

## Câu 4. Chức năng Làm lại

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [ ]  hoan_tac đẩy thao tác vào _lam_lai
- [ ]  lam_lai
- [ ]  them_yeu_cau, xoa_yeu_cau xoá hết _lam_lai khi có thao tác mới

## Câu 5. Bài toán đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file `techcare/de_quy.py`.

- [ ]  tong_chi_phi
- [ ]  la_doi_xung (đã sửa trường hợp cơ sở)

### b) Chuỗi gây lỗi

```text
(Ghi chuỗi gây lỗi vào đây – xoá dòng này)
```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)
```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
