---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/summary.md
source_hash: "b50185be"
translator: agent
reviewed_by: ""
---

- Cho $X$ là xạ ảnh trên một vành Noether $A$ và $\mathcal{F}$ là mạch lạc. Khi đó mọi $H^i(X, \mathcal{F})$ đều là các $A$-môđun hữu hạn, và $H^i(X, \mathcal{F}(m)) = 0$ với $i > 0$ và mọi $m$ đủ lớn (@thm:sfin-serre). Chứng minh đi lùi từ $i = n + 1$.
- Với $n \geq 2$ và một lược đồ con đóng $X \subseteq \mathbb{P}^n_k$, nhóm $H^1(\mathcal{I}_X(m))$ là không gian các lát cắt của $\mathcal{O}_X(m)$ modulo các thu hẹp của các dạng (@eq:sfin-gap).
- Các bó mạch lạc trên $\mathbb{P}^n_A$ là các môđun phân bậc hữu hạn, sai khác hữu hạn bậc (@thm:sfin-gamma-star).
- Một lược đồ con đóng nguyên và chuẩn tắc $X \subseteq \mathbb{P}^n_k$ có số chiều dương là chuẩn tắc xạ ảnh khi và chỉ khi $H^1(\mathcal{I}_X(m)) = 0$ với mọi $m$ (@prop:sfin-projectively-normal).
- Trên một lược đồ riêng trên một vành Noether, $\mathcal{L}$ là dồi dào khi và chỉ khi $H^i(\mathcal{F} \otimes \mathcal{L}^m) = 0$ với mỗi bó mạch lạc $\mathcal{F}$, với $i > 0$ và $m$ đủ lớn (@thm:sfin-ample). Các thành phần với cấu trúc rút gọn của chúng quyết định điều đó (@cor:sfin-ample-reduced).
- Phép tháo gỡ: một lớp các bó mạch lạc tuân theo quy tắc hai trong ba thì chứa mọi bó mạch lạc, nếu nó có một bó hạng $1$ trên mỗi lược đồ con đóng nguyên (@lem:sfin-devissage).
- Với $f$ là riêng và $Y$ là Noether địa phương, các bó $R^if_\ast\mathcal{F}$ là mạch lạc (@thm:sfin-proper).
- Đặc trưng Euler $\chi$ là cộng tính trong các dãy khớp, nhân tính đối với các tích, và không đổi qua các mở rộng trường (@prop:sfin-euler). Giống số học là $p_a = (-1)^n(\chi(\mathcal{O}_X) - 1)$, và một đường cong phẳng bậc $d$ có $p_a = \binom{d-1}{2}$.
- Nếu $H^i(\mathcal{F}(m - i)) = 0$ với mọi $i > 0$ thì điều tương tự đúng với mọi $m$ lớn hơn. Hơn nữa, $\mathcal{F}(m)$ sinh bởi các lát cắt toàn cục, và các dạng bậc $1$ tạo ra mọi lát cắt ở các bậc cao hơn (@thm:sfin-mumford).
- Chỉ số chính quy của $\mathcal{I}_X$ chặn bậc của các phương trình của $X$ và chặn khoảng hở cuối cùng (@cor:sfin-equations). Đối với đường cong $C_d$ của Mục 4.1, chỉ số này là $d - 1$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_m$ | không gian các dạng bậc $m$ theo $x_0, \dots, x_n$ | @sec:sfin-opening |
| $h^i(\mathcal{F})$ | số chiều của $H^i(X, \mathcal{F})$ trên trường $k$ | @sec:sfin-opening |
| $\mathcal{F}(m)$ | bó được xoắn $\mathcal{F} \otimes \mathcal{O}_X(m)$ | @sec:sfin-serre |
| $M_{\geq e}$ | phần của một môđun phân bậc ở các bậc $m \geq e$ | @sec:sfin-graded |
| $\Gamma_{\geq e}(\mathcal{F})$ | tổng của mọi $H^0(P, \mathcal{F}(m))$ với $m \geq e$, một môđun phân bậc | @sec:sfin-graded |
| $\chi(X, \mathcal{F})$ | đặc trưng Euler $\sum_i (-1)^ih^i(X, \mathcal{F})$ | @sec:sfin-euler |
| $p_a(X)$ | giống số học $(-1)^n(\chi(X, \mathcal{O}_X) - 1)$, $n = \dim X$ | @sec:sfin-euler |
| $\operatorname{reg}\mathcal{F}$ | chỉ số chính quy Castelnuovo-Mumford của một bó trên $\mathbb{P}^n_k$ | @sec:sfin-regularity |
