---
title: Tiêu chuẩn tích phân và các tổng điều hòa
source: content/N1-calculus/12-techniques/05-tech-integral-test.md
source_hash: "27bbc2ae"
translator: agent
reviewed_by: ""
---

Một chuỗi $\sum f(k)$ và một tích phân $\int f$ là hai cách cộng dồn các giá trị của một hàm số. Chương 4 đã so sánh chuỗi điều hòa với diện tích nằm dưới $1/x$ (@fig:ser-harmonic-integral). Với một hàm giảm, phép so sánh này đúng trong trường hợp tổng quát. @fig:tech-integral-test cho thấy ý tưởng: các hình chữ nhật có chiều rộng 1 nằm trên và dưới đồ thị.

::: figure fig:tech-integral-test {fig=n1-integral-test width=1}
Hàm giảm $f(x) = 1/x^{1.5}$ trên $[1, 7]$. (a) Các hình chữ nhật có chiều cao $f(1), \dots, f(6)$ trên $[k, k + 1]$ nằm trên đồ thị, nên $\int_1^7 f \le f(1) + \dots + f(6)$. (b) Các hình chữ nhật có chiều cao $f(2), \dots, f(7)$ trên $[k - 1, k]$ nằm dưới đồ thị, nên $f(2) + \dots + f(7) \le \int_1^7 f$.
:::

::: theorem thm:integral-test (Tiêu chuẩn tích phân)
Cho $f : [1, \infty) \to \mathbb{R}$ giảm, với $f(x) \ge 0$ với mọi $x$. Khi đó với mọi $n \ge 1$,
$$ \int_1^{n+1} f \le \sum_{k=1}^{n} f(k) \le f(1) + \int_1^n f . $$ {#eq:tech-integral-test}
Chuỗi $\sum_{k=1}^\infty f(k)$ hội tụ khi và chỉ khi tích phân suy rộng $\int_1^\infty f$ hội tụ. Hơn nữa, các số
$$ d_n = \sum_{k=1}^{n} f(k) - \int_1^n f $$
giảm, và chúng hội tụ về một giới hạn trong $[0, f(1)]$.
:::

::: proof
Hàm $f$ đơn điệu, nên nó khả tích trên mọi $[1, b]$ (@thm:monotone-integrable). Với $x \in [k, k + 1]$ ta có $f(k + 1) \le f(x) \le f(k)$, nên tính thứ tự của @thm:integral-properties cho
$$ f(k + 1) \le \int_k^{k+1} f \le f(k) . $$ {#eq:tech-strip}
Cộng bất đẳng thức bên phải với $k = 1, \dots, n$, ta được $\int_1^{n+1} f \le \sum_{k=1}^n f(k)$. Cộng bất đẳng thức bên trái với $k = 1, \dots, n - 1$, ta được $\sum_{k=2}^n f(k) \le \int_1^n f$. Đây là @eq:tech-integral-test.

Nếu $\int_1^\infty f$ hội tụ thì các tổng riêng không vượt quá $f(1) + \int_1^\infty f$, vì $\int_1^n f \le \int_1^\infty f$ như trong chứng minh của @prop:improper-comparison. Một chuỗi có số hạng không âm và các tổng riêng bị chặn thì hội tụ (@prop:ser-nonneg-bounded). Nếu chuỗi hội tụ với tổng $s$ thì $\int_1^{n+1} f \le s$ với mọi $n$. Với mỗi $b \ge 1$, lấy $n \ge b$; khi đó $\int_1^b f \le \int_1^{n+1} f \le s$. Vậy các tích phân bị chặn, và $\int_1^\infty f$ hội tụ theo nhận xét sau @prop:improper-comparison.

Với khẳng định cuối, $d_n - d_{n+1} = \int_n^{n+1} f - f(n + 1) \ge 0$ theo @eq:tech-strip, nên $(d_n)$ giảm, và $d_1 = f(1)$. Ngoài ra
$$ d_n = f(n) + \sum_{k=1}^{n-1} \Big( f(k) - \int_k^{k+1} f \Big) \ge f(n) \ge 0 . $$
Một dãy giảm bị chặn dưới thì hội tụ (@thm:monotone-convergence), và giới hạn của nó nằm trong $[0, f(1)]$.
:::

::: lean thm:integral-test
:::

Định lý đúng, với cùng chứng minh, cho $f$ trên $[m, \infty)$ và chuỗi $\sum_{k \ge m} f(k)$, với mọi số nguyên $m$. Nó mở rộng chuỗi $p$ của Chương 4 cho các số mũ thực.

::: example ex:tech-p-series-real (Chuỗi các lũy thừa và chuỗi các lôgarit)
1. Với $p > 0$ thực, hàm $x^{-p}$ giảm trên $[1, \infty)$. Theo @ex:tech-power-integrals và định lý, $\sum_{k=1}^\infty k^{-p}$ hội tụ khi và chỉ khi $p > 1$. Với $p \le 0$ các số hạng không dần tới 0. Đây là @prop:p-series cho mọi $p$ thực.
2. Hàm $f(x) = \frac{1}{x \ln x}$ giảm trên $[2, \infty)$. Phép đổi biến $u = \ln x$ cho $\int_2^b \frac{dx}{x \ln x} = \ln \ln b - \ln \ln 2$, dần tới $\infty$. Vậy $\sum_{k \ge 2} \frac{1}{k \ln k}$ phân kỳ, mặc dù các số hạng của nó nhỏ hơn các số hạng của chuỗi điều hòa một thừa số $\ln k$ tăng dần.
3. Với $f(x) = \frac{1}{x (\ln x)^2}$, cùng phép đổi biến đó cho $\int_2^b f = \frac{1}{\ln 2} - \frac{1}{\ln b} \to \frac{1}{\ln 2}$. Vậy $\sum_{k \ge 2} \frac{1}{k (\ln k)^2}$ hội tụ.
:::

Các bất đẳng thức này cũng chặn phần đuôi của một chuỗi hội tụ. Nếu $\int_1^\infty f$ hội tụ thì cộng @eq:tech-strip theo $k \ge n + 1$ và theo $k \ge n$ cho
$$ \int_{n+1}^\infty f \le \sum_{k=n+1}^\infty f(k) \le \int_n^\infty f . $$ {#eq:tech-tail-bounds}
Với $f(x) = 1/x^2$, điều này nói rằng phần đuôi sau $n$ số hạng nằm giữa $\frac{1}{n + 1}$ và $\frac1n$. Với $n = 10$, tổng riêng $\sum_{k=1}^{10} 1/k^2 \approx 1.54977$ cho
$$ 1.64067 < \sum_{k=1}^\infty \frac{1}{k^2} < 1.64977 . $$
Tổng này là $\pi^2/6 \approx 1.64493$, như Euler đã tìm ra vào những năm 1730 và như một tập sách sau chứng minh. Riêng tổng riêng thì sai ngay ở chữ số thập phân đầu tiên, và tích phân hiệu chỉnh nó tới hai chữ số thập phân.

## Các tổng điều hòa và hằng số Euler

Đặt $H_n = 1 + \frac12 + \dots + \frac1n$ là tổng điều hòa thứ $n$. Hàm $1/x$ giảm trên $[1, \infty)$ và $\int_1^n dx/x = \ln n$. @thm:integral-test cho ngay kết quả sau.

::: corollary cor:euler-constant (Hằng số Euler)
Với mọi $n \ge 1$, $\ln(n + 1) \le H_n \le 1 + \ln n$. Các số $H_n - \ln n$ giảm, và chúng hội tụ về một giới hạn $\gamma \in [0, 1]$.
:::

Giới hạn $\gamma$ là **hằng số Euler**. Giá trị của nó là $\gamma = 0.5772156649\dots$. Vậy $H_n = \ln n + \gamma + \varepsilon_n$ với $\varepsilon_n \to 0$, và @fig:tech-harmonic-log cho thấy sai số $\varepsilon_n$ dần tới 0 nhanh như thế nào. Không ai biết $\gamma$ có phải là số hữu tỉ hay không.

::: figure fig:tech-harmonic-log {fig=n1-harmonic-log width=1}
(a) Các tổng điều hòa $H_n$ với $n = 1, \dots, 20$ (các chấm), đường cong $\ln x$ (nhạt) và đường cong $\ln x + \gamma$ (đậm). Các chấm tiến lại gần đường cong đậm. (b) Các hiệu $H_n - \ln n$ giảm từ $1$ tại $n = 1$ về phía đường thẳng ở độ cao $\gamma \approx 0.5772$. Tại $n = 20$ hiệu bằng khoảng $0.6020$, và khoảng cách tới $\gamma$ là khoảng $0.0248 \approx \frac{1}{2 \cdot 20}$.
:::

Một chương trình cho thấy sai số. Nó cộng các số hạng từ những số hạng nhỏ tới những số hạng lớn, điều này giữ cho sai số làm tròn của số dấu phẩy động nhỏ.

```go file=examples/N1/harmonic/harmonic.go region=gap
h := 0.0
for k := n; k >= 1; k-- {
    h += 1 / float64(k)
}
return h - math.Log(float64(n))
```

| $n$ | $H_n - \ln n$ | $\varepsilon_n = H_n - \ln n - \gamma$ | $n \, \varepsilon_n$ |
| --- | --- | --- | --- |
| 10 | 0.6263831610 | $4.917 \times 10^{-2}$ | 0.49167 |
| 100 | 0.5822073317 | $4.992 \times 10^{-3}$ | 0.49917 |
| 1000 | 0.5777155816 | $4.999 \times 10^{-4}$ | 0.49992 |
| 10000 | 0.5772656641 | $5.000 \times 10^{-5}$ | 0.49999 |

Cột cuối dần tới $\tfrac12$, nên $\varepsilon_n \approx \frac{1}{2n}$. @exr:tech-euler-constant chứng minh $\frac{1}{2n} - \frac{1}{8n^2} \le \varepsilon_n \le \frac{1}{2n}$ bằng tính lồi. Ước lượng này trả lời những câu hỏi mà một phép cộng trực tiếp không trả lời được. Chẳng hạn, $H_n \ge 10$ cần $\ln n + \gamma \approx 10$, tức là $n \approx e^{10 - \gamma} \approx 12367$. Chương trình xác nhận rằng 12367 là $n$ nhỏ nhất như vậy. Để có $H_n \ge 100$, bạn cần khoảng $e^{99.42} \approx 1.5 \times 10^{43}$ số hạng, và không máy tính nào cộng được chừng ấy.

::: check chk:tech-integral-test
1. Dùng @thm:integral-test để xét xem $\sum_{k=1}^\infty \frac{k}{k^2 + 1}$ có hội tụ không.
2. Chặn $\sum_{k=1}^\infty \frac{1}{k^3}$ giữa hai số, bằng tổng riêng của 5 số hạng và @eq:tech-tail-bounds.
3. Ước lượng $H_{1000}$ tới ba chữ số thập phân với $\ln 1000 \approx 6.9078$.
:::
