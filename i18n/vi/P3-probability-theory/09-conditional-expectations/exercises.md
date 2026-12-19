---
title: Bài tập
source: content/P3-probability-theory/09-conditional-expectations/exercises.md
source_hash: "705b0294"
translator: agent
reviewed_by: ""
---

::: exercise exr:cexp-die {level=1}
Tung một con xúc xắc cân đối, gọi $X$ là số chấm hiện ra, và cho $\mathcal{G}$ là σ-đại số sinh bởi phân hoạch $\{1, 2\}, \{3, 4, 5, 6\}$.

1. Tìm $\mathbb{E}[X \mid \mathcal{G}]$ và $\mathbb{E}[X^2 \mid \mathcal{G}]$.
2. Kiểm tra rằng $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}]\big] = 3.5$.
3. Tìm $\operatorname{Var}(X \mid \mathcal{G}) = \mathbb{E}[X^2 \mid \mathcal{G}] - \mathbb{E}[X \mid \mathcal{G}]^2$ trên mỗi ô.
:::

::: exercise exr:cexp-extremes {level=1}
Cho $X$ khả tích.

1. Chứng minh rằng $\mathbb{E}[X \mid \{\emptyset, \Omega\}] = \mathbb{E}[X]$ tại mọi điểm, không chỉ hầu chắc chắn.
2. Chứng minh rằng $\mathbb{E}[X \mid \mathcal{F}] = X$.
3. Cho $\mathcal{G}$ gồm các biến cố có xác suất $0$ hoặc $1$. Tìm $\mathbb{E}[X \mid \mathcal{G}]$.
:::

::: exercise exr:cexp-tower-partitions {level=1}
Cho $\mathcal{P}$ và $\mathcal{Q}$ là các phân hoạch hữu hạn của $\Omega$ thành các biến cố có xác suất dương, sao cho mỗi ô của $\mathcal{P}$ nằm trong một ô của $\mathcal{Q}$. Dùng @prop:cexp-partition để chứng minh trực tiếp quy tắc tháp $\mathbb{E}\big[\mathbb{E}[X \mid \sigma(\mathcal{P})] \bigm| \sigma(\mathcal{Q})\big] = \mathbb{E}[X \mid \sigma(\mathcal{Q})]$, như một phép tính với các trung bình có trọng số.
:::

::: exercise exr:cexp-triangle {level=2}
Cho $(X, Y)$ có phân phối đều trên tam giác $\{(x, y) : 0 < y < x < 1\}$.

1. Tìm $\mathbb{E}[X \mid Y]$ và $\mathbb{E}[Y \mid X]$.
2. Kiểm tra phần 3 của @thm:cexp-properties cho cả hai.
3. Viết một phân phối có điều kiện chính quy của $X$ theo $Y$.
:::

::: exercise exr:cexp-total-variance {level=2}
Với $X \in L^2$, đặt $\operatorname{Var}(X \mid \mathcal{G}) = \mathbb{E}\big[(X - \mathbb{E}[X \mid \mathcal{G}])^2 \bigm| \mathcal{G}\big]$.

1. Chứng minh rằng $\operatorname{Var}(X \mid \mathcal{G}) = \mathbb{E}[X^2 \mid \mathcal{G}] - \mathbb{E}[X \mid \mathcal{G}]^2$.
2. Chứng minh $\operatorname{Var} X = \mathbb{E}\big[\operatorname{Var}(X \mid \mathcal{G})\big] + \operatorname{Var}\big(\mathbb{E}[X \mid \mathcal{G}]\big)$.
3. Kiểm tra phần 2 trên @exr:cexp-die.
:::

::: exercise exr:cexp-exchangeable {level=2}
Cho $X_1, X_2, \ldots$ là các lần tung đồng xu có độ lệch ngẫu nhiên của @prop:cexp-random-bias.

1. Tìm $\mathbb{P}(X_1 = 1, X_2 = 0)$ và $\mathbb{P}(X_1 = 0, X_2 = 1)$.
2. Chứng minh rằng $(X_{\pi(1)}, \ldots, X_{\pi(n)})$ có phân phối của $(X_1, \ldots, X_n)$ với mỗi hoán vị $\pi$ của $\{1, \ldots, n\}$. Các dãy có tính chất này được gọi là hoán đổi được.
3. Tìm $\operatorname{Cov}(X_1, X_2)$ và $\operatorname{Var}(S_n)$. So sánh $\operatorname{Var}(S_n)$ với phương sai $n/4$ của một đồng xu cân đối.
:::

::: exercise exr:cexp-symmetric-sum {level=2}
Cho $X$ và $X'$ độc lập, cùng phân phối, và khả tích.

1. Chứng minh rằng $\mathbb{E}[X \mid X + X'] = \mathbb{E}[X' \mid X + X']$.
2. Suy ra $\mathbb{E}[X \mid X + X'] = \frac12 (X + X')$.
3. Với $X_1, \ldots, X_n$ độc lập cùng phân phối, khả tích, có tổng $S_n$, tìm $\mathbb{E}[X_1 \mid S_n]$.
:::

::: exercise exr:cexp-ci-examples {level=2}
Cho $X$ và $Z$ là các lần tung đồng xu cân đối độc lập, nhận các giá trị $0$ và $1$.

1. Chứng minh rằng $X$ và $Z$ không độc lập có điều kiện theo $X + Z$.
2. Cho $U$ có phân phối đều trên $(0, 1)$, và khi biết $U$, cho $X_1, X_2$ là các lần tung đồng xu có độ lệch $U$. Giải thích vì sao $X_1$ và $X_2$ độc lập có điều kiện theo $U$ nhưng không độc lập.
3. Kết luận rằng trong hai tính chất độc lập và độc lập có điều kiện, không tính chất nào kéo theo tính chất kia.
:::

::: exercise exr:cexp-poisson-mixture {level=2}
Cho $Y$ có phân phối mũ với cường độ $1$, và khi $Y = y$, cho $N$ có phân phối Poisson với kỳ vọng $y$.

1. Viết hạch, và dùng @thm:cexp-disintegration để tìm $\mathbb{P}(N = k)$.
2. Tìm $\mathbb{E}[N \mid Y]$, $\mathbb{E}[N]$ và $\operatorname{Var} N$.
3. Tìm phân phối có điều kiện chính quy của $Y$ khi $N = k$.
:::

::: exercise exr:cexp-self-adjoint {level=3}
Cho $X, Z \in L^2$ và đặt $P X = \mathbb{E}[X \mid \mathcal{G}]$.

1. Chứng minh rằng $\mathbb{E}[Z \, P X] = \mathbb{E}[P Z \, P X] = \mathbb{E}[P Z \, X]$.
2. Chứng minh rằng $P$ tuyến tính, $P^2 = P$ và $\lVert P X \rVert_2 \le \lVert X \rVert_2$.
3. Cho $\mathcal{H} \subseteq \mathcal{G}$, và đặt $R X = \mathbb{E}[X \mid \mathcal{H}]$. Chứng minh rằng $P R = R P = R$ trên $L^2$, và giải thích quy tắc tháp bằng hai không gian con lồng nhau của $L^2$.
:::

::: exercise exr:cexp-gaussian-vector {level=3}
Mở rộng @prop:cexp-gaussian cho $X$ nhận giá trị trong $\mathbb{R}^d$. Cho $(X, Y)$ là một vectơ Gauss trong $\mathbb{R}^{d + m}$, với các khối hiệp phương sai $\Sigma_{XX}$, $\Sigma_{XY}$ và $\Sigma_{YY}$, và $\Sigma_{YY}$ khả nghịch.

1. Chứng minh rằng $X - \mu_X - \Sigma_{XY} \Sigma_{YY}^{-1}(Y - \mu_Y)$ độc lập với $Y$, và tìm ma trận hiệp phương sai của nó.
2. Tìm $\mathbb{E}[X \mid Y]$ và một phân phối có điều kiện chính quy của $X$ theo $Y$.
:::

::: exercise exr:cexp-kalman-steady {level=3}
Trong bộ lọc Kalman, đặt $f(p) = (p + q) r/(p + q + r)$, sao cho $p_k = f(p_{k-1})$.

1. Chứng minh rằng $f$ tăng và $0 < f'(p) < 1$ với $p \ge 0$.
2. Chứng minh rằng $p_k$ hội tụ tới nghiệm dương $p_\infty$ của $p^2 + qp - qr = 0$ từ mọi $p_0 \ge 0$, và sự hội tụ là đơn điệu.
3. Với $q = 1$ và $r = 4$, tính $p_\infty$ và giới hạn của hệ số Kalman.
:::

::: exercise exr:cexp-markov-ci {level=3}
Cho $(X_n)$ là một xích Markov trên một tập đếm được $S$, với ma trận chuyển $P$, và đặt $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$.

1. Chứng minh rằng $\mathbb{E}[f(X_{n+1}) \mid \mathcal{F}_n] = \sum_j P(X_n, j) f(j)$ với $f$ bị chặn.
2. Chứng minh rằng $\mathbb{P}(X_{n+1} = j, X_{n+2} = l \mid \mathcal{F}_n) = P(X_n, j) P(j, l)$.
3. Suy ra rằng, với $n \ge 1$, $\sigma(X_{n+1}, X_{n+2})$ và $\mathcal{F}_{n-1}$ độc lập có điều kiện theo $\sigma(X_n)$.
:::

::: exercise exr:cexp-borel-limits {level=3}
Cho $(X, Y)$ có hàm mật độ $f(x, y) = x + y$ trên $[0, 1]^2$.

1. Tìm một phân phối có điều kiện chính quy của $X$ theo $Y$ liên tục theo $y$.
2. Dùng @prop:cexp-borel-kolmogorov để tìm $\lim_{\varepsilon \to 0} \mathbb{P}(X \le \frac12 \mid \lvert Y - \frac12 \rvert < \varepsilon)$.
3. Đặt $Z = (Y - \frac12)/X$. Chứng minh rằng $\{Z = 0\} = \{Y = \frac12\}$ sai khác một tập có độ đo không, và tìm $\lim_{\varepsilon \to 0} \mathbb{P}(X \le \frac12 \mid \lvert Z \rvert < \varepsilon)$. Giải thích vì sao đáp số khác với phần 2.
:::

::: exercise exr:cexp-kolmogorov1933 {level=4 source=kolmogorov1933}
Chương V trong cuốn Grundbegriffe của Kolmogorov định nghĩa xác suất có điều kiện $\mathbf{P}_u(A)$ của một biến cố khi biết giá trị $u$ của một hàm, bằng định lý Nikodym.

1. Đọc định nghĩa này, và viết nó theo ký hiệu của chương này, với $\mathbb{P}(A \mid Y)$ và phân phối $\mathbb{P}_Y$.
2. Kolmogorov chứng minh rằng $\mathbf{P}_u$ cộng tính đếm được với hầu hết mọi $u$, với mỗi dãy biến cố cố định. So sánh điều này với @ex:cexp-bad-versions.
3. Tìm phần thảo luận của Kolmogorov về mặt cầu, và so sánh nó với @prop:cexp-borel-kolmogorov.
:::

::: exercise exr:cexp-doob1953 {level=4 source=doob1953}
Chương đầu tiên trong cuốn Stochastic Processes năm 1953 của Doob trình bày kỳ vọng có điều kiện và phân phối có điều kiện.

1. Doob viết “Borel field” cho một σ-đại số. Tìm định nghĩa của ông về kỳ vọng có điều kiện đối với một “Borel field”, và đối chiếu nó với N6, @def:radn-conditional.
2. Doob cũng dùng kỳ vọng có điều kiện “theo nghĩa rộng”, là một phép chiếu lên một bao tuyến tính. Hãy mô tả nó, và giải thích vì sao nó trùng với $\mathbb{E}[X \mid Y]$ cho một vectơ Gauss $(X, Y)$.
3. Tìm chứng minh của Doob rằng một biến ngẫu nhiên thực có phân phối có điều kiện, và so sánh nó với chứng minh của @thm:cexp-regular-exists.
:::

::: exercise exr:cexp-binned {level=2 compute=true}
Dùng hàm `BinnedRegression` của `examples/P3/condexp`.

1. Với $100\,000$ cặp, $\rho = 0.8$ và hạt giống $2$, hãy tái tạo bảng của @sec:cexp-gaussian cho cả mười ô.
2. Thêm phương sai mẫu của $X$ trong mỗi ô. Chứng minh rằng phương sai của $X$ khi biết $Y$ nằm trong một ô $J$ là $1 - \rho^2 + \rho^2 \operatorname{Var}(Y \mid Y \in J)$, và dùng điều này để giải thích vì sao các phương sai mẫu lớn hơn $1 - \rho^2 = 0.36$ một chút.
3. Lấy $\rho = -0.5$ và các ô có độ rộng $0.1$. Bạn cần bao nhiêu cặp để sai số chuẩn của mỗi trung bình theo ô của $X$, với các ô nằm trong $[-1, 1]$, không vượt quá $0.005$? Kiểm tra câu trả lời của bạn bằng một lần chạy.
:::

::: exercise exr:cexp-lean-independent {level=2 lean=true}
Trong Mathlib, `μ[X | m]` là kỳ vọng có điều kiện của `X` theo σ-đại số `m`, từ `MeasureTheory.condExp`. Định lý `MeasureTheory.condExp_indep_eq` nói rằng nó là hằng số `μ[X]` khi các σ-đại số độc lập. Chứng minh phần 1 của @prop:cexp-independent cho một biến thực đo được `X`. Ở đây σ-đại số của `X` là `MeasurableSpace.comap X inferInstance`.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} {𝒢 : MeasurableSpace Ω} [mΩ : MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {X : Ω → ℝ} (hX : Measurable X) (h𝒢 : 𝒢 ≤ mΩ)
    (hind : Indep (MeasurableSpace.comap X inferInstance) 𝒢 μ) :
    μ[X | 𝒢] =ᵐ[μ] fun _ => μ[X] := by
  sorry
```
:::
