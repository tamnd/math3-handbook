---
title: Các định lý cổ điển
source: content/G4-manifolds/09-integration-stokes/06-stk-classical.md
source_hash: "ead24427"
translator: agent
reviewed_by: ""
---

Lấy bán cầu trên $H$ của $S^2$ với pháp tuyến hướng ra ngoài, và trường $\mathbf{F} = (-y, x, 0)$, trường này quay quanh trục $z$. Rot của nó là $(0, 0, 2)$. Thông lượng của rot qua $H$ là $\iint_H 2 N_z \, dA$, và $N_z \, dA$ là diện tích bóng của $H$ trên mặt phẳng $xy$, nên thông lượng bằng $2\pi$. Dọc xích đạo, chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống, $\mathbf{F} \cdot d\mathbf{r} = (\sin^2 t + \cos^2 t) \, dt$, và tích phân đường cũng bằng $2\pi$. Đây là định lý Stokes của N2, và mục này chứng tỏ rằng nó là @thm:stk-stokes, cũng như các định lý của Green và Gauss.

## Bảng đối chiếu

Trên một tập mở của $\mathbb{R}^3$, Chương 8 đã cho một trường vectơ $\mathbf{F}$ ứng với $1$-dạng $\omega_{\mathbf{F}} = F_1 \, dx + F_2 \, dy + F_3 \, dz$ và $2$-dạng $\Phi_{\mathbf{F}} = i_{\mathbf{F}} \, \mathrm{vol}$, và cho một hàm $g$ ứng với $3$-dạng $g \, \mathrm{vol}$. Khi đó $d$ là gradient, rot và độ phân kỳ (@prop:dfm-grad-curl-div). Tích phân của các dạng này là các tích phân của giải tích vectơ.

::: lemma lem:stk-dictionary (Tích phân đường và thông lượng) {lean="none: phát biểu dùng tích phân của một dạng trên một đa tạp, mà thư viện này chưa định nghĩa"}
1. Với một đường cong compact đã định hướng $C$ có vectơ tiếp tuyến đơn vị $\mathbf{T}$, $\int_C \omega_{\mathbf{F}} = \int_C \mathbf{F} \cdot \mathbf{T} \, ds$.
2. Với một mặt compact đã định hướng $S$ có pháp tuyến đơn vị $\mathbf{N}$ của định hướng của nó, $\iota^*\Phi_{\mathbf{F}} = (\mathbf{F} \cdot \mathbf{N}) \, dA$, trong đó $dA = \iota^*(i_{\mathbf{N}} \mathrm{vol})$ là dạng diện tích. Vậy $\int_S \Phi_{\mathbf{F}} = \iint_S \mathbf{F} \cdot \mathbf{N} \, dA$, tức thông lượng.
:::

::: proof
1. Trong một bản đồ dương $c(t)$, $c^*\omega_{\mathbf{F}} = \mathbf{F}(c) \cdot c' \, dt$, với $c' = |c'| \mathbf{T}$, và $|c'| \, dt$ là độ dài cung.
2. Tại $p \in S$, viết $\mathbf{F} = (\mathbf{F} \cdot \mathbf{N}) \mathbf{N} + \mathbf{T}$ với $\mathbf{T} \in T_pS$. Với $v, w \in T_pS$, $(i_{\mathbf{T}} \mathrm{vol})(v, w) = \det(\mathbf{T}, v, w) = 0$, vì ba vectơ của một mặt phẳng là phụ thuộc tuyến tính. Vậy $\iota^*\Phi_{\mathbf{F}} = (\mathbf{F} \cdot \mathbf{N}) \, \iota^*(i_{\mathbf{N}} \mathrm{vol})$. Dạng $\iota^*(i_{\mathbf{N}}\mathrm{vol})$ là dạng diện tích của @prop:stk-level-set-orientable, và trong một bản đồ dương $\psi$ nó là $|\psi_u \times \psi_v| \, du \wedge dv$, tức phần tử diện tích của N2.
:::

## Ba định lý

Một miền compact có biên trơn trong $\mathbb{R}^n$ là một tập compact $D$ đồng thời là một $n$-đa tạp có biên trong $\mathbb{R}^n$, chẳng hạn một quả cầu đóng, một hình vành khăn hoặc một xuyến đặc. Nó mang định hướng của $\mathbb{R}^n$, và biên của nó là một siêu mặt compact. @fig:stk-classical đặt ba trường hợp cạnh nhau.

::: figure fig:stk-classical {fig=g4-stk-classical width=1.0}
Một định lý trong ba số chiều. (a) Một đường cong từ $a$ tới $b$, với $\int_C df = f(b) - f(a)$. (b) Một miền phẳng có một lỗ, với biên ngoài ngược chiều kim đồng hồ và biên trong cùng chiều kim đồng hồ, cho định lý Green. (c) Một miền đặc với pháp tuyến hướng ra ngoài trên biên của nó, cho định lý divergence. Trong mỗi ô, biên mang định hướng của @def:stk-boundary-orientation.
:::

::: proposition prop:stk-green (Định lý Green) {lean="none: Mathlib chỉ có định lý divergence cho các hình chữ nhật và các hình hộp"}
Cho $D \subseteq \mathbb{R}^2$ là một miền compact có biên trơn, và cho $P$ và $Q$ trơn gần $D$. Khi đó
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dx \, dy , $$
trong đó $\partial D$ mang định hướng biên: mỗi đường cong biên chạy sao cho $D$ ở bên trái nó.
:::

::: proof
Áp dụng @thm:stk-stokes cho $\omega = P \, dx + Q \, dy$, với $d\omega = (Q_x - P_y) \, dx \wedge dy$. Tại một điểm biên với pháp tuyến hướng ra ngoài $N$, một vectơ tiếp xúc $v$ là dương nếu $(N, v)$ quay ngược chiều kim đồng hồ. Khi đó $v$ là $N$ quay một góc $\pi/2$ ngược chiều kim đồng hồ, vectơ này chỉ dọc theo biên với $D$ ở bên trái.
:::

Đây là @thm:green-general của N2 cho các biên trơn: đường cong ngoài chạy ngược chiều kim đồng hồ và các đường cong trong chạy cùng chiều kim đồng hồ, như trong @fig:stk-boundary.

::: proposition prop:stk-gauss (Định lý divergence của Gauss) {lean="none: Mathlib chỉ có định lý divergence cho các hình chữ nhật và các hình hộp"}
Cho $D \subseteq \mathbb{R}^3$ là một miền compact có biên trơn, với pháp tuyến đơn vị hướng ra ngoài $\mathbf{N}$, và cho $\mathbf{F}$ là một trường vectơ trơn gần $D$. Khi đó
$$ \iiint_D \operatorname{div} \mathbf{F} \, dV = \iint_{\partial D} \mathbf{F} \cdot \mathbf{N} \, dA . $$ {#eq:stk-gauss}
:::

::: proof
Áp dụng @thm:stk-stokes cho $\Phi_{\mathbf{F}}$, với $d\Phi_{\mathbf{F}} = (\operatorname{div} \mathbf{F}) \, \mathrm{vol}$. Định hướng biên đặt pháp tuyến hướng ra ngoài lên đầu, nên nó là định hướng của $\partial D$ cho bởi $\mathbf{N}$, và @lem:stk-dictionary biến $\int_{\partial D} \Phi_{\mathbf{F}}$ thành thông lượng.
:::

Điều này cho lại @thm:gauss-general của N2 với các biên trơn. Các miền có cạnh, như hình lập phương, là các đa tạp có góc, như trong @sec:stk-stokes.

::: proposition prop:stk-classical-stokes (Định lý Stokes cho mặt) {lean="none: chứng minh cần định lý Stokes trên đa tạp, mà Mathlib không có"}
Cho $S \subseteq \mathbb{R}^3$ là một mặt compact đã định hướng có biên, với pháp tuyến đơn vị $\mathbf{N}$ của định hướng của nó, và cho $\mathbf{F}$ là một trường vectơ trơn gần $S$. Khi đó
$$ \iint_S (\operatorname{curl} \mathbf{F}) \cdot \mathbf{N} \, dA = \int_{\partial S} \mathbf{F} \cdot \mathbf{T} \, ds , $$
trong đó $\mathbf{T}$ là vectơ tiếp tuyến đơn vị của định hướng biên: $\mathbf{N} \times \mathbf{T}$ chỉ vào trong $S$.
:::

::: proof
Áp dụng @thm:stk-stokes cho $\iota^*\omega_{\mathbf{F}}$ trên $S$, với $d\omega_{\mathbf{F}} = \Phi_{\operatorname{curl} \mathbf{F}}$, và dùng @lem:stk-dictionary cho cả hai vế. Tại $p \in \partial S$, cho $\mathbf{n}$ là vectơ hướng ra ngoài của $S$, tiếp xúc với $S$. Khi đó $\mathbf{T}$ là dương nếu $(\mathbf{n}, \mathbf{T})$ là dương trong $T_pS$, tức là $\det(\mathbf{N}, \mathbf{n}, \mathbf{T}) > 0$, nên $\mathbf{T} = \mathbf{N} \times \mathbf{n}$. Khi đó $\mathbf{N} \times \mathbf{T} = -\mathbf{n}$ chỉ vào trong $S$.
:::

Đây là @thm:stokes-surface của N2, tức quy tắc bàn tay phải: đi dọc $\partial S$ với đầu hướng theo $\mathbf{N}$, thì $S$ nằm ở bên trái. Các định lý của Green, Gauss và Stokes cùng định lý cơ bản cho tích phân đường của gradient là một định lý duy nhất về các dạng.

## Hai vế bằng máy tính

::: algorithm alg:stk-stokes-check (Hai vế của định lý Stokes)
Đầu vào: một trường vectơ đa thức $\mathbf{F}$ trên $\mathbb{R}^3$; một miền: bán cầu trên, mặt bên của hình trụ $x^2 + y^2 = 1$, $0 \le z \le h$, hoặc xuyến đặc với các bán kính $R > r$.

1. Tính $\operatorname{curl} \mathbf{F}$ và $\operatorname{div} \mathbf{F}$ một cách chính xác, dưới dạng đa thức.
2. Vế trái: tích phân kéo lùi của $d\omega$ trong một bản đồ chỉ bỏ sót một tập có độ đo không (@lem:stk-null-sets). Với bán cầu và hình trụ, $d\omega_{\mathbf{F}} = \Phi_{\operatorname{curl} \mathbf{F}}$ trong bản đồ cầu và bản đồ trụ. Với xuyến đặc, $d\Phi_{\mathbf{F}} = (\operatorname{div} \mathbf{F}) \, \mathrm{vol}$ trong bản đồ $(\rho, u, v)$ với định thức Jacobi $\rho(R + \rho \cos v)$.
3. Vế phải: tích phân $\omega$ trên mỗi thành phần biên với định hướng biên của nó. Xích đạo chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống. Đường tròn đáy của hình trụ chạy ngược chiều kim đồng hồ và đường tròn đỉnh chạy cùng chiều kim đồng hồ. Với xuyến, lấy thông lượng của $\mathbf{F}$ với pháp tuyến hướng ra ngoài.

Đầu ra: cả hai vế, chúng trùng nhau tới sai số của phép cầu phương.
:::

```go file=examples/G4/integrate/integrate.go region=stokes
// HemisphereStokes returns both sides of Stokes's theorem for the 1-form F . dx on the upper hemisphere z >= 0 of
// S^2 with the outward normal (alg:stk-stokes-check): the integral of d(F . dx) = Phi_{curl F} over the hemisphere,
// in spherical coordinates, and the integral of F . dx along the equator run counterclockwise seen from above.
func HemisphereStokes(F PolyField, m, n int) (lhs, rhs float64) {
    G := F.Curl().Field()
    lhs = Quad2(func(phi, th float64) float64 {
        p := Vec{math.Sin(phi) * math.Cos(th), math.Sin(phi) * math.Sin(th), math.Cos(phi)}
        return G(p).Dot(p) * math.Sin(phi)
    }, 0, math.Pi/2, 0, 2*math.Pi, m, n)
    c, dc := circle(1, 0)
    rhs = LineIntegral(F.Field(), c, dc, 0, 2*math.Pi, m, n)
    return
}
```

Với ba trường ngẫu nhiên có các thành phần đa thức bậc không quá $4$, hai vế trùng nhau tới $10^{-10}$ trên cả ba miền, và cả trên xuyến bỏ đi một đĩa (@exr:stk-compute). Với trường $(-y, x, 0)$ trên bán cầu, cả hai vế đều bằng $2\pi$.

::: check chk:stk-classical
1. Dùng @prop:stk-gauss để tìm thông lượng của $\mathbf{F} = (x, y, z)$ qua mặt cầu đơn vị.
2. Trên mặt bên hình trụ của @alg:stk-stokes-check với pháp tuyến hướng ra ngoài, vì sao đường tròn đỉnh chạy cùng chiều kim đồng hồ khi nhìn từ trên xuống?
3. Tính $\iint_D dx \, dy$ với đĩa đơn vị $D$ từ tích phân biên của $\frac{1}{2}(x \, dy - y \, dx)$.
:::
