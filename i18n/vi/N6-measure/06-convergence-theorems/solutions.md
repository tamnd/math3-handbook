---
title: Lời giải
source: content/N6-measure/06-convergence-theorems/solutions.md
source_hash: "3e42b263"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mct-escape
1. Mỗi $x$ nằm trong $[n, 2n]$ chỉ khi $\frac{x}{2} \le n \le x$, nên $f_n(x) = 0$ khi $n > x$ và $\int \lim_n f_n = 0$. Nhưng $\int f_n = n \to \infty$. Hàm bao nhỏ nhất là $\sup_n f_n = \mathbf{1}_{[1, \infty)}$, vì mọi $x \ge 1$ nằm trong $[n, 2n]$ với $n = \lfloor x \rfloor$.
2. Không. Với mọi $n$, $\sup_{(0, 1]} |t_n - 0| = n$, số này không dần tới $0$.
3. $\int f_n = n^2 \cdot \frac1n = n \to \infty$, trong khi $f_n \to 0$ tại mọi điểm. Khối lượng đi lên trên, như với các gai, và nó tăng không bị chặn.
:::

::: answer chk:mct-monotone
1. $x^{-1/3} > n$ đúng khi $x < n^{-3}$. Vậy tích phân là $n \cdot n^{-3} + \int_{n^{-3}}^1 x^{-1/3} \, dx = n^{-2} + \frac32 (1 - n^{-2}) = \frac32 - \frac{1}{2n^2}$, và giới hạn là $\frac32 = \int_0^1 x^{-1/3} \, dx$.
2. Nó cho $\psi_k \le \psi_{k + 1}$: mỗi số hạng $\varphi_{n, k}$ của cực đại $\psi_k$ không vượt quá số hạng $\varphi_{n, k + 1}$ của $\psi_{k + 1}$. Nếu không có điều này thì các $\psi_k$ không nhất thiết tăng, và @thm:lint-simple-increasing không áp dụng được.
3. $\nu([\frac12, 3]) = \int_{[1/2, 3]} 2 \cdot \mathbf{1}_{[0, 1]} \, dm = 2 \cdot \frac12 = 1$, và $\int x \, d\nu = \int_0^1 2x \, dx = 1$ theo @eq:mct-density.
:::

::: answer chk:mct-fatou
1. $\liminf_n f_n = \min(\mathbf{1}_{[0, 1]}, 2 \cdot \mathbf{1}_{[0, 1/2]}) = \mathbf{1}_{[0, 1/2]}$, với tích phân $\frac12$. Mọi $\int f_n = 1$. Vậy @eq:mct-fatou thành $\frac12 \le 1$.
2. $g_k = \inf_{n \ge k} f_n$ là cận dưới đúng của một dãy các hàm đo được, và @thm:mfn-limits làm cho nó đo được. Giới hạn của $f_n$ không nhất thiết tồn tại, nhưng cận dưới đúng thì luôn tồn tại.
3. $f_n = n^2 \mathbf{1}_{(0, 1/n)}$ trên $\mathbb{R}$. Tại $x \le 0$ mọi $f_n(x) = 0$, và tại $x > 0$, $f_n(x) = 0$ khi $\frac1n \le x$. Tích phân của nó là $n$.
:::

::: answer chk:mct-dominated
1. Vì $2nx \le 1 + n^2 x^2$, các hàm không vượt quá $\frac12$, một hàm bao khả tích trên $[0, 1]$. Với $x > 0$ chúng dần tới $0$. Vậy giới hạn là $0$. Kiểm tra lại: tích phân bằng $\frac{\ln(1 + n^2)}{2n} \to 0$.
2. Nếu $\int 2g = \infty$, bất đẳng thức thành $\infty \le \infty - \limsup_n \int |f_n - f|$, điều này không nói gì, và $\infty - \infty$ không có nghĩa.
3. Có: $m([0, 1]) = 1$, $|x^n| \le 1$, và $x^n \to 0$ với $x < 1$, nên hầu khắp nơi. Giới hạn của $\int_0^1 x^n \, dx = \frac{1}{n + 1}$ là $0$.
:::

::: answer chk:mct-parameter
1. $\partial_t e^{tx} = x e^{tx}$, và với $|t| < 1$ nó có hàm bao $e$ trên $[0, 1]$. Vậy $F'(0) = \int_0^1 x \, dx = \frac12$. Từ công thức, $F(t) = \frac{e^t - 1}{t} = 1 + \frac{t}{2} + \frac{t^2}{6} + \cdots$, nên $F'(0) = \frac12$.
2. Một hàm bao cho mọi $t > 0$ phải không nhỏ hơn $\sup_{t > 0} e^{-tx} |\sin x| = |\sin x|$, hàm này không khả tích trên $(0, \infty)$.
3. $F(t) = t$ với $t \in [0, 1]$, hàm này liên tục. Tại $t_0 = \frac12$, ánh xạ $t \mapsto \mathbf{1}_{[0, t]}(x)$ liên tục với mọi $x \ne \frac12$, nên hầu khắp nơi, và hằng số $1$ là một hàm bao khả tích trên $[0, 1]$. Vậy định lý áp dụng được.
:::

::: answer chk:mct-uniform-integrability
1. Với $M < 1$, $\tau(M) = \sup_A \mu(A) = \mu(X)$. Với $M \ge 1$, $\{\mathbf{1}_A > M\} = \varnothing$, nên $\tau(M) = 0$. Họ này khả tích đều.
2. Có. $\int (n \mathbf{1}_{(0, 1/n^2)})^2 = n^2 \cdot \frac{1}{n^2} = 1$ với mọi $n$, nên $\tau(M) \le \frac1M$ theo sự kiện thứ hai.
3. Ở đây $m([0, \infty)) = \infty$, nên hằng số $2M$ không phải là một hàm bao khả tích. Thật vậy, với $M \ge 1$, $\varphi_M(w_n) = w_n$ và $\int |\varphi_M(w_n) - 0| = 1$ với mọi $n$.
:::

::: answer chk:mct-series
1. Ở đây $\int_0^1 \frac{x^k}{k^2} \, dx = \frac{1}{k^2 (k + 1)}$, và các số này có tổng hữu hạn. Vậy tích phân là $\sum_{k \ge 1} \frac{(-1)^k}{k^2 (k + 1)}$.
2. Chặn $\frac{1}{N (N + 1)^N}$ xấp xỉ $2.9 \cdot 10^{-9}$ với $N = 8$ và $1.1 \cdot 10^{-10}$ với $N = 9$. Vậy cần $N = 9$ số hạng.
3. $\sum_n \frac1n = \infty$. Một điểm $x > 0$ nằm trong $[0, \frac1n]$ chỉ khi $n \le \frac1x$, và $0$ nằm trong tất cả các tập. Vậy $\limsup_n A_n = \{0\}$, với độ đo $0$. Một tổng phân kỳ không buộc $\limsup_n A_n$ phải lớn.
:::

::: answer chk:mct-link-p1
1. Hội tụ bị chặn, với hàm bao $|X|$: $|X_n| \le |X|$, và $X_n \to X$ tại mọi kết cục.
2. $\mathbb{E}[N] = 6$ và $\mu = \frac72$, nên trung bình của tổng là $21$. Các lần gieo xúc xắc độc lập và $N$ là một thời điểm dừng.
3. Ở đó $\{N \ge 2\} = \{X_2 = 1\}$. Biến cố này không độc lập với $X_2$.
:::

## Bài tập

::: solution exr:mct-hypotheses
1. Các hàm tăng tới $\mathbf{1}_{[0, \infty)}$, và $\int f_n = n \to \infty = \int f$. Định lý hội tụ đơn điệu áp dụng được. Định lý hội tụ bị chặn thì không: hàm bao nhỏ nhất là $\mathbf{1}_{[0, \infty)}$, hàm này không khả tích.
2. $x^n \to 0$ với $x < 1$, nên $f = 0$ hầu khắp nơi, và $\int_0^1 x^n \, dx = \frac{1}{n + 1} \to 0$. Hằng số $1$ là một hàm bao khả tích trên $[0, 1]$, nên định lý hội tụ bị chặn áp dụng được. Dãy giảm, nên định lý hội tụ đơn điệu như đã phát biểu không áp dụng được, nhưng @exr:mct-decreasing thì áp dụng được.
3. $e^{-nx} \to 0$ với $x > 0$, nên $f = 0$ hầu khắp nơi, và $\int_0^\infty e^{-nx} \, dx = \frac1n \to 0$. Hàm bao $e^{-x}$ khả tích, nên định lý hội tụ bị chặn áp dụng được. Một lần nữa dãy giảm.
:::

::: solution exr:mct-nxn
$\int_0^1 n x^n \, dx = \frac{n}{n + 1} \to 1$. Với $x < 1$, $n x^n \to 0$, nên giới hạn bằng $0$ hầu khắp nơi. Khối lượng dồn về điểm $1$, như một cái gai. Với $x$ gần $1$, với $n = \lfloor \frac{1}{1 - x} \rfloor$, ta được $n x^n \ge \frac{c}{1 - x}$ với một hằng số $c > 0$, vì $x^n \ge x^{1/(1-x)} \to e^{-1}$. Vậy $\sup_n n x^n \ge \frac{c}{1 - x}$ gần $1$, và tích phân của nó vô hạn.
:::

::: solution exr:mct-decreasing
Vì $\int f_1 < \infty$, $f_1$ hữu hạn hầu khắp nơi (@prop:lint-finite-ae). Bên ngoài tập không này, $g_n = f_1 - f_n$ xác định, $0 \le g_1 \le g_2 \le \cdots$, và $g_n \to f_1 - f$. Theo @thm:mct-monotone, $\int (f_1 - f_n) \to \int (f_1 - f)$. Mọi tích phân này đều hữu hạn, và $\int (f_1 - f_n) = \int f_1 - \int f_n$ theo @thm:lint-additive, và tương tự với $f$. Lấy $\int f_1$ trừ đi: $\int f_n \to \int f$. Với $f_n = \mathbf{1}_{[n, \infty)}$ giới hạn là $0$, nhưng mọi $\int f_n = \infty$.
:::

::: solution exr:mct-dct-example
Cho $f_n(x) = (1 + \frac{x}{n})^{-n} \sin \frac{x}{n}$ trên $[0, \infty)$. Với $n \ge 2$, $(1 + \frac{x}{n})^n \ge (1 + \frac{x}{2})^2$, nên $|f_n(x)| \le (1 + \frac{x}{2})^{-2}$, hàm này có tích phân $2$. Với mỗi $x$, $\sin \frac{x}{n} \to 0$ và thừa số đầu không vượt quá $1$, nên $f_n(x) \to 0$. Theo @thm:mct-dominated giới hạn là $0$.
:::

::: solution exr:mct-gaussian-derivative
$\partial_t e^{-t x^2} = -x^2 e^{-t x^2}$, và với $t > \delta$ nó có hàm bao $x^2 e^{-\delta x^2}$, hàm này khả tích trên $[0, \infty)$. Theo @thm:mct-parameter-derivative trên $(\delta, \infty)$, với mọi $\delta > 0$,
$$ -\int_0^\infty x^2 e^{-t x^2} \, dx = F'(t) = -\frac{\sqrt \pi}{4} t^{-3/2} . $$
Tại $t = 1$, $\int_0^\infty x^2 e^{-x^2} \, dx = \frac{\sqrt \pi}{4} \approx 0.4431$. Lấy đạo hàm thêm một lần, với hàm bao $x^4 e^{-\delta x^2}$: $\int_0^\infty x^4 e^{-t x^2} \, dx = \frac{3 \sqrt \pi}{8} t^{-5/2}$, nên tại $t = 1$ nó bằng $\frac{3 \sqrt \pi}{8} \approx 0.6647$.
:::

::: solution exr:mct-fatou-strict
Tại mỗi $x$, $f_n(x)$ nhận giá trị $1$ với vô hạn $n$, và không bao giờ nhỏ hơn. Vậy $\liminf_n f_n = 1$, với tích phân $1$, trong khi mọi $\int f_n = \frac32$. Vậy $1 < \frac32$. Với câu hỏi thứ hai, lấy $f_n = 1 + n^2 \mathbf{1}_{(0, 1/n)}$ trên $[0, 1]$. Khi đó $\liminf_n f_n = 1$ tại mọi điểm, và $\int f_n = 1 + n \to \infty$.
:::

::: solution exr:mct-density-chain
Với $A$ đo được, @eq:mct-density cho $\nu$ với $f = h \mathbf{1}_A \ge 0$ cho $\rho(A) = \int_A h \, d\nu = \int h \mathbf{1}_A g \, d\mu = \int_A hg \, d\mu$. Vậy $\rho = (hg) \cdot \mu$. Trong ví dụ, $\rho([0, \frac12]) = \int_0^{1/2} 2x \, dx = \frac14$.
:::

::: solution exr:mct-series-limit
Trên $\mathbb{N}$ với độ đo đếm, một hàm là một dãy, và tích phân của nó là tổng của nó (@prop:lint-counting). Các hàm $k \mapsto a_{n, k}$ dần tới $k \mapsto a_k$ tại mọi điểm, với hàm bao $k \mapsto b_k$, hàm này khả tích vì $\sum_k b_k < \infty$. Vậy @thm:mct-dominated cho $\sum_k a_{n, k} \to \sum_k a_k$.

Với ví dụ, cho $a_{n, k} = \binom{n}{k} n^{-k}$ khi $k \le n$ và $0$ khi $k > n$. Khi đó
$$ a_{n, k} = \frac{1}{k!} \cdot \frac{n}{n} \cdot \frac{n - 1}{n} \cdots \frac{n - k + 1}{n} , $$
nên $0 \le a_{n, k} \le \frac{1}{k!}$ và $a_{n, k} \to \frac{1}{k!}$. Với $b_k = \frac{1}{k!}$, các tổng $\sum_k a_{n, k} = (1 + \frac1n)^n$ dần tới $\sum_k \frac{1}{k!} = e$.
:::

::: solution exr:mct-second-dream
Trên $(0, 1]$, $x^x = e^{x \ln x} = \sum_{k \ge 0} \frac{(x \ln x)^k}{k!}$. Như trong chứng minh của @prop:mct-sophomore, $\int_0^1 \frac{|x \ln x|^k}{k!} \, dx = \frac{1}{(k + 1)^{k + 1}}$, và các số này có tổng hữu hạn. Theo @cor:mct-series-signed, vì $(x \ln x)^k = (-1)^k |x \ln x|^k$,
$$ \int_0^1 x^x \, dx = \sum_{k \ge 0} \frac{(-1)^k}{(k + 1)^{k + 1}} = \sum_{n \ge 1} \frac{(-1)^{n + 1}}{n^n} . $$
Các số hạng giảm về $0$ theo giá trị tuyệt đối, nên sai số sau $N$ số hạng không vượt quá số hạng kế tiếp $(N + 1)^{-(N + 1)}$. Với $N = 8$ nó bằng $9^{-9} \approx 2.6 \cdot 10^{-9}$, và với $N = 9$ nó bằng $10^{-10}$. Tổng riêng là $0.7834305082$ với $N = 8$ và $0.7834305108$ với $N = 9$, nên $\int_0^1 x^x \, dx = 0.78343051$ tới tám chữ số.
:::

::: solution exr:mct-lean
Mathlib phát biểu bổ đề cho mọi độ đo, với tổng các độ đo nằm trong $[0, \infty]$.

```lean
import Mathlib.MeasureTheory.Measure.Basic
import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli

open MeasureTheory Filter ENNReal

theorem borel_cantelli_one {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (s : ℕ → Set α) (hs : ∑' i, μ (s i) ≠ ∞) :
    μ (limsup s atTop) = 0 :=
  measure_limsup_atTop_eq_zero hs
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:mct-sinc-limit
1. Tích phân từng phần cho
$$ \int_R^S h(x) \sin x \, dx = h(R) \cos R - h(S) \cos S + \int_R^S h'(x) \cos x \, dx . $$
Vì $h' \le 0$, tích phân cuối có giá trị tuyệt đối không vượt quá $\int_R^S |h'| = h(R) - h(S)$. Vậy toàn bộ không vượt quá $h(R) + h(S) + h(R) - h(S) = 2 h(R)$.
2. Với $h(x) = \frac1x$, phần 1 cho $\big| \int_R^S \frac{\sin x}{x} \, dx \big| \le \frac2R$ với $S > R$. Vậy các tích phân trên $(0, R]$ tạo thành một họ Cauchy khi $R \to \infty$, và $I$ tồn tại, với $\big| I - \int_0^R \frac{\sin x}{x} \, dx \big| \le \frac2R$. Với $h(x) = \frac{e^{-tx}}{x}$, hàm này giảm và có $h(R) \le \frac1R$, phần 1 cho $\big| \int_R^S e^{-tx} \frac{\sin x}{x} \, dx \big| \le \frac2R$. Cho $S \to \infty$. Tích phân của @eq:mct-sinc-laplace hội tụ tuyệt đối, nên các tích phân trên $(0, S]$ dần tới $F(t)$, và ta được chặn cần tìm.
3. Trên $(0, R]$, các hàm $e^{-tx} \frac{\sin x}{x}$ dần tới $\frac{\sin x}{x}$ khi $t \to 0$, với hàm bao $1$ trên một tập có độ đo hữu hạn. Theo @cor:mct-bounded, áp dụng dọc theo một dãy bất kỳ $t_n \to 0$, các tích phân hội tụ. Vậy, với mọi $R$,
$$ \limsup_{t \to 0} |F(t) - I| \le \frac2R + 0 + \frac2R . $$
Do đó $F(t) \to I$. Nhưng $F(t) = \frac{\pi}{2} - \arctan t \to \frac{\pi}{2}$. Vậy $I = \frac{\pi}{2}$.
:::

::: solution exr:mct-vitali-converse
Cho $\varepsilon > 0$. Chọn $N$ với $\int |f_n - f| < \varepsilon$ khi $n > N$. Hữu hạn hàm $f, f_1, \dots, f_N$ đều khả tích. Theo @thm:lint-absolute-continuity có $\delta > 0$ với $\int_A |g| < \varepsilon$ mỗi khi $\mu(A) < \delta$, với mỗi hàm $g$ trong $N + 1$ hàm này. Các tích phân $\int |f_n|$ bị chặn bởi một số $C$, vì $\int |f_n| \le \int |f| + \int |f_n - f|$. Theo @prop:lint-markov, $\mu(\{|f_n| > M\}) \le \frac{C}{M} < \delta$ khi $M > \frac{C}{\delta}$. Khi đó, với $n \le N$, $\int_{\{|f_n| > M\}} |f_n| < \varepsilon$. Với $n > N$, với $A = \{|f_n| > M\}$,
$$ \int_A |f_n| \le \int_A |f_n - f| + \int_A |f| < \varepsilon + \varepsilon . $$
Vậy $\tau(M) \le 2\varepsilon$ với mọi $M > \frac{C}{\delta}$.
:::

::: solution exr:mct-ui-equivalent
Cho $\mathcal{F}$ khả tích đều. Phần 1 là sự kiện thứ ba của @sec:mct-uniform-integrability. Với phần 2, chọn $M$ với $\tau(M) < \frac{\varepsilon}{2}$ và đặt $\delta = \frac{\varepsilon}{2M}$. Nếu $\mu(A) < \delta$, thì
$$ \int_A |f| \le \int_{A \cap \{|f| \le M\}} |f| + \int_{\{|f| > M\}} |f| \le M \mu(A) + \tau(M) < \varepsilon . $$
Ngược lại, cho phần 1 và phần 2 đúng, với $\int |f| \le C$ với mọi $f \in \mathcal{F}$. Cho trước $\varepsilon$, lấy $\delta$ từ phần 2. Theo @prop:lint-markov, $\mu(\{|f| > M\}) \le \frac{C}{M} < \delta$ khi $M > \frac{C}{\delta}$ và với mọi $f$. Vậy $\int_{\{|f| > M\}} |f| < \varepsilon$ với mọi $f$, và $\tau(M) \le \varepsilon$.
:::

::: solution exr:mct-densities-converge
Vì $(f - f_n)^+ \le f$, $f$ khả tích, và $(f - f_n)^+ \to 0$ hầu khắp nơi, @thm:mct-dominated cho $\int (f - f_n)^+ \to 0$. Với một số thực $y$, $|y| = 2 y^+ - y$, nên $|f_n - f| = 2 (f - f_n)^+ - (f - f_n)$, và
$$ \int |f_n - f| = 2 \int (f - f_n)^+ + \int f_n - \int f \to 0 + 0 . $$
Các gai có $\int t_n = 1$ nhưng giới hạn $0$ có tích phân $0$, nên $\int f_n \to \int f$ không đúng ở đó. Điều kiện $\int f_n \to \int f$ chính là điều ngăn khối lượng thoát đi.
:::

::: solution exr:mct-levi
Cho $G = \sum_k g_k$. Theo @prop:mct-series, $\int G = \sum_k \int g_k < \infty$. Vậy $G$ khả tích, và nó hữu hạn hầu khắp nơi theo @prop:lint-finite-ae.

Với phần thứ hai, cho $g_k = \frac1k \mathbf{1}_{[0, 1]}$. Khi đó $\int g_k = \frac1k \to 0$, nhưng $\sum_k g_k = \infty$ tại mọi điểm của $[0, 1]$.
:::
