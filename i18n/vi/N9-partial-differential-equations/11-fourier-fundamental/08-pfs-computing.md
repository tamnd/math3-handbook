---
title: "Tính toán bằng biến đổi nhanh"
source: content/N9-partial-differential-equations/11-fourier-fundamental/08-pfs-computing.md
source_hash: "6d47089e"
translator: agent
reviewed_by: ""
---

## Một chương trình giải không có bước thời gian

Cho $g$ và $h$ có chu kỳ $\ell$ trên đường thẳng. Khi đó biến đổi là một danh sách các hệ số ứng với các số sóng $k = \frac{2\pi j}{\ell}$. Mỗi phương trình của ta nhân hệ số với những thừa số đã biết. Đó là $e^{-k^2 t}$ cho nhiệt, $\cos kt$ và $\frac{\sin kt}{k}$ cho sóng, và $\cos \omega t$ và $\frac{\sin \omega t}{\omega}$ với $\omega = \sqrt{k^2 + \mu^2}$ cho Klein-Gordon.

::: algorithm alg:pfs-spectral (Chương trình giải tuần hoàn)
Đầu vào: các giá trị của $g$ và $h$ tại $N$ điểm cách đều nhau của một chu kỳ $\ell$, với $N$ là một lũy thừa của $2$. Ngoài ra có một thời điểm $t$, và hai thừa số $\alpha(k, t)$ và $\beta(k, t)$ của phương trình. Đầu ra: các giá trị của $u(\cdot, t)$ tại các điểm đó.

1. Đặt $c \leftarrow$ biến đổi nhanh của $g$, và $d \leftarrow$ biến đổi nhanh của $h$.
2. Với mỗi chỉ số có số sóng $k$: $c_k \leftarrow \alpha(k, t) \, c_k + \beta(k, t) \, d_k$.
3. Trả về biến đổi nhanh ngược của $c$.
:::

```go file=examples/N9/fourier/fourier.go region=spectral
// Solve returns the samples of u at the time t for the samples g and h
// of the data over one period.
func Solve(g, h []complex128, period, t float64, f Factors) []complex128 {
    c, d := pde.Forward(g), pde.Forward(h)
    for j := range c {
        k := 2 * math.Pi * pde.Freq(j, len(c), period)
        a, b := f(k, t)
        c[j] = complex(a, 0)*c[j] + complex(b, 0)*d[j]
    }
    return pde.Backward(c)
}

// KleinGordon returns the factors of u_tt = u_xx - mu^2 u, mu > 0.
func KleinGordon(mu float64) Factors {
    return func(k, t float64) (float64, float64) {
        w := math.Hypot(k, mu)
        return math.Cos(w * t), math.Sin(w*t) / w
    }
}
```

Chương trình lấy biến đổi nhanh từ gói của N8 (@alg:fpde-heat).

*Chính xác theo thời gian.* Cho $g$ và $h$ là các đa thức lượng giác với $|j| < \frac N2$. Biến đổi rời rạc tìm các hệ số của chúng mà không có sai số, vì $N$ sóng này trực giao trên lưới. Vậy kết quả là nghiệm chính xác tại các điểm lưới, sai khác sai số làm tròn, với mỗi $t$. Không có bước thời gian và không có số Courant như trong @sec:pwv-leapfrog. Trong phép thử của chúng tôi với $N = 64$ và $t = 7.3$, sai số lớn nhất nhỏ hơn $10^{-12}$ cho cả ba phương trình. Trong phép thử thứ hai với $N = 256$, chúng tôi tính năng lượng của Klein-Gordon từ đầu ra, bằng một tỉ sai phân theo $t$. Nó khớp với giá trị chính xác đến $10^{-6}$.

*Sai số do lấy mẫu.* Một hệ số với $|j| \ge \frac N2$ bị tính vào một chỉ số khác. Với dữ kiện trơn, hệ số này nhỏ hơn mọi lũy thừa của $\frac1N$, nên một $N$ vừa phải là đủ.

*Sai số do chu kỳ.* Với dữ kiện trên toàn đường thẳng, ta chọn $\ell$ lớn đến mức $g$ và $h$ nhỏ bên ngoài $[-\frac\ell2, \frac\ell2]$. Khi đó hàm tính được gần bằng nghiệm ứng với dữ kiện tuần hoàn $\sum_j g(x + j\ell)$. Theo tính tuyến tính, nghiệm này là $\sum_j u(x + j\ell, t)$, tổng của $u$ và các bản tịnh tiến của nó. Với nhiệt và $g = e^{-x^2}$, ta biết $u = (1 + 4t)^{-1/2} e^{-x^2/(1 + 4t)}$ từ @eq:pht-gaussian-solution. Sai số lớn nhất tại hai đầu $x = \pm\frac\ell2$, nơi bản tịnh tiến gần nhất lớn bằng chính $u$:
$$ \text{sai số} \approx \frac{1}{\sqrt{1 + 4t}} \, e^{-\ell^2/(4(1 + 4t))} . $$ {#eq:pfs-period-error}
Với $t = 1$ và $\ell = 16$, số này là $1.2 \cdot 10^{-6}$. Với sóng, các bản tịnh tiến đến sau một thời gian hữu hạn. Nếu dữ kiện bằng $0$ khi $|x| > a$ thì sai số tại $|x| \le b$ bằng $0$ chừng nào $|t| \le \ell - a - b$.

::: check chk:pfs-computing
1. Hãy cho các thừa số $\alpha$ và $\beta$ của $u_t + cu_x = 0$. Vì sao phải thay đổi chương trình cho chúng?
2. Dữ kiện triệt tiêu khi $|x| > 1$, và ta cần sóng tại $|x| \le 3$ cho đến $t = 20$. Chu kỳ nào là đủ?
3. Vì sao @alg:pfs-spectral không cần điều kiện nào như $\tau \le \delta$?
:::
