---
title: Bài tập
source: content/P3-probability-theory/03-independence-zero-one/exercises.md
source_hash: "7bc57606"
translator: agent
reviewed_by: ""
---

::: exercise exr:indep-two-events {level=1}
1. Cho $A$ và $B$ là các biến cố với $\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B)$. Chứng minh rằng các σ-đại số $\sigma(A) = \{\varnothing, A, A^c, \Omega\}$ và $\sigma(B)$ độc lập.
2. Với các biến cố $E_1$, $E_2$ và $E_3$ của @ex:indep-xor, chứng minh rằng hai σ-đại số bất kỳ trong các σ-đại số $\sigma(E_1)$, $\sigma(E_2)$ và $\sigma(E_3)$ đều độc lập, nhưng cả ba thì không.
:::

::: exercise exr:indep-xor-family {level=1}
1. Với $k = 2$, viết ba bit $Y_S$ của @def:indep-pairwise-family cho mỗi hạt giống trong bốn hạt giống, và kiểm tra @prop:indep-xor bằng cách đếm.
2. Với $k = 3$, tìm các tập $\{S, T, U\}$ gồm ba mặt nạ phân biệt với $Y_U = Y_S \oplus Y_T$. Chứng minh rằng có $7$ tập như vậy.
3. Chứng minh rằng ba mặt nạ phân biệt không tạo thành một tập như vậy cho ba bit độc lập toàn phần.
:::

::: exercise exr:indep-tail-examples {level=1}
Tìm σ-đại số đuôi của mỗi dãy sau.

1. $X_n = c_n$ với các hằng số $c_n$.
2. $X_n = X$ với mọi $n$, với một biến ngẫu nhiên $X$.
3. $X_n = \mathbf{1}\{X > n\}$, với một biến ngẫu nhiên $X$ nhận giá trị trong $(0, \infty)$.

Dãy nào trong ba dãy này độc lập? Phần 3 cho thấy điều gì về mệnh đề đảo của luật 0-1 Kolmogorov?
:::

::: exercise exr:indep-joint-cdf {level=2}
1. Dùng @thm:indep-pi-system để chứng minh rằng các biến ngẫu nhiên thực $X$ và $Y$ độc lập khi và chỉ khi $\mathbb{P}(X \le x, Y \le y) = \mathbb{P}(X \le x) \, \mathbb{P}(Y \le y)$ với mọi $x, y \in \mathbb{R}$.
2. Cho $(X, Y)$ có hàm mật độ $f(x, y)$ trên $\mathbb{R}^2$. Chứng minh rằng $X$ và $Y$ độc lập khi và chỉ khi $f(x, y) = g(x) h(y)$ với hầu hết $(x, y)$, trong đó $g$ và $h$ là các hàm mật độ của $X$ và $Y$.
3. Hàm phân phối đồng thời $F(x, y) = \min(x, y)$ trên $[0, 1]^2$ có phải là hàm phân phối của một cặp độc lập không? Cặp nào có hàm phân phối này?
:::

::: exercise exr:indep-pairwise-variance {level=2}
Lấy $k = 10$ và tổng $Z$ của $n = 1023$ bit của họ độc lập từng đôi.

1. Tính $\mathbb{E}[Z]$ và $\operatorname{Var}(Z)$ bằng @prop:indep-variance-pairwise.
2. Chặn $\mathbb{P}(|Z/n - \frac12| \ge 0.1)$ bằng bất đẳng thức Chebyshev.
3. Tìm phân phối chính xác của $Z$ và giá trị chính xác của xác suất trong phần 2. So sánh nó với cận, và với giá trị ứng với $1023$ bit cân đối độc lập toàn phần, giá trị này nhỏ hơn $10^{-9}$.
:::

::: exercise exr:indep-positive-io {level=2}
Cho $S_n = X_1 + \cdots + X_n$ với các bước $X_n = \pm 1$.

1. Chứng minh rằng $\{S_n > 0 \text{ với vô hạn } n\}$ là một biến cố hoán đổi được.
2. Chứng minh rằng nó không phải là một biến cố đuôi. Gợi ý: tìm hai dãy bước chỉ khác nhau ở bước đầu tiên, sao cho một dãy nằm trong biến cố còn dãy kia thì không.
3. Với các bước độc lập và cân đối, dùng @prop:indep-walk-return-01 để tìm xác suất của nó.
:::

::: exercise exr:indep-limsup-tail {level=2}
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên thực, với $S_n = X_1 + \cdots + X_n$.

1. Chứng minh rằng $\limsup_n X_n$ và $\limsup_n S_n / n$ là các biến đuôi.
2. Chứng minh rằng $\limsup_n S_n / \sqrt{n}$ là một biến đuôi. Gợi ý: với $k$ cố định, $S_k / \sqrt{n} \to 0$.
3. Chứng minh rằng $\limsup_n S_n$ không phải lúc nào cũng là một biến đuôi, và rằng nó đo được đối với σ-đại số hoán đổi được.
4. Với các $X_n$ độc lập cùng phân phối, biến nào trong các biến này là hằng số hầu chắc chắn?
:::

::: exercise exr:indep-max-cut {level=2}
1. Cho $G$ là một đồ thị có $m$ cạnh và $v$ đỉnh, với $v < 2^k$. Tô màu đỉnh $j$ bằng bit $Y_S$ của mặt nạ $s = j + 1$ trong họ độc lập từng đôi gồm $k$ bit. Chứng minh rằng trung bình của lát cắt trên $2^k$ hạt giống đúng bằng $m / 2$.
2. Làm điều này cho chu trình có $5$ đỉnh và $k = 3$. Tìm các lát cắt của $8$ hạt giống, trung bình của chúng và lát cắt tốt nhất. Lát cắt tốt nhất có phải là một lát cắt lớn nhất của chu trình không?
:::

::: exercise exr:indep-radius-laws {level=2}
Tìm bán kính hội tụ hầu chắc chắn của $\sum_n X_n z^n$ với các hệ số độc lập có mỗi phân phối sau.

1. Phân phối Cauchy, với hàm mật độ $\frac{1}{\pi (1 + x^2)}$.
2. Phân phối với $\mathbb{P}(|X_1| > t) = 1 / \log t$ khi $t \ge e$.
3. Phân phối với $\mathbb{P}(X_1 = 0) = 1 - \frac1{100}$ và $\mathbb{P}(X_1 = 1) = \frac1{100}$.
:::

::: exercise exr:indep-infinite-mean {level=2}
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối, với $\mathbb{E}|X_1| = \infty$.

1. Chứng minh rằng $\sum_n \mathbb{P}(|X_n| > Kn) = \infty$ với mỗi $K > 0$.
2. Suy ra $\limsup_n |X_n| / n = \infty$ hầu chắc chắn.
3. Suy ra $S_n / n$ không hội tụ về một giới hạn hữu hạn, với xác suất $1$. Gợi ý: $X_n / n = S_n / n - \frac{n - 1}{n} \cdot S_{n-1}/(n - 1)$.
:::

::: exercise exr:indep-grouping-proof {level=3}
1. Viết đầy đủ chứng minh của @thm:indep-grouping. Chứng minh chi tiết rằng lớp $\mathcal{P}_k$ là một π-hệ sinh ra $\mathcal{G}_k$, và rằng quy tắc tích đúng trên lớp này.
2. Cho $X_1, X_2, \ldots$ độc lập. Chứng minh rằng $f(X_1, X_2)$, $g(X_3, X_4, X_5)$ và $h(X_6, X_7, \ldots)$ độc lập, với các hàm Borel $f$, $g$ và một hàm $h$ đo được đối với σ-đại số tích.
3. Chỉ ra bằng một ví dụ rằng định lý sai khi các σ-đại số $\mathcal{F}_i$ chỉ độc lập từng đôi, ngay cả với các khối rời nhau.
:::

::: exercise exr:indep-kochen-stone {level=3}
Cho $A_1, A_2, \ldots$ là các biến cố, $N_n = \sum_{k \le n} \mathbf{1}_{A_k}$ và $m_n = \mathbb{E}[N_n] \to \infty$.

1. Chứng minh rằng $\mathbb{P}(Z > 0) \ge \mathbb{E}[Z]^2 / \mathbb{E}[Z^2]$ với mỗi biến ngẫu nhiên $Z \ge 0$ có $0 < \mathbb{E}[Z^2] < \infty$. Gợi ý: áp dụng bất đẳng thức Cauchy-Schwarz cho $Z = Z \mathbf{1}\{Z > 0\}$.
2. Suy ra $\mathbb{P}(\limsup_n A_n) \ge \limsup_n m_n^2 / \mathbb{E}[N_n^2]$. Đây là dạng bổ đề thứ hai của Erdős và Rényi, và của Kochen và Stone.
3. Chứng minh rằng phần 2 chứa phần 1 của @thm:indep-borel-cantelli-pairwise.
:::

::: exercise exr:indep-hewitt-savage-iid {level=3}
1. Cho $X_1$ là một bit cân đối và $X_n = 0$ với $n \ge 2$. Chứng minh rằng các $X_n$ độc lập, rằng $\{X_n = 1 \text{ với ít nhất một } n\}$ hoán đổi được, và rằng xác suất của nó bằng $\frac12$. Giả thiết nào của @thm:indep-hewitt-savage không thỏa mãn?
2. Tìm bước trong chứng minh của @thm:indep-hewitt-savage dùng giả thiết này.
3. Với các bước thực độc lập cùng phân phối, chứng minh rằng $\{|S_n| \le 1 \text{ với vô hạn } n\}$ có xác suất $0$ hoặc $1$.
:::

::: exercise exr:indep-longest-run-biased {level=3}
Tung một đồng xu có xác suất ra mặt ngửa là $p \in (0, 1)$, và gọi $L_n$ là chuỗi mặt ngửa liên tiếp dài nhất trong $n$ lần tung đầu tiên. Chứng minh rằng $L_n / \log_{1/p} n \to 1$ hầu chắc chắn. Hãy làm theo chứng minh của @prop:indep-longest-run, với $2^{-r}$ được thay bằng $p^r$.
:::

::: exercise exr:indep-grundbegriffe {level=4 source=kolmogorov1933}
Kolmogorov chứng minh luật 0-1 của ông trong một phụ lục của cuốn Grundbegriffe der Wahrscheinlichkeitsrechnung năm 1933. Hãy đọc phụ lục đó và phát biểu định lý của ông bằng ngôn ngữ của chương này. Ông phát biểu nó cho một hàm của dãy, với các xác suất có điều kiện. So sánh phát biểu và chứng minh của ông với chứng minh của @thm:indep-kolmogorov-01, chứng minh này dùng tính độc lập của $\mathcal{T}$ và $\sigma(X_1, X_2, \ldots)$. Sau đó chứng minh luật 0-1 cho biến cố một chuỗi $\sum_n X_n$ các biến độc lập hội tụ, như Kolmogorov phát biểu.
:::

::: exercise exr:indep-hewitt-savage-1955 {level=4 source=hewittsavage1955}
Edwin Hewitt và Leonard Savage công bố bài báo “Symmetric measures on Cartesian products” năm 1955. Hãy đọc phần của bài báo về luật 0-1, và so sánh chứng minh ở đó với chứng minh của @thm:indep-hewitt-savage bằng xấp xỉ. Định lý chính của bài báo mở rộng định lý de Finetti: một dãy hoán đổi được là một hỗn hợp của các dãy độc lập cùng phân phối. Hãy phát biểu nó cho các dãy bit, và chỉ ra bằng bình Pólya, hoặc bằng $X_n = B$ với một bit cân đối $B$, rằng một dãy hoán đổi được không nhất thiết có σ-đại số hoán đổi được tầm thường.
:::

::: exercise exr:indep-longest-run-compute {level=2 compute=true}
Dùng `LongestRunPrefixes` của `examples/P3/zeroone` để tính $L_n$ với $n = 10^3, 10^4, \ldots, 10^7$ trên mười hạt giống $2, \ldots, 11$, và hiệu $L_n - \log_2 n$. Dùng các hạt giống của `newRNG` trong tệp kiểm thử. Tính kỳ vọng chính xác $\mathbb{E}[L_n]$ bằng `MeanLongestRun` với $n = 10^3, 10^4, 10^5$, và so sánh nó với $\log_2 n - \frac23$. Độ phân tán của $L_n - \log_2 n$ trên các hạt giống lớn đến đâu, và nó có tăng theo $n$ không? Điều này nói gì về tốc độ hội tụ $L_n / \log_2 n \to 1$?
:::

::: exercise exr:indep-lean {level=2 lean=true}
Trong Mathlib, `iIndep m μ` nói rằng các σ-đại số `m n` độc lập dưới `μ`, và `limsup m atTop` là σ-đại số đuôi của chúng. `iIndepSet s μ` nói rằng các biến cố `s n` độc lập. Hãy chứng minh luật 0-1 Kolmogorov từ sự kiện σ-đại số đuôi độc lập với chính nó, và chứng minh luật 0-1 cho biến cố có vô hạn biến cố xảy ra trong một dãy các biến cố độc lập.

```lean
open MeasureTheory ProbabilityTheory Filter

example {Ω : Type*} {m0 : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    {m : ℕ → MeasurableSpace Ω} (h_le : ∀ n, m n ≤ m0) (h_indep : iIndep m μ)
    {t : Set Ω} (ht : MeasurableSet[limsup m atTop] t) :
    μ t = 0 ∨ μ t = 1 := by
  sorry

example {Ω : Type*} {m0 : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    {s : ℕ → Set Ω} (hs : ∀ n, MeasurableSet (s n)) (h : iIndepSet s μ) :
    μ (limsup s atTop) = 0 ∨ μ (limsup s atTop) = 1 := by
  sorry
```
:::
