---
title: Tích phân của các dạng
source: content/G4-manifolds/09-integration-stokes/04-stk-integration.md
source_hash: "92d88150"
translator: agent
reviewed_by: ""
---

Chương 8 đã kéo lùi dạng $\eta = x \, dy$ trên đường tròn đơn vị bởi $c(t) = (\cos t, \sin t)$ và tìm được $c^*\eta = \cos^2 t \, dt$, có tích phân trên một chu kỳ bằng $\pi$. Số đó không phụ thuộc vào cách tham số hóa, miễn là tham số hóa chạy ngược chiều kim đồng hồ. Nếu nó chạy cùng chiều kim đồng hồ, số đó bằng $-\pi$. Trong mục này, tích phân của một dạng bậc cao nhất trên một đa tạp định hướng được định nghĩa theo cách này, từng bản đồ một, rồi được dán lại bằng một phân hoạch đơn vị.

## Trong một bản đồ

Trên một tập mở $U$ của $\mathbb{R}^n$ hoặc của $\mathbb{H}^n$, một $n$-dạng có dạng $\omega = f \, dx^1 \wedge \dots \wedge dx^n$ với một hàm $f$. Nếu $\omega$ có giá compact, đặt $\int_U \omega = \int_U f$, tích phân của N2. Cho $G \colon U' \to U$ là một vi phôi. Khi đó $G^*\omega = (f \circ G) \det(dG) \, dy^1 \wedge \dots \wedge dy^n$ theo @prop:dfm-top-pullback, còn @thm:change-of-variables có thừa số $|\det dG|$. Vậy
$$ \int_{U'} G^*\omega = \pm \int_U \omega , $$ {#eq:stk-change-sign}
với dấu $+$ nếu $\det dG > 0$ trên $U'$ và dấu $-$ nếu $\det dG < 0$ trên $U'$. Tích phân của một dạng là tích phân của một hàm kèm theo một dấu ghi lại định hướng. Với đường tròn, bản đồ $t \mapsto c(t)$ và bản đồ $t \mapsto c(-t)$ cho $\pi$ và $-\pi$.

## Trên một đa tạp

::: definition def:stk-integral (Tích phân của một dạng) {lean="none: Mathlib không có tích phân của một dạng vi phân trên một đa tạp"}
Cho $M$ là một đa tạp định hướng có số chiều $n$, có biên hoặc không có biên, và cho $\omega$ là một $n$-dạng trên $M$ có giá compact.

1. Nếu $\operatorname{supp} \omega$ nằm trong miền xác định $U$ của một bản đồ $x$ dương hoặc âm, với dấu $\epsilon = \pm 1$, thì $\int_M \omega = \epsilon \int_{x(U)} (x^{-1})^*\omega$.
2. Trong trường hợp tổng quát, lấy một tập bản đồ $\{(U_\alpha, x_\alpha)\}$ gồm các bản đồ dương hoặc âm và một phân hoạch đơn vị $\{\rho_\alpha\}$ với $\operatorname{supp} \rho_\alpha \subseteq U_\alpha$, và đặt
$$ \int_M \omega = \sum_\alpha \int_M \rho_\alpha \, \omega . $$ {#eq:stk-integral-sum}

Số này là **tích phân của dạng vi phân** $\omega$ trên $M$. Khi $n = 0$, $\int_M f$ là tổng của các $\pm f(p)$ trên các điểm, với dấu của chúng.
:::

Tổng trong @eq:stk-integral-sum là hữu hạn: tập compact $\operatorname{supp} \omega$ chỉ gặp hữu hạn giá của các $\rho_\alpha$, vì các giá này tạo thành một họ hữu hạn địa phương. Theo phần 1, mỗi số hạng là một tích phân trong một bản đồ. @fig:stk-partition-integral vẽ tổng này cho dạng diện tích của $S^2$ và hai bản đồ chiếu nổi.

::: theorem thm:stk-integral-well-defined (Tích phân xác định tốt) {lean="none: phát biểu dùng tích phân của một dạng trên một đa tạp, mà thư viện này chưa định nghĩa"}
Tích phân của @def:stk-integral không phụ thuộc vào cách chọn các bản đồ và phân hoạch đơn vị. Nó tuyến tính theo $\omega$, và $\int_{-M} \omega = -\int_M \omega$. Nếu $F \colon N \to M$ là một vi phôi bảo toàn định hướng, thì $\int_N F^*\omega = \int_M \omega$. Nếu $\omega$ là một bội không âm của một dạng thể tích dương, thì $\int_M \omega \ge 0$, và $\int_M \omega > 0$ nếu bội số đó dương tại một điểm nào đó.
:::

::: proof
Trong phần 1 của định nghĩa, cho $y$ là một bản đồ thứ hai trên $V \supseteq \operatorname{supp} \omega$, với dấu $\epsilon'$. Ánh xạ chuyển $G = x \circ y^{-1}$ có $\det dG$ mang dấu $\epsilon \epsilon'$, và $(y^{-1})^*\omega = G^*(x^{-1})^*\omega$ trên $y(U \cap V)$. Cả hai dạng đều có giá nằm trong các ảnh của $U \cap V$, nên @eq:stk-change-sign với dấu $\epsilon \epsilon'$ cho $\epsilon' \int (y^{-1})^*\omega = \epsilon \int (x^{-1})^*\omega$.

Cho $\{\sigma_\beta\}$ là một phân hoạch đơn vị thứ hai ứng với một tập bản đồ thứ hai như vậy. Mỗi tích $\rho_\alpha \sigma_\beta \omega$ có giá compact nằm trong một bản đồ của mỗi tập bản đồ, và chỉ có hữu hạn tích khác $0$. Theo phần 1 và tính tuyến tính trong một bản đồ,
$$ \sum_\alpha \int_M \rho_\alpha \omega = \sum_\alpha \sum_\beta \int_M \rho_\alpha \sigma_\beta \omega = \sum_\beta \int_M \sigma_\beta \omega . $$
Tính tuyến tính suy ra từ tính tuyến tính trong mỗi bản đồ. Một bản đồ dương của $M$ là một bản đồ âm của $-M$, và ngược lại, nên mỗi dấu $\epsilon$ đổi, và mỗi số hạng cũng đổi dấu. Nếu $F$ bảo toàn định hướng, thì $x \circ F$ là một bản đồ của $N$ có cùng dấu với $x$, với mỗi bản đồ $x$ của $M$. Các hàm $\rho_\alpha \circ F$ tạo thành một phân hoạch đơn vị ứng với các bản đồ này. Tích phân trong các bản đồ $x \circ F$ của $F^*(\rho_\alpha \omega)$ và tích phân trong $x$ của $\rho_\alpha \omega$ là cùng một tích phân. Cuối cùng, trong một bản đồ có dấu $\epsilon$, một bội không âm của một dạng thể tích dương có hệ số $f$ với $\epsilon f \ge 0$. Nếu bội số đó dương tại $p$, lấy $\alpha$ với $\rho_\alpha(p) > 0$. Số hạng của $\rho_\alpha \omega$ là tích phân của một hàm liên tục $\epsilon \rho_\alpha f \ge 0$ dương trên một tập mở, nên số hạng này dương.
:::

## Các tập có độ đo không

Tọa độ cầu phủ mặt cầu trừ một nửa đường tròn đóng. Một bản đồ không cần phủ toàn bộ, miễn là phần nó bỏ sót đủ mỏng. Một tập đóng $K \subseteq M$ có độ đo không nếu $x(K \cap U)$ có độ đo không trong mỗi bản đồ $(U, x)$, chẳng hạn một mảnh compact của một đa tạp con có số chiều thấp hơn.

::: lemma lem:stk-null-sets (Các bản đồ bỏ sót một tập có độ đo không) {lean="none: phát biểu dùng tích phân của một dạng trên một đa tạp, mà thư viện này chưa định nghĩa"}
Cho $(U, x)$ là một bản đồ dương của một đa tạp định hướng $M$ sao cho $K = M \setminus U$ có độ đo không. Khi đó $\int_M \omega = \int_{x(U)} (x^{-1})^*\omega$ với mỗi $n$-dạng $\omega$ có giá compact, trong đó vế phải có thể là một tích phân suy rộng hội tụ tuyệt đối.
:::

::: proof
Lấy tổng @eq:stk-integral-sum. Trong mỗi bản đồ $x_\alpha$, tập $x_\alpha(K \cap U_\alpha)$ có độ đo không, nên số hạng $\int_M \rho_\alpha \omega$ là tích phân trên ảnh của $U_\alpha \setminus K = U_\alpha \cap U$. Trên $U_\alpha \cap U$, ta đổi sang bản đồ $x$ theo @eq:stk-change-sign. Khi đó tổng các số hạng là tích phân trên $x(U)$ của $(x^{-1})^*(\sum_\alpha \rho_\alpha \omega) = (x^{-1})^*\omega$.
:::

::: proposition prop:stk-sphere-area (Diện tích mặt cầu) {lean="none: phát biểu dùng tích phân của một dạng trên một đa tạp, mà thư viện này chưa định nghĩa"}
Dạng diện tích $\omega$ của $S^2$ (@eq:dfm-area-form) có $\int_{S^2} \omega = 4\pi$ với định hướng hướng ra ngoài.
:::

::: proof
Bản đồ cầu $(\varphi, \theta) \in (0, \pi) \times (0, 2\pi)$ là dương, và nó bỏ sót một nửa đường tròn đóng, tập này có độ đo không. Trong bản đồ đó, $\omega = \sin\varphi \, d\varphi \wedge d\theta$ (@eq:dfm-area-spherical). Theo @lem:stk-null-sets,
$$ \int_{S^2} \omega = \int_0^{2\pi} \int_0^\pi \sin\varphi \, d\varphi \, d\theta = 2\pi \cdot 2 = 4\pi . $$
:::

Bản đồ $\varphi_N$ cho cùng số đó nhưng tốn công hơn. Nó chỉ bỏ sót cực bắc, nó là bản đồ âm, và @eq:dfm-area-stereo cho $\int_{S^2} \omega = -\int_{\mathbb{R}^2} \big(-4(1 + u^2 + v^2)^{-2}\big) \, du \, dv = 2\pi \int_0^\infty 4 r (1 + r^2)^{-2} \, dr = 4\pi$.

::: figure fig:stk-partition-integral {fig=g4-stk-partition-integral width=1.0}
Tích phân dưới dạng tổng trên các bản đồ. (a) Mặt cầu với hàm $\rho_N$ của phân hoạch đơn vị, bằng $1$ bên dưới $z = -1/2$ và bằng $0$ bên trên $z = 1/2$, được vẽ bằng độ đậm của màu tô. (b) Độ lớn của hàm dưới dấu tích phân của $\rho_N \omega$ trong bản đồ $\varphi_N$, được vẽ bằng độ đậm của màu tô, có giá nằm trong đĩa $u^2 + v^2 \le 3$. (c) Cùng hàm dưới dấu tích phân đó nhân với $r$, theo $r = \sqrt{u^2 + v^2}$. Diện tích dưới đường cong bằng $1$, nên phần của $\rho_N \omega$ bằng $2\pi$. Phần của $\rho_S \omega$ trong $\varphi_S$ cũng bằng như vậy nhờ phép đối xứng $z \mapsto -z$, và tổng bằng $4\pi$.
:::

::: proposition prop:stk-torus-area (Diện tích mặt xuyến) {lean="none: phát biểu dùng tích phân của một dạng trên một đa tạp, mà thư viện này chưa định nghĩa"}
Cho $T$ là mặt xuyến tròn xoay với các bán kính $R > r > 0$, ảnh của $\psi(u, v) = \big((R + r\cos v)\cos u, \ (R + r\cos v)\sin u, \ r\sin v\big)$, với pháp tuyến hướng ra ngoài $N$. Dạng diện tích của nó $\mu = (i_N \, dx \wedge dy \wedge dz)|_T$ có $\int_T \mu = 4\pi^2 R r$.
:::

::: proof
Các đạo hàm riêng cho $\psi_u \times \psi_v = r(R + r\cos v) N$ với $R + r\cos v > 0$. Vậy $\psi^*\mu = \det(N, \psi_u, \psi_v) \, du \wedge dv = N \cdot (\psi_u \times \psi_v) \, du \wedge dv = r(R + r\cos v) \, du \wedge dv$, và bản đồ trên $(0, 2\pi)^2$ là dương. Nó bỏ sót hai đường tròn. Theo @lem:stk-null-sets, $\int_T \mu = \int_0^{2\pi}\!\int_0^{2\pi} r(R + r\cos v) \, du \, dv = 4\pi^2 R r$.
:::

## Tích phân trên các đa tạp con

Một $k$-dạng $\omega$ trên một đa tạp $N$ có thể được lấy tích phân trên một đa tạp con định hướng compact $k$ chiều $S \subseteq N$, có biên hoặc không có biên: đặt $\int_S \omega = \int_S \iota^*\omega$ với phép bao hàm $\iota$. Với một đường cong trong $\mathbb{R}^n$, đây là tích phân đường của N2, và với một mặt trong $\mathbb{R}^3$, đây là thông lượng của N2, vì cả hai đều là tích phân của một kéo lùi trong một bản đồ dương. Với dạng góc $d\theta$ của @prop:dfm-angle-form, bản đồ $c(t)$ trên $(0, 2\pi)$ bỏ sót một điểm và kéo lùi $d\theta$ thành $dt$, nên
$$ \int_{S^1} d\theta = 2\pi . $$ {#eq:stk-angle-integral}
Mặt xuyến $T^2$ với dạng $d\theta \wedge d\varphi$ của các góc của nó cho $\int_{T^2} d\theta \wedge d\varphi = 4\pi^2$ theo cùng cách đó.

## Tính tích phân bằng máy tính

Các bản đồ và một phân hoạch đơn vị cũng cho một phương pháp tính toán. Mỗi số hạng của @eq:stk-integral-sum là tích phân của một hàm trơn có giá compact trong $\mathbb{R}^n$, và một công thức cầu phương tính tích phân đó tốt.

::: algorithm alg:stk-integrate (Tích phân của một 2-dạng trên $S^2$ bằng các bản đồ)
Đầu vào: một trường vectơ $F$ trên $\mathbb{R}^3$, đại diện cho $2$-dạng $\Phi_F = F_1 \, dy \wedge dz + F_2 \, dz \wedge dx + F_3 \, dx \wedge dy$; số đoạn con và số nút Gauss-Legendre.

1. Đặt $\rho_S = h(z + 1/2)$ và $\rho_N = 1 - \rho_S$, với hàm bậc thang trơn $h$ của @eq:pou-step trên $[0, 1]$. Khi đó $\rho_N$ triệt tiêu khi $z \ge 1/2$, và $\rho_S$ triệt tiêu khi $z \le -1/2$.
2. Trong bản đồ $\varphi_N$, giá của $\rho_N$ là đĩa $u^2 + v^2 \le 3$. Lấy tích phân của $\rho_N \, F(\psi) \cdot (\psi_u \times \psi_v)$ trên đĩa đó theo tọa độ cực, trong đó $\psi = \varphi_N^{-1}$, rồi nhân với dấu $-1$ của bản đồ.
3. Làm tương tự với $\rho_S$ trong bản đồ $\varphi_S$, với dấu $+1$.

Đầu ra: hai phần và tổng của chúng, $\int_{S^2} \Phi_F$.
:::

```go file=examples/G4/integrate/integrate.go region=chart
// ChartPart is the integral of rho * Phi_F over S^2 in the chart from the pole s, where rho is the function of the
// partition of unity that vanishes near that pole. The support lies in the disc u^2 + v^2 <= 3, which the
// computation covers in polar coordinates. The sign of the chart is applied.
func ChartPart(F Field, s float64, m, n int) float64 {
    rho := func(p Vec) float64 {
        if s > 0 {
            return 1 - RhoSouth(p)
        }
        return RhoSouth(p)
    }
    sg := StereoSign(s)
    return sg * Quad2(func(r, t float64) float64 {
        u, v := r*math.Cos(t), r*math.Sin(t)
        p, pu, pv := Stereo(s, u, v)
        return rho(p) * F(p).Dot(Cross(pu, pv)) * r
    }, 0, math.Sqrt(3), 0, 2*math.Pi, m, n)
}

// SphereIntegral is the integral of Phi_F over S^2 with the outward orientation, as the sum of the two chart parts
// (alg:stk-integrate). It returns the total and the parts from the north and the south charts.
func SphereIntegral(F Field, m, n int) (total, north, south float64) {
    north, south = ChartPart(F, 1, m, n), ChartPart(F, -1, m, n)
    return north + south, north, south
}
```

Với $F(p) = p$, $\Phi_F$ thu hẹp thành dạng diện tích, và chương trình trả về hai phần $2\pi$ và $2\pi$ cùng tổng $4\pi$ với sai số $10^{-10}$. Với $F = \operatorname{curl} G$, trong đó $G$ là một trường đa thức ngẫu nhiên, tổng bằng $0$ với sai số $10^{-10}$, như @sec:stk-stokes dự đoán. Mặt xuyến của @prop:stk-torus-area chỉ cần một bản đồ, và chương trình trả về $4\pi^2 R r$.

::: check chk:stk-integration
1. Tính $\int_{S^1} (x \, dy - y \, dx)$ với bản đồ $c(t)$, rồi với bản đồ cùng chiều kim đồng hồ $c(-t)$.
2. Cho $\omega = dx \wedge dy$ trên đĩa đơn vị với định hướng chuẩn, và $G(r, t) = (r\cos t, r\sin t)$ trên $(0, 1) \times (0, 2\pi)$. Dùng @eq:stk-change-sign và @lem:stk-null-sets để tìm $\int \omega$.
3. Vì sao định nghĩa cần $\omega$ có giá compact? Cho một dạng trên $\mathbb{R}$ mà với nó tổng @eq:stk-integral-sum có vô hạn số hạng khác $0$.
:::
