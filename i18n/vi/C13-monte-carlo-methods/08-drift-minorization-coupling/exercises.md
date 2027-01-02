---
title: "Bài tập"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/exercises.md
source_hash: "33f0c4d9"
translator: agent
reviewed_by: ""
---

::: exercise exr:drmc-ar1-quartic {level=1}
Với xích AR(1) $X' = \rho X + sZ$ với $|\rho| < 1$ và $s = \sqrt{1 - \rho^2}$, cho $V(x) = 1 + x^4$. Tính $PV$, và chỉ ra rằng @eq:drmc-drift đúng với $\gamma = (1 + \rho^4)/2$ và $K = 1 + 3s^4 + 18\rho^4 s^4/(1 - \rho^4)$, là các hằng số của @sec:drmc-chain-clt.
:::

::: exercise exr:drmc-ar1-square {level=1}
Với xích AR(1) xuất phát từ $\pi = \mathcal{N}(0, 1)$, cho $f(x) = x^2$. Chỉ ra rằng $\operatorname{Cov}(X_0^2, X_k^2) = 2\rho^{2k}$, và tìm $\sigma^2_\infty(f)$ từ @def:drmc-asymptotic-variance. Kiểm tra giá trị này với $\pi(g^2 - (Pg)^2)$, trong đó $g(x) = (x^2 - 1)/(1 - \rho^2)$.
:::

::: exercise exr:drmc-independence-normal {level=1}
Cho $\pi = \mathcal{N}(0, 1)$ và cho bộ lấy mẫu độc lập đề xuất từ $q = \mathcal{N}(0, 2)$. Tìm $w = \pi/q$ và $M = \sup w$, và cho cận của @prop:drmc-independence-uniform. Vì sao đề xuất $\mathcal{N}(0, 1/2)$ không cho cận nào như vậy?
:::

::: exercise exr:drmc-jensen {level=1}
Cho $0 < \theta \le 1$. (a) Chỉ ra rằng $(u + v)^\theta \le u^\theta + v^\theta$ với $u, v \ge 0$. (b) Chỉ ra rằng $PV^\theta \le (PV)^\theta$, và giải thích vì sao (a) và (b) cho @prop:drmc-sqrt-drift. (c) Với AR(1) và $V(x) = 1 + x^2$, chỉ ra rằng $PV^{1/2}(0) < (PV(0))^{1/2}$.
:::

::: exercise exr:drmc-doeblin-case {level=2}
Cho $P(x, \cdot) \ge \varepsilon\nu$ với mọi $x \in E$, và cho $V = 1$. (a) Chỉ ra rằng @eq:drmc-drift đúng với mỗi $\gamma \in (0, 1)$ với $K = 1 - \gamma$, và rằng $\rho_\beta = 2(1 + \beta) d_{TV}$. (b) Chỉ ra rằng @thm:drmc-harris-contraction áp dụng được với mọi $R > 2$, và rằng các giá trị $\gamma$, $R$ và $\varepsilon_0$ thích hợp làm cho $\bar\alpha$ gần $1 - \varepsilon$ tùy ý. So sánh với @thm:gssc-doeblin.
:::

::: exercise exr:drmc-periodic {level=2}
Cho $E = \{0, 1\}$ và $P(0, 1) = P(1, 0) = 1$. (a) Chỉ ra rằng $E$ không là $(m, \varepsilon, \nu)$-nhỏ với bất kỳ $m \ge 1$ nào. (b) Cho $V \ge 1$ thỏa mãn @eq:drmc-drift. Chỉ ra rằng $V \le K/(1 - \gamma)$ trên $E$, nên mỗi tập mức $\{V \le R\}$ với $R > 2K/(1 - \gamma)$ là toàn bộ $E$. Vậy không có lựa chọn nào của $V$ đáp ứng các giả thiết của @thm:drmc-harris-contraction.
:::

::: exercise exr:drmc-variance-formula {level=2}
Dưới các giả thiết của @prop:drmc-poisson-solution với $\theta \le 1/2$, chứng minh @eq:drmc-variance-series. Dùng $Pg = g - \bar f$ cho đẳng thức thứ nhất. Cho đẳng thức thứ hai, hãy biện minh cho việc đổi chỗ $\pi$ và tổng.
:::

::: exercise exr:drmc-two-state {level=2}
Trên $\{0, 1\}$ cho $P(0, 1) = p$ và $P(1, 0) = q$ với $0 < p + q < 2$, và cho $f = \mathbf{1}_{\{1\}}$. Chỉ ra rằng $P\bar f = (1 - p - q)\bar f$. Giải phương trình Poisson với $\pi(g) = 0$, và chỉ ra rằng $\sigma^2_\infty(f) = \operatorname{Var}_\pi f \cdot (2 - p - q)/(p + q)$. Tính giá trị này với $p = 0.2$ và $q = 0.3$.
:::

::: exercise exr:drmc-independent-clt {level=2}
Cho $\xi_1, \xi_2, \ldots$ độc lập với $\mathbb{E}\xi_k = 0$ và $\mathbb{E}\xi_k^2 < \infty$. Cho $\frac1n \sum_{k \le n} \mathbb{E}\xi_k^2 \to \sigma^2$ và $\frac1n \sum_{k \le n} \mathbb{E}[\xi_k^2 \mathbf{1}\{|\xi_k| > \varepsilon\sqrt n\}] \to 0$ với mỗi $\varepsilon > 0$. Từ @thm:drmc-martingale-clt, suy ra rằng $n^{-1/2} \sum_{k \le n} \xi_k$ hội tụ theo phân phối tới $\mathcal{N}(0, \sigma^2)$. So sánh với @thm:lind-lindeberg-feller.
:::

::: exercise exr:drmc-random-variance {level=2}
Cho $Z$ nhận các giá trị $1$ và $2$, mỗi giá trị với xác suất $1/2$, cho $\varepsilon_1, \varepsilon_2, \ldots$ là các dấu độc lập với $\mathbb{P}(\varepsilon_k = \pm 1) = 1/2$, độc lập với $Z$, và cho $\xi_k = Z\varepsilon_k$. Chỉ ra rằng $(\xi_k)$ là một dãy hiệu martingale cho $\mathcal{F}_k = \sigma(Z, \varepsilon_1, \ldots, \varepsilon_k)$ và rằng điều kiện Lindeberg có điều kiện đúng. Tìm phân phối giới hạn của $n^{-1/2} \sum_{k \le n} \xi_k$, và chỉ ra rằng phân phối đó không chuẩn.
:::

::: exercise exr:drmc-laplace {level=2}
Cho $\pi(x) = \frac12 e^{-|x|}$, và cho Metropolis bước ngẫu nhiên dùng bước đều trên $[-1, 1]$. Chỉ ra rằng @eq:drmc-exp-tails đúng với $a = 1$ và $x_0 = 0$. Tính $r(1/2)$ ở dạng đóng và hằng số $K$ của @thm:drmc-rwm-geometric. Vì sao định lý không áp dụng được cho $\pi(x) \propto e^{-|x|^{1/2}}$?
:::

::: exercise exr:drmc-batch-compute {level=2 compute=true}
Chỉ ra rằng $\Gamma = -2\sum_{k \ge 1} k\rho^k = -2\rho/(1 - \rho)^2$ cho AR(1) với $f(x) = x$. Lặp lại bảng trung bình theo lô của @sec:drmc-batch-means cho $\rho = 0.5$ và $\rho = 0.99$, với $n = 10^6$ và $b$ từ $10$ đến $10^4$. So sánh các trung bình với $\sigma^2_\infty + \Gamma/b$, và giải thích vì sao $\rho = 0.99$ cần các lô dài hơn.
:::

::: exercise exr:drmc-independence-no-gap {level=3}
Cho $\pi(x) = e^{-x}$ và $q(x) = 2e^{-2x}$ trên $(0, \infty)$, và cho $P$ là bộ lấy mẫu độc lập. Khe phổ của một hạch $P$ khả nghịch đối với $\pi$ là cận dưới đúng của $\mathcal{E}(\varphi) / \operatorname{Var}_\pi \varphi$ trên các $\varphi \in L^2(\pi)$ khác hằng, với $\mathcal{E}(\varphi) = \frac12 \iint (\varphi(x) - \varphi(y))^2 \, \pi(dx) P(x, dy)$. (a) Chỉ ra rằng xác suất của một bước di chuyển từ $x$ không vượt quá $1/w(x)$. (b) Đặt $A_t = \{w > t\}$. Chỉ ra rằng $\mathcal{E}(\mathbf{1}_{A_t}) \le \pi(A_t)/t$. (c) Suy ra rằng khe phổ bằng $0$.
:::

::: exercise exr:drmc-harris-ar1 {level=3}
Với AR(1) và $V(x) = 1 + x^2$, dùng điều kiện chặn dưới của @prop:gssc-ar1-small trên $C = \{V \le R\}$. (a) Chỉ ra rằng $1 - \bar\alpha < 2\Phi(-|\rho|\sqrt{R - 1}/s)$ với các hằng số @eq:drmc-harris-constants. (b) Suy ra rằng $1 - \bar\alpha < 2\Phi(-\sqrt3 |\rho|/s)$ với mọi $R$ và $\varepsilon_0$ chấp nhận được. (c) Dùng $\Phi(-t) \le e^{-t^2/2}/(t\sqrt{2\pi})$ với $t > 0$ để chỉ ra rằng $(1 - \bar\alpha)/(1 - |\rho|) \to 0$ khi $|\rho| \to 1$. Điều này nói gì về tốc độ của @thm:drmc-harris-contraction so với tốc độ chính xác $|\rho|$?
:::

::: exercise exr:drmc-cauchy {level=3}
Cho Metropolis bước ngẫu nhiên có một mật độ bước $g$ với $g = 0$ ngoài $[-b, b]$, và một phân phối mục tiêu $\pi$ dương trên $\mathbb{R}$. (a) Chỉ ra rằng $P^n(x, \cdot)$ không đặt khối lượng nào lên $\{|y| > |x| + nb\}$, nên $d_{TV}(P^n(x, \cdot), \pi) \ge \pi(|y| > |x| + nb)$. (b) Với phân phối Cauchy, suy ra rằng khoảng cách này ít nhất có bậc $1/n$, và rằng xích không ergodic hình học. (c) Chỉ ra rằng nếu xích ergodic hình học với một $\pi$ nào đó, thì $\int e^{t|y|} \pi(dy) < \infty$ với một $t > 0$ nào đó.
:::

::: exercise exr:drmc-lean-contraction {level=2 lean=true}
Cho $T$ là một ánh xạ của một không gian mêtric với $\operatorname{dist}(Tx, Ty) \le a \operatorname{dist}(x, y)$ với một $a \ge 0$ nào đó. Chỉ ra trên giấy rằng $\operatorname{dist}(T^n x, T^n y) \le a^n \operatorname{dist}(x, y)$, như trong @cor:drmc-geometric. Sau đó chứng minh điều này trong Lean.

```lean
example {X : Type*} [PseudoMetricSpace X] (T : X → X) (a : ℝ) (ha : 0 ≤ a)
    (hT : ∀ x y, dist (T x) (T y) ≤ a * dist x y) (n : ℕ) (x y : X) :
    dist (T^[n] x) (T^[n] y) ≤ a ^ n * dist x y := by
  sorry
```
:::

## Cùng trao đổi

- Định lý Harris cho tốc độ $0.94$ cho một xích AR(1) có tốc độ thật là $0.5$. Một cận đúng nhưng kém có ích cho người chạy một xích không?
- Phương pháp trung bình theo lô cần một lần chạy, và nhiều lần chạy ngắn được ghép cặp có thể loại bỏ độ chệch. Khi nào bạn chịu trả giá cho nhiều lần chạy?
