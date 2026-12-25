---
title: "Tích chập trên đường tròn"
source: content/N8-fourier-analysis/01-fourier-series/06-fser-convolution.md
source_hash: "8097d7b0"
translator: agent
reviewed_by: ""
---

N6 đã định nghĩa [[convolution-of-functions|tích chập của các hàm khả tích]] trên $\mathbb{R}^n$ (@def:fub-convolution). Trên đường tròn, cùng tích phân đó chạy trên một chu kỳ, với độ đo $d\varphi / 2\pi$.

::: definition def:fser-convolution (Tích chập trên đường tròn)
Cho $f, g \in L^1(\mathbb{T})$. Khi đó **tích chập trên đường tròn** của $f$ và $g$ là
$$ (f * g)(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta - \varphi) \, g(\varphi) \, d\varphi $$ {#eq:fser-convolution}
tại mỗi $\theta$ mà ở đó tích phân hội tụ tuyệt đối.
:::

::: lean def:fser-convolution
:::

Theo @eq:fser-shift, $f * g$ có chu kỳ $2\pi$, và tích phân có thể lấy trên một khoảng bất kỳ có độ dài $2\pi$.

::: theorem thm:fser-convolution (Tích chập trên đường tròn) {lean="none: Mathlib has no convolution on the circle and no transform of a convolution of coefficients"}
Cho $f, g, k \in L^1(\mathbb{T})$.

1. Tích phân @eq:fser-convolution hội tụ tuyệt đối với hầu hết mọi $\theta$, và $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$.
2. $\widehat{f * g}(n) = \hat f(n) \, \hat g(n)$ với mọi $n \in \mathbb{Z}$.
3. $f * g = g * f$ và $(f * g) * k = f * (g * k)$ hầu khắp nơi.
4. Nếu $g \in L^\infty(\mathbb{T})$ thì @eq:fser-convolution hội tụ tại mọi $\theta$, $f * g$ liên tục, và $\lVert f * g \rVert_\infty \le \lVert f \rVert_1 \lVert g \rVert_\infty$. Nếu $g \in L^p(\mathbb{T})$ với $1 \le p \le \infty$ thì $\lVert f * g \rVert_p \le \lVert f \rVert_1 \lVert g \rVert_p$.
:::

::: proof
Ta chứng minh phần 1 và phần 2. @exr:fser-convolution-proof chứng minh phần 3 và phần 4.

1. Hàm $(\theta, \varphi) \mapsto f(\theta - \varphi) g(\varphi)$ trên $[-\pi, \pi]^2$ đo được, như trong chứng minh của @prop:fub-convolution-l1. Theo định lý Tonelli (@thm:fub-tonelli) và @eq:fser-shift,
$$ \frac{1}{4\pi^2} \int_{-\pi}^{\pi} \int_{-\pi}^{\pi} |f(\theta - \varphi)| \, |g(\varphi)| \, d\theta \, d\varphi = \frac{1}{2\pi} \int_{-\pi}^{\pi} |g(\varphi)| \, \lVert f \rVert_1 \, d\varphi = \lVert f \rVert_1 \lVert g \rVert_1 . $$
Theo thứ tự kia, vế trái là $\frac{1}{2\pi} \int \big( \frac{1}{2\pi} \int |f(\theta - \varphi)| |g(\varphi)| \, d\varphi \big) d\theta$. Vậy tích phân bên trong hữu hạn với hầu hết mọi $\theta$, và $|f * g|$ không vượt quá tích phân bên trong. Điều này cho ta cận cần tìm.
2. Viết $e^{-i n \theta} = e^{-i n (\theta - \varphi)} e^{-i n \varphi}$. Theo phần 1, hàm $f(\theta - \varphi) g(\varphi) e^{-i n \theta}$ khả tích trên hình vuông, nên định lý Fubini (@thm:fub-fubini) cho phép ta lấy tích phân theo $\theta$ trước:
$$ \widehat{f * g}(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} g(\varphi) e^{-i n \varphi} \Big( \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta - \varphi) e^{-i n (\theta - \varphi)} \, d\theta \Big) d\varphi = \hat g(n) \, \hat f(n) , $$
vì tích phân bên trong bằng $\hat f(n)$ theo @eq:fser-shift.
:::

## Tổng riêng và các nhân

Các hàm $e_m$ tách ra một hệ số:
$$ (e_m * f)(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i m (\theta - \varphi)} f(\varphi) \, d\varphi = \hat f(m) \, e^{i m \theta} . $$
Cộng lại trên $|m| \le N$, ta viết được tổng riêng @eq:fser-partial-sum dưới dạng một tích chập,
$$ S_N f = D_N * f , \qquad D_N(\theta) = \sum_{|n| \le N} e^{i n \theta} . $$ {#eq:fser-partial-sum-kernel}
Đa thức lượng giác $D_N$ là nhân Dirichlet. Chương 2 tìm một dạng đóng cho nó và dùng nó để nghiên cứu sự hội tụ của $S_N f$.

Theo cùng cách đó, N5 đã định nghĩa tích phân Poisson của $g$ trên đường tròn là $P[g](r e^{i \theta}) = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) g(t) \, dt$ (@def:harm-poisson-integral). Đây là $(P_r * g)(\theta)$. Theo phần 2 và @prop:fser-poisson-coefficients, các hệ số của nó là $r^{|n|} \hat g(n)$. Vậy $P_r * g$ là chuỗi của $g$ với các thừa số $r^{|n|}$ được chèn vào, và khi $r \to 1$ các thừa số này dần tới $1$.

## Làm trơn

Cho $0 < \delta < \pi$, và cho hàm lều $h_\delta$ bằng $\frac{2\pi}{\delta} (1 - |\theta|/\delta)$ khi $|\theta| < \delta$ và bằng $0$ ở những chỗ khác trên $[-\pi, \pi]$. Nó liên tục, $h_\delta \ge 0$, và trung bình của nó là $\hat h_\delta(0) = 1$. Với $n \ne 0$,
$$ \hat h_\delta(n) = \frac{1}{\delta} \int_{-\delta}^{\delta} \Big( 1 - \frac{|\theta|}{\delta} \Big) \cos n\theta \, d\theta = \Big( \frac{\sin(n \delta / 2)}{n \delta / 2} \Big)^2 , $$ {#eq:fser-hat}
bằng một lần tích phân từng phần. Khi đó $f * h_\delta$ là một trung bình của các giá trị của $f$ trên $[\theta - \delta, \theta + \delta]$, với trọng số lớn nhất tại $\theta$. Vì $h_\delta$ bị chặn, phần 4 cho thấy hàm này liên tục với mọi $f \in L^1(\mathbb{T})$. @fig:fser-convolution minh họa điều đó cho một hàm bậc thang.

::: figure fig:fser-convolution {fig=n8-fser-convolution width=0.95}
Trái: hàm lều $h_\delta$ với $\delta = 0.5$, có đỉnh $2\pi/\delta \approx 12.57$ và trung bình $1$. Phải: hàm bậc thang $f = \mathbf{1}_{(-\pi/2, \pi/2)}$ và $f * h_\delta$. Tích chập bằng $1$ trên $[-\pi/2 + \delta, \pi/2 - \delta]$ và bằng $0$ khi $\pi/2 + \delta \le |\theta| \le \pi$. Trên mỗi đoạn dốc, nó đi qua $\frac12$ tại bước nhảy của $f$, và nó bằng $\frac18$ tại $\pi/2 + \delta/2$.
:::

Các hệ số của $f * h_\delta$ là $\hat f(n) \hat h_\delta(n)$. Theo @eq:fser-hat, chúng không vượt quá $4 |\hat f(n)| / (n \delta)^2$, nên việc làm trơn thể hiện qua sự giảm nhanh hơn của các hệ số.

## Tính một tích chập

Lấy mẫu $f$ và $g$ tại $\theta_j = 2\pi j / M$ và áp dụng công thức hình thang cho @eq:fser-convolution, ta được tổng vòng $\frac{1}{M} \sum_{k} f(\theta_{j - k}) g(\theta_k)$, trong đó chỉ số $j - k$ lấy theo modulo $M$. Biến đổi rời rạc biến tổng này thành một tích, đúng như phần 2 làm với tích phân.

::: algorithm alg:fser-convolution (Tích chập bằng biến đổi rời rạc)
1. đầu vào: các hàm $f$ và $g$ trên $\mathbb{T}$, số mẫu $M$
2. với $j = 0, \dots, M - 1$:
3. | $x_j \leftarrow f(\theta_j)$, $y_j \leftarrow g(\theta_j)$, trong đó $\theta_j = 2\pi j / M$
4. $a \leftarrow$ các hệ số @eq:fser-trapezoid của $x$, $b \leftarrow$ các hệ số của $y$, với $n = 0, \dots, M - 1$
5. với $n = 0, \dots, M - 1$: $a_n \leftarrow a_n b_n$
6. với $j = 0, \dots, M - 1$: $w_j \leftarrow \sum_{n} a_n e^{2\pi i j n / M}$
7. trả về $w_0, \dots, w_{M - 1}$, các giá trị xấp xỉ của $(f * g)(\theta_j)$
:::

```go file=examples/N8/fseries/fseries.go region=convolution
x := make([]complex128, M)
y := make([]complex128, M)
for j := 0; j < M; j++ {
    theta := 2 * math.Pi * float64(j) / float64(M)
    x[j], y[j] = complex(f(theta), 0), complex(g(theta), 0)
}
a, b := dft(x, false), dft(y, false)
for n := range a {
    a[n] *= b[n] // the coefficient of f * g is the product
}
h := dft(a, true)
out := make([]float64, M)
for j := range out {
    out[j] = real(h[j])
}
```

Các bước 4 đến 6 cho $w_j = \frac{1}{M} \sum_k x_{j-k} y_k$, nhờ tính trực giao của các hàm mũ rời rạc.

::: check chk:fser-convolution
1. Cho $f$ là sóng vuông. Tìm $e_2 * f$ và $e_1 * f$.
2. Chứng minh rằng $S_N(S_M f) = S_{\min(N, M)} f$ với $f \in L^1(\mathbb{T})$.
3. Cho $f$ là sóng vuông. Tìm các hệ số của $f * f$, và so sánh chúng với các hệ số của sóng tam giác.
:::
