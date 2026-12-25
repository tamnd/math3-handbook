---
title: "Hiện tượng Gibbs"
source: content/N8-fourier-analysis/02-convergence-summability/07-fejr-gibbs.md
source_hash: "97afc350"
translator: agent
reviewed_by: ""
---

Gần bước nhảy tại $0$, các tổng riêng của sóng vuông $w$ vượt quá $1$ (@fig:fejr-opening). Đỉnh dịch về phía bước nhảy và dần tới một giá trị của tích phân sin
$$ \operatorname{Si}(x) = \int_0^x \frac{\sin u}{u} \, du . $$
Vì $\operatorname{Si}' (x) = \frac{\sin x}{x}$, hàm $\operatorname{Si}$ tăng trên $[0, \pi]$, giảm trên $[\pi, 2\pi]$, và cứ thế; giá trị lớn nhất của nó trên $[0, \infty)$ là $\operatorname{Si}(\pi) = 1.85194$, và $\operatorname{Si}(x) \to \frac{\pi}{2}$ khi $x \to \infty$. Vì $\hat w(n) = 0$ với $n$ chẵn, $S_{2m} w = S_{2m-1} w$, nên ta lấy $N = 2m - 1$.

::: theorem thm:fejr-gibbs (Hiện tượng Gibbs cho sóng vuông) {lean="none: an analysis of the partial sums of the square wave; Mathlib has no Gibbs phenomenon"}
Cho $m \ge 1$ và $N = 2m - 1$.

1. $S_N w(\theta) = \dfrac{2}{\pi} \displaystyle\int_0^\theta \frac{\sin 2mt}{\sin t} \, dt$ với $0 \le \theta \le \pi$.
2. Trên $[0, \pi]$, giá trị lớn nhất của $S_N w$ đạt tại $\theta = \frac{\pi}{2m} = \frac{\pi}{N + 1}$ và tại $\pi - \frac{\pi}{N + 1}$.
3. $S_N w \big( \frac{\pi}{N + 1} \big) \to \frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$ khi $N \to \infty$.
4. Với mỗi $\delta \in (0, \frac{\pi}{2})$, $S_N w \to 1$ đều trên $[\delta, \pi - \delta]$.
:::

::: proof
Phần 1. Theo @eq:fejr-square-sum, $\frac{d}{d\theta} S_N w(\theta) = \frac{4}{\pi} \sum_{j=1}^{m} \cos (2j - 1) \theta$. Công thức tích cho $2 \sin \theta \cos (2j - 1)\theta = \sin 2j\theta - \sin (2j - 2)\theta$, và tổng theo $j$ rút gọn liên tiếp:
$$ \sum_{j=1}^{m} \cos (2j - 1) \theta = \frac{\sin 2m\theta}{2 \sin \theta} , \qquad 0 < \theta < \pi . $$ {#eq:fejr-odd-cosines}
Vì $S_N w(0) = 0$, lấy tích phân ta được phần 1.

Phần 2. Mỗi $\sin k\theta$ với $k$ lẻ đối xứng qua $\frac{\pi}{2}$, nên $S_N w(\pi - \theta) = S_N w(\theta)$, và chỉ cần xét $[0, \frac{\pi}{2}]$. Đặt $\theta_k = \frac{k\pi}{2m}$. Theo phần 1, $S_N w$ tăng trên $[\theta_k, \theta_{k+1}]$ khi $k$ chẵn và giảm khi $k$ lẻ. Vậy giá trị lớn nhất của nó trên $[0, \frac{\pi}{2}]$ đạt tại một trong các điểm $\theta_k$ với $k$ lẻ và $k \le m$. Cho $k$ lẻ với $k + 2 \le m$. Với $t \in [\theta_k, \theta_{k+1}]$, đặt $t' = t + \frac{\pi}{2m}$. Khi đó $\sin 2mt' = -\sin 2mt \ge 0$, và $\sin t' > \sin t > 0$ vì $t < t' \le \frac{\pi}{2}$. Vậy
$$ \int_{\theta_{k+1}}^{\theta_{k+2}} \frac{\sin 2mt'}{\sin t'} \, dt' = \int_{\theta_k}^{\theta_{k+1}} \frac{-\sin 2mt}{\sin (t + \frac{\pi}{2m})} \, dt < \int_{\theta_k}^{\theta_{k+1}} \frac{-\sin 2mt}{\sin t} \, dt , $$
và theo phần 1, điều này nói rằng $S_N w(\theta_{k+2}) < S_N w(\theta_k)$. Các giá trị tại $\theta_1, \theta_3, \dots$ giảm dần, và giá trị lớn nhất đạt tại $\theta_1 = \frac{\pi}{2m}$.

Phần 3. Đặt $u = 2mt$ trong phần 1:
$$ S_N w \Big( \frac{\pi}{2m} \Big) = \frac{2}{\pi} \int_0^\pi \frac{\sin u}{2m \sin (u / 2m)} \, du . $$
Khi $m \to \infty$, $2m \sin (u/2m) \to u$ với mỗi $u$. Vì $\sin x \ge \frac{2x}{\pi}$ trên $[0, \frac{\pi}{2}]$ và $\frac{u}{2m} \le \frac{\pi}{2}$, mẫu số không nhỏ hơn $\frac{2u}{\pi}$, và hàm dưới dấu tích phân không vượt quá $\frac{\pi}{2}$. Theo định lý hội tụ bị trội, tích phân dần tới $\int_0^\pi \frac{\sin u}{u} \, du = \operatorname{Si}(\pi)$.

Phần 4. Do tính đối xứng, chỉ cần lấy $\theta \in [\delta, \frac{\pi}{2}]$. Theo Mục 2.3, $S_N w(\frac{\pi}{2}) \to 1$. Theo phần 1 và tích phân từng phần,
$$ \int_\theta^{\pi/2} \frac{\sin 2mt}{\sin t} \, dt = \Big[ -\frac{\cos 2mt}{2m \sin t} \Big]_\theta^{\pi/2} - \int_\theta^{\pi/2} \frac{\cos 2mt \cos t}{2m \sin^2 t} \, dt . $$
Các số hạng biên không vượt quá $\frac{1}{2m} + \frac{1}{2m \sin \delta}$. Tích phân cuối không vượt quá $\frac{1}{2m} \int_\theta^{\pi/2} \frac{\cos t}{\sin^2 t} \, dt = \frac{1}{2m} \big( \frac{1}{\sin \theta} - 1 \big)$. Vậy $|S_N w(\theta) - S_N w(\frac{\pi}{2})| \le \frac{2}{\pi} \cdot \frac{3}{2m \sin \delta}$ với mọi $\theta \in [\delta, \frac{\pi}{2}]$.
:::

Vậy các tổng riêng hội tụ về $1$ trên mỗi $[\delta, \pi - \delta]$, nhưng các giá trị lớn nhất của chúng trên $(0, \pi)$ dần tới $1.17898$. Bước nhảy của $w$ tại $0$ bằng $2$, và độ vượt quá $0.17898$ bằng $8.95$ phần trăm của bước nhảy đó. Đây là **hiện tượng Gibbs**. @fig:fejr-gibbs cho thấy đỉnh dịch về $0$ ở cùng một độ cao. Theo biến $u = \frac{(N + 1) \theta}{\pi}$, các đường cong tiến tới $\frac{2}{\pi} \operatorname{Si}(\pi u)$, theo chứng minh của phần 3 với $\pi u$ thay cho $\pi$.

::: figure fig:fejr-gibbs {fig=n8-fejr-gibbs width=0.95}
(a) $S_9 w$ (nét đứt), $S_{99} w$ (nét chấm) và $S_{999} w$ (nét liền) trên $[0, 0.8]$, với các đỉnh $1.18233$, $1.17901$ và $1.17898$ tại $\frac{\pi}{N + 1}$ (các chấm). (b) Cũng các tổng đó theo $u = \frac{(N + 1) \theta}{\pi}$, với đường cong giới hạn $\frac{2}{\pi} \operatorname{Si}(\pi u)$ (nét đứt). Đỉnh nằm tại $u = 1$.
:::

Henry Wilbraham tìm ra độ vượt quá này năm 1848 [@wilbraham1848], và J. Willard Gibbs mô tả lại nó năm 1899 [@gibbs1899].

## Tính đỉnh

Chương trình dưới đây tìm đỉnh mà không cần phần 2.

::: algorithm alg:fejr-gibbs (Đỉnh của tổng riêng)
1. đầu vào: một số lẻ $N$
2. đặt $x = 3/(N + 1)$
3. lặp lại: tính $d_1 = \sum_{k \text{ odd} \le N} \cos kx$ và $d_2 = -\sum_{k \text{ odd} \le N} k \sin kx$, và thay $x$ bởi $x - d_1/d_2$, cho đến khi bước nhỏ hơn $10^{-15} x$
4. trả về $x$ và $S_N w(x)$
:::

```go file=examples/N8/kernels/kernels.go region=gibbs
x = 3 / float64(n+1) // a first guess near pi/(N + 1)
for step := 0; step < 50; step++ {
    d1, d2 := 0.0, 0.0 // the first and second derivatives
    for k := 1; k <= n; k += 2 {
        d1 += math.Cos(float64(k) * x)
        d2 -= float64(k) * math.Sin(float64(k)*x)
    }
    dx := d1 / d2
    x -= dx
    if math.Abs(dx) < 1e-15*x {
        break
    }
}
return x, Square(n, x)
```

Các phép kiểm thử tìm được các đỉnh $1.18233$, $1.17901$ và $1.17898$ với $N = 9$, $99$ và $999$, tại các vị trí lệch không quá $10^{-12}$ so với $\frac{\pi}{N + 1}$, và $\frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$ theo công thức Simpson.

## Các bước nhảy khác, và các trung bình Fejér

Cùng tỉ lệ phần trăm đó xuất hiện tại mọi bước nhảy của một hàm trơn từng khúc. A2 Mục 8.7 đã quan sát thấy nó cho sóng răng cưa $\frac{\pi - x}{2}$ của @ex:cip-sawtooth, và @exr:fejr-gibbs-sawtooth chứng minh rằng độ vượt quá của nó bằng $(\operatorname{Si}(\pi) - \frac{\pi}{2})/\pi = 0.0895$ của bước nhảy $\pi$. Với một hàm trơn từng khúc $f$ có các bước nhảy $J_i$ tại $x_i$, hãy trừ đi $\frac{J_i}{\pi}$ nhân với sóng răng cưa dời tới $x_i$. Phần còn lại là một hàm $g$ liên tục và trơn từng khúc, với $\hat g(n) = \widehat{g'}(n)/(in)$ khi $n \ne 0$. Theo bất đẳng thức Cauchy-Schwarz và bất đẳng thức Bessel, $\sum_n |\hat g(n)| < \infty$, nên $S_N g \to g$ đều, theo định lý Fejér. Mỗi sóng răng cưa hội tụ đều ở xa bước nhảy của chính nó, nên gần $x_i$, các tổng riêng của $f$ vượt quá một lượng $0.0895 \, |J_i|$ trong giới hạn.

Các trung bình Fejér hành xử khác. Nếu $m \le f \le M$ thì $m \le \sigma_N f \le M$, vì $\sigma_N f(\theta)$ là một trung bình của $f(\theta - t)$ với trọng $F_N \ge 0$ có trung bình $1$. Với sóng vuông, $-1 < \sigma_N w < 1$, vì $F_N$ chỉ triệt tiêu tại hữu hạn điểm. Các trung bình Fejér không bao giờ vượt quá. @fig:fejr-fejer-means so sánh chúng với các tổng riêng.

::: figure fig:fejr-fejer-means {fig=n8-fejr-fejer-means width=0.95}
(a) Các trung bình Fejér $\sigma_9 w$ và $\sigma_{99} w$ của sóng vuông trên $[-\pi, \pi]$. Chúng nằm ngặt giữa $-1$ và $1$. (b) Gần bước nhảy: $S_{99} w$, với đỉnh $1.17901$, và $\sigma_{99} w$, tăng lên tới $1$ mà không vượt quá.
:::

::: check chk:fejr-gibbs
1. Các cực đại địa phương của $S_3 w = \frac{4}{\pi} (\sin \theta + \frac13 \sin 3\theta)$ trong $(0, \pi)$ nằm ở đâu? So sánh với phần 2 của @thm:fejr-gibbs.
2. Vì sao không thể loại bỏ độ vượt quá bằng cách cộng một hằng số vào $w$?
3. Với một hàm $f$ thỏa $0 \le f \le 1$, ta nói được gì về $\sigma_N f$ và về $S_N f$?
:::
