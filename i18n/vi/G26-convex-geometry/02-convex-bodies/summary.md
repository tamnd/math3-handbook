---
title: "Tóm tắt"
source: content/G26-convex-geometry/02-convex-bodies/summary.md
source_hash: "3447ec07"
translator: agent
reviewed_by: ""
---

- Một hàm lồi trên một tập lồi mở là Lipschitz địa phương, có các đạo hàm theo hướng và các dưới gradient, và có đạo hàm ở ngoài một tập có độ đo không (@thm:cbod-lipschitz, @thm:cbod-subgradient, @thm:cbod-differentiable-ae).
- Hàm tựa $h_K(x) = \max_{y \in K} \langle y, x \rangle$ là hàm dưới tuyến tính, và mỗi hàm dưới tuyến tính là hàm tựa của đúng một vật thể lồi (@thm:cbod-support).
- Hàm tựa biến tổng, ảnh vị tự và ảnh tuyến tính của các vật thể thành các phép toán trên hàm, và biến bao hàm thành $h_K \le h_L$ (@prop:cbod-support-rules).
- Khoảng cách Hausdorff giữa hai vật thể là hiệu lớn nhất giữa các hàm tựa của chúng trên mặt cầu (@prop:cbod-metric), và $\mathcal{K}^n$ là không gian đầy đủ.
- Mỗi dãy bị chặn các vật thể lồi có một dãy con hội tụ (@thm:cbod-blaschke), và thể tích là hàm liên tục (@prop:cbod-volume).
- Các đa diện lồi và các vật thể thuộc lớp $C^\infty_+$ trù mật trong $\mathcal{K}^n$ (@thm:cbod-polytopes, @thm:cbod-smooth-approximation).
- Mặt $F(K, u)$ có hàm tựa $h_K'(u; \cdot)$, và một vật thể là bao lồi đóng của các điểm lộ của nó (@prop:cbod-face-support, @thm:cbod-straszewicz).
- Một vật thể phẳng có chu vi $\int_0^{2\pi} h_K \, d\theta$, nên một vật thể có bề rộng không đổi $w$ có chu vi $\pi w$ (@prop:cbod-perimeter, @cor:cbod-barbier).
- Một tập có đường kính $w$ là tập đầy đủ khi và chỉ khi nó là một vật thể có bề rộng không đổi $w$, và mỗi tập có đường kính $w$ nằm trong một vật thể như vậy (@thm:cbod-complete-width).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{K}^n$ | không gian các vật thể lồi trong $\mathbb{R}^n$ | @sec:cbod-opening |
| $h_K$ | hàm tựa của một vật thể lồi $K$ | @sec:cbod-support |
| $K + L$ | tổng Minkowski của $K$ và $L$, và $\lambda K$ là ảnh vị tự với hệ số $\lambda \ge 0$ | @sec:cbod-support |
| $w_K(u)$ | bề rộng của một vật thể lồi $K$ theo hướng $u$ | @sec:cbod-support |
| $w(K)$ | bề rộng trung bình của một vật thể lồi $K$ | @sec:cbod-support |
| $d_H(K, L)$ | khoảng cách Hausdorff giữa hai vật thể lồi $K$ và $L$ | @sec:cbod-metric |
| $F(K, u)$ | mặt của một vật thể lồi $K$ theo hướng $u$ | @sec:cbod-faces |
| $N(K, x)$ | nón pháp tuyến của một vật thể lồi $K$ tại một điểm $x$ | @sec:cbod-faces |
| $\operatorname{exp} K$ | tập các điểm lộ của một vật thể lồi $K$ | @sec:cbod-faces |
| $\operatorname{per}(K)$ | chu vi của một vật thể lồi phẳng $K$ | @sec:cbod-width |
