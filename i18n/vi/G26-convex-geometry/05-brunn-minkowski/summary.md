---
title: "Tóm tắt"
source: content/G26-convex-geometry/05-brunn-minkowski/summary.md
source_hash: "20e44816"
translator: agent
reviewed_by: ""
---

- Với hai tập compact khác rỗng $A, B \subseteq \mathbb{R}^n$, tổng $A + B$ là tập compact và $\operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n}$ (@thm:brmk-compact). Chứng minh bắt đầu với hai hộp (@lem:brmk-boxes) và cắt các hợp của các hộp bằng các siêu phẳng.
- Bất đẳng thức đúng cho các tập đo được có tổng đo được, và nó có một dạng có trọng số và một dạng nhân (@cor:brmk-measurable).
- Với một vật thể lồi $K$, căn $v(s)^{1/(n-1)}$ của thể tích $(n - 1)$ chiều của các thiết diện $K(s)$ của nó là hàm lõm (@thm:brmk-sections), nên thiết diện qua tâm của một vật thể đối xứng là lớn nhất (@cor:brmk-symmetric-section).
- Mỗi nửa không gian đóng chứa trọng tâm $c(K)$ chứa ít nhất phần $(n/(n + 1))^n > 1/e$ của thể tích của $K$ (@thm:brmk-grunbaum).
- Với các vật thể lồi có điểm trong, dấu bằng trong bất đẳng thức có trọng số xảy ra khi và chỉ khi $L = \lambda K + x$ với $\lambda > 0$ (@thm:brmk-equality). Chứng minh ghép các thiết diện của hai vật thể cắt ra các thể tích bằng nhau (@lem:brmk-match).
- Biến phân thứ nhất $D(K, L)$ của thể tích tồn tại và không nhỏ hơn $n \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(L)^{1/n}$ (@thm:brmk-first). Khi $L = B$, điều này cho một cận dưới của dung lượng Minkowski $\mathcal{M}(A)$ của mọi tập compact, và dấu bằng xảy ra với các hình cầu (@prop:brmk-content).
- Vật thể hiệu thỏa mãn $2^n \operatorname{vol}(K) \le \operatorname{vol}(K - K) \le \binom{2n}{n} \operatorname{vol}(K)$ (@thm:brmk-rogers-shephard), và một đơn hình cho dấu bằng ở bất đẳng thức bên phải.
- Nếu hai vế của bất đẳng thức gần bằng nhau, thì các vật thể gần vị tự với nhau, và bình phương của độ bất đối xứng bị chặn bởi độ hụt (@thm:brmk-stability, phát biểu không chứng minh).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{vol}(A)$ | độ đo Lebesgue của một tập đo được $A \subseteq \mathbb{R}^n$ | @sec:brmk-opening |
| $K(s)$ | thiết diện của một vật thể $K$ tại độ cao $s$ theo một hướng cố định | @sec:brmk-sections |
| $v(s)$ | thể tích $(n - 1)$ chiều của thiết diện $K(s)$ | @sec:brmk-sections |
| $c(K)$ | trọng tâm của một vật thể $K$ có điểm trong | @sec:brmk-sections |
| $D(K, L)$ | biến phân thứ nhất của thể tích của $K$ theo hướng $L$ | @sec:brmk-content |
| $\kappa_n$ | thể tích của hình cầu đơn vị $B$ của $\mathbb{R}^n$ | @sec:brmk-content |
| $\mathcal{M}(A)$ | dung lượng Minkowski ngoài của một tập compact $A$ | @sec:brmk-content |
| $K - K$ | vật thể hiệu của một vật thể lồi $K$ | @sec:brmk-difference |
