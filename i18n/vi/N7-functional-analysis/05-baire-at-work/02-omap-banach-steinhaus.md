---
title: Định lý Banach-Steinhaus
source: content/N7-functional-analysis/05-baire-at-work/02-omap-banach-steinhaus.md
source_hash: "a0694fb3"
translator: agent
reviewed_by: ""
---

Nhiều phương pháp của giải tích xấp xỉ một toán tử $T$ bằng các toán tử đơn giản hơn $T_n$: các tổng riêng của một chuỗi, các công thức cầu phương cho một tích phân, các ma trận hữu hạn cho một toán tử tích phân. Phương pháp hiệu quả khi $T_n x \to T x$ với mỗi $x$. Mục này chỉ ra rằng các chuẩn của các $T_n$ quyết định điều đó.

::: definition def:omap-strong-convergence (Hội tụ mạnh)
Cho $X$ và $Y$ là các không gian định chuẩn, và cho $T_n, T \in B(X, Y)$. Dãy $(T_n)$ hội tụ mạnh tới $T$ nếu $T_n x \to T x$ với mỗi $x \in X$. Dãy hội tụ theo chuẩn tới $T$ nếu $\lVert T_n - T \rVert \to 0$.
:::

::: lean def:omap-strong-convergence
:::

Hội tụ theo chuẩn kéo theo hội tụ mạnh, vì $\lVert T_n x - T x \rVert \le \lVert T_n - T \rVert \lVert x \rVert$. Điều ngược lại sai. Cho $L$ là phép dịch trái $(x_1, x_2, \ldots) \mapsto (x_2, x_3, \ldots)$ trên $\ell^2$. Khi đó $\lVert L^n x \rVert^2 = \sum_{k > n} x_k^2 \to 0$ với mỗi $x$, nên $L^n \to 0$ mạnh. Nhưng $L^n e_{n+1} = e_1$, nên $\lVert L^n \rVert = 1$ với mỗi $n$.

::: theorem thm:omap-banach-steinhaus (Định lý Banach-Steinhaus)
Cho $X$ và $Y$ là các không gian Banach, và cho $T_n \in B(X, Y)$. Hai điều kiện sau tương đương.

1. Dãy $T_n x$ hội tụ với mỗi $x \in X$.
2. $\sup_n \lVert T_n \rVert < \infty$, và $T_n x$ hội tụ với mỗi $x$ trong một tập con trù mật $D$ của $X$.

Nếu chúng đúng, thì $T x = \lim_n T_n x$ xác định một toán tử $T \in B(X, Y)$ với $\lVert T \rVert \le \liminf_n \lVert T_n \rVert$, và $T_n \to T$ mạnh.
:::

::: proof
Nếu điều kiện 1 đúng, thì dãy $(T_n x)$ bị chặn với mỗi $x$, và @thm:baire-uniform-boundedness chặn các chuẩn. Điều kiện 2 suy ra với $D = X$.

Giả sử điều kiện 2 đúng với $C = \sup_n \lVert T_n \rVert$. Cho $x \in X$ và $\varepsilon > 0$, và chọn $d \in D$ với $\lVert x - d \rVert < \varepsilon$. Khi đó
$$ \lVert T_n x - T_m x \rVert \le \lVert T_n (x - d) \rVert + \lVert T_n d - T_m d \rVert + \lVert T_m (d - x) \rVert \le 2 C \varepsilon + \lVert T_n d - T_m d \rVert . $$
Số hạng cuối nhỏ hơn $\varepsilon$ với $m$ và $n$ đủ lớn. Vậy $(T_n x)$ là một dãy Cauchy, và nó hội tụ vì $Y$ đầy đủ. Giới hạn $T$ tuyến tính, và $\lVert T x \rVert = \lim_n \lVert T_n x \rVert \le \liminf_n \lVert T_n \rVert \, \lVert x \rVert$.
:::

::: lean thm:omap-banach-steinhaus
:::

Bất đẳng thức cho $\lVert T \rVert$ có thể là ngặt: các lũy thừa $L^n$ của phép dịch trái có chuẩn $1$ và giới hạn $0$. Chứng minh 2 từ 1 dùng tính đầy đủ của $X$, và chứng minh 1 từ 2 dùng tính đầy đủ của $Y$. Trong điều kiện 2, tập $D$ có thể được thay bằng một tập có bao tuyến tính trù mật, vì tập các $x$ mà $T_n x$ hội tụ là một không gian con. Đây là dạng của định lý mà Banach và Steinhaus đã chứng minh năm 1927, và nó là **định lý Banach-Steinhaus**.

## Các tổng riêng Fourier

Cho $C_{2\pi}$ là không gian Banach các hàm liên tục $f$ trên $[-\pi, \pi]$ với $f(-\pi) = f(\pi)$, với chuẩn max, và cho $S_n f$ là tổng riêng thứ $n$ của chuỗi Fourier của $f$. N3 đã chỉ ra rằng $f \mapsto S_n f(0)$ có chuẩn $L_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} |D_n|$ (@prop:baire-lebesgue-constants). Một phép tịnh tiến của $f$ dời điểm $0$ tới một điểm bất kỳ khác, nên $\lVert S_n \rVert = L_n$ khi xét như một toán tử trên $C_{2\pi}$. Các tổng riêng hội tụ trên các đa thức lượng giác, và các đa thức này trù mật theo @cor:sw-trigonometric. Nhưng $L_n \ge \frac{4}{\pi^2} \log(n + 1)$ theo @eq:baire-lebesgue-constants. Vậy theo @thm:omap-banach-steinhaus, $S_n f$ không hội tụ đều với một $f \in C_{2\pi}$ nào đó. Thuật toán tiếp theo tính $L_n$.

::: algorithm alg:omap-lebesgue (Các hằng số Lebesgue)
1. cho $n \ge 1$ và một số bước $m$ chẵn
2. các không điểm $t_j = 2 \pi j / (2n + 1)$ của $D_n(t) = \sin((n + \frac12) t) / \sin \frac{t}{2}$ chia $[0, \pi]$ thành các mảnh mà trên mỗi mảnh $D_n$ không đổi dấu
3. lấy tích phân $|D_n|$ trên mỗi mảnh bằng công thức Simpson với $m$ bước
4. trả về tổng các tích phân chia cho $\pi$
:::

```go file=examples/N7/baire/baire.go region=lebesgue
total := 0.0
for j := 0; j <= n; j++ {
    a := 2 * math.Pi * float64(j) / float64(2*n+1)
    b := math.Min(2*math.Pi*float64(j+1)/float64(2*n+1), math.Pi)
    h := (b - a) / float64(m)
    s := math.Abs(dirichlet(n, a)) + math.Abs(dirichlet(n, b))
    for i := 1; i < m; i++ {
        c := 2.0
        if i%2 == 1 {
            c = 4
        }
        s += c * math.Abs(dirichlet(n, a+float64(i)*h))
    }
    total += s * h / 3
}
return total / math.Pi
```

Thuật toán cho $L_{10} = 2.2234$, $L_{100} = 3.1388$ và $L_{1000} = 4.0702$. Các hằng số tăng như $\frac{4}{\pi^2} \log n$. Chúng tăng chậm, nhưng không bị chặn.

Các trung bình của các tổng riêng hành xử tốt hơn. Theo @eq:baire-dirichlet-kernel và một phép tịnh tiến, $S_k f(x) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(x - t) D_k(t) \, dt$. Các trung bình Fejér $\sigma_n f = (S_0 f + \dots + S_n f)/(n + 1)$ có cùng dạng với nhân $K_n = (D_0 + \dots + D_n)/(n + 1)$. Đồng nhất thức $2 \sin \frac{t}{2} \sin (k + \frac12) t = \cos k t - \cos (k + 1) t$ làm tổng rút gọn liên tiếp, và
$$ K_n(t) = \frac{1}{n + 1} \, \frac{\sin^2 \big( (n + 1) t / 2 \big)}{\sin^2 (t/2)} \ge 0 . $$
Vì $K_n \ge 0$ và $\frac{1}{2\pi} \int_{-\pi}^{\pi} K_n = 1$, ta có $\lVert \sigma_n \rVert = 1$. Trên các đa thức lượng giác các trung bình hội tụ, vì $\sigma_n \cos k x = \big( 1 - \frac{k}{n + 1} \big) \cos k x$ với $k \le n$, và điều tương tự đúng với $\sin k x$. Vậy theo @thm:omap-banach-steinhaus, $\sigma_n f \to f$ đều với mỗi $f \in C_{2\pi}$. Đây là định lý Fejér. Các tổng riêng thất bại vì chuẩn của chúng tăng, còn các trung bình thành công vì chuẩn của chúng vẫn bằng $1$. @fig:omap-kernels so sánh hai nhân.

::: figure fig:omap-kernels {fig=n7-omap-kernels width=0.95}
Nhân Dirichlet $D_8$ (trái) và nhân Fejér $K_8$ (phải) trên cùng một thang đo. Các sóng âm của $D_n$ làm trung bình của $|D_n|$ tăng theo $n$. Nhân $K_n$ dương, nên trung bình của $|K_n|$ bằng $1$.
:::

## Các công thức cầu phương

Một công thức cầu phương thay $\int_0^1 f$ bằng một tổng $Q f = \sum_{j=0}^{m} w_j f(x_j)$, với các nút $x_0 < \dots < x_m$ trong $[0, 1]$ và các trọng số thực $w_j$. Một dãy công thức $Q_n$, với $m_n + 1$ nút $x_{n, j}$ và các trọng số $w_{n, j}$, hội tụ nếu $Q_n f \to \int_0^1 f$ với mỗi $f \in C[0, 1]$.

::: proposition prop:omap-quadrature (Định lý Pólya)
Các công thức $Q_n$ hội tụ khi và chỉ khi

1. $\sup_n \sum_j |w_{n, j}| < \infty$, và
2. $Q_n p \to \int_0^1 p$ với mỗi đa thức $p$.
:::

::: proof
Công thức $Q_n$ là một phiếm hàm trên $C[0, 1]$ với $|Q_n f| \le \sum_j |w_{n, j}| \, \lVert f \rVert_\infty$. Cho $f$ là hàm tuyến tính từng khúc với $f(x_{n, j}) = \operatorname{sign} w_{n, j}$, là hằng trên $[0, x_{n, 0}]$ và trên $[x_{n, m_n}, 1]$. Khi đó $\lVert f \rVert_\infty \le 1$ và $Q_n f = \sum_j |w_{n, j}|$. Vậy $\lVert Q_n \rVert = \sum_j |w_{n, j}|$. Các đa thức trù mật trong $C[0, 1]$ theo @thm:sw-weierstrass, và @thm:omap-banach-steinhaus với $Y = \mathbb{R}$ và $T f = \int_0^1 f$ cho kết quả.
:::

::: lean prop:omap-quadrature
:::

Nếu các trọng số dương và $Q_n 1 = 1$, thì $\sum_j |w_{n, j}| = Q_n 1 = 1$, và điều kiện 1 đúng. Các công thức Gauss có trọng số dương, và công thức với $n$ nút chính xác với các đa thức bậc nhỏ hơn $2n$, như Chương 6 của C1 chỉ ra. @exr:omap-polya-1933 rút ra hệ quả cho sự hội tụ của chúng. Công thức Newton-Cotes đóng với $n + 1$ nút dùng các nút cách đều $j/n$, và nó chính xác với các đa thức bậc không quá $n$. Vậy nó thỏa điều kiện 2. Các trọng số của nó đến từ thuật toán tiếp theo.

::: algorithm alg:omap-weights (Các trọng số Newton-Cotes)
1. cho $n \ge 1$
2. với mỗi $j = 0, \dots, n$, khai triển đa thức Lagrange $\ell_j(x) = \prod_{i \ne j} (n x - i)/(j - i)$ bằng các phân số chính xác
3. trả về $w_j = \int_0^1 \ell_j$, từ $\int_0^1 x^k = 1/(k + 1)$
:::

```go file=examples/N7/baire/baire.go region=weights
w := make([]*big.Rat, n+1)
for j := 0; j <= n; j++ {
    // the coefficients of the Lagrange polynomial, lowest degree first
    p := []*big.Rat{big.NewRat(1, 1)}
    for i := 0; i <= n; i++ {
        if i == j {
            continue
        }
        // multiply by (x - i/n) / (j/n - i/n) = (n x - i) / (j - i)
        q := make([]*big.Rat, len(p)+1)
        for k := range q {
            q[k] = new(big.Rat)
        }
        d := big.NewRat(1, int64(j-i))
        for k, c := range p {
            t := new(big.Rat).Mul(c, d)
            q[k+1].Add(q[k+1], new(big.Rat).Mul(t, big.NewRat(int64(n), 1)))
            q[k].Sub(q[k], new(big.Rat).Mul(t, big.NewRat(int64(i), 1)))
        }
        p = q
    }
    // integrate over [0, 1]: x^k gives 1/(k + 1)
    w[j] = new(big.Rat)
    for k, c := range p {
        w[j].Add(w[j], new(big.Rat).Mul(c, big.NewRat(1, int64(k+1))))
    }
}
return w
```

Với $n \le 12$, có trọng số âm đúng khi $n = 8$ và khi $n \ge 10$. Với $9$ nút, trọng số ở giữa là $-\frac{454}{2835}$, như @fig:omap-quadrature cho thấy. Các tổng $\sum_j |w_j|$ là $1.4512$ với $n = 8$, $3.0648$ với $n = 10$, $7.5317$ với $n = 12$, $58.46$ với $n = 16$, $544.18$ với $n = 20$ và $5626.4$ với $n = 24$. Pólya đã chứng minh rằng các công thức Newton-Cotes không hội tụ với một $f$ liên tục nào đó, dù chúng chính xác với ngày càng nhiều đa thức [@polya1933]. Theo @prop:omap-quadrature, điều này nghĩa là các tổng $\sum_j |w_{n, j}|$ không bị chặn, như các số ở trên gợi ý.

::: figure fig:omap-quadrature {fig=n7-omap-quadrature width=0.95}
Các trọng số của các công thức Newton-Cotes đóng (nét liền) với $9$ và $11$ nút trên $[0, 1]$, và của các công thức Gauss (nét đứt) với cùng các số nút. Các trọng số Newton-Cotes đổi dấu, và giá trị tuyệt đối của chúng tăng. Các trọng số Gauss dương.
:::

## Tập bị chặn yếu và ánh xạ song tuyến tính

Nguyên lý này cũng áp dụng cho các họ không phải là dãy toán tử. Một tập $A$ trong một không gian định chuẩn $X$ là bị chặn yếu nếu $\sup_{x \in A} |f(x)| < \infty$ với mỗi $f \in X^*$.

::: proposition prop:omap-weakly-bounded (Tập bị chặn yếu thì bị chặn)
Cho $X$ là một không gian định chuẩn. Mỗi tập bị chặn yếu $A \subseteq X$ đều bị chặn.
:::

::: lean prop:omap-weakly-bounded
:::

@exr:omap-weakly-bounded yêu cầu bạn chứng minh mệnh đề này bằng phép nhúng chính tắc của $X$ vào $X^{**}$. Nói riêng, một dãy $(x_n)$ sao cho $f(x_n)$ hội tụ với mỗi $f \in X^*$ thì bị chặn. Chẳng hạn, các vectơ đơn vị $e_n$ của $\ell^2$ có $f(e_n) \to 0$ với mỗi $f \in (\ell^2)^*$, vì $f(e_n) = \langle y, e_n \rangle = y_n$ với một $y \in \ell^2$ nào đó theo @thm:hilb-riesz-frechet. Chúng bị chặn, như mệnh đề khẳng định, nhưng không dãy con nào hội tụ theo chuẩn, vì $\lVert e_n - e_m \rVert = \sqrt2$ với $n \ne m$.

::: proposition prop:omap-bilinear (Ánh xạ song tuyến tính liên tục theo từng biến)
Cho $X$ là một không gian Banach, cho $Y$ và $Z$ là các không gian định chuẩn, và cho $b \colon X \times Y \to Z$ song tuyến tính. Giả sử $x \mapsto b(x, y)$ bị chặn với mỗi $y$, và $y \mapsto b(x, y)$ bị chặn với mỗi $x$. Khi đó có một hằng số $C$ với $\lVert b(x, y) \rVert \le C \lVert x \rVert \lVert y \rVert$, và $b$ liên tục.
:::

::: proof
Với $\lVert y \rVert \le 1$ đặt $T_y x = b(x, y)$. Với một $x$ cố định, $\lVert T_y x \rVert \le \lVert b(x, \cdot) \rVert$ với mọi $y$ như vậy. Theo @thm:baire-uniform-boundedness, $C = \sup_{\lVert y \rVert \le 1} \lVert T_y \rVert$ hữu hạn. Vậy $\lVert b(x, y) \rVert \le C \lVert x \rVert$ với $\lVert y \rVert \le 1$, và cận tổng quát suy ra bằng phép co giãn. Khi đó $b(x, y) - b(x_0, y_0) = b(x - x_0, y) + b(x_0, y - y_0)$ dần tới $0$ khi $(x, y) \to (x_0, y_0)$.
:::

::: lean prop:omap-bilinear
:::

::: check chk:omap-banach-steinhaus
1. Trên $\ell^2$ cho $T_n x = x_n e_1$. Dãy $T_n$ có hội tụ mạnh không? Có hội tụ theo chuẩn không?
2. Một dãy công thức có $Q_n 1 = 1$, $\sum_j |w_{n, j}| \le 3$, và $Q_n$ chính xác với các đa thức bậc không quá $n$. Dãy này có hội tụ với mỗi $f$ liên tục không?
3. Tập $\{ n e_n : n \ge 1 \}$ của $\ell^2$ có bị chặn yếu không?
:::
