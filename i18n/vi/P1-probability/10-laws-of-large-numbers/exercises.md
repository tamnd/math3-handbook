---
title: Bài tập
source: content/P1-probability/10-laws-of-large-numbers/exercises.md
source_hash: "d57330b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:lln-sample-size {level=1}
Hãy dùng bất đẳng thức Chebyshev, ở dạng của @thm:weak-law, để tìm một cỡ mẫu $n$ trong mỗi trường hợp.

1. Một con xúc xắc cân đối. Cần bao nhiêu lần gieo để trung bình các lần gieo nằm trong khoảng cách $0.1$ quanh $3.5$ với xác suất ít nhất $0.95$?
2. Một đồng xu ra mặt ngửa với một xác suất $p$ chưa biết. Cần bao nhiêu lần tung để tần suất mặt ngửa nằm trong khoảng cách $0.01$ quanh $p$ với xác suất ít nhất $0.9$, với mọi $p$?
3. Một máy rót chai với trung bình 500 ml và độ lệch chuẩn 2 ml. Cần bao nhiêu chai để lượng chứa trung bình nằm trong khoảng cách $0.5$ ml quanh 500 ml với xác suất ít nhất $0.99$?
:::

::: exercise exr:lln-weak-law-examples {level=1}
Cho $X_1, X_2, \ldots$ là i.i.d. Với mỗi phân phối, hãy cho biết @thm:weak-law có áp dụng được không, và nếu có, hãy cho giới hạn của $\overline{X}_n$.

1. Poisson với kỳ vọng $3$ (@def:poisson).
2. Mũ với cường độ $2$ (@def:exponential-law).
3. Đều trên $\{-1, 0, 1\}$.
4. Phân phối Cauchy (@def:cauchy-law).
5. Mật độ $\frac{3}{2} x^{-5/2}$ trên $[1, \infty)$. Ở đây kỳ vọng hữu hạn và phương sai vô hạn. Kết quả nào của @sec:lln-weak-law áp dụng được?
:::

::: exercise exr:lln-modes-examples {level=1}
Cho $U$ có phân phối đều trên $[0, 1]$. Với mỗi dãy, hãy xác định dãy có hội tụ theo xác suất, hầu chắc chắn và theo phân phối hay không, và tìm giới hạn.

1. $X_n = \frac{U}{n}$.
2. $X_n = U^n$.
3. $X_n = n \, \mathbf{1}_{\{U \le 1/n\}}$. Hãy tính thêm $\mathbb{E}[X_n]$. $\mathbb{E}[X_n]$ có dần về kỳ vọng của giới hạn không?
4. $X_n = (-1)^n U$.
:::

::: exercise exr:lln-chernoff-binomial {level=2}
Cho $S_n$ có phân phối nhị thức với các tham số $n$ và $p$, và cho $p < a < 1$.

1. Hãy dùng @thm:chernoff-bound với hàm sinh mômen $(1 - p + pe^t)^n$ để chứng minh rằng $\mathbb{P}(S_n \ge an) \le e^{-n D(a \| p)}$, trong đó $D(a \| p) = a \ln\frac ap + (1 - a) \ln\frac{1 - a}{1 - p}$.
2. Hãy chứng minh rằng $D(a \| p) > 0$, và $D(a \| p) \ge 2(a - p)^2$. Hãy so sánh với @thm:hoeffding.
3. Với $n = 100$, $p = 0.1$ và $a = 0.2$, hãy tính cận Chernoff, cận Chebyshev cho $\mathbb{P}(|S_n - 10| \ge 10)$, và giá trị chính xác $0.0020$.
:::

::: exercise exr:lln-chernoff-poisson {level=2}
Cho $X$ có phân phối Poisson với kỳ vọng $\lambda$, nên $\mathbb{E}[e^{tX}] = e^{\lambda(e^t - 1)}$.

1. Với $a > \lambda$, hãy chứng minh rằng $\mathbb{P}(X \ge a) \le e^{-\lambda} \left( \frac{e\lambda}{a} \right)^a$.
2. Hãy tính cận này với $\lambda = 2$ và $a = 6$, và so sánh với giá trị chính xác $0.0166$ và với bất đẳng thức Markov.
:::

::: exercise exr:lln-chernoff-normal {level=2}
Cho $Z$ có phân phối chuẩn tắc, với $\mathbb{E}[e^{tZ}] = e^{t^2/2}$ (@prop:mgf-normal).

1. Hãy chứng minh rằng $\mathbb{P}(Z \ge a) \le e^{-a^2/2}$ với $a > 0$.
2. Với $a = 3$, hãy so sánh cận $0.0111$ với giá trị thật $0.00135$ và với cận Chebyshev cho $\mathbb{P}(|Z| \ge 3)$.
3. Cho $Z_1, \ldots, Z_n$ là i.i.d. có phân phối chuẩn tắc. Hãy chặn $\mathbb{P}(\overline{Z}_n \ge \varepsilon)$ bằng cùng phương pháp.
:::

::: exercise exr:lln-typewriter {level=2}
Hãy chứng minh đầy đủ các khẳng định của @ex:lln-typewriter.

1. Viết mỗi $n \ge 1$ dưới dạng $n + 1 = 2^k + j$ với $k \ge 1$ và $0 \le j < 2^k$. Hãy chứng minh rằng mảnh thứ $n$ là $[\frac{j}{2^k}, \frac{j + 1}{2^k}]$, rằng $\mathbb{P}(X_n \ne 0) = 2^{-k}$, và rằng $X_n \to 0$ theo xác suất.
2. Hãy chứng minh rằng với mọi $\omega \in [0, 1]$ và mọi $k \ge 1$, có một $n$ với $2^k \le n + 1 < 2^{k+1}$ và $X_n(\omega) = 1$. Hãy suy ra rằng $X_n(\omega)$ không hội tụ với bất kỳ $\omega$ nào.
3. Hãy tìm một dãy con $n_1 < n_2 < \cdots$ với $X_{n_k} \to 0$ hầu chắc chắn.
:::

::: exercise exr:lln-subsequence {level=2}
Cho $X_n \to X$ theo xác suất. Hãy chứng minh rằng có một dãy con $n_1 < n_2 < \cdots$ với $X_{n_k} \to X$ hầu chắc chắn. Hãy chọn $n_k$ với $\mathbb{P}(|X_{n_k} - X| > 2^{-k}) \le 2^{-k}$, và dùng @thm:borel-cantelli-first.
:::

::: exercise exr:lln-constant-limit {level=2}
Cho $c$ là một số, và cho $X_n \to c$ theo phân phối. Hãy chứng minh rằng $X_n \to c$ theo xác suất. Vậy khi giới hạn là một hằng số, hai kiểu hội tụ là như nhau, khác với @ex:lln-flip.
:::

::: exercise exr:lln-uncorrelated {level=2}
Cho $X_1, X_2, \ldots$ có cùng kỳ vọng $\mu$ và phương sai không vượt quá $\sigma^2$, và cho $\operatorname{Cov}(X_i, X_j) = 0$ với $i \ne j$ (@def:covariance).

1. Hãy chứng minh rằng $\operatorname{Var}(S_n) \le n\sigma^2$, và rằng $\overline{X}_n \to \mu$ theo xác suất.
2. Cho $Y_1, Y_2, \ldots$ là i.i.d. với $\mathbb{P}(Y_i = 1) = \mathbb{P}(Y_i = -1) = \frac12$. Cho dãy $X_1, X_2, \ldots$ là $Y_1, Y_2, Y_1 Y_2, Y_3, Y_4, Y_3 Y_4, \ldots$, theo các khối ba phần tử. Hãy chứng minh rằng các $X_n$ đôi một không tương quan nhưng không độc lập, và tìm giới hạn của $\overline{X}_n$.
3. Bây giờ chỉ giả sử $\operatorname{Cov}(X_i, X_j) \le c^{|i - j|}$ với một hằng số $0 \le c < 1$. Hãy chứng minh rằng luật yếu vẫn đúng.
:::

::: exercise exr:lln-hoeffding-poll {level=2}
Một cuộc thăm dò hỏi $n$ người, được chọn một cách độc lập, xem họ có ủng hộ một kế hoạch không. Cho $p$ là tỉ lệ ủng hộ thật.

1. Hãy tìm $n$ sao cho tỉ lệ thăm dò nằm trong khoảng cách $0.02$ quanh $p$ với xác suất ít nhất $0.99$, theo Chebyshev và theo @thm:hoeffding.
2. Cuộc thăm dò dùng $n = 2500$ và tìm được tỉ lệ $0.52$. Hãy cho khoảng Hoeffding với rủi ro $\delta = 0.05$. Bạn có thể nói rằng phần lớn mọi người ủng hộ kế hoạch không?
3. Một tờ báo thực hiện 20 cuộc thăm dò như vậy mỗi năm, mỗi cuộc với rủi ro $0.05$. Hãy dùng cận hợp để chặn xác suất có một khoảng nào đó trong năm bỏ lỡ $p$ của nó.
:::

::: exercise exr:lln-hoeffding-sum {level=2}
Một cửa hàng làm tròn mỗi hóa đơn trong 100 hóa đơn đến euro gần nhất. Các sai số làm tròn độc lập và có phân phối đều trên $[-0.5, 0.5]$. Cho $S$ là tổng sai số.

1. Hãy dùng dạng thứ nhất của @thm:hoeffding để chặn $\mathbb{P}(|S| \ge 10)$ và $\mathbb{P}(|S| \ge 20)$.
2. Hãy chặn cùng các xác suất đó bằng bất đẳng thức Chebyshev. Phương sai của phân phối đều trên $[-0.5, 0.5]$ là $\frac{1}{12}$.
3. Cận nào tốt hơn với 10 euro, và cận nào tốt hơn với 20 euro? Hãy giải thích, dựa vào thông tin mà mỗi bất đẳng thức sử dụng.
:::

::: exercise exr:lln-monte-carlo-ball {level=2 compute=true}
Bài tập này dùng gói `examples/P1/montecarlo`.

1. Hình cầu đơn vị trong $\mathbb{R}^{10}$ có thể tích $\frac{\pi^5}{120} \approx 2.550$. Hãy viết một chương trình lấy $n$ điểm có phân phối đều trong hình lập phương $[-1, 1]^{10}$ và đếm các điểm nằm trong hình cầu. Hãy cho ước lượng thể tích, bằng $1024$ lần tỉ lệ, với một khoảng sai số Hoeffding tại $\delta = 0.05$, với $n = 10^4, 10^5, 10^6$.
2. Tỉ lệ vào khoảng $0.0025$. Hãy giải thích vì sao khoảng sai số lớn so với thể tích. Hãy so sánh nó với khoảng sai số $1.96 \cdot 1024 \cdot \sqrt{\hat p (1 - \hat p)/n}$ của Chương 11.
3. Hãy chạy `Pi` của gói này 1000 lần với $n = 1000$ và $\delta = 0.1$. Hãy đếm các khoảng chứa $\pi$, và so sánh với bảo đảm.
:::

::: exercise exr:lln-lean-strong-law {level=2 lean=true}
Trong Mathlib, `ProbabilityTheory.strong_law_ae_real` là luật mạnh cho các biến thực. Các điều kiện của nó là: `X 0` khả tích, các `X i` độc lập từng đôi, và mỗi `X i` có phân phối của `X 0` (`ProbabilityTheory.IdentDistrib`). Hãy hoàn thành chứng minh.

```lean
open MeasureTheory ProbabilityTheory Filter Topology Finset

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (X : ℕ → Ω → ℝ) (hint : Integrable (X 0) P)
    (hindep : Pairwise fun i j => IndepFun (X i) (X j) P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    ∀ᵐ ω ∂P, Tendsto (fun n : ℕ => (∑ i ∈ range n, X i ω) / n) atTop (𝓝 P[X 0]) := by
  sorry
```

Sau đó hãy giải thích bằng lời cách `MeasureTheory.tendstoInMeasure_of_tendsto_ae` biến kết quả này thành luật yếu. Định lý của Mathlib chỉ đòi hỏi tính độc lập từng đôi. Hãy so sánh điều này với @thm:strong-law.
:::

::: lean exr:lln-lean-strong-law
:::

::: exercise exr:lln-strong-law-details {level=3}
Cho $Y_1, Y_2, \ldots$ là i.i.d. với $\mathbb{E}[Y_i] = 0$, $\mathbb{E}[Y_i^2] = \sigma^2$ và $\mathbb{E}[Y_i^4] = K < \infty$, và cho $T_n = Y_1 + \cdots + Y_n$.

1. Hãy chứng minh rằng $\mathbb{E}[T_n^4] = nK + 3n(n - 1)\sigma^4$ một cách chính xác.
2. Hãy kiểm tra công thức với $n = 2$ và $Y_i = \pm 1$ với xác suất $\frac12$ mỗi giá trị, bằng cách liệt kê bốn kết cục.
3. Một luật mạnh chỉ với mômen bậc hai, dọc theo các số chính phương: hãy chứng minh rằng $\overline{X}_{k^2} \to \mu$ hầu chắc chắn khi các $X_i$ là i.i.d. với phương sai hữu hạn. Hãy dùng Chebyshev và @lem:lln-fast-convergence.
4. Bây giờ giả sử thêm $0 \le X_i \le 1$. Với $k^2 \le n < (k + 1)^2$, hãy chứng minh rằng $\frac{k^2}{n} \overline{X}_{k^2} \le \overline{X}_n \le \frac{(k + 1)^2}{n} \overline{X}_{(k+1)^2}$. Hãy suy ra rằng $\overline{X}_n \to \mu$ hầu chắc chắn.
:::

::: exercise exr:lln-bernstein-lipschitz {level=3}
Cho $f : [0, 1] \to \mathbb{R}$ thỏa mãn $|f(s) - f(t)| \le L |s - t|$ với mọi $s, t$.

1. Hãy dùng @eq:lln-bernstein-mean và bất đẳng thức Jensen để chứng minh rằng $|B_n f(x) - f(x)| \le L \sqrt{\frac{x(1 - x)}{n}} \le \frac{L}{2\sqrt n}$.
2. Cho $f$ có đạo hàm cấp hai liên tục. Hãy chứng minh rằng $|B_n f(x) - f(x)| \le \frac{\lVert f'' \rVert}{8n}$, trong đó $\lVert f'' \rVert$ là giá trị lớn nhất của $|f''|$ trên $[0, 1]$.
3. Hãy so sánh với các sai số của @fig:lln-bernstein và với @exr:fs-bernstein-lipschitz của N1.
:::

::: exercise exr:lln-truncation {level=4 source=khinchin1929}
Luật yếu của Khinchin: cho $X_1, X_2, \ldots$ là i.i.d. với $\mathbb{E}[|X_1|] < \infty$ và kỳ vọng $\mu$. Khi đó $\overline{X}_n \to \mu$ theo xác suất, không cần điều kiện nào về phương sai [@khinchin1929].

1. Với $n \ge 1$ và $i \le n$, cho $Y_{n,i} = X_i \mathbf{1}_{\{|X_i| \le \varepsilon^3 n\}}$. Hãy chứng minh rằng $\mathbb{P}(Y_{n,i} \ne X_i \text{ với ít nhất một } i \le n) \le n \, \mathbb{P}(|X_1| > \varepsilon^3 n)$, và rằng đại lượng này dần về 0. Hãy dùng $n \mathbb{P}(|X_1| > cn) \le \frac1c \mathbb{E}[|X_1| \mathbf{1}_{\{|X_1| > cn\}}]$.
2. Hãy chứng minh rằng $\mathbb{E}[Y_{n,1}] \to \mu$.
3. Hãy chứng minh rằng $\operatorname{Var}(Y_{n,1}) \le \mathbb{E}[Y_{n,1}^2] \le \varepsilon^3 n \, \mathbb{E}[|X_1|]$.
4. Hãy áp dụng bất đẳng thức Chebyshev cho $\frac1n \sum_{i \le n} Y_{n,i}$, và hoàn tất chứng minh.
:::

::: exercise exr:lln-borel-normal {level=4 source=borel1909}
Một số $x \in [0, 1)$ là chuẩn tắc trong hệ cơ số $b$ khi mỗi khối gồm $k$ chữ số có tần suất giới hạn $b^{-k}$ trong khai triển của nó theo cơ số $b$. Năm 1909, Émile Borel chứng minh rằng hầu hết mọi số đều chuẩn tắc trong mọi hệ cơ số [@borel1909].

1. Cho $U$ có phân phối đều trên $[0, 1)$, với các chữ số $D_1, D_2, \ldots$ trong hệ cơ số 10. Hãy chứng minh rằng các chữ số là i.i.d. và có phân phối đều trên $\{0, \ldots, 9\}$, như trong @thm:cp-coin-tossing.
2. Hãy dùng @cor:lln-frequency để chứng minh rằng mỗi chữ số có tần suất giới hạn $\frac{1}{10}$, hầu chắc chắn.
3. Với một khối gồm $k$ chữ số, các biến cố “khối bắt đầu tại vị trí $i$” không độc lập. Hãy chia các vị trí $i$ thành $k$ lớp theo $i \bmod k$, và áp dụng luật mạnh trong mỗi lớp.
4. Tập các cơ số, các khối và các độ dài là đếm được. Hãy suy ra, bằng @thm:union-bound, rằng hầu hết mọi số đều chuẩn tắc trong mọi hệ cơ số. Hãy nêu tên một số không chuẩn tắc trong hệ cơ số 10.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn sự khác nhau giữa “tần suất mặt ngửa gần $\frac12$ sau nhiều lần tung” và “sau nhiều mặt ngửa, mặt sấp trở nên dễ xảy ra hơn”. Câu nào là luật số lớn?
- Thảo luận với một người bạn: một công ty bảo hiểm và một sòng bạc đều dựa vào luật số lớn. Họ cần gì từ khách hàng để luật này hoạt động? Điều gì có thể sai khi các rủi ro phụ thuộc nhau, như trong một trận lũ?
- Hãy giải thích cho một người không biết gì về xác suất vì sao một cuộc thăm dò 2000 người có thể mô tả một đất nước 100 triệu dân. Quy mô của đất nước có quan trọng không?
- Hãy tìm một khẳng định trên báo chí dùng trung bình của nhiều trường hợp. Hãy dùng bất đẳng thức Hoeffding để nói mẫu phải lớn đến đâu thì khẳng định mới đáng tin.
- Dự án nhỏ: ước lượng $\pi$ bằng cách ném gạo lên một hình vuông có vẽ một phần tư hình tròn. Hãy đếm các hạt gạo, cho một khoảng sai số, và thảo luận xem các lần ném có độc lập và đều hay không.
