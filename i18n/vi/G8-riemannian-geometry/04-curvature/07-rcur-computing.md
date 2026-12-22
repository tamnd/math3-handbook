---
title: "Tính độ cong"
source: content/G8-riemannian-geometry/04-curvature/07-rcur-computing.md
source_hash: "215ad5e8"
translator: agent
reviewed_by: ""
---

## Phương trình cấu trúc thứ hai

::: theorem thm:rcur-cartan-second (Phương trình cấu trúc thứ hai)
Cho $(e_i)$ là một khung trực chuẩn với các dạng đối ngẫu $\theta^i$ và các dạng liên thông $\omega^i_j$. Các dạng
$$ \Omega^i_j = d\omega^i_j + \omega^i_k \wedge \omega^k_j $$ {#eq:rcur-cartan-second}
thỏa mãn $\Omega^i_j(X, Y) = \langle R(X, Y) e_j, e_i \rangle$, $\Omega^i_j = -\Omega^j_i$ và $\Omega^i_j \wedge \theta^j = 0$. Nói riêng, $K(e_i, e_j) = \Omega^i_j(e_i, e_j)$ với $i \ne j$.
:::

::: proof
Khẳng định thứ nhất là @thm:lcc-structure cho $\nabla$ trên $TM$, và khẳng định thứ hai là phần 1 của @prop:rcur-symmetries. Đạo hàm của $d\theta = -\omega \wedge \theta$ là
$$ 0 = -d\omega \wedge \theta + \omega \wedge d\theta = -d\omega \wedge \theta - \omega \wedge \omega \wedge \theta = -\Omega \wedge \theta . $$
Đặt $X = e_i$ và $Y = e_j$ trong khẳng định thứ nhất để được $K(e_i, e_j)$.
:::

Phương trình $\Omega \wedge \theta = 0$ là đồng nhất thức Bianchi thứ nhất. Phương pháp là: chọn một khung, tìm $\omega$ từ phương trình cấu trúc thứ nhất (@thm:lcc-cartan-first), rồi lấy đạo hàm.

## Tích cong

::: proposition prop:rcur-warped (Độ cong của một tích cong)
Cho $g = dr^2 + f(r)^2 g_N$ trên $I \times N$, trong đó $f > 0$ và $N$ có số chiều $n - 1$. Với các vectơ trực chuẩn $X, Y$ tiếp xúc với $N$,
$$ K(\partial_r, X) = -\frac{f''}{f} , \qquad K(X, Y) = \frac{K_N - f'^2}{f^2} , $$ {#eq:rcur-warped}
trong đó $K_N$ là độ cong của mặt phẳng của $X, Y$ trong $(N, g_N)$. Hơn nữa, $\operatorname{Ric}(\partial_r, X) = 0$ và
$$ \operatorname{Ric}(\partial_r, \partial_r) = -(n-1) \frac{f''}{f} , \qquad \operatorname{Ric} = \operatorname{Ric}_N - \big( f f'' + (n-2) f'^2 \big) g_N \quad \text{trên } TN . $$ {#eq:rcur-warped-ricci}
:::

::: proof
Cho $\hat{\theta}^i$ là một khung trực chuẩn gồm các $1$-dạng của $N$, với các dạng liên thông $\hat{\omega}^i_j$ và các dạng độ cong $\hat{\Omega}^i_j$. Đặt $\theta^0 = dr$ và $\theta^i = f \, \hat{\theta}^i$. Khi đó $d\theta^i = f' \, dr \wedge \hat{\theta}^i - \hat{\omega}^i_j \wedge \theta^j$. Vậy phương trình cấu trúc thứ nhất đúng với
$$ \omega^i_0 = f' \, \hat{\theta}^i = -\omega^0_i , \qquad \omega^i_j = \hat{\omega}^i_j . $$
Bây giờ @eq:rcur-cartan-second cho
$$ \Omega^i_0 = f'' \, dr \wedge \hat{\theta}^i + f' \big( d\hat{\theta}^i + \hat{\omega}^i_j \wedge \hat{\theta}^j \big) = -\frac{f''}{f} \, \theta^i \wedge \theta^0 , \qquad \Omega^i_j = \hat{\Omega}^i_j - f'^2 \, \hat{\theta}^i \wedge \hat{\theta}^j . $$
Tính giá trị của các dạng này trên khung. Một vectơ có độ dài $1$ đối với $g$ bằng $\frac{1}{f}$ lần một vectơ có độ dài $1$ đối với $g_N$, nên $\hat{\Omega}^i_j(e_i, e_j) = K_N / f^2$. Với $\operatorname{Ric}$, lấy các tổng @eq:rcur-averages. Các dạng $\Omega^i_j$ không có số hạng nào chứa $\theta^0$, nên $\operatorname{Ric}(\partial_r, e_j) = \sum_i \Omega^i_j(e_i, \partial_r) = 0$.
:::

Với $N = S^{n-1}$, các hàm $f = \sin r$, $r$ và $\sinh r$ cho $K = 1$, $0$ và $-1$ với cả hai loại mặt phẳng, như trong @ex:rcur-models.

::: example ex:rcur-tanh (Một không gian kết thúc như một mặt trụ)
Cho $f = \tanh r$ và $N = S^2$. Khi đó $g$ là một mêtric trơn trên $\mathbb{R}^3$, vì $f$ lẻ với $f'(0) = 1$ (Mục 1.3). Với $s = 1/\cosh r$, ta có $f' = s^2$ và $f'' = -2 s^2 \tanh r$. Vậy $K(\partial_r, X) = 2 s^2$ và $K(X, Y) = (1 - s^4)/\tanh^2 r = 1 + s^2$. Tại $r = 0$, cả hai bằng $2$. Khi $r \to \infty$, chúng tiến về $0$ và $1$, các giá trị của $S^2 \times \mathbb{R}$ (@fig:rcur-warped).
:::

::: figure fig:rcur-warped {fig=g8-rcur-warped width=1.0}
Mêtric $dr^2 + \tanh^2 r \, ds^2$ của @ex:rcur-tanh. (a) Hàm biên dạng $f = \tanh r$, cùng các hàm biên dạng $r$ và $\sin r$ của $\mathbb{R}^3$ và $S^3$ (nét đứt). (b) Độ cong $-f''/f$ của các mặt phẳng chứa $\partial_r$, và độ cong $(1 - f'^2)/f^2$ của các mặt phẳng tiếp xúc với các mặt cầu.
:::

## Phép đổi bảo giác

::: proposition prop:rcur-conformal (Phép đổi bảo giác)
Cho $g' = e^{2u} g$, và đặt $B = -\operatorname{Hess} u + du \otimes du - \frac{1}{2} |du|^2 g$. Khi đó, xét như các dạng $4$-tuyến tính,
$$ R' = e^{2u} ( R + B \odot g ) . $$ {#eq:rcur-conformal}
Vậy nếu $X, Y$ trực chuẩn đối với $g$, thì mặt phẳng của chúng có $K' = e^{-2u} \big( K + B(X, X) + B(Y, Y) \big)$. Với $n = 2$, đây là $K' = e^{-2u} (K - \Delta u)$. Với $n \ge 3$, các dạng Weyl thỏa mãn $W' = e^{2u} W$.
:::

::: proof
Đặt $G = \operatorname{grad} u$ và $A(Y, Z) = (Yu) Z + (Zu) Y - \langle Y, Z \rangle G$. Khi đó $\nabla' = \nabla + A$ theo @eq:lcc-conformal. Lấy các trường với $X, Y$ giao hoán và với $\nabla X = \nabla Y = \nabla Z = 0$ tại $p$. Tại $p$,
$$ R'(X, Y)Z - R(X, Y) Z = (\nabla_X A)(Y, Z) - (\nabla_Y A)(X, Z) + A(X, A(Y, Z)) - A(Y, A(X, Z)) . $$
Ta ghép với $W$. Đặt $h = \operatorname{Hess} u$. Trong hai số hạng đầu, $h(X, Y) Z$ triệt tiêu, và phần còn lại là
$$ h(X, Z) \langle Y, W \rangle - h(Y, Z) \langle X, W \rangle - \langle Y, Z \rangle h(X, W) + \langle X, Z \rangle h(Y, W) = -(h \odot g)(X, Y, Z, W) . $$
Trong hai số hạng cuối, $A(Y, Z) u = 2 (Yu)(Zu) - \langle Y, Z \rangle |G|^2$. Các số hạng đối xứng theo $X, Y$ triệt tiêu. Phần còn lại, ghép với $W$, là $\big( du \otimes du - \frac{1}{2} |du|^2 g \big) \odot g$, vì nó là
$$ (Yu)(Zu) X - (Xu)(Zu) Y + \big( (Xu) \langle Y, Z \rangle - (Yu) \langle X, Z \rangle \big) G - |G|^2 \big( \langle Y, Z \rangle X - \langle X, Z \rangle Y \big) . $$
Thừa số $e^{2u}$ trong @eq:rcur-conformal đến từ $\langle \cdot, W \rangle' = e^{2u} \langle \cdot, W \rangle$.

Với $K'$, chia $R'(X, Y, Y, X)$ cho $e^{4u}$. Với $n = 2$, tổng $B(X, X) + B(Y, Y)$ là $-\Delta u + |du|^2 - |du|^2$. Với $n \ge 3$, viết $R = P \odot g + W$. Khi đó $R' = (P + B) \odot g' + e^{2u} W$, và dạng cuối cùng có dạng Ricci bằng $0$. Theo tính duy nhất trong @prop:rcur-decomposition, nó là $W'$.
:::

Vậy một mêtric có số chiều $n \ge 4$ với $W \ne 0$ không có bản đồ nào mà trong đó $g_{ij} = e^{2u} \delta_{ij}$.

::: example ex:rcur-half-space (Nửa không gian)
Trên $x_n > 0$, cho $g$ là mêtric phẳng và $u = -\log x_n$. Khi đó $\operatorname{Hess} u = du \otimes du = x_n^{-2} dx_n^2$ và $|du|^2 = x_n^{-2}$. Vậy $B = -\frac{1}{2} x_n^{-2} g = -\frac{1}{2} g'$ và $R' = -\frac{1}{2} \, g' \odot g'$. Đây là độ cong hằng $-1$.
:::

## Một chương trình

Một jet cấp $2$ chứa giá trị, các đạo hàm cấp một và các đạo hàm cấp hai của một hàm tại một điểm. Quy tắc tích cho biết cách nhân các jet. Nếu bạn tính công thức của $g_{ij}$ trên các jet của các tọa độ, thì bạn được mọi đạo hàm trong @eq:rcur-chart, không có sai số nào ngoài sai số làm tròn.

::: algorithm alg:rcur-riemann (Tensor độ cong của một mêtric)
Đầu vào: một mêtric $g$ trên các jet cấp $2$ và một điểm $x$.

1. Tính $g$ tại các jet của các tọa độ $x^1, \dots, x^n$.
2. Tính ma trận nghịch đảo $(g^{mp})$ của ma trận các giá trị.
3. Trả về các số @eq:rcur-chart, với các đạo hàm đọc từ các jet.
:::

```go file=examples/G8/curvature/curvature.go region=riemann

// Riemann returns the metric h at the point x, its inverse, and the tensor R[i][j][k][l] = <R(d_i, d_j)d_k, d_l>.
func Riemann(g Metric, x []float64) (h, inv [][]float64, R [][][][]float64) {
    n, a := len(x), g(Vars(x))
    h = values(a)
    inv = inverse(h)
    // low is <nabla_{d_i} d_j, d_l>, the Christoffel symbol with the upper index lowered
    low := func(l, i, j int) float64 { return (a[j][l].D[i] + a[i][l].D[j] - a[i][j].D[l]) / 2 }
    R = tensor(n)
    each(n, func(i, j, k, l int) {
        s := (a[j][l].H[i][k] + a[i][k].H[j][l] - a[j][k].H[i][l] - a[i][l].H[j][k]) / 2
        for m := range n {
            for p := range n {
                s += inv[m][p] * (low(m, i, k)*low(p, j, l) - low(m, j, k)*low(p, i, l))
            }
        }
        R[i][j][k][l] = s
    })
    return h, inv, R
}
```

Trong các phép thử, với $20$ mêtric ngẫu nhiên trong số chiều $4$, các tính đối xứng của @prop:rcur-symmetries đúng với sai số đến $2 \cdot 10^{-16}$. Ba mô hình cho $1$, $0$ và $-1$ với sai số đến $10^{-10}$. Các công thức của @prop:rcur-warped và @prop:rcur-conformal phù hợp với phép tính trực tiếp.

::: check chk:rcur-computing
1. Với những $f > 0$ nào thì $dr^2 + f(r)^2 ds^2$ trên $I \times S^{n-1}$ có $K(\partial_r, X) = 0$ với mọi $X$?
2. Tính độ cong của $e^{2u}(dx^2 + dy^2)$ với $u = x^2 + y^2$.
3. Vì sao $S^2 \times S^2$ không có bản đồ nào với $g_{ij} = e^{2u} \delta_{ij}$?
:::
