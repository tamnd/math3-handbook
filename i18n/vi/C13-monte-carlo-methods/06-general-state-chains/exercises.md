---
title: "Bài tập"
source: content/C13-monte-carlo-methods/06-general-state-chains/exercises.md
source_hash: "000f31a8"
translator: agent
reviewed_by: ""
---

::: exercise exr:gssc-ar1-variance {level=1}
Cho $X_{n+1} = \rho X_n + \sigma \xi_{n+1}$ với $|\rho| < 1$, $\sigma > 0$ và các $\xi_n$ chuẩn tắc i.i.d. Chỉ ra rằng $\mathcal{N}(0, \sigma^2/(1 - \rho^2))$ là bất biến, và tìm phân phối của $X_n$ xuất phát từ $X_0 = x$.
:::

::: exercise exr:gssc-ar1-two-step {level=1}
Với xích AR(1) @eq:gssc-ar1 có $0 < |\rho| < 1$, chỉ ra rằng $P^m(x, \cdot) = \mathcal{N}(\rho^m x, 1 - \rho^{2m})$. Suy ra rằng $P^m(x, [-a, a]) \to 0$ khi $|x| \to \infty$ với $m$ và $a$ cố định, và rằng xích không thỏa mãn điều kiện Doeblin. Điều gì thay đổi khi $\rho = 0$?
:::

::: exercise exr:gssc-ar1-reversible {level=1}
Cho $X \sim \mathcal{N}(0, 1)$ và $Y = \rho X + \sqrt{1 - \rho^2} \, \xi$ với $\xi$ chuẩn tắc và độc lập với $X$. Chỉ ra rằng $(X, Y)$ và $(Y, X)$ có cùng phân phối. Suy ra rằng hạch AR(1) khả nghịch đối với $\mathcal{N}(0, 1)$.
:::

::: exercise exr:gssc-doeblin-half {level=1}
Cho $P(x, dy) = p(x, y) \, dy$ trên $[0, 1]$, với $p$ đo được và $p \ge \frac12$. Chỉ ra rằng $d_{TV}(\mu P^n, \pi) \le 2^{-n}$ với mọi phân phối $\mu$, trong đó $\pi$ là phân phối bất biến.
:::

::: exercise exr:gssc-split-marginal {level=2}
Không dùng @thm:gssc-nummelin-split, hãy tính $\check{\mathbb{P}}_{\check{\mu}}(X_1 \in A, X_2 \in B)$ từ định nghĩa của $\check{P}$, và chỉ ra rằng nó bằng $\mathbb{P}_\mu(X_1 \in A, X_2 \in B)$. Sau đó tìm phân phối có điều kiện của $X_{n+1}$ khi biết $\check{\mathcal{F}}_n$ trên $\{X_n \in C, Y_n = 1\}$, và giải thích vì sao $(X_n)$ không phải là một xích Markov với hạch $P$ đối với lọc $(\check{\mathcal{F}}_n)$.
:::

::: exercise exr:gssc-residual-kernel {level=2}
Giả sử có @eq:gssc-one-step. Chỉ ra rằng hạch phần dư $R$ của @sec:gssc-splitting là một hạch Markov. Chỉ ra thêm rằng $\varepsilon \le 1$, và rằng $\varepsilon = 1$ buộc $P(x, \cdot) = \nu$ với mọi $x \in C$.
:::

::: exercise exr:gssc-cycle-length {level=2}
Dưới (H1), (H2) và (H3), chỉ ra rằng độ dài chu kỳ trung bình là $m = 1/(\varepsilon \pi(C))$. (Gợi ý: đếm số lần xích tách thăm $\alpha$ trong một chu kỳ theo hai cách.)
:::

::: exercise exr:gssc-ar1-cycle-formula {level=2 compute=true}
Viết một chương trình cho xích AR(1) tách với $\rho = 0.9$ và $C = [-1, 1]$. Rút $10^4$ chu kỳ xuất phát từ $X_0 = 0$, và ước lượng $\pi([1, \infty)) = 1 - \Phi(1)$ bằng ước lượng tỉ số của @sec:gssc-harris, cùng với sai số chuẩn của nó. So sánh độ dài chu kỳ trung bình với $1/(\varepsilon \pi(C))$.
:::

::: exercise exr:gssc-rotation {level=2}
Cho $\theta \in (0, 1)$ là số vô tỉ, $E = [0, 1)$, và $P(x, \cdot) = \delta_{x + \theta \bmod 1}$. Chỉ ra rằng độ đo Lebesgue là bất biến, rằng mọi tập nhỏ khác rỗng có đúng một điểm, và rằng $P$ không φ-tối giản đối với độ đo Lebesgue $\varphi$.
:::

::: exercise exr:gssc-uniqueness-direct {level=2}
(a) Giả sử có (H1), (H2) và (H3), và cho $\pi'$ là một xác suất bất biến. Cho xích xuất phát từ $\pi'$, và dùng @thm:gssc-ergodic-theorem với $f = \mathbf{1}_A$ cùng hội tụ bị chặn để chỉ ra rằng $\pi' = \pi$. (b) Cho $E = [0, 1] \cup [2, 3]$, và cho $P(x, \cdot)$ là phân phối đều trên đoạn chứa $x$. Tìm hai phân phối bất biến. Giả thiết nào trong (H1), (H2), (H3) không thỏa mãn với $C = [0, 1]$? $P$ có φ-tối giản không?
:::

::: exercise exr:gssc-independence-doeblin {level=2}
Cho $\pi$ và $q$ là các mật độ xác suất trên $E \subseteq \mathbb{R}^d$ với $q > 0$ trên $E$ và $w = \pi/q \le W$. Bộ lấy mẫu độc lập di chuyển từ $x$ như sau: rút $Y$ từ $q$, chuyển tới $Y$ với xác suất $\min(1, w(Y)/w(x))$, và nếu không thì ở lại $x$. Chỉ ra rằng $P(x, B) \ge \pi(B)/W$ với mọi $x$ và $B$, và đưa ra cận của @thm:gssc-doeblin.
:::

::: exercise exr:gssc-cycle-variance {level=2 compute=true}
Với xích AR(1) tách có $\rho = 0.9$, $C = [-1, 1]$ và $f(x) = x$, rút $10^5$ chu kỳ xuất phát từ $X_0 = 0$. Ước lượng $\pi(f)$ và $\mathbb{E} Z_1^2 / \mathbb{E} L_1$. Chỉ ra rằng dưới $\pi$, $1 + 2 \sum_{k \ge 1} \operatorname{Cov}(X_0, X_k) = (1 + \rho)/(1 - \rho) = 19$, và so sánh.
:::

::: exercise exr:gssc-null-recurrent {level=3}
Cho $P$ là bước ngẫu nhiên đối xứng đơn giản trên $\mathbb{Z}$ và $C = \{0\}$. (a) Chỉ ra rằng (H1) và (H2) đúng, và rằng $P$ không có xác suất bất biến nào. (b) Suy ra từ @thm:cmc-invariant-measure rằng $\mathbb{E}_0 \tau_C^+ = \infty$. (c) Chỉ ra rằng tỉ lệ các thời điểm $k < n$ có $X_k = 0$ dần tới $0$ hầu chắc chắn, mặc dù bước ngẫu nhiên thăm $0$ vô số lần.
:::

::: exercise exr:gssc-quadratic-drift {level=3}
Với xích AR(1) và $V(x) = 1 + x^2$, chỉ ra rằng $PV(x) - V(x) \le -3(1 - \rho^2)$ với $|x| > 2$. Dùng @lem:gssc-return-time để chặn $\mathbb{E}_x \tau_C$ với $|x| > 2$ và $\mathbb{E}_x \tau_C^+$ với $x \in C = [-2, 2]$, và tính giá trị của cận thứ hai với $\rho = 0.9$.
:::

::: exercise exr:gssc-small-sets-exist {level=4 source=meyntweedie1993}
Đây là bước của chứng minh @thm:gssc-small-sets-exist trong [@meyntweedie1993, Theorem 5.2.1] dựng nên tập nhỏ, trên $E = \mathbb{R}$ với độ đo Lebesgue $|\cdot|$. Cho $P(x, dy) \ge p(x, y) \, dy$ với $p \ge 0$ đo được, cho $A$ là một tập Borel, và cho tập các $(x, y, z) \in A^3$ có $p(x, y) > 0$ và $p(y, z) > 0$ có độ đo dương. (a) Tìm $\eta > 0$ sao cho $G = \{(x, y, z) \in A^3 : p(x, y) \ge \eta, \, p(y, z) \ge \eta\}$ có độ đo dương. (b) Cho $H = \{(x, y) \in A^2 : p(x, y) \ge \eta\}$. Dùng định lý mật độ cho các hình vuông nhị phân để tìm các khoảng nhị phân $I, J, K$ có cùng độ dài với $|H \cap (I \times J)| \ge \frac34 |I| |J|$ và $|H \cap (J \times K)| \ge \frac34 |J| |K|$. (c) Chỉ ra rằng tồn tại các tập $I' \subseteq I \cap A$ và $K' \subseteq K$ với $|I'| \ge \frac14 |I|$ và $|K'| \ge \frac14 |K|$, sao cho $P^2(x, \cdot) \ge \frac13 \eta^2 |J| \, \mathbf{1}_{K'}(z) \, dz$ với mọi $x \in I'$. Vậy $I'$ là một tập nhỏ với $m = 2$.
:::

::: exercise exr:gssc-lean-reversible {level=2 lean=true}
Chỉ ra trên giấy rằng một hạch khả nghịch đối với một xác suất $\pi$ giữ $\pi$ bất biến: lấy $A = E$ trong định nghĩa. Sau đó chứng minh điều này trong Lean bằng `ProbabilityTheory.Kernel.IsReversible.invariant`.

```lean
open MeasureTheory ProbabilityTheory

example {α : Type*} [MeasurableSpace α] {κ : Kernel α α} [IsMarkovKernel κ]
    {π : Measure α} (h : Kernel.IsReversible κ π) : Kernel.Invariant κ π := by
  sorry
```
:::

## Cùng trao đổi

- Xích AR(1) không bao giờ quay lại một điểm. Theo nghĩa nào thì đồng xu của xích tách làm cho nó quay lại?
- Cận Doeblin đúng từ mọi điểm xuất phát với một hằng số chung. Vì sao một cận như vậy không thể đúng cho xích AR(1), và bạn sẽ chờ đợi loại cận nào thay vào đó?
