# Phân tích lỗi: báo cáo khách hàng chi tiêu cao

## 1. Mức trung bình tính bằng / và bằng //; hai lỗi làm KH03 bị chọn

Tổng chi tiêu 4 khách là 6.000.001 đồng
- Dùng /: Tb = 1.500.000,25 đồng
- Dùng //:  = 1.500.000 đồng
KH03 chi 1.500.000 đồng nhưng vẫn được chọn do 2 lỗi
- Dùng // làm mất phần lẻ
- Dùng >= nên khách chi bằng mức tb vẫn được chọn
Cách sửa: Dùng / và >.

## 2. Số lần cộng của mã hiện tại
Với mỗi khách chương trình lại cộng chi tiêu của cả n khách.
- Số lần cộng: f(n) n x n = n2
- Big-O: O =(n2)
Việc tính lại tổng nhiều lần là ko cần thiết vì tổng chi tiêu ko đổi.

## 3. Hai vòng lặp nối tiếp
| Vòng | Việc làm | Số lần cộng |
|---|---|---|
| 1 | Tính tổng chi tiêu của tất cả khách | n |
| 2 | So sánh chi tiêu từng khách với mức trung bình và lấy mã khách phù hợp | 0 |
Big-O: O(n) có n lần cộng vì chỉ vòng lặp đầu thực hiện phép cộng

## 4. Gian hàng chưa có khách
Danh sách rỗng sẽ gây lỗi chia cho 0 vì vậy, cần kiểm tra trước và trả về ([], 0) nếu ko có khách.

## 5. Tỉ lệ tăng khi n tăng 10 lần
| | 100 khách | 1.000 khách | Tăng |
|---|---:|---:|---:|
| Mã cũ | 10.000 | 1.000.000 | 100 lần |
| Mã mới | 100 | 1.000 | 10 lần |

Mã cũ tăng 100 lần vì có độ phức tạp O(n2). Mã mới tăng 10 lần vì có độ phức tạp O(n).

## 6. Ước lượng với 200.000 khách
- Mã cũ: 200.000 × 200.000 = 40.000.000.000 lần cộng.
- Mã mới: 200.000 lần cộng.
Mã cũ chạy chậm vì tính lại tổng chi tiêu nhiều lần ố lần cộng tăng theo (n2), tức O(n2).

## 7. Tri ân khách chi lớn hơn 1,5 lần mức trung bình
Đổi điều kiện sang > 1.5 * average để chọn khách chi tiêu cao hơn 1,5 lần mức tb.
Số lần cộng vẫn là n, Big-O vẫn là O(n) vì ko thêm vòng lặp.
