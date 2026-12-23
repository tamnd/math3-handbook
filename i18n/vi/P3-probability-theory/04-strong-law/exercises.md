---
title: Bài tập
source: content/P3-probability-theory/04-strong-law/exercises.md
source_hash: "5209d659"
translator: agent
reviewed_by: ""
---

::: exercise exr:slaw-two-variances {level=1}
Cho $\varepsilon_k$ là các dấu cân đối, $S_n = \sum_{k \le n} \varepsilon_k / k$ và $T_n = \sum_{k \le n} \varepsilon_k / \sqrt{k}$.

1. Tính $\operatorname{Var}(S_n)$ và $\operatorname{Var}(T_n)$, và giá trị của chúng khi $n = 100$.
2. Giới hạn của hai phương sai khi $n \to \infty$ là gì? Hãy liên hệ câu trả lời với hai khung của @fig:slaw-opening.
:::

::: exercise exr:slaw-maximal-five {level=1}
Lấy $n = 5$ dấu cân đối và các tổng riêng $S_1, \ldots, S_5$ của chúng.

1. Tìm chính xác $\mathbb{P}(\max_{k \le 5} |S_k| \ge 2)$ và $\mathbb{P}(\max_{k \le 5} |S_k| \ge 3)$ bằng cách lần theo các đường đi từng bước một.
2. So sánh chúng với cận của @thm:slaw-maximal. Cận này hữu ích cho xác suất nào trong hai xác suất đó?
:::

::: exercise exr:slaw-power-06 {level=1}
Chuỗi $\sum_n \varepsilon_n / n^{0.6}$ có hội tụ hầu chắc chắn không? Còn $\sum_n \varepsilon_n / n^{0.4}$ thì sao? Hãy nêu kết quả của chương này quyết định mỗi trường hợp.
:::

::: exercise exr:slaw-uniform-power {level=2}
Cho các $X_n$ độc lập và có phân phối đều trên $[-n^{-a}, n^{-a}]$, với một số $a > 0$. Với những $a$ nào thì $\sum_n X_n$ hội tụ hầu chắc chắn? Chứng minh cả hai chiều bằng @thm:slaw-three-series.
:::

::: exercise exr:slaw-biased-signs {level=2}
Cho $a > 0$ và $b > 0$. Cho các $X_n$ độc lập, với $X_n = n^{-a}$ với xác suất $\frac12 (1 + n^{-b})$ và $X_n = -n^{-a}$ trong trường hợp ngược lại.

1. Tính $\mathbb{E}[X_n]$ và $\operatorname{Var}(X_n)$.
2. Chứng minh rằng $\sum_n X_n$ hội tụ hầu chắc chắn khi và chỉ khi $a > \frac12$ và $a + b > 1$.
3. Lấy $a = 0.6$. Với những $b$ nào thì chuỗi hội tụ?
:::

::: exercise exr:slaw-kronecker-weights {level=2}
1. Cho $x_n$ là các số thực với $\sum_n x_n / n$ hội tụ. Chứng minh rằng $\frac1n \sum_{k \le n} x_k \to 0$, bằng @lem:slaw-kronecker với $b_n = n$.
2. Chứng minh rằng mệnh đề đảo sai: với $x_n = 1 / \log(n + 1)$, các trung bình tiến tới $0$, nhưng $\sum_n x_n / n$ phân kỳ.
3. Cho $b_n = 1$ với mọi $n$, để $b_n$ không tiến tới $\infty$. Tìm các số $x_n$ với $\sum_n x_n / b_n$ hội tụ và $\frac{1}{b_n} \sum_{k \le n} x_k \not\to 0$. Chứng minh của @lem:slaw-kronecker dùng $b_n \to \infty$ ở đâu?
:::

::: exercise exr:slaw-renewal-exponential {level=2}
Cho các tuổi thọ $T_k$ của @prop:slaw-renewal có phân phối mũ với kỳ vọng $1$.

1. Chứng minh rằng $\mathbb{P}(N_t \ge n) = \mathbb{P}(T_1 + \cdots + T_n \le t)$, và rằng $N_t$ có phân phối Poisson với kỳ vọng $t$.
2. Tính $\mathbb{E}[N_t / t]$ và $\operatorname{Var}(N_t / t)$, rồi so sánh độ phân tán với các tốc độ $0.8000$, $0.9460$, $0.9812$ và $0.9979$ tại $t = 10^2, \ldots, 10^5$ trong @ex:slaw-renewal-gamma.
3. Chứng minh rằng $N_t / t \to 0$ hầu chắc chắn khi các tuổi thọ độc lập cùng phân phối, dương và có kỳ vọng vô hạn.
:::

::: exercise exr:slaw-not-necessary {level=2}
Cho các $X_n$ độc lập, với $X_n = n^2$ và $X_n = -n^2$, mỗi giá trị có xác suất $1/(2n^2)$, và $X_n = 0$ trong trường hợp còn lại.

1. Chứng minh rằng $\mathbb{E}[X_n] = 0$ và $\sum_n \operatorname{Var}(X_n) / n^2 = \infty$.
2. Chứng minh rằng $S_n / n \to 0$ hầu chắc chắn. Vậy điều kiện của @thm:slaw-kolmogorov không phải là điều kiện cần.
:::

::: exercise exr:slaw-cauchy-median {level=2}
Cho $X_1, X_2, \ldots$ là các biến Cauchy chuẩn độc lập cùng phân phối, và gọi $M_n$ là một trung vị của $X_1, \ldots, X_n$. Như vậy ít nhất một nửa số giá trị không vượt quá $M_n$, và ít nhất một nửa số giá trị không nhỏ hơn $M_n$.

1. Cho $\varepsilon > 0$. Dùng luật mạnh cho các biến chỉ thị $\mathbf{1}\{X_k \le \varepsilon\}$ để chứng minh rằng $M_n \le \varepsilon$ với mọi $n$ đủ lớn, hầu chắc chắn.
2. Suy ra $M_n \to 0$ hầu chắc chắn. Bạn đã dùng tính chất nào của phân phối Cauchy ở gần $0$?
:::

::: exercise exr:slaw-st-petersburg {level=2}
Trong trò chơi St. Petersburg, $X$ nhận giá trị $2^k$ với xác suất $2^{-k}$, với $k = 1, 2, \ldots$.

1. Chứng minh rằng $\mathbb{E}[\min(X, 2^m)] = m + 1$.
2. Từ chứng minh của @prop:slaw-infinite-mean, hãy suy ra $\liminf_n S_n / n \ge m + 1$ hầu chắc chắn, với mỗi $m$.
3. Một người chơi trả một khoản phí cố định $f$ cho mỗi ván. Chứng minh rằng tiền lãi ròng của người chơi tiến tới $\infty$ hầu chắc chắn, dù phí là bao nhiêu.
:::

::: exercise exr:slaw-hajek-renyi {level=3}
Cho $X_1, X_2, \ldots$ độc lập với kỳ vọng $0$ và phương sai hữu hạn, và cho $c_1 \ge c_2 \ge \cdots > 0$.

1. Chứng minh bất đẳng thức của Hájek và Rényi: với $\lambda > 0$ và $m \le n$,
$$ \mathbb{P}\Big( \max_{m \le k \le n} c_k |S_k| \ge \lambda \Big) \le \frac{1}{\lambda^2} \Big( c_m^2 \sum_{k \le m} \operatorname{Var}(X_k) + \sum_{m < k \le n} c_k^2 \operatorname{Var}(X_k) \Big) . $$
Dùng thời điểm đầu tiên $\tau$ với $c_\tau |S_\tau| \ge \lambda$, như trong chứng minh của @thm:slaw-maximal, và tổng $\sum_k (c_k^2 - c_{k+1}^2) S_k^2$.
2. Với $c_k = 1$, chứng minh rằng nó cho @thm:slaw-maximal.
3. Với $c_k = 1/k$, hãy suy ra @thm:slaw-kolmogorov mà không dùng @lem:slaw-kronecker.
:::

::: exercise exr:slaw-levy-equivalence {level=3}
Cho $X_1, X_2, \ldots$ độc lập và đối xứng. Giả sử $S_n$ hội tụ theo xác suất.

1. Chứng minh rằng với mỗi $\varepsilon > 0$ có một $m$ sao cho $\mathbb{P}(|S_n - S_m| \ge \varepsilon) \le \varepsilon$ với mọi $n > m$.
2. Dùng @prop:slaw-levy-inequality cho các số hạng $X_{m+1}, \ldots, X_n$ để chứng minh rằng $\mathbb{P}(\max_{m < k \le n} |S_k - S_m| \ge \varepsilon) \le 2 \varepsilon$.
3. Suy ra $S_n$ hội tụ hầu chắc chắn. Đây là định lý Lévy, định lý này vẫn đúng khi không có tính đối xứng.
:::

::: exercise exr:slaw-marcinkiewicz {level=3}
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với kỳ vọng $0$ và $\mathbb{E}[|X_1|^p] < \infty$, với một số $1 < p < 2$. Chứng minh luật mạnh của Marcinkiewicz và Zygmund, $S_n / n^{1/p} \to 0$ hầu chắc chắn. Hãy làm theo chứng minh của @prop:slaw-iid-truncation với phép cắt cụt $Y_n = X_n \mathbf{1}\{|X_n| \le n^{1/p}\}$ và @lem:slaw-kronecker với $b_n = n^{1/p}$. Bạn dùng $p > 1$ và $p < 2$ ở đâu?
:::

::: exercise exr:slaw-glivenko-free {level=3}
Cho $F$ là một hàm phân phối liên tục và $U_1, U_2, \ldots$ độc lập cùng phân phối, có phân phối đều trên $(0, 1)$.

1. Dùng phép biến đổi phân vị (@prop:pspace-quantile-sample) để chứng minh rằng $X_k = F^{-1}(U_k)$ có hàm phân phối $F$, và rằng $X_k \le x$ khi và chỉ khi $U_k \le F(x)$.
2. Chứng minh rằng $D_n$ ứng với các $X_k$ và $F$ bằng $D_n$ ứng với các $U_k$ và phân phối đều, do đó phân phối của $D_n$ không phụ thuộc vào $F$.
3. Chứng minh @prop:slaw-glivenko-cantelli cho $F$ liên tục từ trường hợp đều, và chứng minh trường hợp đều bằng lưới $x_j = j/m$.
:::

::: exercise exr:slaw-kolmogorov-1928 {level=4 source=kolmogorov1928}
Bài báo “Über die Summen durch den Zufall bestimmter unabhängiger Größen” năm 1928 của Kolmogorov chứng minh bất đẳng thức cực đại và định lý ba chuỗi. Hãy đọc bài báo và phát biểu hai bất đẳng thức của nó cùng định lý ba chuỗi bằng ngôn ngữ của chương này. Chúng trở thành những phát biểu nào của chương này? Sau đó chứng minh rằng điều kiện $\sum_n \operatorname{Var}(X_n) / n^2 < \infty$ trong ghi chú năm 1930 của ông (@thm:slaw-kolmogorov) cho luật mạnh thông qua @thm:slaw-variance-series và @lem:slaw-kronecker.
:::

::: exercise exr:slaw-khinchin-1924 {level=4 source=khinchin1924}
Bài báo “Über einen Satz der Wahrscheinlichkeitsrechnung” năm 1924 của Khinchin chứng minh luật lôgarit lặp cho các phép thử Bernoulli. Hãy đọc bài báo và phát biểu kết quả của nó cho các dấu cân đối như trong @prop:slaw-lil. Hãy theo dõi cách bài báo dùng đuôi nhị thức dọc theo các thời điểm $n_k = \lfloor \theta^k \rfloor$ với $\theta > 1$, và chứng minh nửa trên cho các dấu cân đối: với mỗi $\varepsilon > 0$, $S_n \le (1 + \varepsilon) \sqrt{2 n \log \log n}$ với mọi $n$ đủ lớn, hầu chắc chắn. Dùng @thm:slaw-maximal hoặc @prop:slaw-levy-inequality cho các thời điểm nằm giữa $n_k$ và $n_{k+1}$, cùng với cận $\mathbb{P}(S_n \ge x) \le e^{-x^2 / (2n)}$.
:::

::: exercise exr:slaw-table-compute {level=2 compute=true}
Cho các $X_n$ độc lập, với $X_n = n$ với xác suất $q_n = 1/(2n^2)$, còn trong trường hợp ngược lại thì $X_n = n^{-0.6}$ hoặc $X_n = -n^{-0.6}$ với các xác suất có điều kiện $\frac12 + \frac14 n^{-b}$ và $\frac12 - \frac14 n^{-b}$. Đây là `TableLaw(b)` của `examples/P3/series`.

1. Dùng `ThreeSeries` với mức $c = 1$ để tính ba chuỗi đến $N = 10^3$ và $N = 10^6$, với $b = 0.5$ và $b = 0.3$.
2. Tìm giới hạn chính xác của chuỗi thứ nhất, và với mỗi $b$, xác định những chuỗi nào hội tụ. Đánh giá đuôi của chuỗi thứ hai sau $N$ bằng một tích phân.
3. Dùng `SeriesPath` với các hạt giống $14$, $15$ và $16$ để tính các tổng riêng tại $n = 10, 10^2, \ldots, 10^6$. Các đường đi có phù hợp với kết luận của @thm:slaw-three-series không? Hãy giải thích sự tăng trưởng khi $b = 0.3$ bằng chuỗi thứ hai.
:::

::: exercise exr:slaw-lean {level=2 lean=true}
Trong Mathlib, `strong_law_ae` là luật mạnh cho các biến độc lập từng đôi, cùng phân phối và khả tích. Hãy chứng minh luật mạnh cho các bình phương $X_n^2$ của một dãy độc lập cùng phân phối có mômen bậc hai hữu hạn. Dùng `iIndepFun.comp` và `iIndepFun.indepFun` để có tính độc lập từng đôi của các bình phương, và `IdentDistrib.comp` để có phân phối chung của chúng.

```lean
open MeasureTheory ProbabilityTheory Filter Topology Finset

example {Ω : Type*} {m : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : ℕ → Ω → ℝ) (hint : Integrable (fun ω ↦ X 0 ω ^ 2) μ)
    (hindep : iIndepFun X μ) (hident : ∀ i, IdentDistrib (X i) (X 0) μ μ) :
    ∀ᵐ ω ∂μ, Tendsto (fun n : ℕ ↦ (n : ℝ)⁻¹ • ∑ i ∈ range n, X i ω ^ 2) atTop
      (𝓝 μ[fun ω ↦ X 0 ω ^ 2]) := by
  sorry
```
:::
