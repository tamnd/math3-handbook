---
title: "Bài toán Cauchy"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/05-phj-hamilton.md
source_hash: "0094b8fb"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, một biến là thời gian. Cho trước $H \colon \mathbb{R}^n \to \mathbb{R}$ và $g \colon \mathbb{R}^n \to \mathbb{R}$. **Bài toán Cauchy cho phương trình Hamilton-Jacobi** là
$$ u_t + H(\nabla u) = 0 \quad \text{trong } \mathbb{R}^n \times (0, \infty) , \qquad u(x, 0) = g(x) . $$ {#eq:phj-cauchy}
Hàm $H$ được gọi là hàm Hamilton. Các tên gọi này đến từ cơ học, nơi $H$ là một năng lượng và còn phụ thuộc vào $x$. Ví dụ chính của ta là $H(p) = \frac12 |p|^2$. Trong mục này các nghiệm đều trơn.

## Các phương trình Hamilton

Trước hết cho $H = H(p, x)$ thuộc lớp $C^2$ và phụ thuộc cả vào $x$. Phương trình là @eq:phj-general theo $n + 1$ biến $(x, t)$ với $F = p_t + H(p, x)$, trong đó $p_t$ thay cho độ dốc $u_t$. Hệ @eq:phj-system chứa $t' = 1$, nên ta dùng $t$ làm tham số. Các phương trình còn lại là
$$ x' = D_pH(p, x) , \qquad p' = -D_xH(p, x) , \qquad z' = p \cdot D_pH(p, x) - H(p, x) . $$ {#eq:phj-hamilton}
Với $z'$ ta đã dùng $p_t = -H$. Hai phương trình đầu là các phương trình Hamilton của cơ học, với các vị trí $x$ và các động lượng $p$. Khi đó giá trị $z = u$ là một tích phân dọc theo quỹ đạo.

Trong bài toán @eq:phj-cauchy, $H$ không phụ thuộc vào $x$. Vậy $p$ là hằng dọc theo mỗi đường đặc trưng, và $x' = DH(p)$ cũng là hằng. Đường đặc trưng xuất phát tại $\xi$ có $p = \nabla g(\xi)$, và
$$ x = X(\xi, t) = \xi + tDH(\nabla g(\xi)) , \qquad u = g(\xi) + t \big( p \cdot DH(p) - H(p) \big) . $$ {#eq:phj-lines}
Vậy các đường đặc trưng là các đường thẳng. Chúng mang theo độ dốc không đổi, còn giá trị thay đổi với tốc độ không đổi.

::: proposition prop:phj-smooth (Nghiệm trơn) {lean="none: needs the method of characteristics for the Hamilton-Jacobi equation, which Mathlib does not have"}
Cho $H, g \in C^2(\mathbb{R}^n)$, đặt $V = DH \circ \nabla g$, và giả sử $\lVert DV(\xi) \rVert \le M$ với mọi $\xi \in \mathbb{R}^n$, trong đó $M > 0$. Khi đó @eq:phj-cauchy có đúng một nghiệm lớp $C^2$ trên $\mathbb{R}^n \times [0, \frac1M)$. Nghiệm đó được cho bởi @eq:phj-lines.
:::

::: proof
Sự tồn tại. Cho $0 \le t < \frac1M$. Ánh xạ $V$ là Lipschitz với hằng số $M$ (@cor:chain-convex-lipschitz). Với mỗi $x$, ánh xạ $\xi \mapsto x - tV(\xi)$ là một ánh xạ co của $\mathbb{R}^n$, và nó có đúng một điểm bất động (@thm:cmap-banach). Vậy $X(\cdot, t)$ là một song ánh của $\mathbb{R}^n$. Đạo hàm $I + tDV$ của nó khả nghịch, vì $|tDV w| \le tM|w| < |w|$ khi $w \ne 0$. Áp dụng @thm:inverse-function cho $(\xi, t) \mapsto (X(\xi, t), t)$, ánh xạ ngược $\xi(x, t)$ thuộc lớp $C^1$, kể cả tại $t = 0$, vì cùng lập luận đó đúng khi $-\frac1M < t < 0$.

Đặt $p = \nabla g(\xi)$ và $Z(\xi, t) = g(\xi) + t(p \cdot DH(p) - H(p))$, và đặt $u(x, t) = Z(\xi(x, t), t)$. Ta lấy đạo hàm $u(X, t) = Z$ theo $\xi_j$. Vì $\partial_j H(p) = DH(p) \cdot \partial_j p$ nên hai số hạng triệt tiêu nhau:
$$ \nabla u \cdot \partial_j X = p_j + t \big( \partial_j p \cdot DH(p) + p \cdot \partial_j V - \partial_j p \cdot DH(p) \big) = p_j + tp \cdot \partial_j V = p \cdot \partial_j X . $$
Các vectơ $\partial_j X$ là một cơ sở, nên $\nabla u = p = \nabla g(\xi(x, t))$. Đạo hàm theo $t$ cho $u_t + \nabla u \cdot V = p \cdot DH(p) - H(p)$, nên $u_t = -H(p) = -H(\nabla u)$. Cả hai đạo hàm đều thuộc lớp $C^1$, nên $u$ thuộc lớp $C^2$, và $u(x, 0) = g(x)$.

Tính duy nhất. Cho $v$ là một nghiệm $C^2$ khác, và cho $x(t)$ giải $x' = DH(\nabla v(x, t))$ với $x(0) = \xi$. Như trong @prop:phj-characteristics, $\nabla v(x(t), t)$ là hằng, bằng $\nabla g(\xi)$. Vậy $x(t) = X(\xi, t)$ chừng nào nó còn tồn tại. Nó luôn bị chặn, nên nó tồn tại trên $[0, \frac1M)$. Khi đó $\frac{d}{dt}v(x(t), t) = p \cdot DH(p) - H(p)$ và $v(X(\xi, t), t) = Z(\xi, t)$. Vì $X(\cdot, t)$ là toàn ánh nên $v = u$.
:::

## Điểm kết thúc của nghiệm trơn

Trong không gian một chiều, ta đã biết thời điểm chính xác. Cho $u$ thuộc lớp $C^2$ và đặt $w = u_x$. Đạo hàm theo $x$ của phương trình $u_t + H(u_x) = 0$ là
$$ w_t + H'(w)w_x = 0 , \qquad w(x, 0) = g'(x) . $$ {#eq:phj-slope}
Đây là phương trình của @thm:pfo-breaking với $a = H'$. Nếu $\inf (H' \circ g')'$ âm và hữu hạn thì $w$ tồn tại tới $T = -1/\inf (H' \circ g')'$, và không có nghiệm $C^2$ $u$ nào tồn tại trên một khoảng dài hơn. Cho tới $T$, nghiệm là $u(x, t) = g(0) + \int_0^x w(y, t) \, dy - \int_0^t H(w(0, \tau)) \, d\tau$, vì hàm này cho $u_x = w$ và $u_t = -H(w)$.

Chẳng hạn, $H(p) = \frac12 p^2$ và $g(x) = \arctan x$ cho $w_t + ww_x = 0$ với $w(x, 0) = \frac{1}{1 + x^2}$, và $T = \frac{8}{3\sqrt3} = 1.5396$. Tại thời điểm này $u_{xx} = w_x$ trở nên không bị chặn, nhưng $0 < u_x \le 1$. Vậy ta có thể hy vọng thác triển $u$ thành một hàm liên tục có các điểm gãy. Ví dụ sau cho thấy một điểm gãy có thể làm gì. @sec:phj-hopf-lax sẽ rút ra các công thức của ví dụ.

::: example ex:phj-corners (Hai điểm gãy trong dữ kiện)
Cho $n = 1$ và $H(p) = \frac12 p^2$. Với dữ kiện $g(x) = |x|$, đặt
$$ u(x, t) = \begin{cases} |x| - \frac t2 , & |x| \ge t , \\ \frac{x^2}{2t} , & |x| \le t . \end{cases} $$ {#eq:phj-ramp}
Khi $|x| > t$ ta có $u_t = -\frac12$ và $u_x = \pm 1$. Khi $|x| < t$ ta có $u_t = -\frac{x^2}{2t^2}$ và $u_x = \frac xt$. Vậy phương trình đúng trong cả hai miền. Trên các đường thẳng $|x| = t$, các giá trị và các độ dốc khớp nhau, nên $u$ thuộc lớp $C^1$ khi $t > 0$. Điểm gãy của dữ kiện biến mất ngay lập tức.

Với dữ kiện $g(x) = -|x|$, đặt
$$ u(x, t) = -|x| - \tfrac t2 . $$ {#eq:phj-corner}
Phương trình đúng khi $x \ne 0$. Điểm gãy tại $x = 0$ tồn tại mãi mãi. @fig:phj-corner cho thấy cả hai nghiệm.
:::

::: figure fig:phj-corner {fig=n9-phj-corner width=0.95}
Hai nghiệm của $u_t + \frac12 (u_x)^2 = 0$ tại các thời điểm $t = 0, 1, 2$. (a) Dữ kiện $g = |x|$, với một điểm gãy hướng xuống. Khi $t > 0$, nó được thay bằng parabol $\frac{x^2}{2t}$ trên $|x| \le t$. (b) Dữ kiện $g = -|x|$, với một điểm gãy hướng lên. Điểm gãy vẫn còn, và đồ thị đi xuống với tốc độ $\frac12$.
:::

Các đường đặc trưng giải thích sự khác biệt. Với $g = |x|$, chúng xuất phát với vận tốc $u_x = -1$ ở bên trái và $1$ ở bên phải. Chúng để lại một miền trống $|x| < t$, miền này được lấp đầy bởi các đường thẳng $x = pt$ với $|p| \le 1$. Với $g = -|x|$, chúng chạy về phía nhau và kết thúc tại điểm gãy.

::: check chk:phj-hamilton
1. Hãy viết các phương trình Hamilton cho $H(p, x) = \frac12 p^2 + x$ với $n = 1$, và giải chúng.
2. Cho $H(p) = \frac12 p^2$ và cho $g \in C^2(\mathbb{R})$ lồi với $g''$ bị chặn. Nghiệm trơn tồn tại trong bao lâu?
:::
