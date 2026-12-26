---
title: Bài tập
source: content/P6-stochastic-calculus/01-quadratic-variation/exercises.md
source_hash: "8bf9d1e0"
translator: agent
reviewed_by: ""
---

::: exercise exr:qvs-smooth-sums {level=1}
Cho $f$ có đạo hàm liên tục trên $[0, t]$. Hãy dùng định lý giá trị trung bình để chứng minh rằng $Q(f, \pi) \le t \lvert \pi \rvert \max_{[0, t]} (f')^2$, nên $Q(f, \pi) \to 0$ khi $\lvert \pi \rvert \to 0$. Với các phân hoạch $\pi_n$ thành $n$ đoạn bằng nhau, hãy chứng minh rằng $n \, Q(f, \pi_n) \to t \int_0^t f'(s)^2 \, ds$.
:::

::: exercise exr:qvs-scaling {level=1}
Cho $M$ là một martingale địa phương liên tục và $c$ là một hằng số. Hãy chứng minh rằng $\langle cM \rangle = c^2 \langle M \rangle$ và $\langle M + c \rangle = \langle M \rangle$.
:::

::: exercise exr:qvs-bounded-martingale {level=1}
Hãy chứng minh phần 1 của @prop:qvs-supermartingale: một martingale địa phương liên tục $M$ với $\lvert M_t \rvert \le Y$ với mọi $t$, trong đó $Y$ khả tích, là một martingale.
:::

::: exercise exr:qvs-independent {level=1}
Cho $B^1$ và $B^2$ là các chuyển động Brown độc lập đối với bộ lọc, như trong @ex:qvs-correlated. Hãy chứng minh rằng $(B^1 + B^2)/\sqrt2$ và $(B^1 - B^2)/\sqrt2$ là các chuyển động Brown đối với bộ lọc, và suy ra rằng $\langle B^1, B^2 \rangle = 0$.
:::

::: exercise exr:qvs-bounded-below {level=2}
Hãy chứng minh phần 2 của @prop:qvs-supermartingale: nếu $M$ là một martingale địa phương liên tục với $M_0$ khả tích và $M_t \ge -c$ với mọi $t$, thì $M$ là một martingale trên. Hãy suy ra rằng $\mathbb{E}[1/\lvert B_t \rvert] \le 1$ trong @ex:qvs-inverse-norm mà không dùng công thức.
:::

::: exercise exr:qvs-stopped-bracket {level=2}
Cho $M$ là một martingale địa phương liên tục và $\tau$ là một thời điểm dừng. Hãy chứng minh rằng $\langle M^\tau \rangle = \langle M \rangle^\tau$, tức là $\langle M^\tau \rangle_t = \langle M \rangle_{\tau \wedge t}$.
:::

::: exercise exr:qvs-polarization {level=2}
Cho $M$, $M'$ và $N$ là các martingale địa phương liên tục và $a, b$ là các hằng số. Hãy dùng phần 1 của @prop:qvs-covariation-properties để chứng minh rằng $\langle aM + bM', N \rangle = a \langle M, N \rangle + b \langle M', N \rangle$. Hãy suy ra rằng $\langle M + N \rangle = \langle M \rangle + 2 \langle M, N \rangle + \langle N \rangle$.
:::

::: exercise exr:qvs-correlated {level=2}
Trong @ex:qvs-correlated, hãy chứng minh rằng $W = \rho B^1 + \sqrt{1 - \rho^2} \, B^2$ là một chuyển động Brown đối với bộ lọc. Hãy tìm $\langle W, B^1 \rangle$, $\langle W - \rho B^1 \rangle$ và hệ số tương quan của $W_t$ và $B^1_t$.
:::

::: exercise exr:qvs-stopped-h2 {level=2}
Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$, và cho $\tau$ là một thời điểm dừng.

1. Hãy chứng minh rằng $M^\tau \in \mathbb{H}^2$ khi và chỉ khi $\mathbb{E}[\langle M \rangle_\tau] < \infty$, trong đó $\langle M \rangle_\tau = \langle M \rangle_\infty$ trên $\{\tau = \infty\}$.
2. Cho $\tau = \inf\{t : B_t = 1\}$. Hãy chứng minh rằng $B^\tau \notin \mathbb{H}^2$, và suy ra $\mathbb{E}[\tau] = \infty$.
:::

::: exercise exr:qvs-poisson-rate-three {level=2}
Cho $N$ là một quá trình Poisson cường độ $3$ và $M_t = N_t - 3t$, như trong @sec:qvs-poisson.

1. Hãy tìm $\langle M \rangle_1$, cùng với trung bình và phương sai của $[M]_1$.
2. Trên một quỹ đạo với $N_1 = 6$, khi $n$ lớn, mỗi bước nhảy rơi vào một đoạn riêng của phân hoạch $\pi_n$ của $[0, 1]$ thành $n$ đoạn bằng nhau. Hãy tìm $Q(M, \pi_n)$ với các $n$ như vậy. Trên một quỹ đạo như thế, gói Go cho $3.3000$, $5.7300$ và $5.9730$ với $n = 10$, $100$ và $1000$; hãy kiểm tra các số này.
:::

::: exercise exr:qvs-progressive {level=2}
Hãy chứng minh phần 1 của @prop:qvs-continuous-progressive: một quá trình thích nghi liên tục là đo được lũy tiến. Hãy xấp xỉ $X$ trên $[0, t]$ bằng các quá trình không đổi trên từng đoạn của phân hoạch thành $n$ đoạn bằng nhau, với giá trị của $X$ tại đầu mút phải của mỗi đoạn.
:::

::: exercise exr:qvs-square-plus-t {level=2}
Cho $X_t = B_t^2 + t$.

1. Hãy tìm phần martingale địa phương và phần có biến phân hữu hạn của $X$. $X$ có phải là một martingale địa phương không?
2. Hãy chứng minh rằng $B_t^3 - 3t B_t$ và $t B_t - \int_0^t B_s \, ds$ là các martingale, và suy ra rằng $\langle X, B \rangle_t = 2 \int_0^t B_s \, ds$.
:::

::: exercise exr:qvs-converges {level=3}
1. Cho $M$ là một martingale địa phương liên tục với $M_0$ khả tích và $M_t \ge -c$ với mọi $t$. Hãy chứng minh rằng $M_t$ hội tụ hầu chắc chắn khi $t \to \infty$ tới một giới hạn khả tích.
2. Cho $\tau = \inf\{t : B_t = -1\}$ và $M = 1 + B^\tau$. Hãy chứng minh rằng $M$ là một martingale không âm với $M_0 = 1$ và $M_\infty = 0$. Vậy sự hội tụ trong phần 1 không nhất thiết đúng trong $L^1$.
:::

::: exercise exr:qvs-kw-holder {level=3}
Cho $p, q > 1$ với $\frac1p + \frac1q = 1$, và cho $H$ và $K$ là các quá trình đo được (đo được đồng thời theo $(s, \omega)$, chẳng hạn đo được lũy tiến). Dưới các giả thiết còn lại của @thm:qvs-kunita-watanabe, hãy chứng minh rằng
$$ \mathbb{E} \int_0^\infty \lvert H_s K_s \rvert \, \lvert d\langle M, N \rangle_s \rvert \le \Big\lVert \Big( \int_0^\infty H_s^2 \, d\langle M \rangle_s \Big)^{1/2} \Big\rVert_p \, \Big\lVert \Big( \int_0^\infty K_s^2 \, d\langle N \rangle_s \Big)^{1/2} \Big\rVert_q . $$
Hãy suy ra rằng biến phân của $\langle M, N \rangle$ trên $[0, \infty)$ có trung bình không vượt quá $\lVert M \rVert_{\mathbb{H}^2} \lVert N \rVert_{\mathbb{H}^2}$ với $M, N \in \mathbb{H}^2$.
:::

::: exercise exr:qvs-stopping-contraction {level=3}
Cho $M \in \mathbb{H}^2$ và cho $\tau$ là một thời điểm dừng.

1. Hãy chứng minh rằng $M_{\tau \wedge t} = \mathbb{E}[M_\infty \mid \mathcal{F}_{\tau \wedge t}]$, và rằng $M_{\tau \wedge t} \to M_\tau$ trong $L^2$ khi $t \to \infty$, trong đó $M_\tau = M_\infty$ trên $\{\tau = \infty\}$.
2. Hãy chứng minh rằng $M^\tau$ và $M - M^\tau$ thuộc $\mathbb{H}^2$ và trực giao với nhau, nên $\lVert M \rVert_{\mathbb{H}^2}^2 = \lVert M^\tau \rVert_{\mathbb{H}^2}^2 + \lVert M - M^\tau \rVert_{\mathbb{H}^2}^2$, và phép dừng không làm tăng chuẩn trên $\mathbb{H}^2$.
:::

::: exercise exr:qvs-morters2010 {level=4 source=morters2010}
Hãy chứng minh rằng hầu chắc chắn có các phân hoạch $\pi_n$ của $[0, 1]$, được chọn từ quỹ đạo, với $\lvert \pi_n \rvert \to 0$ và $Q(B, \pi_n) \to \infty$. Vậy giới hạn trong @thm:qvs-bracket cần các phân hoạch được cố định từ trước. Hãy dùng @cor:bpth-local-lil tại mỗi thời điểm cố định và định lý Fubini để tìm, hầu chắc chắn, một tập các thời điểm có độ đo đầy đủ mà tại đó $(B_{s+h} - B_s)^2 \ge K h$ với các $h$ nhỏ tùy ý. Sau đó hãy chọn các khoảng rời nhau bằng bổ đề phủ Vitali (@thm:ldiff-vitali-lemma). Nhận xét này có trong cuốn sách của Mörters và Peres [@morters2010].
:::

::: exercise exr:qvs-compute-sums {level=2 compute=true}
Với gói Go, hãy mô phỏng $1000$ quỹ đạo Brown trên $[0, 1]$ trên một lưới gồm $1000$ bước, và tính $Q(B, \pi_n)$ cho các phân hoạch thành $n = 10$, $100$ và $1000$ đoạn bằng nhau. Hãy so sánh trung bình mẫu và độ lệch chuẩn mẫu của mỗi tổng với $1$ và $\sqrt{2/n}$.
:::

::: exercise exr:qvs-lipschitz-lean {level=2 lean=true}
Hãy chứng minh trong Lean rằng với một hàm $f$ là $L$-Lipschitz trên $[0, t]$ và một phân hoạch $0 = x_0 \le x_1 \le \cdots \le x_n = t$ có các bước không vượt quá $\delta$, tổng bình phương các số gia của $f$ không vượt quá $L^2 t \delta$.

```lean
import Mathlib

open Finset

theorem sum_sq_le (f : ℝ → ℝ) (L t δ : ℝ) (n : ℕ) (x : ℕ → ℝ)
    (hf : ∀ y ∈ Set.Icc 0 t, ∀ z ∈ Set.Icc 0 t, |f y - f z| ≤ L * |y - z|)
    (hx : Monotone x) (h0 : x 0 = 0) (hn : x n = t)
    (hδ : ∀ k < n, x (k + 1) - x k ≤ δ) :
    ∑ k ∈ range n, (f (x (k + 1)) - f (x k)) ^ 2 ≤ L ^ 2 * t * δ := by
  sorry
```
:::

## Cùng trao đổi

- Móc của một chuyển động Brown là $t$, một số với mỗi thời điểm, còn móc của một martingale địa phương liên tục tổng quát là ngẫu nhiên. Một móc ngẫu nhiên nói gì về quỹ đạo?
- Vì sao @thm:qvs-fv-constant cần tính liên tục, và bước nào trong chứng minh của nó sai với quá trình Poisson bù?
- Một martingale địa phương và một martingale chỉ khác nhau ở tính khả tích. Ở những chỗ nào trong chương này, một cận cho quá trình, hoặc cho móc của nó, đã biến cái này thành cái kia?
- Các tổng bình phương của một quỹ đạo cho $\sigma^2$ trong @ex:qvs-semimartingale-examples, nhưng không cho độ trôi $\mu$. Cần gì để ước lượng $\mu$ từ một quỹ đạo?
