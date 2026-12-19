---
title: Bài tập
source: content/P3-probability-theory/08-large-deviations/exercises.md
source_hash: "02a6a11f"
translator: agent
reviewed_by: ""
---

::: exercise exr:ldev-coin-rate {level=1}
Cho $S_{100}$ là số lần thành công trong $100$ phép thử với xác suất thành công $p = 0.1$.

1. Tính $I(0.05)$ cho phân phối Bernoulli với $p = 0.1$.
2. Dùng phần 2 của @thm:ldev-upper để chặn $\mathbb{P}(S_{100} \le 5)$, và so sánh cận này với giá trị chính xác $0.057577$.
:::

::: exercise exr:ldev-chernoff-100 {level=1}
Cho $S_{100}$ là số mặt ngửa trong $100$ lần tung một đồng xu cân đối.

1. Chặn $\mathbb{P}(S_{100} \ge 60)$ bằng bất đẳng thức Chebyshev (@thm:chebyshev-inequality), bằng cận Chernoff và bằng bất đẳng thức Hoeffding, và so sánh ba cận này với giá trị chính xác $0.028444$.
2. Chứng minh rằng với một đồng xu cân đối, cận Chernoff không bao giờ lớn hơn cận Hoeffding.
:::

::: exercise exr:ldev-poisson-cgf {level=1}
Tổng của $n$ biến Poisson độc lập với kỳ vọng $1$ là một biến Poisson với kỳ vọng $n$.

1. Dùng hàm tốc độ của phân phối Poisson với kỳ vọng $1$ để chặn $\mathbb{P}(N \le 10)$ với $N$ có phân phối Poisson với kỳ vọng $20$.
2. So sánh cận này với giá trị chính xác $0.010812$. Cận này lớn hơn giá trị chính xác bao nhiêu lần?
:::

::: exercise exr:ldev-exponential-rate {level=2}
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối $\operatorname{Exp}(1)$.

1. Tính $\Lambda$ và miền xác định của nó, và chứng minh rằng $I(x) = x - 1 - \log x$ với $x > 0$.
2. Chứng minh rằng $\mathbb{P}(S_n \ge 2n) \le e^{-n(1 - \log 2)}$.
3. Ta biết $S_n$ là thời điểm của lần đến thứ $n$ của một quá trình Poisson với cường độ $1$. Dùng điều này để viết $\mathbb{P}(S_n \ge 2n)$ dưới dạng một xác suất Poisson, và so sánh nó với cận trên khi $n = 10$ và $n = 100$. Với $n = 10$, so sánh cận này với cận của @exr:ldev-poisson-cgf, và giải thích vì sao hai cận này bằng nhau.
:::

::: exercise exr:ldev-poisson-tilt {level=2}
1. Chứng minh rằng phân phối nghiêng của phân phối Poisson với kỳ vọng $\lambda$ là phân phối Poisson với kỳ vọng $\lambda e^\theta$.
2. Dùng phần 1 của @prop:ldev-tilted-mean để tìm $\Lambda'(\theta)$, và suy ra hàm tốc độ Poisson $I(x) = x \log(x/\lambda) - x + \lambda$ từ phương trình $\Lambda'(\theta) = x$.
3. Chứng minh rằng phân phối nghiêng của phân phối Bernoulli với tham số $p$ là phân phối Bernoulli với tham số $pe^\theta/(1 - p + pe^\theta)$.
:::

::: exercise exr:ldev-rate-zero {level=2}
Cho $\mathbb{P}(X = k) = c/k^3$ với $k = 1, 2, \ldots$, trong đó $c = 1/\sum_k k^{-3}$.

1. Chứng minh rằng $X$ có kỳ vọng hữu hạn $m$, và $\Lambda(\theta) = \infty$ với mọi $\theta > 0$.
2. Chứng minh rằng $I(x) = 0$ với mọi $x \ge m$.
3. Chứng minh rằng $\mathbb{P}(S_n \ge nx) \ge c/\lceil nx \rceil^3$. Giải thích vì sao không thể có cận mũ nào cho $\mathbb{P}(S_n \ge nx)$, và giả thiết nào của @thm:ldev-upper không được thỏa mãn.
:::

::: exercise exr:ldev-type-count {level=2}
1. Kiểm tra rằng có $3003$ kiểu độ dài $10$ trên $6$ chữ cái.
2. Với đồng xu cân đối và $n = 10$, tính $\mathbb{P}(L_{10} = \nu)$ với $\nu = (0.4, 0.6)$, và kiểm tra các cận của @eq:ldev-types.
3. Chứng minh rằng có nhiều nhất $(n + 1)^{k - 1}$ kiểu độ dài $n$ trên $k$ chữ cái, và cải thiện cận dưới của @eq:ldev-types thành $(n + 1)^{-(k - 1)} e^{-nH(\nu \mid \mu)}$.
:::

::: exercise exr:ldev-sixes {level=2}
Gieo một xúc xắc cân đối $n$ lần, và đặt $\Gamma = \{\nu \in \Delta : \nu_6 \ge \frac13\}$.

1. Đặt $s = \nu_6$, và gọi $\nu'$ là phân phối $\nu_a/(1 - s)$, $a \le 5$, khi $s < 1$. Chứng minh rằng $H(\nu \mid \mu) = s \log(6s) + (1 - s) \log\frac{6(1 - s)}{5} + (1 - s) H(\nu' \mid \mu')$, trong đó $\mu'$ là phân phối đều trên $\{1, \ldots, 5\}$.
2. Dùng @thm:ldev-sanov để chứng minh rằng $\frac1n \log \mathbb{P}(\text{ít nhất } n/3 \text{ mặt sáu}) \to -0.082287$.
3. Giải thích vì sao giá trị này bằng $-I(\frac13)$ của phân phối Bernoulli với $p = \frac16$.
:::

::: exercise exr:ldev-hoeffding-weak {level=2}
Cho $p = 0.1$ và $x = 0.2$.

1. Tính hàm tốc độ Bernoulli $I(x)$ và tốc độ Hoeffding $2(x - p)^2$ của @eq:ldev-hoeffding-rate.
2. So sánh hai cận cho $\mathbb{P}(S_{100} \ge 20)$ với giá trị chính xác $0.0019786$.
3. Chứng minh rằng $I(x)/(2(x - p)^2) \to 1/(4p(1 - p))$ khi $x \to p$. Vì sao tốc độ Hoeffding chỉ gần với tốc độ thật khi $p$ gần $\frac12$?
:::

::: exercise exr:ldev-geometric {level=2}
Tung một đồng xu cân đối cho đến khi mặt ngửa thứ $n$ xuất hiện, và gọi $T_n$ là số lần tung.

1. Biến $T_n$ là tổng của $n$ biến ngẫu nhiên hình học độc lập với $\mathbb{P}(X = k) = 2^{-k}$, $k \ge 1$. Tính $\Lambda$ và miền xác định của nó.
2. Chứng minh rằng $I(4) = 4 \log \frac32 - \log 3 = 0.523248$, đạt được tại $\theta = \log \frac32$.
3. Chứng minh rằng $\{T_n > 4n\} = \{\text{nhiều nhất } n - 1 \text{ mặt ngửa trong } 4n \text{ lần tung}\}$, và kiểm tra rằng $I(4)$ bằng $4 I_{\mathrm{coin}}(\frac14)$, với hàm tốc độ của đồng xu cân đối trong @eq:ldev-coin-rate. Giải thích vì sao hai số này phải bằng nhau.
:::

::: exercise exr:ldev-cycles {level=3}
Cho $K_n$ là số chu trình của một hoán vị ngẫu nhiên đều của $[n]$, và đặt $H_n = \sum_{j \le n} 1/j$. Theo @prop:lind-cycles, $K_n$ là tổng của các biến Bernoulli độc lập với các tham số $1/j$.

1. Chứng minh rằng $\mathbb{E}[e^{\theta K_n}] \le \exp\big((e^\theta - 1) H_n\big)$.
2. Suy ra rằng $\mathbb{P}(K_n \ge a H_n) \le \exp\big(-H_n (a \log a - a + 1)\big)$ với $a \ge 1$.
3. Với $n = 1000$ và $a = 2$, tính cận này, và so sánh nó với giá trị chính xác $\mathbb{P}(K_{1000} \ge 15) = 0.0046183$.
:::

::: exercise exr:ldev-window {level=3}
Cho $\Lambda$ hữu hạn trên $\mathbb{R}$, cho $\Lambda'(\theta) = x$, và cho $\delta > 0$.

1. Dùng phép nghiêng ở Bước 4 của chứng minh @thm:ldev-cramer và bất đẳng thức Chebyshev để chứng minh rằng
$$ \mathbb{P}(\lvert S_n - nx \rvert < n\delta) \ge e^{-n(I(x) + \lvert\theta\rvert\delta)} \Big( 1 - \frac{\Lambda''(\theta)}{n\delta^2} \Big) . $$
2. Tính giá trị của cận này cho đồng xu cân đối với $x = 0.6$, $\delta = 0.05$ và $n = 100$, và so sánh nó với giá trị chính xác $0.13387$.
3. Cận này nhỏ hơn quá nhiều. Những giá trị nào của $S_n$ trong cửa sổ mang phần lớn xác suất của nó?
:::

::: exercise exr:ldev-gibbs-die {level=3}
Entropy của một phân phối $\nu$ trên một tập hữu hạn là $h(\nu) = -\sum_a \nu_a \log \nu_a$.

1. Chứng minh rằng $h(\nu) = \log 6 - H(\nu \mid \mu)$ với một phân phối $\nu$ trên $\{1, \ldots, 6\}$, trong đó $\mu$ là phân phối đều.
2. Từ @thm:ldev-contraction, hãy suy ra rằng trong các phân phối trên $\{1, \ldots, 6\}$ có kỳ vọng $4$, phân phối nghiêng của @fig:ldev-tilting có entropy lớn nhất, và tính entropy đó.
3. Cho $f : A \to \mathbb{R}$ và giả sử $\min f < c < \max f$. Chứng minh rằng trong các phân phối $\nu$ trên $A$ với $\sum_a \nu_a f(a) = c$, entropy lớn nhất chỉ đạt được tại một phân phối có các khối lượng tỉ lệ với $e^{\beta f(a)}$.
:::

::: exercise exr:ldev-sanov-empty-interior {level=3}
Tung một đồng xu cân đối, và viết một phân phối trên $\{\text{sấp}, \text{ngửa}\}$ dưới dạng $(1 - y, y)$.

1. Đặt $\Gamma_1 = \{(1 - y, y) : y = 1/\sqrt2\}$. Chứng minh rằng $\mathbb{P}(L_n \in \Gamma_1) = 0$ với mọi $n$, trong khi $\inf_{\Gamma_1} H$ hữu hạn. Cận nào của @thm:ldev-sanov là chặt ở đây?
2. Đặt $\Gamma_2 = \{(\frac12, \frac12)\}$. Chứng minh rằng $\frac1{2m} \log \mathbb{P}(L_{2m} \in \Gamma_2) \to 0 = -\inf_{\Gamma_2} H$.
3. Hai ví dụ này nói gì về các tập có phần trong rỗng?
:::

::: exercise exr:ldev-cramer1938 {level=4 source=cramer1938}
Đọc bài báo năm 1938 của Cramér, trong bản dịch tiếng Anh năm 2018. Tìm các điều kiện của ông trên phân phối của $X_1$, và tên ông đặt cho phân phối nghiêng. Phát biểu kết quả của ông về $\mathbb{P}(S_n > m n + x \sigma \sqrt{n})$ với $x$ tăng theo $n$, và giải thích kết quả đó cho số mũ $I$ của @thm:ldev-cramer như thế nào.
:::

::: exercise exr:ldev-sanov1957 {level=4 source=sanov1957}
Đọc bài báo năm 1957 của Sanov. Tìm không gian các phân phối và tôpô mà ông dùng, và dạng hàm tốc độ $H(\nu \mid \mu)$ của ông. So sánh phương pháp của ông với cách đếm các kiểu trong chứng minh @thm:ldev-sanov.
:::

::: exercise exr:ldev-tilted-sim {level=2 compute=true}
Hàm `TiltedCoinTailWith` của gói Go ước lượng $\mathbb{P}(S_n \ge 0.6n)$ cho đồng xu cân đối bằng cách tung một đồng xu có xác suất ra mặt ngửa $q$, không nhất thiết bằng $0.6$.

1. Với $10^4$ lần chạy và hạt giống bằng $n$, tính các ước lượng và sai số tương đối của chúng cho $q = 0.55$, $0.6$, $0.65$ và $0.7$ và cho $n = 500$ và $1000$. So sánh chúng với các giá trị chính xác $4.47 \times 10^{-6}$ và $1.3642 \times 10^{-10}$.
2. Giá trị $q$ nào là tốt nhất? Hãy giải thích bằng thảo luận sau @prop:ldev-importance.
3. Với $q = 0.7$ và $n = 500$, ước lượng nhỏ hơn quá nhiều, nhưng sai số tương đối được báo cáo của nó nhỏ hơn $1$. Hãy giải thích vì sao.
:::

::: exercise exr:ldev-lean {level=2 lean=true}
Mathlib có hàm sinh mômen `ProbabilityTheory.mgf`, cận Chernoff `measure_ge_le_exp_mul_mgf`, quy tắc tích `iIndepFun.mgf_sum` cho các biến độc lập, và `mgf_congr_of_identDistrib` cho các biến có cùng phân phối. Chứng minh cận Chernoff cho tổng của $n$ biến độc lập cùng phân phối, như trong phần 1 của @thm:ldev-upper.

```lean
open MeasureTheory ProbabilityTheory Real Finset

example {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : Measure Ω} [IsProbabilityMeasure μ]
    {X : ℕ → Ω → ℝ} (hmeas : ∀ i, Measurable (X i)) (hindep : iIndepFun X μ)
    (hident : ∀ i, IdentDistrib (X i) (X 0) μ μ) (n : ℕ) (x t : ℝ) (ht : 0 ≤ t)
    (hint : Integrable (fun ω ↦ exp (t * ∑ i ∈ range n, X i ω)) μ) :
    μ.real {ω | n * x ≤ ∑ i ∈ range n, X i ω} ≤ exp (-t * (n * x)) * mgf (X 0) μ t ^ n := by
  sorry
```
:::
