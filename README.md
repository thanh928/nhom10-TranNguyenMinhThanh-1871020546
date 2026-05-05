# nhom10-TranNguyenMinhThanh-1871020546
DES Encryption Algorithm (Python)
Giới thiệu

Dự án này cài đặt thuật toán mã hóa DES (Data Encryption Standard) bằng Python.
Chương trình mô phỏng cấu trúc Feistel với 16 vòng để mã hóa và giải mã dữ liệu.

Nguyên lý hoạt động

DES là thuật toán mã hóa đối xứng, hoạt động trên khối 64 bit và sử dụng khóa 56 bit.

Công thức mỗi vòng:

L = R
R = L ⊕ f(R, K)
L, R: 2 nửa của dữ liệu
K: khóa con
f: hàm xử lý

Sau 16 vòng sẽ tạo ra bản mã.

Cấu trúc chương trình
permute() – hoán vị bit
xor() – phép XOR
left_shift() – dịch vòng trái
f_function() – hàm xử lý chính
generate_keys() – sinh 16 khóa con
feistel() – xử lý 16 vòng
des_encrypt() – mã hóa
des_decrypt() – giải mã
Cách chạy
python des.py
Kết quả
Nhập plaintext: ABCDEFGH
Nhập key: DES_KEY1

Chương trình sẽ:

In quá trình 16 vòng
Xuất cipher dạng nhị phân và hex
Giải mã lại dữ liệu ban đầu
Ghi chú
Đây là phiên bản mô phỏng, S-Box đã được đơn giản hóa
Mục đích chính: học thuật toán DES
Không dùng cho bảo mật thực tế
Hướng phát triển
Cài đặt DES chuẩn đầy đủ
So sánh với AES
Tối ưu hiệu năng
