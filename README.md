# DO AN LAP TRINH MANG: CHAT ROOM DA NGUOI DUNG (CLI)

## 1. THONG TIN DO AN
* **Ten de tai:** Xay dung ung dung Chat Room da nguoi dung (Giao dien dong lenh - CLI)
* **Mon hoc:** Lap trinh mang
* **Giang vien huong dan:** ThS. Nguyen Hoang Hai
* **Truong:** Dai hoc Su Pham - Dai hoc Da Nang
* **Khoa:** Toan - Tin

### Thanh vien thuc hien (Nhom 12)
1. Nguyen Phuong Thao - 23CNTT1
2. Nguyen Le My Linh - 23CNTT3
3. Luong Yen Nhan - 23CNTT3
4. Le Tran Duc Quan - 23CNTT1

## 2. GIOI THIEU
Ung dung Chat Room su dung kien truc Client-Server, duoc viet bang ngon ngu Python. He thong su dung thu vien `socket` de truyen tai du lieu qua giao thuc TCP/IP va `threading` de xu ly da luong, cho phep nhieu nguoi dung ket noi va tro chuyen cung luc.

## 3. YEU CAU HE THONG
* Cai dat Python 3.x
* He dieu hanh: Windows, Linux hoac macOS
* Cac may tinh can ket noi trong cung mang LAN (hoac su dung Localhost de test tren 1 may)

## 4. CAU TRUC DU AN
* **server.py**: File chay Server. Quan ly ket noi, danh sach Client, luu lich su chat va phan phoi tin nhan.
* **client.py**: File chay Client. Ket noi den Server, gui va nhan tin nhan.

## 5. HUONG DAN CAI DAT VA CHAY CHUONG TRINH

### Buoc 1: Khoi dong Server
Mo Terminal (hoac CMD/PowerShell) va chay lenh:

python server.py

* Server se lang nghe tai tat ca cac dia chi IP cua may (`0.0.0.0`) tren cong `5000`.
* Man hinh se hien thi IP hien tai cua Server (vi du: `192.168.1.5`). Hay ghi nho IP nay de cung cap cho Client.

### Buoc 2: Khoi dong Client
Mo mot Terminal khac va chay lenh. Co 3 cach chay tuy thuoc vao nhu cau:

**Cach 1: Chay mac dinh (Neu Server da duoc set cung IP trong code hoac chay localhost)**
python client.py

**Cach 2: Ket noi den IP cu the cua Server (Khuyen dung)**
python client.py <IP_CUA_SERVER>
Vi du: python client.py 192.168.1.10

**Cach 3: Ket noi den IP va Port tuy chinh**
python client.py <IP_CUA_SERVER> <PORT>
Vi du: python client.py 192.168.1.10 5000

Sau khi ket noi thanh cong, nhap Nickname de bat dau chat.

## 6. DANH SACH LENH (COMMANDS)

### Lenh danh cho Nguoi dung (nhap trong cua so Client)
* **/join**: Ket noi lai phong chat (sau khi da /quit hoac bi ngat ket noi).
* **/quit**: Roi khoi phong chat (ngat ket noi voi Server).
* **/online**: Xem danh sach nhung nguoi dang online trong phong.
* **/help**: Xem danh sach cac lenh ho tro.

### Lenh danh cho Admin (nhap trong cua so Server)
* **/kick <nickname>**: Buoc ngat ket noi mot nguoi dung cu the (Vi du: /kick Tuan).
* **/online**: Xem danh sach