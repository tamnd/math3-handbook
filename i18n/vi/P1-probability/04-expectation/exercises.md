---
title: Bài tập
source: content/P1-probability/04-expectation/exercises.md
source_hash: "4f2b0f7a"
translator: agent
reviewed_by: ""
---

::: exercise exr:exp-means-variances {level=1}
Tìm kỳ vọng và phương sai của mỗi biến ngẫu nhiên sau.

1. $X$ có phân phối đều trên $\{1, 2, \ldots, n\}$.
2. $X$ có mật độ $3x^2$ trên $[0, 1]$.
3. $X$ với $\mathbb{P}(X = -1) = \mathbb{P}(X = 1) = \frac14$ và $\mathbb{P}(X = 0) = \frac12$.
:::

::: exercise exr:exp-lotus-compute {level=1}
Cho $X$ có phân phối đều trên $[0, 2]$. Dùng @thm:lotus để tìm $\mathbb{E}[X^3]$, $\mathbb{E}[e^X]$ và $\mathbb{E}\big[\frac{1}{1 + X}\big]$. So sánh mỗi kết quả với giá trị của hàm tương ứng tại $\mathbb{E}[X] = 1$.
:::

::: exercise exr:exp-indicators {level=1}
Cho $A$ và $B$ là các biến cố.

1. Chứng minh rằng $\mathbb{E}[\mathbf{1}_A^k] = \mathbb{P}(A)$ với mọi $k \ge 1$.
2. Với giá trị nào của $\mathbb{P}(A)$ thì $\operatorname{Var}(\mathbf{1}_A)$ lớn nhất?
3. Chứng minh rằng $\mathbf{1}_A \mathbf{1}_B = \mathbf{1}_{A \cap B}$ và $\mathbf{1}_{A \cup B} = \mathbf{1}_A + \mathbf{1}_B - \mathbf{1}_{A \cap B}$. Lấy kỳ vọng hai vế, và so sánh với @thm:probability-properties.
:::

::: exercise exr:exp-markov-chebyshev {level=1}
Số khách $X \ge 0$ vào một cửa hàng trong một giờ có kỳ vọng 5.

1. Chặn $\mathbb{P}(X \ge 20)$ bằng bất đẳng thức Markov.
2. Bây giờ giả sử thêm rằng $\operatorname{Var}(X) = 4$. Chặn $\mathbb{P}(X \ge 20)$ bằng bất đẳng thức Chebyshev.
3. Chặn dưới $\mathbb{P}(1 < X < 9)$.
:::

::: exercise exr:exp-geometric-tail {level=2}
Gọi $N$ là số lần tung một đồng xu có xác suất ra mặt ngửa $q \in (0, 1]$ cho đến khi ra mặt ngửa lần đầu.

1. Tìm $\mathbb{P}(N \ge n)$, và dùng @prop:tail-formula để tìm $\mathbb{E}[N]$.
2. Với một số nguyên $m \ge 1$, tìm $\mathbb{E}[\min(N, m)]$ bằng công thức đuôi.
3. Một người chơi tung đồng xu cho đến khi ra mặt ngửa lần đầu, nhưng tung nhiều nhất $m$ lần. Với $q = \frac12$, $m$ phải lớn đến đâu để số lần tung kỳ vọng ít nhất bằng $99\%$ của $\mathbb{E}[N]$?
:::

::: exercise exr:exp-affine-variance {level=2}
1. Chứng minh $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ từ @def:variance, không dùng công thức $\mathbb{E}[X^2] - \mathbb{E}[X]^2$.
2. Điểm thi $X$ có kỳ vọng 50 và độ lệch chuẩn 10. Tìm các số $a > 0$ và $b$ sao cho $aX + b$ có kỳ vọng 100 và độ lệch chuẩn 15.
3. Cho $\sigma_X > 0$. Chứng minh rằng $Z = (X - \mu)/\sigma_X$ có kỳ vọng 0 và phương sai 1.
:::

::: exercise exr:exp-empty-boxes {level=2}
Thả $n$ quả bóng vào $n$ cái hộp, mỗi quả bóng vào một hộp được chọn ngẫu nhiên với khả năng như nhau, độc lập với các quả bóng khác.

1. Dùng các hàm chỉ thị để chứng minh rằng số hộp rỗng kỳ vọng là $n (1 - \frac1n)^n$.
2. Chứng minh rằng số này chia cho $n$ dần tới $\frac1e$.
3. Tìm số hộp kỳ vọng chứa đúng một quả bóng.
:::

::: exercise exr:exp-best-constant {level=2}
Cho $\mathbb{E}[X^2] < \infty$ và $\mu = \mathbb{E}[X]$.

1. Chứng minh rằng $\mathbb{E}[(X - c)^2] = \operatorname{Var}(X) + (\mu - c)^2$ với mọi số $c$.
2. Suy ra rằng kỳ vọng là hằng số dự đoán tốt nhất cho $X$ theo nghĩa sai số bình phương trung bình.
3. Với $X$ có phân phối đều trên $\{0, 1, 5\}$, hãy so sánh sai số bình phương trung bình của dự đoán $\mu$ với sai số của trung vị 1.
:::

::: exercise exr:exp-exponential-moments {level=2}
Cho $X$ có phân phối mũ với cường độ $\lambda > 0$. Bằng quy nạp theo $k$ và tích phân từng phần, hãy chứng minh rằng $\mathbb{E}[X^k] = \frac{k!}{\lambda^k}$ với $k = 0, 1, 2, \ldots$ Sau đó tìm mômen trung tâm cấp ba $\mathbb{E}[(X - \frac1\lambda)^3]$.
:::

::: exercise exr:exp-running-means {level=2 compute=true}
Bài tập này dùng gói `examples/P1/runningmean`.

1. Cho $U$ có phân phối đều trong $(0, 1)$. Chứng minh rằng $\tan(\pi(U - \frac12))$ có hàm phân phối $\frac12 + \frac1\pi \arctan x$, nên nó có phân phối Cauchy.
2. Viết một chương trình tính các trung bình lũy tiến của $10^6$ mẫu Cauchy và của $10^6$ mẫu chuẩn tắc. In chúng ra tại $n = 10, 100, \ldots, 10^6$, và so sánh với bảng của @sec:exp-densities.
3. Thực hiện 400 lần chạy, mỗi lần 1000 mẫu, và đếm số lần chạy có trung bình cuối cùng nằm ngoài $[-1, 1]$, cho cả hai phân phối. Hãy giải thích các con số đếm được.
:::

::: exercise exr:exp-lean-chebyshev {level=2 lean=true}
Trong Mathlib, kỳ vọng của `X` theo độ đo `P` là tích phân `P[X]`, và `variance X P` là phương sai. Điều kiện `MemLp X 2 P` nói rằng $\mathbb{E}[X^2] < \infty$. Bất đẳng thức Chebyshev là định lý `ProbabilityTheory.meas_ge_le_variance_div_sq`. Hãy hoàn thành chứng minh.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (X : Ω → ℝ) (hX : MemLp X 2 P) (t : ℝ) (ht : 0 < t) :
    P {ω | t ≤ |X ω - P[X]|} ≤ ENNReal.ofReal (variance X P / t ^ 2) := by
  sorry
```
:::

::: lean exr:exp-lean-chebyshev
:::

::: exercise exr:exp-jensen-cases {level=3}
Chứng minh @thm:jensen mà không dùng @def:expectation-general, trong hai trường hợp của chương này.

1. Cho $X$ rời rạc nhận giá trị trong một khoảng mở $I$, và cho $\varphi$ lồi trên $I$, với $\sum |x| \, p_X(x) < \infty$ và $\sum |\varphi(x)| \, p_X(x) < \infty$. Chứng minh $\varphi(\mathbb{E}[X]) \le \mathbb{E}[\varphi(X)]$ chỉ bằng các tổng.
2. Làm tương tự cho $X$ có mật độ, chỉ bằng các tích phân.
3. Cho $\varphi$ lồi ngặt. Chứng minh rằng dấu bằng chỉ xảy ra khi $\mathbb{P}(X = \mathbb{E}[X]) = 1$.
:::

::: exercise exr:exp-cauchy-no-mean {level=3}
Cho $f(x) = \frac{1}{\pi(1 + x^2)}$ là mật độ Cauchy.

1. Chứng minh rằng $\int_{-b}^{b} x f(x) \, dx = 0$ với mọi $b > 0$.
2. Chứng minh rằng $\int_{-b}^{2b} x f(x) \, dx \to \frac{\ln 2}{\pi}$ khi $b \to \infty$.
3. Với mỗi số $L$, hãy tìm một cách cho hai đầu mút dần ra vô cùng sao cho các tích phân dần tới $L$. Giải thích vì sao điều này cho thấy phân phối Cauchy không có kỳ vọng.
4. Chứng minh rằng $\mathbb{E}[|X|^r] < \infty$ với $0 < r < 1$.
:::

::: exercise exr:exp-lyapunov {level=3}
Cho $0 < r < s$, và cho $\mathbb{E}[|X|^s] < \infty$. Dùng @thm:jensen với $\varphi(y) = y^{s/r}$ trên $(0, \infty)$ để chứng minh
$$ \big(\mathbb{E}[|X|^r]\big)^{1/r} \le \big(\mathbb{E}[|X|^s]\big)^{1/s} . $$
Hãy cẩn thận với trường hợp $\mathbb{P}(X = 0) > 0$. So sánh với @prop:exp-lower-moments.
:::

::: exercise exr:exp-tail-moments {level=3}
1. Cho $N$ nhận giá trị trong $\{0, 1, 2, \ldots\}$. Chứng minh rằng $\mathbb{E}[N^2] = \sum_{n \ge 1} (2n - 1) \, \mathbb{P}(N \ge n)$.
2. Cho $X \ge 0$ có một mật độ liên tục từng khúc. Chứng minh rằng $\mathbb{E}[X^k] = \int_0^\infty k x^{k-1} \, \mathbb{P}(X > x) \, dx$ với $k \ge 1$.
3. Dùng phần 1 để tìm phương sai của lần tung đầu tiên ra mặt ngửa $N$ của một đồng xu có xác suất ra mặt ngửa $q$.
:::

::: exercise exr:exp-st-petersburg {level=4 source=feller1945}
Trong trò chơi St Petersburg của @sec:exp-tail, tiền thắng của một ván là $Y = 2^N$ [@bernoulli1738]. Gọi $S_n$ là tổng tiền thắng của $n$ ván độc lập. Năm 1945, William Feller chứng minh rằng $\frac{S_n}{n \log_2 n} \to 1$ theo xác suất: với mọi $\varepsilon > 0$, $\mathbb{P}\big(\big|\frac{S_n}{n \log_2 n} - 1\big| > \varepsilon\big) \to 0$.

1. Đặt $b_n = n \log_2 n$, và cắt mỗi khoản tiền thắng tại $b_n$: $Y' = Y$ khi $Y \le b_n$, và $Y' = 0$ trong trường hợp còn lại. Chứng minh rằng xác suất để một trong $n$ khoản tiền thắng vượt quá $b_n$ dần tới 0.
2. Chứng minh rằng $\mathbb{E}[Y'] = \log_2 b_n + O(1)$ và $\operatorname{Var}(Y') \le \mathbb{E}[Y'^2] \le 2 b_n$.
3. Dùng bất đẳng thức Chebyshev cho tổng $S_n'$ của các khoản tiền thắng đã cắt, cùng với sự kiện (Chương 7) rằng phương sai của các biến độc lập thì cộng được, để hoàn thành chứng minh.
4. Kết quả này nói gì về một giá công bằng cho mỗi ván khi bạn chơi $n$ ván?
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao giá trị trung bình 3.5 vẫn có nghĩa với một con xúc xắc không bao giờ ra 3.5. Dùng hình ảnh điểm cân bằng trong @fig:exp-balance.
- Thảo luận với một bạn cùng học: bạn có trả 20 euro để chơi trò St Petersburg một lần không? Còn 20 euro mỗi ván cho một triệu ván thì sao? So sánh câu trả lời của bạn với ba câu trả lời của @sec:exp-tail.
- Hãy giải thích cho một người không biết gì về xác suất sự khác nhau giữa “thu nhập trung bình” và “một thu nhập điển hình”. Đại lượng nào thay đổi nhiều hơn khi một tỉ phú chuyển đến sống ở một thị trấn?
- Tìm một đại lượng trên báo chí chỉ được công bố dưới dạng giá trị trung bình. Bạn cần biết gì về độ phân tán của nó? Dùng bất đẳng thức Chebyshev để nói xem giá trị trung bình cho bạn biết điều gì khi không có dữ liệu nào khác.
- Dự án nhỏ: thu thập 100 thời gian chờ (chờ xe buýt, thang máy hoặc một trang web). Tính trung bình lũy tiến và độ lệch chuẩn, vẽ trung bình lũy tiến theo $n$, và cho biết nó có ổn định hay không.
