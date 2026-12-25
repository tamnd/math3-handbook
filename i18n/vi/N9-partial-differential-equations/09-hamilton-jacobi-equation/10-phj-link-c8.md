---
title: "Liên kết: hàm chính của cơ học"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/10-phj-link-c8.md
source_hash: "7b9d282a"
translator: agent
reviewed_by: ""
---

## Hàm chính của cơ học {#sec:phj-c8-link link=C8}

Mục tùy chọn này nối chương với C8 Cơ học cổ điển. Phần còn lại của cuốn sách không phụ thuộc vào mục này.

Một hệ cơ học với các vị trí $x \in \mathbb{R}^n$ có một Lagrangian $L(q, x)$, là một hàm của vận tốc $q$ và vị trí. Tác dụng của một đường đi $\xi(\tau)$, $0 \le \tau \le t$, là $\int_0^t L(\xi', \xi) \, d\tau$. Khi các chuyển động được mô tả bởi một hàm Hamilton $H(p, x)$, chúng giải @eq:phj-hamilton, và tác dụng dọc theo một chuyển động tăng với tốc độ $p \cdot D_pH - H = L$. Vậy các đường đặc trưng của $u_t + H(\nabla u, x) = 0$ là các chuyển động của hệ. Giá trị $u$ tại điểm cuối bằng $g$ tại điểm đầu cộng với tác dụng này. Hàm chính của Hamilton là tác dụng của chuyển động từ $y$ đến $x$ trong thời gian $t$, xem như một hàm của $x$, $y$ và $t$. Với $H = H(p)$, hàm này là $tL\big( \frac{x - y}{t} \big)$.

Trong trường hợp này, các đường đi thẳng là tốt nhất. Với một đường đi $\xi$ lớp $C^1$ từ $y$ đến $x$, bất đẳng thức Jensen cho hàm lồi $L$ cho ta
$$ \frac1t \int_0^t L(\xi'(\tau)) \, d\tau \ge L\Big( \frac1t \int_0^t \xi'(\tau) \, d\tau \Big) = L\Big( \frac{x - y}{t} \Big) . $$
Do đó công thức Hopf-Lax là cực tiểu của $g(\xi(0)) + \int_0^t L(\xi') \, d\tau$ trên mọi đường đi lớp $C^1$ kết thúc tại $x$.

Cơ học dùng phương trình theo chiều ngược lại. Người ta tìm một họ nghiệm $S(x, t; a)$ với $n$ tham số, gọi là một tích phân đầy đủ. Với $H = H(p)$, các mặt phẳng $S = a \cdot x - tH(a)$ là một họ như vậy. Theo định lý Jacobi, khi đó các phương trình $\frac{\partial S}{\partial a_k} = b_k$ cho mọi chuyển động. Ở đây chúng có dạng $x - tDH(a) = b$, tức là các đường thẳng @eq:phj-lines. Với $b = 0$, đây là điều kiện @eq:phj-envelope cho một bao hình. C8 chứng minh định lý này.
