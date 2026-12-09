"""
Tự động tìm kiếm ngẫu nhiên trên Microsoft Edge (Bing).

Cách hoạt động (thao tác bàn phím trên chính cửa sổ Edge của bạn):
    Ctrl+L (chọn cả thanh địa chỉ, chữ cũ sẽ bị thay thế) -> dán từ khóa mới -> Enter
    -> chờ vài giây -> lặp lại với từ khóa khác.

Cài đặt (1 lần):   pip install pyautogui pyperclip
Chạy:              python auto_search.py
Dừng khẩn cấp:     đưa chuột vào 1 góc bất kỳ của màn hình
"""

import random
import sys
import time

import pyautogui
import pyperclip

# ===================== CẤU HÌNH =====================
SO_LAN_TIM = 30    # số lần tìm kiếm (xem mức tối đa mỗi ngày trong trang Rewards của bạn)
CHO_MIN = 8        # chờ tối thiểu giữa 2 lần tìm (giây) - để trang kịp tải
CHO_MAX = 15       # chờ tối đa giữa 2 lần tìm (giây)
DEM_NGUOC = 5      # số giây để bạn bấm vào cửa sổ Edge trước khi bắt đầu

TU_KHOA = [
    "thời tiết hôm nay", "giá vàng hôm nay", "tỷ giá USD hôm nay",
    "cách nấu phở bò", "công thức làm bánh flan", "lịch thi đấu bóng đá hôm nay",
    "phim chiếu rạp mới nhất", "nhạc trẻ hay nhất", "du lịch Đà Lạt tự túc",
    "du lịch Phú Quốc nên đi tháng mấy", "cách học tiếng Anh hiệu quả",
    "học lập trình Python cho người mới", "laptop văn phòng giá rẻ",
    "điện thoại tốt nhất tầm giá 7 triệu", "cách tiết kiệm điện trong nhà",
    "tin tức công nghệ mới nhất", "bài tập thể dục tại nhà", "cách trồng rau trong chậu",
    "cách nuôi mèo con", "lịch sử Việt Nam thời Trần", "kỳ quan thế giới mới",
    "cách chụp ảnh đẹp bằng điện thoại", "sách hay nên đọc", "mẹo vặt cuộc sống",
    "cách làm trà sữa tại nhà", "món ăn ngon dễ làm", "cách pha cà phê muối",
    "kiến thức về vũ trụ", "trí tuệ nhân tạo là gì", "cách viết CV xin việc",
    "cách giảm cân an toàn", "cách ngủ ngon hơn", "đồ uống tốt cho sức khỏe",
    "phim hoạt hình hay", "game offline cho điện thoại", "cách sửa máy tính chạy chậm",
    "cách tăng tốc wifi", "mẹo dùng Excel", "học đàn guitar cho người mới",
    "cách vẽ tranh phong cảnh", "kinh nghiệm đi biển", "núi cao nhất thế giới",
    "sông dài nhất Việt Nam", "thủ đô các nước châu Âu", "cách làm bánh mì Việt Nam",
    "lợi ích của việc đọc sách", "cách quản lý thời gian", "cách học nhanh nhớ lâu",
    "mua sắm online an toàn", "cách chăm sóc cây cảnh", "xe máy điện giá bao nhiêu",
    "bí quyết nấu cơm ngon", "chuyện lạ thế giới", "động vật quý hiếm",
    "cách làm sinh tố trái cây", "cách nấu bún bò Huế", "mẹo dọn nhà nhanh",
    "nhạc không lời thư giãn", "cách bảo quản thực phẩm trong tủ lạnh",
]
# ====================================================

PHIM = "command" if sys.platform == "darwin" else "ctrl"   # Mac dùng Cmd thay cho Ctrl
pyautogui.FAILSAFE = True    # chuột chạm góc màn hình -> dừng ngay
pyautogui.PAUSE = 0.2


def tim_kiem(tu_khoa):
    pyperclip.copy(tu_khoa)
    pyautogui.hotkey(PHIM, "l")   # chọn cả thanh địa chỉ -> từ khóa cũ bị thay thế khi dán
    time.sleep(0.3)
    pyautogui.hotkey(PHIM, "v")   # dán (không gõ) nên Unikey/Telex không làm sai chữ
    time.sleep(0.3)
    pyautogui.press("enter")


def main():
    n = min(SO_LAN_TIM, len(TU_KHOA))
    danh_sach = random.sample(TU_KHOA, n)   # chọn ngẫu nhiên, không trùng nhau
    clipboard_cu = pyperclip.paste()        # lưu clipboard hiện tại để trả lại khi xong

    print(f"Sẽ tìm kiếm {n} lần. Hãy bấm vào cửa sổ Edge (đã đăng nhập Microsoft)!")
    for giay in range(DEM_NGUOC, 0, -1):
        print(f"  bắt đầu sau {giay}...")
        time.sleep(1)

    try:
        for i, tu_khoa in enumerate(danh_sach, start=1):
            print(f"[{i}/{n}] {tu_khoa}")
            tim_kiem(tu_khoa)
            if i < n:
                time.sleep(random.uniform(CHO_MIN, CHO_MAX))
        print("Xong!")
    except pyautogui.FailSafeException:
        print("Đã dừng vì chuột chạm góc màn hình.")
    except KeyboardInterrupt:
        print("Đã dừng.")
    finally:
        pyperclip.copy(clipboard_cu)


if __name__ == "__main__":
    main()
