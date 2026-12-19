---
title: Bài tập
source: content/P3-probability-theory/07-lindeberg-feller/exercises.md
source_hash: "75242ae7"
translator: agent
reviewed_by: ""
---

::: exercise exr:lind-growing-uniform {level=1}
Cho $Y_k$ có phân phối đều trên $[-k, k]$, độc lập, và cho $S_n = Y_1 + \cdots + Y_n$.

1. Chứng minh rằng $s_n^2 = \operatorname{Var} S_n = n(n + 1)(2n + 1)/18$.
2. Dùng phần 4 của @prop:lind-lyapunov-implies để chứng minh rằng $S_n / s_n \Rightarrow Z$.
3. Điều đó có còn đúng với $Y_k$ có phân phối đều trên $[-2^k, 2^k]$ không?
:::

::: exercise exr:lind-cycle-moments {level=1}
Cho $K_n = I_1 + \cdots + I_n$ là số chu trình, như trong @prop:lind-cycles.

1. Chứng minh rằng $\mathbb{E} K_n = H_n$ và $\operatorname{Var} K_n = H_n - \sum_{k \le n} 1/k^2$, và kiểm tra các giá trị $2.9290$ và $1.3792$ với $n = 10$.
2. Chứng minh rằng $\log(n + 1) \le H_n \le 1 + \log n$, và $\operatorname{Var} K_n / \log n \to 1$.
:::

::: exercise exr:lind-gaussian-linear {level=1}
Cho $X \sim N(0, \Sigma)$ với $\Sigma = \begin{pmatrix} 1 & 0.8 \\ 0.8 & 1 \end{pmatrix}$, như trong @ex:lind-correlated-pair. Đặt $U = X_1 + X_2$ và $V = X_1 - X_2$.

1. Dùng @prop:lind-gaussian-linear để tìm phân phối của $(U, V)$.
2. Chứng minh rằng $U$ và $V$ độc lập, và tính $\mathbb{P}(U > 0, V > 0)$.
:::

::: exercise exr:lind-records {level=2}
Cho $R_n$ là số kỷ lục trong một thứ tự ngẫu nhiên đều của $1, \ldots, n$, như trong @ex:clt-records.

1. Chứng minh rằng $R_n / \log n \to 1$ theo xác suất, bằng bất đẳng thức Chebyshev.
2. Với $n = 1000$, ước lượng $\mathbb{P}(R_n \ge 12)$ bằng phân phối chuẩn, theo ba cách: với kỳ vọng $H_n$, độ phân tán $s_n$ và hiệu chỉnh $\frac12$ cho lưới, không có hiệu chỉnh, và với $\log n$ và $\sqrt{\log n}$.
3. Giá trị chính xác là $0.05635$. Ước lượng nào tốt nhất? Dùng @alg:lind-cycles để giải thích cách tính giá trị chính xác.
:::

::: exercise exr:lind-cycles-lyapunov {level=2}
Với mảng chu trình, đặt $\rho_n = \sum_{k \le n} \mathbb{E} \lvert I_k - 1/k \rvert^3 / s_n^3$, tức là tổng Lyapunov của @def:lind-lyapunov với $\delta = 1$.

1. Chứng minh rằng $\rho_n \le 1/s_n$, và suy ra rằng điều kiện Lyapunov được thỏa mãn.
2. Chứng minh rằng $\rho_n s_n \to 1$. Các giá trị Go của $\rho_n$ là $0.55918$ và $0.29027$ với $n = 10$ và $n = 10^5$. So sánh chúng với $1/s_n$.
:::

::: exercise exr:lind-binary-signs {level=2}
Cho $\varepsilon_1, \varepsilon_2, \ldots$ là các dấu cân đối độc lập, cho $a_k = 2^k$, và cho $S_n = \sum_{k \le n} a_k \varepsilon_k$ với $s_n^2 = \sum_{k \le n} 4^k$.

1. Chứng minh rằng tỉ phần của số hạng cuối trong phương sai dần về $\frac34$, nên điều kiện Feller không thỏa mãn.
2. Chứng minh rằng $S_n / 2^n$ có phân phối của $\sum_{j=0}^{n-1} 2^{-j} \varepsilon_{j+1}$, và tổng này hội tụ theo phân phối tới phân phối đều trên $[-2, 2]$. Dùng hàm đặc trưng $\prod_j \cos(t/2^j)$ và đẳng thức $\sin 2u = 2 \sin u \cos u$.
3. Suy ra rằng $S_n / s_n$ hội tụ theo phân phối tới phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$.
:::

::: exercise exr:lind-chi-squared {level=2}
Cho $Z$ là chuẩn tắc trong $\mathbb{R}^k$, tức là $Z \sim N(0, I)$.

1. Chứng minh rằng $\mathbb{E} e^{s Z_1^2} = (1 - 2s)^{-1/2}$ với $s < \frac12$.
2. Dùng @thm:mgf-sum-independent và @thm:mgf-uniqueness để chứng minh rằng $\lvert Z \rvert^2 \sim \chi^2(k)$, với @def:cl-chi-squared.
3. Cho $Q$ là một ma trận trực giao cỡ $k \times k$. Chứng minh rằng $\lvert QZ \rvert^2$ và $\lvert Z \rvert^2$ có cùng phân phối theo hai cách: từ $\lvert QZ \rvert = \lvert Z \rvert$, và từ phân phối của $QZ$.
:::

::: exercise exr:lind-sqrt-array {level=3}
Cho $Y_k = \pm \sqrt{k}$ với xác suất $1/(2k)$ mỗi giá trị, và $Y_k = 0$ trong các trường hợp còn lại, độc lập, và cho $S_n = Y_1 + \cdots + Y_n$.

1. Chứng minh rằng $\operatorname{Var} Y_k = 1$, rằng điều kiện Feller được thỏa mãn, và rằng $L_n(\varepsilon) \to 1 - \varepsilon^2$ với $0 < \varepsilon < 1$.
2. Dùng @thm:lind-lindeberg-feller để kết luận rằng $S_n / \sqrt{n}$ không hội tụ theo phân phối tới $N(0, 1)$.
3. Chứng minh rằng $\varphi_{S_n/\sqrt{n}}(t) \to \exp\big( -\int_0^1 (1 - \cos t\sqrt{u}) \, u^{-1} \, du \big)$, và tính giới hạn tại $t = 1$ và $t = 2$. So sánh với $e^{-t^2/2}$.
:::

::: exercise exr:lind-vector-lindeberg {level=3}
Cho $X_{n,1}, \ldots, X_{n,k_n}$ là các vectơ ngẫu nhiên độc lập trong $\mathbb{R}^d$ với mỗi $n$, với các kỳ vọng $0$ và các ma trận hiệp phương sai $C_{n,k}$. Giả sử $\sum_k C_{n,k} \to \Sigma$ và $\sum_k \mathbb{E}\big[\lvert X_{n,k} \rvert^2 \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon\}\big] \to 0$ với mỗi $\varepsilon > 0$.

1. Cố định $a \in \mathbb{R}^d$ với $\langle a, \Sigma a \rangle > 0$. Chứng minh rằng mảng thực $\langle a, X_{n,k} \rangle$ thỏa mãn điều kiện Lindeberg sau khi chia cho độ phân tán của tổng theo hàng của nó.
2. Chứng minh rằng $\sum_k X_{n,k} \Rightarrow N(0, \Sigma)$. Xử lý các hướng với $\langle a, \Sigma a \rangle = 0$ bằng bất đẳng thức Chebyshev.
:::

::: exercise exr:lind-gaussian-density {level=3}
Cho $\Sigma$ đối xứng và xác định dương, và cho $X \sim N(\mu, \Sigma)$.

1. Viết $\Sigma = A A^{\mathsf T}$ với $A$ khả nghịch, và dùng $X = \mu + AZ$ cùng công thức đổi biến để chứng minh rằng $X$ có hàm mật độ
$$ f(x) = \frac{1}{(2\pi)^{d/2} \sqrt{\det \Sigma}} \exp\Big( -\frac12 \langle x - \mu, \Sigma^{-1} (x - \mu) \rangle \Big) . $$
2. Với $d = 2$, kiểm tra rằng đây là mật độ chuẩn hai chiều của @def:bivariate-normal.
3. Chứng minh rằng các tập mà trên đó $f$ là hằng số là các elip, như trong @fig:lind-gaussian-vector, và tìm các trục của chúng với ma trận của @ex:lind-correlated-pair.
:::

::: exercise exr:lind-sample-mean {level=3}
Cho $X_1, \ldots, X_n$ độc lập và có phân phối $N(\mu, \sigma^2)$, với trung bình $\bar X$.

1. Chứng minh rằng vectơ $(\bar X, X_1 - \bar X, \ldots, X_n - \bar X)$ trong $\mathbb{R}^{n+1}$ là một vectơ Gauss.
2. Chứng minh rằng $\bar X$ không tương quan với mỗi $X_i - \bar X$, và từ @prop:lind-uncorrelated-independent suy ra rằng $\bar X$ độc lập với phương sai mẫu $\frac{1}{n-1} \sum_i (X_i - \bar X)^2$.
3. Bằng phương pháp của chứng minh @prop:lind-pearson, chứng minh rằng $\sum_i (X_i - \bar X)^2 / \sigma^2 \sim \chi^2(n - 1)$.
:::

::: exercise exr:lind-berry-esseen-bounded {level=3}
Cho $X$ có kỳ vọng $\mu$ và phương sai $\sigma^2 > 0$.

1. Nếu $\lvert X - \mu \rvert \le M$, chứng minh rằng $\rho/\sigma^3 \le M/\sigma$.
2. Với phân phối Bernoulli có $p = 0.1$, tìm $n$ nhỏ nhất sao cho cận của @thm:lind-berry-esseen không vượt quá $0.01$, và làm tương tự với cận của @prop:berry-esseen.
3. Bảng của @ex:lind-binomial-error cho $\sqrt{n} \, d_n \approx 0.842$ với $n$ lớn. $n$ phải lớn cỡ nào để $d_n \le 0.01$?
:::

::: exercise exr:lind-one-sided-pareto {level=3}
Cho $X \ge 1$ với $\mathbb{P}(X > x) = x^{-\alpha}$ với $x \ge 1$, trong đó $1 < \alpha < 2$, nên $\mathbb{E} X = \alpha/(\alpha - 1)$.

1. Đặt $\psi(s) = \mathbb{E}\big[e^{is(X - \mathbb{E} X)}\big]$. Chứng minh rằng $n \big( \psi(t/n^{1/\alpha}) - 1 \big) \to \int_0^\infty (e^{itx} - 1 - itx) \, \alpha x^{-\alpha - 1} \, dx$.
2. Thừa nhận rằng tích phân này bằng $\alpha \Gamma(-\alpha) \lvert t \rvert^\alpha (\cos(\pi\alpha/2) - i \operatorname{sgn}(t) \sin(\pi\alpha/2))$. Với $\alpha = 3/2$, chứng minh rằng nó bằng $-\sqrt{2\pi} \lvert t \rvert^{3/2} (1 + i \operatorname{sgn} t)$.
3. Suy ra rằng $(S_n - n \mathbb{E} X)/n^{1/\alpha}$ hội tụ theo phân phối, và phần thực của số mũ giới hạn khớp với $c_\alpha$ của @thm:lind-stable.
:::

::: exercise exr:lind-cauchy-limit {level=2}
Cho $\alpha = 1$ trong @thm:lind-stable.

1. Lấy tích phân từng phần và dùng @lem:chf-sine-integral để chứng minh rằng $c_1 = \int_0^\infty (1 - \cos u)/u^2 \, du = \pi/2$.
2. Suy ra rằng $S_n/n$ hội tụ theo phân phối tới một phân phối Cauchy, và tìm các tứ phân vị của nó.
3. So sánh với giá trị mô phỏng $0.2058$ của $\mathbb{E} \cos(S_n/n)$ với $n = 1000$ trong @ex:lind-symmetric-pareto.
:::

::: exercise exr:lind-lindeberg-1922 {level=4 source=lindeberg1922}
Đọc bài báo năm 1922 của Lindeberg. Tìm điều kiện của ông và hàm thử mà ông dùng trong phép thay. So sánh cận của ông cho một lần thay với cận trong chứng minh của @thm:lind-replacement, và giải thích vì sao ông cần ba đạo hàm bị chặn.
:::

::: exercise exr:lind-feller-1936 {level=4 source=feller1936}
Đọc bài báo của Feller về định lý giới hạn trung tâm. Tìm dạng của ông cho điều kiện rằng mỗi số hạng là nhỏ, và chứng minh của ông rằng điều kiện Lindeberg là cần. So sánh nó với phần 2 của chứng minh @thm:lind-lindeberg-feller, chứng minh dùng phần thực của $1 - \varphi_{n,k}(t)$.
:::

::: exercise exr:lind-cycle-distance {level=2 compute=true}
Dùng phân phối của $K_n$ từ @alg:lind-cycles và hàm `KolmogorovLattice` của gói Go.

1. Tính $d_n = \sup_x \lvert \mathbb{P}(K_n \le x) - \Phi((x - H_n)/s_n) \rvert$ với $n = 10, 10^2, \ldots, 10^4$, và kiểm tra các giá trị của @ex:lind-cycles-clt.
2. Tính $d_n \sqrt{n}$ và $d_n s_n$. Đại lượng nào bị chặn? Điều này nói gì về tốc độ hội tụ?
3. Tính tỉ số $d_n/\rho_n$ và so sánh nó với hằng số $3$ của @thm:lind-berry-esseen.
:::

::: exercise exr:lind-lean {level=2 lean=true}
Mathlib chứng minh định lý giới hạn trung tâm cho các biến thực độc lập cùng phân phối dưới tên `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum`. Các giả thiết của nó là một phân phối `HasLaw Y (gaussianReal 0 1)` cho giới hạn, kỳ vọng $0$, mômen bậc hai $1$, tính độc lập `iIndepFun X P`, và tính cùng phân phối `IdentDistrib (X i) (X 0) P P`. Hãy dùng nó cho một dãy các dấu cân đối. Bạn phải chứng minh rằng mômen bậc hai bằng $1$.

```lean
open MeasureTheory ProbabilityTheory Filter
open scoped Real Topology

example {Ω Ω' : Type*} {mΩ : MeasurableSpace Ω} {mΩ' : MeasurableSpace Ω'}
    {P : Measure Ω} [IsProbabilityMeasure P] {P' : Measure Ω'} [IsProbabilityMeasure P']
    {X : ℕ → Ω → ℝ} {Y : Ω' → ℝ} (hY : HasLaw Y (gaussianReal 0 1) P')
    (hsign : ∀ i ω, X i ω = 1 ∨ X i ω = -1) (h0 : P[X 0] = 0)
    (hindep : iIndepFun X P) (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    TendstoInDistribution (fun (n : ℕ) ω ↦ (√n)⁻¹ * ∑ k ∈ Finset.range n, X k ω) atTop Y
      (fun _ ↦ P) P' := by
  sorry
```
:::
