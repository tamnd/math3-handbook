---
title: Bài tập
source: content/P3-probability-theory/10-martingales/exercises.md
source_hash: "3fa0db06"
translator: agent
reviewed_by: ""
---

::: exercise exr:mart-which {level=1}
Cho $S_n$ là bước ngẫu nhiên công bằng. Hãy xác định quá trình nào trong các quá trình sau là martingale, martingale dưới hoặc martingale trên.

1. $S_n^2$ và $S_n - n$.
2. $S_n^4 - 6n S_n^2 + 3n^2 + 2n$.
3. $\max_{k \le n} S_k$.
4. $e^{S_n}$ và $e^{S_n} / \cosh(1)^n$.
:::

::: exercise exr:mart-hit-time {level=1}
1. Chứng minh rằng $\tau + \sigma$ là một thời điểm dừng khi $\tau$ và $\sigma$ là các thời điểm dừng.
2. Với bước ngẫu nhiên công bằng, đặt $\lambda = \max\{n \le 10 : S_n = 0\}$. Chứng minh rằng $\lambda$ không phải là thời điểm dừng đối với bộ lọc tự nhiên.
:::

::: exercise exr:mart-ruin-numbers {level=1}
Một người chơi đặt cược vào màu đỏ trong trò roulette, cửa này thắng với xác suất $p = \frac{18}{37}$.

1. Với $i = 10$, $N = 20$ và tiền cược $1$, hãy tìm $r_{10}$ và $k_{10}$ bằng @prop:mart-gambler-ruin.
2. Tìm $r_{50}$ và $k_{50}$ với $N = 100$.
3. Thay vào đó, cô ấy đặt cược $10$ ở mỗi ván, xuất phát từ $10$ với mục tiêu $20$. Hãy tìm xác suất phá sản của cô ấy, và giải thích kết quả.
:::

::: exercise exr:mart-likelihood {level=2}
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với hàm mật độ $f > 0$, cho $g$ là một hàm mật độ khác, và đặt $L_n = \prod_{k \le n} g(X_k)/f(X_k)$.

1. Chứng minh rằng $(L_n)$ là một martingale với $\mathbb{E}[L_n] = 1$.
2. Với $f$ là hàm mật độ chuẩn tắc và $g$ là hàm mật độ chuẩn với kỳ vọng $\theta \ne 0$ và phương sai $1$, hãy viết $L_n$ theo $S_n = X_1 + \cdots + X_n$.
3. Trong phần 2, chứng minh rằng $L_n \to 0$ hầu chắc chắn.
:::

::: exercise exr:mart-transform-l2 {level=2}
Cho $(X_n)$ là một martingale và $(H_n)$ khả đoán, với $H_n$ và $X_n$ thuộc $L^2$ với mỗi $n$. Chứng minh rằng $H \cdot X$ là một martingale.
:::

::: exercise exr:mart-polya {level=2}
Trong bình Pólya của @ex:mart-polya, chứng minh rằng $\mathbb{P}(R_n = k) = \frac{1}{n + 1}$ với $k = 1, \ldots, n + 1$. Suy ra $\mathbb{E}[M_n] = \frac12$ và $\operatorname{Var}(M_n) = \frac{n}{12(n + 2)}$, và so sánh với lần chạy với hạt giống $7$.
:::

::: exercise exr:mart-ruin-drift {level=2}
Cho $S_n$ là một bước ngẫu nhiên xuất phát từ $0$, với bước nhảy $+1$ với xác suất $p < \frac12$ và $-1$ với xác suất $q = 1 - p$.

1. Dùng martingale $(q/p)^{S_n}$ để chứng minh rằng bước ngẫu nhiên có lúc đạt tới $b \ge 1$ với xác suất $(p/q)^b$.
2. Dùng @thm:mart-wald để chứng minh rằng thời điểm đầu tiên tại $-1$ có kỳ vọng $\frac{1}{q - p}$. Trước hết hãy chứng minh rằng kỳ vọng này hữu hạn.
:::

::: exercise exr:mart-lundberg {level=2}
Cho $Z_1, Z_2, \ldots$ độc lập cùng phân phối với $\mathbb{E}[e^{R Z_1}] = 1$ với một $R > 0$ nào đó, và đặt $W_k = Z_1 + \cdots + Z_k$. Chứng minh cận Lundberg $\mathbb{P}(W_k > u \text{ với một } k) \le e^{-Ru}$ của @prop:ldev-lundberg bằng martingale $e^{R W_k}$ và @thm:mart-optional-stopping tại các thời điểm bị chặn.
:::

::: exercise exr:mart-azuma-lcs {level=2}
Cho $L_n$ là độ dài của một dãy con chung dài nhất của hai từ, mỗi từ gồm $n$ chữ cái độc lập. Chứng minh rằng $\mathbb{P}(\lvert L_n - \mathbb{E}[L_n] \rvert \ge s) \le 2 e^{-s^2/(4n)}$.
:::

::: exercise exr:mart-doob-l1 {level=3}
Cho $S_n$ là bước ngẫu nhiên công bằng xuất phát từ $1$, cho $\tau$ là thời điểm đầu tiên nó tới $0$, và $M_n = S_{\tau \wedge n}$.

1. Chứng minh rằng $\mathbb{P}(\sup_n M_n \ge m) = \frac1m$ với $m \ge 1$, và $\mathbb{E}[\sup_n M_n] = \infty$.
2. Suy ra rằng không có hằng số $C$ nào cho $\mathbb{E}[\max_{k \le n} \lvert M_k \rvert] \le C \, \mathbb{E}\lvert M_n \rvert$ với mọi martingale và mọi $n$.
:::

::: exercise exr:mart-mcdiarmid {level=3}
1. Cho $(M_n)$ là một martingale, và giả sử $D_k = M_k - M_{k-1}$ nằm trong $[A_k, A_k + c_k]$, trong đó $A_k$ là $\mathcal{F}_{k-1}$-đo được. Dùng chứng minh của bổ đề Hoeffding (P1, @lem:lln-hoeffding-lemma) để chứng minh $\mathbb{P}(M_n - M_0 \ge s) \le \exp(-2s^2 / \sum_k c_k^2)$.
2. Suy ra cùng cận đó cho $Z - \mathbb{E}[Z]$ trong phần 2 của @prop:mart-azuma. Bạn có thể giả sử mỗi $E_k$ hữu hạn.
:::

::: exercise exr:mart-exponential-hitting {level=3}
Cho $\tau$ là thời điểm đầu tiên bước ngẫu nhiên công bằng xuất phát từ $0$ đạt tới $1$.

1. Với $\theta > 0$, áp dụng định lý dừng tùy chọn cho $e^{\theta S_n} / \cosh(\theta)^n$, và chứng minh rằng $\mathbb{E}[s^\tau] = \frac{1 - \sqrt{1 - s^2}}{s}$ với $0 < s < 1$.
2. Suy ra lại rằng $\tau < \infty$ hầu chắc chắn và $\mathbb{E}[\tau] = \infty$.
:::

::: exercise exr:mart-ville1939 {level=4 source=ville1939}
Luận án năm 1939 của Jean Ville đã đặt tên cho martingale và dùng nó để chống lại các tập thể của von Mises.

1. Tìm định nghĩa của Ville về martingale như một hệ thống đặt cược, và viết nó bằng ngôn ngữ của @def:mart-martingale.
2. Ville đã chứng minh rằng một martingale trên không âm $(M_n)$ thỏa mãn $\mathbb{P}(\sup_n M_n \ge \lambda) \le \mathbb{E}[M_0] / \lambda$. Hãy chứng minh điều này bằng @thm:mart-optional-stopping.
3. Mô tả dãy của Ville vượt qua mọi họ đếm được các quy tắc chọn nhưng một con bạc vẫn có thể thắng nó.
:::

::: exercise exr:mart-doob1953 {level=4 source=doob1953}
Chương VII của cuốn Stochastic Processes năm 1953 của Doob bàn về martingale.

1. Doob viết “semi-martingale” và “lower semi-martingale”. Hãy đối chiếu các từ này với các từ của @def:mart-martingale.
2. Tìm định lý của Doob về lấy mẫu tùy chọn, và so sánh các điều kiện của nó với các điều kiện của @thm:mart-optional-stopping.
3. Tìm bất đẳng thức cực đại trong chương đó, và so sánh nó với @thm:mart-doob-maximal.
:::

::: exercise exr:mart-waiting-compute {level=2 compute=true}
Dùng `WaitingTime` và `Overlaps` của `examples/P3/martingale`.

1. Tìm $\mathbb{E}[\tau]$ cho tám từ độ dài $3$ trên $\{H, T\}$.
2. Tìm thời gian chờ trung bình cho GATTACA trên bảng chữ cái $\{A, C, G, T\}$.
3. Từ nào độ dài $5$ trên $\{H, T\}$ có thời gian chờ trung bình dài nhất, và từ nào có thời gian chờ trung bình ngắn nhất?
:::

::: exercise exr:mart-lean-optional {level=2 lean=true}
Mathlib chứng minh phần 1 của @thm:mart-optional-stopping cho các martingale dưới, dưới dạng `MeasureTheory.Submartingale.expected_stoppedValue_mono`. Ở đó, một thời điểm dừng nhận giá trị trong `WithTop ℕ`, và `stoppedValue X τ` là $X_\tau$. Hãy chứng minh đẳng thức cho một martingale, với `Martingale.submartingale` và `Martingale.neg`.

```lean
open MeasureTheory

example {Ω : Type*} [mΩ : MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {𝒢 : Filtration ℕ mΩ} {X : ℕ → Ω → ℝ} {τ σ : Ω → WithTop ℕ}
    (hX : Martingale X 𝒢 μ) (hτ : IsStoppingTime 𝒢 τ) (hσ : IsStoppingTime 𝒢 σ)
    (hle : τ ≤ σ) {N : ℕ} (hbdd : ∀ ω, σ ω ≤ N) :
    ∫ ω, stoppedValue X τ ω ∂μ = ∫ ω, stoppedValue X σ ω ∂μ := by
  sorry
```
:::
