---
title: "Tích phân Gauss và mặt cầu"
source: content/N6-measure/11-change-of-variables-rn/05-cvar-gaussian.md
source_hash: "93704a17"
translator: agent
reviewed_by: ""
---

N2 đã tìm $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$ bằng tọa độ cực (@prop:gaussian-integral-polar), tích phân Gauss trong $\mathbb{R}^n$ (@prop:gaussian-integral-rn), và thể tích $\omega_n$ của hình cầu đơn vị bằng một công thức truy hồi (@thm:volume-ball). Diện tích của mặt cầu đến từ các lớp vỏ mỏng (@rem:cov-sphere-area). Ở đây các tích phân là tích phân Lebesgue, diện tích là độ đo $\sigma$ của @def:cvar-surface-measure, và tích phân Gauss cho trực tiếp $\sigma(S^{n-1})$.

::: proposition prop:cvar-gaussian (Tích phân Gauss)
Với mọi $n \ge 1$, $\int_{\mathbb{R}^n} e^{-|x|^2} \, dm(x) = \pi^{n/2}$.
:::

::: proof
Chương 7 đã tìm $\int_{\mathbb{R}} e^{-t^2} \, dm(t) = \sqrt{\pi}$ bằng định lý Tonelli (@ex:fub-gaussian). Vì $e^{-|x|^2} = e^{-x_1^2} \cdots e^{-x_n^2}$, định lý Tonelli cho tích của $n$ tích phân như vậy, tức là $\pi^{n/2}$.
:::

::: proposition prop:cvar-sphere-area (Diện tích của mặt cầu)
Với mọi $n \ge 1$,
$$ \sigma(S^{n-1}) = n \omega_n = \frac{2 \pi^{n/2}}{\Gamma(n/2)} , \qquad \omega_n = \frac{\pi^{n/2}}{\Gamma(n/2 + 1)} . $$ {#eq:cvar-sphere-area}
:::

::: proof
Đẳng thức thứ nhất có trong @sec:cvar-polar. Hàm $e^{-|x|^2}$ xuyên tâm, nên @eq:cvar-radial và @prop:cvar-gaussian cho $\pi^{n/2} = n \omega_n \int_0^\infty e^{-r^2} r^{n-1} \, dr$. Trên mỗi $[c, b]$ với $0 < c < b$, đặt $t = r^2$. Theo @thm:lint-improper và định lý hội tụ đơn điệu, tích phân bằng $\frac12 \int_0^\infty t^{n/2 - 1} e^{-t} \, dt = \frac12 \Gamma(\frac{n}{2})$, với hàm gamma của N1 (@def:gamma-function). Vậy $n \omega_n = 2\pi^{n/2} / \Gamma(\frac n2)$. Cuối cùng, $\Gamma(\frac n2 + 1) = \frac n2 \Gamma(\frac n2)$ theo @exr:tech-gamma-recursion.
:::

Vậy $\sigma(S^1) = 2\pi$, $\sigma(S^2) = 4\pi$ và $\sigma(S^3) = 2\pi^2$. Theo @eq:cov-ball-recursion, $(n + 2) \omega_{n+2} / (n \omega_n) = 2\pi / n$. Vậy diện tích tăng từ $n$ lên $n + 2$ khi và chỉ khi $n \le 6$. Diện tích lớn nhất tại $n = 7$, vì $7 \omega_7 = \frac{16\pi^3}{15} \approx 33.07$ và $8 \omega_8 = \frac{\pi^4}{3} \approx 32.47$. Thể tích lớn nhất tại $n = 5$, như N2 đã tìm ra. @fig:cvar-ball-volume cho thấy cả hai.

::: figure fig:cvar-ball-volume {fig=n6-cvar-ball-volume width=0.9}
Thể tích $\omega_n$ của hình cầu đơn vị (hàng dưới) và diện tích $\sigma(S^{n-1}) = n \omega_n$ của mặt cầu đơn vị (hàng trên) với $n = 1, \dots, 20$. Thể tích lớn nhất tại $n = 5$, khoảng $5.26$, và diện tích lớn nhất tại $n = 7$, khoảng $33.07$. Cả hai dần tới $0$.
:::

@alg:cvar-ball-volume tính $\omega_n$ bằng công thức truy hồi @eq:cov-ball-recursion của N2, và kiểm tra nó bằng cách lấy mẫu. Sai số của nó giảm như $1 / \sqrt{N}$ với $N$ điểm.

::: algorithm alg:cvar-ball-volume (Thể tích của hình cầu đơn vị và diện tích của mặt cầu)
1. cho $n \ge 0$
2. bắt đầu với $\omega_0 = 1$ và $\omega_1 = 2$, và áp dụng $\omega_k = 2\pi \omega_{k-2} / k$ với $k = 2, \dots, n$
3. trả về $\omega_n$ và diện tích $n \omega_n$
4. để kiểm tra, lấy $N$ điểm ngẫu nhiên phân phối đều trong $[-1, 1]^n$, đếm $c$ điểm có $|x| < 1$, và so sánh $2^n c / N$ với $\omega_n$
:::

```go file=examples/N6/jacobian/jacobian.go region=ball
w := [2]float64{1, 2} // omega_0 and omega_1
for k := 2; k <= n; k++ {
    w[k%2] = 2 * math.Pi * w[k%2] / float64(k)
}
```

N2 đã tìm ra rằng trong số chiều cao gần như toàn bộ thể tích của một hình cầu nằm gần bề mặt của nó. Một vectơ Gauss cho thấy một hiệu ứng tương tự. Cho $X$ có mật độ $(2\pi)^{-n/2} e^{-|x|^2/2}$ trên $\mathbb{R}^n$. Theo @eq:cvar-radial và @eq:cvar-sphere-area, với $0 \le a < b$,
$$ \mathbb{P}(a < |X| < b) = \int_a^b q_n(r) \, dr , \qquad q_n(r) = \frac{r^{n-1} e^{-r^2/2}}{2^{n/2 - 1} \, \Gamma(n/2)} . $$
Mật độ $q_n$ lớn nhất tại $r = \sqrt{n - 1}$, và trung bình của $|X|^2$ là $n$. Vậy $|X|$ gần như luôn nằm gần $\sqrt n$, dù mật độ của $X$ lớn nhất tại $0$. Với $n = 10$, $50$ và $100$, xác suất để $\big| |X| - \sqrt n \big| < 1$ là khoảng $0.84$, và xác suất để $\big| |X| - \sqrt n \big| < 2$ lớn hơn $0.995$. @fig:cvar-shell cho thấy $q_n$.

::: figure fig:cvar-shell {fig=n6-cvar-shell width=0.9}
Mật độ $q_n$ của độ dài $|X|$ của một vectơ Gauss chuẩn tắc $X$ trong $\mathbb{R}^n$, với $n = 2$, $10$, $50$ và $100$. Các đỉnh nằm tại $r = \sqrt{n - 1}$, tức là tại $1$, $3$, $7$ và khoảng $9.95$, và chúng có chiều cao gần bằng nhau. Các đường cong dịch sang phải, nhưng chúng không rộng ra.
:::

::: check chk:cvar-gaussian
1. Tìm $\sigma(S^3)$ từ @eq:cvar-sphere-area.
2. Tìm $\int_{\mathbb{R}^3} e^{-|x|^2} \, dm(x)$.
3. $q_3$ lớn nhất tại đâu?
:::
