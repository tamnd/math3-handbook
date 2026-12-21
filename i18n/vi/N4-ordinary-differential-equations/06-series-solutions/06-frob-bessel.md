---
title: Phương trình Bessel
source: content/N4-ordinary-differential-equations/06-series-solutions/06-frob-bessel.md
source_hash: "cf28f775"
translator: agent
reviewed_by: ""
---

Phương trình
$$ x^2 y'' + x y' + (x^2 - \nu^2) \, y = 0 , \qquad x > 0 , $$ {#eq:frob-bessel}
với một hằng số $\nu \ge 0$ là **phương trình Bessel** cấp $\nu$. Với phương trình này người ta thường viết $x$ cho biến. Nó xuất hiện mỗi khi toán tử Laplace được tách biến trong tọa độ cực hoặc tọa độ trụ: với mặt trống rung của @sec:frob-bessel-zeros, với nhiệt trong một hình trụ và với sóng trong một ống. Điểm kỳ dị duy nhất của nó trong $\mathbb{R}$ là $0$, một điểm kỳ dị chính quy theo @ex:frob-singular-kinds, với đa thức chỉ số $F(r) = r^2 - \nu^2$ và các số mũ $\pm \nu$.

## Các hàm Bessel loại một

Ở đây $p = 1$ và $q = x^2 - \nu^2$, nên $q_2 = 1$ là hệ số duy nhất ngoài $p_0$ và $q_0$. Hệ thức truy hồi @eq:frob-frobenius-recurrence cho số mũ $r$ là
$$ F(r + k) \, a_k = -a_{k-2} , \qquad F(r + k) = (r + k)^2 - \nu^2 , $$
với $a_{-1} = 0$. Với $r = \nu$ ta được $F(\nu + 1) a_1 = 0$ với $F(\nu + 1) = 2\nu + 1 > 0$, nên $a_1 = 0$ và mọi hệ số lẻ đều triệt tiêu. Với các hệ số chẵn, $F(\nu + 2m) = 4m(m + \nu)$, nên
$$ a_{2m} = -\frac{a_{2m-2}}{4 m (m + \nu)} = \frac{(-1)^m \, a_0}{4^m \, m! \, (\nu + 1)(\nu + 2) \cdots (\nu + m)} . $$
Tích $(\nu + 1) \cdots (\nu + m)$ bằng $\Gamma(\nu + m + 1)/\Gamma(\nu + 1)$, theo $\Gamma(s + 1) = s \Gamma(s)$. Cách chọn $a_0 = 1/(2^\nu \Gamma(\nu + 1))$ làm công thức gọn.

::: definition def:frob-bessel (Hàm Bessel loại một)
Với $\nu$ thực, **hàm Bessel** loại một cấp $\nu$ là
$$ J_\nu(x) = \sum_{m \ge 0} \frac{(-1)^m}{m! \, \Gamma(m + \nu + 1)} \Big( \frac{x}{2} \Big)^{2m + \nu} , \qquad x > 0 , $$ {#eq:frob-bessel-series}
trong đó $1/\Gamma(m + \nu + 1)$ được hiểu là $0$ khi $m + \nu + 1$ bằng $0$ hoặc là một số nguyên âm.
:::

::: lean def:frob-bessel
:::

Quy ước cho $1/\Gamma$ khớp với giới hạn, vì $|\Gamma(s)| \to \infty$ khi $s$ dần tới $0$ hoặc tới một số nguyên âm. Với $\nu = 0$ và $\nu = 1$,
$$ J_0(x) = 1 - \frac{x^2}{4} + \frac{x^4}{64} - \frac{x^6}{2304} + \cdots , \qquad J_1(x) = \frac{x}{2} - \frac{x^3}{16} + \frac{x^5}{384} - \cdots . $$

::: theorem thm:frob-bessel-series (Chuỗi của các hàm Bessel)
Với mỗi $\nu$ thực, chuỗi @eq:frob-bessel-series hội tụ với mọi $x > 0$, và $J_\nu$ giải phương trình Bessel @eq:frob-bessel cấp $|\nu|$. Nếu $\nu \ge 0$ không phải số nguyên thì $J_\nu$ và $J_{-\nu}$ tạo thành một hệ nghiệm cơ bản trên $(0, \infty)$. Với một số nguyên $n$, $J_{-n} = (-1)^n J_n$.
:::

::: proof
Viết $J_\nu = \sum_m d_m x^{2m + \nu}$ với $d_m = (-1)^m / (2^{2m + \nu} m! \, \Gamma(m + \nu + 1))$. Ở những chỗ $d_m \ne 0$ và $d_{m+1} \ne 0$, ta có $|d_{m+1}/d_m| = 1/(4(m + 1)(m + \nu + 1))$, dần tới $0$, nên theo tiêu chuẩn tỉ số chuỗi hội tụ với mọi $x$. Lấy từng số hạng,
$$ x^2 J_\nu'' + x J_\nu' - \nu^2 J_\nu = \sum_m \big( (2m + \nu)^2 - \nu^2 \big) d_m x^{2m + \nu} = \sum_m 4m(m + \nu) \, d_m x^{2m+\nu} , $$
và $x^2 J_\nu = \sum_m d_{m-1} x^{2m + \nu}$. Vậy phương trình đúng nếu $4m(m + \nu) d_m = -d_{m-1}$ với $m \ge 1$. Với $m + \nu \ne 0$ điều này suy ra từ $\Gamma(m + \nu + 1) = (m + \nu) \Gamma(m + \nu)$. Nếu $m + \nu = 0$ thì $1/\Gamma(m + \nu) = 0$, nên $d_{m-1} = 0$ và cả hai vế đều bằng $0$. Cấp của phương trình là $|\nu|$, vì chỉ có $\nu^2$ xuất hiện trong đó.

Cho $\nu > 0$ không phải số nguyên. Khi đó $\Gamma(1 - \nu)$ hữu hạn và khác $0$, và khi $x \to 0$,
$$ J_\nu(x) \sim \frac{(x/2)^\nu}{\Gamma(\nu + 1)} \to 0 , \qquad J_{-\nu}(x) \sim \frac{(x/2)^{-\nu}}{\Gamma(1 - \nu)} \to \pm \infty . $$
Một hàm bị chặn và một hàm không bị chặn không phải là bội của nhau, nên hai nghiệm độc lập. Với $\nu = -n$ các số hạng với $m < n$ triệt tiêu, và với $m = n + l$,
$$ J_{-n}(x) = \sum_{l \ge 0} \frac{(-1)^{n + l}}{(n + l)! \, l!} \Big( \frac{x}{2} \Big)^{2l + n} = (-1)^n J_n(x) . $$
:::

Với $\nu$ không nguyên mà các số mũ $\pm\nu$ sai khác một số nguyên, tức là với $\nu = \frac12, \frac32, \dots$, định lý cho hai nghiệm độc lập không chứa logarit. Đây là trường hợp $c = 0$ của @prop:frob-log-case: các hệ số lẻ triệt tiêu, và bước $k = 2\nu$, là một số lẻ, có $0$ ở cả hai vế. Với $\nu = n$ nguyên, định lý chỉ cho một nghiệm, và nghiệm thứ hai cần một logarit.

Trường hợp $\nu = \frac12$ là sơ cấp. @exr:lvar-normal-form đã tìm ra các nghiệm $x^{-1/2} \sin x$ và $x^{-1/2} \cos x$, và chuỗi cho các thừa số.

::: proposition prop:frob-bessel-half (Các hàm Bessel cấp một nửa)
Với $x > 0$,
$$ J_{1/2}(x) = \sqrt{\frac{2}{\pi x}} \, \sin x , \qquad J_{-1/2}(x) = \sqrt{\frac{2}{\pi x}} \, \cos x . $$
:::

::: proof
Ta chứng minh công thức thứ nhất; công thức thứ hai là @exr:frob-bessel-half. Từ $\Gamma(\frac12) = \sqrt{\pi}$ và $\Gamma(s + 1) = s \Gamma(s)$,
$$ \Gamma\big( m + \tfrac32 \big) = \tfrac{2m + 1}{2} \cdot \tfrac{2m - 1}{2} \cdots \tfrac12 \sqrt{\pi} = \frac{(2m + 1)!}{2^{2m+1} \, m!} \sqrt{\pi} , $$
vì $(2m + 1)(2m - 1) \cdots 1 = (2m + 1)!/(2^m m!)$. Vậy $m! \, \Gamma(m + \frac32) = (2m + 1)! \sqrt{\pi} / 2^{2m+1}$, và số hạng thứ $m$ của @eq:frob-bessel-series với $\nu = \frac12$ là
$$ \frac{(-1)^m \, 2^{2m+1}}{(2m + 1)! \sqrt{\pi}} \cdot \frac{x^{2m + 1/2}}{2^{2m + 1/2}} = \sqrt{\frac{2}{\pi x}} \cdot \frac{(-1)^m x^{2m+1}}{(2m + 1)!} . $$
Tổng theo $m$ là $\sqrt{2/(\pi x)} \sin x$.
:::

## Các hệ thức truy hồi

Các hàm Bessel có cấp kề nhau được nối với nhau qua các đạo hàm.

::: proposition prop:frob-bessel-recurrence (Các hệ thức truy hồi của hàm Bessel)
Với $\nu$ thực và $x > 0$,
$$ \big( x^\nu J_\nu(x) \big)' = x^\nu J_{\nu - 1}(x) , \qquad \big( x^{-\nu} J_\nu(x) \big)' = -x^{-\nu} J_{\nu + 1}(x) . $$ {#eq:frob-bessel-derivative}
Do đó
$$ J_{\nu - 1} + J_{\nu + 1} = \frac{2\nu}{x} J_\nu , \qquad J_{\nu - 1} - J_{\nu + 1} = 2 J_\nu' , $$ {#eq:frob-bessel-three-term}
và nói riêng $J_0' = -J_1$.
:::

::: proof
Theo @eq:frob-bessel-series, $x^\nu J_\nu = \sum_m (-1)^m x^{2m + 2\nu} / (2^{2m + \nu} m! \, \Gamma(m + \nu + 1))$. Lấy đạo hàm số hạng thứ $m$ cho thừa số $2(m + \nu)$, và $(m + \nu)/\Gamma(m + \nu + 1) = 1/\Gamma(m + \nu)$, kể cả khi $m + \nu = 0$. Vậy
$$ \big( x^\nu J_\nu \big)' = \sum_m \frac{(-1)^m \, x^{2m + 2\nu - 1}}{2^{2m + \nu - 1} \, m! \, \Gamma(m + \nu)} = x^\nu \sum_m \frac{(-1)^m}{m! \, \Gamma(m + \nu)} \Big( \frac{x}{2} \Big)^{2m + \nu - 1} = x^\nu J_{\nu - 1} . $$
Tương tự, $x^{-\nu} J_\nu = \sum_m (-1)^m x^{2m} / (2^{2m + \nu} m! \, \Gamma(m + \nu + 1))$. Số hạng $m = 0$ là hằng, và với $m \ge 1$ đạo hàm của số hạng là
$$ \frac{(-1)^m \, x^{2m - 1}}{2^{2m + \nu - 1} (m - 1)! \, \Gamma(m + \nu + 1)} = -x^{-\nu} \frac{(-1)^{m-1}}{(m - 1)! \, \Gamma(m - 1 + \nu + 2)} \Big( \frac{x}{2} \Big)^{2(m-1) + \nu + 1} , $$
tức là số hạng thứ $m - 1$ của $-x^{-\nu} J_{\nu + 1}$. Khai triển các đạo hàm trong @eq:frob-bessel-derivative cho $J_\nu' + \frac{\nu}{x} J_\nu = J_{\nu - 1}$ và $J_\nu' - \frac{\nu}{x} J_\nu = -J_{\nu + 1}$. Tổng và hiệu của hai phương trình này là @eq:frob-bessel-three-term. Với $\nu = 0$, phương trình thứ hai cho $J_0' = -J_1$.
:::

Hệ thức đầu của @eq:frob-bessel-three-term tính $J_{n+1}$ từ $J_n$ và $J_{n-1}$. Cùng với @prop:frob-bessel-half, nó cho mọi $J_{n + 1/2}$ theo $\sin$, $\cos$ và các lũy thừa của $x$. @fig:frob-bessel-j vẽ $J_0$, $J_1$ và $J_2$. Chúng dao động như các sóng tắt dần, và các không điểm của $J_0$ và $J_1$ xen kẽ nhau.

::: figure fig:frob-bessel-j {fig=n4-frob-bessel-j width=0.9}
Các hàm Bessel $J_0$ (nét liền), $J_1$ (nét đứt) và $J_2$ (nét chấm) với $0 \le x \le 20$. $J_0(0) = 1$, còn $J_n$ bắt đầu như $(x/2)^n / n!$ với $n \ge 1$. Biên độ giảm như $x^{-1/2}$, và khoảng cách giữa hai không điểm liên tiếp dần tới $\pi$.
:::

## Hàm sinh

Các hàm $J_n$ cấp nguyên là các hệ số của một hàm hai biến.

::: example ex:frob-generating (Hàm sinh)
Với $x > 0$ và $z \ne 0$,
$$ \exp\Big( \frac{x}{2} \Big( z - \frac{1}{z} \Big) \Big) = \sum_{n = -\infty}^{\infty} J_n(x) \, z^n . $$ {#eq:frob-generating}
Để thấy điều này, nhân hai chuỗi $e^{xz/2} = \sum_{j \ge 0} (x/2)^j z^j / j!$ và $e^{-x/(2z)} = \sum_{m \ge 0} (-1)^m (x/2)^m z^{-m} / m!$. Cả hai hội tụ tuyệt đối, nên tích có thể được sắp theo các lũy thừa của $z$. Với $n \ge 0$, lũy thừa $z^n$ đến từ $j = n + m$, với hệ số
$$ \sum_{m \ge 0} \frac{(-1)^m}{m! \, (n + m)!} \Big( \frac{x}{2} \Big)^{n + 2m} = J_n(x) . $$
Với $n < 0$, thay $z$ bởi $-1/z$ không làm vế trái thay đổi, nên hệ số của $z^{n}$ là $(-1)^n J_{-n} = J_n$. Với $z = 1$ vế trái bằng $1$. Các số hạng lẻ triệt tiêu từng cặp, vì $J_{-n} = -J_n$ với $n$ lẻ, và
$$ 1 = J_0(x) + 2 J_2(x) + 2 J_4(x) + 2 J_6(x) + \cdots . $$ {#eq:frob-bessel-sum}
:::

[@watson1922, Section 2.1] lấy @eq:frob-generating làm định nghĩa của $J_n$, và suy ra chuỗi và phương trình từ đó.

## Tính $J_n$

Chuỗi @eq:frob-bessel-series tốt khi $x$ nhỏ. Với $x = 20$, số hạng lớn nhất của nó vào khoảng $7.6 \cdot 10^6$, trong khi $J_0(20) = 0.167$, nên phép tính dấu phẩy động mất khoảng bảy chữ số. Hệ thức truy hồi @eq:frob-bessel-three-term tránh được điều này, nhưng nó phải chạy theo đúng chiều.

::: pitfall pit:frob-forward-recurrence (Hệ thức truy hồi đi lên)
Hệ thức $J_{n+1} = \frac{2n}{x} J_n - J_{n-1}$ là một hệ thức truy hồi tuyến tính cấp hai theo $n$, và các hàm Bessel loại hai ở dưới cũng thỏa nó. Với $n > x$, các hàm $J_n(x)$ giảm nhanh khi $n$ tăng, trong khi các nghiệm loại hai tăng. Một sai số trong $J_0$ và $J_1$ là một bội nhỏ của một nghiệm tăng, và nó lấn át $J_n$. Với $x = 1$, khi tính từ các giá trị chính xác của $J_0(1)$ và $J_1(1)$ trong độ chính xác kép, hệ thức truy hồi đi lên cho $J_8(1)$ với chỉ ba chữ số đúng, và $J_{10}(1) = -6.9 \cdot 10^{-9}$ thay vì $2.6 \cdot 10^{-10}$, sai cả dấu.
:::

Khi đi xuống, vai trò đổi ngược: khi $n$ giảm, các hàm $J_n$ tăng còn các hàm kia giảm. Vậy ta bắt đầu tại một $m$ lớn với $J_{m+1} = 0$ và $J_m$ bằng một số rất nhỏ, chạy hệ thức truy hồi xuống tới $n = 0$, và thu được các số gần như tỉ lệ với $J_m(x), \dots, J_0(x)$. Thừa số chưa biết được suy ra từ @eq:frob-bessel-sum.

::: algorithm alg:frob-bessel (Các hàm Bessel bằng hệ thức truy hồi đi xuống)
1. đầu vào: cấp $n \ge 0$ và $x > 0$
2. nếu $x^2 < 4(n + 1)$: trả về tổng của @eq:frob-bessel-series, lấy tới khi một số hạng nhỏ hơn sai số làm tròn
3. chọn một số chẵn $m$ lớn hơn hẳn $\max(n, x)$, và đặt $f_{m+1} = 0$ và $f_m = 10^{-300}$
4. với $k = m, m - 1, \dots, 1$: đặt $f_{k-1} = \frac{2k}{x} f_k - f_{k+1}$, và nếu các số trở nên lớn hơn $10^{250}$ thì chia mọi số đã lưu cho $10^{250}$
5. trả về $f_n / (f_0 + 2 f_2 + 2 f_4 + \cdots + 2 f_m)$
:::

Hàm `BesselJ` của gói `series` lấy $m = \max(n, x) + 20 + \sqrt{40 \max(n, x)}$, làm tròn lên thành một số chẵn, và chỉ giữ hai giá trị cuối, giá trị $f_n$ và tổng đang cộng dồn:

```go file=examples/N4/series/series.go region=bessel
m := int(math.Max(float64(n), x)) + 20 + int(math.Sqrt(40*math.Max(float64(n), x)))
m += m % 2
next, cur := 0.0, 1e-300
norm, jn := 0.0, 0.0
for k := m; k > 0; k-- {
    prev := 2*float64(k)/x*cur - next
    next, cur = cur, prev
    if k-1 == n {
        jn = cur
    }
    if (k-1)%2 == 0 && k-1 > 0 {
        norm += 2 * cur
    }
    if math.Abs(cur) > 1e250 {
        next, cur, norm, jn = next*1e-250, cur*1e-250, norm*1e-250, jn*1e-250
    }
}
norm += cur
return jn / norm
```

Các kiểm thử của nó so sánh $J_n(x)$ với $n \le 5$ và $x \le 20$ với các giá trị từ chuỗi trong số học chính xác với $60$ chữ số. Tất cả khớp tới $10^{-14}$.

## Nghiệm thứ hai cho cấp nguyên

Với $\nu = n$ nguyên, các số mũ $\pm n$ sai khác số nguyên $2n$, và với $n = 0$ chúng trùng nhau. Theo @prop:frob-log-case, nghiệm thứ hai chứa $J_n(x) \ln x$. Với $n = 0$ dạng của nó là $y_2 = J_0 \ln x + \sum_{k \ge 1} b_k x^k$, và @exr:frob-bessel-y0 tìm ra $b_2 = \frac14$ và $b_4 = -\frac{3}{128}$. Cách chọn thông dụng cộng thêm một bội của $J_0$ và một thừa số:
$$ Y_0(x) = \frac{2}{\pi} \Big[ \Big( \ln \frac{x}{2} + \gamma \Big) J_0(x) + \sum_{m \ge 1} \frac{(-1)^{m+1} H_m}{(m!)^2} \Big( \frac{x}{2} \Big)^{2m} \Big] , $$ {#eq:frob-y0}
trong đó $H_m = 1 + \frac12 + \cdots + \frac1m$ và $\gamma = 0.5772\ldots$ là hằng số Euler [@olver2026, 10.8.2]. Các hằng số này làm $Y_0(x)$ gần với $\sqrt{2/(\pi x)} \sin(x - \pi/4)$ khi $x$ lớn, một bản dịch chuyển của dạng của $J_0$ khi $x$ lớn trong @sec:frob-bessel-zeros.

Đạo hàm của một nghiệm cấp $0$ giải phương trình cấp $1$. Thật vậy, nếu $x y'' + y' + x y = 0$ thì lấy đạo hàm cho $x y''' + 2 y'' + x y' + y = 0$, và với $u = y'$ và $y = -u' - u/x$ lấy từ chính phương trình,
$$ x u'' + u' + \Big( x - \frac{1}{x} \Big) u = 0 , $$
đó là @eq:frob-bessel với $\nu = 1$ chia cho $x$. Với $y = J_0$ điều này lại cho $-J_1$. Hàm $Y_1 = -Y_0'$ là một nghiệm thứ hai cấp $1$. Nó hành xử như $-2/(\pi x)$ gần $0$, nên nó độc lập với $J_1$. Tổng quát, $Y_n$ được định nghĩa bởi một công thức giống @eq:frob-y0, và các $Y_n$ thỏa cùng các hệ thức truy hồi như các $J_n$ [@olver2026, 10.8]. Đó là các hàm Bessel loại hai. @fig:frob-bessel-y vẽ $Y_0$ và $Y_1$.

::: figure fig:frob-bessel-y {fig=n4-frob-bessel-y width=0.9}
Các hàm Bessel loại hai $Y_0$ (nét liền) và $Y_1$ (nét đứt) với $0 < x \le 20$. Gần $0$, $Y_0$ dần tới $-\infty$ như $\frac{2}{\pi} \ln x$ và $Y_1$ như $-\frac{2}{\pi x}$. Khi $x$ lớn hơn, chúng dao động như $J_0$ và $J_1$, lệch đi một phần tư chu kỳ.
:::

::: check chk:frob-bessel
1. Tìm ba số hạng đầu của $J_2$ từ @eq:frob-bessel-series và kiểm tra $J_0 + J_2 = \frac{2}{x} J_1$ tới cấp $x^2$.
2. Dùng @eq:frob-bessel-derivative để chứng tỏ $\int x J_0(x) \, dx = x J_1(x) + C$.
3. Tìm mọi không điểm dương của $J_{1/2}$ và của $J_{-1/2}$, và kiểm tra rằng chúng xen kẽ nhau.
:::
