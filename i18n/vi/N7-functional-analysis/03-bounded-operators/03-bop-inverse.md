---
title: Nghịch đảo và chuỗi Neumann
source: content/N7-functional-analysis/03-bounded-operators/03-bop-inverse.md
source_hash: "6e26033a"
translator: agent
reviewed_by: ""
---

Một toán tử $T \in B(X, Y)$ là một **toán tử khả nghịch** nếu có một $R \in B(Y, X)$ với $R T = I$ trên $X$ và $T R = I$ trên $Y$. Khi đó $R$ là duy nhất, và ta viết $R = T^{-1}$. Lúc này phương trình $T x = y$ có đúng một nghiệm $x = T^{-1} y$ với mỗi $y$, và $\lVert x \rVert \le \lVert T^{-1} \rVert \, \lVert y \rVert$. Vậy một thay đổi nhỏ của $y$ chỉ gây ra một thay đổi nhỏ của $x$.

Với ma trận vuông, một ánh xạ tuyến tính là đơn ánh thì cũng là toàn ánh. Với toán tử, điều này sai theo cả hai chiều.

- Toán tử dịch phải $S$ là đơn ánh, nhưng $e_1$ không thuộc ảnh của nó. Toán tử dịch trái $S^*$ là toàn ánh, nhưng $S^* e_1 = 0$.
- Toán tử $M$ là đơn ánh, vì $x f(x) = 0$ hầu khắp nơi kéo theo $f = 0$ hầu khắp nơi. Nhưng $1$ không thuộc ảnh của nó, vì $1/x$ không thuộc $L^2[0, 1]$.
- $M_g$ khả nghịch đúng khi $|g| \ge c$ hầu khắp nơi với một $c > 0$ nào đó, và khi đó $M_g^{-1} = M_{1/g}$ (@exr:bop-mult-range).

Một song ánh tuyến tính giữa các không gian Banach luôn có nghịch đảo bị chặn. Đây là định lý nghịch đảo bị chặn của Chương 5. Ở đây ta xây dựng các nghịch đảo bằng tay.

## Chuỗi Neumann

N3 đã chứng minh rằng $I - T$ khả nghịch trên một không gian Banach $X$ khi $\sum_k \lVert T^k \rVert < \infty$, với nghịch đảo $\sum_k T^k$. Nếu $\lVert T \rVert < 1$, thì $\lVert (I - T)^{-1} \rVert \le 1/(1 - \lVert T \rVert)$ (@prop:cmap-neumann). Hệ quả là một toán tử gần một toán tử khả nghịch thì cũng khả nghịch (@cor:cmap-invertible-open). Vậy các toán tử khả nghịch tạo thành một tập mở trong $B(X)$.

Với $V$, điều kiện $\lVert T \rVert < 1$ chỉ cho nghịch đảo của $I - \lambda V$ khi $|\lambda| < \pi/2$. Các lũy thừa của $V$ cho kết quả tốt hơn nhiều. N3 đã chỉ ra rằng $\lVert V^n \rVert \le 1/n!$ trên $C[0, 1]$ (@exr:nsp-volterra, @thm:cmap-volterra). Điều tương tự đúng trên $L^2[0, 1]$.

::: proposition prop:bop-volterra-powers (Các lũy thừa của $V$)
Với $n \ge 1$, $V^n$ là toán tử tích phân với nhân
$$ k_n(x, y) = \frac{(x - y)^{n-1}}{(n - 1)!} \ \text{ với } y < x , \qquad k_n(x, y) = 0 \ \text{ với } y \ge x . $$
Chuẩn của nó thỏa mãn $\lVert V^n \rVert \le 1/\big( (n - 1)! \sqrt{2n (2n - 1)} \big) \le 1/n!$.
:::

::: proof
Trường hợp $n = 1$ là định nghĩa của $V$. Giả sử công thức đúng với $n$. Khi đó
$$ V^{n+1} f(x) = \int_0^x \int_0^t \frac{(t - y)^{n-1}}{(n - 1)!} f(y) \, dy \, dt = \int_0^x f(y) \int_y^x \frac{(t - y)^{n-1}}{(n - 1)!} \, dt \, dy = \int_0^x \frac{(x - y)^n}{n!} f(y) \, dy . $$
Định lý Fubini cho phép đổi thứ tự tích phân, vì nhân bị chặn và $f$ khả tích trên $[0, 1]$. Về chuẩn, @prop:bop-kernel-bound cho
$$ \lVert V^n \rVert^2 \le \int_0^1 \!\! \int_0^x \frac{(x - y)^{2n-2}}{\big( (n - 1)! \big)^2} \, dy \, dx = \int_0^1 \frac{x^{2n-1}}{(2n - 1) \big( (n - 1)! \big)^2} \, dx = \frac{1}{2n (2n - 1) \big( (n - 1)! \big)^2} . $$
Vì $n^2 \le 2n (2n - 1)$ với $n \ge 1$, đại lượng này không quá $1/n!^2$.
:::

::: lean prop:bop-volterra-powers
:::

Vậy $\lVert V^n \rVert^{1/n} \le (1/n!)^{1/n} \to 0$, dù $\lVert V \rVert = 2/\pi$. Chương 8 gọi giới hạn của $\lVert T^n \rVert^{1/n}$ là bán kính phổ của $T$, và chỉ ra rằng phổ của $V$ là $\{0\}$. @fig:bop-volterra-powers vẽ các hàm $V^n 1 = x^n/n!$.

::: figure fig:bop-volterra-powers {fig=n7-bop-volterra-powers width=0.7}
Các hàm $V^n 1 = x^n/n!$ trên $[0, 1]$ với $n = 0, 1, \dots, 5$. Tại $x = 1$ giá trị của chúng là $1/n!$, và chúng giảm nhanh hơn mọi cấp số nhân.
:::

::: theorem thm:bop-volterra-inverse (Nghịch đảo của $I - \lambda V$)
Với mỗi số thực $\lambda$, toán tử $I - \lambda V$ khả nghịch trong $B(L^2[0, 1])$, với $\lVert (I - \lambda V)^{-1} \rVert \le e^{|\lambda|}$. Nghịch đảo của nó là $I + R_\lambda$, trong đó $R_\lambda$ là toán tử tích phân với nhân
$$ r_\lambda(x, y) = \lambda \, e^{\lambda (x - y)} \ \text{ với } y < x , \qquad r_\lambda(x, y) = 0 \ \text{ với } y \ge x . $$
:::

::: proof
Theo @prop:bop-volterra-powers, $\sum_n \lVert \lambda^n V^n \rVert \le \sum_n |\lambda|^n/n! = e^{|\lambda|}$. Vậy @prop:cmap-neumann cho $I - \lambda V$ khả nghịch, với nghịch đảo $\sum_{n \ge 0} \lambda^n V^n$ có chuẩn không quá $e^{|\lambda|}$. Tổng riêng $\sum_{n = 1}^N \lambda^n V^n$ là toán tử tích phân với nhân
$$ \rho_N(x, y) = \sum_{n = 1}^N \lambda^n \frac{(x - y)^{n-1}}{(n - 1)!} \qquad (y < x) , $$
và $\rho_N = 0$ với $y \ge x$. Các nhân này hội tụ đều về $r_\lambda$ trên hình vuông, nên cũng hội tụ trong $L^2([0, 1]^2)$. Áp dụng @prop:bop-kernel-bound cho $\rho_N - r_\lambda$, các tổng riêng hội tụ trong $B(L^2[0, 1])$ về $R_\lambda$. Vậy $\sum_{n \ge 1} \lambda^n V^n = R_\lambda$.
:::

::: lean thm:bop-volterra-inverse
:::

Định lý này giải phương trình Volterra $f - \lambda V f = g$ với mọi $g \in L^2[0, 1]$:
$$ f(x) = g(x) + \lambda \int_0^x e^{\lambda (x - y)} g(y) \, dy . $$
Với $g$ liên tục, có một cách thứ hai để thấy điều này. Hàm $F = V f$ có $F(0) = 0$ và $F' = f = g + \lambda F$, một phương trình vi phân tuyến tính cấp một. Nghiệm của nó là $F(x) = \int_0^x e^{\lambda (x - y)} g(y) \, dy$, và $f = g + \lambda F$.

::: example ex:bop-volterra-solve (Hai phương trình Volterra)
Cho $\lambda = 1$. Với $g = 1$, $f(x) = 1 + \int_0^x e^{x - y} \, dy = e^x$. Thật vậy, $e^x - \int_0^x e^y \, dy = 1$. Với $g = x$, $f(x) = x + \int_0^x e^{x - y} y \, dy = x + (e^x - 1 - x) = e^x - 1$. Các tổng riêng của chuỗi Neumann với $g = 1$ là $\sum_{k \le N} V^k 1 = \sum_{k \le N} x^k/k!$, các đa thức Taylor của $e^x$. @fig:bop-neumann vẽ chúng.
:::

::: figure fig:bop-neumann {fig=n7-bop-neumann width=0.7}
Các tổng riêng $\sum_{k \le N} V^k 1 = 1 + x + \dots + x^N/N!$ với $N = 0, 1, 2, 3$, và giới hạn $(I - V)^{-1} 1 = e^x$ của chúng trên $[0, 1]$. Độ chênh tại $x = 1$ nhỏ hơn $2/(N + 1)!$.
:::

## Tính nghịch đảo

Trên máy tính, ta thay $V$ bởi ma trận $A$ của @alg:bop-discretize và tính tổng chuỗi Neumann cho $A$.

::: algorithm alg:bop-neumann (Chuỗi Neumann cho $(I - A)^{-1} g$)
1. cho một ma trận vuông $A$, một vectơ $g$ và một dung sai $\tau$
2. đặt $f = g$ và $t = g$
3. lặp: đặt $t = A t$ và $f = f + t$
4. nếu $\max_i |t_i| < \tau$, trả về $f$
:::

```go file=examples/N7/opnorm/opnorm.go region=neumann
f := append([]float64(nil), g...)
term := append([]float64(nil), g...)
for m := 1; m <= maxTerms; m++ {
    term = MatVec(a, term)
    big := 0.0
    for i, t := range term {
        f[i] += t
        big = math.Max(big, math.Abs(t))
    }
    if big < tol {
        return f, m
    }
}
return f, maxTerms
```

Với ma trận của $V$ có $\frac{h}{2}$ trên đường chéo và $g = 1$, các số hạng $A^m g$ gần với $x^m/m!$, nên cần $18$ số hạng để đạt $\tau = 10^{-15}$ với $n = 100$ và $n = 1000$, và $19$ số hạng với $n = 10$. Độ chênh lớn nhất giữa $f$ và $e^{x_i}$ là $5.3 \cdot 10^{-3}$ với $n = 10$, $5.6 \cdot 10^{-5}$ với $n = 100$ và $5.7 \cdot 10^{-7}$ với $n = 1000$. Nó giảm đi $100$ lần khi $n$ tăng lên $10$ lần, nên sai số có cấp $h^2$.

::: check chk:bop-inverse
1. Hãy giải $f - V f = e^x$.
2. $M + 2 I$ có khả nghịch không? Nếu có, hãy tìm nghịch đảo và chuẩn của nó.
3. Vì sao @prop:cmap-neumann với $\lVert \lambda V \rVert < 1$ chỉ cho nghịch đảo của $I - \lambda V$ khi $|\lambda| < \pi/2$?
:::
