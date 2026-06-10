# Dữ liệu đổ về từ API (Tên, Số trận, MMR)
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A"),
    ("Paleti", 110, 2100)     
]

def calculate_bonus(matches: int, mmr: int) -> float:
    return (matches * 10) + (int(mmr) * 0.5)


def process_end_of_season_bonus(records_list):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records_list:
        name = record[0]
        
        try:
            matches = record[1]
            mmr = record[2]    
            
            bonus = calculate_bonus(matches, mmr) 
            
            print(f"Tuyển thủ {name} nhận được {bonus:.1f} RP")
            
        except IndexError:
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
            
    print("--- HOÀN TẤT ---")

if __name__ == "__main__":
    process_end_of_season_bonus(player_records)