---
title: "Bài tập"
source: content/P8-high-dimensional-probability/01-sub-gaussian/exercises.md
source_hash: "c0bcb30e"
translator: agent
reviewed_by: ""
---

::: exercise exr:sgv-constant {level=1}
Cho $X = a$ với xác suất 1. Hãy tìm $\lVert X \rVert_{\psi_2}$ và $\lVert X \rVert_{\psi_1}$. Giá trị $\lVert X - \mathbb{E}[X] \rVert_{\psi_2}$ là bao nhiêu?
:::

::: exercise exr:sgv-sixes {level=1}
Gieo một con xúc xắc cân đối 600 lần. Hãy chặn xác suất có ít nhất 140 mặt sáu bằng các bất đẳng thức của Chebyshev, Hoeffding và Bernstein. Giá trị chính xác là $1.7 \cdot 10^{-5}$. Mỗi cận dùng tính chất nào của con xúc xắc?
:::

::: exercise exr:sgv-which {level=1}
Cho $X$ là một biến Gauss chuẩn tắc. Trong các biến $X$, $X^2$ và $e^X$, những biến nào là dưới Gauss, và những biến nào là dưới mũ?
:::

::: exercise exr:sgv-best-lambda {level=1}
Trong chứng minh của @thm:sgv-bernstein, hãy tìm giá trị nhỏ nhất của $V\lambda^2 - \lambda t$ trên $0 \le \lambda \le \frac{1}{M}$ với mỗi $t \ge 0$. Khi $t$ lớn, ta mất bao nhiêu khi dùng số mũ đơn giản hơn $-\frac{t}{2M}$ của định lý?
:::

::: exercise exr:sgv-tails-moments {level=2}
Hãy chứng minh “(1) kéo theo (2)” trong @thm:sgv-equivalence: nếu $\mathbb{P}(|X| \ge t) \le 2e^{-t^2/K^2}$ với mọi $t \ge 0$ thì $\lVert X \rVert_{L^p} \le K\sqrt{p}$ với $p \ge 2$ và $\lVert X \rVert_{L^p} \le K\sqrt{2p}$ với $1 \le p < 2$.
:::

::: exercise exr:sgv-uniform {level=2}
Cho $X$ có phân phối đều trên $[-1, 1]$, và đặt $z = \lVert X \rVert_{\psi_2}^{-2}$. Hãy chứng tỏ $\sum_{k \ge 1} \frac{z^k}{k!\,(2k + 1)} = 1$, và dùng các số hạng có $k \le 6$ để tìm $\lVert X \rVert_{\psi_2}$ với hai chữ số thập phân đúng. Hãy so sánh giá trị này với cận cho mọi biến có $|X| \le 1$.
:::

::: exercise exr:sgv-psi1-proof {level=2}
Hãy chứng minh các phần còn lại của @prop:sgv-psi1: (3) kéo theo (1), (1) kéo theo (2), (2) kéo theo (3), (1) kéo theo (3), và (4) kéo theo kỳ vọng bằng 0 cùng với (1), với các hằng số nêu ở đó.
:::

::: exercise exr:sgv-poisson-lower {level=2}
Cho $X$ có phân phối Poisson với kỳ vọng $\mu > 0$. Hãy chứng tỏ $\mathbb{P}(X \le \mu - t) \le e^{-t^2/(2\mu)}$ với $0 \le t \le \mu$. Đuôi trên nặng hơn (@prop:sgv-poisson). Hãy so sánh cận này với giá trị chính xác $1.1 \cdot 10^{-5}$ của $\mathbb{P}(X \le 60)$ khi $\mu = 100$.
:::

::: exercise exr:sgv-nonnegative {level=2}
Cho $X_1, \ldots, X_n$ độc lập và không âm với $0 < \mathbb{E}[X_i^2] < \infty$. Đặt $m = \sum_i \mathbb{E}[X_i]$ và $B = \sum_i \mathbb{E}[X_i^2]$. Hãy chứng tỏ $\mathbb{P}(\sum_i X_i \le m - t) \le e^{-t^2/(2B)}$ với $t \ge 0$. Vì sao không thể có một cận như vậy cho đuôi trên?
:::

::: exercise exr:sgv-median-of-means {level=2}
Cho $X_1, \ldots, X_{km}$ độc lập và có cùng phân phối, với kỳ vọng $\mu$ và phương sai $\sigma^2$, trong đó ta chỉ biết rằng phương sai hữu hạn. Chia chúng thành $k$ khối, mỗi khối gồm $m$ biến, lấy trung bình của mỗi khối, và gọi $\hat\mu$ là một trung vị của $k$ trung bình này.

1. Hãy chứng tỏ $\mathbb{P}(|\hat\mu - \mu| > 2\sigma/\sqrt{m}) \le e^{-k/8}$.
2. Cho $0 < \delta < 1$, $k = \lceil 8\log\frac{1}{\delta} \rceil$ và $n = km$. Hãy chứng tỏ $|\hat\mu - \mu| \le 2\sigma\sqrt{k/n}$ với xác suất ít nhất là $1 - \delta$. Hãy so sánh kết quả này với cận mà bất đẳng thức Chebyshev đưa ra cho trung bình thông thường của $n$ biến.
:::

::: exercise exr:sgv-gaussian-max {level=3}
Hãy chứng minh @prop:sgv-gaussian-maximum. Hãy dùng $\mathbb{P}(g \ge u) \ge \frac{1}{\sqrt{2\pi}}e^{-(u + 1)^2/2}$ với $u \ge 0$, và chú ý đến biến cố giá trị lớn nhất là số âm.
:::

::: exercise exr:sgv-khinchin-l1 {level=3}
Đặt $S = \sum_i a_i\varepsilon_i$ với các dấu ngẫu nhiên độc lập.

1. Hãy chứng tỏ $\mathbb{E}[S^4] = 3|a|^4 - 2\sum_i a_i^4$, và suy ra $\mathbb{E}|S| \ge |a|/\sqrt{3}$.
2. Gọi $c(K)$ là hằng số lớn nhất sao cho $\mathbb{E}|S| \ge c(K)|a|$ đúng trong @thm:sgv-khinchin với $p = 1$. Hãy dùng @eq:sgv-three-points để chứng tỏ $c(K)$ tiến tới 0 khi $K \to \infty$.
:::

::: exercise exr:sgv-boosting {level=3}
Một chương trình ngẫu nhiên trả lời một câu hỏi bằng có hoặc không. Câu trả lời của chương trình đúng với xác suất $\frac{1}{2} + \delta$, trong đó $0 < \delta < \frac{1}{2}$. Chạy chương trình $N$ lần một cách độc lập, với $N$ lẻ, và lấy câu trả lời chiếm đa số.

1. Hãy chứng tỏ đa số sai với xác suất không quá $e^{-2\delta^2N}$. Cho $0 < \eta < 1$. Bao nhiêu lần chạy là đủ để sai với xác suất không quá $\eta$?
2. Hãy chứng tỏ đa số đúng với xác suất không quá $\frac{1}{2} + \delta\sqrt{N}$. Vậy cỡ $\delta^{-2}$ trong phần 1 là cần thiết.
:::

::: exercise exr:sgv-sparse-degrees {level=3}
Hãy chứng minh phần 2 của @prop:sgv-degrees. Hãy tính phương sai của số $Y$ các đỉnh bậc $k$, và tách biến cố $D_1 = D_2 = k$ theo cạnh giữa các đỉnh 1 và 2.
:::

::: exercise exr:sgv-kearns-saul {level=3}
Cho $\xi$ bằng 1 với xác suất $p$ và bằng 0 với xác suất $1 - p$, trong đó $0 < p < 1$ và $p \ne \frac{1}{2}$. Hãy chứng tỏ $\mathbb{E}[e^{\lambda(\xi - p)}] \le e^{c(p)\lambda^2}$ với mọi $\lambda \in \mathbb{R}$, trong đó $c(p) = \frac{1 - 2p}{4}\big/\log\frac{1 - p}{p}$, và chứng tỏ không thể thay $c(p)$ bằng một hằng số nhỏ hơn. Bất đẳng thức Hoeffding dùng $c = \frac{1}{8}$ với mọi $p$. Với $p = 0.01$, số mũ cho đuôi của một biến nhị thức được cải thiện thế nào?
:::

::: exercise exr:sgv-best-constant {level=4 source=latalaoleszkiewicz1994}
Đặt $S = \sum_{i=1}^n a_i\varepsilon_i$ với các dấu ngẫu nhiên độc lập. Hãy chứng minh rằng $\mathbb{E}|S| \ge \frac{1}{\sqrt{2}}|a|$, và rằng hằng số $\frac{1}{\sqrt{2}}$ là tốt nhất. Với $x \in \{-1, 1\}^n$, hãy viết $f(x) = |\sum_i a_ix_i|$ thành một tổ hợp của các tích $w_A(x) = \prod_{i \in A}x_i$, và khảo sát toán tử $Lf(x) = \frac{1}{2}\sum_i (f(x) - f(x^{(i)}))$, trong đó $x^{(i)}$ là $x$ với dấu của tọa độ thứ $i$ được đổi.
:::

::: exercise exr:sgv-ratio {level=2 compute=true}
Hãy tính tỉ số của đuôi chính xác $\mathbb{P}(S \ge k)$ và cận Bennett khi $S$ có phân phối $\operatorname{Bin}(n, p)$. Lấy $p = 0.5, 0.1, 0.01$ và $n = 100, 1000, 10000$, và lấy $k$ là số nguyên nhỏ nhất lớn hơn kỳ vọng ít nhất $z$ độ lệch chuẩn, với $z = 2$ và $z = 4$. Hãy so sánh các tỉ số với $\frac{1}{z\sqrt{2\pi}}$, và giải thích điều bạn thấy.
:::

::: exercise exr:sgv-lean-sign {level=2 lean=true}
Hãy chứng minh bằng Lean rằng một dấu ngẫu nhiên có hàm sinh mômen $\cosh\lambda$, và rằng hàm này không vượt quá $e^{\lambda^2/2}$. Phân phối là một tổng của hai bội của độ đo Dirac. Mathlib có khẳng định thứ hai dưới tên `Real.cosh_le_exp_half_sq`.

```lean
open MeasureTheory

example (l : ℝ) :
    ∫ x, Real.exp (l * x)
        ∂((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = Real.cosh l ∧ Real.cosh l ≤ Real.exp (l ^ 2 / 2) := by
  sorry
```
:::
