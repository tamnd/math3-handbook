---
title: Phương pháp Newton
source: content/N1-calculus/13-numerical/04-num-newton.md
source_hash: "a87909df"
translator: agent
reviewed_by: ""
---

Phương pháp Newton dùng đạo hàm. Gần một điểm $x_n$, đồ thị của một hàm khả vi $f$ gần với tiếp tuyến của nó (@def:tangent-line)
$$ y = f(x_n) + f'(x_n)(x - x_n) , $$
và tiếp tuyến cắt trục hoành tại một điểm khi $f'(x_n) \ne 0$. Điểm đó là xấp xỉ tiếp theo, như @fig:num-newton-tangents minh họa.

::: definition def:newton-iteration (Phương pháp Newton)
Cho $f$ khả vi trên một khoảng. **Phương pháp Newton** cho $f(x) = 0$ xuất phát từ một điểm $x_0$ và đặt
$$ x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} , \qquad n = 0, 1, 2, \ldots $$ {#eq:num-newton}
chừng nào $f'(x_n) \ne 0$. Đó là phép lặp điểm bất động của $N(x) = x - f(x)/f'(x)$.
:::

::: lean def:newton-iteration
:::

::: figure fig:num-newton-tangents {fig=n1-newton-tangents width=1.0}
Phương pháp Newton cho $f(x) = x^3 - x - 1$ xuất phát từ $x_0 = 2$. Trong mỗi ô, tiếp tuyến tại $(x_n, f(x_n))$ cắt trục hoành tại $x_{n+1}$: $x_1 = 1.5455$, $x_2 = 1.3596$, $x_3 = 1.3258$. Mỗi ô phóng to một phần của ô trước nó.
:::

Xuất phát từ $x_0 = 1.5$, chương trình của mục này in ra $n$, $x_n$ và $\lvert x_n - p \rvert$:

```text
0  1.5000000000000000  1.8e-01
1  1.3478260869565217  2.3e-02
2  1.3252003989509069  4.8e-04
3  1.3247181739990537  2.2e-07
4  1.3247179572447898  4.4e-14
5  1.3247179572447461  0.0e+00
```

Số chữ số đúng xấp xỉ tăng gấp đôi ở mỗi bước, đó là hội tụ bậc hai (@def:order-of-convergence). Phương pháp chia đôi cần 52 bước để đạt kết quả của bước 5.

::: example ex:num-heron-newton (Phép lặp Heron là phương pháp Newton)
Với $f(x) = x^2 - c$, $c > 0$, @eq:num-newton là
$$ x_{n+1} = x_n - \frac{x_n^2 - c}{2 x_n} = \frac12 \Bigl( x_n + \frac{c}{x_n} \Bigr) , $$
đó chính là phép lặp Heron @alg:cpl-heron của Chương 3.
:::

Định lý Taylor giải thích sự nhân đôi: tại $p$, tiếp tuyến tại $x_n$ lệch khỏi đồ thị một lượng cỡ $(x_n - p)^2$.

::: theorem thm:newton-quadratic (Phương pháp Newton hội tụ bậc hai)
Cho $f$ khả vi hai lần trên $I = [p - r, p + r]$ với $f(p) = 0$, và cho $m > 0$ và $M_2$ là các hằng số với
$$ \lvert f'(x) \rvert \ge m \quad\text{và}\quad \lvert f''(x) \rvert \le M_2 \qquad \text{với mọi } x \in I . $$
Đặt $K = M_2/(2m)$. Nếu $x_0 \in I$ và $K \lvert x_0 - p \rvert < 1$, thì mọi bước lặp Newton nằm trong $I$, chúng hội tụ về $p$, và các sai số $e_n = x_n - p$ của chúng thỏa mãn
$$ \lvert e_{n+1} \rvert \le K e_n^2 \qquad\text{và}\qquad K \lvert e_n \rvert \le (K \lvert e_0 \rvert)^{2^n} . $$ {#eq:num-newton-quadratic}
:::

::: proof
Giả sử $x_n \in I$ và $K \lvert e_n \rvert < 1$. Định lý Taylor với phần dư Lagrange (@thm:taylor-lagrange), cấp 1 tại $x_n$, cho một điểm $\xi$ nằm giữa $x_n$ và $p$ với
$$ 0 = f(p) = f(x_n) + f'(x_n)(p - x_n) + \frac{f''(\xi)}{2} (p - x_n)^2 . $$
Chia cho $f'(x_n)$, số này khác 0, và dùng @eq:num-newton:
$$ x_{n+1} - p = x_n - \frac{f(x_n)}{f'(x_n)} - p = \frac{f''(\xi)}{2 f'(x_n)} (x_n - p)^2 . $$ {#eq:num-newton-error}
Vì $\xi$ và $x_n$ nằm trong $I$, ta được $\lvert e_{n+1} \rvert \le K e_n^2$. Khi đó $\lvert e_{n+1} \rvert \le (K \lvert e_n \rvert) \lvert e_n \rvert < \lvert e_n \rvert \le r$, nên $x_{n+1} \in I$, và $K \lvert e_{n+1} \rvert \le (K \lvert e_n \rvert)^2 < 1$. Bằng quy nạp, mọi bước lặp nằm trong $I$, và $K \lvert e_n \rvert \le (K \lvert e_0 \rvert)^{2^n}$. Vì $K \lvert e_0 \rvert < 1$, vế phải dần tới 0, nên $x_n \to p$.
:::

::: lean thm:newton-quadratic
:::

Với $f(x) = x^3 - x - 1$, lấy $r = 0.12$, để $I \subseteq [1.2, 1.45]$. Trên khoảng này, $f'(x) = 3x^2 - 1 \ge 3.32 = m$ và $f''(x) = 6x \le 8.7 = M_2$, nên $K = 8.7/6.64 \approx 1.31$. Xuất phát từ $x_0 = 1.4$, ta có $\lvert e_0 \rvert = 0.0753$ và $K \lvert e_0 \rvert = 0.0986 < 1$. Định lý bảo đảm $\lvert e_2 \rvert \le 7.2 \cdot 10^{-5}$ và $\lvert e_3 \rvert \le 6.8 \cdot 10^{-9}$; các sai số tính được là $2.1 \cdot 10^{-5}$ và $4.2 \cdot 10^{-10}$. Theo @eq:num-newton-error, $e_{n+1}/e_n^2 \to f''(p)/(2 f'(p)) \approx 0.932$.

Định lý này mang tính địa phương: nó không nói cách tìm một điểm xuất phát đủ gần $p$. Với một hàm lồi tăng, mọi điểm xuất phát ở bên phải nghiệm đều dùng được.

::: proposition prop:num-newton-convex (Phương pháp Newton cho một hàm lồi tăng)
Cho $f$ khả vi hai lần trên $[a, b]$ với $f' > 0$ và $f'' \ge 0$ ở đó, và cho $p \in [a, b]$ với $f(p) = 0$. Khi đó với mọi $x_0 \in [p, b]$, các bước lặp Newton giảm và hội tụ về $p$.
:::

::: proof
Cho $x_n \in [p, b]$. Khi đó $f(x_n) \ge f(p) = 0$ và $f'(x_n) > 0$, nên $x_{n+1} \le x_n$. Theo @thm:taylor-lagrange, có một điểm $\xi$ nằm giữa $p$ và $x_n$ với $0 = f(p) = f(x_n) + f'(x_n)(p - x_n) + f''(\xi)(p - x_n)^2/2 \ge f(x_n) + f'(x_n)(p - x_n)$. Chia cho $f'(x_n)$ để được $p - x_n + f(x_n)/f'(x_n) \le 0$, tức là $x_{n+1} \ge p$. Vậy các bước lặp giảm và ở lại trong $[p, b]$. Theo @thm:monotone-convergence, chúng có một giới hạn $q \in [p, b]$. Vì $f$ và $f'$ liên tục, @cor:cont-sequential áp dụng cho $x_{n+1} = x_n - f(x_n)/f'(x_n)$ cho $q = q - f(q)/f'(q)$, tức là $f(q) = 0$. Vì $f$ tăng ngặt, $q = p$.
:::

::: lean prop:num-newton-convex
:::

Với $x^3 - x - 1$ trên $[1, 2]$, ta có $f'(x) \ge 2$ và $f''(x) = 6x > 0$, nên mọi điểm xuất phát trong $[p, 2]$ đều dùng được. Mệnh đề sau cho quy tắc dừng của chương trình.

::: proposition prop:num-newton-stop (Bước cuối chặn sai số)
Dưới các giả thiết của @thm:newton-quadratic, nếu $K \lvert e_n \rvert \le \tfrac12$ thì
$$ \lvert x_n - p \rvert \le 2 \lvert x_{n+1} - x_n \rvert \qquad\text{và}\qquad \lvert x_{n+1} - p \rvert \le 4 K \lvert x_{n+1} - x_n \rvert^2 . $$
:::

::: proof
Theo bất đẳng thức tam giác và @eq:num-newton-quadratic, $\lvert e_n \rvert \le \lvert x_{n+1} - x_n \rvert + \lvert e_{n+1} \rvert \le \lvert x_{n+1} - x_n \rvert + (K \lvert e_n \rvert) \lvert e_n \rvert \le \lvert x_{n+1} - x_n \rvert + \lvert e_n \rvert/2$. Điều này cho cận thứ nhất. Cận thứ hai suy ra từ $\lvert e_{n+1} \rvert \le K e_n^2$.
:::

::: lean prop:num-newton-stop
:::

::: algorithm alg:newton (Phương pháp Newton)
1. cho $f$ và $f'$, một điểm xuất phát $x$, một dung sai $\tau > 0$ và một giới hạn số bước $N$
2. với $n = 1, 2, \ldots, N$
3. | nếu $f'(x) = 0$ thì báo tiếp tuyến nằm ngang và dừng
4. | đặt $y = x - f(x)/f'(x)$ và $s = \lvert y - x \rvert$
5. | đặt $x = y$
6. | nếu $s \le \tau$ thì trả về $x$
7. báo rằng đã đạt tới giới hạn $N$
:::

::: lean alg:newton
:::

Phiên bản Go cũng dừng khi một bước cho một giá trị không phải là một số hữu hạn.

```go file=examples/N1/newton/newton.go region=newton
x = x0
for n = 1; n <= maxSteps; n++ {
    d := df(x)
    if d == 0 {
        return x, n, ErrFlat
    }
    next := x - f(x)/d
    if math.IsNaN(next) || math.IsInf(next, 0) {
        return x, n, ErrNoConvergence
    }
    step := math.Abs(next - x)
    x = next
    if step <= tol {
        return x, n, nil
    }
}
```

Ở xa nghiệm, phương pháp Newton có thể thất bại, như @fig:num-newton-failures cho thấy. Trong (a), phép lặp lặp lại 0 và 1 mãi mãi, xa nghiệm $-1.769$. Trong (c), căn bậc ba cho $N(x) = -2x$, nên mỗi bước nhân đôi khoảng cách tới nghiệm 0, nơi $f'$ không xác định.

::: figure fig:num-newton-failures {fig=n1-newton-failures width=0.9}
Ba trường hợp thất bại của phương pháp Newton. (a) Một chu trình: với $x^3 - 2x + 2$, các bước đi từ 0 tới 1 rồi trở lại 0. (b) Một tiếp tuyến gần nằm ngang: với $x^3 - x - 1$, bước từ $0.5$ rơi xuống $-5$. (c) Một dãy chạy ra xa: với căn bậc ba, các bước lặp $1, -2, 4$ rời xa nghiệm 0.
:::

Một nghiệm bội làm phương pháp chậm lại. Với $f(x) = (x - 1)^2$, ta có $f'(1) = 0$, và $N(x) = x - (x - 1)/2 = (x + 1)/2$. Xuất phát từ $x_0 = 2$, các bước lặp là $2, 1.5, 1.25, 1.125$: sai số giảm một nửa ở mỗi bước, đó là hội tụ tuyến tính với tỉ số $\tfrac12$, không tốt hơn phương pháp chia đôi.

::: pitfall pit:num-newton-local (Phương pháp Newton mang tính địa phương)
@thm:newton-quadratic chỉ bảo đảm hội tụ bậc hai khi xuất phát gần một nghiệm đơn. Từ một điểm xuất phát tùy ý, phép lặp có thể đi vòng, nhảy ra rất xa hoặc tìm thấy một nghiệm khác. Một cách an toàn là dùng phương pháp chia đôi cho tới khi các giả thiết thỏa mãn, rồi dùng phương pháp Newton cho các chữ số cuối.
:::

::: check chk:num-newton
1. Viết phương pháp Newton cho $f(x) = x^2 - 5$ và tính $x_1$ và $x_2$ dưới dạng phân số, xuất phát từ $x_0 = 2$.
2. Một phép lặp Newton có $K = 2$ và $\lvert e_0 \rvert = 0.1$. Hãy chặn $\lvert e_3 \rvert$.
3. Phương pháp Newton làm gì với $f(x) = x^2 + 1$ khi xuất phát từ $x_0 = 1$?
:::
