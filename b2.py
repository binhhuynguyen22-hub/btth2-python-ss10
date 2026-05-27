"""
INPUT: ĐỀ BÀI CHO CÁI GÌ
+ QUẢN LÍ DANH SÁCH PHÁT NHẠC
+ CHO PLAYLIST BAN ĐẦU LÀ DANH SÁCH
+ CHO NGƯỜI DÙNG NHẬP LỰA CHỌN: DÙNG WHILE
    +1. THÊM BÀI HÁT VÀO PLAYLIST
        - THÊM CUỐI DANH SÁCH
        - CHÈN VÀO VỊ TRÍ BẤT KÌ
    +2. XEM DANH SÁCH PHÁT
    +3. XÓA BÀI HÁT KHỎI DANH SÁCH
        - XÓA THEO TÊN
        - XÓA THEO VỊ TRÍ
    +4. SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH
        - SẮP XẾP THEO ALPHABET
        - LẤY 3 BÀI HÁT ĐẦU TIÊN
    +5. THOÁT CHƯƠNG TRÌNH

OUTPUT:
    THỰC HIỆN CÁC CHỨC NĂNG THEO ĐỀ BÀI
"""

playlist = []

choice = 0

while choice != "5":

    print("""
========== PLAYLIST MANAGEMENT ==========

1. Thêm bài hát vào playlist
2. Xem playlist
3. Xóa bài hát
4. Sắp xếp / Trích xuất
5. Thoát
""")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":

            print("""
1. Thêm vào cuối danh sách
2. Chèn vào vị trí bất kỳ
""")

            sub_choice = input("Nhập lựa chọn: ")

            if sub_choice == "1":

                song_name = input("Nhập tên bài hát: ")

                playlist.append(song_name)

                print("Thêm bài hát thành công")
                print("Số lượng bài hát hiện tại:", len(playlist))

            elif sub_choice == "2":

                song_name = input("Nhập tên bài hát: ")

                index = input("Nhập vị trí chèn: ")

                if not index.isdigit():
                    print("Vị trí không hợp lệ")

                else:
                    index = int(index)

                    if index < 0 or index > len(playlist):
                        print("Vị trí không hợp lệ")

                    else:
                        playlist.insert(index, song_name)

                        print("Chèn bài hát thành công")
                        print("Số lượng bài hát hiện tại:", len(playlist))

            else:
                print("Lựa chọn không hợp lệ")

        case "2":

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")

            else:
                print("\n===== PLAYLIST =====")

                for index, song in enumerate(playlist):
                    print(f"{index + 1}. {song}")

        case "3":

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")

            else:

                print("""
1. Xóa theo tên bài hát
2. Xóa theo vị trí
""")

                sub_choice = input("Nhập lựa chọn: ")

                if sub_choice == "1":

                    song_name = input("Nhập tên bài hát cần xóa: ")

                    if song_name in playlist:

                        playlist.remove(song_name)

                        print(f"Đã xóa bài hát {song_name} khỏi danh sách")

                    else:
                        print("Không tìm thấy bài hát trong danh sách phát.")

                elif sub_choice == "2":

                    index = input("Nhập vị trí cần xóa: ")

                    if not index.isdigit():
                        print("Vị trí không hợp lệ")

                    else:
                        index = int(index)

                        if index < 0 or index >= len(playlist):
                            print("Vị trí không hợp lệ")

                        else:
                            removed_song = playlist.pop(index)

                            print(f"Đã xóa bài hát {removed_song} khỏi danh sách")

                else:
                    print("Lựa chọn không hợp lệ")

        case "4":

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")

            else:

                print("""
1. Sắp xếp playlist theo alphabet
2. Nghe thử 3 bài hát đầu tiên
""")

                sub_choice = input("Nhập lựa chọn: ")

                if sub_choice == "1":

                    playlist.sort()

                    print("Đã sắp xếp playlist")

                    for index, song in enumerate(playlist):
                        print(f"{index + 1}. {song}")

                elif sub_choice == "2":

                    print("\n===== 3 BÀI HÁT ĐẦU TIÊN =====")

                    first_three = playlist[:3]

                    for index, song in enumerate(first_three):
                        print(f"{index + 1}. {song}")

                else:
                    print("Lựa chọn không hợp lệ")

        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")