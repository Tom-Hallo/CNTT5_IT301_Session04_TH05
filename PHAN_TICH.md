PHÂN TÍCH BÀI TẬP ZALOPAY
1. Input và Output
Chức năng / hàm	Input	Output
make_txs()	Không có	Danh sách 6 giao dịch mẫu
make_big_txs(n)	Số lượng giao dịch cần tạo	Danh sách giả lập có n giao dịch
net_rec(txs, index)	Lịch sử và chỉ số hiện tại	Số dư tính bằng đệ quy
net_loop(txs)	Lịch sử giao dịch	Số dư tính bằng vòng lặp
largest_spend(txs, index, best)	Lịch sử và khoản chi lớn nhất hiện tại	Giao dịch chi lớn nhất hoặc None
add_tx(txs, tx_type, amount)	Danh sách, loại NAP/CHI, số tiền	Cặp (thành công, thông báo); dữ liệu hợp lệ được thêm vào danh sách
benchmark()	Không có	Bảng kết quả đo thời gian cho 200, 400, 800 giao dịch
recursion_fails(n)	Số giao dịch	True nếu gặp RecursionError, ngược lại False


Chức năng 1 hiển thị số dư và khoản chi lớn nhất. Nếu lịch sử có tối đa 500 giao dịch thì dùng net_rec; nếu dài hơn thì dùng net_loop. Chỉ lịch sử tối đa 500 giao dịch mới tính khoản chi lớn nhất bằng đệ quy.

Chức năng 2 nhận loại giao dịch và số tiền. Loại phải là NAP hoặc CHI, không phân biệt chữ hoa chữ thường. Số tiền phải là số nguyên dương. Không được chi vượt số dư; chi đúng bằng số dư vẫn được chấp nhận.

Chức năng 3 thêm 20.000 giao dịch giả lập vào lịch sử hiện tại.

Chức năng 4 đo thời gian bằng timeit và kiểm tra đệ quy với 5.000 giao dịch.
2. Các trường hợp biên
- Lịch sử rỗng: số dư bằng 0, khoản chi lớn nhất là None.
- Lịch sử có đúng 500 giao dịch: vẫn dùng đệ quy.
- Lịch sử có 501 hoặc 100.000 giao dịch: dùng vòng lặp để tính số dư.
- Không có khoản chi: largest_spend trả về None.
- Có nhiều khoản chi bằng nhau: giữ giao dịch xuất hiện trước.
- Loại giao dịch sai hoặc để trống: không thêm giao dịch.
- Số tiền không phải số nguyên hoặc nhỏ hơn/bằng 0: không thêm giao dịch.
- Chi vượt số dư: trả thông báo số dư hiện tại và không thêm giao dịch.
- Chi đúng bằng số dư: được phép.
- Menu không thuộc 1 đến 5: in đúng thông báo yêu cầu và tiếp tục chạy.
3. Luồng chương trình
1. Gọi make_txs() để tạo lịch sử ban đầu.
2. In menu gồm 5 lựa chọn.
3. Đọc lựa chọn.
4. Nếu chọn 1, chọn thuật toán theo ngưỡng RECURSION_SAFE.
5. Nếu chọn 2, đọc loại và số tiền rồi gọi add_tx.
6. Nếu chọn 3, tạo và nối thêm 20.000 giao dịch.
7. Nếu chọn 4, chạy benchmark và kiểm tra giới hạn đệ quy.
8. Nếu chọn 5, kết thúc.
9. Nếu lựa chọn sai, in thông báo lỗi rồi quay lại menu.
4. Mã giả
Tính số dư đệ quy
net_rec(danh_sach, index):
    nếu index đã bằng độ dài danh sách:
        trả về 0
    lấy giao dịch tại index
    nếu loại là NAP:
        số tiền hiện tại là số dương
    ngược lại:
        số tiền hiện tại là số âm
    trả về số tiền hiện tại + net_rec(danh_sach, index + 1)
Tính số dư bằng vòng lặp
total = 0
duyệt từng giao dịch:
    nếu NAP: cộng số tiền
    nếu CHI: trừ số tiền
trả về total
Tìm khoản chi lớn nhất
nếu đã duyệt hết danh sách:
    trả về best
lấy giao dịch hiện tại
nếu là CHI và chưa có best hoặc số tiền lớn hơn best:
    cập nhật best
gọi lại hàm với index + 1
5. Call stack của net_rec với 3 giao dịch
Giả sử có 3 giao dịch:
- Giao dịch 0: NAP 100.000đ
- Giao dịch 1: CHI 20.000đ
- Giao dịch 2: CHI 10.000đ
Các lời gọi được tạo như sau:
net_rec(txs, 0)
    net_rec(txs, 1)
        net_rec(txs, 2)
            net_rec(txs, 3)
                trả về 0  <- trường hợp cơ sở
Sau đó các khung hàm lần lượt trả kết quả:
net_rec(txs, 2) = -10.000 + 0 = -10.000
net_rec(txs, 1) = -20.000 + (-10.000) = -30.000
net_rec(txs, 0) = 100.000 + (-30.000) = 70.000
Với n giao dịch, tại thời điểm sâu nhất có khoảng n + 1 khung hàm cùng tồn tại trên stack (tính cả lời gọi ở trường hợp cơ sở). Vì vậy bộ nhớ phụ cho call stack là O(n).
6. Vì sao 5.000 giao dịch có thể gây RecursionError?
Python giới hạn độ sâu đệ quy để tránh chương trình dùng quá nhiều stack. Hàm net_rec tạo một lời gọi mới cho mỗi giao dịch, vì thế 5.000 giao dịch cần khoảng 5.001 khung gọi. Con số này thường vượt giới hạn mặc định.

Giá trị giới hạn đệ quy trên môi trường tạo file này là 1000. Máy của bạn có thể khác; hãy chạy lệnh bên dưới để kiểm tra.\n\nGiá trị giới hạn trên máy chạy bài có thể xem bằng:
import sys
print(sys.getrecursionlimit())
Không nên sửa bằng cách tăng giới hạn đệ quy vì stack có giới hạn an toàn của môi trường chạy. Tăng quá cao có thể làm chương trình tiêu thụ nhiều bộ nhớ hoặc gây lỗi nghiêm trọng thay vì xử lý dữ liệu tốt hơn. Bài này dùng vòng lặp khi lịch sử vượt 500 giao dịch.
7. Benchmark
Bảng dưới đây được tạo khi chạy python main.py, lựa chọn 4. Số đo phụ thuộc máy tính, phiên bản Python và tải hệ thống; không nên yêu cầu kết quả phải giống hệt máy soạn đề.
n	Đệ quy (ms/lần)	Vòng lặp (ms/lần)
200	32.544	10.170
400	95.852	22.340
800	177.391	38.031


Chương trình đo 200 và 400 giao dịch bằng cả hai cách. Với 800 giao dịch, benchmark vẫn thử đệ quy để đo thực tế; kết quả có thể thành RecursionError nếu vượt giới hạn Python.
8. So sánh hai cách
Tiêu chí	Đệ quy	Vòng lặp
Thời gian	Có chi phí gọi hàm nhiều lần	Thường nhanh hơn
Bộ nhớ phụ	O(n) cho call stack	O(1)
Lịch sử dài	Có thể gặp RecursionError	An toàn hơn
Dễ thể hiện tư duy đệ quy	Có	Không


net_rec và largest_spend dùng chỉ số để truy cập phần tử, không cắt list bằng [i + 1:]. Nhờ vậy không tạo danh sách con ở mỗi lần gọi. net_loop chỉ dùng vòng lặp, không gọi đệ quy.
9. Kết luận
Chương trình dùng đệ quy để luyện tập với lịch sử ngắn và dùng vòng lặp cho lịch sử dài. Ngưỡng 500 giúp tránh lỗi độ sâu đệ quy. Các thao tác nạp/chi kiểm tra dữ liệu trước khi cập nhật danh sách, giúp chương trình không bị dừng khi người dùng nhập sai.