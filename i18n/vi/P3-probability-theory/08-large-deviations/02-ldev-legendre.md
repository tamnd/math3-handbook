---
title: Hàm sinh tích lũy và biến đổi Legendre của nó
source: content/P3-probability-theory/08-large-deviations/02-ldev-legendre.md
source_hash: "e4db0ced"
translator: agent
reviewed_by: ""
---

Trong @ex:lln-chernoff-coin, số mũ của cận Chernoff là $\sup_t \big(ta - \log M(t)\big)$. Mục này đặt tên cho hai phần của công thức đó, nêu các tính chất của chúng, và tính chúng cho bốn phân phối thông dụng.

## Một ví dụ tính toán

Cho $X$ có phân phối Poisson với kỳ vọng $1$. Hàm sinh mômen của nó là $M(\theta) = \sum_k e^{\theta k} e^{-1}/k! = e^{e^\theta - 1}$, nên $\log M(\theta) = e^\theta - 1$. Với $x = 2$, hàm
$$ g(\theta) = 2\theta - (e^\theta - 1) $$
có đạo hàm $2 - e^\theta$, bằng $0$ tại $\theta = \log 2$. Tại đó $g$ đạt giá trị lớn nhất $2 \log 2 - 1 = 0.386294$. Hàm Go `Rate` tìm ra cùng giá trị lớn nhất $0.386294$ tại $\theta = 0.693147$ bằng một phép tìm kiếm số. Với $x = 0.5$, giá trị lớn nhất đạt tại $\theta = -\log 2$, với giá trị $\frac12 - \frac12 \log 2 = 0.153426$.

@fig:ldev-legendre cho thấy ý nghĩa của giá trị lớn nhất này. Số $g(\theta) = \theta x - \log M(\theta)$ là độ cao của đường thẳng $\theta \mapsto \theta x$ phía trên đồ thị của $\log M$. Độ cao lớn nhất đạt tại điểm mà đồ thị có hệ số góc $x$, bằng hệ số góc của đường thẳng.

::: figure fig:ldev-legendre {fig=p3-ldev-legendre width=1.0 panels=2}
Biến đổi Legendre cho phân phối Poisson với kỳ vọng $1$. (a) Hàm lồi $\Lambda(\theta) = e^\theta - 1$ và đường thẳng $\theta \mapsto 2\theta$. Khoảng cách lớn nhất giữa chúng đạt tại $\theta = \log 2$, nơi $\Lambda$ có hệ số góc $2$, và độ lớn của nó là $I(2) = 0.386$. (b) Hàm $I(x) = x \log x - x + 1$, bằng $0$ tại kỳ vọng $1$, cùng với điểm $(2, I(2))$.
:::

## Hàm sinh tích lũy

::: definition def:ldev-cumulant (Hàm sinh tích lũy)
Cho $X$ là một biến ngẫu nhiên thực. **Hàm sinh tích lũy** của nó là
$$ \Lambda(\theta) = \log \mathbb{E}\big[e^{\theta X}\big] , \qquad \theta \in \mathbb{R} , $$
với giá trị trong $(-\infty, \infty]$. Miền của nó là $D_\Lambda = \{\theta : \Lambda(\theta) < \infty\}$.
:::

::: lean def:ldev-cumulant
:::

Vậy $\Lambda = \log M$, trong đó $M$ là hàm sinh mômen của @def:mgf, và $\Lambda(\theta) = \infty$ ở nơi $M$ bằng vô cùng. Với $X$ và $Y$ độc lập, $\Lambda_{X + Y} = \Lambda_X + \Lambda_Y$ theo @thm:mgf-sum-independent, nên một tổng $S_n$ của $n$ bản sao độc lập của $X$ có hàm sinh tích lũy $n \Lambda$. Tên gọi đến từ chuỗi Taylor tại $0$: các hệ số của nó là các tích lũy, và hai tích lũy đầu tiên là kỳ vọng và phương sai.

::: proposition prop:ldev-convex (Tính lồi của hàm sinh tích lũy)
Cho $\Lambda$ là hàm sinh tích lũy của $X$.

1. $\Lambda(0) = 0$ và $\Lambda(\theta) > -\infty$ với mỗi $\theta$.
2. $\Lambda$ là lồi: $\Lambda(a\theta_1 + (1 - a)\theta_2) \le a\Lambda(\theta_1) + (1 - a)\Lambda(\theta_2)$ với $0 < a < 1$. Vậy $D_\Lambda$ là một khoảng chứa $0$.
3. Nếu $0$ là một điểm trong của $D_\Lambda$, thì $X$ có mômen mọi cấp, $\Lambda$ có đạo hàm mọi cấp trong phần trong của $D_\Lambda$, $\Lambda'(0) = \mathbb{E} X$ và $\Lambda''(0) = \operatorname{Var} X$.
4. Nếu $X$ khả tích, thì $\Lambda(\theta) \ge \theta \, \mathbb{E} X$ với mỗi $\theta$.
:::

::: proof
1. $\mathbb{E}[e^{0 \cdot X}] = 1$, và $\mathbb{E}[e^{\theta X}] > 0$ vì $e^{\theta X} > 0$.
2. Đặt $p = 1/a$ và $q = 1/(1 - a)$, đây là các số mũ liên hợp. Bất đẳng thức Hölder (@thm:lsp-holder) với $f = e^{a\theta_1 X}$ và $g = e^{(1 - a)\theta_2 X}$ cho
$$ \mathbb{E}\big[e^{(a\theta_1 + (1 - a)\theta_2) X}\big] \le \big(\mathbb{E}[e^{\theta_1 X}]\big)^{a} \big(\mathbb{E}[e^{\theta_2 X}]\big)^{1 - a} . $$
Lấy lôgarit. Nếu $\theta_1$ và $\theta_2$ thuộc $D_\Lambda$, vế phải hữu hạn, nên mỗi điểm nằm giữa chúng thuộc $D_\Lambda$.
3. Các mômen và các đạo hàm tại $0$ đến từ @thm:mgf-moments: $M'(0) = \mathbb{E} X$ và $M''(0) = \mathbb{E} X^2$, nên $\Lambda'(0) = M'(0)/M(0) = \mathbb{E} X$ và $\Lambda''(0) = M''(0) - M'(0)^2 = \operatorname{Var} X$. Cho $\theta_0$ là một điểm trong khác của $D_\Lambda$. Phân phối $\nu(dx) = e^{\theta_0 x} \mu_X(dx) / M(\theta_0)$ có hàm sinh mômen $t \mapsto M(\theta_0 + t)/M(\theta_0)$, hữu hạn gần $t = 0$. Cùng định lý đó áp dụng cho $\nu$ cho thấy $M$ có đạo hàm mọi cấp tại $\theta_0$, và $\Lambda = \log M$ cũng vậy.
4. Hàm $e^{\theta x}$ lồi theo $x$, nên bất đẳng thức Jensen (@thm:jensen) cho $\mathbb{E}[e^{\theta X}] \ge e^{\theta \mathbb{E} X}$.
:::

::: lean prop:ldev-convex
:::

Một phân phối có $D_\Lambda = \{0\}$, chẳng hạn phân phối Cauchy, không có các cận mũ kiểu này. Trong phần còn lại của chương, ta chủ yếu giả sử rằng $0$ là một điểm trong của $D_\Lambda$, tức là $\mathbb{E}[e^{\theta X}] < \infty$ với mọi $\theta$ trong một khoảng $(-h, h)$ nào đó. Điều này đúng khi $X$ bị chặn, và với các phân phối Poisson, chuẩn, mũ và gamma.

## Biến đổi Legendre

::: definition def:ldev-rate (Biến đổi Legendre và hàm tốc độ)
Cho $\Lambda$ là hàm sinh tích lũy của $X$. **Biến đổi Legendre** của nó là
$$ I(x) = \sup_{\theta \in \mathbb{R}} \big( \theta x - \Lambda(\theta) \big) , \qquad x \in \mathbb{R} , $$ {#eq:ldev-rate}
với giá trị trong $[0, \infty]$. Ta gọi $I$ là **hàm tốc độ** của $X$, hay của phân phối của nó.
:::

::: lean def:ldev-rate
:::

Vì $\Lambda(\theta) = \infty$ bên ngoài $D_\Lambda$, cận trên đúng thực chất được lấy trên $D_\Lambda$. Số mũ $-\log \inf_{t \ge 0} e^{-ta} M(t)$ của P1 là $\sup_{t \ge 0} (ta - \Lambda(t))$, cùng cận trên đúng đó nhưng chỉ lấy trên $t \ge 0$. Phần 3 của mệnh đề sau cho thấy hai đại lượng này bằng nhau khi $a$ lớn hơn kỳ vọng.

::: proposition prop:ldev-rate-properties (Các tính chất của hàm tốc độ)
Cho $X$ có hàm sinh tích lũy $\Lambda$, với $0$ nằm trong phần trong của $D_\Lambda$, và đặt $m = \mathbb{E} X$.

1. $I$ lồi và nửa liên tục dưới: $I(x) \le \liminf_k I(x_k)$ khi $x_k \to x$. Ngoài ra $I \ge 0$.
2. $I(m) = 0$, và $I(x) > 0$ với $x \ne m$.
3. Với $x \ge m$, $I(x) = \sup_{\theta \ge 0} (\theta x - \Lambda(\theta))$, và $I$ không giảm trên $[m, \infty)$. Với $x \le m$, $I(x) = \sup_{\theta \le 0} (\theta x - \Lambda(\theta))$, và $I$ không tăng trên $(-\infty, m]$.
4. Nếu $\theta$ là một điểm trong của $D_\Lambda$ và $\Lambda'(\theta) = x$, thì $I(x) = \theta x - \Lambda(\theta)$.
:::

::: proof
1. Với mỗi $\theta \in D_\Lambda$, hàm $x \mapsto \theta x - \Lambda(\theta)$ là afin. Cận trên đúng của các hàm afin là lồi, và nó nửa liên tục dưới: nếu $x_k \to x$, thì $\liminf_k I(x_k) \ge \lim_k (\theta x_k - \Lambda(\theta)) = \theta x - \Lambda(\theta)$ với mỗi $\theta$, rồi ta lấy cận trên đúng theo $\theta$. Lựa chọn $\theta = 0$ cho $I \ge 0$.
2. Theo phần 4 của @prop:ldev-convex, $\theta m - \Lambda(\theta) \le 0$ với mỗi $\theta$, nên $I(m) \le 0$, và $I(m) = 0$. Cho $x > m$. Vì $\Lambda(0) = 0$ và $\Lambda'(0) = m$, ta có $\Lambda(\theta) = \theta m + o(\theta)$, nên $\theta x - \Lambda(\theta) = \theta (x - m) + o(\theta) > 0$ với $\theta > 0$ nhỏ. Trường hợp $x < m$ dùng $\theta < 0$ nhỏ.
3. Cho $x \ge m$ và $\theta < 0$. Khi đó $\theta x - \Lambda(\theta) \le \theta m - \Lambda(\theta) \le 0$, nên các $\theta$ âm không nâng cận trên đúng lên trên giá trị $0$ tại $\theta = 0$. Với $m \le x \le y$ và $\theta \ge 0$, $\theta x - \Lambda(\theta) \le \theta y - \Lambda(\theta)$, nên $I(x) \le I(y)$. Trường hợp $x \le m$ cũng như vậy, với các dấu đảo lại.
4. Hàm $\theta \mapsto \theta x - \Lambda(\theta)$ lõm theo @prop:ldev-convex, và đạo hàm của nó bằng $0$ tại điểm trong $\theta$. Một hàm lõm trên một khoảng đạt giá trị lớn nhất tại nơi đạo hàm của nó bằng $0$, nên cận trên đúng đạt được tại $\theta$.
:::

::: lean prop:ldev-rate-properties
:::

Phần 4 là phương pháp để tính $I$: giải $\Lambda'(\theta) = x$ theo $\theta$. Phần 3 cho thấy số mũ của cận Chernoff là $I(a)$ với $a \ge m$.

## Bốn hàm tốc độ

::: proposition prop:ldev-rate-table (Hàm tốc độ của các phân phối thông dụng)
Các phân phối sau có hàm sinh tích lũy $\Lambda$ và hàm tốc độ $I$ như trong bảng. Bên ngoài các miền đã cho, $I = \infty$.

| phân phối | $\Lambda(\theta)$ | $I(x)$ | miền của $x$ |
| --- | --- | --- | --- |
| Bernoulli với $\mathbb{P}(X = 1) = p$ | $\log(1 - p + p e^\theta)$ | $x \log \frac{x}{p} + (1 - x) \log \frac{1 - x}{1 - p}$ | $0 \le x \le 1$ |
| Poisson, kỳ vọng $\lambda$ | $\lambda (e^\theta - 1)$ | $x \log \frac{x}{\lambda} - x + \lambda$ | $x \ge 0$ |
| chuẩn, kỳ vọng $m$, phương sai $\sigma^2$ | $m\theta + \sigma^2 \theta^2 / 2$ | $(x - m)^2 / (2\sigma^2)$ | $x \in \mathbb{R}$ |
| mũ, cường độ $\lambda$ | $-\log(1 - \theta/\lambda)$ với $\theta < \lambda$ | $\lambda x - 1 - \log(\lambda x)$ | $x > 0$ |

Ở đây $0 \log 0 = 0$, và phân phối mũ có $\Lambda(\theta) = \infty$ với $\theta \ge \lambda$.
:::

::: proof
Các hàm sinh mômen là $1 - p + pe^\theta$, $e^{\lambda(e^\theta - 1)}$, $e^{m\theta + \sigma^2\theta^2/2}$ và $\lambda/(\lambda - \theta)$ với $\theta < \lambda$ (@def:mgf). Với $x$ nằm trong mỗi miền, giải $\Lambda'(\theta) = x$ và dùng phần 4 của @prop:ldev-rate-properties.

- Bernoulli, $0 < x < 1$: $pe^\theta/(1 - p + pe^\theta) = x$ cho $e^\theta = \frac{x(1 - p)}{p(1 - x)}$ và $1 - p + pe^\theta = \frac{1 - p}{1 - x}$, như trong @ex:lln-chernoff-coin.
- Poisson, $x > 0$: $\lambda e^\theta = x$ cho $\theta = \log(x/\lambda)$, và $\theta x - \lambda(e^\theta - 1) = x \log(x/\lambda) - x + \lambda$.
- Chuẩn: $m + \sigma^2\theta = x$ cho $\theta = (x - m)/\sigma^2$, và $\theta x - \Lambda(\theta) = (x - m)^2/(2\sigma^2)$.
- Mũ, $x > 0$: $1/(\lambda - \theta) = x$ cho $\theta = \lambda - 1/x$, và $\theta x + \log(1 - \theta/\lambda) = \lambda x - 1 - \log(\lambda x)$.

Tại các đầu mút của các miền, ta tính cận trên đúng như một giới hạn. Với phân phối Bernoulli và $x = 1$, $\theta - \log(1 - p + pe^\theta)$ tăng tới $-\log p$ khi $\theta \to \infty$, và đó là công thức tại $x = 1$. Trường hợp $x = 0$ cũng như vậy với $\theta \to -\infty$, và phân phối Poisson tại $x = 0$ cho giới hạn $\lambda$. Bên ngoài các miền, biến nằm về một phía của $x$. Nếu $X \le c < x$ hầu chắc chắn, thì $\theta x - \Lambda(\theta) \ge \theta (x - c) \to \infty$ khi $\theta \to \infty$. Trường hợp $X \ge c > x$ cũng như vậy. Với phân phối mũ và $x = 0$, không có $c$ như vậy, nhưng $-\Lambda(\theta) = \log(1 - \theta/\lambda) \to \infty$ khi $\theta \to -\infty$, nên một lần nữa $I(0) = \infty$.
:::

::: lean prop:ldev-rate-table
:::

@fig:ldev-rates vẽ bốn hàm tốc độ cho các phân phối có kỳ vọng $1$ và phương sai $1$. Phân phối Bernoulli được dời sang các giá trị $0$ và $2$, để hàm tốc độ của nó là $I(x/2)$ với $p = \frac12$. Cả bốn đường cong đều có dạng $(x - 1)^2/2$ gần $x = 1$. Theo phần 4 của @prop:ldev-rate-properties, $I(\Lambda'(\theta)) = \theta \Lambda'(\theta) - \Lambda(\theta)$. Lấy đạo hàm theo $\theta$: $I'(\Lambda'(\theta)) = \theta$, nên $I''(\Lambda'(\theta)) = 1/\Lambda''(\theta)$, và $I''(m) = 1/\sigma^2 = 1$ với mỗi phân phối. Ở xa kỳ vọng, chúng khác nhau: phân phối bị chặn có $I = \infty$ bên ngoài miền giá trị của nó, và phân phối mũ có đuôi phải tăng chậm, cỡ $x$ chứ không phải $x^2$.

::: figure fig:ldev-rates {fig=p3-ldev-rates width=1.0}
Các hàm tốc độ của bốn phân phối có kỳ vọng $1$ và phương sai $1$. Đó là phân phối chuẩn, phân phối Poisson với kỳ vọng $1$, phân phối mũ với cường độ $1$, và phân phối nhận các giá trị $0$ và $2$, mỗi giá trị với xác suất $\frac12$. Chúng khớp nhau đến cấp hai tại $x = 1$.
:::

Hàm Go `Rate` tính $I(x)$ với mọi $\Lambda$ mà một chương trình có thể tính giá trị. Ánh xạ $\theta \mapsto \theta x - \Lambda(\theta)$ là lõm, nên một phép tìm kiếm theo tỉ số vàng trên một khoảng $[\theta_{\min}, \theta_{\max}]$ tìm ra giá trị lớn nhất của nó. Phép tìm kiếm giữ bốn điểm $a < c < d < b$ và bỏ đi đầu mút nằm cạnh giá trị nhỏ hơn trong hai giá trị bên trong.

::: algorithm alg:ldev-rate (Hàm tốc độ bằng phép tìm kiếm theo tỉ số vàng) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/largedev/largedev.go region=rate
// Rate returns I(x) = sup over theta in [lo, hi] of theta x - cgf(theta), and
// the theta that attains it. The map theta -> theta x - cgf(theta) is concave,
// so a golden section search finds its maximum. cgf may return +Inf.
func Rate(cgf func(float64) float64, x, lo, hi float64) (float64, float64) {
    g := func(t float64) float64 { return t*x - cgf(t) }
    r := (math.Sqrt(5) - 1) / 2
    a, b := lo, hi
    c, d := b-r*(b-a), a+r*(b-a)
    gc, gd := g(c), g(d)
    for i := 0; i < 200 && b-a > 1e-13; i++ {
        if gc >= gd {
            b, d, gd = d, c, gc
            c = b - r*(b-a)
            gc = g(c)
        } else {
            a, c, gc = c, d, gd
            d = a + r*(b-a)
            gd = g(d)
        }
    }
    t := (a + b) / 2
    return g(t), t
}

```
:::

Các phép thử so sánh `Rate` với bảng cho bốn phân phối tại một số điểm, và hai bên khớp nhau đến $10^{-9}$. Phép tìm kiếm cần một khoảng chứa giá trị $\theta$ đạt cực đại. Với phân phối mũ, khoảng này phải kết thúc tại $\lambda$, vì `CGFExponential` trả về $+\infty$ tại đó.

::: check chk:ldev-legendre
1. Cho $X$ có phân phối đều trên $\{-1, 1\}$. Tìm $\Lambda$, và chứng minh rằng $I(x) = \frac{1 + x}{2} \log(1 + x) + \frac{1 - x}{2} \log(1 - x)$ với $\lvert x \rvert \le 1$.
2. Cho $Y = aX + b$ với $a > 0$. Biểu diễn $\Lambda_Y$ và $I_Y$ qua $\Lambda_X$ và $I_X$.
3. Hàm $I$ có luôn liên tục không? Hãy xem phân phối Bernoulli tại $x = 1$.
:::
