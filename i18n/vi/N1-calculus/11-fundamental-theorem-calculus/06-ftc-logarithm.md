---
title: Lôgarit như một tích phân
source: content/N1-calculus/11-fundamental-theorem-calculus/06-ftc-logarithm.md
source_hash: "4bd5ca6c"
translator: agent
reviewed_by: ""
---

Quy tắc lũy thừa cho một nguyên hàm của $x^n$ với mỗi số nguyên $n \ne -1$: hàm $x^{n+1}/(n+1)$. Với $n = -1$, công thức này chia cho 0, và không có lũy thừa nào của $x$ có đạo hàm $1/x$. Dạng thứ nhất vẫn cho một nguyên hàm của $1/t$ trên $(0, \infty)$. Trong mục này ta nghiên cứu nó chỉ bằng các công cụ của chương này. Với $x > 0$, đặt
$$ \ell(x) = \int_1^x \frac{dt}{t} , $$ {#eq:ftc-log}
theo quy ước về hướng @eq:ri-additivity-any-order khi $x < 1$. @fig:ftc-log-area biểu diễn $\ell(x)$ như một diện tích. Với $x > 1$, đó là diện tích dưới đồ thị của $1/t$ từ 1 đến $x$. Với $0 < x < 1$, đó là số đối của diện tích từ $x$ đến 1.

::: figure fig:ftc-log-area {fig=n1-ftc-log-area width=0.8}
Đồ thị của $y = 1/t$ trên $[0.25, 4]$. Miền từ 1 đến $x = 2.5$ có diện tích $\ell(2.5) \approx 0.9163$. Miền màu xám từ $0.4$ đến 1 có cùng diện tích, nên $\ell(0.4) \approx -0.9163$. Đẳng thức này không phải ngẫu nhiên, vì $0.4 = 1/2.5$.
:::

## Các quy tắc của lôgarit

Ta chứng minh rằng $\ell$ biến tích thành tổng. Chứng minh dùng một phép co giãn trục. Ánh xạ $t = a s$ biến khoảng $[1, b]$ lên $[a, ab]$. Nó nhân mỗi độ rộng với $a$ và chia mỗi chiều cao của $1/t$ cho $a$, nên nó giữ nguyên mỗi diện tích, như @fig:ftc-log-product minh họa bằng các hình chữ nhật.

::: figure fig:ftc-log-product {fig=n1-log-product width=1}
(a) Miền dưới đồ thị $1/t$ từ 1 đến $b = 2$, với các hình chữ nhật của tổng dưới cho 8 đoạn con bằng nhau. (b) Miền từ $a = 1.5$ đến $ab = 3$, với các hình chữ nhật của tổng dưới cho 8 đoạn con bằng nhau. Mỗi hình chữ nhật trong (b) là ảnh của một hình chữ nhật trong (a), rộng gấp $1.5$ lần và thấp đi $1.5$ lần. Vì vậy hai tổng dưới bằng nhau, hai tổng trên cũng bằng nhau, và hai diện tích cũng bằng nhau.
:::

::: proposition prop:ftc-log-properties (Các quy tắc của lôgarit)
Hàm $\ell : (0, \infty) \to \mathbb{R}$ của @eq:ftc-log có các tính chất sau.

1. $\ell(1) = 0$, và $\ell$ khả vi trên $(0, \infty)$ với $\ell'(x) = 1/x$.
2. $\ell$ tăng ngặt.
3. $\ell(ab) = \ell(a) + \ell(b)$ với mọi $a, b > 0$.
4. $\ell(1/a) = -\ell(a)$, và $\ell(a^n) = n \, \ell(a)$ với mọi $a > 0$ và mọi số nguyên $n$.
5. $\tfrac12 \le \ell(2) \le 1$, và $\ell$ biến $(0, \infty)$ lên $\mathbb{R}$.
:::

::: proof
1. $\ell(1) = \int_1^1 dt/t = 0$. Cho $x > 0$ và lấy $0 < c < \min(1, x)$ và $d > \max(1, x)$. Hàm $1/t$ liên tục trên $[c, d]$. Trên $[c, d]$, hàm $\ell$ bằng hàm tích phân với điểm gốc $c$ trừ đi hằng số $\int_c^1 dt/t$, nên @cor:ftc-continuous cho $\ell'(x) = 1/x$.
2. Cho $0 < x < y$. Trên $[x, y]$ ta có $1/t \ge 1/y$, nên @eq:ri-integral-bounds cho $\ell(y) - \ell(x) = \int_x^y dt/t \ge (y - x)/y > 0$.
3. Cố định $a > 0$. Theo tính cộng tính, $\ell(ab) = \ell(a) + \int_a^{ab} dt/t$. Phép co giãn của @cor:ftc-linear-substitution với $c = a$, áp dụng cho $f(u) = 1/u$ trên $(0, \infty)$, cho
$$ \int_1^b \frac{ds}{a s} = \frac1a \int_a^{ab} \frac{du}{u} . $$
Nhân hai vế với $a$: $\int_a^{ab} du/u = \int_1^b ds/s = \ell(b)$. Vậy $\ell(ab) = \ell(a) + \ell(b)$.
4. Theo phần 3, $0 = \ell(1) = \ell(a \cdot \tfrac1a) = \ell(a) + \ell(1/a)$. Với $n \ge 1$, phần 3 và quy nạp cho $\ell(a^n) = \ell(a^{n-1}) + \ell(a) = n \, \ell(a)$, và $\ell(a^0) = \ell(1) = 0$. Với $n < 0$, $\ell(a^n) = -\ell(a^{-n}) = n \, \ell(a)$.
5. Trên $[1, 2]$ ta có $\tfrac12 \le 1/t \le 1$, nên $\tfrac12 \le \ell(2) \le 1$ theo @eq:ri-integral-bounds. Cho $y \in \mathbb{R}$, và lấy một số nguyên $n$ với $n \ge 2|y|$. Khi đó $\ell(2^n) = n \, \ell(2) \ge n/2 \ge y$ và $\ell(2^{-n}) = -n \, \ell(2) \le -n/2 \le y$. Hàm $\ell$ liên tục trên $[2^{-n}, 2^n]$, nên định lý giá trị trung gian (@thm:intermediate-value) cho một điểm $x$ trong khoảng đó với $\ell(x) = y$.
:::

::: lean prop:ftc-log-properties
:::

Một chứng minh thứ hai của phần 3 dùng đạo hàm. Theo quy tắc dây chuyền, hàm $h(x) = \ell(a x) - \ell(x)$ có đạo hàm $a \cdot \frac{1}{ax} - \frac1x = 0$ trên $(0, \infty)$. Vậy $h$ là hằng (@prop:zero-derivative-constant), và $h(x) = h(1) = \ell(a)$. @exr:ftc-log-characterization dùng ý này để chứng minh rằng các quy tắc của mệnh đề xác định $\ell$ sai khác một thừa số.

Theo phần 2 và phần 5, $\ell$ là một hàm tăng ngặt từ $(0, \infty)$ lên $\mathbb{R}$. Vậy có đúng một số $e$ với $\ell(e) = 1$. Vì $\ell(2) \le 1$ và $\ell(4) = 2\ell(2) \ge 1$, số $e$ nằm trong $[2, 4]$. Chương 16 định nghĩa hàm mũ bằng chuỗi của nó và lôgarit tự nhiên $\ln$ là hàm ngược của hàm mũ. Sau đó chương ấy chứng minh rằng $\ln = \ell$, và rằng $e = \exp(1) \approx 2.71828$. Cho đến lúc đó, ta chỉ dùng các tính chất mà mục này chứng minh.

## Tính giá trị bằng các tổng

Hàm $1/t$ giảm trên $[1, x]$ khi $x > 1$. Lấy phân hoạch của $[1, x]$ thành $n$ đoạn con bằng nhau có độ rộng $h = (x - 1)/n$. Trên đoạn con thứ $k$, cận dưới đúng là giá trị tại đầu mút phải, và cận trên đúng là giá trị tại đầu mút trái. Chương trình tính cả hai tổng bằng số học hữu tỉ chính xác.

```go file=examples/N1/logarithm/logarithm.go region=bounds
one := big.NewRat(1, 1)
h := new(big.Rat).Sub(x, one)
h.Quo(h, big.NewRat(int64(n), 1)) // the width of each piece
lower, upper = new(big.Rat), new(big.Rat)
t := new(big.Rat).Set(one) // the left end of the current piece
for k := 1; k <= n; k++ {
    upper.Add(upper, new(big.Rat).Inv(t)) // M_k = 1/x_{k-1}
    t.Add(t, h)
    lower.Add(lower, new(big.Rat).Inv(t)) // m_k = 1/x_k
}
lower.Mul(lower, h)
upper.Mul(upper, h)
return lower, upper
```

Các tổng rút gọn như trong chứng minh của @thm:monotone-integrable: hiệu của chúng là
$$ U - L = h \Big( 1 - \frac1x \Big) = \frac{(x - 1)(1 - 1/x)}{n} . $$
Với $x = 2$, độ chênh là $1/(2n)$. Bảng cho hai tổng, làm tròn đến sáu chữ số.

| $n$ | tổng dưới | tổng trên | độ chênh |
|---:|---:|---:|---:|
| 10 | 0.668771 | 0.718771 | 0.05 |
| 100 | 0.690653 | 0.695653 | 0.005 |
| 1000 | 0.692897 | 0.693397 | 0.0005 |

Vậy $0.69289 < \ell(2) < 0.69340$. Giá trị của $\ln 2$ trong Chương 16 là $0.693147$, nằm trong khoảng này. Với $x = 3$ và $n = 2$, các tổng là $\tfrac56$ và $\tfrac32$, và với $n = 4$ chúng là $\tfrac{19}{20}$ và $\tfrac{77}{60}$. Vậy $0.95 < \ell(3) < 1.284$. Với $n = 8$, tổng dưới là $\tfrac15 + \tfrac16 + \dots + \tfrac1{12} \approx 1.0199$, nên $\ell(3) > 1 = \ell(e)$, và $e < 3$.

Với $x = 2$, tổng dưới với $n$ đoạn con là
$$ \sum_{k=1}^{n} \frac1n \cdot \frac{1}{1 + k/n} = \sum_{k=1}^{n} \frac{1}{n + k} = \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n} . $$
Vậy các tổng nghịch đảo này dần tới $\ell(2)$. Đây là @ex:ri-limit-of-sum, nơi Chương 10 tìm được tích phân $\int_0^1 dx/(1 + x)$. Theo phép tịnh tiến của @cor:ftc-linear-substitution với $d = 1$, tích phân đó bằng $\int_1^2 dt/t = \ell(2)$.

::: check chk:ftc-logarithm
1. Biểu diễn $\ell(12)$ theo $\ell(2)$ và $\ell(3)$, và cả $\ell(\tfrac{8}{9})$ nữa.
2. Tìm $\frac{d}{dx} \ell(x^2 + 1)$ với $x \in \mathbb{R}$.
3. Dùng bảng để đưa ra một khoảng có độ dài không quá $0.002$ chứa $\ell(4)$.
:::
