---
title: "Bài tập"
source: content/C4-optimization/06-gradient-descent/exercises.md
source_hash: "e1aae940"
translator: agent
reviewed_by: ""
---

::: exercise exr:gdes-one-step {level=1}
Cho $f(x, y) = x^2 + 4y^2$. Thực hiện một bước gradient từ $(1, 1)$ với $t = 0.1$, tính $f$ trước và sau bước, và kiểm tra cận của @prop:gdes-one-step. Sau đó tìm cỡ bước của tìm kiếm theo đường chính xác từ $(1, 1)$ và giá trị của $f$ mà nó đạt được.
:::

::: exercise exr:gdes-largest-step {level=1}
Trên @eq:gdes-valley với $\kappa = 10$, viết các điểm lặp của phương pháp hạ gradient với cỡ bước cố định $t$ dưới dạng tường minh. Với những $t$ nào chúng hội tụ từ mọi điểm xuất phát? Điều gì xảy ra với $t = 0.2$, và với một điểm xuất phát có $y_0 = 0$?
:::

::: exercise exr:gdes-ls-constant {level=1}
Cho $f(x) = \frac12 \lVert Ax - b \rVert^2$ với
$$ A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} . $$
Tìm $L$, $\mu$ và $\kappa$ của $f$ theo tỉ số vàng $\varphi$, và kiểm tra rằng $\kappa = \kappa(A)^2$.
:::

::: exercise exr:gdes-quadratic-steps {level=2}
Cho $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ với $A$ đối xứng xác định dương, và gọi $\mu$ và $L$ là trị riêng nhỏ nhất và lớn nhất của $A$. Chứng minh rằng cỡ bước cố định $t$ cho $x_k - x^* = (I - tA)^k (x_0 - x^*)$, nên phương pháp hội tụ từ mọi điểm xuất phát khi và chỉ khi $0 < t < 2/L$. Với $t > 2/L$, chứng minh rằng nó phân kỳ khi $x_0 - x^*$ có một thành phần theo một vectơ riêng của $L$.
:::

::: exercise exr:gdes-optimal-step {level=2}
Với hàm bậc hai của @exr:gdes-quadratic-steps, hệ số xấu nhất của một bước là $q(t) = \max(\lvert 1 - t\mu \rvert, \lvert 1 - tL \rvert)$, như trong @eq:gdes-contraction-factor.

1. Chứng minh rằng $q$ nhỏ nhất tại $t = 2/(\mu + L)$, với giá trị $(\kappa - 1)/(\kappa + 1)$.
2. Chứng minh rằng với cỡ bước này $f(x_k) - f^* \le \bigl( (\kappa - 1)/(\kappa + 1) \bigr)^{2k} \bigl( f(x_0) - f^* \bigr)$.
3. Cỡ bước $1/L$ có hệ số xấu nhất $(1 - 1/\kappa)^2$ cho $f$. Chứng minh rằng tỉ số giữa số bước của hai cỡ bước tiến tới $2$ khi $\kappa \to \infty$. So sánh với các số bước $52$ và $28$ của @sec:gdes-strong.
:::

::: exercise exr:gdes-exact-worst {level=2}
Trên @eq:gdes-valley, bắt đầu tìm kiếm theo đường chính xác tại $(\kappa, 1)$. Chứng minh rằng $x_1 = \frac{\kappa - 1}{\kappa + 1} (\kappa, -1)$, và suy ra rằng cận của @prop:gdes-exact-line-search xảy ra dấu bằng ở mọi bước. Chứng minh rằng từ $(1, 0)$ hoặc $(0, 1)$ phương pháp kết thúc sau một bước.
:::

::: exercise exr:gdes-box-two-steps {level=2}
Cực tiểu hóa $f(x, y) = \frac12 (x - 2)^2 + 2 (y + \frac12)^2$ trên hình hộp $C = [0, 1]^2$ bằng phương pháp gradient chiếu với $t = 1/L$ từ $(0, 1)$. Thực hiện hai bước bằng tay với @alg:cvxs-project-box-ball, cho giá trị $f$ tại mỗi điểm. Chứng minh rằng bước thứ ba rơi vào $x^* = (1, 0)$, và kiểm tra rằng $G_t(x^*) = 0$.
:::

::: exercise exr:gdes-mapping-zero {level=2}
Cho $f$ lồi và khả vi, $C$ đóng, lồi và khác rỗng, $t > 0$ và $x \in C$.

1. Chứng minh rằng $G_t(x) = 0$ khi và chỉ khi $x$ cực tiểu hóa $f$ trên $C$, bằng @thm:cvxs-projection và @thm:kkt-variational.
2. Chứng minh rằng $\lVert G_t(x) \rVert \le \lVert \nabla f(x) \rVert$.
:::

::: exercise exr:gdes-pl-nonconvex {level=2}
Cho $f(x) = x^2 + 3 \sin^2 x$ trên $\mathbb{R}$.

1. Chứng minh rằng $f$ không lồi, rằng nó $8$-trơn, và rằng $0$ là điểm tới hạn duy nhất của nó.
2. Chứng minh rằng @eq:cvxf-pl đúng với một $\mu > 0$ nào đó, và ước lượng $\mu$ tốt nhất bằng tính toán số.
3. Từ chứng minh của @thm:gdes-strong-rate, suy ra rằng cỡ bước $1/8$ hội tụ tuyến tính từ mọi điểm xuất phát [@polyak1963].
:::

::: exercise exr:gdes-convex-rate-proof {level=3}
Chứng minh @thm:gdes-convex-rate với mọi cỡ bước cố định $t \in (0, 1/L]$, ở dạng
$$ f(x_k) - f^* \le \frac{\lVert x_0 - x^* \rVert^2}{2tk} . $$
Trước hết chặn $f(x_{j+1}) - f^*$ bởi $\frac{1}{2t} \bigl( \lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2 \bigr)$.
:::

::: exercise exr:gdes-strong-rate-proof {level=3}
Cho $f$ là $\mu$-lồi mạnh và $L$-trơn. Bạn có thể dùng bất đẳng thức
$$ \langle \nabla f(x) - \nabla f(y), x - y \rangle \ge \frac{\mu L}{\mu + L} \lVert x - y \rVert^2 + \frac{1}{\mu + L} \lVert \nabla f(x) - \nabla f(y) \rVert^2 . $$
Chứng minh rằng cỡ bước $2/(\mu + L)$ cho $\lVert x_k - x^* \rVert \le \bigl( (\kappa - 1)/(\kappa + 1) \bigr)^k \lVert x_0 - x^* \rVert$, mà không dùng đạo hàm cấp hai.
:::

::: exercise exr:gdes-backtracking-proof {level=3}
Cho $f$ lồi và $L$-trơn, chạy @alg:gdes-backtracking với $c = \frac12$, và đặt $t_{\min} = \min(t_0, \beta/L)$. Chứng minh rằng
$$ f(x_k) - f^* \le \frac{\lVert x_0 - x^* \rVert^2}{2 t_{\min} k} . $$
Giải thích vì sao tổng rút gọn vẫn dùng được khi các cỡ bước thay đổi.
:::

::: exercise exr:gdes-projected-rate-proof {level=3}
Cho $f$ là $\mu$-lồi mạnh và $L$-trơn, và $C$ đóng, lồi và khác rỗng. Cho $x \in C$, $t = 1/L$, $x^+ = P_C(x - t \nabla f(x))$ và $G = (x - x^+)/t$.

1. Chứng minh rằng với mọi $z \in C$
$$ f(x^+) \le f(z) + \langle G, x - z \rangle - \frac{t}{2} \lVert G \rVert^2 - \frac{\mu}{2} \lVert x - z \rVert^2 . $$
2. Suy ra tốc độ $\lVert x_{k+1} - x^* \rVert^2 \le (1 - \mu/L) \lVert x_k - x^* \rVert^2$ của @thm:gdes-projected-rate.
:::

::: exercise exr:gdes-cauchy {level=4 source=cauchy1847}
Năm 1847, A. Cauchy đề xuất phương pháp hạ gradient để giải các phương trình $F_1(x) = \dots = F_m(x) = 0$. Ông đi theo $-\nabla u$ với $u = F_1^2 + \dots + F_m^2$. Để chọn bước $\theta$, ông cho phần tuyến tính $u(x) - \theta \lVert \nabla u(x) \rVert^2$ bằng không, hoặc cực tiểu hóa $u$ dọc đường thẳng.

1. Tìm $\theta$ này. Nó có thể thất bại tại một điểm có $u > 0$ không? Cho một ví dụ.
2. Với $x^2 - 2 = 0$, chứng minh rằng bước này bằng một nửa bước Newton, và rằng nó hội tụ về $\sqrt2$ từ mọi $x_0 > 0$, tuyến tính với hệ số $\frac12$.
3. Với $Mx = c$ và $M$ khả nghịch, tìm $L$, $\mu$ và $\kappa$ của $u$. @thm:gdes-strong-rate nói gì về tìm kiếm theo đường chính xác trên hàm này?
:::

::: exercise exr:gdes-armijo-rule {level=4 source=armijo1966}
Năm 1966, L. Armijo chọn cỡ bước bằng cách chia đôi. Cho $f$ bị chặn dưới và $L$-trơn. Tại $x_k$, quy tắc thử $t_0, t_0/2, t_0/4, \dots$ và nhận $t$ đầu tiên có $f(x_k - t g_k) \le f(x_k) - \frac12 t \lVert g_k \rVert^2$, trong đó $g_k = \nabla f(x_k)$.

1. Chứng minh rằng quy tắc nhận một $t_k \ge \min(t_0, 1/(2L))$ nào đó.
2. Chứng minh rằng $\sum_k \lVert g_k \rVert^2 < \infty$, nên mọi điểm giới hạn của $(x_k)$ là một điểm tới hạn.
3. Nếu $f$ lồi, có một điểm cực tiểu duy nhất $x^*$ và tập $\{ f \le f(x_0) \}$ bị chặn, chứng minh rằng $x_k \to x^*$.
:::

::: exercise exr:gdes-step-counts {level=2 compute=true}
Trên @eq:gdes-valley từ $(1, 1)$, đếm số bước cần để đưa $f$ xuống dưới $10^{-6}$ với $\kappa = 10$, $100$ và $1000$, với các cỡ bước $1/L$ và $2/(\mu + L)$. So sánh các số bước với cận $\kappa \log \bigl( (f(x_0) - f^*)/\varepsilon \bigr)$ của @cor:gdes-iteration-count, và giải thích sự chênh lệch giữa chúng.
:::

::: exercise exr:gdes-hilbert {level=2 compute=true}
Cho $H$ là ma trận Hilbert cấp $10$, $\bar x = (1, \dots, 1)$, và $b = H \bar x + e$ với $e_i = 0.01 \, (-1)^{i + 1} \lVert H \bar x \rVert / \sqrt{10}$ cho $i = 1, \dots, 10$. Chạy phương pháp hạ gradient trên $\frac12 \lVert Hx - b \rVert^2$ với $t = 1/L$ từ $0$, và vẽ $\lVert x_k - \bar x \rVert$ theo $\log_{10} k$ với $k \le 10^6$, cùng với @eq:gdes-filter. Tìm sai số nhỏ nhất, và so sánh nó với sai số của $H^{-1} b$.
:::

::: exercise exr:gdes-lean-step {level=2 lean=true}
Một bước $g/L$ ngược chiều độ dốc $g$ hạ cận trên bậc hai của @prop:gdes-one-step đi $g^2/(2L)$. Chứng minh điều đó trong Lean bằng `field_simp` và `ring`.

```lean
import Mathlib

theorem descent_step (f g L : ℝ) (hL : 0 < L) :
    f - g * (g / L) + L / 2 * (g / L) ^ 2 = f - g ^ 2 / (2 * L) := by
  sorry
```
:::

::: lean exr:gdes-lean-step
:::
