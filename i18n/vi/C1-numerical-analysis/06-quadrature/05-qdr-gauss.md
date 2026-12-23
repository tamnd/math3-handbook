---
title: Cầu phương Gauss
source: content/C1-numerical-analysis/06-quadrature/05-qdr-gauss.md
source_hash: "09194210"
translator: agent
reviewed_by: ""
---

Một công thức nội suy với $n$ nút có bậc ít nhất $n - 1$, dù các nút là gì. Các công thức Newton-Cotes cố định các nút và chỉ chọn các trọng số. Nếu các nút cũng tự do thì có $2n$ số để chọn, và có thể hy vọng tính chính xác trên $2n$ đơn thức $1, x, \dots, x^{2n - 1}$. Với $n = 1$ trên $[-1, 1]$, công thức trung điểm $2 f(0)$ chính xác với $1$ và $x$. Với $n = 2$, các phương trình $w_1 + w_2 = 2$, $w_1 x_1 + w_2 x_2 = 0$, $w_1 x_1^{2} + w_2 x_2^{2} = \frac{2}{3}$, $w_1 x_1^{3} + w_2 x_2^{3} = 0$ có nghiệm $w_1 = w_2 = 1$, $x_{1,2} = \mp 1/\sqrt{3}$. Năm 1814, Gauss nhận thấy rằng các nút luôn là các không điểm của một đa thức trực giao.

## Công thức

Cho $\omega \ge 0$ là một hàm trọng trên $[a, b]$ với $\int_a^b \omega > 0$, và cho $I(f) = \int_a^b \omega f$; các $w_j$ là các trọng số của công thức. Tích trong $\langle f, g \rangle = \int_a^b \omega f g$ có các đa thức trực giao monic $p_0, p_1, \dots$ của @def:bap-orthogonal-polynomials. Theo @prop:bap-zeros-real, các không điểm của $p_n$ là thực, đơn và nằm trong $(a, b)$.

::: definition def:qdr-gauss (Công thức Gauss)
Công thức Gauss với $n$ nút cho hàm trọng $\omega$ là công thức nội suy (@prop:qdr-interpolatory) có các nút $x_1, \dots, x_n$ là các không điểm của $p_n$. Phép lấy tích phân bằng các công thức Gauss được gọi là **cầu phương Gauss**. Với $\omega = 1$ trên $[-1, 1]$, khi $p_n$ là một bội của đa thức Legendre $P_n$, nó được gọi là cầu phương Gauss-Legendre.
:::

::: lean def:qdr-gauss
:::

::: theorem thm:qdr-gauss-exact (Tính chính xác của các công thức Gauss)
Công thức Gauss với $n$ nút chính xác với mọi đa thức bậc không quá $2n - 1$.
:::

::: proof
Cho $\deg q \le 2n - 1$. Chia cho $p_n$: $q = s \, p_n + r$ với $\deg s \le n - 1$ và $\deg r \le n - 1$. Khi đó $\int \omega s p_n = \langle s, p_n \rangle = 0$, vì $p_n$ trực giao với mọi đa thức bậc thấp hơn, và do đó $I(q) = I(r)$. Tại các nút, $p_n(x_j) = 0$, nên $Q_n(q) = Q_n(r)$. Công thức là nội suy với $n$ nút, nên nó chính xác với $r$, và $Q_n(q) = Q_n(r) = I(r) = I(q)$.
:::

::: lean thm:qdr-gauss-exact
:::

Không công thức nào với $n$ nút chính xác với mọi đa thức bậc $2n$: hãy áp dụng nó cho $\prod_j (x - x_j)^{2}$, điều mà @exr:qdr-no-degree-2n làm. Vậy các công thức Gauss có bậc cao nhất có thể.

::: proposition prop:qdr-gauss-weights-positive (Các trọng số dương)
Các trọng số của một công thức Gauss là dương, và $\sum_j w_j = \int_a^b \omega$.
:::

::: proof
Đa thức $\ell_j^{2}$ có bậc $2n - 2$, nên công thức chính xác với nó: $\int \omega \ell_j^{2} = \sum_i w_i \ell_j(x_i)^{2} = w_j$. Vế trái dương, vì $\ell_j^{2} \ge 0$ và nó không bằng không trên bất kỳ khoảng nào. Tổng là công thức áp dụng cho $f = 1$.
:::

::: lean prop:qdr-gauss-weights-positive
:::

Vậy $\sum_j \lvert w_j \rvert = \int \omega$, và công thức không bao giờ khuếch đại các sai số trong các giá trị của $f$, khác với các công thức Newton-Cotes của @sec:qdr-interpolatory. Với Gauss-Legendre và $n = 3$, các nút là $0, \pm \sqrt{3/5}$ với các trọng số $\frac{8}{9}, \frac{5}{9}, \frac{5}{9}$. Với $\int_{-1}^{1} e^{x}$, các công thức với $n = 2$ và $3$ có các sai số $7.7 \cdot 10^{-3}$ và $6.5 \cdot 10^{-5}$, so với $1.2 \cdot 10^{-2}$ của công thức Simpson với ba giá trị.

Một ví dụ thứ hai: với $\omega(x) = (1 - x^{2})^{-1/2}$ trên $[-1, 1]$, các đa thức trực giao là các đa thức Chebyshev $T_n$ của @def:bap-chebyshev-t. Các nút là $\cos((2j - 1)\pi/(2n))$, và mọi trọng số đều bằng $\pi/n$. Công thức Gauss-Chebyshev này là công thức trung điểm cho $\int_0^\pi F(\theta) \, d\theta$ sau phép đổi biến $x = \cos \theta$.

## Sai số và sự hội tụ

::: theorem thm:qdr-gauss-error (Sai số của các công thức Gauss) {lean="none: chứng minh cần nội suy Hermite và sai số của nó, mà Mathlib không có"}
Cho $f \in C^{2n}[a, b]$ và cho $\ell(x) = \prod_{j = 1}^{n} (x - x_j)$. Có một $\xi \in [a, b]$ với
$$ I(f) - Q_n(f) = \frac{f^{(2n)}(\xi)}{(2n)!} \int_a^b \omega(x) \, \ell(x)^{2} \, dx . $$ {#eq:qdr-gauss-error}
:::

::: proof
Cho $H$ là đa thức nội suy Hermite bậc không quá $2n - 1$ với $H(x_j) = f(x_j)$ và $H'(x_j) = f'(x_j)$, từ @thm:itp-hermite. Công thức chỉ dùng các giá trị tại các nút, nên $Q_n(f) = Q_n(H)$, và theo @thm:qdr-gauss-exact, $Q_n(H) = I(H)$. Vậy $I(f) - Q_n(f) = \int \omega (f - H)$. Theo @eq:itp-hermite-error, với $n$ nút thay cho $n + 1$, $f(x) - H(x) = g(x) \ell(x)^{2}$ với $g(x) = f^{(2n)}(\xi_x)/(2n)!$. Vậy $g$ nằm giữa $m = \min f^{(2n)}/(2n)!$ và $M = \max f^{(2n)}/(2n)!$. Vì $\omega \ell^{2} \ge 0$, sai số nằm giữa $m \int \omega \ell^{2}$ và $M \int \omega \ell^{2}$. Theo định lý giá trị trung gian cho hàm liên tục $f^{(2n)}$, nó bằng $f^{(2n)}(\xi)/(2n)! \cdot \int \omega \ell^{2}$ với một $\xi$ nào đó.
:::

Với Gauss-Legendre, $\int_{-1}^{1} \ell^{2} = \frac{2^{2n + 1} (n!)^{4}}{(2n + 1) ((2n)!)^{2}}$ [@davis1984], bằng $\frac{2}{3}$ với $n = 1$ và $\frac{8}{45}$ với $n = 2$. Vậy công thức hai điểm có sai số $f^{(4)}(\xi)/135$, nhỏ hơn sai số $f^{(4)}(\xi)/90$ của công thức Simpson, với ít hơn một giá trị.

Công thức sai số cần $2n$ đạo hàm. Tính dương cho sự hội tụ mà không cần đạo hàm nào.

::: theorem thm:qdr-gauss-convergence (Sự hội tụ của các công thức Gauss) {lean="none: chứng minh cần xấp xỉ đều tốt nhất bằng đa thức, mà Mathlib không có"}
Cho $[a, b]$ bị chặn và $f$ liên tục trên đó. Khi đó
$$ \lvert I(f) - Q_n(f) \rvert \le 2 \Bigl( \int_a^b \omega \Bigr) E_{2n - 1}(f) , $$ {#eq:qdr-gauss-convergence}
trong đó $E_{2n - 1}(f)$ là sai số của xấp xỉ đều tốt nhất bởi các đa thức bậc không quá $2n - 1$. Vậy $Q_n(f) \to I(f)$ khi $n \to \infty$.
:::

::: proof
Cho $q$ là một xấp xỉ tốt nhất bậc không quá $2n - 1$. Theo @thm:qdr-gauss-exact, $I(f) - Q_n(f) = I(f - q) - Q_n(f - q)$. Ở đây $\lvert I(f - q) \rvert \le \int \omega \cdot E_{2n - 1}(f)$, và $\lvert Q_n(f - q) \rvert \le \sum_j w_j E_{2n - 1}(f) = \int \omega \cdot E_{2n - 1}(f)$, theo @prop:qdr-gauss-weights-positive. Theo định lý xấp xỉ Weierstrass, $E_{2n - 1}(f) \to 0$.
:::

Cùng với Chương 4, điều này cho các tốc độ. Nếu $f$ giải tích bên trong elip Bernstein $E_\rho$ với $\lvert f \rvert \le M$ ở đó thì @thm:bap-analytic-decay chặn $E_{2n - 1}(f)$ bởi $2M \rho^{1 - 2n}/(\rho - 1)$, nên sai số Gauss-Legendre không quá $8 M \rho^{1 - 2n}/(\rho - 1)$. Số mũ $2n$ là phần thưởng cho bậc $2n - 1$. Với $1/(1 + 16x^{2})$, có các cực tại $\pm i/4$ và $\rho = 1.28$, sai số giảm khoảng $\rho^{2} = 1.64$ lần với mỗi nút thêm vào.

## Tính các nút và các trọng số

@fig:qdr-gauss-nodes cho thấy các nút Gauss-Legendre với $n = 2$ đến $10$. Chúng dồn về gần hai đầu giống như các điểm Chebyshev.

::: figure fig:qdr-gauss-nodes {fig=c1-qdr-gauss-nodes width=0.95}
Các nút của các công thức Gauss-Legendre trên $[-1, 1]$ với $n = 2$ (trên cùng) đến $n = 10$ (dưới cùng), với $n = 5$ có màu nhấn. Các nút của các công thức liên tiếp xen kẽ nhau, và chúng dồn về $\pm 1$, ở đó khoảng cách có cỡ $n^{-2}$.
:::

Với vài trăm nút, phương pháp Newton trên $P_n$ đơn giản và nhanh. Hàm Go bắt đầu từ xấp xỉ $\cos(\pi(i + \frac{3}{4})/(n + \frac{1}{2}))$ của không điểm thứ $i$, tính $P_n$ bằng hệ thức truy hồi @eq:bap-legendre, và lấy $P_n'$ từ $P_n'(z) = n(z P_n(z) - P_{n - 1}(z))/(z^{2} - 1)$. Các trọng số là $w_i = 2/((1 - x_i^{2}) P_n'(x_i)^{2})$ [@davis1984].

```go file=examples/C1/quad/quad.go region=gauss-legendre
x, w = make([]float64, n), make([]float64, n)
for i := 0; i < (n+1)/2; i++ {
    z := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
    var dp float64
    for it := 0; it < 100; it++ {
        p0, p1 := 1.0, z // P_0 and P_1 at z
        for k := 1; k < n; k++ {
            p0, p1 = p1, (float64(2*k+1)*z*p1-float64(k)*p0)/float64(k+1)
        }
        dp = float64(n) * (z*p1 - p0) / (z*z - 1) // P_n'(z) from P_n and P_(n-1)
        dz := p1 / dp
        z -= dz
        if math.Abs(dz) < 1e-16 {
            break
        }
    }
    p0, p1 := 1.0, z // evaluate once more at the final z for the weight
    for k := 1; k < n; k++ {
        p0, p1 = p1, (float64(2*k+1)*z*p1-float64(k)*p0)/float64(k+1)
    }
    dp = float64(n) * (z*p1 - p0) / (z*z - 1)
    x[i], x[n-1-i] = z, -z
    w[i] = 2 / ((1 - z*z) * dp * dp)
    w[n-1-i] = w[i]
}
return x, w
```

Phép thử Go kiểm tra các nút với $n = 5$ so với các bảng đến $10^{-15}$. Với các hàm trọng tổng quát, hệ thức truy hồi ba số hạng cho một phương pháp gọn hơn.

::: proposition prop:qdr-golub-welsch (Golub-Welsch) {lean="none: Mathlib không có đa thức trực giao cho một hàm trọng tổng quát, cũng không có các công thức Gauss"}
Cho các đa thức trực giao monic thỏa mãn @eq:bap-three-term với các số $\alpha_k$ và $\beta_k > 0$, và cho $J_n$ là ma trận ba đường chéo đối xứng với đường chéo $\alpha_0, \dots, \alpha_{n - 1}$ và các phần tử ngoài đường chéo $\sqrt{\beta_1}, \dots, \sqrt{\beta_{n - 1}}$. Khi đó các nút của công thức Gauss với $n$ nút là các trị riêng của $J_n$. Nếu $v^{(j)}$ là một vectơ riêng đơn vị ứng với $x_j$ thì trọng số là $w_j = \bigl( \int \omega \bigr) (v^{(j)}_1)^{2}$.
:::

::: proof
Ta chứng minh khẳng định về các nút; @exr:qdr-golub-welsch-weights chứng minh khẳng định về các trọng số. Cho $\pi_k = p_k/\lVert p_k \rVert$ là các đa thức trực chuẩn. Từ @eq:bap-three-term và $\lVert p_k \rVert^{2} = \beta_k \lVert p_{k - 1} \rVert^{2}$,
$$ x \pi_k(x) = \sqrt{\beta_{k + 1}} \, \pi_{k + 1}(x) + \alpha_k \pi_k(x) + \sqrt{\beta_k} \, \pi_{k - 1}(x) , $$
với $\pi_{-1} = 0$. Với $k = 0, \dots, n - 1$, các phương trình này nói rằng $x \pi(x) = J_n \pi(x) + \sqrt{\beta_n} \, \pi_n(x) e_n$, trong đó $\pi(x) = (\pi_0(x), \dots, \pi_{n - 1}(x))^{T}$. Tại một không điểm $x_j$ của $\pi_n$, số hạng cuối mất đi, và $J_n \pi(x_j) = x_j \pi(x_j)$. Vectơ $\pi(x_j)$ khác không, vì phần tử đầu tiên của nó là hằng số $\pi_0 \ne 0$. Vậy mỗi nút trong $n$ nút phân biệt là một trị riêng của ma trận $n \times n$ $J_n$, và đó là tất cả các trị riêng của nó.
:::

Với Legendre, $\alpha_k = 0$ và $\beta_k = k^{2}/(4k^{2} - 1)$, nên với $n = 2$, ma trận có các phần tử $0$ và $1/\sqrt{3}$, và các trị riêng của nó là $\pm 1/\sqrt{3}$. Bài toán trị riêng ba đường chéo đối xứng tốn $O(n^{2})$ phép toán với các phương pháp của Chương 9, và nó dùng được cho mọi hàm trọng có hệ thức truy hồi đã biết.

Một phản ví dụ cho định lý hội tụ: $f(x) = x^{-1/2} \cos x$ trên $[0, 1]$ không liên tục tại 0, và Gauss-Legendre chỉ hội tụ như $1/n$ (@fig:qdr-singular). Phép đổi biến $x = t^{2}$ cho $\int_0^1 2 \cos t^{2} \, dt$, và khi đó 8 nút cho 14 chữ số.

::: figure fig:qdr-singular {fig=c1-qdr-singular width=0.95}
Sai số của Gauss-Legendre với $n$ nút cho $\int_0^1 x^{-1/2} \cos x \, dx = 1.8090484758$ (màu đen), giảm như $1/n$, từ $0.35$ tại $n = 2$ đến $6.8 \cdot 10^{-3}$ tại $n = 128$. Sau phép đổi biến $x = t^{2}$, cùng tích phân đó là $\int_0^1 2 \cos t^{2} \, dt$ (màu nhấn), và sai số là $4.4 \cdot 10^{-14}$ tại $n = 8$.
:::

::: pitfall pit:qdr-gauss-not-nested
Các công thức Gauss với $n$ và $2n$ nút không có điểm chung nào, có thể trừ điểm 0. Một chương trình ước lượng sai số bằng cách so sánh $Q_n$ và $Q_{2n}$ sẽ bỏ phí $n$ giá trị của công thức thứ nhất. Các họ lồng nhau, như các công thức Gauss-Kronrod của @sec:qdr-adaptive hay các công thức Clenshaw-Curtis của @sec:qdr-clenshaw-curtis, dùng lại chúng.
:::

::: check chk:qdr-gauss
1. Chuyển công thức Gauss-Legendre từ $[-1, 1]$ sang $[a, b]$: các nút và các trọng số là gì?
2. Vì sao các nút của một công thức Gauss phải nằm bên trong $(a, b)$, và vì sao điều này quan trọng với $f(x) = x^{-1/2} \cos x$?
3. Tìm các trị riêng của ma trận Jacobi cho Legendre với $n = 3$, dùng $\beta_1 = \frac{1}{3}$ và $\beta_2 = \frac{4}{15}$.
:::
