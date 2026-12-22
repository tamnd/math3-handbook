---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/06-class-group/summary.md
source_hash: "7423b58a"
translator: agent
reviewed_by: ""
---


- Mỗi lớp của $\operatorname{Cl}(K)$ chứa một iđêan của $\mathcal{O}_K$ có chuẩn nhiều nhất là cận Minkowski $M_K$. Vậy nhóm lớp là hữu hạn, và cấp $h_K$ của nó là số lớp (@thm:fcls-finite).
- Để tìm một iđêan nhỏ trong một lớp $c$, lấy một phần tử nhỏ $\alpha$ của một iđêan $\mathfrak{a}$ của lớp $c^{-1}$. Iđêan $\mathfrak{c}$ với $(\alpha) = \mathfrak{a}\mathfrak{c}$ nằm trong $c$.
- Các lớp của các iđêan nguyên tố có chuẩn nhiều nhất là $M_K$ sinh ra nhóm lớp, và mỗi phần tử của $K^\times$ mà iđêan của nó là một tích các iđêan nguyên tố này cho một quan hệ (@prop:fcls-generators).
- Một phép tính bằng tay có hai nửa. Các phần tử có chuẩn nhỏ cho các quan hệ, và một phương trình chuẩn không có nghiệm chứng tỏ rằng một iđêan không phải là iđêan chính (@sec:fcls-by-hand).
- Dạng chuẩn Smith của một ma trận các quan hệ cho một nhóm có toàn ánh lên $\operatorname{Cl}(K)$. Một phép tìm chỉ chứng minh một cận trên cho $h_K$. Câu trả lời là đúng khi không phần tử nào có cấp nguyên tố trong nhóm đó cho một iđêan chính (@prop:fcls-search).
- Trong một trường bậc hai thực, một phần tử khả nghịch $\varepsilon > 1$ chặn kích thước của một phần tử sinh, nên một phép kiểm tra hữu hạn quyết định một iđêan có phải là iđêan chính không (@lem:fcls-real-generator).
- Cho $d > 1$ không có nhân tử bình phương, $d \not\equiv 3 \pmod 4$ và $3 \nmid h_K$ với $K = \mathbb{Q}(\sqrt{-d})$. Khi đó $x^2 + d = y^3$ chỉ có nghiệm nguyên khi $d = 3a^2 \pm 1$, cụ thể là $y = a^2 + d$ và $x = \pm a(a^2 - 3d)$ (@thm:fcls-cubes).
- Nếu các lớp của các iđêan nguyên tố trong $S$ sinh ra $\operatorname{Cl}(K)$, thì vành các số S-nguyên $\mathcal{O}_{K,S}$ là một miền iđêan chính (@prop:fcls-s-integers).
- Mọi iđêan của $K$ trở thành iđêan chính trong một mở rộng có bậc nhiều nhất là $h_K$ (@cor:fcls-all-principal).
- Bổ đề Hurwitz là một phép chia có dư yếu: một bội $ta$ nào đó với $1 \leq t \leq T$ có một số dư nhỏ modulo $b$. Nó cho một chứng minh thứ hai của tính hữu hạn, không dùng thể tích (@lem:fcls-hurwitz, @prop:fcls-divisors).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M_K$ | cận Minkowski của $K$ (Chương 5) | @sec:fcls-finite |
| $h_K$ | số lớp của $K$, cấp của $\operatorname{Cl}(K)$ | @sec:fcls-finite |
| $\Lambda$ | nhóm mọi quan hệ giữa các phần tử sinh đã chọn | @sec:fcls-machine |
| $S$ | một tập hữu hạn các iđêan nguyên tố khác không của $K$ | @sec:fcls-s-integers |
| $\mathcal{O}_{K,S}$ | vành các số S-nguyên của $K$ | @sec:fcls-s-integers |
| $T$ | số các bội trong bổ đề Hurwitz | @sec:fcls-second-proof |
