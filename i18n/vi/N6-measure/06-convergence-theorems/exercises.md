---
title: Bài tập
source: content/N6-measure/06-convergence-theorems/exercises.md
source_hash: "8f1e8585"
translator: agent
reviewed_by: ""
---

::: exercise exr:mct-hypotheses {level=1}
Với mỗi dãy, tìm giới hạn $f$, tìm $\lim_n \int f_n$, và nói định lý nào trong hai định lý hội tụ đơn điệu và hội tụ bị chặn áp dụng được.

1. $f_n = \mathbf{1}_{[0, n]}$ trên $[0, \infty)$.
2. $f_n(x) = x^n$ trên $[0, 1]$.
3. $f_n(x) = e^{-nx}$ trên $[0, \infty)$.
:::

::: exercise exr:mct-nxn {level=1}
Cho $f_n(x) = n x^n$ trên $[0, 1]$. Tìm $\int_0^1 f_n \, dx$ và giới hạn hầu khắp nơi của $f_n$. Khối lượng đi theo hướng nào? Chứng minh rằng $\sup_n f_n$ không khả tích.
:::

::: exercise exr:mct-decreasing {level=2}
Cho $f_1 \ge f_2 \ge \cdots \ge 0$ đo được với $f_n \to f$, và cho $\int f_1 < \infty$. Chứng minh rằng $\int f_n \to \int f$. Áp dụng @thm:mct-monotone cho $f_1 - f_n$. Sau đó chỉ ra rằng điều kiện $\int f_1 < \infty$ là cần, với $f_n = \mathbf{1}_{[n, \infty)}$.
:::

::: exercise exr:mct-dct-example {level=2}
Tìm $\lim_n \int_0^\infty \big(1 + \frac{x}{n}\big)^{-n} \sin \frac{x}{n} \, dx$. Dùng sự kiện $(1 + \frac{x}{n})^n$ tăng theo $n$ với $x \ge 0$.
:::

::: exercise exr:mct-gaussian-derivative {level=2}
Cho $F(t) = \int_0^\infty e^{-t x^2} \, dx = \frac12 \sqrt{\pi / t}$ với $t > 0$. Lấy đạo hàm dưới dấu tích phân, với một hàm bao trên mỗi khoảng $(\delta, \infty)$, và tìm $\int_0^\infty x^2 e^{-x^2} \, dx$. Sau đó tìm $\int_0^\infty x^4 e^{-x^2} \, dx$.
:::

::: exercise exr:mct-fatou-strict {level=2}
Cho $f_n = 1 + \mathbf{1}_{[0, 1/2]}$ khi $n$ chẵn và $f_n = 1 + \mathbf{1}_{(1/2, 1]}$ khi $n$ lẻ, trên $[0, 1]$. Tìm $\liminf_n f_n$, và chứng minh rằng bất đẳng thức Fatou là chặt. Có dãy $f_n \ge 0$ nào với $\int \liminf_n f_n = 1$ và $\liminf_n \int f_n = \infty$ không?
:::

::: exercise exr:mct-density-chain {level=2}
Cho $g, h \ge 0$ đo được, cho $\nu = g \cdot \mu$ và cho $\rho = h \cdot \nu$. Dùng @eq:mct-density để chứng minh rằng $\rho = (hg) \cdot \mu$. Với $\mu = m$, $g = 2 \cdot \mathbf{1}_{[0, 1]}$ và $h(x) = x$, tìm $\rho([0, \frac12])$.
:::

::: exercise exr:mct-series-limit {level=2}
Cho $a_{n, k}$ là các số với $a_{n, k} \to a_k$ khi $n \to \infty$ với mỗi $k$, và $|a_{n, k}| \le b_k$ với $\sum_k b_k < \infty$. Dùng @thm:mct-dominated với độ đo đếm trên $\mathbb{N}$ để chứng minh rằng $\sum_k a_{n, k} \to \sum_k a_k$. Sau đó chứng minh $\sum_{k=0}^{n} \binom{n}{k} n^{-k} \to e$.
:::

::: exercise exr:mct-second-dream {level=2 compute=true}
Chứng minh rằng $\int_0^1 x^x \, dx = \sum_{n=1}^{\infty} (-1)^{n + 1} n^{-n}$ bằng @cor:mct-series-signed. Sau đó tìm tổng tới tám chữ số bằng các tổng riêng và chặn sai số của một chuỗi đan dấu.
:::

::: exercise exr:mct-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh bổ đề thứ nhất của Borel và Cantelli (@prop:mct-borel-cantelli). Với các tập `s : ℕ → Set α` với `∑' i, μ (s i) ≠ ∞`, chứng minh `μ (Filter.limsup s Filter.atTop) = 0`. Dùng `MeasureTheory.measure_limsup_atTop_eq_zero`.
:::

::: exercise exr:mct-sinc-limit {level=3}
Cho $F$ như trong @prop:mct-sinc-laplace, và cho $I = \lim_{R \to \infty} \int_0^R \frac{\sin x}{x} \, dx$.

1. Cho $h > 0$ giảm với đạo hàm liên tục trên $[R, S]$. Tích phân từng phần để chứng minh rằng $\big| \int_R^S h(x) \sin x \, dx \big| \le 2 h(R)$.
2. Suy ra rằng $I$ tồn tại, và $\big| F(t) - \int_0^R e^{-tx} \frac{\sin x}{x} \, dx \big| \le \frac2R$ với mọi $t > 0$ và $R > 0$.
3. Chứng minh rằng $\int_0^R e^{-tx} \frac{\sin x}{x} \, dx \to \int_0^R \frac{\sin x}{x} \, dx$ khi $t \to 0$, và kết luận rằng $I = \frac{\pi}{2}$.
:::

::: exercise exr:mct-vitali-converse {level=3}
Cho $\mu(X) < \infty$, cho $f_n$ và $f$ khả tích, và cho $\int |f_n - f| \to 0$. Chứng minh rằng $(f_n)$ khả tích đều. Dùng tính liên tục tuyệt đối của tích phân (@thm:lint-absolute-continuity) và bất đẳng thức Markov (@prop:lint-markov).
:::

::: exercise exr:mct-ui-equivalent {level=3}
Cho $\mu(X) < \infty$. Chứng minh rằng một họ $\mathcal{F}$ các hàm khả tích là khả tích đều khi và chỉ khi cả hai điều sau đều đúng:

1. $\sup_{f \in \mathcal{F}} \int |f| < \infty$;
2. với mọi $\varepsilon > 0$ có $\delta > 0$ với $\int_A |f| < \varepsilon$ với mọi $f \in \mathcal{F}$ và mọi $A$ với $\mu(A) < \delta$.
:::

::: exercise exr:mct-densities-converge {level=3}
Cho $f_n \ge 0$ và $f \ge 0$ khả tích, với $f_n \to f$ hầu khắp nơi và $\int f_n \to \int f$. Chứng minh rằng $\int |f_n - f| \to 0$. Áp dụng @thm:mct-dominated cho $(f - f_n)^+ \le f$, và dùng $|f_n - f| = 2 (f - f_n)^+ + (f_n - f)$. Vì sao điều này không mâu thuẫn với các gai của @sec:mct-escape?
:::

::: exercise exr:mct-levi {level=2}
Beppo Levi đã phát biểu định lý hội tụ đơn điệu năm 1906 cho các chuỗi hàm khả tích không âm [@levi1906]. Chứng minh dạng của ông: nếu $g_k \ge 0$ khả tích và $\sum_k \int g_k < \infty$, thì $\sum_k g_k$ hữu hạn hầu khắp nơi và khả tích. Sau đó chỉ ra rằng không thể bỏ điều kiện trên các tích phân: tìm $g_k \ge 0$ trên $[0, 1]$ với $\int g_k \to 0$ nhưng $\sum_k g_k = \infty$ trên một tập có độ đo dương.
:::
