import socket
import threading
import sys

SERVER_HOST = '10.87.148.234'
SERVER_PORT = 5000

current_socket = None
receiver_thread = None
connected = False

# =======================
# HÀM NHẬN TIN
# =======================
def receive_loop(sock: socket.socket): 
    global connected
    try:
        while connected:
            data = sock.recv(4096)
            if not data:
                print("\n[📡 Server ngắt kết nối]")
                break
            print(data.decode('utf-8'), end='')
    except:
        pass
    finally:
        connected = False
        try:
            sock.close()
        except:
            pass
        print("📌 Bạn đã rời phòng. Gõ /join để vào lại.")

# =======================
# HÀM KẾT NỐI SERVER
# =======================
def connect_server():
    global current_socket, receiver_thread, connected

    if connected:
        print("Bạn đang ở trong phòng rồi.")
        return

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.connect((SERVER_HOST, SERVER_PORT))
    except Exception as e:
        print("❌ Không thể kết nối tới server:", e)
        return

    # chờ server yêu cầu nickname
    data = sock.recv(1024)
    if data.decode('utf-8').strip() == "NICK":
        nickname = input("Nhập nickname: ").strip()
        if nickname == "":
            nickname = "Guest"
        sock.sendall((nickname + "\n").encode('utf-8'))
    else:
        sock.sendall(("Guest\n").encode('utf-8'))

    # tạo thread nhận tin
    connected = True
    current_socket = sock
    receiver_thread = threading.Thread(target=receive_loop, args=(sock,), daemon=True)
    receiver_thread.start()

    print("✔ Bạn đã tham gia phòng chat.")

# =======================
# MAIN
# =======================
def main():
    global current_socket, connected

    # print("========= CHAT CLIENT =========")
    # print("Lệnh:")
    # print("  /join  – vào phòng chat")
    # print("  /quit  – rời phòng chat")
    # print("  /online – xem người đang online")
    # print("  /help  – hướng dẫn")
    # print("  Ctrl+C – thoát chương trình")
    # print("================================")

    # tự động join khi chạy
    connect_server()

    while True:
        try:
            msg = input()
        except KeyboardInterrupt:
            print("\nThoát chương trình...")
            break

        if msg.strip() == "":
            continue

        # ===== LỆNH HỖ TRỢ =====
        if msg == "/help":
            print("===== LỆNH HỖ TRỢ =====")
            print("/join    – vào phòng chat")
            print("/quit    – rời phòng chat nhưng không thoát chương trình")
            print("/online  – xem danh sách người dùng đang online")
            print("/help    – xem hướng dẫn")
            print("========================")
            continue

        # ===== /quit =====
        if msg == "/quit":
            if connected:
                try:
                    current_socket.sendall(b"/quit\n")
                except:
                    pass
                connected = False
                try:
                    current_socket.close()
                except:
                    pass
            else:
                print("Bạn chưa vào phòng.")
            continue

        # ===== /join =====
        if msg == "/join":
            connect_server()
            continue

        # ===== GỬI TIN =====
        if connected:
            try:
                current_socket.sendall((msg + "\n").encode('utf-8'))
            except:
                print("❌ Mất kết nối.")
                connected = False
        else:
            print("❌ Bạn chưa vào phòng. Gõ /join")

    # đóng client khi thoát
    try:
        if current_socket:
            current_socket.close()
    except:
        pass
    print("Đã thoát client.")


if __name__ == "__main__":
    if len(sys.argv) >= 2:
        SERVER_HOST = sys.argv[1]
    if len(sys.argv) >= 3:
        SERVER_PORT = int(sys.argv[2])
    main()




