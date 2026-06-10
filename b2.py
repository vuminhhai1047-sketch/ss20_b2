# Dữ liệu từ API gồm:
# (Tên tuyển thủ, Số trận đã chơi, Điểm MMR)
# Một số bản ghi cố tình chứa lỗi để kiểm tra chương trình
# Hiển thị bản ghi hiện tại để biết chương trình
# đang xử lý tuyển thủ nào nếu xảy ra lỗi
# Lấy thông tin từ tuple
# record[0] -> tên tuyển thủ
# record[1] -> số trận đã chơi
# record[2] -> điểm MMR
# # Xảy ra khi tuple không đủ 3 phần tử
# # Ví dụ: ("SofM", 150)
# Xảy ra khi MMR không thể chuyển sang số nguyên
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),           # Thiếu MMR
    ("Optimus", 100, "N/A")  # MMR không hợp lệ
]

def process_players(player_records):

    # In tiêu đề bảng thưởng
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    # Duyệt từng hồ sơ tuyển thủ trong danh sách
    for record in player_records:

        # Hỗ trợ Debug:
        print("Đang xử lý:", record)

        try:

            name = record[0]
            matches = record[1]
            mmr = record[2]

            # Tính tiền thưởng RP
            bonus = (matches * 10) + (int(mmr) * 0.5)

            # Hiển thị kết quả thưởng
            print(f"Tuyển thủ {name} nhận được {bonus} RP")

        except IndexError:
            name = record[0]
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        # Ví dụ: int("N/A")
        except ValueError:
            name = record[0]
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


# Gọi hàm xử lý danh sách tuyển thủ
process_players(player_records)