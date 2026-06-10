#  phân tích lỗi
# Lỗi IndexError: tuple index out of range ở dòng r = p[2]
# Levi chạy được: Vì tuple có đủ 3 phần tử .
# SofM bị sập: Vì tuple chỉ có 2 phần tử . Việc gọi p[2] khiến chương trình báo lỗi vượt quá chỉ mục.
# 2. ValueError
# Lỗi xảy ra tại dòng ép kiểu int(r). Hệ thống không thể chuyển đổi chuỗi chữ "N/A" thành một số nguyên.
#  3.Tác dụng: Giúp theo dõi luồng chạy từng dòng dữ liệu theo thời gian thực
# Khi chương trình sập, bản ghi in ra cuối cùng chính là nguyên nhân gây lỗi
#  4. Đổi thành các tên có nghĩa: player_records, record, name, matches, mmr, bonus.

# 1. Dữ liệu đầu vào từ API (Giữ nguyên để kiểm thử dữ liệu bẩn)
player_records = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Thiếu trường MMR
    ("Optimus", 100, "N/A"),  # Lỗi dữ liệu: Điểm MMR là chữ "N/A"
    ("Kiaya", 110, 2600)      # Tuyển thủ phía sau (vẫn phải được xử lý)
]

# 2. Hàm chuyên biệt để tính toán tiền thưởng
def calculate_bonus(matches, mmr):
    """Tính toán và trả về số điểm RP thưởng cuối mùa"""
    return (matches * 10) + (int(mmr) * 0.5)

# 3. Hàm duyệt danh sách và xử lý ngoại lệ 
def process_player_bonuses(records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        try:
            name = record[0]
            matches = record[1]
            mmr = record[2] 
            
            # Gọi hàm tính thưởng
            bonus = calculate_bonus(matches, mmr) 
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            player_name = record[0] if len(record) > 0 else "Ẩn danh"
            print(f"{player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue  

process_player_bonuses(player_records)