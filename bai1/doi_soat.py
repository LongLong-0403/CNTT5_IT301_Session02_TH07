"""Nghiệp vụ đối soát giao dịch cuối ngày."""
import timeit

SAMPLE_SYSTEM = [["VP1001", 150000], ["VP1002", 2300000], ["VP1003", 89000], ["VP1005", 560000], ["VP1006", 1200000]]
SAMPLE_BANK = [["VP1006", 1200000], ["VP1001", 150000], ["VP1003", 98000], ["VP1004", 45000], ["VP1002", 2300000]]


def make_books():
    """Có sẵn. Trả về bản sao hai sổ."""
    return [tx[:] for tx in SAMPLE_SYSTEM], [tx[:] for tx in SAMPLE_BANK]


def make_big_books(n):
    """Có sẵn. Tạo hai sổ giả lập."""
    system = [[f"VP{(k * 7919) % (n + 17):07d}", 10000 + k] for k in range(n)]
    bank = [[code, amount + (1 if k % 97 == 0 else 0)] for k, (code, amount) in enumerate(system) if k % 50]
    bank.reverse()
    return system, bank


def money(amount):
    """Có sẵn. Định dạng số tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_tx(book, code_text, amount_text):
    code = code_text.strip().upper()
    if not (
        code.startswith("VP")
        and len(code) >= 6
        and all("0" <= digit <= "9" for digit in code[2:])
    ):
        raise ValueError("Mã giao dịch phải gồm VP và 4 chữ số trở lên")

    if any(tx[0] == code for tx in book):
        raise ValueError(f"Mã {code} đã có trong sổ")

    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương") from None

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    tx = [code, amount]
    book.append(tx)
    return tx


def summary(book):
    return len(book), sum(tx[1] for tx in book)


def reconcile_v1(system, bank):
    only_system, only_bank, mismatches = [], [], []

    # Tìm tuần tự trong sổ còn lại.
    for code, amount in system:
        for bank_code, bank_amount in bank:
            if code == bank_code:
                if amount != bank_amount:
                    mismatches.append((code, amount, bank_amount))
                break
        else:
            only_system.append(code)

    for code, _ in bank:
        for system_code, _ in system:
            if code == system_code:
                break
        else:
            only_bank.append(code)

    return sorted(only_system), sorted(only_bank), sorted(mismatches)


def reconcile_v2(system, bank):
    # Sắp xếp bản sao để giữ nguyên hai sổ.
    system_sorted = sorted(system, key=lambda tx: tx[0])
    bank_sorted = sorted(bank, key=lambda tx: tx[0])
    only_system, only_bank, mismatches = [], [], []
    i, j = 0, 0

    while i < len(system_sorted) and j < len(bank_sorted):
        code, amount = system_sorted[i]
        bank_code, bank_amount = bank_sorted[j]

        if code < bank_code:
            only_system.append(code)
            i += 1
        elif code > bank_code:
            only_bank.append(bank_code)
            j += 1
        else:
            if amount != bank_amount:
                mismatches.append((code, amount, bank_amount))
            i += 1
            j += 1

    only_system.extend(tx[0] for tx in system_sorted[i:])
    only_bank.extend(tx[0] for tx in bank_sorted[j:])

    return only_system, only_bank, mismatches


def benchmark(sizes, number=1):
    rows = []
    for n in sizes:
        system, bank = make_big_books(n)
        ms_v1 = timeit.timeit(
            lambda: reconcile_v1(system, bank), number=number
        ) * 1000 / number
        ms_v2 = timeit.timeit(
            lambda: reconcile_v2(system, bank), number=number
        ) * 1000 / number
        rows.append((n, ms_v1, ms_v2))
    return rows