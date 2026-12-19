---
title: "Lời giải"
source: content/N6-measure/11-change-of-variables-rn/solutions.md
source_hash: "d63f4ca5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cvar-linear
1. $\det T = 3 \cdot 2 - 0 \cdot 1 = 6$, nên diện tích là $6\pi$.
2. $T(x, y) = (x + y)(1, 2)$, nên ảnh nằm trên một đường thẳng, là một tập không. Ở đây $\det T = 0$.
3. $m(T(E)) = |{-1}| \, m(E) = m(E)$.
:::

::: answer chk:cvar-cubes
1. $D\varphi(x, y) = \begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$, nên $\det D\varphi(1, 0.5) = 5$, và hình bình hành có diện tích $5 \cdot 0.16 = 0.8$.
2. Không, vì $|\psi(x) - \psi(0)| / |x| = |x|^{-1/2}$ không bị chặn. Nhưng $\psi$ Lipschitz trên mỗi tập $\{ |x| \ge \frac1k \}$, và các tập này phủ $\mathbb{R} \setminus \{0\}$. Ảnh $\psi(\{0\})$ là một điểm, nên nó cũng là tập không. Vậy $\psi$ vẫn biến tập không thành tập không.
3. $\det D\varphi(x, y) = 4x^2 + 4y^2$, bằng $0$ chỉ tại $(0, 0)$. Vậy $(0, 0)$ là điểm tới hạn duy nhất, và $0 = \varphi(0, 0)$ là giá trị tới hạn duy nhất.
:::

::: answer chk:cvar-theorem
1. $\det D\varphi = 2^n$, nên $\int f \, dm = 2^n \int f(2x) \, dx$, và $\int f(2x) \, dx = 2^{-n} \int f \, dm$.
2. Một tập không $E$ có ảnh $\varphi(E)$ là tập không theo @cor:cvar-c1-measurable.
3. Không. Nó là một song ánh lớp $C^1$, nhưng ánh xạ ngược $y^{1/3}$ của nó không có đạo hàm tại $0$.
:::

::: answer chk:cvar-polar
1. $\int_0^R \int_0^{2\pi} d\theta \, r \, dr = \pi R^2$.
2. Không có $a$ nào: gần $0$ cần $a < n$, và ở vô cùng cần $a > n$.
3. Phép đối xứng $\xi_n \mapsto -\xi_n$ biến $A$ thành nửa dưới, và nón trên đường xích đạo nằm trong một siêu phẳng. Vậy $\sigma(A) = \frac{n \omega_n}{2}$.
:::

::: answer chk:cvar-gaussian
1. $\sigma(S^3) = 2\pi^2 / \Gamma(2) = 2\pi^2$.
2. $\pi^{3/2}$, theo @prop:cvar-gaussian.
3. $q_3(r)$ là một hằng số nhân với $r^2 e^{-r^2/2}$, có đạo hàm là một hằng số nhân với $(2r - r^3) e^{-r^2/2}$. Vậy $q_3$ lớn nhất tại $r = \sqrt2$.
:::

::: answer chk:cvar-link-p1
1. $\varphi(x) = e^x$ biến $(0, 1)$ lên $(1, e)$, và $(\varphi^{-1})'(y) = \frac1y$. Vậy $Y$ có mật độ $\frac1y$ trên $(1, e)$.
2. $f_{X+Y}(s) = \int_0^1 \mathbf{1}_{(0, 1)}(s - y) \, dy$, bằng $s$ trên $[0, 1]$, $2 - s$ trên $[1, 2]$ và $0$ ở những chỗ khác.
3. $X^2 + Y^2 = -2 \ln U_1 \le 2 \ln 2$ khi và chỉ khi $U_1 \ge \frac12$, nên xác suất là $\frac12$.
:::

## Bài tập

::: solution exr:cvar-three-matrices
Các định thức là $3 \cdot 2 - 1 = 5$, $4 - 4 = 0$ và $0 + 6 = 6$, nên theo @thm:cvar-linear các diện tích là $5$, $0$ và $6$.
:::

::: solution exr:cvar-image-ball
Theo @thm:cvar-linear, $m(T(B(0, 1))) = 2 \omega_3 = \frac{8\pi}{3}$. Vì $\det T^{-1} = -\frac12$, $m(T^{-1}(B(0, 1))) = \frac{2\pi}{3}$.
:::

::: solution exr:cvar-ellipsoid
Ellipsoid là $T(\overline{B})$ với hình cầu đơn vị đóng $\overline{B}$ và $T(x, y, z) = (ax, by, cz)$. Mặt cầu là tập không, nên theo @thm:cvar-linear thể tích là $abc \, \omega_3 = \frac43 \pi abc$.
:::

::: solution exr:cvar-power-ball3
Theo @prop:cvar-power-integrable với $n = 3$ và $3 \omega_3 = 4\pi$: khi và chỉ khi $a < 3$, và tích phân là $\frac{4\pi}{3 - a}$.
:::

::: solution exr:cvar-normal-ratio
Đặt $\varphi(x, y) = (x / y, y)$ trên $\{ y \ne 0 \}$, với ánh xạ ngược $(z, y) \mapsto (zy, y)$ và $|\det D\varphi^{-1}| = |y|$. Theo @prop:cvar-density, $(X / Y, Y)$ có mật độ $\frac{1}{2\pi} e^{-(z^2 + 1) y^2 / 2} |y|$. Lấy tích phân theo $y$:
$$ f(z) = \frac{2}{2\pi} \int_0^\infty e^{-(1 + z^2) y^2 / 2} \, y \, dy = \frac{1}{\pi (1 + z^2)} , $$
tức là mật độ Cauchy.
:::

::: solution exr:cvar-cantor-image
$c$ liên tục và tăng với $c(0) = 0$ và $c(1) = 1$, nên $c([0, 1]) = [0, 1]$. Một điểm $x \notin K$ nằm trong một khoảng bị bỏ đi $(a, b)$ với $a \in K$, và $c$ là hằng trên $[a, b]$, nên $c(x) = c(a)$. Vậy $c(K) = [0, 1]$, mặc dù $m(K) = 0$. Điều này không mâu thuẫn với @thm:cvar-lipschitz-null: nó chứng tỏ rằng $c$ không Lipschitz.
:::

::: solution exr:cvar-gaussian-moments
Hàm này xuyên tâm, nên theo @eq:cvar-radial tích phân là $n \omega_n \int_0^\infty r^{n - 1 + k} e^{-r^2} \, dr$. Gần $0$ thừa số $e^{-r^2}$ gần với $1$, nên tích phân bằng vô cùng khi $n - 1 + k \le -1$, tức là $k \le -n$. Với $k > -n$, đặt $t = r^2$ như trong chứng minh của @prop:cvar-sphere-area. Tích phân bằng $\frac12 \Gamma(\frac{n + k}{2})$, và $n \omega_n = 2\pi^{n/2} / \Gamma(\frac n2)$ cho công thức. Với $n = 3$ và $k = -1$ nó bằng $\pi^{3/2} \Gamma(1) / \Gamma(\frac32) = \pi^{3/2} / (\frac12 \sqrt\pi) = 2\pi$.
:::

::: solution exr:cvar-lower-dimension
Đặt $\Phi(x, t) = \psi(x)$ với $x \in \mathbb{R}^k$ và $t \in \mathbb{R}^{n-k}$. Nó thuộc lớp $C^1$ trên $\mathbb{R}^n$, và $\psi(\mathbb{R}^k)$ là ảnh của tập không $\mathbb{R}^k \times \{0\}$. Vậy nó là tập không theo @cor:cvar-c1-measurable.
:::

::: solution exr:cvar-compute
Chương trình cho:

| $k$ | `ImageArea(k)` | `Quadrature(k)` |
| --- | --- | --- |
| $10$ | $5.850000$ | $5.660000$ |
| $100$ | $5.663700$ | $5.666600$ |
| $1000$ | $5.666625$ | $5.666666$ |

Cả hai dần tới $\frac{17}{3} \approx 5.666667$. Công thức trung điểm cho kết quả thấp hơn $\frac{h^2}{12}$ nhân với diện tích cho mỗi bình phương $x^2$ hoặc $y^2$, nên `Quadrature(k)` bằng đúng $\frac{17}{3} - \frac{2}{3k^2}$. Phép đếm chỉ sai ở các hình vuông cắt biên của $\varphi(Q)$.
:::

::: solution exr:cvar-lean
`MeasureTheory.Measure.integral_comp_mul_left` nói rằng $\int g(ax) \, dx = |a^{-1}| \int g$. Chúng tôi đã kiểm tra điều này với Lean 4.36.0 và Mathlib.

```lean
import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.MeasureTheory.Function.Jacobian

open MeasureTheory

theorem integral_comp_two_mul (f : ℝ → ℝ) :
    ∫ x : ℝ, f (2 * x) = (1 / 2) * ∫ x : ℝ, f x := by
  rw [Measure.integral_comp_mul_left, smul_eq_mul]
  norm_num

#check @MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul
```

Lệnh `#check` in ra định lý cho một tập đo được `s` và một ánh xạ `f` là đơn ánh trên `s`, với đạo hàm `f' x` theo tập `s` tại mỗi điểm của `s`. Định lý nói rằng tích phân của `g` trên `f '' s` bằng tích phân của `|(f' x).det| • g (f x)` trên `s`. Nó không đòi hỏi đạo hàm liên tục.
:::

::: solution exr:cvar-fold
$\varphi(E) = [0, 1]^2$ có độ đo $1$, nhưng $\int_E 2|y| \, dm = 2$. Cho $E^+ = [0, 1] \times (0, 1]$ và $E^- = [0, 1] \times [-1, 0)$. Trên tập mở $\{ y > 0 \}$, ánh xạ $\varphi$ là một vi phôi lớp $C^1$ lên $\{ v > 0 \}$, với ánh xạ ngược $(u, v) \mapsto (u, \sqrt v)$, và điều tương tự đúng trên $\{ y < 0 \}$ với $-\sqrt v$. Theo @thm:cvar-change-of-variables, $m(\varphi(E^+)) = \int_{E^+} |\det D\varphi| \, dm = 1$, và tương tự cho $E^-$. Cả hai ảnh là $[0, 1] \times (0, 1]$. Vậy $N = \mathbf{1}_{\varphi(E^+)} + \mathbf{1}_{\varphi(E^-)}$ ngoài đường thẳng có độ đo không $\{ v = 0 \}$, và $\int N \, dm = 2 = \int_E |\det D\varphi| \, dm$. Tích phân đếm mỗi điểm của $\varphi(E)$ bằng số lần nó bị chạm tới.
:::

::: solution exr:cvar-injective
Tập $U' = \{ \det D\varphi \ne 0 \}$ là tập mở. Theo định lý hàm ngược (@thm:inverse-function) và vì $\varphi$ là đơn ánh, $\varphi(U')$ là tập mở và $\varphi : U' \to \varphi(U')$ là một vi phôi lớp $C^1$. Theo @thm:cvar-sard, $\varphi(U \setminus U')$ là tập không. Vậy
$$ \int_{\varphi(U)} f \, dm = \int_{\varphi(U')} f \, dm = \int_{U'} (f \circ \varphi) |\det D\varphi| \, dm = \int_U (f \circ \varphi) |\det D\varphi| \, dm . $$
Ví dụ, $\varphi(x) = x^3$ trên $\mathbb{R}$ có $\varphi'(0) = 0$.
:::

::: solution exr:cvar-sphere-uniform
Cho $I \subseteq (0, \infty)$ và $A \subseteq S^{n-1}$ là các tập Borel. Theo @thm:cvar-polar,
$$ \mathbb{P}(|X| \in I, \ X / |X| \in A) = (2\pi)^{-n/2} \, \sigma(A) \int_I e^{-r^2/2} r^{n-1} \, dr . $$
Đây là tích của một hàm theo $A$ và một hàm theo $I$, nên $|X|$ và $X / |X|$ độc lập. Với $I = (0, \infty)$ nó bằng $c \, \sigma(A)$, và $A = S^{n-1}$ cho $c = 1 / \sigma(S^{n-1})$.
:::

::: solution exr:cvar-sphere-moments
Với một ánh xạ tuyến tính $R$ giữ nguyên độ dài, $\int g \circ R \, d\sigma = \int g \, d\sigma$ với các hàm chỉ thị $g$, và do đó với mọi hàm khả tích $g$. Với $i \ne j$, phép đối xứng đổi dấu $\xi_i$ biến $\xi_i \xi_j$ thành $-\xi_i \xi_j$, nên tích phân bằng $0$. Các phép đổi chỗ hai tọa độ cho thấy các tích phân của các $\xi_i^2$ bằng nhau. Tổng của chúng là $\int_{S^{n-1}} |\xi|^2 \, d\sigma = \sigma(S^{n-1}) = n \omega_n$, nên mỗi tích phân bằng $\omega_n$. Theo @eq:cvar-polar,
$$ \int_{B(0, 1)} x_1^2 \, dm = \int_0^1 \Big( \int_{S^{n-1}} r^2 \xi_1^2 \, d\sigma \Big) r^{n-1} \, dr = \omega_n \int_0^1 r^{n+1} \, dr = \frac{\omega_n}{n + 2} . $$
Với $n = 1$ số này là $\frac23 = \int_{-1}^1 x^2 \, dx$, và với $n = 2$ nó là $\frac{\pi}{4} = \int_0^1 \int_0^{2\pi} r^2 \cos^2\theta \, d\theta \, r \, dr$.
:::

::: solution exr:cvar-jacobi1841
Theo quy tắc dây chuyền $D(\varphi \circ \psi)(x) = D\varphi(\psi(x)) \, D\psi(x)$, và định thức của một tích là tích của các định thức (@thm:det-product).

Với $\varphi(x', t) = (x', h(x', t))$ trong đó $x' \in \mathbb{R}^{n-1}$, $\det D\varphi = \partial_t h$. Cố định $x'$. Ánh xạ $t \mapsto h(x', t)$ là một vi phôi lớp $C^1$ từ lát cắt $U_{x'}$ lên lát cắt $V_{x'}$, vì $\varphi$ là một vi phôi. Theo trường hợp $n = 1$,
$$ \int_{V_{x'}} f(x', y) \, dy = \int_{U_{x'}} f(x', h(x', t)) \, |\partial_t h(x', t)| \, dt . $$
Lấy tích phân theo $x'$, và dùng định lý Tonelli cho cả hai vế.
:::

::: solution exr:cvar-lax1999
Cho $F(t) = \int_{-\infty}^t f$, và lấy $S \ge R$ với $f = 0$ ngoài $[-S, S]$. Khi đó $(F \circ \varphi)' = (f \circ \varphi) \varphi'$, và $f(\varphi(x)) = f(x) = 0$ khi $|x| > S$. Vậy
$$ \int f(\varphi(x)) \varphi'(x) \, dx = F(\varphi(S)) - F(\varphi(-S)) = F(S) - F(-S) = \int f(y) \, dy . $$
Với $\varphi$ đã cho, $\varphi'(\pm 1) = 1$, nên nó thuộc lớp $C^1$. Bây giờ $\varphi(x) = 0$ tại $x = 0$ và tại những điểm có $3(1 - x^2)^2 = 1$, tức là tại $x = \pm \sqrt{1 - 1/\sqrt{3}} \approx \pm 0.650$. Tại đó $\varphi'(0) = -2$ và $\varphi' = 4\sqrt{3} - 4 \approx 2.93$. Các dấu $+$, $-$, $+$ cộng lại thành $1$. Với $|\varphi'|$ thay cho $\varphi'$, mỗi giá trị gần $0$ sẽ được đếm $3$ lần. Vậy công thức với $|\det|$ cần một đơn ánh, còn công thức với $\det$ thì không.
:::
