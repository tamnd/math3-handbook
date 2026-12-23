---
title: Định lý hàm ngược
source: content/N7-functional-analysis/05-baire-at-work/07-omap-inverse-function.md
source_hash: "c397cf6c"
translator: agent
reviewed_by: ""
---

Định lý hàm ngược của N3 đòi hỏi một đạo hàm $D f(a)$ khả nghịch, tức là một song ánh có nghịch đảo bị chặn. Phần ghi chú của N3 đã hứa rằng chỉ cần một song ánh là đủ. Trong các ví dụ, giải phương trình tuyến tính $D f(a) h = k$ thường dễ, còn chặn nghiệm thì khó.

::: corollary cor:omap-inverse-function (Định lý hàm ngược với đạo hàm song ánh)
Cho $X$ và $Y$ là các không gian Banach, cho $U \subseteq X$ mở, cho $f \colon U \to Y$ thuộc lớp $C^1$, và cho $a \in U$. Nếu $D f(a)$ là một song ánh từ $X$ lên $Y$, thì $f$ có một nghịch đảo địa phương lớp $C^1$ tại $a$ (@def:bder-local-inverse).
:::

::: proof
$D f(a)$ là một song ánh bị chặn giữa các không gian Banach, nên nghịch đảo của nó bị chặn theo @thm:omap-bounded-inverse. Vậy $D f(a)$ khả nghịch, và áp dụng được @thm:bder-inverse-function.
:::

::: lean cor:omap-inverse-function
:::

Tương tự, phương pháp Newton (@thm:bder-newton) hội tụ gần một không điểm $p$ của $f$ mà tại đó $D f(p)$ là một song ánh và $D f$ liên tục Lipschitz.

## Một phương trình Volterra phi tuyến

Cho $X = C[0, 1]$ với chuẩn max, và cho $(V f)(x) = \int_0^x f$, toán tử Volterra của @def:bop-volterra trên các hàm liên tục. Khi đó $\lVert V f \rVert_\infty \le \lVert f \rVert_\infty$. Ta giải
$$ u + V(u^2) = g , \qquad \text{tức là} \qquad u(x) + \int_0^x u(t)^2 \, dt = g(x) , $$ {#eq:omap-volterra-equation}
với một $g \in C[0, 1]$ cho trước. Đặt $F(u) = u + V(u^2)$. Khi đó $F(a + h) - F(a) = h + 2 V(a h) + V(h^2)$, và $\lVert V(h^2) \rVert_\infty \le \lVert h \rVert_\infty^2$. Vậy $F$ khả vi với
$$ D F(a) h = h + 2 V(a h) , $$
và $\lVert D F(a) - D F(b) \rVert \le 2 \lVert a - b \rVert_\infty$. Vậy $F$ thuộc lớp $C^1$, và $D F$ liên tục Lipschitz.

Để chứng minh $D F(a)$ là một song ánh, cho $k \in C[0, 1]$, và tìm $h$ với $h + 2 V(a h) = k$. Đặt $w = V(a h)$. Khi đó $h = k - 2 w$, và $w$ là nghiệm của phương trình vi phân tuyến tính $w' = a h = a (k - 2 w)$ với $w(0) = 0$. Với $A = V a$, nghiệm duy nhất của nó là
$$ w(x) = \int_0^x e^{-2 (A(x) - A(t))} \, a(t) \, k(t) \, dt . $$
Ngược lại, $w$ này thuộc lớp $C^1$ với $w(0) = 0$ và $w' = a (k - 2 w)$, nên $h = k - 2 w$ liên tục với $V(a h) = w$ và $h + 2 V(a h) = k$. Nếu $k = 0$, cùng phương trình đó cho $w = 0$ và $h = 0$. Vậy $D F(a)$ là một song ánh với mỗi $a \in C[0, 1]$. Ta không phải chặn nghịch đảo của nó. Theo @cor:omap-inverse-function, với mỗi $a$ và mỗi $g$ đủ gần $F(a)$, phương trình @eq:omap-volterra-equation có đúng một nghiệm $u$ gần $a$, và $u$ phụ thuộc vào $g$ theo kiểu $C^1$.

## Định lý mang tính địa phương

Hệ quả cho một nghịch đảo địa phương của $F$ tại mỗi điểm, vậy mà $F$ vẫn không phải là toàn ánh. Đặt $g(x) = -3 x$, và cho $u \in C[0, 1]$ là nghiệm của @eq:omap-volterra-equation. Khi đó $u = g - V(u^2)$ thuộc lớp $C^1$, với $u(0) = 0$ và $u' = -3 - u^2$. Hàm $v = \arctan(u / \sqrt3)$ có $v(0) = 0$ và
$$ v' = \frac{\sqrt3 \, u'}{3 + u^2} = -\sqrt3 , $$
nên $v(x) = -\sqrt3 \, x$ và $u(x) = -\sqrt3 \tan(\sqrt3 \, x)$. Nhưng $|v| < \frac{\pi}{2}$, và $\sqrt3 > \frac{\pi}{2}$, nên $v(1)$ không thể bằng $-\sqrt3$. Vậy không tồn tại nghiệm liên tục nào, và $g$ không thuộc ảnh của $F$. Nghiệm của phương trình vi phân tiến tới $-\infty$ tại $x = \pi / (2 \sqrt3) \approx 0.907$. Mỗi điểm của $C[0, 1]$ có một lân cận mà $F$ ánh xạ đơn ánh lên một tập mở, nhưng các tập mở này không phủ $C[0, 1]$. Với $g(x) = -c x$ và $c > 0$, cùng lập luận đó cho thấy nghiệm tồn tại đúng khi $\sqrt{c} < \frac{\pi}{2}$, tức là khi $c < \pi^2 / 4 \approx 2.47$. @fig:omap-blowup cho thấy các nghiệm với $c = 1, 2, 3$.

::: figure fig:omap-blowup {fig=n7-omap-blowup width=0.6}
Các nghiệm $u(x) = -\sqrt{c} \tan(\sqrt{c} \, x)$ của $u' = -c - u^2$ với $u(0) = 0$. Với $c = 1$ và $c = 2$, chúng liên tục trên $[0, 1]$ và là nghiệm của $u + V(u^2) = -c x$. Với $c = 3$, nghiệm tiến tới $-\infty$ trước đường nét đứt tại $x = \pi / (2 \sqrt3)$.
:::

Hệ quả không cho biết các lân cận lớn đến đâu. Gần $a = 0$, một lập luận trực tiếp cho một cỡ cụ thể. Tại đó $F(0) = 0$ và $D F(0) = I$, và phương trình là $u = \Phi(u)$ với $\Phi(u) = g - V(u^2)$. Cho $\lVert g \rVert_\infty < \frac14$, đặt $R = 2 \lVert g \rVert_\infty$, và gọi $\bar B$ là hình cầu đóng tâm $0$ bán kính $R$. Với $u, w \in \bar B$,
$$ \lVert \Phi(u) \rVert_\infty \le \lVert g \rVert_\infty + R^2 \le R , \qquad \lVert \Phi(u) - \Phi(w) \rVert_\infty \le \lVert u + w \rVert_\infty \lVert u - w \rVert_\infty \le 2 R \lVert u - w \rVert_\infty , $$
và $2 R < 1$. Hình cầu $\bar B$ đầy đủ, nên theo @thm:cmap-banach phương trình có đúng một nghiệm trong $\bar B$. Hàm $g(x) = -3 x$ ở trên có chuẩn $3$, nằm rất xa bên ngoài hình cầu này.

## Phương pháp Newton

Một bước Newton từ $u_k$ giải $D F(u_k)(u_{k+1} - u_k) = g - F(u_k)$. Cộng $u_k + 2 V(u_k^2)$ vào cả hai vế rồi chuyển số hạng $V(u_k^2)$ sang vế trái, ta được phương trình Volterra tuyến tính
$$ u_{k+1} + V(2 u_k u_{k+1} - u_k^2) = g . $$
Trên một lưới, công thức hình thang biến nó thành một lượt quét từ trái sang phải. Phương trình tại $x_i$ chỉ chứa các giá trị tại $x_0, \dots, x_i$. Vậy mỗi bước lưới giải một phương trình tuyến tính một ẩn, với hệ số $1 + \tau \, a(x_i)$, hệ số này khác $0$ khi $\tau \lVert a \rVert_\infty < 1$.

::: algorithm alg:omap-newton (Phương pháp Newton cho phương trình Volterra)
1. cho $g$, số bước lưới $m$ và số bước Newton
2. đặt $\tau = 1/m$, $x_i = i \tau$ và $u_0 = 0$
3. với mỗi bước Newton, đặt $a = u_k$, và tính $v = u_{k+1}$ tại các điểm lưới:
4. | đặt $v(x_0) = g(0)$
5. | với $i = 1, \dots, m$, thay $\int_0^{x_i} (2 a v - a^2)$ bằng tổng hình thang của nó, và giải phương trình tuyến tính để tìm $v(x_i)$
6. trả về các phần tử lặp $u_0, u_1, \ldots$
:::

```go file=examples/N7/baire/baire.go region=newton
tau := 1 / float64(m)
a := make([]float64, m+1) // u_0 = 0
iterates := [][]float64{a}
for k := 0; k < steps; k++ {
    u := make([]float64, m+1)
    u[0] = g(0)
    sum := 0.0 // the trapezoid sum of 2 a u - a^2 up to the last point
    for i := 1; i <= m; i++ {
        f0 := 2*a[i-1]*u[i-1] - a[i-1]*a[i-1]
        sum += tau / 2 * f0
        // u_i + sum + (tau/2)(2 a_i u_i - a_i^2) = g(x_i)
        u[i] = (g(float64(i)*tau) - sum + tau/2*a[i]*a[i]) / (1 + tau*a[i])
        sum += tau / 2 * (2*a[i]*u[i] - a[i]*a[i])
    }
    iterates = append(iterates, u)
    a = u
}
return iterates
```

Với $g(x) = x/2$, phương trình nói rằng $u(0) = 0$ và $u' = \frac12 - u^2$. Nghiệm của nó là $u(x) = \tanh(x/\sqrt2)/\sqrt2$. Bước đầu tiên cho $u_1 = g$. Với $m = 16000$, các sai số $\lVert u_k - u \rVert_\infty$ với $k = 0, 1, 2, 3$ là $0.4305$, $0.0695$, $6.66 \cdot 10^{-4}$ và $3.07 \cdot 10^{-8}$. Số chữ số đúng tăng gần gấp đôi sau mỗi bước, như @thm:bder-newton dự đoán, cho tới khi sai số của lưới lấn át. @fig:omap-newton cho thấy các phần tử lặp và các sai số.

::: figure fig:omap-newton {fig=n7-omap-newton width=0.95}
Phương pháp Newton cho $u + V(u^2) = x/2$. Bên trái: phần tử lặp đầu tiên $u_1 = x/2$ và nghiệm $u(x) = \tanh(x/\sqrt2)/\sqrt2$. Bên phải: các sai số $\lVert u_k - u \rVert_\infty$ trên thang lôgarit giảm theo bậc hai.
:::

::: check chk:omap-inverse-function
1. Tìm $D G(a)$ với $G(u) = u + V(u^3)$ trên $C[0, 1]$.
2. Với hằng số $a = c$, giải $h + 2 c V h = k$ để tìm $h$ bằng công thức của $w$.
3. Chứng minh của @cor:omap-inverse-function dùng tính đầy đủ của $Y$ ở đâu?
:::
