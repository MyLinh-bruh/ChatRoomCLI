
import socket
import threading
import sys

HOST = '0.0.0.0'
PORT = 5000

clients = {}                    # {socket: nickname}
clients_lock = threading.Lock()

chat_history = []               # lưu lịch sử chat
history_lock = threading.Lock()

print_lock = threading.Lock()   # để tránh lỗi in đè khi nhiều thread


# In an toàn (không làm hỏng dòng nhập lệnh admin)
def safe_print(*args, **kwargs):
    with print_lock:
        print(*args, **kwargs)


# In danh sách client online
def print_clients():
    with clients_lock:
        safe_print("\n" + "=" * 40)
        safe_print("DANH SÁCH NGƯỜI DÙNG ONLINE")
        safe_print("=" * 40)
        
        if not clients:
            safe_print("   (Không có ai online)")
        else:
            for i, name in enumerate(clients.values(), 1):
                safe_print(f"   {i}. {name}")
        
        safe_print(f"   Tổng cộng: {len(clients)} người")
        safe_print("=" * 40 + "\n")


# Gửi tin nhắn đến tất cả client
def broadcast(message: str, exclude=None, save=True):
    data = message.encode('utf-8')

    if save:
        with history_lock:
            chat_history.append(message.strip())
            if len(chat_history) > 200:        # giới hạn lịch sử
                chat_history.pop(0)

    dead_clients = []

    with clients_lock:
        for sock in clients:
            if sock is exclude:
                continue
            try:
                sock.sendall(data)
            except:
                dead_clients.append(sock)

    # Xóa các client chết
    for sock in dead_clients:
        remove_client(sock)



# Gửi lịch sử chat cho client mới
def send_history(conn: socket.socket):
    with history_lock:
        for line in chat_history[-50:]:  # chỉ gửi 50 tin gần nhất
            try:
                conn.sendall((line + "\n").encode('utf-8'))
            except:
                break



# Xóa client 
def remove_client(sock: socket.socket):
    with clients_lock:
        nickname = clients.pop(sock, None)

    if nickname:
        safe_print(f"[Server] {nickname} đã ngắt kết nối.")
        broadcast(f"[Server] {nickname} đã rời khỏi phòng chat.\n", save=False)
        print_clients()

    try:
        sock.close()
    except:
        pass



# Kick client 
def kick_client(nickname: str):
    target_sock = None
    with clients_lock:
        for sock, name in clients.items():
            if name.lower() == nickname.lower():
                target_sock = sock
                break

    if not target_sock:
        safe_print(f"[Server] Không tìm thấy người dùng: {nickname}")
        return

    safe_print(f"[Server] Đã kick {nickname} khỏi phòng chat.")
    try:
        target_sock.sendall("[Server] Bạn đã bị kick khỏi phòng chat!\n".encode('utf-8'))
    except:
        pass

    broadcast(f"[Server] {nickname} đã bị kick khỏi phòng chat.\n", exclude=target_sock, save=False)
    remove_client(target_sock)



# Luồng xử lý một client
def handle_client(conn: socket.socket, addr):
    nickname = None
    try:
        conn.sendall("NICK\n".encode('utf-8'))
        raw_nick = conn.recv(1024).decode('utf-8').strip()

        if not raw_nick or len(raw_nick) > 30:
            nickname = f"User{addr[1]}"
        else:
            nickname = raw_nick

        # xử lý trùng tên
        with clients_lock:
            original = nickname
            i = 1
            while nickname in clients.values():
                nickname = f"{original}_{i}"
                i += 1
            clients[conn] = nickname

        safe_print(f"[Server] {nickname} đã kết nối từ {addr[0]}:{addr[1]}")
        print_clients()

        conn.sendall(f"\nChào mừng {nickname} đến với phòng chat!\n".encode('utf-8'))
        conn.sendall("Gõ /help để xem lệnh hỗ trợ.\n\n".encode('utf-8'))
        send_history(conn)
        broadcast(f"[Server] {nickname} đã vào phòng chat!\n", save=False)

        while True:
            data = conn.recv(4096)
            if not data:
                break

            msg = data.decode('utf-8').strip()
            if not msg:
                continue

            if msg.lower() == "/quit":
                break
            if msg == "/help":
                help_text = (
                    "\nLệnh hỗ trợ:\n"
                    "/help     - Hiển thị tin này\n"
                    "/online   - Xem danh sách người online\n"
                    "/quit     - Thoát\n\n"
                )
                conn.sendall(help_text.encode('utf-8'))
                continue
            if msg == "/online":
                with clients_lock:
                    user_list = ", ".join(clients.values()) if clients else "Không có ai"
                conn.sendall(f"[Server] Online ({len(clients)}): {user_list}\n".encode('utf-8'))
                continue

            full_msg = f"{nickname}: {msg}\n"
            safe_print(full_msg.strip())
            broadcast(full_msg, exclude=conn)

    except Exception as e:
        # Lỗi bình thường khi client bị kick hoặc tắt cưỡng bức
        if "10053" in str(e) or "10054" in str(e):
            pass
        else:
            safe_print(f"[Lỗi client {addr}]: {e}")
    finally:
        remove_client(conn)




# Luồng nhập lệnh admin 
def admin_thread():
    safe_print("[Admin] Nhập lệnh: /kick <tên> để kick người dùng")
    while True:
        try:
            cmd = input().strip()
            if cmd.startswith("/kick "):
                name = cmd[6:].strip()
                if name:
                    kick_client(name)
                else:
                    safe_print("[Admin] Cách dùng: /kick <nickname>")
            elif cmd == "/online":
                print_clients()
            elif cmd == "/clear":
                print("\033[H\033[J", end="")  # clear màn hình (terminal)
                safe_print("[Server] Đã xóa màn hình.")
            elif cmd == "/help":
                safe_print("Lệnh admin:\n /kick <tên>  /online  /clear  /help")
            elif cmd == "":
                continue
            else:
                safe_print("[Admin] Lệnh không hợp lệ.")
        except (EOFError, KeyboardInterrupt):
            break
        except Exception as e:
            safe_print(f"[Lỗi admin] {e}")



# Main
def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(50)

    ip = socket.gethostbyname(socket.gethostname())
    safe_print(f"\n[Server] ĐANG CHẠY TẠI: {ip}:{PORT}")
    safe_print(f"[Server] Lắng nghe trên {HOST}:{PORT}")
    safe_print("[Server] Nhấn Ctrl+C để tắt server.\n")

    # Khởi động luồng admin
    threading.Thread(target=admin_thread, daemon=True).start()

    try:
        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            thread.start()
    except KeyboardInterrupt:
        safe_print("\n[Server] Đang tắt server...")
    finally:
        server.close()
        safe_print("[Server] Đã dừng hoàn toàn.")


if __name__ == "__main__":
    main()