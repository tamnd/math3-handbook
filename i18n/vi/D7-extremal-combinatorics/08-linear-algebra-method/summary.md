---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/summary.md
source_hash: "fa4d6735"
translator: agent
reviewed_by: ""
---

- Với các vectơ liên thuộc, $v_S \cdot v_T = \lvert S \cap T \rvert$ (@eq:ldim-product). Một luật về các giao trở thành một luật về các tích vô hướng trên $\mathbb{R}$ hoặc trên $\mathbb{F}_p$.
- Các tập có kích thước lẻ trong $[n]$ với mọi giao chẵn: không quá $n$ tập (@thm:ldim-oddtown). Các tập khác nhau có kích thước chẵn với mọi giao chẵn: không quá $2^{\lfloor n/2 \rfloor}$ tập (@thm:ldim-eventown).
- Các tập con khác nhau của $[n]$ mà hai tập bất kỳ có đúng $\lambda \ge 1$ phần tử chung: không quá $n$ tập (@thm:ldim-fisher).
- Các cạnh của $K_n$ không thể được phân tích thành ít hơn $n - 1$ biclique (@thm:ldim-graham-pollak).
- Một tập trong $\mathbb{R}^n$ chỉ có hai khoảng cách có không quá $\binom{n+2}{2}$ điểm (@thm:ldim-two-distance), và với $n \ge 3$ có một tập như vậy với $\binom{n+1}{2}$ điểm (@ex:ldim-pairs).
- Một họ các tập con $k$ phần tử của $[n]$ mà các giao có $s$ kích thước thì có không quá $\binom ns$ thành viên (@thm:ldim-ray-chaudhuri-wilson). Cận này cũng đúng cho $s$ lớp modulo một số nguyên tố $p$, nếu $s \le k$ và lớp của $k$ không nằm trong các lớp đó (@thm:ldim-frankl-wilson). Cận này sai modulo 6 (@exr:ldim-mod-six).
- Các tập có kích thước $p^2 - 1$ trong $[p^3]$ cho một đồ thị tường minh có $N$ đỉnh và không có clique hay tập độc lập nào có nhiều hơn $t$ đỉnh, trong đó $\log N$ vào khoảng $\frac14 (\log t)^2 / \log \log t$ (@thm:ldim-ramsey, @eq:ldim-ramsey-growth).
- Với mỗi $d \ge 1325$, có một tập hữu hạn trong $\mathbb{R}^d$ không phải là hợp của $d + 1$ tập có đường kính nhỏ hơn (@thm:ldim-borsuk). Tập ứng với $d = 1325$ đến từ $p = 13$ và ánh xạ $x \mapsto x \otimes x$, và nó cần ít nhất 1562 phần.
- Ta có $\chi(\mathbb{R}^n) \ge c^n$ với mỗi $c$ thỏa mãn $0 < c < \frac12 (1 + \sqrt 2)$ và mọi $n$ lớn (@thm:ldim-chromatic-space).
- Nếu $\lvert A_i \rvert = a$, $\lvert B_i \rvert = b$, $A_i \cap B_i = \emptyset$, và $A_i \cap B_j \ne \emptyset$ với $i < j$, thì có không quá $\binom{a+b}{a}$ cặp (@thm:ldim-skew-bollobas). Vậy một đồ thị $K_r$-bão hòa yếu có $n \ge r$ đỉnh có ít nhất $\binom n2 - \binom{n-r+2}{2}$ cạnh, và số này đạt được (@cor:ldim-weak-saturation).
- Phép khử tìm được hạng trên $\mathbb{F}_p$ (@alg:ldim-rank). Hạng này là một cận dưới cho hạng trên $\mathbb{Q}$ của một ma trận nguyên.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $v_S$ | vectơ liên thuộc của một tập $S \subseteq [n]$ | @sec:ldim-oddtown |
| $x \cdot y$ | tích vô hướng $\sum_i x_i y_i$ trên một trường bất kỳ | @sec:ldim-oddtown |
| $U^{\perp}$ | không gian gồm mọi $y$ có $x \cdot y = 0$ với mọi $x \in U$ | @sec:ldim-oddtown |
| $J$ | ma trận có mọi phần tử bằng 1 | @sec:ldim-oddtown |
| $N_i$ | ma trận bao hàm của các tập $i$ phần tử và một họ | @sec:ldim-intersections |
| $G_p$ | đồ thị trên các tập con $(p^2-1)$ phần tử của $[p^3]$ | @sec:ldim-ramsey |
| $x_A$ | vectơ dấu của một tập nửa $A$ | @sec:ldim-borsuk |
| $x \otimes x$ | vectơ gồm mọi tích $x_i x_j$ | @sec:ldim-borsuk |
| $\chi(\mathbb{R}^n)$ | sắc số của không gian | @sec:ldim-borsuk |
