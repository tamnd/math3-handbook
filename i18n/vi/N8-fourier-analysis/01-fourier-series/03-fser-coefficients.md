---
title: "Các hệ số Fourier"
source: content/N8-fourier-analysis/01-fourier-series/03-fser-coefficients.md
source_hash: "363f231b"
translator: agent
reviewed_by: ""
---

A1 đã định nghĩa các [[fourier-coefficient|hệ số Fourier]] của một vectơ đối với một hệ trực chuẩn. Với hệ $e_n(\theta) = e^{i n \theta}$ của $L^2(\mathbb{T})$, hệ số của $f$ là $\langle e_n, f \rangle$. Tích phân định nghĩa nó có nghĩa với mọi $f \in L^1(\mathbb{T})$.

## Hệ số và chuỗi

::: definition def:fser-fourier-coefficient (Hệ số Fourier)
Cho $f \in L^1(\mathbb{T})$ và $n \in \mathbb{Z}$. Hệ số Fourier thứ $n$ của $f$ là
$$ \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) e^{-i n \theta} \, d\theta . $$ {#eq:fser-coefficient}
:::

::: lean def:fser-fourier-coefficient
:::

Vì $|e^{-i n \theta}| = 1$, mỗi hệ số bị chặn bởi chuẩn:
$$ |\hat f(n)| \le \lVert f \rVert_1 \qquad (n \in \mathbb{Z}) . $$ {#eq:fser-coefficient-bound}
Ánh xạ $f \mapsto \hat f(n)$ là tuyến tính, và theo @eq:fser-shift, tích phân có thể chạy trên bất kỳ khoảng nào có độ dài $2\pi$.

::: definition def:fser-fourier-series (Chuỗi Fourier)
Với $f \in L^1(\mathbb{T})$, **chuỗi Fourier** của nó là chuỗi hình thức $\sum_{n \in \mathbb{Z}} \hat f(n) e^{i n \theta}$. Ta viết
$$ f \sim \sum_{n \in \mathbb{Z}} \hat f(n) e^{i n \theta} . $$
:::

::: lean def:fser-fourier-series
:::

Để nói về sự hội tụ, ta lấy tổng một cách đối xứng.

::: definition def:fser-partial-sum (Tổng riêng)
Cho $f \in L^1(\mathbb{T})$ và $N \ge 0$. Đa thức lượng giác sau được gọi là **tổng riêng của chuỗi Fourier** của $f$ với cấp $N$:
$$ S_N f(\theta) = \sum_{n = -N}^{N} \hat f(n) e^{i n \theta} . $$ {#eq:fser-partial-sum}
Chuỗi hội tụ tại $\theta$ khi $S_N f(\theta)$ hội tụ khi $N \to \infty$.
:::

::: lean def:fser-partial-sum
:::

Theo @thm:hilb-parseval và @thm:hilb-trig-complete, $S_N f \to f$ trong $L^2(\mathbb{T})$ với mỗi $f \in L^2(\mathbb{T})$, và $\lVert f \rVert_2^2 = \sum |\hat f(n)|^2$.

Dạng thực của chuỗi gộp các số hạng ứng với $n$ và $-n$. Đặt
$$ a_n = \hat f(n) + \hat f(-n) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(\theta) \cos n \theta \, d\theta , \qquad b_n = i \big( \hat f(n) - \hat f(-n) \big) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(\theta) \sin n \theta \, d\theta . $$ {#eq:fser-real-form}
Khi đó $\hat f(\pm n) = (a_n \mp i b_n)/2$ với $n \ge 1$, và $\hat f(n) e^{i n \theta} + \hat f(-n) e^{-i n \theta} = a_n \cos n\theta + b_n \sin n\theta$. Do đó
$$ S_N f(\theta) = \frac{a_0}{2} + \sum_{n = 1}^{N} \big( a_n \cos n \theta + b_n \sin n \theta \big) . $$
Với $f$ thực, các số $a_n$ và $b_n$ là thực, và $\hat f(-n) = \overline{\hat f(n)}$.

::: example ex:fser-three-waves (Các hệ số của ba sóng)
Với sóng vuông, $\hat f(0) = 0$, và với $n \ne 0$
$$ \hat f(n) = \frac{1}{2\pi} \Big( \int_0^{\pi} e^{-i n \theta} \, d\theta - \int_{-\pi}^{0} e^{-i n \theta} \, d\theta \Big) = \frac{1}{2\pi} \cdot \frac{2 \big( 1 - (-1)^n \big)}{i n} . $$
Vậy $\hat f(n) = 2/(\pi i n)$ với $n$ lẻ và bằng $0$ với $n$ chẵn, và $b_n = 4/(\pi n)$ với $n$ lẻ. Đặc biệt $|\hat f(\pm 1)| = 2/\pi \approx 0.63662$.

Sóng tam giác $|\theta|$ là hàm chẵn, nên $\hat f(n) = \frac{1}{\pi} \int_0^{\pi} \theta \cos n \theta \, d\theta$. Điều này cho $\hat f(0) = \pi/2$, và tích phân từng phần (@thm:integration-by-parts) cho, với $n \ne 0$,
$$ \hat f(n) = \frac{1}{\pi} \Big[ \frac{\theta \sin n\theta}{n} + \frac{\cos n\theta}{n^2} \Big]_0^{\pi} = \frac{(-1)^n - 1}{\pi n^2} . $$
Vậy $\hat f(n) = -2/(\pi n^2)$ với $n$ lẻ và bằng $0$ với $n \ne 0$ chẵn, và $a_n = -4/(\pi n^2)$ với $n$ lẻ.

Với sóng răng cưa, N7 đã tìm được $\hat f(0) = 0$ và $\hat f(n) = (-1)^n i / n$ (@sec:hilb-fourier). Khi đó $b_n = i \cdot 2 (-1)^n i / n = 2 (-1)^{n+1} / n$. Ba kết quả này chính là các chuỗi @eq:fser-three-waves.
:::

## Tính các hệ số

Lấy $M$ điểm $\theta_j = 2\pi j / M$, $j = 0, \dots, M - 1$, và thay tích phân trên $[0, 2\pi]$ bằng công thức hình thang. Với một hàm tuần hoàn, hai giá trị ở hai đầu của quy tắc bằng nhau, và quy tắc trở thành trung bình của các mẫu:
$$ c_n = \frac{1}{M} \sum_{j = 0}^{M - 1} f(\theta_j) e^{-i n \theta_j} . $$ {#eq:fser-trapezoid}
Đây là biến đổi Fourier rời rạc của A2. Với cách chuẩn hóa của nó, $X_k = \frac{1}{\sqrt M} \sum_j x_j e^{-2\pi i j k / M}$ (@alg:cip-dft), vectơ mẫu $x_j = f(\theta_j)$ cho $c_n = X_n / \sqrt M$ và $c_{-n} = X_{M - n} / \sqrt M$ với $0 < n < M$.

::: algorithm alg:fser-coefficients (Các hệ số Fourier từ các mẫu)
1. đầu vào: một hàm $f$ trên $\mathbb{T}$, số mẫu $M$, cấp $N < M/2$
2. với $j = 0, \dots, M - 1$:
3. | $x_j \leftarrow f(2\pi j / M)$
4. với $n = -N, \dots, N$:
5. | $c_n \leftarrow \frac{1}{M} \sum_{j} x_j e^{-2\pi i m / M}$, trong đó $m = n j \bmod M$
6. trả về $c_{-N}, \dots, c_N$
:::

```go file=examples/N8/fseries/fseries.go region=coefficients
x := make([]float64, M)
for j := range x {
    x[j] = f(2 * math.Pi * float64(j) / float64(M))
}
c := make([]complex128, 2*N+1)
for n := -N; n <= N; n++ {
    var sum complex128
    for j := 0; j < M; j++ {
        // exp(-i n theta_j), with n j reduced modulo M
        m := ((n*j)%M + M) % M
        sum += complex(x[j], 0) * cmplx.Rect(1, -2*math.Pi*float64(m)/float64(M))
    }
    c[n+N] = sum / complex(float64(M), 0)
}
```

Quy tắc là chính xác với một đa thức lượng giác $P = \sum_{|m| < M/2} p_m e_m$. Thật vậy, $\frac{1}{M} \sum_j e^{i (m - n) \theta_j}$ bằng $1$ khi $M$ chia hết $m - n$ và bằng $0$ trong trường hợp còn lại, như một cấp số nhân hữu hạn cho thấy. Với $|m|, |n| < M/2$, giá trị $m$ duy nhất như vậy là $n$. Với các hàm khác, quy tắc có sai số. @exr:fser-dft-square tìm sai số với $n \le 50$.

## Nhân Poisson

N5 đã giới thiệu [[poisson-kernel|nhân Poisson]] (@def:harm-poisson-kernel). Với $0 \le r < 1$, nó là
$$ P_r(\theta) = \sum_{n \in \mathbb{Z}} r^{|n|} e^{i n \theta} = \frac{1 - r^2}{1 - 2 r \cos \theta + r^2} , $$
theo @eq:harm-kernel.

::: proposition prop:fser-poisson-coefficients (Các hệ số của nhân Poisson) {lean="none: Mathlib has no Poisson kernel on the circle"}
Với $0 \le r < 1$ và $n \in \mathbb{Z}$, $\hat P_r(n) = r^{|n|}$. Đặc biệt $P_r > 0$ và $\frac{1}{2\pi} \int_{-\pi}^{\pi} P_r = 1$.
:::

::: proof
Các số hạng của chuỗi thỏa mãn $|r^{|m|} e^{i m \theta}| \le r^{|m|}$, và $\sum_m r^{|m|} = (1 + r)/(1 - r)$ là hữu hạn. Theo tiêu chuẩn M (@thm:weierstrass-m-test), áp dụng cho phần thực và phần ảo, chuỗi hội tụ đều theo $\theta$. Chuỗi của $P_r(\theta) e^{-i n \theta}$ cũng vậy, và ta có thể lấy tích phân từng số hạng (@thm:uniform-limit-integral). Theo @eq:fser-orthogonality,
$$ \hat P_r(n) = \sum_{m \in \mathbb{Z}} r^{|m|} \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i (m - n) \theta} \, d\theta = r^{|n|} . $$
Trường hợp $n = 0$ là giá trị trung bình. Dạng đóng có tử số $1 - r^2 > 0$ và mẫu số $|1 - r e^{i\theta}|^2 > 0$.
:::

@fig:fser-poisson vẽ $P_r$ với ba giá trị của $r$, với đỉnh $P_r(0) = (1 + r)/(1 - r)$.

::: figure fig:fser-poisson {fig=n8-fser-poisson width=0.95}
Trái: nhân Poisson $P_r$ trên $[-\pi, \pi]$ với $r = 0.5$, $0.8$ và $0.95$, có các đỉnh $3$, $9$ và $39$ tại $\theta = 0$. Mỗi nhân có trung bình $1$. Phải: các hệ số $r^{|n|}$ của nó với $|n| \le 10$. Khi $r$ tăng, nhân tập trung tại $0$ và các hệ số dẹt dần về phía $1$.
:::

## Các phép đối xứng

::: proposition prop:fser-symmetries (Tịnh tiến, điều biến, liên hợp, phản xạ)
Cho $f \in L^1(\mathbb{T})$, $a \in \mathbb{R}$ và $k \in \mathbb{Z}$. Với mọi $n \in \mathbb{Z}$:

1. bản tịnh tiến $g(\theta) = f(\theta - a)$ có $\hat g(n) = e^{-i n a} \hat f(n)$;
2. phép điều biến $g(\theta) = e^{i k \theta} f(\theta)$ có $\hat g(n) = \hat f(n - k)$;
3. liên hợp $g = \overline{f}$ có $\hat g(n) = \overline{\hat f(-n)}$;
4. phản xạ $g(\theta) = f(-\theta)$ có $\hat g(n) = \hat f(-n)$.
:::

::: proof
Với 1, thế $\theta = \varphi + a$ và dùng @eq:fser-shift: $\hat g(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\varphi) e^{-i n (\varphi + a)} \, d\varphi = e^{-i n a} \hat f(n)$. Với 2, $e^{i k \theta} e^{-i n \theta} = e^{-i (n - k) \theta}$. Với 3, lấy liên hợp của tích phân cho $\hat f(-n)$. Với 4, thế $\theta = -\varphi$, phép thế này ánh xạ $[-\pi, \pi]$ lên chính nó.
:::

::: lean prop:fser-symmetries
:::

Như vậy một phép tịnh tiến giữ nguyên các độ lớn $|\hat f(n)|$ và xoay các pha, còn một phép điều biến dời các hệ số dọc theo $\mathbb{Z}$. @fig:fser-modulation minh họa cả hai cho một nhân Poisson. Một hàm chẵn $f$ có $\hat f(-n) = \hat f(n)$, nên $b_n = 0$ và chuỗi của nó là một chuỗi cosin. Một hàm lẻ $f$ có $\hat f(-n) = -\hat f(n)$, nên $a_n = 0$ và chuỗi của nó là một chuỗi sin. Sóng tam giác là thực và chẵn, và các hệ số của nó là thực. Sóng vuông và sóng răng cưa là thực và lẻ, và các hệ số của chúng là thuần ảo.

::: figure fig:fser-modulation {fig=n8-fser-modulation width=0.95}
Trái: $f = P_{0.6}$ và bản tịnh tiến $f(\theta - \pi/2)$ của nó. Phải: độ lớn của các hệ số với $|n| \le 8$. Hàm và bản tịnh tiến của nó có cùng các độ lớn $0.6^{|n|}$ (chấm đặc). Phép điều biến $e^{4 i \theta} f$ có các độ lớn $0.6^{|n - 4|}$ (chấm rỗng), tức cùng các giá trị đó dời $4$ vị trí sang phải.
:::

::: check chk:fser-coefficients
1. Cho $f \in L^1(\mathbb{T})$. Tìm các hệ số của $g(\theta) = f(\theta) \cos \theta$ theo các hệ số của $f$.
2. Tìm các hệ số của hàm bằng $\theta$ trên $(0, 2\pi)$, được thác triển với chu kỳ $2\pi$. So sánh với sóng răng cưa $(\pi - \theta)/2$ của A2 (@ex:cip-sawtooth).
3. Không cần tính, hãy xác định các hệ số của $\theta^2$ trên $[-\pi, \pi]$ là thực hay thuần ảo, và liệu $\hat f(-n) = \hat f(n)$ hay không.
:::
