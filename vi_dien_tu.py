RECURSION_SAFE = 500


def make_txs():
    # Sáu giao dịch mẫu có số dư cuối là 411.000đ.
    return [
        {"id": "ZP001", "type": "NAP", "amount": 500000},
        {"id": "ZP002", "type": "CHI", "amount": 50000},
        {"id": "ZP003", "type": "CHI", "amount": 120000},
        {"id": "ZP004", "type": "NAP", "amount": 100000},
        {"id": "ZP005", "type": "CHI", "amount": 19000},
        {"id": "ZP006", "type": "CHI", "amount": 0}
    ]


def make_big_txs(n):
    # Tạo dữ liệu giả lập có số tiền nhỏ để kiểm tra lịch sử dài.
    txs = []
    for i in range(n):
        if i % 2 == 0:
            tx_type = "NAP"
        else:
            tx_type = "CHI"
        txs.append({
            "id": "FAKE" + str(i + 1).zfill(6),
            "type": tx_type,
            "amount": 1000
        })
    return txs


def net_rec(txs, index=0):
    """Tính số dư bằng đệ quy theo chỉ số, không tạo list con."""
    if index >= len(txs):
        return 0

    tx = txs[index]
    if tx["type"] == "NAP":
        current = tx["amount"]
    else:
        current = -tx["amount"]

    return current + net_rec(txs, index + 1)


def net_loop(txs):
    """Tính số dư bằng vòng lặp."""
    total = 0
    for tx in txs:
        if tx["type"] == "NAP":
            total += tx["amount"]
        else:
            total -= tx["amount"]
    return total


def largest_spend(txs, index=0, best=None):
    """Tìm khoản chi lớn nhất bằng đệ quy; bằng nhau giữ khoản trước."""
    if index >= len(txs):
        return best

    tx = txs[index]
    if tx["type"] == "CHI":
        if best is None or tx["amount"] > best["amount"]:
            best = tx

    return largest_spend(txs, index + 1, best)


def add_tx(txs, tx_type, amount):
    """
    Thêm giao dịch nạp hoặc chi.
    Trả về (True, thông báo) nếu thành công.
    Trả về (False, thông báo lỗi) nếu loại giao dịch hoặc số tiền sai,
    hoặc số dư không đủ để chi.
    Không gọi input() hoặc print().
    """
    if not isinstance(tx_type, str):
        return False, "Lỗi: Loại giao dịch không hợp lệ."
    tx_type = tx_type.strip().upper()

    if tx_type not in ("NAP", "CHI"):
        return False, "Lỗi: Loại giao dịch phải là NAP hoặc CHI."

    try:
        amount = int(amount)
    except (TypeError, ValueError):
        return False, "Lỗi: Số tiền phải là số nguyên dương."

    if amount <= 0:
        return False, "Lỗi: Số tiền phải là số nguyên dương."

    current_balance = net_loop(txs)
    if tx_type == "CHI" and amount > current_balance:
        return False, "Lỗi: Số dư không đủ: còn " + format_money(current_balance)

    next_number = len(txs) + 1
    tx_id = "ZP" + str(next_number).zfill(3)
    txs.append({
        "id": tx_id,
        "type": tx_type,
        "amount": amount
    })

    return True, "Đã ghi " + tx_id + ". Số dư: " + format_money(net_loop(txs))


def format_money(amount):
    return format(int(amount), ",").replace(",", ".") + "đ"


def recursion_fails(n):
    """Trả về True nếu net_rec gặp RecursionError với n giao dịch."""
    txs = make_big_txs(n)
    try:
        net_rec(txs)
        return False
    except RecursionError:
        return True


def benchmark():
    """Đo thời gian chạy bằng timeit cho 200, 400 và 800 giao dịch."""
    import timeit

    results = []
    for n in (200, 400, 800):
        txs = make_big_txs(n)
        number = 100

        try:
            recursive_time = timeit.timeit(lambda: net_rec(txs), number=number)
            recursive_ms = recursive_time * 1000 / number
        except RecursionError:
            recursive_ms = None

        loop_time = timeit.timeit(lambda: net_loop(txs), number=number)
        loop_ms = loop_time * 1000 / number
        results.append((n, recursive_ms, loop_ms))

    return results
