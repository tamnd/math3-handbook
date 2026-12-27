---
title: "Chữ ký số"
source: content/C9-cryptography/08-digital-signatures/index.md
source_hash: "a0114a6d"
translator: agent
reviewed_by: ""
---

Một ngân hàng nhận được một văn bản: “Chuyển 500 vào tài khoản 42.” Văn bản này đến qua một mạng mở, và bất kỳ ai cũng có thể đã gửi văn bản này. Làm thế nào ngân hàng kiểm tra được ai đã viết văn bản, khi ngân hàng và người viết không có chung bí mật nào? Một mã xác thực thông điệp của Chương 4 cần một khóa chung. Một chữ ký chỉ cần một khóa công khai, mà mọi người đều có thể đọc. Phần bí mật ở lại với người ký. Nhưng người ký phải dùng phần bí mật này một cách cẩn thận. @fig:dsig-line cho thấy hai chữ ký của một người ký bất cẩn, người đã dùng cùng một số ngẫu nhiên hai lần. Hai điểm nằm trên một đường thẳng, và hệ số góc của đường thẳng này là khóa bí mật.

::: figure fig:dsig-line {fig=c9-dsig-line width=0.8}
Hai câu trả lời Schnorr của một người ký với cùng một cam kết, xem như hai điểm $(e, s)$ của mặt phẳng $\mathbb{F}_{1019}^2$. Cả hai điểm nằm trên đường thẳng $s = 77 + 123 e$, được vẽ theo môđun $1019$. Hai điểm xác định đường thẳng, và hệ số góc của đường thẳng là khóa bí mật $x = 123$.
:::

Chương này định nghĩa những gì một chữ ký phải chống lại, và dựng các lược đồ chống lại được những tấn công đó. Các lược đồ đầu tiên chỉ cần một hàm một chiều, và các lược đồ này cho thấy chữ ký tồn tại nếu hàm một chiều tồn tại. Tiếp theo là các lược đồ đang được dùng: RSA với một hàm băm đầy đủ, các chữ ký Schnorr và các họ hàng của chúng là DSA, ECDSA và EdDSA, và các chữ ký ngắn từ cặp ghép. Chứng minh của các lược đồ này dùng mô hình tiên tri ngẫu nhiên, và chứng minh cho chữ ký Schnorr cần một công cụ mới, là bổ đề rẽ nhánh. Mục cuối cùng trở lại với người đứng giữa của Chương 6 và chặn người này bằng các khóa đã được ký.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu tính không thể giả mạo dưới thông điệp được chọn, và phân biệt một chữ ký với một mã xác thực thông điệp;
- giả mạo chữ ký RSA sách giáo khoa, và chứng minh rằng băm trước cho phép một lược đồ ký các thông điệp dài;
- ký bằng lược đồ của Lamport và bằng các dây Winternitz, và chứng minh rằng lược đồ thứ nhất an toàn khi hàm là hàm một chiều;
- chặn trên xác suất giả mạo của phép băm toàn miền bằng bài toán RSA, với phần mất mát theo số truy vấn băm;
- chạy lược đồ định danh của Schnorr, và tìm lại khóa từ hai câu trả lời cho cùng một cam kết;
- chứng minh bổ đề rẽ nhánh, và dùng bổ đề này để chứng minh rằng chữ ký Schnorr không thể giả mạo;
- giải thích vì sao một số dùng một lần bị lặp lại phá DSA và ECDSA, và EdDSA lấy số dùng một lần từ thông điệp như thế nào;
- gộp các chữ ký BLS, và nói vì sao một khóa gian lận phá chữ ký gộp đơn giản;
- đọc một chuỗi chứng chỉ, và giải thích vì sao một phép trao đổi được ký với các khóa mới cho bí mật chuyển tiếp.

## Kiến thức cần có

Từ Chương 1 bạn cần các trò chơi và lợi thế (@def:secd-game, @def:secd-advantage), các hàm không đáng kể (@def:secd-negligible) và các phép quy dẫn (@def:secd-reduction). Từ Chương 4 bạn cần các mã xác thực thông điệp (@def:hmsg-mac), tính kháng va chạm (@def:hmsg-collision-resistant), các cây Merkle (@def:hmsg-merkle-tree, @thm:hmsg-merkle-tree) và mô hình tiên tri ngẫu nhiên (@def:hmsg-random-oracle). Từ Chương 5 bạn cần bài toán RSA (@def:rsac-rsa-problem) và khóa mẫu $N = 1032247$, $e = 3$, $d = 171703$. Từ Chương 6 bạn cần nhóm mẫu, là nhóm con cấp $q = 1019$ sinh bởi $g = 4$ trong $(\mathbb{Z}/2039)^\times$, và bài toán Diffie-Hellman tính toán (@def:dlgc-cdh). Mục 8.6 dùng ECDSA từ T4 (@def:eccr-ecdsa) và các đường cong Edwards (@def:eccp-edwards), và Mục 8.7 dùng cặp ghép của Chương 7 (@prop:eccp-modified-pairing). Từ A1 bạn cần bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz). Từ P1 bạn cần bất đẳng thức Jensen (@thm:jensen) và cận hợp (@thm:union-bound). Mục 8.1 và 8.2 cũng dùng cụm từ “hàm một chiều”, như trong Chương 2 (@def:owfn-one-way). Một hàm $f$ như vậy được tính bởi một thuật toán hiệu quả, và với $x$ phân phối đều, mọi kẻ tấn công hiệu quả nhận $f(x)$ chỉ tìm được một $x'$ nào đó với $f(x') = f(x)$ với xác suất không đáng kể.
