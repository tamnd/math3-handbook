---
title: Tích phân eliptic và trung bình cộng-nhân
source: content/N5-complex-analysis/13-elliptic/06-ell-integrals.md
source_hash: "3a1fccac"
translator: agent
reviewed_by: ""
---

Về mặt lịch sử, bài toán ngược xuất hiện trước. Các tích phân eliptic xuất hiện trong độ dài của một elip và trong chuyển động của một con lắc, và các hàm eliptic được tìm ra như hàm ngược của chúng. Mục này cho thấy $\wp$ đảo ngược một tích phân eliptic như thế nào, và trung bình cộng-nhân của Gauss tính các chu kỳ như thế nào.

## Đảo ngược một tích phân

::: definition def:ell-elliptic-integral (Tích phân eliptic)
Một **tích phân eliptic** là một tích phân $\int R(t, \sqrt{p(t)}) \, dt$, trong đó $R$ là một hàm hữu tỉ hai biến và $p$ là một đa thức bậc $3$ hoặc $4$ với các nghiệm phân biệt.
:::

Tích phân $K$ của @eq:conf-k là một ví dụ, với $p(t) = (1 - t^2)(1 - k^2 t^2)$. Với $t = \sin \varphi$ nó trở thành
$$ K(k) = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} , \qquad E(k) = \int_0^{\pi/2} \sqrt{1 - k^2 \sin^2 \varphi} \, d\varphi , $$ {#eq:ell-legendre-k}
các tích phân đầy đủ loại một và loại hai, theo ký hiệu của Legendre. Elip $x = a \sin \varphi$, $y = b \cos \varphi$ với $a \ge b$ và độ lệch tâm $e = \sqrt{1 - b^2/a^2}$ có độ dài $4 \int_0^{\pi/2} \sqrt{a^2 \cos^2 \varphi + b^2 \sin^2 \varphi} \, d\varphi = 4 a E(e)$. Đây là tích phân eliptic đầu tiên, và nó cho ra cái tên.

Hàm $\wp$ đảo ngược tích phân với $p(t) = 4t^3 - g_2 t - g_3$. Lấy một dàn chữ nhật với $\omega_1 > 0$ và $\omega_2 \in i \mathbb{R}$. Như @fig:ell-wp-real cho thấy, $\wp$ thực trên $(0, \frac{\omega_1}{2}]$ và giảm từ $+\infty$ xuống $e_1$, nên $\wp' < 0$ ở đó. Theo @eq:ell-differential-equation, $\wp' = -\sqrt{4 \wp^3 - g_2 \wp - g_3}$ trên khoảng này. Với $0 < z \le \frac{\omega_1}{2}$, phép thế $t = \wp(s)$ cho
$$ z = \int_{\wp(z)}^{\infty} \frac{dt}{\sqrt{4t^3 - g_2 t - g_3}} , \qquad \frac{\omega_1}{2} = \int_{e_1}^{\infty} \frac{dt}{\sqrt{4t^3 - g_2 t - g_3}} . $$ {#eq:ell-inversion}
Vậy $z \mapsto \wp(z)$ là hàm ngược của tích phân, và nửa chu kỳ là một tích phân eliptic đầy đủ. Abel và Jacobi nghiên cứu các hàm ngược theo cách này, và họ thấy rằng các hàm ngược đơn giản hơn các tích phân [@abel1827b; @jacobi1829].

## Con lắc

Một con lắc có chiều dài $L$ thỏa $\theta'' = -\frac{g}{L} \sin \theta$, trong đó $\theta$ là góc so với phương thẳng đứng và $g$ là gia tốc trọng trường. Với các góc nhỏ, $\sin \theta \approx \theta$, và chu kỳ là $T_0 = 2\pi \sqrt{L/g}$, không phụ thuộc vào biên độ. Với các góc lớn, điều này sai.

Cho con lắc dao động giữa $-\theta_0$ và $\theta_0$. Nhân phương trình với $\theta'$ rồi lấy tích phân. Vì $\theta' = 0$ tại $\theta = \theta_0$,
$$ \theta'^2 = \frac{2g}{L} (\cos \theta - \cos \theta_0) = \frac{4g}{L} \left( k^2 - \sin^2 \frac{\theta}{2} \right) , \qquad k = \sin \frac{\theta_0}{2} . $$
Một phần tư chu kỳ là thời gian từ $\theta = 0$ đến $\theta = \theta_0$, tức là $\int_0^{\theta_0} d\theta / \theta'$. Thế $\sin \frac{\theta}{2} = k \sin \varphi$. Khi đó $\frac12 \cos \frac{\theta}{2} \, d\theta = k \cos \varphi \, d\varphi$ và $k^2 - \sin^2 \frac{\theta}{2} = k^2 \cos^2 \varphi$, nên
$$ \frac{d\theta}{\theta'} = \sqrt{\frac{L}{g}} \, \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} , \qquad T = 4 \sqrt{\frac{L}{g}} \, K \left( \sin \frac{\theta_0}{2} \right) . $$ {#eq:ell-pendulum}
@fig:ell-pendulum so sánh $T$ với $T_0$.

::: figure fig:ell-pendulum {fig=n5-ell-pendulum width=0.65}
Chu kỳ $T$ của một con lắc dao động tới góc $\theta_0$, chia cho chu kỳ $T_0$ của các dao động nhỏ. Tỉ số bằng $\frac{2}{\pi} K(\sin \frac{\theta_0}{2})$. Nó bằng $1.0174$ tại $30^\circ$ và $1.1803$ tại $90^\circ$, và tăng không bị chặn khi $\theta_0$ dần tới $180^\circ$.
:::

## Trung bình cộng-nhân

Gauss tìm ra một cách nhanh để tính các tích phân này.

::: definition def:ell-agm (Trung bình cộng-nhân)
Với $a \ge b > 0$, cho $a_0 = a$, $b_0 = b$ và
$$ a_{n+1} = \frac{a_n + b_n}{2} , \qquad b_{n+1} = \sqrt{a_n b_n} . $$ {#eq:ell-agm}
Giới hạn chung $M(a, b)$ của hai dãy là **trung bình cộng-nhân** của $a$ và $b$.
:::

Giới hạn tồn tại. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, $b_n \le b_{n+1} \le a_{n+1} \le a_n$. Vậy $(a_n)$ giảm, $(b_n)$ tăng, và cả hai hội tụ. Ngoài ra
$$ a_{n+1} - b_{n+1} = \frac{(\sqrt{a_n} - \sqrt{b_n})^2}{2} = \frac{(a_n - b_n)^2}{2 (\sqrt{a_n} + \sqrt{b_n})^2} \le \frac{(a_n - b_n)^2}{8 b} , $$ {#eq:ell-agm-quadratic}
nên hai giới hạn bằng nhau, và số chữ số đúng xấp xỉ tăng gấp đôi sau mỗi bước. @fig:ell-agm cho thấy các bước đầu với $a = \sqrt 2$ và $b = 1$.

::: figure fig:ell-agm {fig=n5-ell-agm width=0.7}
Trung bình cộng-nhân của $\sqrt2$ và $1$. Hàng $n$ cho thấy khoảng $[b_n, a_n]$. Độ dài các khoảng là $0.414$, $0.018$, $3.3 \cdot 10^{-5}$ và $1.2 \cdot 10^{-10}$, và hàng cuối là điểm $M(\sqrt 2, 1) = 1.19814023$.
:::

::: theorem thm:ell-agm-period (Gauss)
Với $a \ge b > 0$,
$$ \int_0^{\pi/2} \frac{d\varphi}{\sqrt{a^2 \cos^2 \varphi + b^2 \sin^2 \varphi}} = \int_0^{\infty} \frac{dt}{\sqrt{(t^2 + a^2)(t^2 + b^2)}} = \frac{\pi}{2 M(a, b)} . $$ {#eq:ell-agm-period}
:::

::: proof
Phép thế $t = b \tan \varphi$ biến tích phân thứ nhất thành tích phân thứ hai. Gọi tích phân thứ hai là $J(a, b)$. Ta chứng minh rằng $J(a, b) = J(a_1, b_1)$.

Thế $t = \frac12 (s - \frac{ab}{s})$ vào $J(a_1, b_1)$. Khi $s$ chạy trên $(0, \infty)$, $t$ chạy trên $\mathbb{R}$ đúng một lần, và $dt = \frac{1}{2s} (s + \frac{ab}{s}) \, ds$. Một phép tính ngắn cho
$$ t^2 + a_1^2 = \frac{(s^2 + a^2)(s^2 + b^2)}{4 s^2} , \qquad t^2 + b_1^2 = \frac14 \left( s + \frac{ab}{s} \right)^2 . $$
Vậy
$$ \frac{dt}{\sqrt{(t^2 + a_1^2)(t^2 + b_1^2)}} = \frac{2 \, ds}{\sqrt{(s^2 + a^2)(s^2 + b^2)}} . $$
Hàm dưới dấu tích phân của $J$ chẵn theo $t$, nên $2 J(a_1, b_1) = \int_{-\infty}^{\infty} = 2 J(a, b)$.

Bằng quy nạp, $J(a, b) = J(a_n, b_n)$ với mọi $n$. Vì $b_n \le a_n$, hàm dưới dấu tích phân của $J(a_n, b_n)$ nằm giữa $(t^2 + a_n^2)^{-1}$ và $(t^2 + b_n^2)^{-1}$. Với $\int_0^\infty \frac{dt}{t^2 + c^2} = \frac{\pi}{2c}$, ta được $\frac{\pi}{2 a_n} \le J(a, b) \le \frac{\pi}{2 b_n}$. Khi $n \to \infty$, cả hai cận dần tới $\frac{\pi}{2 M(a, b)}$.
:::

Với $a = 1$ và $b = k' = \sqrt{1 - k^2}$, tích phân thứ nhất trong @eq:ell-agm-period là $K(k)$ của @eq:ell-legendre-k, vì $\cos^2 \varphi + k'^2 \sin^2 \varphi = 1 - k^2 \sin^2 \varphi$. Vậy
$$ K(k) = \frac{\pi}{2 M(1, \sqrt{1 - k^2})} . $$ {#eq:ell-k-agm}
Đây là giá trị mà @alg:conf-schwarz-christoffel dùng để kiểm tra. Với hằng số lemniscate $\varpi$ của @exr:conf-lemniscate, $\varpi = \sqrt2 \, K(\frac{1}{\sqrt 2}) = \pi / M(\sqrt 2, 1)$. Gauss tìm ra hệ thức này bằng tính toán số ngày 30 tháng 5 năm 1799, và ông ghi trong nhật ký rằng nó mở ra một lĩnh vực mới của giải tích [@cox1984].

Định lý này cũng cho các chu kỳ của $\wp$. Trong @eq:ell-inversion, thế $t = e_1 + s^2$. Với @eq:ell-roots, $4t^3 - g_2 t - g_3 = 4 s^2 (s^2 + e_1 - e_2)(s^2 + e_1 - e_3)$, và do đó
$$ \frac{\omega_1}{2} = \int_0^\infty \frac{ds}{\sqrt{(s^2 + e_1 - e_2)(s^2 + e_1 - e_3)}} = \frac{\pi}{2 M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})} . $$ {#eq:ell-half-period}
Với dàn vuông, $e_2 = 0$ và $e_3 = -e_1$, nên $\frac12 = \frac{\pi}{2 \sqrt{e_1} M(\sqrt2, 1)}$. Điều này cho $e_1 = \varpi^2 \approx 6.875186$, giá trị trong @fig:ell-wp-real.

## Tính toán

Tổng trên dàn @eq:ell-wp hội tụ chậm, nhưng có một cận sai số. @eq:ell-wp-term chặn các số hạng có $|\omega| \ge 2|z|$, và lập luận của @prop:ell-lattice-sum chặn phần đuôi.

::: algorithm alg:ell-wp (Hàm ℘ bằng một tổng trên dàn)
1. cho $\omega_1, \omega_2$, một điểm $z \notin \Lambda$ và một mức cắt $n$ với $2|z| \le n h$
2. tính tổng các số hạng của @eq:ell-wp và @eq:ell-wp-prime trên $\omega = m \omega_1 + k \omega_2$ với $\max(|m|, |k|) \le n$
3. chặn phần còn lại bằng các số hạng có $\max(|m|, |k|) > n$: vành $j$ có $4j$ cặp $\pm \omega$, mỗi cặp có $|\omega| \ge j h$
4. trả về hai tổng và hai cận
:::

Sai số có bậc $n^{-2}$, nên mỗi chữ số thêm tốn gấp mười lần công sức. Chương trình dưới đây theo đúng thuật toán.

```go file=examples/N5/elliptic/elliptic.go region=wp
// Wp returns the values of the Weierstrass function and of its derivative at
// z, summed over the lattice points m W1 + k W2 with max(|m|, |k|) <= n, and
// a bound for the error of each sum. The point z must not be a lattice point.
func (L Lattice) Wp(z complex128, n int) (p, dp complex128, errP, errD float64, err error) {
    h := L.height()
    if h == 0 {
        return 0, 0, 0, 0, ErrDegenerate
    }
    if 2*cmplx.Abs(z) > float64(n)*h {
        return 0, 0, 0, 0, ErrTooLarge
    }
    p = 1 / (z * z)
    dp = -2 / (z * z * z)
    for m := -n; m <= n; m++ {
        for k := -n; k <= n; k++ {
            if m == 0 && k == 0 {
                continue
            }
            w := complex(float64(m), 0)*L.W1 + complex(float64(k), 0)*L.W2
            d := z - w
            p += 1/(d*d) - 1/(w*w)
            dp += -2 / (d * d * d)
        }
    }
    // The terms for w and -w together are at most 104/9 |z|^2/|w|^4 and
    // 832/27 |z|/|w|^4 when |w| >= 2|z|; ring j has 4j pairs, |w| >= j h.
    a := cmplx.Abs(z)
    tail := 1 / (2 * math.Pow(float64(n), 2) * math.Pow(h, 4))
    errP = 4 * 104.0 / 9 * a * a * tail
    errD = 4 * 832.0 / 27 * a * tail
    return p, dp, errP, errD, nil
}
```

Trung bình cộng-nhân nhanh hơn nhiều. @eq:ell-half-period cần các nghiệm $e_j$, rồi một vài bước của @eq:ell-agm.

::: algorithm alg:ell-agm (Các chu kỳ bằng trung bình cộng-nhân)
1. cho các nghiệm thực $e_1 > e_2 > e_3$ của $4x^3 - g_2 x - g_3$
2. đặt $a = \sqrt{e_1 - e_3}$ và $b = \sqrt{e_1 - e_2}$
3. lặp $(a, b) \leftarrow (\frac{a + b}{2}, \sqrt{ab})$ cho đến khi $a$ và $b$ trùng nhau tới độ chính xác làm việc
4. trả về $\frac{\omega_1}{2} = \frac{\pi}{2a}$
:::

```go file=examples/N5/elliptic/elliptic.go region=agm
// AGM returns the arithmetic-geometric mean of a > 0 and b > 0 and the
// number of steps until the two means agree to the precision of float64.
func AGM(a, b float64) (m float64, steps int) {
    for steps = 0; steps < 64; steps++ {
        if math.Abs(a-b) <= 4e-16*a {
            break
        }
        a, b = (a+b)/2, math.Sqrt(a*b)
    }
    return a, steps
}

// RealHalfPeriod returns the integral of 1/sqrt(4(x-e1)(x-e2)(x-e3)) over
// [e1, infinity), for real roots e1 > e2 > e3. It is the real half period
// of the lattice whose cubic has these roots.
func RealHalfPeriod(e1, e2, e3 float64) float64 {
    m, _ := AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
    return math.Pi / (2 * m)
}
```

Với $M(\sqrt2, 1)$, vòng lặp dừng sau $4$ bước với $1.1981402347355923$. Với dàn vuông và $n = 200$, tổng trên dàn cho $e_1 = 6.875180$ với cận sai số $1.5 \cdot 10^{-4}$; giá trị đúng là $\varpi^2 = 6.875186$. Với $e_1$ này, chương trình được nửa chu kỳ $0.5000002$.

::: check chk:ell-integrals
(a) Tính $a_1, b_1, a_2, b_2$ với $a = 2$, $b = 1$, và cho $M(2, 1)$ với ba chữ số. (b) @eq:ell-pendulum cho $T/T_0$ bằng bao nhiêu khi $\theta_0 = 60^\circ$, nếu $K(\frac12) = 1.68575$? (c) Dùng @eq:ell-agm-period để chứng minh $M(ca, cb) = c M(a, b)$ với $c > 0$.
:::
