---
title: Lời giải
source: content/N3-real-analysis/12-bounded-variation/solutions.md
source_hash: "b863bf85"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bv-variation
1. Hàm số giảm từ $1$ xuống $0$ trên $[-1, 0]$ và tăng từ $0$ lên $4$ trên $[0, 2]$. Theo @prop:bv-additive, $V_{-1}^{2}(f) = 1 + 4 = 5$.
2. Mỗi phân hoạch cho $V(f, P) = 1$, nên $V_0^2(f) = 1$. Với $g$, một phân hoạch chứa $1$ cho $|3 - 0| + |1 - 3| = 5$. Thêm điểm $1$ không làm $V(g, P)$ nhỏ đi, nên $V_0^2(g) = 5$.
3. Nếu $f$ là hằng, mỗi tổng bằng $0$. Nếu $V_a^b(f) = 0$, phân hoạch $\{a, x, b\}$ cho $|f(x) - f(a)| \le 0$ với mọi $x$.
:::

::: answer chk:bv-jordan
1. Hàm số giảm $2$ trên $[0, \pi]$ và tăng $2$ trên $[\pi, 2\pi]$. Vậy $v = 1 - \cos x$ trên $[0, \pi]$ và $v = 3 + \cos x$ trên $[\pi, 2\pi]$. Khi đó @eq:bv-jordan cho $p = 0$ và $n = 1 - \cos x$ trên $[0, \pi]$, và $p = 1 + \cos x$ và $n = 2$ trên $[\pi, 2\pi]$.
2. Một cách là $g = x^2$ và $h = 2x$, cả hai đều tăng trên $[0, 3]$. Phân tích Jordan là một cách khác: $p = 0$ trên $[0, 1]$ và $p = (x - 1)^2$ trên $[1, 3]$, và $n = 2x - x^2$ trên $[0, 1]$ và $n = 1$ trên $[1, 3]$.
3. Hàm biến phân là $v = 0$ trên $[0, 1)$ và $v = 1$ trên $[1, 2]$. Cả $v$ và $f$ đều nhảy tại $1$, đúng như @prop:bv-variation-continuous nói.
:::

::: answer chk:bv-jumps
1. Hàm số nhảy một lượng $1$ tại $1$, tại $2$ và tại $3$, trong đó $f(3^+) = f(3) = 6$ và $f(3^-) = 5$. Hàm bước nhảy là $J = \lfloor x \rfloor$, và phần liên tục là $x$.
2. Các chữ số của $\frac14$ là $0, 2, 0, 2, \dots$, nên phần 3 của @prop:bv-cantor-function cho $c(\frac14) = \sum_{k \ge 1} 2^{-2k} = \frac13$.
3. Đặt $d(x) = 1 - c(1 - x)$. Khi đó $d \in F$. Với $x \le \frac13$ ta có $1 - x \ge \frac23$, và @eq:bv-cantor-equation cho $d(x) = 1 - \frac12 - \frac12 c(1 - 3x) = \frac12 d(3x)$. Hai trường hợp còn lại tương tự, nên $T d = d$, và $d = c$ vì điểm bất động là duy nhất.
:::

::: answer chk:bv-stieltjes
1. Theo @prop:bv-step-integrator, tích phân bằng $1 \cdot 1 = 1$.
2. Theo @prop:bv-smooth-integrator, $\int_0^{\pi/2} \cos^2 x \, dx = \frac{\pi}{4}$.
3. Mỗi tổng là $\sum \Delta \alpha_i = \alpha(b) - \alpha(a)$. Điều này đúng với mọi $\alpha$, tăng hay không.
:::

::: answer chk:bv-existence
1. @eq:bv-parts cho $\int_0^3 \lfloor x \rfloor \, dx = 3 \cdot 3 - 0 - \int_0^3 x \, d\lfloor x \rfloor = 9 - 6 = 3$, chính là $0 + 1 + 2$.
2. Theo phần 1 của @prop:bv-rs-bound, tích phân nhiều nhất là $\lVert \sin(e^x) \rVert_\infty V_0^1(\alpha) \le 1 \cdot 2$.
3. Trên $[-1, 0]$, hàm tích phân theo là $-x$, và trên $[0, 1]$ nó là $x$. Vậy tích phân bằng $\int_{-1}^0 (-x) \, dx + \int_0^1 x \, dx = 1$. Theo tích phân từng phần, nó bằng $1 \cdot 1 - (-1) \cdot 1 - \int_{-1}^1 |x| \, dx = 2 - 1 = 1$.
:::

::: answer chk:bv-uses
1. $F(x) = 0$ với $x < 1$, $F(x) = k/6$ với $k \le x < k + 1$ và $k = 1, \dots, 5$, và $F(x) = 1$ với $x \ge 6$. Theo @prop:bv-step-integrator, $\int_0^6 x \, dF = (1 + 2 + \dots + 6)/6 = \frac72$.
2. Ở đây $A(x) = 1$ khi $\lfloor x \rfloor$ lẻ và $A(x) = 0$ khi nó chẵn, và $f'(x) = -1/x^2$. Vậy @eq:bv-abel cho $\sum_{n = 1}^N (-1)^{n+1}/n = A(N)/N + \int_1^N A(x)/x^2 \, dx$, và $0 \le A(N)/N \le 1/N$.
3. Vế trái bằng $\frac12$, và vế phải bằng $0 \cdot \xi + 1 \cdot (1 - \xi)$. Vậy $\xi = \frac12$.
:::

::: answer chk:bv-riesz
1. Lấy $\alpha(0) = 0$, $\alpha(t) = 1 + t$ với $0 < t < 1$ và $\alpha(t) = t - 1$ với $1 \le t \le 2$. Bước nhảy $1$ tại $0$ cho $f(0)$, bước nhảy $-2$ tại $1$ cho $-2 f(1)$, và hệ số góc $1$ cho $\int_0^2 f$. Vậy $\lVert \Lambda \rVert \le V_0^2(\alpha) = 1 + 2 + 2 = 5$. Cho $f_k = 1$ trừ trên $[1 - 1/k, 1 + 1/k]$, nơi nó giảm tuyến tính xuống $-1$ tại $1$ rồi tăng trở lại. Khi đó $\lVert f_k \rVert_\infty = 1$ và $\Lambda(f_k) \ge 5 - 2/k$. Vậy $\lVert \Lambda \rVert = 5$.
2. Với $t > a$ ta có $h_{t, n}(a) = 1$. Vậy $\alpha(a) = 0$ và $\alpha(t) = 1$ với $a < t \le b$: một bước nhảy độ lớn $1$ tại $a$.
3. Tính tuyến tính là tính tuyến tính của đạo hàm. Đặt $f_n(x) = \sin(n x)/n$. Khi đó $\lVert f_n \rVert_\infty \le 1/n$ và $f_n'(0) = 1$, nên không có cận $|f'(0)| \le C \lVert f \rVert_\infty$ nào đúng.
:::

## Bài tập

::: solution exr:bv-variations
1. Đạo hàm $\cos x - \sin x$ triệt tiêu tại $\frac{\pi}{4}$ và $\frac{5\pi}{4}$. Hàm số tăng từ $1$ lên $\sqrt2$, giảm xuống $-\sqrt2$ rồi tăng lên $1$. Vậy $V = (\sqrt2 - 1) + 2\sqrt2 + (1 + \sqrt2) = 4\sqrt2$.
2. Trên mỗi $[k, k + 1)$ nó tăng $1$, và tại $1$, $2$ và $3$ nó giảm $1$. Vậy $V = 6$.
3. Phân hoạch $\{-1, 0, 1\}$ cho $2$, và hàm số tăng với $f(1) - f(-1) = 2$. Vậy $V = 2$.
4. Chọn $m$ mảnh có các đầu mút lần lượt hữu tỉ và vô tỉ xen kẽ. Khi đó $V(f, P) = m$, nên $V = \infty$.
5. Vì $f \ge 0$, mỗi số hạng thỏa mãn $|f(x_i) - f(x_{i-1})| \le f(x_i) + f(x_{i-1})$. Vậy $V(f, P) \le f(0) + f(1) + 2 \sum_{0 < i < m} f(x_i) \le 1 + 2 \sum_{n \ge 2} n^{-2}$. Các phân hoạch đặt một điểm vô tỉ giữa $\frac1{n+1}$ và $\frac1n$ với mỗi $n < N$, và đặt $0$ trước $\frac1N$, cho $V(f, P) = 1 + 2 \sum_{n = 2}^{N} n^{-2}$. Vậy $V = 1 + 2 \sum_{n \ge 2} n^{-2} = \frac{\pi^2}{3} - 1$, theo tổng của Euler $\sum n^{-2} = \frac{\pi^2}{6}$.
:::

::: solution exr:bv-rs-examples
1. $\int_0^2 x^2 \cdot 3x^2 \, dx = \frac{96}{5}$.
2. Phần bậc thang có các bước nhảy $1$ tại $1$, $2$ và $3$, và cho $1 + 2 + 3 = 6$. Phần trơn cho $\int_0^3 x \, dx = \frac92$. Tích phân bằng $\frac{21}{2}$.
3. Tách tại $0$ bằng @prop:bv-rs-additive: $-\int_{-1}^0 e^x \, dx + \int_0^1 e^x \, dx = -(1 - e^{-1}) + (e - 1) = e + e^{-1} - 2$.
4. Hàm tích phân theo là $x$ trừ đi một hàm bậc thang có các bước nhảy $1$ tại $1$ và tại $2$. Vậy tích phân bằng $\int_0^2 x^2 \, dx - (1 + 4) = \frac83 - 5 = -\frac73$.
:::

::: solution exr:bv-jumps-example
1. Ở đây $f(1^-) = 1$, $f(1) = 2$ và $f(1^+) = 3$, nên bước nhảy duy nhất là $\sigma(1) = 2$. Hàm bước nhảy là $J = 0$ trên $[0, 1)$, $J(1) = f(1) - f(1^-) = 1$ và $J = 2$ trên $(1, 2]$. Phần liên tục là $f - J = x$.
2. Với $y < x$, $f(x) - f(y) = \sum_{k \colon y < r_k \le x} 2^{-k} \ge 0$. Cố định một điểm $z$ và $N$. Chỉ có hữu hạn số trong $r_1, \dots, r_N$ nằm trong $[0, 1]$, nên với $y < z < x$ đủ gần $z$, khoảng $(y, x]$ không chứa số nào trong chúng, trừ chính $z$ nếu $z = r_k$ với $k \le N$. Khi đó $f(x) - f(y)$ nhiều nhất là $2^{-N}$, cộng thêm $2^{-k}$ nếu $z = r_k$. Cho $N \to \infty$ ta được $\sigma(r_k) = 2^{-k}$ và $\sigma(z) = 0$ với $z$ vô tỉ. Vì $f(0) = 0$, hàm bước nhảy là $J(x) = \sum_{r_k \le x} 2^{-k} = f(x)$, và $f - J = 0$. Hàm số này là một hàm bước nhảy thuần túy, với một bước nhảy tại mỗi số hữu tỉ của $(0, 1]$.
:::

::: solution exr:bv-algebra
1. $|f(x) g(x) - f(y) g(y)| \le |f(x)| \, |g(x) - g(y)| + |g(y)| \, |f(x) - f(y)|$. Lấy tổng trên các mảnh của $P$, rồi lấy cận trên đúng.
2. $|1/g(x) - 1/g(y)| = |g(y) - g(x)| / |g(x) g(y)| \le |g(x) - g(y)|/m^2$.
3. Theo @exr:bv-lipschitz-composition, $|f - g|$ có biến phân bị chặn, và $BV[a, b]$ là một không gian vectơ.
4. Đặt $f_n = f$ trên $[1/n, 1]$ và $f_n = f(1/n)$ trên $[0, 1/n]$. Khi đó $f_n$ là hằng trên $[0, 1/n]$ và có đạo hàm liên tục trên $[1/n, 1]$, nên $f_n \in BV[0, 1]$. Vì $|f(x)| \le x$, ta được $\lVert f - f_n \rVert_\infty \le 2/n$.
:::

::: solution exr:bv-lipschitz-composition
1. $|\varphi(f(x_i)) - \varphi(f(x_{i-1}))| \le L |f(x_i) - f(x_{i-1})|$. Lấy tổng, rồi lấy cận trên đúng. Các hàm $|y|$ và $y^2$ là Lipschitz trên khoảng bị chặn $[-B, B]$ chứa các giá trị của $f$, với các hằng số $1$ và $2B$.
2. Với $x > 0$, các quy tắc của N1 cho đạo hàm. Tại $0$, thương $f(h)/h = h \sin(1/h^2)$ dần tới $0$. Tại các điểm $y_k = ((k + \frac12)\pi)^{-1/2}$ ta có $f(y_k) = (-1)^k/((k + \frac12)\pi)$, nên như trong @ex:bv-xsin, biến phân ít nhất là $\sum_k 1/((k + \frac12)\pi) = \infty$.
3. Ta có $g'(x) = 2x \sin^2(1/x) - \sin(2/x)$ với $x \ne 0$ và $g'(0) = 0$, nên $|g'| \le 3$, và $g$ là Lipschitz. Hàm căn bậc hai tăng. Nhưng $(h \circ g)(x) = x |\sin(1/x)|$ nhận giá trị $x_k = 1/((k + \frac12)\pi)$ tại $x_k$ và giá trị $0$ tại $1/(k\pi)$, nên biến phân của nó ít nhất là $\sum_k x_k = \infty$.
:::

::: solution exr:bv-jordan-examples
1. $v(x) = x + 1$. Khi đó $p = \frac12 (x + 1 + |x| - 1) = \max(x, 0)$ và $n = \frac12 (x + 1 - |x| + 1) = 1 + \min(x, 0)$.
2. Hàm số tăng từ $-2$ lên $2$ trên $[-2, -1]$, giảm xuống $-2$ trên $[-1, 1]$ và tăng lên $2$ trên $[1, 2]$. Vậy $v = f + 2$, $6 - f$ và $10 + f$ trên ba khoảng. Khi đó $p = f + 2$, $4$, $f + 6$ và $n = 0$, $2 - f$, $4$.
3. Ở đây $v = 0$ trên $[-1, 0)$, $v(0) = 1$ và $v = 2$ trên $(0, 1]$. Vậy $p = 0$ trên $[-1, 0)$ và $p = 1$ trên $[0, 1]$, còn $n = 0$ trên $[-1, 0]$ và $n = 1$ trên $(0, 1]$. Cả hai đều gián đoạn tại $0$, từ hai phía khác nhau, và $p - n = f$.
:::

::: solution exr:bv-power-sine
1. Tại các điểm $x_k = 1/((k + \frac12)\pi)$ ta có $|f_a(x_k)| = x_k^a \ge x_k$, với dấu đan xen. Như trong @ex:bv-xsin, biến phân ít nhất là $\sum_k x_k = \infty$.
2. Trên $[\varepsilon, 1]$, $f_a'(x) = a x^{a-1} \sin(1/x) - x^{a-2} \cos(1/x)$, nên $|f_a'(x)| \le a x^{a-1} + x^{a-2}$. Theo @eq:bv-variation-integral, $V_\varepsilon^1(f_a) \le \int_0^1 (a x^{a-1} + x^{a-2}) \, dx = 1 + 1/(a - 1)$. Một phân hoạch có điểm trong đầu tiên là $\varepsilon$ cho nhiều nhất $|f_a(\varepsilon)| + V_\varepsilon^1(f_a) \le 2 + 1/(a - 1)$.
3. Tại các điểm $1/(2k\pi)$, đạo hàm bằng $-(2k\pi)^{2-a}$, không bị chặn khi $a < 2$. Một hàm Lipschitz với hằng số $L$ có $|f'| \le L$ tại mọi chỗ nó khả vi.
:::

::: solution exr:bv-floor-integral
1. Hàm tích phân theo nhảy một lượng $1$ tại $1, \dots, n$, và @prop:bv-step-integrator cho $1 + 2 + \dots + n$.
2. @eq:bv-parts cho $\int_0^n \lfloor x \rfloor \, dx = n \cdot n - \frac{n (n + 1)}{2} = \frac{n (n - 1)}{2}$, và tính trực tiếp, $\sum_{k = 0}^{n - 1} k$ cũng bằng như vậy.
3. Với $S = \sum_{k = 1}^{n} k^2$, công thức bậc thang cho $S$. Theo tích phân từng phần, nó bằng $n^3 - \int_0^n \lfloor x \rfloor \, 2x \, dx = n^3 - \sum_{k = 0}^{n - 1} k (2k + 1) = n^3 - 2 (S - n^2) - \frac{n(n - 1)}{2}$. Vậy $3S = n^3 + \frac32 n^2 + \frac12 n$, và $S = n (n + 1)(2n + 1)/6$.
:::

::: solution exr:bv-cantor-integrals
1. Theo tích phân từng phần, $m_1 = 1 \cdot c(1) - 0 - \int_0^1 c \, dx$. Tính đối xứng cho $\int_0^1 c(x) \, dx = \int_0^1 (1 - c(x)) \, dx$, nên $\int_0^1 c = \frac12$ và $m_1 = \frac12$.
2. Đây là trường hợp thứ nhất và trường hợp thứ ba của @eq:bv-cantor-equation cho điểm bất động $c = Tc$.
3. Trên $[\frac13, \frac23]$, hàm tích phân theo là hằng. Ánh xạ $\varphi(u) = u/3$ và phần 2 cho $\int_0^{1/3} x^2 \, dc = \int_0^1 \frac{u^2}{9} \, d\big( \tfrac12 c(u) \big) = \frac{1}{18} m_2$. Ánh xạ $\varphi(u) = \frac{2 + u}{3}$ cho $\int_{2/3}^1 x^2 \, dc = \frac{1}{18} \int_0^1 (2 + u)^2 \, dc = \frac{1}{18} (4 + 4 m_1 + m_2)$. Cộng lại, và thay $m_1 = \frac12$: $\frac{16}{18} m_2 = \frac{6}{18}$, nên $m_2 = \frac38$.
:::

::: solution exr:bv-compute
1. Các sai số được cho dưới đây.

| $n$ | $\theta = 0$ | $\theta = \frac12$ | $\theta = 1$ |
|---|---|---|---|
| $300$ | $-0.0075$ | $-0.0025$ | $0.0025$ |
| $3000$ | $-0.00075$ | $-0.00025$ | $0.00025$ |
| $30000$ | $-0.000075$ | $-0.000025$ | $0.000025$ |

Điểm $0$ là một điểm lưới. Bước nhảy $\frac12$ tại $0$ rơi vào mảnh $[-h, 0]$, có điểm đánh dấu $-(1 - \theta) h$ đóng góp sai số $-\frac12 (1 - \theta) h$. Phần mật độ là một tổng Riemann của $\frac12 x$ trên $[0, 1]$, với sai số $\frac12 (\theta - \frac12) h$. Tổng cộng là $(\theta - \frac34) h$.

2. Các điểm đánh dấu ở giữa cho $m_1 = 0.5$ sai khác không quá sai số làm tròn với mỗi $n = 3^k$, nhờ tính đối xứng của $c$. Với $m_2$, các tổng với điểm giữa là $0.374981$, $0.3749998$ và $0.374999997$. Các điểm đánh dấu bên trái và bên phải lệch khỏi $m_1$ một lượng $0.0062$, $0.00069$ và $0.000076$, gần với $\frac12 h$.
3. Các hiệu là $0.049167$, $0.0049917$ và $0.00049992$. Chúng nằm dưới $1/N$, gần với $1/(2N)$.
:::

::: solution exr:bv-lean
Định nghĩa của `LocallyBoundedVariationOn f s` là một hàm của `a`, `b` và các chứng minh của `a ∈ s` và `b ∈ s`. Với `s = Icc a b`, tập `s ∩ Icc a b` là `Icc a b`, và `Set.inter_self` bỏ đi phép giao.

```lean
import Mathlib

open Set

theorem monotone_bv (f : ℝ → ℝ) {a b : ℝ} (hab : a ≤ b)
    (hf : MonotoneOn f (Icc a b)) : BoundedVariationOn f (Icc a b) := by
  have h := hf.locallyBoundedVariationOn a b ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩
  rwa [inter_self] at h

theorem monotone_variation (f : ℝ → ℝ) {a b : ℝ} (hab : a ≤ b)
    (hf : MonotoneOn f (Icc a b)) :
    eVariationOn f (Icc a b) = ENNReal.ofReal (f b - f a) := by
  have h := hf.eVariationOn_eq (a := a) (b := b) ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩
  rwa [inter_self] at h

theorem lipschitz_bv (f : ℝ → ℝ) {C : NNReal} {a b : ℝ} (hab : a ≤ b)
    (hf : LipschitzOnWith C f (Icc a b)) : BoundedVariationOn f (Icc a b) := by
  have h := hf.locallyBoundedVariationOn a b ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩
  rwa [inter_self] at h
```
:::

::: solution exr:bv-jordan-minimal
1. Cho $x < y$. Với mỗi phân hoạch của $[x, y]$, $|\Delta f_i| \le \Delta g_i + \Delta h_i$, nên $V_x^y(f) \le (g(y) - g(x)) + (h(y) - h(x))$. Với $v(y) - v(x) = V_x^y(f)$ (@prop:bv-additive) và @eq:bv-jordan,
$$ \begin{aligned} p(y) - p(x) &= \tfrac12 \big( V_x^y(f) + f(y) - f(x) \big) \\ &\le \tfrac12 \big( (g(y) - g(x)) + (h(y) - h(x)) + (g(y) - g(x)) - (h(y) - h(x)) \big) , \end{aligned} $$
chính là $g(y) - g(x)$. Vậy $g - p$ tăng, và $h - n = g - p - f(a)$ cũng tăng.
2. Phần 1 với $x = a$ và $y = b$ cho $V_a^b(f) \le (g(b) - g(a)) + (h(b) - h(a))$. Cặp $(p, n)$ cho dấu bằng, vì $p(b) + n(b) = v(b)$ và $p(a) = n(a) = 0$.
:::

::: solution exr:bv-common-discontinuity
1. Cho $1$ nằm bên trong một mảnh $[x_{j-1}, x_j]$, với $x_{j-1} < 1 < x_j$. Khi đó $\Delta \alpha_j = 1$, các mảnh khác có $\Delta \alpha_i = 0$, và $S = f(t_j)$. Điểm đánh dấu $t_j = x_{j-1}$ cho $0$, và $t_j = x_j$ cho $1$. Các phân hoạch như vậy tồn tại với mọi đường kính, nên các tổng không có giới hạn.
2. Nếu $1 = x_j$, mảnh duy nhất có $\Delta \alpha_i \ne 0$ là $[x_{j-1}, 1]$, nơi $f = 0$. Vậy mỗi tổng bằng $0$.
3. Cho $\delta$ ứng với $\varepsilon$ trong @def:bv-rs-integral, và cho $P_\varepsilon$ có đường kính nhỏ hơn $\delta$. Mỗi phân hoạch mịn hơn $P_\varepsilon$ có đường kính nhỏ hơn $\delta$, nên các tổng của nó cách tích phân không quá $\varepsilon$.
:::

::: solution exr:bv-cantor-holder
1. Bằng quy nạp từ @eq:bv-cantor-equation, $c$ tăng một lượng $2^{-n}$ trên mỗi khoảng của $C_n$, và theo phần 2 của @prop:bv-cantor-function, nó là hằng trên các khe hở. Một khoảng $I$ có độ dài $3^{-n}$ gặp nhiều nhất hai khoảng của $C_n$, vì các khe hở giữa chúng có độ dài ít nhất $3^{-n}$. Vậy $c$ thay đổi nhiều nhất $2 \cdot 2^{-n}$ trên $I$.
2. Cho $0 < |x - y| \le 1$, và chọn $n \ge 0$ với $3^{-n-1} < |x - y| \le 3^{-n}$. Vì $3^s = 2$, phần 1 cho $|c(x) - c(y)| \le 2 \cdot 2^{-n} = 2 \cdot 2 \cdot (3^{-n-1})^s < 4 |x - y|^s$.
3. Số $3^{-n}$ có các chữ số tam phân $0$ ở $n$ vị trí đầu và $2$ sau đó, nên $c(3^{-n}) = 2^{-n} = (3^{-n})^s$. Một cận $K 3^{-nr}$ với $r > s$ nhỏ hơn $3^{-ns}$ khi $n$ lớn.
:::

::: solution exr:bv-helly-convergence
1. Với một phân hoạch cố định $P$, $V(\alpha, P) = \lim_n V(\alpha_n, P) \le M$.
2. Theo @prop:bv-rs-additive, $\int_a^b f \, d\beta - S(f, \beta, P, t) = \sum_i \int_{x_{i-1}}^{x_i} (f - f(t_i)) \, d\beta$. Trên mảnh thứ $i$, $|f - f(t_i)| \le \omega(\delta)$, nên phần 1 của @prop:bv-rs-bound chặn số hạng thứ $i$ bởi $\omega(\delta) V_{x_{i-1}}^{x_i}(\beta)$. Lấy tổng bằng @prop:bv-additive.
3. Cho $\varepsilon > 0$, và chọn $P$ với $\omega(\delta) M < \varepsilon$. Theo phần 2 và phần 1, $\int f \, d\alpha_n$ và $\int f \, d\alpha$ cách $S(f, \alpha_n, P, t)$ và $S(f, \alpha, P, t)$ không quá $\varepsilon$. Các tổng hữu hạn hội tụ khi $n \to \infty$, nên $\limsup_n \big| \int f \, d\alpha_n - \int f \, d\alpha \big| \le 2 \varepsilon$.
4. Đặt $\alpha_n(x) = -n^2 x$ trên $[0, \frac1n]$, $\alpha_n(x) = -n^2 (\frac2n - x)$ trên $[\frac1n, \frac2n]$ và $\alpha_n = 0$ trên $[\frac2n, 1]$. Khi đó $\alpha_n(x) \to 0$ với mọi $x$. Với $f(x) = x$, tách tại $\frac1n$ và $\frac2n$ cho $\int_0^1 x \, d\alpha_n = -n^2 \cdot \frac{1}{2n^2} + n^2 \cdot \frac{3}{2n^2} = 1$. Ở đây $V_0^1(\alpha_n) = 2n$.
:::

::: solution exr:bv-helly
1. Các giá trị $g_n(d)$ nằm trong $[0, M]$, nên @prop:asc-diagonal áp dụng được cho tập đếm được $D$. Giới hạn của các hàm tăng là hàm tăng, nên $\varphi$ tăng trên $D$.
2. Viết $(g_k)$ cho dãy con. Cho $x \in (a, b)$ là một điểm liên tục của $G$, và cho $d < x < d'$ với $d, d' \in D$. Khi đó $g_k(d) \le g_k(x) \le g_k(d')$, nên $\varphi(d) \le \liminf g_k(x) \le \limsup g_k(x) \le \varphi(d')$. Ở đây $\varphi(d) = G(d)$ và $\varphi(d') \le G(d')$. Khi $d \uparrow x$ và $d' \downarrow x$ qua $D$, cả hai cận đều dần tới $G(x)$. Các đầu mút $a$ và $b$ nằm trong $D$.
3. Hàm $G$ tăng, nên nó có nhiều nhất đếm được điểm gián đoạn. Tại các điểm này, các giá trị $g_k(x)$ bị chặn, và @prop:asc-diagonal cho một dãy con nữa cũng hội tụ tại đó.
4. Theo @thm:bv-jordan, $f_n = f_n(a) + p_n - n_n$ với $p_n$ và $n_n$ tăng và $0 \le p_n, n_n \le v_n(b) \le M$. Chọn một dãy con dọc theo đó $f_n(a)$ hội tụ, rồi một dãy con dọc theo đó $p_n$ hội tụ khắp nơi, rồi một dãy con dọc theo đó $n_n$ hội tụ khắp nơi. Dọc theo dãy con cuối, $f_n$ hội tụ tại mỗi điểm, và giới hạn $f$ có $V_a^b(f) \le M$ như trong phần 1 của @exr:bv-helly-convergence.
:::

::: solution exr:bv-riesz
1. Lựa chọn $f = 1$ cho $\gamma(b) - \gamma(a) = 0$. Cho $t \in [a, b)$ và $t + 1/n \le b$, và viết $h = h_{t, n}$. Tích phân $\int h \, d\gamma$ tồn tại theo @thm:bv-rs-exists, nên $\int \gamma \, dh$ tồn tại theo @thm:bv-parts, và ta có thể tính nó dọc theo các phân hoạch chứa $t$ và $t + 1/n$. Các mảnh nằm ngoài $[t, t + 1/n]$ đóng góp $0$, vì $h$ là hằng ở đó. Bên trong, $\Delta h_i = -n \Delta x_i$, nên tổng bằng $-n$ nhân một tổng Riemann của $\gamma$. Hàm $\gamma$ là hiệu của hai hàm tăng, nên nó khả tích Riemann (@thm:monotone-integrable), và $\int_a^b \gamma \, dh = -n \int_t^{t + 1/n} \gamma \, dx$. Với $h(a) = 1$ và $h(b) = 0$, @eq:bv-parts cho
$$ 0 = \int_a^b h \, d\gamma = -\gamma(a) + n \int_t^{t + 1/n} \gamma \, dx . $$
Khi $n \to \infty$, giá trị trung bình của $\gamma$ trên $[t, t + 1/n]$ dần tới $\gamma(t^+)$. Vậy $\gamma(t^+) = \gamma(a)$.
2. Đặt $\gamma = \alpha - \beta$. Khi đó $\gamma(a) = 0$ và $\gamma$ liên tục bên phải trên $(a, b)$, nên phần 1 cho $\gamma(t) = \gamma(t^+) = 0$ với $a < t < b$, và $\gamma(b) = \gamma(a) = 0$.
3. Cho $a < t < b$. Cận $|h_{s, n} - h_{t, n}| \le n |s - t|$ cho $\Lambda(h_{s, n}) \le \Lambda(h_{t, n}) + n |s - t| \Lambda(1)$. Vì $\alpha(s) \le \Lambda(h_{s, n})$, cho $s \downarrow t$ ta được $\alpha(t^+) \le \Lambda(h_{t, n})$ với mọi $n$, nên $\alpha(t^+) \le \alpha(t)$. Hàm số tăng, nên $\alpha(t^+) = \alpha(t)$.
4. Trong chứng minh của @thm:bv-riesz, cả $\alpha^+$ và $\alpha^-$ đều chuẩn hóa theo phần 3, nên $\alpha = \alpha^+ - \alpha^-$ chuẩn hóa, với $V_a^b(\alpha) = \lVert \Lambda \rVert$. Theo phần 2, nó là hàm tích phân theo chuẩn hóa duy nhất.
:::

::: solution exr:bv-young
1. Trên một mảnh $[x, y]$ có trung điểm $u$, tổng $S_{n+1}$ có các số hạng $f(x)(g(u) - g(x)) + f(u)(g(y) - g(u))$, và $S_n$ có số hạng $f(x)(g(y) - g(x))$. Hiệu là $(f(u) - f(x))(g(y) - g(u))$.
2. Mỗi số hạng trong $2^n$ số hạng nhiều nhất là $K 2^{-(n+1)\beta} \cdot K 2^{-(n+1)\eta} \le K^2 2^{-n(\beta + \eta)}$. Vậy $|S_{n+1} - S_n| \le K^2 2^{-n(\beta + \eta - 1)}$. Đây là một cận cấp số nhân với công bội nhỏ hơn $1$, nên $(S_n)$ là một dãy Cauchy.
3. Từ $f(x_{i-1}) \Delta f_i = \frac12 \big( f(x_i)^2 - f(x_{i-1})^2 \big) - \frac12 (\Delta f_i)^2$ ta được
$$ S_n = \tfrac12 \big( f(1)^2 - f(0)^2 \big) - \tfrac12 \sum_i (\Delta f_i)^2 , $$
và $\sum_i (\Delta f_i)^2 \le 2^n K^2 2^{-2n\beta} \to 0$ với $\beta > \frac12$.
4. Theo @exr:fs-takagi-modulus với $m = n$, mỗi $|\Delta T_i| \le (n + 1) 2^{-n}$. Vậy $\sum_i (\Delta T_i)^2 \le (n + 1)^2 2^{-n} \to 0$, và đẳng thức của phần 3 cho $S_n \to \frac12 (T(1)^2 - T(0)^2) = 0$, vì $T(0) = T(1) = 0$.
:::
