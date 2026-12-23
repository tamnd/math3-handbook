---
title: "Tóm tắt"
source: content/G12-lie-groups/06-representations-su2/summary.md
source_hash: "173f5098"
translator: agent
reviewed_by: ""
---

- $SU(2)$ có, với mỗi $m \ge 0$, một biểu diễn bất khả quy $V_m$ có số chiều $m + 1$, trên các đa thức thuần nhất bậc $m$ của hai biến. $V_m$ là một biểu diễn của $SO(3)$ đúng với các $m$ chẵn (@thm:sutw-irreducible).
- Đặc trưng của $V_m$ tại $d(t)$ là $\sin((m+1)t)/\sin t$, và $d(t)$ là phép xoay góc $2t$. Một hàm lớp có trung bình $\frac2\pi\int_0^\pi f(t)\sin^2 t \, dt$ (@thm:sutw-integration).
- Các $\chi_m$ trực chuẩn và đầy đủ (@thm:sutw-complete). Đặc trưng xác định biểu diễn.
- $V_m \otimes V_n = V_{m+n} \oplus V_{m+n-2} \oplus \dots \oplus V_{|m-n|}$, với các ánh xạ tường minh $T_r$ (@thm:sutw-clebsch-gordan).
- $\mathcal{P}_l = \mathcal{H}_l \oplus |v|^2\mathcal{H}_{l-2} \oplus \cdots$ và $\mathcal{H}_l \cong V_{2l}$. Tổng của chúng trực giao và trù mật trong $L^2(S^2)$ (@thm:sutw-harmonics).
- Phần tử Casimir là $-\frac14m(m+2)$ trên $V_m$. Trên các hàm trên mặt cầu, nó là toán tử Laplace-Beltrami, với giá trị $-l(l+1)$ trên $\mathcal{H}_l$ (@prop:sutw-casimir).
- Các ma trận Wigner có một công thức tường minh (@thm:sutw-wigner-formula), và các phần tử ở giữa của chúng là các đa thức Legendre (@prop:sutw-middle).
- $V_m$ có kiểu thực với $m$ chẵn và kiểu quaternion với $m$ lẻ. Tích phân của $\chi(g^2)$ là $1$, $0$ hoặc $-1$ và cho biết kiểu (@thm:sutw-indicator).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\chi_V$, $\chi_m$ | các đặc trưng của $V$ và của $V_m$ | @sec:sutw-representations |
| $V_m$, $p_j$ | các đa thức thuần nhất bậc $m$ theo $z_1, z_2$, và cơ sở của chúng | @sec:sutw-irreducible |
| $d(t)$ | phần tử của $SU(2)$ nằm trên phép xoay góc $2t$ quanh trục $z$ | @sec:sutw-irreducible |
| $r(\beta)$ | phần tử của $SU(2)$ nằm trên phép xoay góc $\beta$ quanh trục $y$ | @sec:sutw-irreducible |
| $\Omega$, $T_r$ | toán tử trên các đa thức theo $z, w$, và các ánh xạ $V_m \otimes V_n \to V_{m+n-2r}$ | @sec:sutw-clebsch-gordan |
| $L$, $L_S$ | toán tử Laplace của $\mathbb{R}^3$ và toán tử Laplace-Beltrami của $S^2$ | @sec:sutw-harmonics |
| $\mathcal{P}_l$, $\mathcal{H}_l$ | các đa thức thuần nhất và các đa thức điều hòa bậc $l$ | @sec:sutw-harmonics |
| $C$ | phần tử Casimir $X_1^2 + X_2^2 + X_3^2$ | @sec:sutw-harmonics |
| $D^m(g)$ | ma trận Wigner của $g$ trên $V_m$ | @sec:sutw-wigner |
| $P_l$ | đa thức Legendre bậc $l$ | @sec:sutw-wigner |
