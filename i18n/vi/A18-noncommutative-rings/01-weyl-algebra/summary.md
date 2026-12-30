---
title: "Tóm tắt"
source: content/A18-noncommutative-rings/01-weyl-algebra/summary.md
source_hash: "69680c52"
translator: agent
reviewed_by: ""
---

- Đại số Weyl $A_n(k)$ là thương của đại số tự do trên $x_1, \dots, x_n, \partial_1, \dots, \partial_n$ theo các hệ thức $[x_i, x_j] = 0$, $[\partial_i, \partial_j] = 0$ và $[\partial_i, x_j] = \delta_{ij}$ (@def:weya-weyl-algebra). Trên mọi trường, các đơn thức $x^a \partial^b$ lập thành một cơ sở (@prop:weya-basis).
- Ánh xạ $\theta$ vào các toán tử trên $k[x_1, \dots, x_n]$ là đơn ánh trong đặc số $0$ và triệt tiêu $\partial_i^p$ trong đặc số $p$ (@prop:weya-operators).
- Lọc theo cấp và lọc Bernstein đều có vành phân bậc liên kết là một vành đa thức $2n$ biến, và $\dim B_m = \binom{m + 2n}{2n}$ (@prop:weya-graded). Các ký hiệu nhân với nhau như trong vành đó (@lem:weya-symbol-product).
- Với mọi trường, $A_n(k)$ là một miền. Trong đặc số $0$, nó là vành đơn với tâm $k$; trong đặc số $p$, tâm của nó là $k[x_i^p, \partial_i^p]$, và $A_n(k)$ là tự do hạng $p^{2n}$ trên tâm đó (@thm:weya-simple, @prop:weya-centre).
- Một vành lọc có vành phân bậc liên kết là Noether trái thì là Noether trái (@thm:weya-noetherian). Vậy $A_n(k)$ là Noether cả hai phía, nhưng không là vành Artin (@prop:weya-not-artinian).
- Vành $D(S)$ các toán tử vi phân của một đại số giao hoán $S$ được định nghĩa bằng các hoán tử (@def:weya-differential-operators). Trong đặc số $0$, $\theta$ biến $A_n(k)$ lên $D(k[x_1, \dots, x_n])$ và giữ nguyên cấp (@prop:weya-dkx). Trong đặc số $p$, $D(k[x])$ lớn hơn.
- Trong đặc số $0$, mọi iđêan trái của $A_n(k)$ được sinh bởi hai phần tử (@thm:weya-stafford). Linh hóa tử $A_1 \partial^2 + A_1 (x\partial - 1)$ của $x$ cho thấy một phần tử sinh là không đủ (@prop:weya-annihilator).
- Trong đặc số $0$, một ánh xạ Keller $F$ cho một tự đồng cấu $\varphi_F$ của $A_n(k)$, và nếu $\varphi_F$ là toàn ánh thì $F$ có một nghịch đảo đa thức (@thm:weya-dixmier-jacobian). Một ánh xạ Keller của $k^3$ có ba điểm trên cùng một thớ (@prop:weya-alpoege-map) cho thấy giả thuyết Dixmier sai với mọi $n \geq 3$ (@thm:weya-dixmier-fails). Giả thuyết Dixmier cho $A_1$ và $A_2$ và giả thuyết Jacobi trong chiều $2$ còn mở vào ngày 2026-12-29; với $A_1$, một bản thảo khẳng định có một chứng minh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_n(k)$ | đại số Weyl $n$ biến trên $k$ | @sec:weya-basis |
| $x^a \partial^b$ | đơn thức $x_1^{a_1} \cdots x_n^{a_n} \partial_1^{b_1} \cdots \partial_n^{b_n}$ của $A_n(k)$, với mọi $x$ ở bên trái | @sec:weya-basis |
| $F_m R$ | phần bậc $m$ của một lọc của vành $R$ | @sec:weya-filtrations |
| $\operatorname{gr} R$ | vành phân bậc liên kết của một vành lọc $R$ | @sec:weya-filtrations |
| $B_m$ | bao tuyến tính của các đơn thức $x^a \partial^b$ với $\lvert a \rvert + \lvert b \rvert \leq m$ | @sec:weya-filtrations |
| $\sigma(P)$ | ký hiệu của $P$ trong vành phân bậc liên kết | @sec:weya-filtrations |
| $Z(R)$ | tâm của vành $R$ | @sec:weya-simple |
| $D_m(S)$ | các toán tử vi phân cấp không quá $m$ trên một đại số giao hoán $S$ | @sec:weya-operators |
| $D(S)$ | vành các toán tử vi phân của một đại số giao hoán $S$ | @sec:weya-operators |
| $\partial^{(c)}$ | đạo hàm Hasse trên $k[x]$, biến $x^m$ thành $\binom{m}{c} x^{m - c}$ | @sec:weya-operators |
| $J_F$ | ma trận Jacobi của một ánh xạ đa thức $F$ | @sec:weya-dixmier |
| $\varphi_F$ | tự đồng cấu của $A_n(k)$ cho bởi một ánh xạ Keller $F$ | @sec:weya-dixmier |
