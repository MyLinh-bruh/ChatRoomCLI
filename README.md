ĐỒ ÁN MÔN LẬP TRÌNH MẠNG: ỨNG DỤNG CHAT ROOM ĐA NGƯỜI DÙNG (CLI)
1. GIỚI THIỆU CHUNG
Đây là ứng dụng phòng chat trực tuyến (Chat Room) hoạt động theo mô hình Client-Server. Ứng dụng được viết bằng ngôn ngữ Python, sử dụng giao thức TCP/IP thông qua thư viện Socket và kỹ thuật lập trình đa luồng (Multi-threading) để xử lý nhiều kết nối đồng thời. Giao diện chương trình hoạt động trên màn hình dòng lệnh (Command Line Interface - CLI).

2. THÔNG TIN ĐỒ ÁN

Trường: Đại học Sư Phạm - Đại học Đà Nẵng.


Khoa: Toán - Tin.


Môn học: Lập trình mạng.

Giảng viên hướng dẫn: ThS. Nguyễn Hoàng Hải.

Danh sách thành viên thực hiện 

Nguyễn Phương Thảo (23CNTT1)

Nguyễn Lê Mỹ Linh (23CNTT3)

Lương Yến Nhân (23CNTT3)

Lê Trần Đức Quân (23CNTT1)

3. CÔNG NGHỆ SỬ DỤNG

Ngôn ngữ lập trình: Python 3.x.

Thư viện chính:


socket: Thiết lập kết nối mạng TCP/IP.


threading: Xử lý đa luồng (Client gửi/nhận song song, Server xử lý nhiều Client).

sys: Xử lý tham số dòng lệnh.

4. CẤU TRÚC THƯ MỤC
server.py: Mã nguồn máy chủ. Chịu trách nhiệm lắng nghe kết nối, quản lý danh sách người dùng, lưu trữ lịch sử chat tạm thời và phân phối tin nhắn (broadcast).

client.py: Mã nguồn máy khách. Chịu trách nhiệm kết nối đến Server, gửi tin nhắn của người dùng và hiển thị tin nhắn nhận được.

5. HƯỚNG DẪN CÀI ĐẶT VÀ SỬ DỤNG
Yêu cầu môi trường
Máy tính cần cài đặt sẵn Python 3.

Bước 1: Khởi động Server
Mở terminal (CMD hoặc PowerShell) và chạy lệnh:

Bash

python server.py
Server sẽ mặc định lắng nghe tại địa chỉ 0.0.0.0 (tất cả các card mạng) và cổng 5000.

Server sẽ hiển thị địa chỉ IP hiện tại của máy để Client kết nối.

Bước 2: Khởi động Client
Mở một terminal khác (trên cùng máy hoặc máy khác trong mạng LAN) và chạy lệnh:

Cách 1 (Mặc định kết nối localhost):

Bash

python client.py
Cách 2 (Kết nối đến IP cụ thể của Server): Nếu Server chạy trên máy khác, bạn cần nhập IP của máy Server (ví dụ: 192.168.1.10)

Bash

python client.py 192.168.1.10
Cách 3 (Kết nối IP và Port tùy chỉnh):

Bash

python client.py 192.168.1.10 5000
Sau khi kết nối, nhập Nickname để tham gia phòng chat.

6. DANH SÁCH LỆNH HỖ TRỢ
Dành cho Người dùng (Client)
Các lệnh được nhập trực tiếp vào khung chat:

/join: Kết nối lại vào phòng chat (nếu đã rời hoặc bị ngắt kết nối).

/quit: Rời khỏi phòng chat (ngắt kết nối với Server).

/online: Xem danh sách những người dùng đang online trong phòng.

/help: Xem hướng dẫn sử dụng các lệnh.

Dành cho Quản trị viên (Server Admin)
Các lệnh được nhập tại cửa sổ terminal đang chạy file server.py:

/kick <nickname>: Buộc ngắt kết nối một người dùng cụ thể ra khỏi phòng chat.

/online: Xem danh sách người dùng đang kết nối tới Server.

/clear: Xóa sạch màn hình hiển thị log của Server.

/help: Xem danh sách lệnh của Admin.

7. TÍNH NĂNG NỔI BẬT
Đa người dùng: Hỗ trợ nhiều Client kết nối và chat cùng lúc thông qua cơ chế Threading.

Lịch sử chat: Server lưu lại 50 tin nhắn gần nhất và tự động gửi cho Client vừa mới tham gia để nắm bắt nội dung.

An toàn luồng (Thread Safety): Sử dụng threading.Lock() để đồng bộ hóa việc in ấn log và truy cập danh sách người dùng, tránh lỗi xung đột dữ liệu.

Quản trị: Server có quyền kiểm soát (kick) các kết nối không mong muốn.

Broadcast thông minh: Tin nhắn được gửi cho tất cả mọi người ngoại trừ người gửi (để tránh lặp tin).

8. LƯU Ý
Để kết nối giữa các máy tính khác nhau, các máy phải cùng nằm trong một mạng LAN (cùng bắt một WiFi hoặc nối dây mạng).

Nếu không kết nối được từ máy khác, hãy kiểm tra Tường lửa (Firewall) trên máy chạy Server và đảm bảo cổng 5000 được mở.