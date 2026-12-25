---
title: Tích phân chu tuyến
source: content/N5-complex-analysis/03-cauchy-theorem/02-cint-contour-integral.md
source_hash: "a13285d7"
translator: agent
reviewed_by: ""
---

Tích phân của một hàm dọc một đường cong nhân mỗi giá trị $f(z)$ với một bước nhỏ $dz$ dọc đường cong rồi cộng lại. Mục này định nghĩa nó, liên hệ nó với các tích phân đường của N2, và chứng minh ước lượng mà phần lớn các chứng minh của chương dùng.

## Định nghĩa

::: definition def:cint-contour-integral (Tích phân chu tuyến)
Cho $\gamma \colon [a, b] \to \mathbb{C}$ là một đường cong trơn từng khúc, và cho $f$ là một hàm phức liên tục trên vết $\gamma^*$ của nó. **Tích phân chu tuyến** của $f$ dọc $\gamma$ là
$$ \int_\gamma f(z) \, dz = \int_a^b f(\gamma(t)) \, \gamma'(t) \, dt . $$ {#eq:cint-contour-integral}
Tích phân của một hàm phức $g = g_1 + i g_2$ trên $[a, b]$ là $\int_a^b g = \int_a^b g_1 + i \int_a^b g_2$. Nếu $\gamma$ chỉ trơn trên các khúc $[t_{j-1}, t_j]$, vế phải là tổng các tích phân trên các khúc. Khi $\gamma$ đóng, ta cũng viết $\oint_\gamma f(z) \, dz$.
:::

::: lean def:cint-contour-integral
:::

Hàm dưới dấu tích phân liên tục trên mỗi khúc, nên tích phân tồn tại. Định lý cơ bản của giải tích đúng với các hàm phức trên một khoảng, áp dụng cho cả hai phần.

Viết $f = u + iv$ và $\gamma = x + iy$. Khi đó $f(\gamma) \gamma' = (u x' - v y') + i (v x' + u y')$, và do đó
$$ \int_\gamma f(z) \, dz = \int_\gamma (u \, dx - v \, dy) + i \int_\gamma (v \, dx + u \, dy) . $$ {#eq:cint-real-parts}
Hai tích phân ở vế phải là các tích phân đường của các trường vectơ $(u, -v)$ và $(v, u)$ (@def:line-integral-vector). Quy tắc $dz = dx + i \, dy$ là một cách để nhớ công thức này.

::: proposition prop:cint-reparametrization (Các quy tắc của tích phân chu tuyến)
Cho $\gamma$, $\gamma_1$ và $\gamma_2$ là các đường cong trơn từng khúc, và cho $f$ và $g$ liên tục trên vết của chúng.

1. Tích phân là tuyến tính: $\int_\gamma (\alpha f + \beta g) \, dz = \alpha \int_\gamma f \, dz + \beta \int_\gamma g \, dz$ với $\alpha, \beta \in \mathbb{C}$.
2. Một phép tham số hóa lại không làm thay đổi tích phân.
3. Đường cong ngược đổi dấu tích phân: $\int_{-\gamma} f \, dz = -\int_\gamma f \, dz$.
4. Nếu $\gamma_1$ kết thúc tại nơi $\gamma_2$ bắt đầu, thì $\int_{\gamma_1 + \gamma_2} f \, dz = \int_{\gamma_1} f \, dz + \int_{\gamma_2} f \, dz$.
:::

::: proof
Phần 1 đúng vì tích phân trên $[a, b]$ là tuyến tính. Phần 2 và 3 suy ra từ @eq:cint-real-parts và @thm:line-integral-reparametrization, hoặc trực tiếp từ phép đổi biến $t = \varphi(s)$, với $\varphi(s) = a + b - s$ cho phần 3. Phần 4 đúng vì đường cong nối là $\gamma_1$ trên một khoảng và là một phép tịnh tiến của $\gamma_2$ trên khoảng tiếp theo.
:::

::: lean prop:cint-reparametrization
:::

## Lũy thừa trên đường tròn

::: proposition prop:cint-circle-powers (Tích phân của lũy thừa trên đường tròn)
Cho $c \in \mathbb{C}$, $r > 0$ và $n \in \mathbb{Z}$. Khi đó
$$ \oint_{C(c, r)} (z - c)^n \, dz = \begin{cases} 2\pi i , & n = -1 , \\ 0 , & n \ne -1 . \end{cases} $$ {#eq:cint-circle-powers}
:::

::: proof
Trên đường tròn $z = c + r e^{it}$, nên $(z - c)^n = r^n e^{int}$ và $dz = i r e^{it} \, dt$. Tích phân là
$$ i r^{n+1} \int_0^{2\pi} e^{i(n+1)t} \, dt = i r^{n+1} \int_0^{2\pi} \big( \cos (n+1)t + i \sin (n+1)t \big) \, dt . $$
Với $n = -1$ hàm dưới dấu tích phân bằng $1$, và tích phân bằng $2\pi i$. Với $n \ne -1$ côsin và sin của $(n+1)t$ chạy qua $|n+1|$ chu kỳ trọn vẹn, và cả hai tích phân đều bằng $0$.
:::

::: lean prop:cint-circle-powers
:::

Giá trị không phụ thuộc vào bán kính. @fig:cint-circle-powers vẽ kết quả này, và cả tích phân dọc cung từ $c + r$ tới $c + r e^{it}$ như một điểm di chuyển theo $t$.

::: figure fig:cint-circle-powers {fig=n5-cint-circle-powers width=0.85}
(a) Các tích phân của $z^n$ trên đường tròn đơn vị với $n = -3, \dots, 3$. Mỗi phần thực bằng $0$, và phần ảo bằng $2\pi \approx 6.283$ với $n = -1$ và bằng $0$ trong các trường hợp khác. (b) Tích phân của $z^n$ dọc cung của đường tròn đơn vị từ $1$ tới $e^{it}$, khi $t$ chạy từ $0$ tới $2\pi$. Với $n = 0, 1, 2$ nó bằng $(e^{i(n+1)t} - 1)/(n + 1)$, chạy $n + 1$ lần quanh một đường tròn bán kính $1/(n+1)$ và kết thúc tại $0$. Với $n = -1$ nó bằng $it$, kết thúc tại $2\pi i$.
:::

::: example ex:cint-path-dependence (Một đường cong đóng có tích phân khác không)
Cho $f(z) = \bar z$. Trên đường tròn đơn vị $\bar z = e^{-it}$, nên $\oint_{C(0,1)} \bar z \, dz = \int_0^{2\pi} e^{-it} \, i e^{it} \, dt = 2\pi i$. Đường cong đóng này cho một tích phân khác không, mặc dù $\bar z$ liên tục khắp nơi.
:::

Hàm $\bar z$ không có đạo hàm phức (@prop:hol-conjugate-nowhere), và các định lý của chương này chứng tỏ rằng đó chính là lý do.

## Ước lượng theo độ dài

::: lemma lem:cint-modulus-integral (Môđun của một tích phân)
Cho $g \colon [a, b] \to \mathbb{C}$ liên tục từng khúc. Khi đó $\big| \int_a^b g(t) \, dt \big| \le \int_a^b |g(t)| \, dt$.
:::

::: proof
Đặt $I = \int_a^b g$. Nếu $I = 0$ thì không có gì phải chứng minh. Ngược lại đặt $w = |I| / I$, một số với $|w| = 1$. Khi đó
$$ |I| = w I = \int_a^b w g(t) \, dt = \int_a^b \operatorname{Re} \big( w g(t) \big) \, dt \le \int_a^b |w g(t)| \, dt = \int_a^b |g(t)| \, dt . $$
Bước thứ ba đúng vì $wI$ là số thực, nên phần ảo của tích phân bằng $0$.
:::

::: lean lem:cint-modulus-integral
:::

::: theorem thm:cint-estimate (Ước lượng theo độ dài)
Cho $\gamma$ là một đường cong trơn từng khúc, và cho $f$ liên tục trên $\gamma^*$ với $|f(z)| \le M$ với mọi $z \in \gamma^*$. Khi đó
$$ \Big| \int_\gamma f(z) \, dz \Big| \le M \, L(\gamma) . $$ {#eq:cint-estimate}
:::

::: proof
Theo @lem:cint-modulus-integral trên mỗi khúc,
$$ \Big| \int_\gamma f(z) \, dz \Big| \le \int_a^b |f(\gamma(t))| \, |\gamma'(t)| \, dt \le M \int_a^b |\gamma'(t)| \, dt = M \, L(\gamma) . $$
:::

::: lean thm:cint-estimate
:::

Ta gọi @eq:cint-estimate là **ước lượng theo độ dài**. Lựa chọn tốt nhất cho $M$ là giá trị lớn nhất của $|f|$ trên tập compact $\gamma^*$, tồn tại theo @thm:mcont-extreme-value.

::: example ex:cint-estimate (Một đường tròn lớn)
Cho $R > 1$. Trên đường tròn $|z| = R$ ta có $|z^2 + 1| \ge |z|^2 - 1 = R^2 - 1$. Vậy
$$ \Big| \oint_{C(0, R)} \frac{dz}{z^2 + 1} \Big| \le \frac{2\pi R}{R^2 - 1} \to 0 \qquad (R \to \infty) . $$
Định lý biến dạng của @sec:cint-homotopy chứng tỏ rằng tích phân này như nhau với mọi $R > 1$. Một hằng số dần tới $0$ thì bằng $0$, nên tích phân bằng $0$ với mỗi $R > 1$.
:::

## Giới hạn dưới dấu tích phân

::: proposition prop:cint-uniform-limit (Giới hạn đều)
Cho $\gamma$ là một đường cong trơn từng khúc, và cho $f_n$ là các hàm liên tục trên $\gamma^*$ hội tụ đều trên $\gamma^*$ tới $f$. Khi đó $\int_\gamma f_n \, dz \to \int_\gamma f \, dz$. Nếu chuỗi $\sum_n g_n$ các hàm liên tục hội tụ đều trên $\gamma^*$, thì $\int_\gamma \sum_n g_n \, dz = \sum_n \int_\gamma g_n \, dz$.
:::

::: proof
Giới hạn $f$ liên tục theo @thm:nsp-uniform-limit. Đặt $M_n = \max_{\gamma^*} |f_n - f|$, dần tới $0$. Theo ước lượng theo độ dài, $|\int_\gamma f_n \, dz - \int_\gamma f \, dz| \le M_n L(\gamma) \to 0$. Với chuỗi, áp dụng điều này cho các tổng riêng.
:::

::: lean prop:cint-uniform-limit
:::

::: example ex:cint-coefficients (Các hệ số của một chuỗi lũy thừa)
Cho $f(z) = \sum_{n \ge 0} a_n z^n$ có bán kính hội tụ $R$, và cho $0 < r < R$. Chuỗi hội tụ đều trên đường tròn $|z| = r$ (@thm:cps-cauchy-hadamard). Với $k \ge 0$ chuỗi của $f(z)/z^{k+1} = \sum_n a_n z^{n - k - 1}$ cũng hội tụ đều ở đó. Theo @prop:cint-uniform-limit và @prop:cint-circle-powers, chỉ số hạng $n = k$ còn lại:
$$ a_k = \frac{1}{2\pi i} \oint_{C(0, r)} \frac{f(z)}{z^{k+1}} \, dz . $$ {#eq:cint-coefficients}
:::

Vậy các giá trị của một chuỗi lũy thừa trên một đường tròn xác định mọi hệ số của nó. Chương 4 mở rộng công thức này từ chuỗi lũy thừa tới mọi hàm chỉnh hình.

## Tính tích phân trên đường tròn

Trên đường tròn $C(c, r)$, lấy $N$ điểm cách đều $z_k = c + r \omega^k$ với $\omega = e^{2\pi i/N}$ và $k = 0, \dots, N - 1$. Công thức hình thang cho hàm tuần hoàn $f(c + re^{it}) \, i r e^{it}$ trên $[0, 2\pi]$ cho
$$ T_N = \frac{2\pi i}{N} \sum_{k=0}^{N-1} f(z_k) (z_k - c) . $$ {#eq:cint-trapezoid}

::: algorithm alg:cint-trapezoid (Tích phân chu tuyến trên đường tròn bằng công thức hình thang)
1. cho $f$, tâm $c$, bán kính $r$ và số điểm $N$
2. đặt $s = 0$
3. với mỗi $k = 0, 1, \dots, N - 1$
4. | đặt $w = r e^{2\pi i k/N}$ và cộng $f(c + w) \, w$ vào $s$
5. trả về $T_N = 2\pi i s / N$
:::

Chương trình làm theo các bước từng dòng một.

```go file=examples/N5/contour/contour.go region=circle
var s complex128
for k := 0; k < n; k++ {
    w := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(n))
    s += f(c+w) * w
}
return s * complex(0, 2*math.Pi/float64(n))
```

Với $f(z) = (z - c)^m$ tổng @eq:cint-trapezoid là $\frac{2\pi i}{N} r^{m+1} \sum_k \omega^{k(m+1)}$. Tổng các lũy thừa của $\omega^{m+1}$ bằng $N$ khi $N$ chia hết $m + 1$, và bằng $0$ trong trường hợp ngược lại, như với các căn của đơn vị ở Chương 1. Cho $f(z) = \sum_{m \ge 0} a_m (z - c)^m$ trên một đĩa bán kính $\rho > r$. Tích phân chính xác bằng $0$, và công thức cho
$$ T_N = 2\pi i \sum_{j \ge 1} a_{jN - 1} \, r^{jN} . $$ {#eq:cint-trapezoid-error}
Nếu $|a_m| \le K / \rho^m$ với mọi $m$, sai số không quá $2\pi K \rho \, q^N / (1 - q^N)$ với $q = r/\rho < 1$. Nó giảm theo cấp số nhân khi $N$ tăng.

Với $f(z) = 1/(z - 2)$ trên đường tròn đơn vị, $a_m = -2^{-m-1}$, và @eq:cint-trapezoid-error cho $T_N = -2\pi i / (2^N - 1)$. Các sai số với $N = 10$, $20$ và $40$ vào khoảng $6.1 \cdot 10^{-3}$, $6.0 \cdot 10^{-6}$ và $5.7 \cdot 10^{-12}$. @exr:cint-trapezoid-compute yêu cầu chạy các phép tính như vậy.

::: check chk:cint-contour-integral
1. Tính $\int_{[0, 1 + i]} z^2 \, dz$ từ định nghĩa.
2. Chặn $\big| \int_{[0, 1 + i]} e^{z^2} \, dz \big|$ bằng ước lượng theo độ dài, với $|e^{w}| = e^{\operatorname{Re} w}$.
3. Tính $\oint_{C(1, 2)} \frac{dz}{(z - 1)^3}$ và $\oint_{C(1, 2)} \frac{3}{z - 1} \, dz$.
:::
