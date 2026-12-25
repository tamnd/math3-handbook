---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/summary.md
source_hash: "3f28a757"
translator: agent
reviewed_by: ""
---

- Nếu $a_1 + \dots + a_m = cm + O(m^b)$ với $0 \leq b < 1$ thì $\sum a_mm^{-s}$ có tại $s = 1$ một cực điểm đơn với thặng dư $c$, hoặc không có cực điểm khi $c = 0$ (@thm:dzet-tauberian-easy).
- Với một tập bị chặn $D \subset \mathbb{R}^n$ có biên Lipschitz, có $\frac{v(D)}{\operatorname{covol}(\Lambda)}t^n + O(t^{n-1})$ điểm của $\Lambda$ trong $tD$ (@thm:dzet-lattice-count).
- Một nón $F$ chứa $w_K$ phần tử của mỗi quỹ đạo của các phần tử khả nghịch, và phần của nó có chuẩn nhiều nhất là $1$ có thể tích $2^{r_1}\pi^{r_2}R_K$ (@lem:dzet-cone).
- Mỗi lớp iđêan có $\kappa_KX + O(X^{1-1/n})$ iđêan có chuẩn nhiều nhất là $X$ (@thm:dzet-ideal-count).
- $\zeta_K(s)$ có tại $s = 1$ thặng dư $\dfrac{2^{r_1}(2\pi)^{r_2}h_KR_K}{w_K\sqrt{\lvert d_K\rvert}}$ (@thm:dzet-class-number-formula).
- Hàm zeta của $\mathbb{Q}(\zeta_m)$ là tích của các $L(s, \chi^*)$ theo các đặc trưng modulo $m$ (@thm:dzet-factorization). Vậy $L(1, \chi) \neq 0$ với $\chi \neq 1$ (@cor:dzet-nonvanishing), và mỗi lớp nguyên tố cùng nhau với $m$ chứa vô hạn số nguyên tố (@thm:dzet-dirichlet).
- Với $d < -4$ ta có $h = -\frac{1}{\lvert d\rvert}\sum a\chi_d(a)$ theo $0 < a < \lvert d\rvert$. Với $d > 0$, một tổng các lôgarit của sin cho $h\log\varepsilon$ (@thm:dzet-finite-formula). Tổng Gauss của $\chi_d$ là $\sqrt d$ (@thm:dzet-gauss-sum).
- Trong một mở rộng Galois của $\mathbb{Q}$ có bậc $n$, các số nguyên tố phân rã hoàn toàn có mật độ Dirichlet $\frac1n$ (@thm:dzet-split-density), và chúng xác định trường (@cor:dzet-bauer).
- Phát biểu mà không chứng minh: $\zeta_K$ thác triển ra $\mathbb{C} \setminus \{1\}$ với một phương trình hàm (@thm:dzet-functional-equation).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{N}(x)$ | chuẩn của một điểm của $\mathbb{R}^{r_1} \times \mathbb{C}^{r_2}$ | @sec:dzet-ideals |
| $F$, $F_1$ | nón cho các phần tử khả nghịch, và phần của nó với $\mathcal{N}(x) \leq 1$ | @sec:dzet-ideals |
| $I_K(X)$, $I_C(X)$ | số các iđêan có chuẩn nhiều nhất là $X$, trong $K$ và trong lớp $C$ | @sec:dzet-ideals |
| $\kappa_K$ | thặng dư của $\zeta_K$ chia cho $h_K$ | @sec:dzet-ideals |
| $\zeta_K(s)$ | hàm zeta Dedekind của $K$ | @sec:dzet-formula |
| $\chi^*$ | đặc trưng nguyên thủy đứng sau $\chi$ | @sec:dzet-l-functions |
| $L(s, \chi)$ | hàm L Dirichlet của $\chi$ | @sec:dzet-l-functions |
| $G_d(k)$ | tổng Gauss của $\chi_d$ | @sec:dzet-quadratic |
| $\Lambda_K(s)$ | hàm zeta Dedekind đầy đủ của $K$ | @sec:dzet-functional-equation |
