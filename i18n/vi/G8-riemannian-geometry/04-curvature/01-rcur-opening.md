---
title: "Những gì tọa độ không khử được"
source: content/G8-riemannian-geometry/04-curvature/01-rcur-opening.md
source_hash: "1bae4bc8"
translator: agent
reviewed_by: ""
---

Cố định một điểm $p$ của một đa tạp Riemann có số chiều $n$ và một bản đồ $x$ với $x(p) = 0$. Ta so sánh các hệ số Taylor tại $p$ trong các bản đồ khác nhau.

## Các giá trị và các đạo hàm cấp một

Một bản đồ mới $y$ có $x^i = a^i_k y^k + \frac{1}{2} b^i_{kl} y^k y^l + \frac{1}{6} c^i_{klm} y^k y^l y^m + \dots$ với $b$ và $c$ đối xứng theo các chỉ số dưới, và $\tilde{g}_{kl} = \frac{\partial x^i}{\partial y^k} \frac{\partial x^j}{\partial y^l} \, g_{ij}$.

*Các giá trị.* Có $\frac{1}{2} n(n + 1)$ giá trị $g_{ij}(0)$. Ma trận $a$ biến $\tilde{g}(0)$ thành ma trận đơn vị, nhờ một cơ sở trực chuẩn của $T_pM$. Từ đây trở đi, ta cho $g_{ij}(0) = \delta_{ij}$ và $a = 1$.

*Các đạo hàm cấp một.* Có $n \cdot \frac{1}{2} n(n + 1)$ đạo hàm như vậy. Số các hệ số tự do $b^i_{kl}$ cũng bằng đúng số ấy. Với $b^i_{kl} = -\Gamma^i_{kl}(0)$, mọi đạo hàm cấp một của $\tilde{g}$ tại $0$ triệt tiêu. Thật vậy, $\partial_m \tilde{g}_{kl}(0) = \partial_m g_{kl}(0) + b^l_{km} + b^k_{lm}$ theo quy tắc tích, và $\partial_m g_{kl} = \Gamma^l_{mk} + \Gamma^k_{ml}$ tại $0$, vì liên thông là liên thông mêtric.

## Các đạo hàm cấp hai

Có $\frac{1}{2} n(n+1) \cdot \frac{1}{2} n(n+1)$ đạo hàm cấp hai $\partial_k \partial_l g_{ij}(0)$. Để giữ những gì đã có, ta chỉ được dùng các hệ số $c^i_{klm}$. Có $n \cdot \binom{n+2}{3}$ hệ số như vậy. Hiệu là
$$ \frac{n^2 (n+1)^2}{4} - \frac{n^2 (n+1)(n+2)}{6} = \frac{n^2 (n+1)}{12} \big( 3(n+1) - 2(n+2) \big) = \frac{n^2(n^2 - 1)}{12} . $$ {#eq:rcur-count}
Vậy ít nhất từng ấy số còn lại sau mọi cách chọn tọa độ. Với $n = 1$, số này là $0$: mỗi đường cong có một tham số với tốc độ đơn vị, nên nó đẳng cự địa phương với đường thẳng. Với $n = 2, 3, 4$, nó là $1$, $6$ và $20$.

Với $n = 2$, bạn đã biết số này. Theo @thm:egr-theorema-egregium, độ cong Gauss của một mặt trong $\mathbb{R}^3$ chỉ phụ thuộc vào mêtric. Trong một bản đồ với $g_{ij} = \delta_{ij}$ và $\partial_k g_{ij} = 0$ tại $p$, công thức Brioschi (@thm:egr-brioschi) trở thành
$$ K(p) = \partial_1 \partial_2 g_{12} - \tfrac{1}{2} \, \partial_1 \partial_1 g_{22} - \tfrac{1}{2} \, \partial_2 \partial_2 g_{11} . $$ {#eq:rcur-brioschi}

Mục tiếp theo tìm ra một tensor có các thành phần là những tổ hợp đúng của các đạo hàm cấp hai. Các tính đối xứng của nó để lại đúng $\frac{1}{12} n^2(n^2-1)$ thành phần tự do (@prop:rcur-dimension).

::: check chk:rcur-opening
1. Tính ba số trong @eq:rcur-count (các đạo hàm cấp hai, các hệ số $c$, hiệu) với $n = 2$.
2. Chứng tỏ rằng $c$ không làm thay đổi tổ hợp các đạo hàm cấp hai trong @eq:rcur-brioschi.
:::
