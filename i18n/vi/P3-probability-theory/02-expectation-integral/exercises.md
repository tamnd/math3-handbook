---
title: Bài tập
source: content/P3-probability-theory/02-expectation-integral/exercises.md
source_hash: "d49d264d"
translator: agent
reviewed_by: ""
---

::: exercise exr:pexp-two-ways-exp {level=1}
Cho $X$ có phân phối mũ với kỳ vọng $1$, được dựng trên $\Omega = (0, 1)$ với xác suất đều dưới dạng $X(\omega) = -\log(1 - \omega)$. Tính $\mathbb{E}[e^{X/2}]$ theo hai cách: như một tích phân trên $\Omega$, và như một tích phân đối với phân phối của $X$. Với những $\theta$ nào thì $\mathbb{E}[e^{\theta X}]$ hữu hạn?
:::

::: exercise exr:pexp-markov-poisson {level=1}
Cho $X$ có phân phối Poisson với kỳ vọng $2$. Hãy chặn $\mathbb{P}(X \ge 6)$ bằng bất đẳng thức Markov, bằng bất đẳng thức Chebyshev, và bằng cận Chernoff $\mathbb{P}(X \ge a) \le e^{-\theta a} \mathbb{E}[e^{\theta X}]$ với $\theta > 0$ tốt nhất. So sánh ba cận này với giá trị chính xác.
:::

::: exercise exr:pexp-geometric-tail {level=1}
Cho $N$ có phân phối hình học trên $\{1, 2, \ldots\}$ với xác suất thành công $p$, nên $\mathbb{P}(N > k) = (1 - p)^k$. Dùng công thức đuôi để tìm $\mathbb{E}[N]$. Sau đó dùng $\mathbb{E}[N^2] = \sum_{k \ge 0} (2k + 1) \, \mathbb{P}(N > k)$ để tìm $\mathbb{E}[N^2]$ và phương sai. Chứng minh công thức này cho $\mathbb{E}[N^2]$ từ dạng $\mathbb{E}[X^p] = \int_0^\infty p t^{p-1} \, \mathbb{P}(X > t) \, dt$.
:::

::: exercise exr:pexp-l2-l1 {level=2}
Cho $X_n \to X$ trong $L^2$.

1. Chứng minh rằng $X_n \to X$ trong $L^1$, và $\mathbb{E}[X_n] \to \mathbb{E}[X]$.
2. Chứng minh rằng $\mathbb{E}[X_n^2] \to \mathbb{E}[X^2]$ và $\operatorname{Var}(X_n) \to \operatorname{Var}(X)$. Gợi ý: dùng bất đẳng thức tam giác trong $L^2$.
3. Cho một dãy hội tụ trong $L^1$ nhưng không hội tụ trong $L^2$.
:::

::: exercise exr:pexp-ui-sums {level=2}
1. Cho $(X_i)_{i \in I}$ và $(Y_i)_{i \in I}$ khả tích đều. Chứng minh rằng $(X_i + Y_i)_{i \in I}$ khả tích đều.
2. Cho $X_1, X_2, \ldots$ khả tích và có cùng một phân phối, và đặt $\bar X_n = (X_1 + \cdots + X_n)/n$. Chứng minh rằng $(\bar X_n)$ khả tích đều. Gợi ý: dùng dạng thứ hai của @prop:pexp-ui-forms.
3. Từ định lý Vitali, hãy suy ra rằng luật yếu của P1 cũng đúng trong $L^1$: nếu $\bar X_n \to \mathbb{E}[X_1]$ theo xác suất thì $\mathbb{E}|\bar X_n - \mathbb{E}[X_1]| \to 0$.
:::

::: exercise exr:pexp-typewriter {level=2}
Với dãy máy chữ của @ex:pexp-four-sequences:

1. Tính $\mathbb{E}|X_n|^p$ với mỗi $p \ge 1$, và chứng minh rằng $X_n \to 0$ trong mọi $L^p$.
2. Chứng minh rằng $\sup_n X_n = 1$ tại mọi điểm. Vậy dãy máy chữ bị chặn bởi hằng số $1$. Vì sao định lý hội tụ bị chặn không cho hội tụ hầu chắc chắn?
3. Chứng minh rằng dãy con $n_k = 2^{k + 1} - 1$ hội tụ về $0$ tại mọi $\omega \in [0, 1)$.
:::

::: exercise exr:pexp-scheffe-normal {level=2}
Cho $f_\mu$ là hàm mật độ của phân phối chuẩn với kỳ vọng $\mu > 0$ và phương sai $1$.

1. Chứng minh rằng $f_\mu(x) > f_0(x)$ khi và chỉ khi $x > \mu/2$.
2. Suy ra $\int |f_\mu - f_0| \, dx = 2\big(2\Phi(\mu/2) - 1\big)$, và tìm biến cố $A$ mà tại đó $|P_\mu(A) - P_0(A)|$ lớn nhất.
3. Ví dụ @ex:pexp-scheffe-normal lấy $\mu = \frac1n$. Kiểm tra các giá trị của nó với $n = 1$ và $n = 16$ bằng một bảng giá trị của $\Phi$ hoặc bằng một chương trình.
:::

::: exercise exr:pexp-wald-stopping {level=2}
Cho $X_1, X_2, \ldots$ độc lập và có phân phối đều trên $[0, 1]$, và gọi $N$ là chỉ số $n$ đầu tiên mà $X_1 + \cdots + X_n > 1$.

1. Chứng minh rằng $\mathbb{P}(N > n) = 1/n!$ với $n \ge 0$, và suy ra $\mathbb{E}[N] = e$.
2. Chứng minh rằng $X_i$ độc lập với biến cố $\{N \ge i\}$, và tìm $\mathbb{E}[X_1 + \cdots + X_N]$ bằng @prop:pexp-random-sum.
3. Chứng minh rằng $\mathbb{E}[X_1 + \cdots + X_{N - 1}] = e - 2$, bằng cách dùng hàm mật độ $s^{n-1}/(n-1)!$ của $X_1 + \cdots + X_n$ trên $[0, 1]$. Suy ra $\mathbb{E}[X_N]$. Số hạng cuối $X_N$ có phân phối đều trên $[0, 1]$ không?
:::

::: exercise exr:pexp-tilt-laws {level=2}
Dùng @eq:pexp-tilt để tìm phân phối nghiêng trong từng trường hợp.

1. $X$ có phân phối chuẩn với kỳ vọng $0$ và phương sai $\sigma^2$, nghiêng theo $\theta$.
2. $X$ có phân phối mũ với cường độ $\lambda$, nghiêng theo $\theta < \lambda$.
3. $X$ có phân phối Poisson với kỳ vọng $\lambda$, nghiêng theo $\theta$.

Trong mỗi trường hợp, hãy kiểm tra rằng kỳ vọng của phân phối nghiêng là $M'(\theta)/M(\theta)$.
:::

::: exercise exr:pexp-vitali-converse {level=3}
Chứng minh chiều đảo của @thm:pexp-vitali: nếu $X_n$ và $X$ khả tích và $\mathbb{E}|X_n - X| \to 0$ thì $(X_n)$ khả tích đều. Gợi ý: với $\varepsilon > 0$, chọn $n_0$ sao cho $\mathbb{E}|X_n - X| < \varepsilon$ với $n > n_0$. Dùng phần 1 của @prop:pexp-bounded-lp-ui cho họ hữu hạn $X_1, \ldots, X_{n_0}, X$, và dạng thứ hai của @prop:pexp-ui-forms.
:::

::: exercise exr:pexp-vallee-poussin-converse {level=3}
Chứng minh phần “chỉ khi” của @thm:pexp-vallee-poussin. Cho $(X_i)$ khả tích đều.

1. Chọn $K_1 < K_2 < \cdots$ với $\sup_i \mathbb{E}\big[(|X_i| - K_j)^+\big] \le 2^{-j}$. Điều này làm được vì $(x - K)^+ \le x \mathbf{1}\{x > K\}$.
2. Đặt $G(x) = \sum_j (x - K_j)^+$. Chứng minh rằng $G$ lồi, không giảm và hữu hạn, và $G(x)/x \to \infty$.
3. Chứng minh rằng $\sup_i \mathbb{E}[G(|X_i|)] \le 1$.
:::

::: exercise exr:pexp-density-machine {level=3}
Cho $X$ có hàm mật độ $f$, tức là $\mu_X(B) = \int_B f \, dx$ với mọi tập Borel $B$. Bằng quy trình chuẩn, hãy chứng minh rằng $\mathbb{E}[g(X)] = \int g f \, dx$ với mọi hàm Borel $g \ge 0$, và với mọi $g$ có $\int |g| f \, dx < \infty$. Ở mỗi bước, bạn dùng những định lý nào của N6? Suy ra công thức của P1 cho $\mathbb{E}[X]$ và cho $\operatorname{Var}(X)$.
:::

::: exercise exr:pexp-metric-probability {level=3}
Cho $d$ là khoảng cách của @prop:pexp-metric-probability.

1. Chứng minh rằng nói chung $d(cX, 0) \ne |c| \, d(X, 0)$, nên $d$ không sinh ra từ một chuẩn.
2. Chứng minh rằng một dãy Cauchy đối với $d$ thì hội tụ theo xác suất. Gợi ý: lấy một dãy con với $d(X_{n_{k+1}}, X_{n_k}) < 4^{-k}$, và dùng bổ đề của Borel và Cantelli.
3. Chứng minh rằng không có khoảng cách $\rho$ nào trên các biến ngẫu nhiên có tính chất: $\rho(X_n, X) \to 0$ khi và chỉ khi $X_n \to X$ hầu chắc chắn. Dùng dãy máy chữ và phần 2 của @prop:pexp-subsequence.
:::

::: exercise exr:pexp-escape-ui {level=3}
Cho $X_n \ge 0$ với $X_n \to X$ hầu chắc chắn và $\mathbb{E}[X] < \infty$. Dùng @prop:pexp-escape, không dùng định lý Vitali, để chứng minh rằng $\mathbb{E}[X_n] \to \mathbb{E}[X]$ khi và chỉ khi họ $(X_n)_{n \ge n_0}$ khả tích đều với một $n_0$ nào đó. Vì sao phát biểu này cần chỉ số $n_0$, và vì sao có thể bỏ nó đi khi mọi $X_n$ đều khả tích?
:::

::: exercise exr:pexp-vallee-poussin-1915 {level=4 source=vallee1915}
Trong bài báo năm 1915 về tích phân Lebesgue, Charles de la Vallée Poussin nghiên cứu khi nào giới hạn của các tích phân bằng tích phân của giới hạn. Hãy đọc phần của bài báo về việc chuyển qua giới hạn dưới dấu tích phân. Phát biểu điều kiện của ông bằng ngôn ngữ của chương này và so sánh nó với @thm:pexp-vallee-poussin. Sau đó chứng minh rằng một họ bị chặn theo nghĩa Orlicz, $\sup_i \mathbb{E}[|X_i| \log^+ |X_i|] < \infty$, thì khả tích đều, và cho một họ khả tích đều nhưng không thỏa chặn này.
:::

::: exercise exr:pexp-scheffe-1947 {level=4 source=scheffe1947}
Henry Scheffé công bố bổ đề của ông năm 1947 với tiêu đề “A useful convergence theorem for probability distributions”. Hãy đọc bài báo và phát biểu định lý của ông. Sau đó chứng minh các hệ quả sau.

1. Nếu các hàm mật độ $f_n$ dần tới $f$ hầu khắp nơi thì các phân phối tương ứng hội tụ theo phân phối.
2. Chiều ngược lại sai: các hàm mật độ $f_n(x) = 1 + \sin(2\pi n x)$ trên $[0, 1]$ có các phân phối hội tụ theo phân phối về phân phối đều, và $\int_0^1 |f_n - 1| \, dx = 2/\pi$ với mọi $n$.
3. Dùng phần 2 để giải thích vì sao hội tụ theo phân phối không kiểm soát được $|P_n(A) - P(A)|$ cùng một lúc cho mọi biến cố $A$.
:::

::: exercise exr:pexp-ui-compute {level=2 compute=true}
Dùng `SupTailMean` của `examples/P3/integrability` để ước lượng $\sup_n \mathbb{E}[|X_n| \mathbf{1}\{|X_n| > K\}]$ trên $n = 1, 2, 4, \ldots, 1024$ cho ba họ của @ex:pexp-ui-three-families, tại $K = 1, 4, 16, 64$. So sánh với các giá trị chính xác. Sau đó tăng số lần rút cho họ Pareto từ $2 \times 10^5$ lên $2 \times 10^6$ và giải thích vì sao ước lượng hầu như không thay đổi.
:::

::: exercise exr:pexp-lean {level=2 lean=true}
Trong Mathlib, phân phối của $X$ theo một độ đo `P` là `P.map X`, và `P.real s` là xác suất của `s` dưới dạng một số thực. Hãy chứng minh công thức đổi biến của @thm:pexp-change-variables cho $X$ và $g$ thực, và bất đẳng thức Markov dưới dạng $a \, \mathbb{P}(X \ge a) \le \mathbb{E}[X]$.

```lean
open MeasureTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {X : Ω → ℝ} (hX : Measurable X)
    {g : ℝ → ℝ} (hg : Measurable g) :
    ∫ x, g x ∂(P.map X) = ∫ ω, g (X ω) ∂P := by
  sorry

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {X : Ω → ℝ}
    (hX0 : 0 ≤ᵐ[P] X) (hXi : Integrable X P) (a : ℝ) :
    a * P.real {ω | a ≤ X ω} ≤ ∫ ω, X ω ∂P := by
  sorry
```
:::
