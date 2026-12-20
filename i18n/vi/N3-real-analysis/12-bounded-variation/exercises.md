---
title: Bài tập
source: content/N3-real-analysis/12-bounded-variation/exercises.md
source_hash: "01ae463d"
translator: agent
reviewed_by: ""
---

::: exercise exr:bv-variations {level=1}
Tìm biến phân toàn phần của mỗi hàm số.

1. $f(x) = \sin x + \cos x$ trên $[0, 2\pi]$.
2. Phần lẻ $f(x) = x - \lfloor x \rfloor$ trên $[0, 3]$.
3. Hàm dấu trên $[-1, 1]$, với giá trị $0$ tại $0$.
4. Hàm chỉ tiêu của tập các số hữu tỉ trên $[0, 1]$.
5. Hàm trên $[0, 1]$ với $f(1/n) = 1/n^2$ cho $n = 1, 2, 3, \dots$ và $f(x) = 0$ tại mọi điểm khác.
:::

::: exercise exr:bv-rs-examples {level=1}
Tính mỗi tích phân bằng @prop:bv-step-integrator, @prop:bv-smooth-integrator và tính tuyến tính theo hàm tích phân theo.

1. $\int_0^2 x^2 \, d(x^3)$.
2. $\int_0^3 x \, d(\lfloor x \rfloor + x)$.
3. $\int_{-1}^{1} e^x \, d|x|$.
4. $\int_0^2 x^2 \, d(x - \lfloor x \rfloor)$.
:::

::: exercise exr:bv-jumps-example {level=1}
1. Cho $f(x) = x$ trên $[0, 1)$, $f(1) = 2$ và $f(x) = x + 2$ trên $(1, 2]$. Tìm các bước nhảy của $f$, hàm bước nhảy $J$ của nó và phần liên tục $f - J$.
2. Cho $r_1, r_2, r_3, \dots$ là một cách liệt kê các số hữu tỉ trong $(0, 1]$, và đặt $f(x) = \sum_{k \colon r_k \le x} 2^{-k}$ trên $[0, 1]$. Chứng minh rằng $f$ tăng, $f$ nhảy một lượng $2^{-k}$ tại $r_k$, và $f$ liên tục tại mỗi điểm vô tỉ. Tìm $f - J$.
:::

::: exercise exr:bv-algebra {level=1}
Cho $f, g \in BV[a, b]$.

1. Chứng minh rằng $V_a^b(f g) \le \lVert f \rVert_\infty V_a^b(g) + \lVert g \rVert_\infty V_a^b(f)$, nên $f g \in BV[a, b]$.
2. Cho $|g(x)| \ge m > 0$ với mọi $x$. Chứng minh rằng $V_a^b(1/g) \le V_a^b(g)/m^2$.
3. Chứng minh rằng $\max(f, g) \in BV[a, b]$. Gợi ý: $\max(f, g) = \frac12 (f + g + |f - g|)$.
4. Chứng minh rằng hàm $x \sin(1/x)$ của @ex:bv-xsin là giới hạn đều của các hàm trong $BV[0, 1]$. Vậy $BV[0, 1]$ không đóng trong $C[0, 1]$.
:::

::: exercise exr:bv-lipschitz-composition {level=2}
1. Cho $f \in BV[a, b]$, và cho $\varphi$ là Lipschitz với hằng số $L$ trên một khoảng chứa các giá trị của $f$. Chứng minh rằng $V_a^b(\varphi \circ f) \le L \, V_a^b(f)$. Suy ra rằng $|f|$ và $f^2$ có biến phân bị chặn.
2. Cho $f(x) = x^2 \sin(1/x^2)$ với $x \ne 0$ và $f(0) = 0$. Chứng minh rằng $f$ khả vi tại mỗi điểm của $[0, 1]$, nhưng $f \notin BV[0, 1]$.
3. Cho $g(x) = x^2 \sin^2(1/x)$ với $x \ne 0$ và $g(0) = 0$, và cho $h(y) = \sqrt{y}$. Chứng minh rằng $g$ và $h$ có biến phân bị chặn trên $[0, 1]$, nhưng $h \circ g$ thì không.
:::

::: exercise exr:bv-jordan-examples {level=2}
Tìm hàm biến phân $v$ và các hàm $p$ và $n$ của @eq:bv-jordan cho mỗi hàm số.

1. $f(x) = |x|$ trên $[-1, 1]$.
2. $f(x) = x^3 - 3x$ trên $[-2, 2]$.
3. Hàm trên $[-1, 1]$ với $f(0) = 1$ và $f(x) = 0$ với $x \ne 0$. Các hàm $p$ và $n$ có liên tục không?
:::

::: exercise exr:bv-power-sine {level=2}
Cho $a > 0$, và đặt $f_a(x) = x^a \sin(1/x)$ với $0 < x \le 1$ và $f_a(0) = 0$.

1. Chứng minh rằng $f_a \notin BV[0, 1]$ với $a \le 1$.
2. Chứng minh rằng $V_0^1(f_a) \le 2 + 1/(a - 1)$ với $a > 1$. Gợi ý: chặn $\int_\varepsilon^1 |f_a'| \, dx$.
3. Chứng minh rằng $f_a$ không Lipschitz trên $[0, 1]$ với $1 < a < 2$. Vậy lớp $BV$ lớn hơn lớp các hàm Lipschitz, ngay cả trong số các hàm khả vi trên $(0, 1]$.
:::

::: exercise exr:bv-floor-integral {level=2}
Cho $n \ge 1$ là một số nguyên.

1. Chứng minh rằng $\int_0^n x \, d\lfloor x \rfloor = n (n + 1)/2$.
2. Dùng @eq:bv-parts để suy ra $\int_0^n \lfloor x \rfloor \, dx = n (n - 1)/2$, và kiểm tra điều này trực tiếp.
3. Tính $\int_0^n x^2 \, d\lfloor x \rfloor$ theo hai cách, một lần bằng @prop:bv-step-integrator và một lần bằng @eq:bv-parts, và suy ra $\sum_{k = 1}^{n} k^2 = n (n + 1)(2n + 1)/6$.
:::

::: exercise exr:bv-cantor-integrals {level=2}
Cho $c$ là hàm Cantor, và đặt $m_k = \int_0^1 x^k \, dc$.

1. Chứng minh rằng $m_1 = \frac12$, bằng @eq:bv-parts và tính đối xứng $c(1 - x) = 1 - c(x)$ của @chk:bv-jumps.
2. Chứng minh rằng $c(x/3) = c(x)/2$ và $c(\frac23 + \frac{x}{3}) = \frac12 + \frac12 c(x)$ với $x \in [0, 1]$.
3. Chia $[0, 1]$ thành ba phần bằng nhau, và dùng @prop:bv-change-variables để chứng minh rằng $m_2 = \frac{1}{18} m_2 + \frac{1}{18} (4 + 4 m_1 + m_2)$. Suy ra $m_2 = \frac38$.
:::

::: exercise exr:bv-compute {level=2 compute=true}
Dùng chương trình `stieltjes` của @alg:bv-rs-sum, hoặc tự viết chương trình của bạn.

1. Với hàm phân phối $F$ của @ex:bv-mixed-distribution trên $[-1, 2]$, tính các tổng cho $\int x \, dF$ với $n = 300, 3000, 30000$ mảnh bằng nhau và các điểm đánh dấu $t_i = x_{i-1} + \theta (x_i - x_{i-1})$ với $\theta = 0, \frac12, 1$. Chứng minh rằng sai số là $(\theta - \frac34) h$ với $h = 3/n$.
2. Tính hàm Cantor từ các chữ số (phần 3 của @prop:bv-cantor-function), và tính các tổng cho $m_1$ và $m_2$ của @exr:bv-cantor-integrals với $n = 3^4, 3^6, 3^8$ mảnh bằng nhau. Những điểm đánh dấu nào cho đúng $m_1$?
3. Tính $H_N - \ln N - \gamma$ với $N = 10, 100, 1000$, với $\gamma = 0.5772156649$, và so sánh nó với cận $1/N$ của @ex:bv-harmonic.
:::

::: exercise exr:bv-lean {level=2 lean=true}
Trong Mathlib, biến phân của `f` trên một tập `s` là `eVariationOn f s`, với giá trị trong $[0, \infty]$, và `BoundedVariationOn f s` có nghĩa là `eVariationOn f s ≠ ∞`. Hãy phát biểu và chứng minh trong Lean:

1. một hàm đơn điệu trên $[a, b]$ có biến phân bị chặn trên $[a, b]$;
2. biến phân của nó là `ENNReal.ofReal (f b - f a)`;
3. một hàm Lipschitz trên $[a, b]$ có biến phân bị chặn trên $[a, b]$.

Dùng `MonotoneOn.locallyBoundedVariationOn`, `MonotoneOn.eVariationOn_eq` và `LipschitzOnWith.locallyBoundedVariationOn`, cùng với định nghĩa của `LocallyBoundedVariationOn`.
:::

::: lean exr:bv-lean
:::

::: exercise exr:bv-jordan-minimal {level=3}
Cho $f \in BV[a, b]$ với các hàm $p$ và $n$ của @thm:bv-jordan. Cho $f = g - h$ với $g$ và $h$ tăng.

1. Chứng minh rằng $g - p$ và $h - n$ tăng. Gợi ý: với $x < y$, so sánh $V_x^y(f)$ với $(g(y) - g(x)) + (h(y) - h(x))$.
2. Suy ra rằng $V_a^b(f)$ là giá trị nhỏ nhất của $\big( g(b) - g(a) \big) + \big( h(b) - h(a) \big)$ trên mọi cặp như vậy.
:::

::: exercise exr:bv-common-discontinuity {level=3}
Trên $[0, 2]$, cho $f = 0$ trên $[0, 1]$ và $f = 1$ trên $(1, 2]$, và cho $\alpha = 0$ trên $[0, 1)$ và $\alpha = 1$ trên $[1, 2]$.

1. Chứng minh rằng $\int_0^2 f \, d\alpha$ không tồn tại theo nghĩa của @def:bv-rs-integral.
2. Chứng minh rằng $S(f, \alpha, P, t) = 0$ với mọi phân hoạch $P$ chứa điểm $1$ và mọi cách chọn điểm đánh dấu. Vậy tích phân tồn tại và bằng $0$ nếu các phân hoạch trở nên mịn hơn bằng cách làm mịn.
3. Chứng minh rằng nếu tích phân tồn tại theo nghĩa của @def:bv-rs-integral, thì nó tồn tại với cùng giá trị theo nghĩa làm mịn.
:::

::: exercise exr:bv-cantor-holder {level=3}
Cho $c$ là hàm Cantor, và đặt $s = \ln 2 / \ln 3$.

1. Chứng minh rằng $c$ tăng một lượng $2^{-n}$ trên mỗi khoảng trong $2^n$ khoảng của $C_n$, và $c$ thay đổi nhiều nhất $2 \cdot 2^{-n}$ trên mỗi khoảng có độ dài $3^{-n}$.
2. Suy ra rằng $|c(x) - c(y)| \le 4 |x - y|^s$ với mọi $x, y \in [0, 1]$.
3. Chứng minh rằng không có cận $|c(x) - c(y)| \le K |x - y|^r$ nào với $r > s$ đúng với mọi $x, y$. Gợi ý: $c(3^{-n})$.
:::

::: exercise exr:bv-helly-convergence {level=3}
Cho $\alpha_n, \alpha \colon [a, b] \to \mathbb{R}$ với $V_a^b(\alpha_n) \le M$ với mọi $n$, và cho $\alpha_n(x) \to \alpha(x)$ với mọi $x$.

1. Chứng minh rằng $V_a^b(\alpha) \le M$.
2. Cho $f$ liên tục, và cho $P$ là một phân hoạch có đường kính $\delta$ với các điểm đánh dấu $t$. Chứng minh rằng $\big| \int_a^b f \, d\beta - S(f, \beta, P, t) \big| \le \omega(\delta) V_a^b(\beta)$ với mọi $\beta \in BV[a, b]$, trong đó $\omega$ là môđun liên tục của $f$.
3. Suy ra rằng $\int_a^b f \, d\alpha_n \to \int_a^b f \, d\alpha$ với mọi $f \in C[a, b]$.
4. Chứng minh rằng cận trên các biến phân là cần thiết: tìm $\alpha_n \to 0$ từng điểm trên $[0, 1]$ và một hàm liên tục $f$ với $\int_0^1 f \, d\alpha_n = 1$ với mọi $n$.
:::

::: exercise exr:bv-helly {level=3}
Chứng minh định lý chọn Helly: nếu $|f_n(a)| \le M$ và $V_a^b(f_n) \le M$ với mọi $n$, thì có một dãy con của $(f_n)$ hội tụ tại mỗi điểm của $[a, b]$ tới một hàm $f$ với $V_a^b(f) \le M$.

1. Cho $g_n$ tăng với $0 \le g_n \le M$. Dùng @prop:asc-diagonal để tìm một dãy con hội tụ tại mỗi điểm của $D = (\mathbb{Q} \cap [a, b]) \cup \{a, b\}$, tới một hàm tăng $\varphi$ trên $D$.
2. Đặt $G(x) = \sup \{ \varphi(d) : d \in D, d \le x \}$. Chứng minh rằng dãy con hội tụ tới $G(x)$ tại mỗi điểm $x$ mà $G$ liên tục.
3. Dùng @prop:monotone-discontinuities-countable và lập luận đường chéo một lần nữa để có hội tụ tại mọi điểm.
4. Chứng minh định lý bằng @thm:bv-jordan.
:::

::: exercise exr:bv-riesz {level=4 source=riesz1909}
Bài tập này làm cho hàm tích phân theo của @thm:bv-riesz là duy nhất. Gọi $\alpha \in BV[a, b]$ là chuẩn hóa nếu $\alpha(a) = 0$ và $\alpha$ liên tục bên phải tại mỗi điểm của $(a, b)$.

1. Cho $\gamma \in BV[a, b]$ với $\int_a^b f \, d\gamma = 0$ với mọi $f \in C[a, b]$. Chứng minh rằng $\gamma(b) = \gamma(a)$, và $\gamma(t^+) = \gamma(a)$ với mọi $t \in [a, b)$. Gợi ý: áp dụng @eq:bv-parts cho các hàm $h_{t, n}$ của @eq:bv-riesz-ramp, và chứng minh rằng $\int_a^b \gamma \, dh_{t, n} = -n \int_t^{t + 1/n} \gamma \, dx$.
2. Suy ra rằng hai hàm tích phân theo chuẩn hóa cho cùng một phiếm hàm thì bằng nhau.
3. Chứng minh rằng hàm $\alpha$ của @prop:bv-riesz-positive là chuẩn hóa.
4. Suy ra rằng mỗi phiếm hàm tuyến tính bị chặn $\Lambda$ trên $C[a, b]$ có đúng một hàm tích phân theo chuẩn hóa $\alpha$, và $V_a^b(\alpha) = \lVert \Lambda \rVert$.
:::

::: exercise exr:bv-young {level=4 source=young1936}
L. C. Young đã mở rộng tích phân cho một số hàm tích phân theo không có biến phân bị chặn. Cho $f, g \colon [0, 1] \to \mathbb{R}$ thỏa mãn $|f(x) - f(y)| \le K |x - y|^\beta$ và $|g(x) - g(y)| \le K |x - y|^\eta$ với $\beta + \eta > 1$. Đặt $x_i = i 2^{-n}$, và đặt $S_n = \sum_{i = 1}^{2^n} f(x_{i-1}) \big( g(x_i) - g(x_{i-1}) \big)$.

1. Chứng minh rằng $S_{n+1} - S_n = \sum_{i} \big( f(u_i) - f(x_{i-1}) \big) \big( g(x_i) - g(u_i) \big)$, trong đó $u_i$ là trung điểm của $[x_{i-1}, x_i]$.
2. Suy ra rằng $|S_{n+1} - S_n| \le K^2 2^{-n(\beta + \eta - 1)}$, và $S_n$ hội tụ.
3. Cho $f = g$ và $\beta > \frac12$. Chứng minh rằng $S_n \to \frac12 \big( f(1)^2 - f(0)^2 \big)$.
4. Cho $T$ là hàm Takagi (@def:fs-takagi). Dùng @exr:fs-takagi-modulus để chứng minh rằng các tổng $S_n$ với $f = g = T$ hội tụ tới $0$.
:::
