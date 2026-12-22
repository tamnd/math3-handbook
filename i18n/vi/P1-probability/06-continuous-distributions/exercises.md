---
title: Bài tập
source: content/P1-probability/06-continuous-distributions/exercises.md
source_hash: "6a260837"
translator: agent
reviewed_by: ""
---

::: exercise exr:cl-normal-table {level=1}
Điểm của một bài kiểm tra có phân phối $\mathcal{N}(100, 225)$, với kỳ vọng 100 và độ lệch chuẩn 15. Dùng bảng trong @sec:cl-normal.

1. Tìm xác suất của một điểm số trên 130.
2. Tìm xác suất của một điểm số nằm giữa 85 và 115.
3. Tìm xác suất của một điểm số không quá 92.5.
4. Tìm điểm số mà chỉ 5% số người vượt quá.
:::

::: exercise exr:cl-exponential-waits {level=1}
Ở một bến taxi, thời gian chờ chiếc taxi tiếp theo có phân phối mũ với kỳ vọng 5 phút.

1. Tìm cường độ $\lambda$ tính theo phút.
2. Tìm xác suất để thời gian chờ dài hơn 10 phút, và xác suất để nó không quá 1 phút.
3. Bạn đã chờ 8 phút. Tìm xác suất để bạn phải chờ thêm ít nhất 5 phút nữa.
:::

::: exercise exr:cl-uniform-basics {level=1}
Cho $X \sim \operatorname{Unif}(2, 8)$.

1. Viết mật độ và hàm phân phối của $X$.
2. Tìm $\mathbb{P}(3 < X \le 5)$, kỳ vọng và phương sai của $X$.
3. Tìm $\mathbb{P}(X > 5 \mid X > 3)$. Nó có bằng $\mathbb{P}(X > 4)$ không? Câu trả lời nói gì về trí nhớ?
:::

::: exercise exr:cl-gamma-beta-values {level=1}
1. Tính $\Gamma(5)$ và $\Gamma(\frac52)$. Dùng $\Gamma(\frac12) = \sqrt\pi$.
2. Tính $\mathrm{B}(3, 3)$ bằng @prop:cl-beta-function, và kiểm tra lại bằng @eq:cl-beta-gamma.
3. Tìm kỳ vọng và phương sai của $\operatorname{Gamma}(3, \frac12)$ và của $\operatorname{Beta}(3, 3)$.
:::

::: exercise exr:cl-normal-moments {level=2}
Cho $Z \sim \mathcal{N}(0, 1)$.

1. Tích phân từng phần với $\varphi'(t) = -t \varphi(t)$, và chứng minh rằng $\mathbb{E}[Z^{n + 2}] = (n + 1) \, \mathbb{E}[Z^n]$ với mọi số nguyên $n \ge 0$.
2. Tìm $\mathbb{E}[Z^3]$ và $\mathbb{E}[Z^4]$, và một công thức cho $\mathbb{E}[Z^{2m}]$.
3. Tìm $\mathbb{E}[\lvert Z \rvert]$.
:::

::: exercise exr:cl-exponential-min-max {level=2}
Hai bóng đèn có tuổi thọ độc lập $X$ và $Y$, cả hai đều có phân phối $\operatorname{Exp}(\lambda)$.

1. Tìm phân phối của $\min(X, Y)$.
2. Tìm hàm phân phối của $M = \max(X, Y)$.
3. Dùng @prop:tail-formula để tìm $\mathbb{E}[M]$.
4. Mỗi bóng đèn có tuổi thọ trung bình 1000 giờ. Tìm thời gian trung bình cho đến khi cả hai bóng đều hỏng, và xác suất để cả hai bóng vẫn sáng sau 1000 giờ.
:::

::: exercise exr:cl-geometric-rounding {level=2}
Cho $T \sim \operatorname{Exp}(\lambda)$, và gọi $N = \lceil T \rceil$ là $T$ làm tròn lên thành số nguyên. Đây là chiều ngược lại của @prop:exponential-geometric-limit.

1. Chứng minh rằng $\mathbb{P}(N > n) = e^{-\lambda n}$ với mọi số nguyên $n \ge 0$, và suy ra $N \sim \operatorname{Geom}(1 - e^{-\lambda})$.
2. Tìm $\mathbb{E}[N]$, và chứng minh rằng $\mathbb{E}[N] - \mathbb{E}[T] \to \frac12$ khi $\lambda \to 0$.
3. Một cỗ máy ghi tuổi thọ của một linh kiện theo số ngày nguyên, làm tròn lên. Tuổi thọ có phân phối mũ với kỳ vọng 10 ngày. Tìm xác suất để giá trị được ghi là 1 ngày.
:::

::: exercise exr:cl-lognormal {level=2}
Cho $X \sim \mathcal{N}(\mu, \sigma^2)$ và $Y = e^X$.

1. Chứng minh rằng trung vị của $Y$ là $e^\mu$.
2. Đưa số mũ về dạng bình phương đủ để chứng minh rằng $\mathbb{E}[e^{sX}] = e^{s\mu + s^2 \sigma^2 / 2}$ với mọi số thực $s$.
3. Tìm $\mathbb{E}[Y]$ và $\operatorname{Var}(Y)$.
4. Giá một cổ phiếu sau một năm bằng $Y$ lần giá hôm nay, với $\mu = 0$ và $\sigma = 0.2$. Tìm trung vị và kỳ vọng của $Y$.
:::

::: exercise exr:cl-normalcdf-compute {level=2 compute=true}
Bài tập này dùng gói `examples/P1/normalcdf`.

1. Chạy `ErrorTable` với $x = 1$, 2 và 3 và $n = 2, 4, \ldots, 64$, và kiểm tra bảng trong @sec:cl-normal.
2. Tìm số chẵn $n$ nhỏ nhất sao cho khoảng cách giữa `Phi(3, n)` và `PhiErf(3)` nhỏ hơn $10^{-10}$. Tìm số chẵn $n$ nhỏ nhất sao cho `Bound(3, n)` nhỏ hơn $10^{-10}$, rồi so sánh.
3. Tính $1 - \Phi(5)$ và $1 - \Phi(10)$ theo hai cách: bằng `1 - Phi(x, 64)`, và bằng `PhiErf(-x)`. Giải thích sự khác nhau. Vì sao `PhiErf` dùng `math.Erfc` mà không dùng `math.Erf`?
:::

::: exercise exr:cl-lean-normal-integrates {level=2 lean=true}
Mathlib định nghĩa mật độ chuẩn là `ProbabilityTheory.gaussianPDFReal μ v`, trong đó `v` là phương sai, có kiểu `ℝ≥0`. Hãy hoàn thành chứng minh của @thm:normal-density-integrates ở dạng này, bằng một định lý của Mathlib. Vì sao phát biểu cần giả thiết `hv`?

```lean
open MeasureTheory ProbabilityTheory NNReal

example (μ : ℝ) (v : ℝ≥0) (hv : v ≠ 0) :
    ∫ x, gaussianPDFReal μ v x = 1 := by
  sorry
```
:::

::: lean exr:cl-lean-normal-integrates
:::

::: exercise exr:cl-memoryless-characterization {level=3}
Cho $T$ là một biến ngẫu nhiên nhận giá trị trong $[0, \infty)$, với $G(t) = \mathbb{P}(T > t) > 0$ với mọi $t \ge 0$. Giả sử $T$ không có trí nhớ: $\mathbb{P}(T > s + t \mid T > s) = \mathbb{P}(T > t)$ với mọi $s, t \ge 0$.

1. Chứng minh rằng $G(s + t) = G(s) \, G(t)$ với mọi $s, t \ge 0$, và $G(0) = 1$.
2. Đặt $q = G(1)$. Chứng minh rằng $G(m/n) = q^{m/n}$ với mọi số nguyên $m \ge 0$ và $n \ge 1$.
3. Dùng tính không tăng của $G$ để chứng minh rằng $G(t) = q^t$ với mọi số thực $t \ge 0$.
4. Chứng minh rằng $0 < q < 1$, và suy ra $T \sim \operatorname{Exp}(\lambda)$ với $\lambda = -\ln q$.
:::

::: exercise exr:cl-normal-square {level=3}
Cho $Z \sim \mathcal{N}(0, 1)$.

1. Chứng minh rằng $\mathbb{P}(Z^2 \le y) = 2\Phi(\sqrt y) - 1$ với $y > 0$.
2. Lấy đạo hàm, và chứng minh rằng $Z^2$ có mật độ $\frac{1}{\sqrt{2\pi y}} e^{-y/2}$ với $y > 0$. Suy ra $Z^2 \sim \chi^2(1)$.
3. Trong @ex:cl-dart, $R^2 \sim \operatorname{Exp}(\frac12)$. Tìm mật độ của $R$, và kỳ vọng của nó.
:::

::: exercise exr:cl-mills-ratio {level=3 source=feller1968}
Bài tập này cho các cận của đuôi chuẩn [@feller1968]. Cho $x > 0$.

1. Chứng minh rằng đạo hàm của $-\varphi(t)/t$ là $(1 + t^{-2}) \varphi(t)$, và đạo hàm của $-(t^{-1} - t^{-3}) \varphi(t)$ là $(1 - 3t^{-4}) \varphi(t)$.
2. Chứng minh rằng
$$ \Big( \frac1x - \frac{1}{x^3} \Big) \varphi(x) < 1 - \Phi(x) < \frac{\varphi(x)}{x} . $$
3. Tính hai cận với $x = 2$, 3 và 4, và so sánh chúng với bảng trong @sec:cl-normal.
4. Chứng minh rằng $x \big( 1 - \Phi(x) \big) / \varphi(x) \to 1$ khi $x \to \infty$.
:::

::: exercise exr:cl-beta-order-statistics {level=3}
Cho $U_1, \ldots, U_n$ độc lập và có phân phối $\operatorname{Unif}(0, 1)$, và gọi $U_{(k)}$ là số nhỏ thứ $k$ trong chúng, với $1 \le k \le n$.

1. Chứng minh rằng $\mathbb{P}(U_{(k)} \le x) = \sum_{j=k}^{n} \binom{n}{j} x^j (1 - x)^{n - j}$ với $0 \le x \le 1$.
2. Lấy đạo hàm của tổng, và chứng minh rằng các số hạng triệt tiêu dần, chỉ còn lại mật độ $n \binom{n-1}{k-1} x^{k-1} (1 - x)^{n-k}$. Suy ra $U_{(k)} \sim \operatorname{Beta}(k, n + 1 - k)$.
3. Tìm $\mathbb{E}[U_{(k)}]$. Giải thích kết quả bằng hình ảnh $n$ điểm cắt $[0, 1]$ thành $n + 1$ đoạn.
:::

::: exercise exr:cl-maxwell {level=4 source=maxwell1860}
Năm 1860, Maxwell tìm ra phân phối vận tốc của các phân tử khí từ hai giả thiết [@maxwell1860]. Ba thành phần $V_1$, $V_2$ và $V_3$ của vận tốc độc lập và có cùng mật độ $g$. Mật độ đồng thời $g(x) g(y) g(z)$ chỉ phụ thuộc vào $x^2 + y^2 + z^2$.

1. Giả sử $g$ dương và khả vi. Đặt $h = \ln g$, sao cho $h(x) + h(y) + h(z) = H(x^2 + y^2 + z^2)$ với một hàm $H$ nào đó. Lấy đạo hàm theo $x$, và chứng minh rằng $h'(x) / x$ là hằng số với $x \ne 0$.
2. Suy ra $g(x) = C e^{-a x^2}$ với $a > 0$, nên mỗi thành phần có phân phối $\mathcal{N}(0, \sigma^2)$ với một $\sigma > 0$ nào đó.
3. Gọi $S$ là tốc độ $\sqrt{V_1^2 + V_2^2 + V_3^2}$. Dùng sự kiện về $\chi^2(3)$ trong @sec:cl-normal-functions để tìm mật độ của $S$, và tìm $\mathbb{E}[S]$.
4. Thảo luận về các giả thiết. Tính độc lập của các thành phần có tự nhiên đối với một chất khí không? Hãy tìm một lập luận khác cho cùng phân phối này, và so sánh nó với lập luận ở đây.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một thời gian chờ không có trí nhớ phải có phân phối mũ. Tìm một thời gian chờ trong cuộc sống của bạn có trí nhớ, và một thời gian chờ dường như không có.
- Giải thích cho một người không biết gì về xác suất quy tắc 68, 95 và 99.7 nói gì, và vì sao nó chỉ đúng với các phân phối gần với phân phối chuẩn.
- Dự án nhỏ: đo 50 khoảng cách thời gian giữa các xe chạy qua một điểm trên một con đường vắng. Vẽ một tổ chức đồ, và khớp một phân phối mũ với kỳ vọng của số liệu.
