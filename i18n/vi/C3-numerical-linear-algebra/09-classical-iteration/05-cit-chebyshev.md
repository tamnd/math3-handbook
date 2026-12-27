---
title: Tăng tốc Chebyshev
source: content/C3-numerical-linear-algebra/09-classical-iteration/05-cit-chebyshev.md
source_hash: "5ad1eae7"
translator: agent
reviewed_by: ""
---

Trong mục này $A$ đối xứng và các trị riêng của nó nằm trong một khoảng $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$ với $0 < \lambda_{\mathrm{lo}} < \lambda_{\mathrm{hi}}$. Ta viết $\kappa = \lambda_{\mathrm{hi}}/\lambda_{\mathrm{lo}}$.

## Phép lặp Richardson

::: definition def:cit-richardson (Phép lặp Richardson)
**Phép lặp Richardson** với bước $\alpha > 0$ là $x_{k+1} = x_k + \alpha (b - A x_k)$. Ma trận lặp của nó là $I - \alpha A$.
:::

::: lean def:cit-richardson
:::

C1 đã gặp phương pháp này trong @ex:itm-richardson. Nó là phép tách $M = \alpha^{-1} I$. Mỗi bước tốn một phép nhân với $A$.

::: algorithm alg:cit-richardson (Một bước Richardson)
1. $r \leftarrow b - A x$
2. $x \leftarrow x + \alpha r$
:::

```go file=examples/C3/classical/classical.go region=richardson
r := Residual(A, b, x)
for i := range x {
    x[i] += alpha * r[i]
}
```

::: proposition prop:cit-richardson-optimal (Bước tốt nhất)
Bán kính phổ của $I - \alpha A$ là $\max(\lvert 1 - \alpha \lambda_{\min} \rvert, \lvert 1 - \alpha \lambda_{\max} \rvert)$. Nó nhỏ nhất khi $\alpha = 2/(\lambda_{\min} + \lambda_{\max})$, và khi đó nó bằng $(\kappa - 1)/(\kappa + 1)$, với $\kappa$ ứng với khoảng $[\lambda_{\min}, \lambda_{\max}]$.
:::

::: proof
Các trị riêng $1 - \alpha \lambda$ nằm giữa $1 - \alpha \lambda_{\max}$ và $1 - \alpha \lambda_{\min}$. Với $\alpha \le 2/(\lambda_{\min} + \lambda_{\max})$, giá trị tuyệt đối lớn hơn là $1 - \alpha \lambda_{\min}$, giảm theo $\alpha$. Với $\alpha$ lớn hơn, nó là $\alpha \lambda_{\max} - 1$, giá trị này tăng. Điều này cho giá trị của $\alpha$, và $1 - \alpha \lambda_{\min} = (\lambda_{\max} - \lambda_{\min}) / (\lambda_{\max} + \lambda_{\min})$.
:::

::: lean prop:cit-richardson-optimal
:::

@fig:cit-richardson cho thấy ba bước $\alpha$ với lưới $7 \times 7$.

::: figure fig:cit-richardson {fig=c3-cit-richardson width=0.85}
49 trị riêng của $I - \alpha A$ cho ma trận 5 điểm của lưới $7 \times 7$, có các trị riêng lấp đầy $[0.304, 7.696]$. Với $\alpha = 0.15$, bán kính là 0.954. Bước tốt nhất $\alpha = 0.25$ đặt tâm của tập tại 0 và cho 0.924. Với $\alpha = 0.28$, bán kính là 1.155, và phép lặp phân kỳ.
:::

Với bài toán mẫu, $\kappa \approx 4/(\pi h)^{2}$, nên bước Richardson tốt nhất chậm như Jacobi. Thật ra ở đây hai phương pháp là một, vì $D = 4I$.

## Tăng tốc bằng đa thức

Mọi phương pháp tạo $x_{k+1}$ từ $x_0$ và các phần dư $r_0, \dots, r_k$ bằng các tổ hợp tuyến tính cố định đều có sai số $e_k = x_k - x^{*} = p_k(A) e_0$, với một đa thức $p_k$ bậc không quá $k$ và $p_k(0) = 1$. Với Richardson, $p_k(\lambda) = (1 - \alpha \lambda)^{k}$. Vì $A$ đối xứng,
$$ \lVert e_k \rVert_2 \le \max_{\lambda_{\mathrm{lo}} \le \lambda \le \lambda_{\mathrm{hi}}} \lvert p_k(\lambda) \rvert \, \lVert e_0 \rVert_2 . $$
Vậy ta muốn đa thức với $p(0) = 1$ nhỏ nhất trên $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$. Ánh xạ $y(\lambda) = (\lambda_{\mathrm{hi}} + \lambda_{\mathrm{lo}} - 2\lambda)/(\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}})$ biến $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$ lên $[-1, 1]$ và biến 0 thành $\sigma = (\lambda_{\mathrm{hi}} + \lambda_{\mathrm{lo}})/(\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}}) > 1$. Theo tính chất cực tiểu của đa thức Chebyshev (@thm:bap-chebyshev-minimal, @exr:cit-chebyshev-optimal), lựa chọn tốt nhất là
$$ p_k(\lambda) = \frac{T_k(y(\lambda))}{T_k(\sigma)} , \qquad \max_{\lambda_{\mathrm{lo}} \le \lambda \le \lambda_{\mathrm{hi}}} \lvert p_k(\lambda) \rvert = \frac{1}{T_k(\sigma)} . $$ {#eq:cit-chebyshev-p}
@fig:cit-chebyshev so sánh đa thức này với năm bước Richardson.

::: figure fig:cit-chebyshev {fig=c3-cit-chebyshev width=0.8}
Hai đa thức bậc 5 với $p(0) = 1$ trên khoảng $[1, 9]$ (tô bóng). Năm bước Richardson với bước tốt nhất $1/5$ cho $(1 - t/5)^{5}$, đạt 0.328 về giá trị tuyệt đối tại $t = 9$. Đa thức Chebyshev đã đổi tỉ lệ $T_5((10 - 2t)/8)/T_5(5/4)$ không vượt quá $1/T_5(5/4) = 1/16.015625 = 0.0624$ trên khoảng đó.
:::

## Phép lặp Chebyshev

Các đa thức $p_k$ không tạo thành một tích của các nhân tử cố định, nhưng chúng thỏa một hệ thức truy hồi ba số hạng. Điều đó cho một phép lặp với hai vectơ.

::: definition def:cit-chebyshev-iteration (Phép lặp Chebyshev)
Đặt $\gamma = 2/(\lambda_{\mathrm{lo}} + \lambda_{\mathrm{hi}})$ và $\sigma = (\lambda_{\mathrm{hi}} + \lambda_{\mathrm{lo}})/(\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}})$. **Phép lặp Chebyshev** là $x_1 = x_0 + \gamma r_0$ và
$$ x_{k+1} = \omega_{k+1} \bigl( x_k + \gamma r_k - x_{k-1} \bigr) + x_{k-1} , \qquad k \ge 1 , $$
trong đó $r_k = b - A x_k$, $\omega_2 = 1/\bigl( 1 - 1/(2\sigma^{2}) \bigr)$ và $\omega_{k+1} = 1/\bigl( 1 - \omega_k/(4\sigma^{2}) \bigr)$.
:::

::: lean def:cit-chebyshev-iteration
:::

::: theorem thm:cit-chebyshev-semi (Phép bán lặp Chebyshev) {lean="none: cận cần chuẩn 2 của p_k(A) qua một cơ sở riêng trực chuẩn của A, và Mathlib chỉ có chuẩn 2 của ma trận như một instance có phạm vi, không có cận này"}
Phép lặp Chebyshev có $e_k = p_k(A) e_0$ với $p_k$ lấy từ @eq:cit-chebyshev-p. Vậy
$$ \lVert e_k \rVert_2 \le \frac{\lVert e_0 \rVert_2}{T_k(\sigma)} \le 2 \Bigl( \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \Bigr)^{k} \lVert e_0 \rVert_2 . $$
:::

::: proof
Đặt $c_k = T_k(\sigma)$, nên $c_{k+1} = 2\sigma c_k - c_{k-1}$. Lưu ý rằng $y(\lambda) = \sigma (1 - \gamma \lambda)$. Hệ thức truy hồi $T_{k+1}(y) = 2y T_k(y) - T_{k-1}(y)$ (@def:bap-chebyshev-t), chia cho $c_{k+1}$, cho
$$ p_{k+1}(\lambda) = \frac{2\sigma c_k}{c_{k+1}} (1 - \gamma \lambda) p_k(\lambda) - \frac{c_{k-1}}{c_{k+1}} p_{k-1}(\lambda) . $$
Đặt $\omega_{k+1} = 2\sigma c_k / c_{k+1}$. Khi đó $c_{k-1}/c_{k+1} = \omega_{k+1} - 1$, nên
$$ p_{k+1}(\lambda) = \omega_{k+1} \bigl( p_k(\lambda) - \gamma \lambda p_k(\lambda) - p_{k-1}(\lambda) \bigr) + p_{k-1}(\lambda) . $$
Vì $r_k = -A e_k$, các sai số của @def:cit-chebyshev-iteration thỏa cùng hệ thức truy hồi với $A$ thay cho $\lambda$. Chúng cũng bắt đầu với $p_0 = 1$ và $p_1(\lambda) = 1 - \gamma \lambda = y(\lambda)/\sigma$. Các tham số khớp nhau: $\omega_2 = 2\sigma^{2}/(2\sigma^{2} - 1)$, và từ $c_{k-1}/c_k = \omega_k / (2\sigma)$,
$$ \omega_{k+1} = \frac{2\sigma c_k}{2\sigma c_k - c_{k-1}} = \frac{1}{1 - \omega_k/(4\sigma^{2})} . $$
Với cận, @eq:bap-chebyshev-outside cho $T_k(\sigma) \ge \frac{1}{2} (\sigma + \sqrt{\sigma^{2} - 1})^{k}$, và $\sigma + \sqrt{\sigma^{2} - 1} = (\sqrt{\kappa} + 1)/(\sqrt{\kappa} - 1)$, như trong chứng minh của @thm:itm-cg-chebyshev.
:::

Trên $[1, 9]$ ta có $\sigma = 5/4$, $\kappa = 9$, và tốc độ $1/(\sigma + \sqrt{\sigma^{2} - 1}) = 1/2$ mỗi bước, so với $(\kappa - 1)/(\kappa + 1) = 0.8$ của Richardson. Số bước giảm từ bậc $\kappa$ xuống bậc $\sqrt{\kappa}$.

::: algorithm alg:cit-chebyshev (Phép lặp Chebyshev với một bộ tiền điều kiện $M$)
1. $\gamma \leftarrow 2/(\lambda_{\mathrm{lo}} + \lambda_{\mathrm{hi}})$, $\sigma \leftarrow (\lambda_{\mathrm{hi}} + \lambda_{\mathrm{lo}})/(\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}})$, $x_{\mathrm{old}} \leftarrow x$
2. với $k = 1, 2, \dots$
3. | $z \leftarrow M^{-1} (b - A x)$
4. | nếu $k = 1$, $\omega \leftarrow 1$; nếu $k = 2$, $\omega \leftarrow 1/(1 - 1/(2\sigma^{2}))$; nếu không, $\omega \leftarrow 1/(1 - \omega/(4\sigma^{2}))$
5. | $(x_{\mathrm{old}}, x) \leftarrow (x, \ \omega (x + \gamma z - x_{\mathrm{old}}) + x_{\mathrm{old}})$
:::

```go file=examples/C3/classical/classical.go region=chebyshev
gamma := 2 / (lo + hi)
sigma := (hi + lo) / (hi - lo)
old, x := make([]float64, n), make([]float64, n)
omega := 1.0
for k := 1; k <= maxit; k++ {
    r := Residual(A, b, x)
    if k > 1 {
        hist = append(hist, Norm(r)/nb)
        if hist[len(hist)-1] <= tol {
            return x, k - 1, hist
        }
    }
    z := prec(r)
    switch k {
    case 1:
        omega = 1
    case 2:
        omega = 1 / (1 - 1/(2*sigma*sigma))
    default:
        omega = 1 / (1 - omega/(4*sigma*sigma))
    }
    for i := range x {
        next := omega*(x[i]+gamma*z[i]-old[i]) + old[i]
        old[i], x[i] = x[i], next
    }
}
```

Với một bộ tiền điều kiện $M$, phép lặp làm việc trên $M^{-1} A$, và $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$ phải chứa các trị riêng của $M^{-1} A$. Với Jacobi, $M = D$ và $M^{-1} A = I - G_J$. Khi $G_J$ có phổ thực trong $[-\rho_J, \rho_J]$, ta lấy $\lambda_{\mathrm{lo}} = 1 - \rho_J$ và $\lambda_{\mathrm{hi}} = 1 + \rho_J$, nên $\gamma = 1$ và $\sigma = 1/\rho_J$.

Từ $\omega_2$ trở đi, các tham số $\omega_k$ giảm dần tới điểm bất động của $\omega = 1/(1 - \omega/(4\sigma^{2}))$, đó là $2/(1 + \sqrt{1 - \rho_J^{2}}) = \omega_{\mathrm{opt}}$ của @eq:cit-omega-opt (@exr:cit-chebyshev-omegas). Tốc độ mỗi bước là $1/(\sigma + \sqrt{\sigma^{2} - 1}) = \rho_J / (1 + \sqrt{1 - \rho_J^{2}})$, và nó bằng $\sqrt{\omega_{\mathrm{opt}} - 1}$. Đây là tốc độ Chebyshev 0.9063 trong bảng của @sec:cit-opening. Tăng tốc Chebyshev cho Jacobi chậm hơn SOR khoảng 2 lần về số bước. Nhưng nó không cần thứ tự nào, mọi bước đều song song, và nó dùng được cho mọi phép tách đối xứng với một khoảng đã biết.

Phương pháp cần hai đầu mút $\lambda_{\mathrm{lo}}$ và $\lambda_{\mathrm{hi}}$. Một $\lambda_{\mathrm{hi}}$ kém có thể làm nó phân kỳ, và một $\lambda_{\mathrm{lo}}$ kém làm nó chậm. Phương pháp gradient liên hợp của Chương 12 đạt cùng tốc độ mà không cần biết khoảng, và C1 đã chứng minh cận của nó bằng cùng đa thức đó (@thm:itm-cg-chebyshev).

::: check chk:cit-chebyshev
1. Bước Richardson tốt nhất với một ma trận đối xứng có các trị riêng lấp đầy $[2, 10]$, trong đó có 2 và 10, là gì, và tốc độ của nó là bao nhiêu?
2. Với cùng khoảng đó, $\sigma$ và tốc độ Chebyshev mỗi bước là bao nhiêu?
3. Vì sao phép lặp Chebyshev cần hai vectơ trước đó còn Richardson chỉ cần một?
:::
