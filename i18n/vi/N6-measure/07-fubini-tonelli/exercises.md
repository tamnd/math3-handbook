---
title: Bài tập
source: content/N6-measure/07-fubini-tonelli/exercises.md
source_hash: "f2e4fd84"
translator: agent
reviewed_by: ""
---

::: exercise exr:fub-disc {level=1}
Cho $E$ là hình tròn đơn vị đóng trong $\mathbb{R}^2$. Tìm các lát cắt $E_x$ và $E^y$, và tìm $m_2(E)$ từ @eq:fub-cavalieri.
:::

::: exercise exr:fub-xy-triangle {level=1}
Tìm $\int x y \, dm_2$ trên hình vuông đơn vị và trên tam giác $\{0 \le y \le x \le 1\}$, mỗi lần theo cả hai thứ tự.
:::

::: exercise exr:fub-dirac-product {level=1}
Cho $a \in X$ và $b \in Y$. Chứng minh rằng $\delta_a \otimes \delta_b = \delta_{(a, b)}$. Với $\nu$ σ-hữu hạn và $f \ge 0$ đo được, chứng minh rằng $\int f \, d(\delta_a \otimes \nu) = \int f(a, y) \, d\nu(y)$.
:::

::: exercise exr:fub-rectangle-algebra {level=2}
Chứng minh rằng các hợp rời hữu hạn của các hình chữ nhật đo được tạo thành một đại số các tập con của $X \times Y$.
:::

::: exercise exr:fub-bad-cube {level=2}
Cho $f(x, y) = \dfrac{x - y}{(x + y)^3}$ trên $(0, 1]^2$. Chứng minh rằng hai tích phân lặp là $\frac12$ và $-\frac12$. Điều kiện nào của định lý Fubini không thỏa?
:::

::: exercise exr:fub-power-log {level=2}
Với $0 \le a < b$, chứng minh rằng $\displaystyle\int_0^1 \frac{x^b - x^a}{\ln x} \, dx = \ln \frac{1 + b}{1 + a}$. Viết hàm dưới dấu tích phân thành một tích phân của $x^y$ theo $y \in [a, b]$.
:::

::: exercise exr:fub-sinc {level=2}
Cho $R > 0$. Áp dụng định lý Fubini cho $e^{-xy} \sin x$ trên $(0, R) \times (0, \infty)$ để chứng minh rằng
$$ \int_0^R \frac{\sin x}{x} \, dx = \frac{\pi}{2} - \int_0^\infty e^{-Ry} \, \frac{y \sin R + \cos R}{1 + y^2} \, dy . $$
Suy ra rằng $\int_0^R \frac{\sin x}{x} \, dx \to \frac{\pi}{2}$ khi $R \to \infty$. Đây là chứng minh thứ hai của @exr:mct-sinc-limit.
:::

::: exercise exr:fub-layer-exp {level=2}
Kiểm tra công thức bánh nhiều tầng @eq:fub-layer-cake cho $f(x) = e^{-x}$ trên $[0, \infty)$.
:::

::: exercise exr:fub-layer-powers {level=2}
Cho $\mu$ σ-hữu hạn, $f$ đo được và $0 < p < \infty$. Chứng minh rằng $\int |f|^p \, d\mu = \int_0^\infty p t^{p - 1} \lambda_f(t) \, dt$.
:::

::: exercise exr:fub-uniform-pair {level=2}
Cho $X$ và $Y$ độc lập và có phân phối đều trên $[0, 1]$. Tìm $\mathbb{E}[|X - Y|]$ bằng @thm:fub-tonelli, và tìm mật độ của $X + Y$ bằng @def:fub-convolution.
:::

::: exercise exr:fub-graph-null {level=2}
Cho $f : \mathbb{R} \to \mathbb{R}$ đo được Borel. Chứng minh rằng đồ thị $\{(x, f(x)) : x \in \mathbb{R}\}$ của nó là một tập Borel có độ đo $m_2$ bằng $0$.
:::

::: exercise exr:fub-complete-proof {level=3}
Chứng minh @thm:fub-complete theo hai bước.

1. Cho $E$ là tập $\lambda$-không. Chứng minh rằng $E_x$ là $\nu$-đo được với $\nu(E_x) = 0$ với hầu hết mọi $x$.
2. Cho $f$ là $\lambda$-đo được. Dùng một hàm $g$ là $\mathcal{A} \otimes \mathcal{B}$-đo được với $f = g$ ngoài một tập $\lambda$-không, và hoàn tất chứng minh.
:::

::: exercise exr:fub-lebesgue-completion {level=3}
Chứng minh rằng độ đo Lebesgue $m_2$ trên các tập Lebesgue của $\mathbb{R}^2$ là bổ sung của $m \otimes m$ trên $\mathcal{L} \otimes \mathcal{L}$.
:::

::: exercise exr:fub-parts {level=3}
Cho $F$ và $G$ tăng và liên tục phải, với các độ đo $\mu_F$ và $\mu_G$ (@def:omeas-stieltjes), và cho $a < b$. Viết $F(y-)$ cho giới hạn bên trái. Chứng minh rằng
$$ \int_{(a, b]} G \, d\mu_F + \int_{(a, b]} F(y-) \, d\mu_G(y) = F(b) G(b) - F(a) G(a) . $$
Tính hình vuông $(a, b]^2$ theo $\mu_F \otimes \mu_G$ thành hai phần, cắt bởi đường chéo. Kiểm tra công thức cho $F = G = \mathbf{1}_{[0, \infty)}$, $a = -1$ và $b = 1$.
:::

::: exercise exr:fub-normal {level=3}
Cố định một cơ số $b \ge 2$. Chứng minh rằng các chữ số cơ số $b$ của $x \in [0, 1)$ độc lập và có phân phối đều trên $\{0, \dots, b - 1\}$ theo $m$. Sau đó chứng minh rằng với hầu hết mọi $x$, mỗi khối $w$ gồm $j$ chữ số xuất hiện trong $n$ vị trí đầu với tần suất dần tới $b^{-j}$. Chia các vị trí thành $j$ lớp theo số dư mod $j$ của chúng, để các khối trong cùng một lớp không chồng lên nhau.
:::

::: exercise exr:fub-fubini-1907 {level=4 source=fubini1907}
Ghi chú của Fubini [@fubini1907] chứng minh rằng một tích phân Lebesgue kép bằng các tích phân lặp. Cho $f$ khả tích Lebesgue trên $Q = [0, 1]^2$.

1. Dùng @thm:fub-complete để chứng minh rằng $\int_Q f \, dm_2 = \int_0^1 \big( \int_0^1 f(x, y) \, dy \big) dx$, trong đó tích phân bên trong tồn tại với hầu hết mọi $x$.
2. Cho $V \subseteq [0, 1]$ là một tập Vitali, và $f = \mathbf{1}_{\{1/2\} \times V}$. Chứng minh rằng $f$ khả tích Lebesgue trên $Q$, nhưng $f_{1/2}$ không đo được Lebesgue. Vậy "hầu hết mọi $x$" không thể thay bằng "mọi $x$".
:::

::: exercise exr:fub-tonelli-1909 {level=4 source=tonelli1909}
Bài báo của Tonelli [@tonelli1909] đã chỉ ra rằng với một hàm $f \ge 0$ không cần điều kiện khả tích nào. Dùng điều này để chứng minh: nếu $\mu$ và $\nu$ σ-hữu hạn, $f$ đo được trên $X \times Y$ và $\int_X \big(\int_Y |f(x, y)| \, d\nu\big) d\mu < \infty$, thì $f$ khả tích và @eq:fub-fubini đúng. Áp dụng nó cho $f(x, y) = \frac{e^{-y} \sin(xy)}{1 + x^2}$ trên $(0, \infty)^2$, và tìm $\int f$.
:::

::: exercise exr:fub-compute {level=2 compute=true}
Với gói của @alg:fub-digits, tạo $10\,000$ mẫu của $U_0, \dots, U_3$ từ $b = 30$ chữ số cho mỗi số, và đặt $X_i = -\ln(1 - U_i)$.

1. Tìm trung bình của mỗi $X_i$ và trung bình của $X_0 X_1$. Chúng nên bằng bao nhiêu?
2. Vẽ các trung bình chạy của $X_0$, như trong @fig:fub-strong-law.
:::

::: exercise exr:fub-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `μ` và `ν` là các độ đo s-hữu hạn và `f : α → β → ℝ≥0∞` với `Measurable (Function.uncurry f)`. Chứng minh `∫⁻ x, ∫⁻ y, f x y ∂ν ∂μ = ∫⁻ y, ∫⁻ x, f x y ∂μ ∂ν` bằng `MeasureTheory.lintegral_lintegral_swap`.
:::
