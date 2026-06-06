raw_logs = []
processed_logs = []


def clean_logs(text):
    translation_table = str.maketrans("", "", "!@#$")

    return [
        log.strip()
        for log in text.translate(translation_table).split(";")
        if log.strip()
    ]


def load_logs():
    global raw_logs

    print("\n--- NẠP DỮ LIỆU LOG ---")

    text = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")

    raw_logs = clean_logs(text)

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_warning_logs():
    global processed_logs

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    processed_logs = [
        log
        for log in raw_logs
        if "ERROR" in log.upper()
        or "CRITICAL" in log.upper()
    ]

    print("\n--- LỌC CẢNH BÁO ---")

    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")

        for log in processed_logs:
            print("-", log)

    else:
        print("Không tìm thấy cảnh báo.")


def mask_ip_logs():
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return []

    if not processed_logs:
        print("Chưa có log cảnh báo để mã hóa.")
        return []

    masked_logs = []

    for log in processed_logs:

        words = []

        for word in log.split():

            parts = word.split(".")

            if len(parts) == 4:
                word = f"{parts[0]}.{parts[1]}.*.*"

            words.append(word)

        masked_logs.append(" ".join(words))

    return masked_logs


while True:

    choice = input("""
============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================
Chọn chức năng (1-4): """)

    match choice:

        case "1":
            load_logs()

        case "2":
            filter_warning_logs()

        case "3":

            masked_logs = mask_ip_logs()

            if masked_logs:

                print("\n--- MÃ HÓA IP ---")
                print("Báo cáo log an toàn:")

                for index, log in enumerate(masked_logs, start=1):
                    print(f"{index}. {log}")

        case "4":
            print("Đóng hệ thống.")
            break

        case _:
            print("Lựa chọn không hợp lệ.")