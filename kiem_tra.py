import subprocess
import sys
from vi_dien_tu import (
    RECURSION_SAFE,
    make_txs,
    make_big_txs,
    net_rec,
    net_loop,
    largest_spend,
    add_tx,
    recursion_fails
)


def run_tests():
    tests = []

    txs = make_txs()
    tests.append(("Dữ liệu mẫu có 6 giao dịch", len(txs) == 6))
    tests.append(("Số dư mẫu bằng 411.000đ", net_rec(txs) == 411000 and net_loop(txs) == 411000))
    biggest = largest_spend(txs)
    tests.append(("Khoản chi lớn nhất là ZP003", biggest is not None and biggest["id"] == "ZP003" and biggest["amount"] == 120000))

    empty_spend = [{"id": "ZP001", "type": "NAP", "amount": 1000}]
    tests.append(("Không có khoản chi trả None", largest_spend(empty_spend) is None))

    equal_spends = [
        {"id": "ZP001", "type": "CHI", "amount": 500},
        {"id": "ZP002", "type": "CHI", "amount": 500}
    ]
    tests.append(("Khoản chi bằng nhau lấy khoản trước", largest_spend(equal_spends)["id"] == "ZP001"))

    new_txs = make_txs()
    success, message = add_tx(new_txs, "chi", 150000)
    tests.append(("Chi hợp lệ được ghi nhận", success and new_txs[-1]["id"] == "ZP007" and net_loop(new_txs) == 261000))

    success, message = add_tx(new_txs, "CHI", 999999)
    tests.append(("Không cho chi vượt số dư", not success and message == "Lỗi: Số dư không đủ: còn 261.000đ"))

    success, message = add_tx(new_txs, "NAP", "abc")
    tests.append(("Từ chối số tiền sai", not success))

    long_txs = make_big_txs(100000)
    tests.append(("100.000 giao dịch dùng được vòng lặp", net_loop(long_txs) == 0))

    # Kiểm tra menu tự động bằng cách gửi lần lượt thao tác sai, xem số dư, rồi thoát.
    input_text = "abc\n1\n2\nSAI\n100\n2\nCHI\n999999\n5\n"
    process = subprocess.run(
        [sys.executable, "main.py"],
        input=input_text,
        text=True,
        capture_output=True,
        timeout=10
    )
    output = process.stdout
    cli_ok = (
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." in output
        and "Số dư: 411.000đ (tính bằng đệ quy, 6 giao dịch)" in output
        and "Lỗi: Loại giao dịch phải là NAP hoặc CHI." in output
        and "Lỗi: Số dư không đủ: còn 411.000đ" in output
        and "Đã thoát chương trình." in output
    )
    tests.append(("Chạy thử menu và thông báo", process.returncode == 0 and cli_ok))

    passed = 0
    for name, result in tests:
        if result:
            print("[ĐẠT] " + name)
            passed += 1
        else:
            print("[LỖI] " + name)

    print("Kết quả: " + str(passed) + "/" + str(len(tests)) + " kiểm tra đạt.")
    return passed == len(tests)


if __name__ == "__main__":
    run_tests()
