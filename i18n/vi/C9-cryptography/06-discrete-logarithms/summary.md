---
title: "Tóm tắt"
source: content/C9-cryptography/06-discrete-logarithms/summary.md
source_hash: "d5a198ff"
translator: agent
reviewed_by: ""
---

- Trong cuộc trao đổi, Alice gửi $g^a$, Bob gửi $g^b$, và cả hai cùng tính $g^{ab}$. Một kẻ tấn công thay cả hai thông điệp bằng $g^e$ sẽ có chung một khóa với mỗi bên, và không bên nào nhận ra điều đó (@prop:dlgc-man-in-the-middle). Cách chữa là xác thực.
- Ba bài toán là bài toán lôgarit rời rạc, bài toán tính toán (@def:dlgc-cdh) và bài toán quyết định (@def:dlgc-ddh). Mỗi bài toán dễ ít nhất bằng bài toán đứng trước (@prop:dlgc-order). Trong $(\mathbb{Z}/p\mathbb{Z})^\times$, ký hiệu Legendre giải bài toán quyết định với lợi thế $\frac12$ (@prop:dlgc-ddh-fails), nên chương này làm việc trong các nhóm cấp nguyên tố.
- Một ánh xạ ngẫu nhiên nhân độ lệch $z - xy$ của một bộ ba với một số $w$ phân phối đều (@lem:dlgc-randomize). Vậy một bộ phân biệt có lợi thế $\varepsilon$ quyết định được mọi bộ ba với $O(\log(1/\delta)/\varepsilon^2)$ lần gọi (@thm:dlgc-self-reduction).
- Mã hóa ElGamal gửi $(g^r, m h^r)$ (@def:dlgc-elgamal). Hệ mã hóa này an toàn trước tấn công chọn bản rõ khi và chỉ khi bài toán quyết định khó (@thm:dlgc-elgamal). Hệ mã hóa dễ uốn, nên không an toàn trước tấn công chọn bản mã. Với một tiên tri ngẫu nhiên, ElGamal có băm chỉ cần bài toán tính toán (@prop:dlgc-hashed-elgamal).
- Hệ rút gọn của Cramer và Shoup thêm một phép kiểm tra mà chỉ người giữ khóa chạy được. Hệ này an toàn trước các truy vấn trước bản mã thách đấu, với $\mathrm{Adv} \le \mathrm{Adv}_{\mathrm{DDH}} + (Q + 1)/q$ (@thm:dlgc-cramer-shoup). Với một hàm băm kháng va chạm, hệ đầy đủ an toàn trước tấn công chọn bản mã (@prop:dlgc-cramer-shoup-full).
- Phương pháp rho và các con chuột túi (@alg:dlgc-kangaroo) dùng khoảng $\sqrt{q}$ phép toán. Một thuật toán tổng quát với $m$ phép toán thắng với xác suất không vượt quá $((m + 2)^2/2 + 1)/q$ (@thm:dlgc-generic-bound).
- Phương pháp tính chỉ số tìm lôgarit của các số nguyên tố nhỏ từ các lũy thừa trơn, rồi tìm một lôgarit bất kỳ (@alg:dlgc-index-calculus). Chi phí của phương pháp là dưới mũ theo $p$, nên $p$ phải có hàng nghìn bit, trong khi $q$ và các nhóm đường cong chỉ cần gấp đôi mức an toàn. Một lần tính toán trước cho $p$ dùng được cho mọi cuộc trao đổi với cùng $p$ đó.
- Một lôgarit rời rạc ẩn trong dàn chu kỳ của $f(s, t) = g^s h^{-t}$, và một cặp đối ngẫu cho ra lôgarit đó (@prop:dlgc-period-lattice). Thuật toán lượng tử của Shor tìm các cặp như vậy trong thời gian đa thức (@thm:dlgc-shor).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(\mathbb{G}, q, g)$ | một nhóm cyclic cấp nguyên tố $q$ với phần tử sinh $g$, do một thuật toán sinh nhóm $\mathrm{Gen}$ cho ra | @sec:dlgc-assumptions |
| $\mathrm{Adv}_{\mathrm{CDH}}$, $\mathrm{Adv}_{\mathrm{DDH}}$ | các lợi thế cho bài toán tính toán và bài toán quyết định | @sec:dlgc-assumptions |
| $\left(\frac{y}{p}\right)$ | ký hiệu Legendre của $y$ modulo $p$ | @sec:dlgc-assumptions |
| $d = z - xy$ | độ lệch của bộ ba $(g^x, g^y, g^z)$ | @sec:dlgc-self-reduction |
| $(c_1, c_2)$ | một bản mã ElGamal | @sec:dlgc-elgamal |
| $(u_1, u_2, e, v)$ | một bản mã của Cramer và Shoup | @sec:dlgc-cramer-shoup |
| $\sigma$ | một phép gán mã cho $\mathbb{Z}/q\mathbb{Z}$ bằng các xâu trong mô hình nhóm tổng quát | @sec:dlgc-generic |
| $L_p[\alpha, c]$ | hàm dưới mũ của chi phí của phương pháp tính chỉ số | @sec:dlgc-index-calculus |
| $L$ | dàn chu kỳ $\{(s, t) : s \equiv tx \pmod q\}$ | @sec:dlgc-quantum |
