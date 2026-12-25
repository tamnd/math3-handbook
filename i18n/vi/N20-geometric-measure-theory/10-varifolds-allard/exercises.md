---
title: "Bài tập"
source: content/N20-geometric-measure-theory/10-varifolds-allard/exercises.md
source_hash: "d700a161"
translator: agent
reviewed_by: ""
---

Mọi varifold có số chiều $m$ trong một tập mở $U \subset \mathbb{R}^n$, trừ khi bài tập nói khác.

::: exercise exr:vrfd-position {level=1}
Tìm $\operatorname{div}_S X$ cho trường $X(y) = y$, và cho $X(y) = Ay$ với một ma trận $A$.
:::

::: exercise exr:vrfd-segment {level=1}
Chứng minh @eq:vrfd-segment từ @eq:vrfd-delta, không dùng @prop:vrfd-smooth.
:::

::: exercise exr:vrfd-five-rays {level=1}
Năm tia từ $0$ trong mặt phẳng có các hướng $e_1$, $\pm e_2$ và $\frac{1}{\sqrt2}(-1, \pm 1)$. Bốn tia cuối có trọng số $1$. Tia đầu tiên phải có trọng số nào, nếu varifold là dừng? Mật độ của nó tại $0$ là bao nhiêu?
:::

::: exercise exr:vrfd-cone-density {level=1}
Cho $M \subset \mathbb{R}^3$ là nón $\{ x_3 = |x| \cos \beta \}$ với nửa độ mở $\beta \in (0, 90°)$. Tìm mật độ của $\mathbf{v}(M)$ tại $0$. Varifold $\mathbf{v}(M)$ có dừng không?
:::

::: exercise exr:vrfd-line {level=2}
Cho $m = n = 1$ và cho $V$ là một varifold dừng trong khoảng $U$. Chứng minh rằng $V = 0$ hoặc $V = \mathbf{v}(U, c)$ với một hằng số $c > 0$.
:::

::: exercise exr:vrfd-far-line {level=2}
Cho $V$ là một đường thẳng trong $\mathbb{R}^2$ cách $x$ một khoảng $d > 0$. Tính cả hai vế của công thức chính xác trong @thm:vrfd-monotonicity với $\rho < d < \sigma$.
:::

::: exercise exr:vrfd-no-compact {level=2}
Chứng minh rằng một varifold dừng $V \ne 0$ trong $\mathbb{R}^n$ không có giá compact.
:::

::: exercise exr:vrfd-hull {level=2}
Cho $V$ là một varifold trong $\mathbb{R}^n$ với giá compact $M$, và cho $K$ là một tập compact sao cho $V$ là dừng trong $\mathbb{R}^n \setminus K$. Chứng minh rằng $M$ nằm trong bao lồi của $K$. Hãy dùng sự kiện rằng bao lồi này là giao của mọi hình cầu đóng chứa $K$.
:::

::: exercise exr:vrfd-sphere {level=2}
Tìm $\vec H$ cho mặt cầu bán kính $R$ trong $\mathbb{R}^n$ từ @eq:vrfd-smooth-curvature. Kiểm tra hằng số bằng trường $X(y) = y$.
:::

::: exercise exr:vrfd-many-planes {level=2}
Với $k \ge 1$, cho $V_k$ là tổng của các mặt phẳng $\{ x_3 = \frac ik \}$ trong $\mathbb{R}^3$, $1 \le i \le k$, mỗi mặt phẳng với số bội $\frac1k$. Tìm giới hạn $V$. Nó có dừng không, và nó có khả trường không? Vì sao điều này không mâu thuẫn với @thm:vrfd-rectifiability và @thm:vrfd-integral-compactness?
:::

::: exercise exr:vrfd-union {level=2}
Chứng minh rằng tổng của hai varifold dừng là dừng. Cho $\mathbf{v}(M_1)$ và $\mathbf{v}(M_2)$ là dừng. Varifold $\mathbf{v}(M_1 \cup M_2)$ có dừng không? Đưa ra một chứng minh hoặc một ví dụ.
:::

::: exercise exr:vrfd-minimal-equation {level=2}
Cho $u$ là một hàm lớp $C^2$ trên một hình cầu $B(0, r) \subset \mathbb{R}^m$ với $\operatorname{div} \frac{\nabla u}{W} = 0$, trong đó $W = \sqrt{1 + |\nabla u|^2}$. Chứng minh rằng với $\varphi \in C_c^1(B(0, r))$ và mỗi số $c$, ta có
$$ \int \varphi^2 \frac{|\nabla u|^2}{W} \, dx \le 4 \int |\nabla \varphi|^2 \, \frac{(u - c)^2}{W} \, dx . $$
:::

::: exercise exr:vrfd-best-plane {level=2}
Cho $Q = \int_{B(x, r) \times \mathbf{G}(n, m)} P_S \, dV$. Chứng minh rằng $E(x, r, T)$ nhỏ nhất khi $T$ được sinh bởi các vectơ riêng ứng với $m$ giá trị riêng lớn nhất của $Q$. Tính độ dôi nhỏ nhất cho ba đoạn thẳng từ $x$ với các góc $120°$.
:::

::: exercise exr:vrfd-rectangle {level=2 compute=true}
Bốn đỉnh của một hình chữ nhật có chiều rộng $w$ và chiều cao $1$. Dùng @alg:vrfd-gradient với cả hai danh sách ô từ @fig:vrfd-network. Tìm các độ dài với $w = 1.5$. Với những $w$ nào thì cả hai mạng tồn tại, và mạng nào ngắn hơn?
:::

::: exercise exr:vrfd-isoperimetric {level=3}
Cho $M$ là một đa tạp con compact lớp $C^2$ có biên, $M \subset \overline{B}(0, R)$, với $\vec H = 0$ và $\partial M \subset \partial B(0, R)$. Cho $A = \mathcal{H}^m(M)$ và $L = \mathcal{H}^{m-1}(\partial M)$.

1. Chứng minh rằng $A \le \frac Rm L$. Khi nào có dấu bằng?
2. Cho $0 \in M$. Chứng minh rằng $L \ge m \, \omega_m^{1/m} A^{(m-1)/m}$, tức bất đẳng thức đẳng chu của hình cầu $m$ chiều.
:::

::: exercise exr:vrfd-lean {level=3 lean=true}
Cho $u, v, w$ là các vectơ đơn vị trong một không gian tích trong thực với $u + v + w = 0$. Chứng minh trong Lean rằng $u \cdot v = -\frac12$. Vậy góc là $120°$.
:::

::: exercise exr:vrfd-density-limit {level=3}
Cho $V_j \to V$ trong $U$, tất cả với độ cong trung bình bị chặn bởi $\Lambda$, và cho $x_j \to x$ trong $U$. Chứng minh rằng $\limsup_j \Theta^m(\lVert V_j \rVert, x_j) \le \Theta^m(\lVert V \rVert, x)$. Cho một ví dụ với bất đẳng thức ngặt.
:::

::: exercise exr:vrfd-harmonic-decay {level=4 source=simon1983a}
Cho $h$ là điều hòa trong một lân cận của hình cầu đơn vị đóng của $\mathbb{R}^m$, và $l(z) = h(0) + \nabla h(0) \cdot z$. Chứng minh rằng với $0 < \theta < 1$, ta có
$$ \theta^{-m} \int_{B(0, \theta)} |\nabla h - \nabla l|^2 \, dz \le \theta^2 \int_{B(0, 1)} |\nabla h - \nabla l|^2 \, dz , $$ {#eq:vrfd-best-decay}
và có dấu bằng đúng với các đa thức $h$ bậc không quá $2$. Điều này nói gì về số mũ trong @thm:vrfd-decay?
:::

## Cùng trao đổi

1. Một tập có chu vi hữu hạn, một dòng và một varifold đều có thể mô tả một bong bóng xà phòng. Mỗi đối tượng đó quên điều gì?
2. Hằng số $\delta$ trong @thm:vrfd-allard đến từ các chứng minh bằng phản chứng. Máy tính có thể dùng định lý này để kiểm tra rằng một mặt cho trước là trơn không?
3. Sự cân bằng là một điều kiện bậc nhất. Những hình nào của chương này cân bằng mà không có độ dài nhỏ nhất?

Dự án: uốn các khung dây, chẳng hạn một hình lập phương và một lăng trụ, rồi nhúng chúng vào nước xà phòng. Chụp ảnh các cạnh nơi ba màng gặp nhau, và đo các góc. Sau đó dựng một khung dưới dạng một danh sách tam giác, và để @alg:vrfd-gradient tìm màng.
