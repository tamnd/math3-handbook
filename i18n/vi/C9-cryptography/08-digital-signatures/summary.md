---
title: "Tóm tắt"
source: content/C9-cryptography/08-digital-signatures/summary.md
source_hash: "7e4f93db"
translator: agent
reviewed_by: ""
---

- Một lược đồ chữ ký là một bộ ba $(\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$ (@def:dsig-scheme). Lược đồ là không thể giả mạo dưới thông điệp được chọn nếu không có kẻ tấn công hiệu quả nào, sau khi thấy các chữ ký trên những thông điệp do mình chọn, tạo được một chữ ký hợp lệ trên một thông điệp mới (@def:dsig-unforgeable).
- Chữ ký RSA sách giáo khoa có thể bị giả mạo (@prop:dsig-textbook-rsa). Việc băm bằng một hàm kháng va chạm mở rộng một lược đồ cho các thông điệp ngắn thành một lược đồ cho mọi thông điệp (@thm:dsig-hash-and-sign).
- Lược đồ của Lamport ký một thông điệp bằng các giá trị của một hàm một chiều (@thm:dsig-lamport). Các dây Winternitz với một tổng kiểm tra ký nhiều bit bằng mỗi giá trị (@prop:dsig-winternitz), và một cây Merkle của các khóa dùng một lần ký được $2^h$ thông điệp (@thm:dsig-merkle-many).
- Phép băm toàn miền $H(m)^d \bmod N$ là không thể giả mạo trong mô hình tiên tri ngẫu nhiên nếu bài toán RSA là khó, với phần mất mát $q_H + q_S + 1$ (@thm:dsig-fdh). Lược đồ PSS có một chứng minh chặt.
- Trong giao thức của Schnorr, hai câu trả lời cho cùng một cam kết cho ra khóa, và có thể tạo ra một bản ghi mà không cần khóa (@def:dsig-identification, @eq:dsig-extract).
- Chữ ký Schnorr thay bên kiểm tra bằng một giá trị băm của cam kết và thông điệp (@def:dsig-schnorr). Hai lần chạy tách nhau tại một truy vấn băm cho ra khóa (@lem:dsig-forking), nên một kẻ giả mạo cho ra một lôgarit rời rạc (@thm:dsig-schnorr).
- Các lược đồ DSA và ECDSA là họ hàng của chữ ký Schnorr, và một số dùng một lần bị lặp lại cho ra khóa. Một số dùng một lần được tính từ khóa và thông điệp bằng một hàm giả ngẫu nhiên tốt ngang với một số dùng một lần ngẫu nhiên (@prop:dsig-deterministic). Lược đồ EdDSA là một chữ ký Schnorr trên một đường cong Edwards (@alg:dsig-eddsa).
- Một chữ ký BLS $H(m)^x$ là một phần tử của nhóm, được kiểm tra bằng một cặp ghép, và chữ ký này là không thể giả mạo nếu bài toán Diffie-Hellman tính toán là khó (@thm:dsig-bls). Tích của nhiều chữ ký được kiểm tra cùng một lúc (@prop:dsig-aggregate); một khóa gian lận phá phép kiểm tra trên một thông điệp chung, trừ khi các khóa được gắn với chủ sở hữu của chúng.
- Một chứng chỉ là một chữ ký của một cơ quan chứng thực trên một tên và một khóa (@def:dsig-certificate). Một cuộc trao đổi được ký mà không ký tên của bên đối tác cho phép một kẻ tấn công chiếm chỗ của một bên (@prop:dsig-identity-attack). Một cuộc trao đổi với các số mũ mới có bí mật chuyển tiếp (@def:dsig-forward-secrecy).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$ | một lược đồ chữ ký, với các thuật toán sinh khóa, ký và kiểm tra | @sec:dsig-opening |
| $pk$, $sk$ | khóa công khai và khóa bí mật | @sec:dsig-opening |
| $\sigma$ | một chữ ký | @sec:dsig-opening |
| $\mathsf{Forge}$ | trò chơi giả mạo dưới thông điệp được chọn | @sec:dsig-opening |
| $w$ | cơ số của các dây Winternitz | @sec:dsig-one-time |
| $q_H$, $q_S$ | số truy vấn băm và số truy vấn ký của một kẻ tấn công | @sec:dsig-fdh |
| $g^x$ | khóa công khai $y = g^x$ của giao thức Schnorr, với khóa bí mật $x$ | @sec:dsig-schnorr |
| $(R, s)$ | một cam kết $R = g^k$ và một câu trả lời $s = k + ex$ | @sec:dsig-schnorr |
| $\hat e$ | một cặp ghép đối xứng $\mathbb{G} \times \mathbb{G} \to \mathbb{G}_T$ | @sec:dsig-bls |
| $\mathit{cert}_A$ | chứng chỉ của bên $A$ | @sec:dsig-certificates |
