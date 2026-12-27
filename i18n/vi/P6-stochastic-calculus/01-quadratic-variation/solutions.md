---
title: Lời giải
source: content/P6-stochastic-calculus/01-quadratic-variation/solutions.md
source_hash: "d54396af"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qvs-opening
1. Bốn số gia độc lập với phân phối $N(0, \frac14)$, nên $\mathbb{E}[Q] = 1$ và $\operatorname{Var}(Q) = 4 \cdot 2 \cdot \frac1{16} = \frac12$.
2. $Q(f, \pi_n) = \sum_{k=1}^n \big(\frac{2k - 1}{n^2}\big)^2 = \frac{4n^2 - 1}{3n^3}$, và nó dần tới $0$.
:::

::: answer chk:qvs-finite-variation
1. $\max_{s \le t} B_s$ và $\int_0^t B_s^2 \, ds$ liên tục, thích nghi và tăng, nên chúng có biến phân hữu hạn. $t^2 + B_t$ thì không, vì khi đó $B_t = (t^2 + B_t) - t^2$ cũng sẽ có biến phân hữu hạn.
2. $\mathbb{E}[V_1] = \int_0^1 \mathbb{E} \lvert B_s \rvert \, ds = \int_0^1 \sqrt{2s/\pi} \, ds = \frac23 \sqrt{2/\pi} = 0.5319$.
:::

::: answer chk:qvs-local-martingales
1. Theo @prop:qvs-supermartingale, $M$ là một martingale, nên $\mathbb{E}[M_7] = \mathbb{E}[M_0] = 0$.
2. $2\Phi(2) - 1 = 0.9545$.
:::

::: answer chk:qvs-bracket
1. $\langle 2B + 3 \rangle_t = 4t$, theo @exr:qvs-scaling.
2. $(B^2 - t)^\tau = (B^\tau)^2 - \tau \wedge t$ là một martingale theo @lem:qvs-stopped, nên $\langle B^\tau \rangle_t = \tau \wedge t$.
:::

::: answer chk:qvs-covariation
1. $\langle B, 3B + 2 \rangle_t = 3t$.
2. Nhiều nhất là $\sqrt{4 \cdot 9} = 6$, theo @thm:qvs-kunita-watanabe với $H = K = 1$. Giá trị $6$ đạt được khi $N = \frac32 M$.
:::

::: answer chk:qvs-h2
1. Có. Nó là một martingale liên tục có giá trị ban đầu $0$ với $\mathbb{E}[B_{t \wedge 1}^2] \le 1$, và chuẩn của nó là $(\mathbb{E}[B_1^2])^{1/2} = 1$.
2. Như trong @ex:qvs-exit-h2, $\mathbb{E}[\tau_a] = \mathbb{E}[B_{\tau_a}^2] = a^2$, và $\lVert B^{\tau_a} \rVert_{\mathbb{H}^2} = a$.
:::

::: answer chk:qvs-semimartingales
1. $X_0 = 2$, $M = 3B$, $A_t = -t^2$, và $\langle X \rangle_t = 9t$.
2. $\langle M \rangle = \langle X \rangle = 0$, nên $M = 0$ theo @cor:qvs-bracket-zero, và $X$ là một quá trình có biến phân hữu hạn.
:::

::: answer chk:qvs-poisson
1. $\operatorname{Var}(M_1) = \operatorname{Var}(N_1) = 2$, và $\mathbb{E}[N_1^2] = 2 + 2^2 = 6$.
2. Giới hạn là $N_1 = 4$.
:::

## Bài tập

::: solution exr:qvs-smooth-sums
Theo định lý giá trị trung bình, $f(t_k) - f(t_{k-1}) = f'(\xi_k) h_k$ với $\xi_k$ trong đoạn thứ $k$ và $h_k = t_k - t_{k-1}$. Vậy $Q(f, \pi) = \sum_k f'(\xi_k)^2 h_k^2 \le \lvert \pi \rvert \max (f')^2 \sum_k h_k = t \lvert \pi \rvert \max (f')^2$. Với $h_k = t/n$, $n \, Q(f, \pi_n) = t \sum_k f'(\xi_k)^2 \, \frac{t}{n}$, và tổng này là một tổng Riemann của hàm liên tục $(f')^2$, dần tới $\int_0^t f'(s)^2 \, ds$.
:::

::: solution exr:qvs-scaling
$(cM)^2 - c^2 \langle M \rangle = c^2 (M^2 - \langle M \rangle)$ là một martingale địa phương liên tục, và $c^2 \langle M \rangle$ liên tục, tăng, thích nghi và bằng $0$ tại thời điểm $0$, nên $\langle cM \rangle = c^2 \langle M \rangle$ do tính duy nhất trong @thm:qvs-bracket. Ngoài ra $(M + c)^2 - \langle M \rangle = (M^2 - \langle M \rangle) + 2cM + c^2$, và $2cM$ là một martingale địa phương liên tục với dãy địa phương hóa của $M$. Vậy $\langle M + c \rangle = \langle M \rangle$.
:::

::: solution exr:qvs-bounded-martingale
Cho $(T_n)$ địa phương hóa $M$, và cho $s < t$. Vì $\lvert M_0 \rvert \le Y$, $M_0$ khả tích và $M^{T_n}$ là một martingale: $\mathbb{E}[M_{T_n \wedge t} \mid \mathcal{F}_s] = M_{T_n \wedge s}$. Khi $n \to \infty$, $M_{T_n \wedge t} \to M_t$ và $M_{T_n \wedge s} \to M_s$, và $\lvert M_{T_n \wedge t} \rvert \le Y$. Theo định lý hội tụ bị trội có điều kiện (@prop:cexp-convergence), $\mathbb{E}[M_t \mid \mathcal{F}_s] = M_s$, và $M_t$ khả tích vì $\lvert M_t \rvert \le Y$.
:::

::: solution exr:qvs-independent
Cho $X = (B^1 + B^2)/\sqrt2$. Nó liên tục, thích nghi và thỏa mãn $X_0 = 0$, và $X_t - X_s$ độc lập với $\mathcal{F}_s$ và có phân phối $N(0, \frac{t - s}{2} + \frac{t - s}{2}) = N(0, t - s)$. Vậy $X$ là một chuyển động Brown đối với bộ lọc, và $\mathbb{E}[X_t^2 - X_s^2 \mid \mathcal{F}_s] = \mathbb{E}[(X_t - X_s)^2] = t - s$ làm cho $X^2 - t$ thành một martingale. Do đó $\langle X \rangle_t = t$, và điều tương tự đúng với $(B^1 - B^2)/\sqrt2$. Theo @exr:qvs-scaling, $\langle B^1 + B^2 \rangle_t = \langle B^1 - B^2 \rangle_t = 2t$, và @eq:qvs-polarization cho $\langle B^1, B^2 \rangle = \frac14 (2t - 2t) = 0$.
:::

::: solution exr:qvs-bounded-below
Cho $(T_n)$ địa phương hóa $M$. Vì $M_0$ khả tích, $M^{T_n}$ là một martingale, nên $\mathbb{E}[M_{T_n \wedge t}] = \mathbb{E}[M_0]$. Các biến $M_{T_n \wedge t} + c \ge 0$ dần tới $M_t + c$, nên theo bổ đề Fatou $\mathbb{E}[M_t + c] \le \mathbb{E}[M_0] + c$, và $M_t$ khả tích. Với $s < t$, bổ đề Fatou có điều kiện (@prop:cexp-convergence) cho
$$ \mathbb{E}[M_t + c \mid \mathcal{F}_s] \le \liminf_n \mathbb{E}[M_{T_n \wedge t} + c \mid \mathcal{F}_s] = \liminf_n M_{T_n \wedge s} + c = M_s + c . $$
Với $M = 1/\lvert B \rvert \ge 0$, một martingale trên có $\mathbb{E}[M_t] \le \mathbb{E}[M_0] = 1$.
:::

::: solution exr:qvs-stopped-bracket
Quá trình $(M^\tau)^2 - \langle M \rangle^\tau = (M^2 - \langle M \rangle)^\tau$ là một martingale địa phương liên tục được dừng lại, nên nó là một martingale địa phương liên tục. Quá trình $\langle M \rangle^\tau$ liên tục, tăng và bằng $0$ tại thời điểm $0$, và nó thích nghi, vì $\langle M \rangle_{\tau \wedge t}$ là $\mathcal{F}_t$-đo được như trong chứng minh của @lem:qvs-stopped. Do tính duy nhất trong @thm:qvs-bracket, $\langle M^\tau \rangle = \langle M \rangle^\tau$.
:::

::: solution exr:qvs-polarization
Quá trình $(aM + bM') N - (a \langle M, N \rangle + b \langle M', N \rangle) = a (MN - \langle M, N \rangle) + b (M'N - \langle M', N \rangle)$ là một martingale địa phương liên tục, và $a \langle M, N \rangle + b \langle M', N \rangle$ liên tục, thích nghi, có biến phân hữu hạn và bằng $0$ tại thời điểm $0$. Do tính duy nhất trong phần 1, nó là $\langle aM + bM', N \rangle$. Cùng với tính đối xứng, biến phân bậc hai chéo tuyến tính theo mỗi biến, nên $\langle M + N \rangle = \langle M + N, M + N \rangle = \langle M \rangle + 2 \langle M, N \rangle + \langle N \rangle$.
:::

::: solution exr:qvs-correlated
$W$ liên tục với $W_0 = 0$, và $W_t - W_s = \rho (B^1_t - B^1_s) + \sqrt{1 - \rho^2} \, (B^2_t - B^2_s)$ độc lập với $\mathcal{F}_s$, có phân phối chuẩn với trung bình $0$ và phương sai $\rho^2 (t - s) + (1 - \rho^2)(t - s) = t - s$. Vậy $W$ là một chuyển động Brown đối với bộ lọc. Theo @exr:qvs-polarization và @exr:qvs-independent, $\langle W, B^1 \rangle_t = \rho t$ và $\langle W - \rho B^1 \rangle_t = (1 - \rho^2) \langle B^2 \rangle_t = (1 - \rho^2) t$. Vì $\mathbb{E}[W_t B^1_t] = \rho t$ và cả hai phương sai đều là $t$, hệ số tương quan là $\rho$.
:::

::: solution exr:qvs-stopped-h2
1. $M^\tau$ là một martingale địa phương liên tục có giá trị ban đầu $0$, và theo @exr:qvs-stopped-bracket $\langle M^\tau \rangle_\infty = \lim_t \langle M \rangle_{\tau \wedge t} = \langle M \rangle_\tau$. Áp dụng @prop:qvs-h2-bracket cho $M^\tau$.
2. Theo phần 2 của @prop:ctm-recurrence, quỹ đạo hầu chắc chắn đi vào $(1, \infty)$, nên do tính liên tục nó đạt tới $1$, và $\tau < \infty$. Do đó $B^\tau_t \to B_\tau = 1$. Nếu $B^\tau$ thuộc $\mathbb{H}^2$, thì $0 = B^\tau_0 = \mathbb{E}[B^\tau_\infty \mid \mathcal{F}_0] = 1$. Vậy $B^\tau \notin \mathbb{H}^2$, và theo phần 1, $\mathbb{E}[\tau] = \mathbb{E}[\langle B \rangle_\tau] = \infty$.
:::

::: solution exr:qvs-poisson-rate-three
1. $\langle M \rangle_1 = 3$, và $[M]_1 = N_1$ có phân phối Poisson với trung bình $3$, nên có trung bình $3$ và phương sai $3$. Trên $100000$ quỹ đạo, gói Go cho trung bình $3.0011$ và phương sai $2.9948$.
2. Với $h = 1/n$, công thức trong chứng minh của @prop:qvs-poisson-brackets cho $Q(M, \pi_n) = 6 - 2 \cdot 3 \cdot 6 h + 9 n h^2 = 6 - 27/n$, tức là $3.3$, $5.73$ và $5.973$ với $n = 10$, $100$ và $1000$.
:::

::: solution exr:qvs-progressive
Cố định $t$, và cho $X^n_0 = X_0$ và $X^n_s = X_{kt/n}$ với $(k - 1)t/n < s \le kt/n$. Với một tập Borel $A$,
$$ \{(s, \omega) \in [0, t] \times \Omega : X^n_s(\omega) \in A\} = \big(\{0\} \times \{X_0 \in A\}\big) \cup \bigcup_{k=1}^n \big( ((k - 1)t/n, kt/n] \times \{X_{kt/n} \in A\} \big) , $$
và tập này thuộc $\mathcal{B}([0, t]) \otimes \mathcal{F}_t$, vì $X_{kt/n}$ là $\mathcal{F}_t$-đo được. Do tính liên tục, $X^n_s(\omega) \to X_s(\omega)$ với mỗi $(s, \omega)$, và giới hạn từng điểm của các hàm đo được là đo được.
:::

::: solution exr:qvs-square-plus-t
1. $X = (B^2 - t) + 2t$, nên $M = B^2 - t$ và $A_t = 2t$. Nếu $X$ là một martingale địa phương, thì $A = X - M$ sẽ là một martingale địa phương liên tục có biến phân hữu hạn, không đổi theo thời gian theo @thm:qvs-fv-constant. Điều này sai, nên $X$ không phải là một martingale địa phương.
2. Viết $B_t = B_s + Z$ với $Z \sim N(0, t - s)$ độc lập với $\mathcal{F}_s$. Khi đó $\mathbb{E}[B_t^3 \mid \mathcal{F}_s] = B_s^3 + 3(t - s) B_s$, nên $\mathbb{E}[B_t^3 - 3t B_t \mid \mathcal{F}_s] = B_s^3 - 3s B_s$. Ngoài ra $\mathbb{E}\big[t B_t - \int_0^t B_u \, du \bigm| \mathcal{F}_s\big] = t B_s - \int_0^s B_u \, du - (t - s) B_s = s B_s - \int_0^s B_u \, du$. Bây giờ
$$ (B_t^2 - t) B_t - 2 \int_0^t B_s \, ds = (B_t^3 - 3t B_t) + 2 \Big( t B_t - \int_0^t B_s \, ds \Big) $$
là một martingale, và $2 \int_0^t B_s \, ds$ có biến phân hữu hạn, nên $\langle X, B \rangle = \langle B^2 - t, B \rangle = 2 \int_0^t B_s \, ds$ theo phần 1 của @prop:qvs-covariation-properties.
:::

::: solution exr:qvs-converges
1. Theo @prop:qvs-supermartingale, $M$ là một martingale trên, nên $-M$ là một martingale dưới với $(-M_t)^+ \le c$. Theo @prop:ctm-convergence, $-M_t$ hội tụ hầu chắc chắn tới một giới hạn khả tích.
2. Theo phần 2 của @prop:ctm-recurrence, quỹ đạo hầu chắc chắn đi vào $(-\infty, -1)$, nên do tính liên tục nó đạt tới $-1$, và $\tau < \infty$. $B^\tau$ là một martingale theo @lem:qvs-stopped, $B^\tau \ge -1$, nên $M \ge 0$, $M_0 = 1$, và $M_t \to 1 + B_\tau = 0$. Vì $\mathbb{E}[M_t] = 1$ với mọi $t$ và $\mathbb{E}[M_\infty] = 0$, $M_t$ không hội tụ trong $L^1$.
:::

::: solution exr:qvs-kw-holder
Vì $H$ và $K$ đo được, ba tích phân là các biến ngẫu nhiên. Đây là lập luận lớp đơn điệu trong chứng minh phần 2 của @prop:qvs-continuous-progressive, với $\mathcal{F}$ thay cho $\mathcal{F}_t$ và quá trình biến phân của $\langle M, N \rangle$, $\langle M \rangle$ hoặc $\langle N \rangle$ thay cho $A^+$. Lấy trung bình trong @eq:qvs-kunita-watanabe với $t = \infty$, và áp dụng bất đẳng thức Hölder (@thm:lsp-holder) cho tích của hai biến ngẫu nhiên ở vế phải. Với $M, N \in \mathbb{H}^2$, $H = K = 1$ và $p = q = 2$, vế phải là $(\mathbb{E}[\langle M \rangle_\infty])^{1/2} (\mathbb{E}[\langle N \rangle_\infty])^{1/2} = \lVert M \rVert_{\mathbb{H}^2} \lVert N \rVert_{\mathbb{H}^2}$ theo @prop:qvs-h2-bracket.
:::

::: solution exr:qvs-stopping-contraction
1. Theo @thm:ctm-optional-stopping và quy tắc tháp, $M_{\tau \wedge t} = \mathbb{E}[M_t \mid \mathcal{F}_{\tau \wedge t}] = \mathbb{E}[M_\infty \mid \mathcal{F}_{\tau \wedge t}]$. Do tính liên tục và $M_t \to M_\infty$, $M_{\tau \wedge t} \to M_\tau$ hầu chắc chắn, và $\lvert M_{\tau \wedge t} \rvert \le \sup_s \lvert M_s \rvert$, một biến thuộc $L^2$ theo @eq:qvs-doob-infinity. Định lý hội tụ bị trội cho sự hội tụ trong $L^2$.
2. $M^\tau$ là một martingale liên tục (@lem:qvs-stopped) có giá trị ban đầu $0$, bị chặn trong $L^2$ nhờ $\sup_s \lvert M_s \rvert$, với giá trị cuối $M_\tau$. Vậy $M^\tau$ và $M - M^\tau$ thuộc $\mathbb{H}^2$, với các giá trị cuối $M_\tau$ và $M_\infty - M_\tau$. Theo phần 1, $M_{\tau \wedge t}$ là $\mathcal{F}_{\tau \wedge t}$-đo được và $\mathbb{E}[M_{\tau \wedge t} (M_\infty - M_{\tau \wedge t})] = 0$. Cho $t \to \infty$ trong $L^2$, ta được $\mathbb{E}[M_\tau (M_\infty - M_\tau)] = 0$. Đây là tính trực giao, và định lý Pythagoras cho đẳng thức cùng với $\lVert M^\tau \rVert_{\mathbb{H}^2} \le \lVert M \rVert_{\mathbb{H}^2}$.
:::

::: solution exr:qvs-morters2010
Cố định $K$ và $\delta > 0$. Với mỗi $s$ cố định, @cor:bpth-local-lil cho hầu chắc chắn $\limsup_{h \downarrow 0} (B_{s+h} - B_s)^2 / h = \infty$, vì $2 \log \log (1/h) \to \infty$. Tập các cặp $(s, \omega)$ mà điều này đúng là đo được, nên theo định lý Fubini, hầu chắc chắn nó đúng với hầu hết mọi $s \in (0, 1)$. Cố định một quỹ đạo như vậy, và cho $E$ là tập các thời điểm này, có độ đo $1$. Với $s \in E$, chọn $h_s < \delta$ sao cho $s + h_s < 1$ và $(B_{s + h_s} - B_s)^2 \ge K h_s$. Các khoảng mở $(s - h_s, s + h_s)$ phủ $E$, nên hữu hạn khoảng trong số chúng phủ một tập có độ đo ít nhất $\frac12$. Theo @thm:ldiff-vitali-lemma, một số trong các khoảng này, với các tâm $s_1, \ldots, s_j$, rời nhau và có $\sum_l 2 h_{s_l} \ge \frac16$. Các đoạn $[s_l, s_l + h_{s_l}]$ rời nhau. Lấy làm phân hoạch các đầu mút của chúng, $0$, $1$ và các điểm $k\delta$ nằm ngoài chúng. Đường kính của nó không vượt quá $2\delta$, và $Q(B, \pi) \ge \sum_l (B_{s_l + h_{s_l}} - B_{s_l})^2 \ge K \sum_l h_{s_l} \ge K/12$. Với $K = n$ và $\delta = 1/n$, điều này cho $\pi_n$.
:::

::: solution exr:qvs-compute-sums
Phép kiểm tra `TestSquareStats` của gói, với các hạt giống từ $5000$ đến $5999$, cho

| $n$ | trung bình của $Q(B, \pi_n)$ | độ lệch chuẩn | $\sqrt{2/n}$ |
| --- | --- | --- | --- |
| $10$ | $1.0225$ | $0.4440$ | $0.4472$ |
| $100$ | $0.9984$ | $0.1361$ | $0.1414$ |
| $1000$ | $1.0006$ | $0.0466$ | $0.0447$ |

Các trung bình sai khác $1$ không quá hai sai số chuẩn $\sqrt{2/n}/\sqrt{1000}$, và các độ lệch chuẩn sai khác $\sqrt{2/n}$ không quá $5$ phần trăm.
:::

::: solution exr:qvs-lipschitz-lean
Mỗi số hạng không vượt quá $L^2 (x_{k+1} - x_k)^2 \le L^2 \delta (x_{k+1} - x_k)$, và tổng các bước thu gọn lại thành $x_n - x_0 = t$ theo `Finset.sum_range_sub`.

```lean
import Mathlib

open Finset

theorem sum_sq_le (f : ℝ → ℝ) (L t δ : ℝ) (n : ℕ) (x : ℕ → ℝ)
    (hf : ∀ y ∈ Set.Icc 0 t, ∀ z ∈ Set.Icc 0 t, |f y - f z| ≤ L * |y - z|)
    (hx : Monotone x) (h0 : x 0 = 0) (hn : x n = t)
    (hδ : ∀ k < n, x (k + 1) - x k ≤ δ) :
    ∑ k ∈ range n, (f (x (k + 1)) - f (x k)) ^ 2 ≤ L ^ 2 * t * δ := by
  have hmem : ∀ k ≤ n, x k ∈ Set.Icc 0 t := fun k hk =>
    ⟨by rw [← h0]; exact hx (Nat.zero_le k), by rw [← hn]; exact hx hk⟩
  have hterm : ∀ k ∈ range n,
      (f (x (k + 1)) - f (x k)) ^ 2 ≤ L ^ 2 * δ * (x (k + 1) - x k) := by
    intro k hk
    have hk' := mem_range.mp hk
    have hd : 0 ≤ x (k + 1) - x k := sub_nonneg.mpr (hx (Nat.le_succ k))
    have h1 := hf _ (hmem _ hk') _ (hmem _ hk'.le)
    rw [abs_of_nonneg hd] at h1
    calc (f (x (k + 1)) - f (x k)) ^ 2 = |f (x (k + 1)) - f (x k)| ^ 2 := (sq_abs _).symm
      _ ≤ (L * (x (k + 1) - x k)) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) h1 2
      _ = L ^ 2 * (x (k + 1) - x k) * (x (k + 1) - x k) := by ring
      _ ≤ L ^ 2 * δ * (x (k + 1) - x k) :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hδ k hk') (sq_nonneg L)) hd
  calc ∑ k ∈ range n, (f (x (k + 1)) - f (x k)) ^ 2
      ≤ ∑ k ∈ range n, L ^ 2 * δ * (x (k + 1) - x k) := sum_le_sum hterm
    _ = L ^ 2 * δ * (x n - x 0) := by rw [← mul_sum, sum_range_sub]
    _ = L ^ 2 * t * δ := by rw [hn, h0]; ring
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
