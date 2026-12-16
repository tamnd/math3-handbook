---
title: Phương pháp một bước ẩn
source: content/C1-numerical-analysis/10-one-step-methods/06-osm-implicit.md
source_hash: "76861c14"
translator: agent
reviewed_by: ""
---

Phương pháp Euler lấy hệ số góc tại đầu mút trái của bước. Lấy hệ số góc tại đầu mút phải cho một phương pháp trong đó $y_{n + 1}$ xuất hiện ở cả hai vế. Khi đó mỗi bước phải giải một phương trình. Việc này tốn hơn, nhưng với một số bài toán, nó cho phép những bước lớn hơn nhiều so với bất kỳ phương pháp hiện nào có thể dùng.

## Hai phương pháp ẩn

::: definition def:osm-implicit-euler (Phương pháp Euler ẩn và phương pháp hình thang)
**Phương pháp Euler ẩn** thực hiện bước
$$ y_{n + 1} = y_n + h f(t_{n + 1}, y_{n + 1}) , $$ {#eq:osm-implicit-euler}
và **phương pháp hình thang** thực hiện bước
$$ y_{n + 1} = y_n + \tfrac{1}{2} h \big( f(t_n, y_n) + f(t_{n + 1}, y_{n + 1}) \big) . $$ {#eq:osm-trapezoid}
Trong cả hai, $y_{n + 1}$ được định nghĩa là nghiệm của phương trình.
:::

Phương pháp Euler ẩn còn được gọi là phương pháp Euler lùi. Phương pháp hình thang áp dụng [[trapezoidal-rule|công thức hình thang]] cho $\int_{t_n}^{t_{n + 1}} f(t, y(t)) \, dt$; phương pháp Heun là phương pháp hiện thay $y_{n + 1}$ ở vế phải bằng một bước Euler. Cả hai phương pháp đều là phương pháp Runge-Kutta. Phương pháp Euler ẩn có $s = 1$, $a_{11} = 1$, $b_1 = c_1 = 1$. Phương pháp hình thang có $c = (0, 1)$, $a_{21} = a_{22} = \frac{1}{2}$, $a_{11} = a_{12} = 0$ và $b = (\frac{1}{2}, \frac{1}{2})$.

Trước hết, các phương trình có nghiệm.

::: proposition prop:osm-implicit-solvable (Phương trình ẩn có nghiệm)
Cho $f$ thỏa điều kiện Lipschitz @eq:osm-lipschitz với hằng số $L$, và cho $\theta \in \{ \frac{1}{2}, 1 \}$ và $g \in \mathbb{R}^{n}$. Nếu $\theta h L < 1$, phương trình
$$ z = y_n + h \theta f(t_{n + 1}, z) + g $$ {#eq:osm-stage-equation}
có đúng một nghiệm $z \in \mathbb{R}^{n}$, và phép lặp điểm bất động $z^{(k + 1)} = y_n + h \theta f(t_{n + 1}, z^{(k)}) + g$ hội tụ đến nghiệm đó từ mọi điểm xuất phát, với $\lvert z^{(k)} - z \rvert \le (\theta h L)^{k} \lvert z^{(0)} - z \rvert$.
:::

::: proof
Ánh xạ $G(z) = y_n + h \theta f(t_{n + 1}, z) + g$ thỏa $\lvert G(z) - G(w) \rvert \le \theta h L \lvert z - w \rvert$. Nó là một [[contraction|ánh xạ co]] của $\mathbb{R}^{n}$, vốn đầy đủ, nên @prop:nle-contraction-rn cho điểm bất động duy nhất và tốc độ hội tụ.
:::

Với $\theta = 1$ và $g = 0$, đây là bước Euler ẩn, và với $\theta = \frac{1}{2}$ và $g = \frac{1}{2} h f(t_n, y_n)$, đây là bước hình thang.

::: theorem thm:osm-trapezoid-order (Bậc của các phương pháp ẩn)
Cho $f$ thỏa @eq:osm-lipschitz, và cho $hL \le \frac{1}{2}$. Nếu nghiệm có đạo hàm cấp hai bị chặn, phương pháp Euler ẩn có bậc 1. Nếu nghiệm có đạo hàm cấp ba bị chặn, phương pháp hình thang có bậc 2.
:::

::: proof
Cho $w$ là kết quả của một bước của phương pháp hình thang từ $y(t_n)$, nên $\tau_{n + 1} = y(t_{n + 1}) - w$. Sai số của công thức hình thang cho $\int_{t_n}^{t_{n + 1}} y'$, áp dụng cho từng thành phần, cho
$$ y(t_{n + 1}) = y(t_n) + \tfrac{1}{2} h \big( f(t_n, y(t_n)) + f(t_{n + 1}, y(t_{n + 1})) \big) + \delta , \qquad \lvert \delta \rvert \le \tfrac{1}{12} h^{3} \max \lvert y''' \rvert . $$
Trừ đi phương trình của $w$: $\tau_{n + 1} = \frac{1}{2} h \big( f(t_{n + 1}, y(t_{n + 1})) - f(t_{n + 1}, w) \big) + \delta$. Vậy $\lvert \tau_{n + 1} \rvert \le \frac{1}{2} h L \lvert \tau_{n + 1} \rvert + \lvert \delta \rvert$, và với $\frac{1}{2} h L \le \frac{1}{4}$ ta được $\lvert \tau_{n + 1} \rvert \le \frac{4}{3} \lvert \delta \rvert = O(h^{3})$. Với phương pháp Euler ẩn, cùng lập luận đó với công thức hình chữ nhật tại đầu mút phải, có sai số không vượt quá $\frac{1}{2} h^{2} \max \lvert y'' \rvert$, cho $\lvert \tau_{n + 1} \rvert \le 2 \cdot \frac{1}{2} h^{2} \max \lvert y'' \rvert$.
:::

Các hàm số gia cũng Lipschitz: với phương pháp Euler ẩn, $\Lambda = L / (1 - hL)$ (@exr:osm-implicit-newton). Vì vậy @thm:osm-convergence áp dụng được, và các sai số toàn cục là $O(h)$ và $O(h^{2})$. @fig:osm-order-check đã đo các bậc này. Trên bộ dao động, phương pháp hình thang giữ năng lượng chính xác, như @sec:osm-long-time cho thấy.

## Phép lặp điểm bất động hay phương pháp Newton

@prop:osm-implicit-solvable gợi ý giải phương trình bằng phép lặp điểm bất động. Mỗi lần lặp tốn một lần tính $f$, và thu được một thừa số $\theta h L$. Cách này hiệu quả khi $hL$ nhỏ. Nhưng khi đó một phương pháp hiện cũng làm tốt như vậy, và phương pháp ẩn không có lợi thế gì. Các phương pháp ẩn có lợi khi $hL$ lớn, và khi đó phép lặp điểm bất động phân kỳ.

[[newton-method-systems|Phương pháp Newton]] (@def:nle-newton-system) không cần $hL < 1$. Với $G(z) = z - y_n - h \theta f(t_{n + 1}, z) - g$, ma trận Jacobi là $I - h \theta J$, với $J = \partial f / \partial y$ tại $(t_{n + 1}, z)$, và mỗi lần lặp giải
$$ (I - h \theta J) \, d = -G(z^{(k)}) , \qquad z^{(k + 1)} = z^{(k)} + d . $$ {#eq:osm-newton}
Xuất phát từ $z^{(0)} = y_n$. Theo @thm:nle-newton-system, phép lặp hội tụ bậc hai khi nó đã gần nghiệm, và một bước đủ nhỏ để đảm bảo độ chính xác làm cho $y_n$ gần nghiệm. Nếu $f$ afin theo $y$, một lần lặp cho nghiệm chính xác. Chương trình dừng khi số hiệu chỉnh ở mức làm tròn:

```go file=examples/C1/ode/ode.go region=newton
fz := f(t+h, z)
r := make([]float64, n) // the residual r = z - y - h theta f(t + h, z) - g
for i := range r {
    r[i] = -(z[i] - y[i] - h*theta*fz[i] - g[i])
}
J := jac(t+h, z)
M := make([][]float64, n) // M = I - h theta J
for i := range M {
    M[i] = make([]float64, n)
    for j := range M[i] {
        M[i][j] = -h * theta * J[i][j]
    }
    M[i][i]++
}
d := solve(M, r)
for i := range z {
    z[i] += d[i]
}
```

```go file=examples/C1/ode/ode.go region=implicit-euler
zero := make([]float64, len(y))
z, _ := newton(f, jac, t, y, zero, h, 1) // z = y + h f(t + h, z)
return z
```

```go file=examples/C1/ode/ode.go region=trapezoid
g := f(t, y)
for i := range g {
    g[i] *= h / 2 // the known half of the step
}
z, _ := newton(f, jac, t, y, g, h, 0.5) // z = y + h/2 f(t, y) + h/2 f(t + h, z)
return z
```

Mỗi lần lặp cần ma trận Jacobi và một lần giải hệ tuyến tính, tốn $O(n^{3})$ flop cho một ma trận đầy theo Chương 7. Vì vậy các chương trình giữ $J$ và các nhân tử LU của nó cho nhiều lần lặp và nhiều bước; Chương 12 bàn về điều này.

## Một bài toán cứng đầu tiên

Xét
$$ y' = -50 \, (y - \cos t) , \qquad y(0) = 0 . $$ {#eq:osm-stiff-example}
Nghiệm bị kéo về một đường cong gần $\cos t$ trong khoảng thời gian cỡ $1/50$. Sau đó nó thay đổi chậm, nên một bước $0.1$ hoặc lớn hơn là đủ chính xác cho phần lớn khoảng. Ở đây $L = 50$. Với phương pháp Euler hiện, hai nghiệm khác nhau $d_n$ tại $t_n$ sẽ khác nhau $(1 - 50h) \, d_n$ sau một bước. Nếu $h > 0.04$, thì $\lvert 1 - 50h \rvert > 1$, và mọi sai số nhỏ tăng theo thừa số này ở mỗi bước.

@fig:osm-implicit (a) cho thấy điều này. Với $h = 0.03$, thừa số là $-0.5$: nghiệm hiện vượt quá, dao động, rồi đi theo $\cos t$. Với $h = 0.042$, thừa số là $-1.1$: các giá trị $0, 2.1, -0.21, 2.33, \dots$ dao động quanh $\cos t$ với biên độ tăng dần, và $\lvert y_n \rvert$ vượt quá 10 gần $t = 1.47$. Với phương pháp Euler ẩn, thừa số là $1/(1 + 50h)$, nhỏ hơn 1 với mọi $h > 0$. Hình (b) cho thấy các nghiệm ẩn với $h = 0.1$ và $h = 0.3$. Bước đầu tiên cho $y_1 = 5 \cos(0.1)/6 = 0.829$ và $y_1 = 15 \cos(0.3)/16 = 0.896$, rồi cả hai lần chạy đều đi theo $\cos t$.

::: figure fig:osm-implicit {fig=c1-osm-implicit width=0.95}
Phương trình $y' = -50 (y - \cos t)$, $y(0) = 0$, có các nghiệm bị kéo về $\cos t$ (màu xám). (a) Phương pháp Euler với $h = 0.03$ (màu nhấn), dao động rồi ổn định lại, và với $h = 0.042$ (màu đen), dao động với biên độ tăng dần. (b) Phương pháp Euler ẩn với $h = 0.1$ và $h = 0.3$: cả hai đi theo nghiệm, với sai số giảm khi $h$ giảm.
:::

Phép lặp điểm bất động thất bại trên cùng bài toán này. Với $h = 0.1$, ta có $hL = 5$, và các phép thử của chương trình Go thấy rằng phép lặp tăng vượt quá $10^{10}$ sau 30 lần lặp. Với $h = 0.01$, $hL = 0.5$, nó hội tụ, nhưng khi đó phương pháp Euler hiện với bước này cũng ổn định. Phương pháp Newton giải mỗi bước của @eq:osm-stiff-example trong một lần lặp, vì $f$ afin theo $y$.

Một bài toán như thế này, trong đó sự ổn định của các phương pháp hiện đòi hỏi một bước nhỏ hơn nhiều so với độ chính xác đòi hỏi, được gọi là cứng. Hằng số Lipschitz lớn đến từ một sự suy giảm nhanh, chứ không từ sự thay đổi nhanh của nghiệm. Chương 12 làm chính xác điều này và chỉ ra những phương pháp nào ổn định với mọi bước.

::: check chk:osm-implicit
1. Thực hiện một bước Euler ẩn với $h = 0.5$ cho $y' = -y$, $y(0) = 1$, và một bước hình thang. So sánh với $e^{-0.5}$.
2. Với $h$ nào thì phép lặp điểm bất động cho bước Euler ẩn của $y' = -1000 y$ hội tụ?
3. Vì sao phương pháp Newton cho bước Euler ẩn của $y' = A y$ hội tụ sau một lần lặp?
:::
