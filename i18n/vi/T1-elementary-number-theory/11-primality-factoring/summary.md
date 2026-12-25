---
title: Tóm tắt
source: content/T1-elementary-number-theory/11-primality-factoring/summary.md
source_hash: "e14aff44"
translator: agent
reviewed_by: ""
---

- Một tích modulo một số nguyên có $k$ chữ số tốn khoảng $k^2$ phép toán chữ số, và một lũy thừa khoảng $k^3$ (@prop:prt-power-cost). Phép chia thử cần khoảng $10^{k/2}$ phép chia, nên các phép thử dùng lũy thừa thay thế.
- Một hợp số $n$ với $a^{n-1} \equiv 1 \pmod n$ là một số giả nguyên tố cơ sở $a$ (@def:prt-pseudoprime). Một số Carmichael vượt qua với mọi phần tử khả nghịch (@def:prt-carmichael), và tiêu chuẩn Korselt nói rằng đó là các $n$ không có ước chính phương với $p - 1 \mid n - 1$ cho mỗi số nguyên tố $p \mid n$ (@thm:prt-korselt). Số nhỏ nhất là 561.
- Phép thử Solovay-Strassen kiểm tra $a^{(n-1)/2} \equiv \left(\frac{a}{n}\right)$, và với một hợp số $n$, nhiều nhất một nửa số phần tử khả nghịch nói dối (@prop:prt-solovay).
- Phép thử Miller-Rabin viết $n - 1 = 2^s d$ và kiểm tra dãy $a^d, a^{2d}, \dots$ để tìm một căn bậc hai của 1 khác $\pm 1$ (@def:prt-strong-pseudoprime, @alg:prt-miller-rabin). Một hợp số lẻ $n$ có nhiều nhất $(n - 1)/4$ cơ sở nói dối mạnh (@thm:prt-miller-rabin, được chứng minh ở đây đến một nửa trong @lem:prt-half). Mười hai cơ sở cố định quyết định tính nguyên tố với $n < 3.18 \times 10^{23}$.
- Phép thử Lucas chứng minh $n$ là số nguyên tố từ một phần tử khả nghịch có cấp $n - 1$ (@thm:prt-lucas), và phép thử Pocklington chỉ cần một phần đã phân tích $F \geq \sqrt n$ của $n - 1$ (@thm:prt-pocklington). Phép thử Pépin quyết định các số Fermat (@prop:prt-pepin), và phép thử Lucas-Lehmer quyết định các số Mersenne (@thm:prt-lucas-lehmer).
- Phương pháp Fermat viết $n = x^2 - y^2$, và nhanh khi các ước gần nhau (@prop:prt-fermat-factor). Phương pháp $p - 1$ của Pollard tìm ra $p$ khi $p - 1$ trơn (@prop:prt-pollard-p-1), và phương pháp rho tìm ra $p$ trong khoảng $\sqrt p$ bước (@prop:prt-rho-birthday). Các phương pháp sàng ghép các bình phương trơn thành $x^2 \equiv y^2 \pmod n$.
- Các khóa RSA đến từ các số nguyên tố ngẫu nhiên và phép thử Miller-Rabin. Giải mã bằng định lý phần dư Trung Hoa nhanh hơn khoảng bốn lần (@prop:prt-rsa-crt). Các số nguyên tố gần nhau, $p - 1$ trơn, các số nguyên tố dùng chung và các tin nhắn nhỏ phá được RSA, và một máy tính lượng tử lớn cũng vậy.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F_n$ | số Fermat $2^{2^n} + 1$ | @sec:prt-proofs |
| $M_p$ | số Mersenne $2^p - 1$ | @sec:prt-proofs |
