from vi_dien_tu import (
    RECURSION_SAFE,
    make_txs,
    make_big_txs,
    net_rec,
    net_loop,
    largest_spend,
    add_tx,
    format_money,
    benchmark,
    recursion_fails
)

def show_menu():
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def show_balance(txs):
    count = len(txs)
    if count <= RECURSION_SAFE:
        total = net_rec(txs)
        method = "đệ quy"
    else:
        total = net_loop(txs)
        method = "vòng lặp"

    print("Số dư: " + format_money(total) + " (tính bằng " + method + ", " + str(count) + " giao dịch)")

    if count <= RECURSION_SAFE:
        spend = largest_spend(txs)
        if spend is None:
            print("Chưa có khoản chi.")
        else:
            print("Khoản chi lớn nhất: " + spend["id"] + " " + format_money(spend["amount"]))


def show_benchmark():
    print("n | đệ quy (ms) | vòng lặp (ms)")
    results = benchmark()
    for n, recursive_ms, loop_ms in results:
        if recursive_ms is None:
            recursive_text = "không đo"
        else:
            recursive_text = "{:.3f}".format(recursive_ms)
        print(str(n) + " | " + recursive_text + " | " + "{:.3f}".format(loop_ms))

    if recursion_fails(5000):
        print("Đệ quy với 5000 giao dịch: gặp RecursionError")
    else:
        print("Đệ quy với 5000 giao dịch: không gặp RecursionError")


def main():
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_balance(txs)
        elif choice == "2":
            tx_type = input("Loại (NAP/CHI): ")
            amount = input("Số tiền (đồng): ")
            success, message = add_tx(txs, tx_type, amount)
            print(message)
        elif choice == "3":
            txs.extend(make_big_txs(20000))
            print("Đã nạp thêm 20.000 giao dịch. Tổng số: " + str(len(txs)))
        elif choice == "4":
            show_benchmark()
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
