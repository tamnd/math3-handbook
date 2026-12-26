---
title: "Bài tập"
source: content/P5-information-theory/04-equipartition/exercises.md
source_hash: "0268fc34"
translator: agent
reviewed_by: ""
---

::: exercise exr:aepr-four-tosses {level=1}
Một đồng xu cho $1$ với xác suất $\frac14$, và $n = 4$. Liệt kê các tập điển hình $T_{0.1}^4$ và $T_{0.4}^4$. Mỗi tập có bao nhiêu từ, và có xác suất bao nhiêu? Từ có xác suất lớn nhất có thuộc các tập này không?
:::

::: exercise exr:aepr-count-types {level=1}
1. Có bao nhiêu kiểu với hai chữ cái và độ dài $n$?
2. Tính $\lvert T(P) \rvert$ và $2^{nH(P)}$ với $n = 10$ và các kiểu $(\frac12, \frac12)$ và $(\frac15, \frac45)$.
:::

::: exercise exr:aepr-triangle {level=1}
Một người đi bộ trên các đỉnh của một tam giác đi đến đỉnh tiếp theo theo chiều kim đồng hồ với xác suất $a$, và ngược chiều kim đồng hồ với xác suất $1 - a$, trong đó $0 \le a \le 1$. Tìm tốc độ entropy của bước ngẫu nhiên dừng. Với $a$ nào tốc độ này lớn nhất, và với $a$ nào nó bằng $0$?
:::

::: exercise exr:aepr-uniform-variance {level=1}
Tính phương sai thông tin của phân phối đều trên $k$ chữ cái, và của phân phối $(\frac12, \frac14, \frac14)$. Phân phối thứ hai có số hạng hiệu chỉnh $\sqrt{nV} \, Q^{-1}(0.01)$ bằng bao nhiêu với $n = 400$?
:::

::: exercise exr:aepr-graph-walk {level=2}
Cho $G$ là một đồ thị hữu hạn liên thông có $m \ge 1$ cạnh. Bước ngẫu nhiên đi từ mỗi đỉnh đến một đỉnh kề được chọn đều, và bắt đầu với phân phối dừng của nó (@ex:markov-graph-walk).

1. Chỉ ra rằng tốc độ entropy của bước ngẫu nhiên là $\frac1{2m} \sum_v \deg(v) \log \deg(v)$.
2. Tìm tốc độ này cho một hình sao có $m$ lá và cho một đường đi có $m \ge 2$ cạnh.
:::

::: exercise exr:aepr-mean-falls {level=2}
Cho $X_1, X_2, \ldots$ là một nguồn dừng. Chỉ ra rằng $\frac1{n+1} H(X^{n+1}) \le \frac1n H(X^n)$ với mọi $n \ge 1$. Khi nào dấu bằng xảy ra?
:::

::: exercise exr:aepr-hoeffding {level=2}
Cho $p$ là một phân phối trên $\mathcal{X}$ có giá trị lớn nhất $p_{\max}$ và giá trị dương nhỏ nhất $p_{\min} < p_{\max}$.

1. Dùng @thm:hoeffding, chỉ ra rằng xác suất nằm ngoài $T_\varepsilon^n$ không vượt quá $2 \exp(-2 n \varepsilon^2/\Delta^2)$ với $\Delta = \log \frac{p_{\max}}{p_{\min}}$.
2. Với đồng xu có xác suất $0.1$ và $\varepsilon = 0.05$, so sánh cận này với @eq:aepr-chebyshev khi $n = 1000$, $5000$ và $10000$.
:::

::: exercise exr:aepr-random-box {level=2}
Một hình hộp trong $n$ chiều có các độ dài cạnh $X_1, \ldots, X_n$ độc lập và có phân phối đều trên $(0, 1)$. Gọi $W_n = X_1 \cdots X_n$ là thể tích của nó. Một hình lập phương có cùng thể tích thì có cạnh $W_n^{1/n}$. Chỉ ra rằng cạnh này tiến tới $\frac1e$ với xác suất một. So sánh nó với cạnh của một hình lập phương có thể tích $\mathbb{E} W_n$, và giải thích sự khác biệt.
:::

::: exercise exr:aepr-function-rate {level=2}
Cho $X_1, X_2, \ldots$ là một nguồn dừng và $Y_i = f(X_i)$ với một hàm $f$.

1. Chỉ ra rằng tốc độ entropy của $Y$ không vượt quá tốc độ entropy của $X$.
2. Đưa ra một ví dụ có $H(Y_1) < H(X_1)$ mà hai tốc độ bằng nhau và dương.
:::

::: exercise exr:aepr-golden {level=2}
Một xích trên $\{0, 1\}$ đi từ $0$ đến $1$ với xác suất $a$, trong đó $0 < a \le 1$, và từ $1$ luôn đi đến $0$. Vậy từ $11$ không bao giờ xuất hiện. Tìm tốc độ entropy, và chỉ ra rằng giá trị lớn nhất của nó là $\log \frac{1 + \sqrt5}2 = 0.694$. Với $a$ nào ta được giá trị này?
:::

::: exercise exr:aepr-exact-type {level=2}
Cho $0 < a < 1$ là số hữu tỉ, và cho $n$ chạy qua các số mà $an$ là số nguyên.

1. Dùng @thm:stirling, chỉ ra rằng $\log \binom n{an} = n h(a) - \frac12 \log(2 \pi n a (1 - a)) + r_n$ với $r_n \to 0$. Kiểm tra bằng số với $n = 1000$ và $a = 0.1$.
2. Một từ gồm $n$ bit được lưu trong hai phần: trước hết là số chữ số $1$ của nó, sau đó là số thứ tự của nó trong một danh sách các từ có cùng số chữ số $1$. So sánh độ dài này với $n h(\frac kn)$, trong đó $k$ là số chữ số $1$.
:::

::: exercise exr:aepr-rate-zero {level=2}
Chọn một số ngẫu nhiên $M \ge 1$ với $\mathbb{P}(M = m) = 2^{-m}$, rồi chọn $U$ có phân phối đều trên $\{0, 1, \ldots, M - 1\}$. Đặt $X_i = 1$ nếu $i - U$ là một bội của $M$, và $X_i = 0$ trong trường hợp ngược lại. Chỉ ra rằng nguồn này là nguồn dừng với tốc độ entropy $0$, nhưng $H(X_n \mid X^{n-1}) > 0$ với mọi $n$.
:::

::: exercise exr:aepr-graph-rate {level=3}
Cho $S$ là tập đỉnh của một đồ thị có hướng hữu hạn, trong đó có một đường đi từ mỗi đỉnh đến mỗi đỉnh. Đặt $A(x, y) = 1$ nếu có một cạnh từ $x$ đến $y$, và $A(x, y) = 0$ trong trường hợp ngược lại. Theo một định lý của Perron và Frobenius mà bạn được phép dùng, nếu đồ thị có ít nhất một cạnh thì có $\lambda > 0$ và $v : S \to (0, \infty)$ sao cho $\sum_y A(x, y) v(y) = \lambda v(x)$ với mọi $x$.

1. Chỉ ra rằng $Q(x, y) = \frac{A(x, y) v(y)}{\lambda v(x)}$ là ma trận chuyển của một xích tối giản, và tốc độ entropy của xích là $\log \lambda$.
2. Chỉ ra rằng mỗi xích dừng đi theo các cạnh của đồ thị có tốc độ entropy không vượt quá $\log \lambda$.
3. Chỉ ra rằng mỗi giá trị riêng $\mu$ của $A$ thỏa mãn $\lvert \mu \rvert \le \lambda$. Kiểm tra phần 2 với @exr:aepr-golden.
:::

::: exercise exr:aepr-universal-exponent {level=3}
Cho $p(a) > 0$ với mọi $a \in \mathcal{X}$, và $H(p) < R < \log \lvert \mathcal{X} \rvert$. Chỉ ra rằng số mũ $E$ trong @thm:aepr-universal là chính xác: $-\frac1n \log p^n(A_n^c) \to E$.
:::

::: exercise exr:aepr-zero-variance {level=3}
1. Cho $p$ là phân phối đều trên một giá gồm $k \ge 2$ chữ cái. Chỉ ra rằng $\log N_n(\delta) - nH(p) \to \log(1 - \delta)$ với mỗi $\delta$ trong $(0, 1)$.
2. Bây giờ cho $p$ là một phân phối bất kỳ, và giả sử $\log N_n(\delta) - nH(p)$ bị chặn với một giá trị $\delta \ne \frac12$. Chỉ ra rằng $p$ là phân phối đều trên giá của nó.
3. Vì sao phần 2 loại trừ $\delta = \frac12$?
:::

::: exercise exr:aepr-exponential {level=4 source=birch1962}
Trong @prop:aepr-hidden, cho mọi xác suất chuyển đều dương, với giá trị nhỏ nhất $m$ và giá trị lớn nhất $M$. Đặt $\theta = \frac mM$. Chỉ ra rằng hai cận tiến đến gần nhau với tốc độ mũ: $H(Y_n \mid Y^{n-1}) - H(Y_n \mid Y^{n-1}, X_1) \le (1 - \theta)^{n-1} H(X_1)$.

1. Cố định một từ $y^{n-1}$ có xác suất dương. Chỉ ra rằng khi biết $Y^{n-1} = y^{n-1}$, các biến $X_1, \ldots, X_n$ lập thành một xích Markov, với các xác suất chuyển $K_i(x, x')$ phụ thuộc vào $i$.
2. Tìm một phân phối $\nu_i$ sao cho $K_i(x, x') \ge \theta \nu_i(x')$ với mọi $x, x'$. Vậy với xác suất $\theta$, trạng thái tiếp theo không phụ thuộc vào trạng thái trước nó.
3. Từ đó suy ra $I(X_1; X_{i+1}) \le (1 - \theta) I(X_1; X_i)$ dưới điều kiện này, nhờ @exr:mutu-erasure và @thm:mutu-data-processing. Sau đó hoàn thành chứng minh.
:::

::: exercise exr:aepr-least-table {level=2 compute=true}
Với đồng xu có xác suất $0.1$, tính chính xác $\log N_n(\delta)$ cho $n = 100, 200, 500, 1000, 2000, 5000$ và $\delta = 0.01, 0.1, 0.5$. So sánh giá trị này với $nH$ và với $nH + \sqrt{nV} \, Q^{-1}(\delta)$. Sai số của xấp xỉ thứ hai tăng theo $n$ như thế nào? Hãy dự đoán một số hạng thứ ba.
:::

::: exercise exr:aepr-lean-choose {level=2 lean=true}
Chứng minh trong Lean rằng có nhiều nhất $2^{n h(k/n)}$ từ gồm $n$ bit có $k$ chữ số $1$. Mathlib đo entropy nhị phân bằng nat, nên cận ở đó là $e^{n h(k/n)}$. Dùng việc mỗi số hạng của tổng nhị thức $(p + (1 - p))^n$ không vượt quá $1$.

```lean
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic

theorem choose_le_exp_binEntropy {n k : ℕ} (hk : 0 < k) (hkn : k < n) :
    (n.choose k : ℝ) ≤ Real.exp (n * Real.binEntropy (k / n)) := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Giải thích vì sao không ai chờ đợi sẽ thấy từ có xác suất lớn nhất trong $1000$ lần tung đồng xu lệch. Dùng một bảng ghi số từ và xác suất của một từ.
- **Thảo luận.** Một người bạn nói: “Mọi từ điển hình có cùng xác suất.” Câu này đúng theo nghĩa nào, và theo nghĩa nào thì nó sai với một thừa số $2^{95}$?
- **Dự án.** Lặp lại thí nghiệm của Shannon. Giấu một văn bản, để một người đoán từng ký tự, và đếm số lần đoán. Tỉ lệ các lần đoán đúng ngay lần đầu thay đổi như thế nào khi đã biết $0$, $5$ hoặc $50$ ký tự trước đó?
