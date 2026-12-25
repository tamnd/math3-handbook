---
title: Bài tập
source: content/P1-probability/11-central-limit-theorem/exercises.md
source_hash: "3bed82bc"
translator: agent
reviewed_by: ""
---

::: exercise exr:clt-normal-binomial {level=1}
Tung một đồng xu cân đối 100 lần, và cho $S$ là số lần ra mặt ngửa. Hãy xấp xỉ $\mathbb{P}(S \ge 60)$ bằng phân phối chuẩn, một lần không có và một lần có hiệu chỉnh liên tục. Giá trị chính xác là $0.02844$. Xấp xỉ nào tốt hơn, và tốt hơn bao nhiêu?
:::

::: exercise exr:clt-normal-poisson {level=1}
Số cuộc gọi đến một đường dây hỗ trợ trong một ngày có phân phối Poisson với kỳ vọng 100. Hãy xấp xỉ xác suất có nhiều nhất 90 cuộc gọi, có và không có hiệu chỉnh liên tục. Giải thích vì sao được phép dùng xấp xỉ chuẩn, bằng @ex:clt-poisson-normal hoặc bằng @thm:clt.
:::

::: exercise exr:clt-standardize {level=1}
Cho $U_1, \ldots, U_{50}$ độc lập và có phân phối đều trên $[0, 1]$, và cho $\overline{U}$ là trung bình của chúng.

1. Cho biết kỳ vọng và độ lệch chuẩn của $\overline{U}$.
2. Viết tổng chuẩn hóa $Z_{50}$ theo $\overline{U}$.
3. Hãy xấp xỉ $\mathbb{P}(\overline{U} > 0.55)$.
:::

::: exercise exr:clt-dice-sum {level=2}
Gieo 100 con xúc xắc cân đối. Hãy xấp xỉ xác suất để tổng không quá 330, với hiệu chỉnh liên tục. Giá trị chính xác là $0.12695$. Sau đó tìm số $c$ sao cho tổng vượt quá $c$ với xác suất khoảng 1 phần trăm.
:::

::: exercise exr:clt-uniform-twelve {level=2}
Cho $U_1, \ldots, U_{12}$ độc lập và có phân phối đều trên $[0, 1]$, và đặt $W = U_1 + \cdots + U_{12} - 6$.

1. Chứng minh rằng $\mathbb{E}[W] = 0$ và $\operatorname{Var}(W) = 1$.
2. Tính $\mathbb{E}[W^4]$ và so sánh với giá trị 3 của phân phối chuẩn tắc. Dùng $\mathbb{E}[Y^4] = \frac95$ với $Y = \sqrt{12}(U_1 - \frac12)$.
3. $\mathbb{P}(|W| > 6)$ bằng bao nhiêu? So sánh với giá trị chuẩn $2 \cdot 10^{-9}$. $W$ có phải là một nguồn tốt để sinh các biến chuẩn cho các đuôi không?
:::

::: exercise exr:clt-monte-carlo-samples {level=2}
Ước lượng $\int_0^1 e^x \, dx = e - 1$ bằng Monte Carlo với $n$ điểm đều.

1. Tính phương sai của $e^U$ với $U$ có phân phối đều trên $[0, 1]$.
2. Theo định lý giới hạn trung tâm, bao nhiêu điểm cho sai số không quá $0.001$ với xác suất khoảng 95 phần trăm?
3. Bất đẳng thức Hoeffding (@thm:hoeffding) đòi hỏi bao nhiêu điểm, với $1 \le e^U \le e$?
:::

::: exercise exr:clt-poll-small-p {level=2}
Một cuộc khảo sát ước lượng tỉ lệ $p$ những người thuận tay trái. Người ta biết tỉ lệ này không quá $0.1$. Cuộc khảo sát phải hỏi bao nhiêu người để sai số không quá 3 điểm phần trăm với xác suất khoảng 95 phần trăm? So sánh với @ex:clt-poll, nơi ta không giả thiết gì về $p$.
:::

::: exercise exr:clt-sample-sd {level=2}
Cho $X_1, X_2, \ldots$ là i.i.d. với kỳ vọng $\mu$ và phương sai $\sigma^2 < \infty$, và cho $s_n$ là độ lệch chuẩn mẫu của @sec:clt-uses. Chứng minh rằng
$$ s_n^2 = \frac{n}{n - 1}\Big(\frac1n \sum_{i=1}^n X_i^2 - \overline{X}_n^2\Big) , $$
và dùng luật mạnh (@thm:strong-law) hai lần để chứng minh rằng $s_n \to \sigma$ hầu chắc chắn.
:::

::: exercise exr:clt-maximum-uniform {level=2}
Cho $U_1, U_2, \ldots$ độc lập và có phân phối đều trên $[0, 1]$, và đặt $M_n = \max(U_1, \ldots, U_n)$. Chứng minh rằng $n(1 - M_n)$ hội tụ theo phân phối đến một biến mũ với kỳ vọng 1. Xác suất xấp xỉ để số lớn nhất trong 1000 số ngẫu nhiên nhỏ hơn $0.999$ là bao nhiêu?
:::

::: exercise exr:clt-galton {level=2 compute=true}
Dùng `Board` của `examples/P1/galton` để thả 100000 viên bi qua 100 hàng.

1. So sánh số đếm của ngăn 50 với kỳ vọng $100000\binom{100}{50}2^{-100}$ của nó và với dạng địa phương của @thm:de-moivre-laplace.
2. Tính thống kê khi bình phương trên các ngăn có số đếm kỳ vọng ít nhất là 5. Có bao nhiêu ngăn như vậy?
3. Những ngăn nào có số đếm kỳ vọng dưới 1? Trung bình phải thả bao nhiêu viên bi để có một viên rơi vào ngăn 0?
:::

::: exercise exr:clt-sup-distance {level=2 compute=true}
Cho $X_i$ có phân phối Bernoulli với $p = 0.1$. Dùng `StandardizedSums` và `SupDistance` của `examples/P1/galton` với 100000 bản sao để ước lượng $D_n$ với $n = 10, 100, 1000$. So sánh $\sqrt n \, D_n$ với hằng số Berry-Esseen $0.4748 \cdot 2.733 = 1.298$ và với giá trị chính xác $0.841$ của @fig:clt-berry-esseen tại $n = 1000$. Vì sao mô phỏng ước lượng khoảng cách hơi cao hơn thực tế?
:::

::: exercise exr:clt-lean {level=2 lean=true}
Trong Mathlib, `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub` là định lý giới hạn trung tâm cho các biến thực i.i.d. có mômen bậc hai hữu hạn. Giới hạn của nó là một biến `Y` có phân phối chuẩn với kỳ vọng 0 và phương sai $\sigma^2$, trên một không gian xác suất thứ hai. Hãy hoàn thành chứng minh.

```lean
open MeasureTheory ProbabilityTheory Filter Topology

example {Ω Ω' : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω']
    {P : Measure Ω} [IsProbabilityMeasure P] {P' : Measure Ω'} [IsProbabilityMeasure P']
    (X : ℕ → Ω → ℝ) (Y : Ω' → ℝ)
    (hY : HasLaw Y (gaussianReal 0 Var[X 0; P].toNNReal) P')
    (hX : MemLp (X 0) 2 P) (hindep : iIndepFun X P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    TendstoInDistribution (fun n ω ↦ (√n)⁻¹ * (∑ k ∈ Finset.range n, X k ω - n * P[X 0]))
      atTop Y (fun _ ↦ P) P' := by
  sorry
```

Sau đó giải thích vì sao phát biểu chia cho $\sqrt n$ chứ không chia cho $\sigma\sqrt n$, và @prop:clt-affine nối nó với @thm:clt như thế nào.
:::

::: lean exr:clt-lean
:::

::: exercise exr:clt-berry-esseen-n {level=2}
$n$ phải lớn đến mức nào để cận Berry-Esseen @eq:clt-berry-esseen nhỏ hơn $0.01$, với một con xúc xắc cân đối và với một phân phối Bernoulli có $p = 0.1$? Với đồng xu cân đối, khoảng cách thật xấp xỉ $\frac{0.399}{\sqrt n}$. $n$ phải lớn đến mức nào để nó nhỏ hơn $0.01$?
:::

::: exercise exr:clt-fixed-point {level=3}
Cho $W$ có kỳ vọng 0, phương sai 1 và một hàm sinh mômen $M$ hữu hạn gần 0. Cho $W'$ là một bản sao độc lập, và giả sử $\frac{W + W'}{\sqrt 2}$ có cùng phân phối với $W$.

1. Chứng minh rằng $M(t) = M(\frac{t}{\sqrt 2})^2$, rồi $M(t) = M(2^{-k/2} t)^{2^k}$ với mọi $k \ge 1$.
2. Dùng phương pháp của @thm:clt-mgf với $n = 2^k$ để chứng minh rằng $M(t) = e^{t^2/2}$. Kết luận rằng $W$ chuẩn tắc.
:::

::: exercise exr:clt-de-moivre-full {level=3 source=demoivre1738}
De Moivre làm việc với $p = \frac12$ và một $n = 2m$ chẵn, và ông so sánh mỗi xác suất với xác suất ở giữa.

1. Chứng minh rằng $\frac{\mathbb{P}(S_n = m + d)}{\mathbb{P}(S_n = m)} = \prod_{j=1}^{d} \frac{m - j + 1}{m + j}$.
2. Lấy lôgarit và chứng minh rằng tỉ số tiến về $e^{-2d^2/n}$ khi $n \to \infty$ và $\frac{d}{\sqrt n}$ vẫn bị chặn.
3. Với công thức Stirling, chứng minh rằng $\mathbb{P}(S_n = m) \sim \sqrt{\frac{2}{\pi n}}$. Suy ra dạng địa phương của @thm:de-moivre-laplace với $p = \frac12$ mà không dùng hàm $g$ của chứng minh.
:::

::: exercise exr:clt-gamma {level=3}
Cho $S_n$ là tổng của $n$ biến mũ độc lập với kỳ vọng 1, với mật độ gamma $g_n(x) = \frac{x^{n-1}e^{-x}}{(n-1)!}$, và cho $f_n(z) = \sqrt n \, g_n(n + \sqrt n z)$ là mật độ của $Z_n = \frac{S_n - n}{\sqrt n}$. Dùng công thức Stirling và khai triển của $\ln(1 + u)$ để chứng minh rằng $f_n(z) \to \varphi(z)$ với mọi số thực $z$. Đây là một định lý giới hạn địa phương cho mật độ. Sau đó chứng minh rằng đỉnh của $f_n$ ở $z = -\frac{1}{\sqrt n}$.
:::

::: exercise exr:clt-cauchy {level=3}
Cho $X_1, X_2, \ldots$ là i.i.d. Cauchy chuẩn tắc. Hãy chấp nhận sự kiện của @pit:clt-infinite-variance rằng $\overline{X}_n$ là Cauchy chuẩn tắc với mọi $n$.

1. Chứng minh rằng $\mathbb{P}(|\overline{X}_n| > 1) = \frac12$ với mọi $n$, nên luật yếu không đúng.
2. Chứng minh rằng $\frac{S_n}{\sqrt n} = \sqrt n \, \overline{X}_n$ không hội tụ theo phân phối đến biến ngẫu nhiên nào. Dùng việc $\mathbb{P}(|\sqrt n \, \overline{X}_n| \le a) \to 0$ với mọi $a$.
3. Phép đổi thang $a_n$ nào làm $\frac{S_n}{a_n}$ hội tụ theo phân phối, và đến phân phối nào?
:::

::: exercise exr:clt-lindeberg {level=4 source=lindeberg1922}
Cho $X_1, X_2, \ldots$ độc lập với các kỳ vọng $\mu_k$, các phương sai $\sigma_k^2$ và $s_n^2 = \sigma_1^2 + \cdots + \sigma_n^2$.

1. Chứng minh rằng điều kiện Lyapunov kéo theo điều kiện Lindeberg @eq:clt-lindeberg. Trên biến cố $|X_k - \mu_k| > \varepsilon s_n$, hãy so sánh $(X_k - \mu_k)^2$ với $\frac{|X_k - \mu_k|^{2+\delta}}{(\varepsilon s_n)^\delta}$.
2. Chứng minh rằng điều kiện Lindeberg kéo theo $\max_{k \le n} \frac{\sigma_k^2}{s_n^2} \to 0$: không số hạng nào mang một phần cố định của phương sai.
3. Cho $X_k$ có phân phối đều trên $[-k^a, k^a]$ với $a \ge 0$. Kiểm tra điều kiện Lindeberg, và phát biểu kết luận.
4. Cho $X_k = \pm 2^k$ với các xác suất $\frac12$. Chứng minh rằng điều kiện của phần 2 không đúng. $\frac{S_n}{s_n}$ có xấp xỉ chuẩn không?
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao chiều cao của người trưởng thành gần với một phân phối chuẩn, còn thu nhập của họ thì không. Những điều kiện nào của định lý đúng với cái này và không đúng với cái kia?
- Thảo luận với một người bạn: một bản tin nói rằng một cuộc thăm dò 1000 người có “biên sai số 3 điểm”. Điều này có nghĩa là gì, và không có nghĩa là gì? Ai đã chọn xác suất 95 phần trăm?
- Hãy làm một bảng Galton từ một tấm ván, đinh và các viên bi nhỏ, hoặc mô phỏng một bảng. Hãy giải thích cho một người không biết gì về xác suất vì sao đống bi có hình chuông, không dùng công thức.
- Quy tắc “30 quan sát là đủ cho phân phối chuẩn” xuất hiện trong nhiều giáo trình. Hãy tìm một phân phối mà quy tắc này sai nặng, và giải thích sai lầm đó bằng độ lệch.
- Hãy so sánh ba khoảng sai số của một ước lượng Monte Carlo: Chebyshev, Hoeffding và định lý giới hạn trung tâm. Bạn sẽ báo cáo khoảng nào, và vì sao?
