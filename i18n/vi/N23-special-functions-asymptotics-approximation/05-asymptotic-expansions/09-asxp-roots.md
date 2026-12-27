---
title: "Nghiệm của phương trình"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/09-asxp-roots.md
source_hash: "75f2f41c"
translator: agent
reviewed_by: ""
---

## Một nghiệm ở gần một điểm đã biết

Các nghiệm của $x \tan x = 1$ nằm ở đâu? Ta viết phương trình thành $\tan x = \frac1x$. @fig:asxp-tangent cho thấy hai đồ thị. Với mỗi số nguyên $k \ge 0$, có một nghiệm $x_k$ trong $(k\pi, k\pi + \frac\pi2)$, vì trên khoảng này $x \tan x$ tăng từ 0 đến vô cùng. Với $k$ lớn, đồ thị của $\frac1x$ gần 0, nên $x_k$ gần $k\pi$. Gần đến mức nào?

::: figure fig:asxp-tangent {fig=n23-asxp-tangent width=0.85}
Đồ thị của $\tan x$ và $\frac1x$ với $0 < x < 11$. Các điểm là các nghiệm $x_0, x_1, x_2, x_3$ của $x \tan x = 1$. Chúng đến gần dần các không điểm $\pi, 2\pi, 3\pi$ của hàm tang (chấm rỗng).
:::

Phương pháp là phép lặp. Ta đưa phương trình về dạng $y = g(y)$ với một hàm $g$ chỉ thay đổi ít khi $y$ thay đổi. Sau đó ta bắt đầu với một giá trị thô của $y$ và thay giá trị này vào $g$. Mỗi bước làm sai số nhỏ đi theo một thừa số có cỡ $|g'|$. Trong một bài toán tiệm cận, thừa số này tiến tới 0, nên mỗi bước cũng cho một số hạng mới của khai triển.

::: proposition prop:asxp-tangent-roots (Các nghiệm của x tan x = 1) {lean="none: Mathlib không có khai triển của nghiệm phương trình"}
Với $k \ge 1$, gọi $x_k$ là nghiệm của $x \tan x = 1$ trong $(k\pi, k\pi + \frac\pi2)$. Khi đó
$$ x_k = k\pi + \frac{1}{k\pi} - \frac{4}{3 (k\pi)^3} + O(k^{-5}) \qquad (k \to \infty) . $$ {#eq:asxp-tangent-roots}
:::

::: proof
Đặt $p = k\pi$ và $x_k = p + y$ với $0 < y < \frac\pi2$. Vì $\tan(p + y) = \tan y$, phương trình nói rằng
$$ y = g(y) , \qquad g(y) = \arctan \frac{1}{p + y} . $$ {#eq:asxp-tangent-iteration}
Mọi $O$ dưới đây đều ứng với $p \to \infty$. Vì $\arctan u < u$ với $u > 0$, ta có $0 < y < \frac1p$. Vậy $u = \frac{1}{p + y}$ thỏa mãn $u = \frac1p + O(p^{-3})$, và với $\arctan u = u + O(u^3)$ ta được $y = \frac1p + O(p^{-3})$.

Ta lại thay kết quả này vào vế phải. Bây giờ
$$ u = \frac1p \cdot \frac{1}{1 + y/p} = \frac1p - \frac{y}{p^2} + O(p^{-5}) = \frac1p - \frac{1}{p^3} + O(p^{-5}) , $$
và $\arctan u = u - \frac{u^3}{3} + O(u^5)$ cho $y = \frac1p - \frac{1}{p^3} - \frac{1}{3p^3} + O(p^{-5})$.
:::

| $k$ | $k\pi + \frac{1}{k\pi}$ | Với ba số hạng | $x_k$ |
| --- | --- | --- | --- |
| $1$ | $3.4599025$ | $3.4169005$ | $3.4256185$ |
| $2$ | $6.4423403$ | $6.4369650$ | $6.4372982$ |
| $5$ | $15.7716252$ | $15.7712812$ | $15.7712849$ |

Một bước nữa cho số hạng tiếp theo $\frac{53}{15 (k\pi)^5}$. Để tìm một con số, ta hoàn toàn không cần khai triển. Ta có thể lặp chính @eq:asxp-tangent-iteration. Ở đây $|g'(y)| = \frac{1}{1 + (p + y)^2} < \frac{1}{10}$, nên mỗi bước cho thêm hơn một chữ số thập phân, ngay cả với $k = 1$. Gói chương trình Go `examples/N23/asymptotics` có vòng lặp này.

```go file=examples/N23/asymptotics/asymptotics.go region=fixed
func Fixed(g func(float64) float64, y, tol float64, max int) (float64, int) {
    for n := 1; n <= max; n++ {
        next := g(y)
        if math.Abs(next-y) <= tol {
            return next, n
        }
        y = next
    }
    return y, max
}

// TangentRoot returns the root of x tan x = 1 between kπ and kπ + π/2.
func TangentRoot(k int) (x float64, steps int) {
    p := float64(k) * math.Pi
    y, steps := Fixed(func(y float64) float64 { return math.Atan(1 / (p + y)) }, 0, 1e-14, 60)
    return p + y, steps
}

// Lambert returns the solution W of W e^W = y for y > e.
func Lambert(y float64) (w float64, steps int) {
    l := math.Log(y)
    return Fixed(func(w float64) float64 { return l - math.Log(w) }, l, 1e-14*l, 1000)
}
```

## Phương trình Lambert

Với $y > 0$, gọi $W(y) > 0$ là nghiệm của $W e^W = y$. Vế trái tăng từ 0 đến vô cùng, nên có đúng một nghiệm. Hàm $W$ được gọi là hàm $W$ của Lambert [@corless1996]. Hàm này xuất hiện mỗi khi một ẩn đứng cả trong số mũ lẫn ngoài số mũ. Với $y$ lớn, $W(y)$ lớn đến mức nào? Lôgarit của phương trình là $W + \ln W = \ln y$. Số $\ln W$ nhỏ hơn $W$ rất nhiều. Vì vậy ta lặp $W = \ln y - \ln W$.

::: proposition prop:asxp-lambert (Hàm Lambert với đối số lớn) {lean="none: Mathlib không có khai triển của hàm này"}
Gọi $W(y)$ là nghiệm của $W e^W = y$ với $y > e$. Khi $y \to \infty$
$$ W(y) = \ln y - \ln \ln y + \frac{\ln \ln y}{\ln y} + O \Big( \Big( \frac{\ln \ln y}{\ln y} \Big)^2 \Big) . $$ {#eq:asxp-lambert}
:::

::: proof
Đặt $L = \ln y > 1$ và $\ell = \ln L$. Vì $1 \cdot e^1 < y$, ta có $W > 1$. Vậy $\ln W > 0$ và $W = L - \ln W < L$. Do đó $0 < \ln W < \ell$. Đây là điểm xuất phát của phép lặp.

*Bước thứ nhất.* Ta có $\ln W = \ln (L - \ln W) = \ell + \ln \big( 1 - \frac{\ln W}{L} \big)$. Ở đây $0 < \frac{\ln W}{L} < \frac\ell L \to 0$, nên $\ln W = \ell + O(\frac\ell L)$.

*Bước thứ hai.* Ta thay kết quả này vào vế phải:
$$ \ln W = \ell + \ln \Big( 1 - \frac{\ell}{L} + O \Big( \frac{\ell}{L^2} \Big) \Big) = \ell - \frac\ell L + O \Big( \frac{\ell}{L^2} \Big) + O \Big( \frac{\ell^2}{L^2} \Big) . $$
Với $y \ge e^e$, ta có $\ell \ge 1$, nên cả hai sai số đều là $O(\ell^2 / L^2)$. Bây giờ $W = L - \ln W$ chính là @eq:asxp-lambert.
:::

::: example ex:asxp-lambert (Ba giá trị của W)
| $y$ | $\ln y - \ln \ln y$ | Với ba số hạng | $W(y)$ | $\frac{\ln \ln y}{\ln y}$ |
| --- | --- | --- | --- | --- |
| $10^3$ | $4.9751$ | $5.2549$ | $5.2496$ | $0.28$ |
| $10^6$ | $11.1897$ | $11.3798$ | $11.3834$ | $0.19$ |
| $10^{100}$ | $224.8193$ | $224.8429$ | $224.8431$ | $0.024$ |

Với $y = 1000$, phép lặp $W \mapsto \ln y - \ln W$ bắt đầu từ $\ln y$ cho các giá trị $6.9078$, $4.9751$, $5.3033$, $5.2394$, $5.2515$, $5.2492$, và giới hạn $5.2496$. Các giá trị lần lượt nằm ở hai phía của giới hạn, luân phiên nhau, vì đạo hàm $-\frac1W$ âm. Sai số giảm theo thừa số $\frac1W \approx 0.19$ trong mỗi bước.
:::

Các số hạng trong @eq:asxp-lambert có thang $L, \ell, \frac\ell L, \frac{\ell^2}{L^2}, \dots$ với $L = \ln y$ và $\ell = \ln \ln y$. Đây không phải là một thang các lũy thừa. Thêm các bước nữa cho thêm các số hạng, chẳng hạn $\frac{\ell^2 - 2\ell}{2L^2}$.

::: pitfall pit:asxp-loglog (Lôgarit của lôgarit thì chậm)
Thương $\frac{\ln \ln y}{\ln y}$ tiến tới 0, nhưng đừng chờ nó. Tại $y = 10^6$, thương này vẫn là $0.19$, và tại $y = 10^{100}$ nó là $0.024$. Nếu một số hạng sai số chứa $\ln \ln y$ thì một phép thử bằng máy tính có thể ủng hộ một giả thuyết sai. Để tính các con số, hãy dùng phép lặp, và chỉ dùng khai triển để thấy dáng điệu.
:::

::: check chk:asxp-roots
1. Dùng @eq:asxp-tangent-roots với hai số hạng để tìm $x_{10}$. Số hạng thứ ba lớn đến mức nào?
2. Phép lặp $x \mapsto \frac{1}{\tan x}$ cũng có các nghiệm $x_k$ là điểm bất động. Vì sao phép lặp này không dùng được với $k$ lớn?
3. Chỉ ra rằng $W(y) = \ln \frac{y}{W(y)}$, và tìm $W(e)$ và $W(2 e^2)$.
:::
