---
title: Phép lặp điểm bất động
source: content/C1-numerical-analysis/02-nonlinear-equations/02-nle-fixed-point.md
source_hash: "dc3410ad"
translator: agent
reviewed_by: ""
---

Phương trình $x = \cos x$ có một nghiệm $p = 0.7390851332151607$. Phép lặp $x_{n + 1} = \cos x_n$ từ $x_0 = 1$ cần 87 bước để đến $p$ trong độ chính xác kép. Phép lặp của $N(x) = x - (x - \cos x)/(1 + \sin x)$ cách $p$ không quá $3 \cdot 10^{-5}$ sau ba bước. Mục này giải thích sự khác biệt đó bằng các đạo hàm của ánh xạ tại $p$, và tăng tốc phép lặp chậm.

## Bậc của một phép lặp điểm bất động

Cho $g$ ánh xạ một khoảng vào chính nó. Theo @thm:contraction-fixed-point, một [[contraction|ánh xạ co]] có một [[fixed-point|điểm bất động]] $p = g(p)$, và $x_{n + 1} = g(x_n)$ hội tụ đến điểm đó. Theo @cor:num-local-fixed-point, sự hội tụ là tuyến tính với $e_{n + 1}/e_n \to g'(p)$ khi $0 < \lvert g'(p) \rvert < 1$. Với $g = \cos$, tốc độ là $-\sin p = -0.6736$, nên các sai số đổi dấu ở mỗi bước, như mạng nhện bên trái của @fig:nle-cobweb-orders cho thấy. Định nghĩa sau đặt tên cho các tốc độ nằm giữa tuyến tính và bậc hai.

::: figure fig:nle-cobweb-orders {fig=c1-nle-cobweb-orders width=0.9}
Các mạng nhện cho $x = \cos x$. Bên trái: $g = \cos$ từ $x_0 = 1$, với $g'(p) = -0.6736$; mạng nhện xoắn vào trong. Bên phải: ánh xạ Newton $N$ từ $x_0 = 0$, ánh xạ này phẳng tại $p$, nên điểm thứ ba cách $p$ không quá $2.8 \cdot 10^{-5}$.
:::

::: definition def:nle-superlinear (Hội tụ siêu tuyến tính)
Cho $x_n \to p$ với $e_n = x_n - p \ne 0$. Dãy có **hội tụ siêu tuyến tính** nếu $e_{n + 1}/e_n \to 0$. Nếu $q \ge 1$ và
$$ \lim_{n \to \infty} \frac{\lvert e_{n + 1} \rvert}{\lvert e_n \rvert^q} = \lambda \quad \text{với} \quad 0 < \lambda < \infty , $$ {#eq:nle-aec}
thì $\lambda$ là **hằng số sai số tiệm cận** của bậc $q$; với $q = 1$, ta đòi hỏi $\lambda < 1$.
:::

::: lean def:nle-superlinear
:::

Một bậc $q > 1$ theo nghĩa này cho hội tụ siêu tuyến tính. Hằng số $\lambda$ quyết định số chữ số thu được khi $n$ lớn, còn cận $C$ của @def:order-of-convergence đúng với mọi $n \ge N$. Một phản ví dụ: $e_n = 1/n!$ hội tụ siêu tuyến tính, nhưng $\lvert e_{n + 1} \rvert / \lvert e_n \rvert^q \to \infty$ với mọi $q > 1$, nên không có bậc nào trên 1 có hằng số hữu hạn.

::: theorem thm:nle-fixed-point-order (Bậc của một phép lặp điểm bất động) {lean="none: chứng minh cần định lý Taylor với phần dư ở mỗi bước và một giới hạn của các tỉ số sai số, và nó dài"}
Cho $q \ge 2$, cho $g$ khả vi liên tục $q$ lần gần một điểm bất động $p$, và cho
$$ g'(p) = \dots = g^{(q - 1)}(p) = 0 \ne g^{(q)}(p) . $$
Khi đó với $x_0$ gần $p$, phép lặp hội tụ đến $p$, và nếu $e_n \ne 0$ với mọi $n$ thì
$$ \frac{e_{n + 1}}{e_n^q} \to \frac{g^{(q)}(p)}{q!} . $$ {#eq:nle-fp-order}
:::

::: proof
Vì $g'(p) = 0$, @cor:num-local-fixed-point cho một khoảng quanh $p$ mà từ đó phép lặp hội tụ. Định lý Taylor với phần dư dạng Lagrange cho một $\xi_n$ nằm giữa $x_n$ và $p$ với
$$ e_{n + 1} = g(x_n) - g(p) = \frac{g^{(q)}(\xi_n)}{q!} e_n^q , $$
vì các số hạng bậc 1 đến $q - 1$ bằng không. Khi $\xi_n \to p$ và $g^{(q)}$ liên tục, thương tiến đến @eq:nle-fp-order.
:::

Với ánh xạ Newton $N(x) = x - f(x)/f'(x)$, quy tắc đạo hàm của thương cho $N'(x) = f(x) f''(x)/f'(x)^2$, nên $N'(p) = 0$ tại một nghiệm đơn: bậc ít nhất là 2. Hàm Go `FixedPoint` chạy $x = \cos x$, và dòng đầu tiên của kết quả in ra dưới đây cho số bước, sai số cuối cùng và tốc độ $e_{n + 1}/e_n$.

## Quá trình Aitken

Nếu $e_{n + 1} = C e_n$ một cách chính xác thì $x_n = p + c C^n$, và ba số hạng xác định $p$. Với $\Delta x_n = x_{n + 1} - x_n$ và $\Delta^2 x_n = x_{n + 2} - 2 x_{n + 1} + x_n$, **quá trình Δ² của Aitken** thay $x_n$ bằng
$$ \hat{x}_n = x_n - \frac{(\Delta x_n)^2}{\Delta^2 x_n} . $$ {#eq:nle-aitken}
Với $x_n = p + c C^n$, ta có $\Delta x_n = c C^n (C - 1)$ và $\Delta^2 x_n = c C^n (C - 1)^2$, nên $\hat{x}_n = p$.

::: proposition prop:nle-aitken (Quá trình Aitken làm tăng tốc)
Cho $e_{n + 1} = (C + \delta_n) e_n$ với $\lvert C \rvert < 1$, $\delta_n \to 0$ và $e_n \ne 0$. Khi đó $\hat{x}_n$ được xác định với $n$ lớn, và $(\hat{x}_n - p)/e_n \to 0$.
:::

::: proof
Ta có $\Delta x_n = (C - 1 + \delta_n) e_n$ và
$$ \Delta^2 x_n = e_n \bigl( (C + \delta_{n + 1})(C + \delta_n) - 2 (C + \delta_n) + 1 \bigr) = e_n \bigl( (C - 1)^2 + \varepsilon_n \bigr) $$
với $\varepsilon_n \to 0$. Vì $C \ne 1$, $\Delta^2 x_n \ne 0$ với $n$ lớn, và
$$ \frac{\hat{x}_n - p}{e_n} = 1 - \frac{(C - 1 + \delta_n)^2}{(C - 1)^2 + \varepsilon_n} \to 1 - 1 = 0 . $$
:::

::: lean prop:nle-aitken
:::

Trong Go, với `d1` và `d2` cho $\Delta x_n$ và $\Delta^2 x_n$:

```go file=examples/C1/roots/fixed.go region=aitken
d1 := x[n+1] - x[n]
d2 := x[n+2] - 2*x[n+1] + x[n]
if d2 == 0 {
    return y
}
y = append(y, x[n]-d1*d1/d2)
```

## Phương pháp Steffensen

Quá trình Aitken nhìn vào một dãy đã tính xong. **Phương pháp Steffensen** bắt đầu lại phép lặp từ mỗi giá trị Aitken: từ $x_n$, nó tính $y = g(x_n)$ và $z = g(y)$, và lấy
$$ x_{n + 1} = S(x_n) , \qquad S(x) = x - \frac{(g(x) - x)^2}{g(g(x)) - 2 g(x) + x} . $$ {#eq:nle-steffensen}

```go file=examples/C1/roots/fixed.go region=steffensen
x := xs[n]
y := g(x)
z := g(y)
d := z - 2*y + x
if d == 0 {
    return xs
}
xn := x - (y-x)*(y-x)/d
```

::: theorem thm:nle-steffensen (Phương pháp Steffensen có bậc 2) {lean="none: chứng minh cần định lý Taylor với phần dư cho g tại hai điểm và một giới hạn khi x dần tới p, và nó dài"}
Cho $g$ khả vi liên tục hai lần gần một điểm bất động $p$ với $\lambda = g'(p) \ne 1$. Khi đó với $x$ gần $p$, $x \ne p$, mẫu số của @eq:nle-steffensen khác 0, và
$$ \frac{S(x) - p}{(x - p)^2} \to \frac{\lambda \, g''(p)}{2 (\lambda - 1)} \qquad (x \to p) . $$
:::

::: proof
Đặt $h = x - p$, $a = g(x) - p$ và $b = g(g(x)) - p$. Một phép tính ngắn cho
$$ S(x) - p = \frac{h b - a^2}{b - 2a + h} . $$
Với $c = g''(p)/2$, định lý Taylor cho $a = \lambda h + c h^2 + o(h^2)$ và $b = \lambda a + c a^2 + o(a^2) = \lambda^2 h + c (\lambda + \lambda^2) h^2 + o(h^2)$. Vậy $h b - a^2 = c \lambda (\lambda - 1) h^3 + o(h^3)$ và $b - 2a + h = (\lambda - 1)^2 h + o(h)$, đại lượng này khác 0 với $h \ne 0$ nhỏ. Chia hai biểu thức cho nhau.
:::

Định lý chỉ cần $g'(p) \ne 1$, nên phương pháp Steffensen cũng hội tụ gần một điểm bất động đẩy, với $\lvert g'(p) \rvert > 1$. Mỗi bước tốn hai giá trị của $g$ và không cần đạo hàm. Với $g = \cos$, hằng số là $-0.1487$, và các sai số sau 2, 4 và 6 lần tính giá trị là $-1.1 \cdot 10^{-2}$, $-1.8 \cdot 10^{-5}$ và $-4.9 \cdot 10^{-11}$. Ví dụ Go in ra các sai số của $x_n$ và $\hat{x}_n$, rồi các sai số của phương pháp Steffensen:

```text
87 steps, error -3.3e-16, rate -0.6736, -sin p = -0.6736
n =  0: x_n  2.61e-01  Aitken -1.11e-02
n =  5: x_n -3.77e-02  Aitken -2.09e-04
n = 10: x_n  5.15e-03  Aitken -3.96e-06
n = 20: x_n  9.93e-05  Aitken -1.47e-09
 2.6e-01 -1.1e-02 -1.8e-05 -4.9e-11 0.0e+00
```

@fig:nle-aitken vẽ ba dãy theo số giá trị của $g$.

::: figure fig:nle-aitken {fig=c1-nle-aitken width=0.85}
Các sai số với $x = \cos x$ theo số giá trị của $\cos$: phép lặp điểm bất động (nét liền), các giá trị Aitken (nét đứt) và phương pháp Steffensen (nét chấm). Tại $n = 20$, sai số Aitken bằng $1.5 \cdot 10^{-5}$ lần sai số của $x_{20}$. Phương pháp Steffensen đến $p$ sau 8 giá trị.
:::

::: pitfall pit:nle-aitken-noise
Đừng áp dụng @eq:nle-aitken cho các số hạng của một dãy đã hội tụ. Khi đó $\Delta^2 x_n$ là hiệu của các sai số làm tròn, và $\hat{x}_n$ có thể ở xa $p$; mã Go trả về khi $\Delta^2 x_n = 0$.
:::

::: check chk:nle-fixed-point
1. Phương trình $x^2 = 2$ có dạng điểm bất động $x = 2/x$. Tìm $g'(\sqrt{2})$, và mô tả phép lặp từ $x_0 = 1$.
2. Áp dụng @eq:nle-aitken cho $1, 1/2, 1/4$.
3. Vì sao phương pháp Steffensen không cần đạo hàm, trong khi bậc của nó bằng bậc của phương pháp Newton?
:::
