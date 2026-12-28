---
title: "Đọc một đa tạp từ đa diện của nó"
source: content/G16-symplectic-geometry/07-convexity-toric/08-delz-reading.md
source_hash: "1d4a3b83"
translator: agent
reviewed_by: ""
---

Đa diện biết toàn bộ đa tạp toric. Theo @thm:delz-uniqueness, ta có thể dùng các bản đồ và các công thức của $M_\Delta$ cho mỗi đa tạp toric $M$ có ảnh $\Delta$. Các pháp tuyến $\nu_i$ và các hàm $s_i$ là các pháp tuyến và các hàm của @lem:delz-facets.

## Thể tích

::: theorem thm:delz-volume (Thể tích) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega, \mu)$ là một đa tạp symplectic toric có số chiều $2n$ với ảnh $\Delta$, và cho $g$ là một hàm liên tục trên $\Delta$. Khi đó
$$ \int_M (g \circ \mu)\,\frac{\omega^n}{n!} = \int_\Delta g(a)\,da . $$ {#eq:delz-volume}
Nói riêng, thể tích của $M$ là thể tích Euclid của $\Delta$.
:::

::: proof
Trong một bản đồ tại đỉnh, $\mu^{-1}(\partial\Delta)$ là một hợp của các không gian con $z_j = 0$, nên nó có độ đo $0$. Trên phần còn lại, @cor:delz-angle-coordinates cho $\omega^n/n! = dt_1 \wedge da_1 \wedge \dots \wedge dt_n \wedge da_n$. Tích phân trên $T^n$ là $1$, và @thm:fubini-box cho điều khẳng định.
:::

Với $\mathbb{C}P^n$ mà đường thẳng có diện tích $c$, ảnh là một đơn hình có thể tích $c^n/n!$, phù hợp với @exr:darb-volume-cpn.

## Các số Betti

::: proposition prop:delz-euler (Đặc trưng Euler) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Với một đa tạp symplectic toric $M$ có ảnh $\Delta$, các số Betti là hữu hạn, $b_1(M) = 0$, và $\chi(M)$ là số các đỉnh của $\Delta$.
:::

::: proof
*Các mảnh.* Với một đỉnh $v$, cho $I_v$ là tập các $i$ với $s_i(v) = 0$. Với $J \subseteq I_v$ cho $U_J = \{a \in \Delta : s_i(a) > 0 \text{ với } i \notin J\}$, và $M_J = \mu^{-1}(U_J)$. Cho $k = n - \lvert J\rvert$. Ta khẳng định rằng $M_J$ tương đương đồng luân trơn với một xuyến $T^k$.

Trong bản đồ $\Psi_v$, tập $M_J$ gồm các $z \in B_v$ với $z_j \ne 0$ với $j \in I_v \setminus J$. Ở gần $v$ có một điểm $a_* \in U_J$ với $s_j(a_*) = 0$ với mọi $j \in J$. Với $a \in U_J$ và $0 \le \tau \le 1$ cho $a_\tau = (1 - \tau)^2a + (1 - (1 - \tau)^2)a_*$. Nó nằm trong $U_J$, và $s_j(a_\tau) = (1 - \tau)^2s_j(a)$ với $j \in J$. Với $a = \mu(z)$, các ánh xạ
$$ z_j \mapsto (1 - \tau)z_j \quad (j \in J) , \qquad z_j \mapsto \sqrt{s_j(a_\tau)/\pi}\,\frac{z_j}{\lvert z_j\rvert} \quad (j \in I_v \setminus J) $$
trơn theo $z$ và $\tau$. Chúng xác định một phép đồng luân từ ánh xạ đồng nhất của $M_J$ đến một ánh xạ lên xuyến phía trên $a_*$, và tất cả chúng giữ cố định xuyến này. Điều này chứng minh khẳng định. Ta dùng @thm:drc-homotopy-invariance và công thức Künneth @eq:drc-kunneth, mà G4 phát biểu không kèm chứng minh. Chúng cho $b_i(M_J) = \binom ki$ và $\chi(M_J) = \sum_i (-1)^i\binom ki$. Vậy $\chi(M_J) = 0$ với $\lvert J\rvert < n$, và $\chi(M_J) = 1$ với $J = I_v$.

*Các tổng.* Cho $J_1, \dots, J_m$ là các tập thuộc loại này, và cho các tập có $n$ phần tử trong số đó khác nhau. Ta chứng tỏ rằng hợp của các $M_{J_i}$ có các số Betti hữu hạn. Đặc trưng Euler của nó là số các $J_i$ có $n$ phần tử. Với $m = 1$ ta đã biết điều này. Cho $A$ là hợp ứng với $J_1, \dots, J_{m - 1}$. Vì $M_J \cap M_{J'} = M_{J \cap J'}$, tập $A \cap M_{J_m}$ là hợp ứng với các tập $J_i \cap J_m$ với $i < m$. Tất cả chúng có ít hơn $n$ phần tử. Theo giả thiết quy nạp, các số Betti của nó là hữu hạn và đặc trưng Euler của nó là $0$. Trong dãy khớp của @thm:drc-mayer-vietoris, tổng đan dấu của các số chiều là $0$. Vậy $\chi(A \cup M_{J_m}) = \chi(A) + \chi(M_{J_m})$, và mọi số Betti là hữu hạn.

Mỗi $a \in \Delta$ nằm trong $U_{I_v}$ với một đỉnh $v$ nào đó, theo chứng minh của @lem:delz-facets. Vậy $M$ là hợp của các $M_{I_v}$. Các đỉnh khác nhau có các tập $I_v$ khác nhau, và khẳng định thứ hai được suy ra.

*Số $b_1$.* Cho $\alpha$ là một $1$-dạng đóng trên $M$. Trên $M_{I_v}$ nó có một nguyên hàm $h_v$. Mọi tập $M_{I_v}$ chứa $\mu^{-1}(\Delta^\circ)$. Chọn các hằng số sao cho mọi $h_v$ bằng $0$ tại một điểm của tập này. Giao của $M_{I_v}$ và $M_{I_{v'}}$ là liên thông, nên $h_v = h_{v'}$ trên đó. Các $h_v$ lập thành một hàm $h$ trên $M$ với $dh = \alpha$.
:::

Với $n = 2$, @exr:delz-second-betti suy ra rằng $b_2(M) = d - 2$ với một đa giác có $d$ cạnh. Một đa tạp có $b_1 \ne 0$, như $T^4$, không bao giờ là toric.

## Các cạnh là các mặt cầu

::: proposition prop:delz-edges (Các cạnh) {lean="none: Mathlib has no symplectic manifolds"}
Cho $E$ là một cạnh của $\Delta$ với các đầu mút $v$ và $v + \ell u$, trong đó $u \in \mathbb{Z}^n$ nguyên thủy và $\ell > 0$. Khi đó $\mu^{-1}(E)$ là một mặt cầu symplectic nhúng có diện tích $\ell$.
:::

Ta gọi $\ell$ là *độ dài theo dàn* của $E$.

::: proof
Trong bản đồ tại $v$, ta đánh số các trọng sao cho $u_1 = u$. Khi đó $\mu^{-1}(E)$ được cho bởi $z_2 = \dots = z_n = 0$. Điều tương tự đúng ở đầu kia. Vậy $\mu^{-1}(E)$ là một mặt symplectic nhúng compact, và nó liên thông. Xuyến tác động lên nó với trọng $u$ tại $v$. Vậy một đường tròn $K \subseteq T^n$ với $T^n = K \times \ker u$ tác động trung thành. Ánh xạ mômen của nó là tọa độ trên $E$ bằng $0$ tại $v$ và bằng $\ell$ tại đầu kia, sai khác một hằng số. Vậy mặt này là một đa tạp toric có ảnh $[0, \ell]$. Theo @thm:delz-uniqueness, nó là mặt cầu có diện tích $\ell$.
:::

## Các góc và các phép nổ

::: proposition prop:delz-corner (Cắt một góc) {lean="none: Mathlib has no symplectic manifolds"}
Cho $v$ là một đỉnh của $\Delta$ với các pháp tuyến $\nu_1, \dots, \nu_n$, và cho $c > 0$ nhỏ hơn các độ dài theo dàn của mọi cạnh tại $v$. Khi đó bản đồ $\Psi_v$ được xác định ở gần hình cầu đóng $\pi\lvert z\rvert^2 \le c$. Phép nổ của $M$ có cỡ $c$ dọc theo hình cầu này là một đa tạp symplectic toric có ảnh
$$ \Delta_c = \{ a \in \Delta : s_1(a) + \dots + s_n(a) \ge c \} . $$ {#eq:delz-cut-corner}
:::

::: proof
Hình cầu nằm phía trên đơn hình có các đỉnh $v, v + cu_1, \dots, v + cu_n$. Các điểm này nằm trong tập lồi $U_v$, vì $c$ nhỏ hơn độ dài của các cạnh. Vậy đơn hình nằm trong $U_v$. Vì $U_v$ mở trong $\Delta$, một hình cầu đóng lớn hơn một chút cũng nằm trong $B_v$.

Trên phép cắt của hình cầu tại $c$, xuyến tác động bởi tác động của nó trên $z$, vì tác động này giao hoán với đường tròn. Hàm $v + \pi\sum_j \lvert z_j\rvert^2u_j$ được xác định trên phép cắt và là một ánh xạ mômen. Phép nhúng @eq:redu-cut-map của lớp vỏ giữ nguyên tác động và hàm này. Vậy phép nổ có một tác động của $T^n$ với một ánh xạ mômen. Ảnh là $\Delta$ bỏ đi các điểm mà ở đó $\sum_j s_j < c$. Phép nổ compact và liên thông, và tác động là trung thành.
:::

Vậy $\Delta_c$ là một đa diện Delzant, theo @prop:delz-image. Mặt tối đa mới có pháp tuyến $\nu_1 + \dots + \nu_n$. Theo @thm:delz-uniqueness, phép nổ là $M_{\Delta_c}$. Đa diện mất thể tích $c^n/n!$, như trong @prop:redu-blow-up-volume. Với $n = 2$, cạnh mới có độ dài theo dàn $c$, và hai cạnh tại $v$ mất độ dài $c$.

::: example ex:delz-hexagon (Ba góc)
Cắt ba góc của tam giác $(0, 0)$, $(3, 0)$, $(0, 3)$ với $c = 1$. Kết quả là lục giác có các đỉnh $(1, 0)$, $(2, 0)$, $(2, 1)$, $(1, 2)$, $(0, 2)$, $(0, 1)$. Diện tích của nó là $\frac92 - 3 \cdot \frac12 = 3$. Đa tạp là $\mathbb{C}P^2$ được nổ tại ba điểm. Nó có $\chi = 6$ và $b_2 = 4$, và sáu cạnh là các mặt cầu có diện tích $1$.
:::

## Các số tự giao

Cho $n = 2$, và cho $S$ là một mặt compact có định hướng trong $M$. Ta định hướng $M$ bởi $\omega^2$. Theo @prop:drc-poincare-duality, có một $2$-dạng đóng $\tau$ với $\int_M \tau \wedge \beta = \int_S \beta$ với mỗi $2$-dạng đóng $\beta$, và lớp của nó là duy nhất. G4 phát biểu tính đối ngẫu này không kèm chứng minh. *Số tự giao* của $S$ là số $S \cdot S = \int_S \tau$.

::: proposition prop:delz-self-intersection (Các số tự giao của các cạnh) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Cho $\nu_1, \dots, \nu_d$ là các pháp tuyến của một đa giác Delzant theo thứ tự ngược chiều kim đồng hồ, với các chỉ số modulo $d$. Khi đó $\nu_{i - 1} + \nu_{i + 1} = -e_i\nu_i$ với một số nguyên $e_i$. Mặt cầu $S_i$ phía trên cạnh thứ $i$, với định hướng của $\omega$, có số tự giao $e_i$.
:::

::: proof
Các vectơ $\nu_{i - 1}, \nu_i$ là một cơ sở với định thức $1$, và $\nu_i, \nu_{i + 1}$ cũng vậy. Do đó $\det(\nu_{i - 1} + \nu_{i + 1}, \nu_i) = 0$, và $e_i$ tồn tại. Bằng một ánh xạ trong $GL_2(\mathbb{Z})$ với định thức $1$ và một phép tịnh tiến, ta được $\nu_i = (0, 1)$ và cạnh từ $(0, 0)$ đến $(\ell, 0)$. Khi đó $\nu_{i - 1} = (1, p)$ và $\nu_{i + 1} = (-1, q)$ với $p + q = -e_i$.

Ở gần đỉnh $(0, 0)$, viết $t = \tau_{i - 1}\nu_{i - 1} + \tau_i\nu_i$. Khi đó $d\tau_i = dt_2 - p\,dt_1$, và trong bản đồ tại đỉnh, $\tau_i$ là góc của $z_i$. Vậy dạng này trơn ở nơi $z_i \ne 0$. Tại đỉnh kia $d\tau_i = dt_2 + q\,dt_1$. Cho $w$ là một hàm trơn trên $\mathbb{R}$ bằng $-p$ ở gần $(-\infty, 0]$ và bằng $q$ ở gần $[\ell, \infty)$. Cho $\rho$ là một hàm cắt bằng $1$ ở gần $0$ và bằng $0$ trên $[\varepsilon, \infty)$ với một $\varepsilon$ nhỏ. Dạng
$$ \gamma = \rho(a_2)\bigl( dt_2 + w(a_1)\,dt_1 \bigr) $$
trơn trên $M \setminus S_i$. Ở gần $S_i$ ta có $d\gamma = w'(a_1)\,da_1 \wedge dt_1$, và $w' = 0$ ở gần các đỉnh. Vậy $\tau = d\gamma$ mở rộng được thành một dạng đóng trơn trên $M$.

Cho $\beta$ là một $2$-dạng đóng. Định hướng của $M$ là định hướng của $dt_1 \wedge da_1 \wedge dt_2 \wedge da_2$. Theo định lý Stokes trên tập $a_2 \ge r$
$$ \int_M \tau \wedge \beta = \lim_{r \to 0} \int_{\{a_2 = r\}} \gamma \wedge \beta = \int_{S_i} \beta , $$
trong đó mức $a_2 = r$ được định hướng bởi $dt_1 \wedge da_1 \wedge dt_2$. Trong giới hạn, các đường tròn của $t_2$ co lại thành các điểm của $S_i$. Chỉ còn lại tích phân của $dt_2$ trên các đường tròn này, và nó bằng $1$. Định hướng của $S_i$ là định hướng của $dt_1 \wedge da_1$, tức là $\omega$. Vậy
$$ S_i \cdot S_i = \int_{S_i} w'(a_1)\,da_1 \wedge dt_1 = -\int_0^\ell w'(a_1)\,da_1 = -(q + p) = e_i . $$
:::

Một đường thẳng trong $\mathbb{C}P^2$ có $e = 1$, vì $(1, 0) + (-1, -1) = -(0, 1)$. Một cạnh đến từ một lần cắt có các pháp tuyến $\nu_1$, $\nu_1 + \nu_2$, $\nu_2$ quanh nó, nên $e = -1$. Nếu ta cắt một đầu của một cạnh, thì $e$ của nó giảm đi $1$. Trong lục giác của @ex:delz-hexagon, cả sáu mặt cầu có $e = 1 - 2 = -1$. Với $100$ đa giác ngẫu nhiên, chương trình dưới đây xác nhận $\sum_i e_i = 12 - 3d$ (@exr:delz-twelve).

```go file=examples/G16/toric/toric.go region=selfint
// SelfIntersections returns the numbers e[i] with nu[i-1] + nu[i+1] = -e[i] nu[i].
func SelfIntersections(p []Vec) []int {
    nu, d := Normals(p), len(p)
    e := make([]int, d)
    for i := range nu {
        // det(nu[i-1], nu[i+1]) = -e[i] det(nu[i-1], nu[i]), and the last factor is 1
        e[i] = -Det(nu[(i+d-1)%d], nu[(i+1)%d])
    }
    return e
}
```

## Các hình thang của Hirzebruch

Với $a, b > 0$ và một số nguyên $k \ge 0$ cho
$$ \Delta_{a, b, k} = \{ (x, y) : 0 \le x \le b , \ 0 \le y \le a + k(b - x) \} . $$ {#eq:delz-trapezoid}
Đây là một **hình thang Hirzebruch**, và @fig:delz-trapezoids cho thấy bốn hình thang như vậy. Cạnh trên có hệ số góc $-k$. Các pháp tuyến là $(0, 1)$, $(-1, 0)$, $(-k, -1)$, $(1, 0)$, và điều kiện đúng tại mọi đỉnh. Đa tạp là *mặt Hirzebruch* loại $k$ với một dạng symplectic.

::: figure fig:delz-trapezoids {fig=g16-delz-trapezoids width=0.98}
Các hình thang $\Delta_{a, b, k}$ với $a = b = 1$. (a) $k = 0$. (b) $k = 1$. (c) $k = 2$. (d) $k = 3$. Các số ở các cạnh là các số tự giao.
:::

::: example ex:delz-trapezoid (Hình thang với hệ số góc $-2$)
Cho $k = 2$. Diện tích là $ab + b^2$. Các trọng và các mặt cầu như sau.

| Đỉnh | Các trọng | Cạnh | Diện tích của mặt cầu | Số tự giao |
| --- | --- | --- | --- | --- |
| $(0, 0)$ | $(1, 0)$, $(0, 1)$ | dưới | $b$ | $0$ |
| $(b, 0)$ | $(-1, 0)$, $(0, 1)$ | phải | $a$ | $-2$ |
| $(b, a)$ | $(-1, 2)$, $(0, -1)$ | trên | $b$ | $0$ |
| $(0, a + 2b)$ | $(1, -2)$, $(0, -1)$ | trái | $a + 2b$ | $2$ |

Với cạnh phải, hai cạnh kề cho $(0, 1) + (-2, -1) = (-2, 0) = 2 \cdot (-1, 0)$, nên $e = -2$. Tổng của bốn số là $0 = 12 - 3 \cdot 4$. Cạnh trên có độ dài Euclid $b\sqrt5$, nhưng độ dài theo dàn của nó là $b$.
:::

Với $k = 0$, đa tạp là $S^2 \times S^2$. Với $k = 1$, hình thang là tam giác $(0, 0)$, $(a + b, 0)$, $(0, a + b)$ có một góc được cắt với cỡ $a$. Vậy đa tạp là $\mathbb{C}P^2$ được nổ tại một điểm. Ta phát biểu mà không chứng minh điều xảy ra với $k$ lớn hơn. Nếu $k \ge 2$, thì các đa tạp của $\Delta_{a, b, k}$ và $\Delta_{a + b, b, k - 2}$ vi phôi symplectic với nhau, nhưng không vi phôi symplectic nào tôn trọng các tác động, vì các đa giác không phải là ảnh tịnh tiến của nhau [@karshonkesslerpinsonnault2007]. Vậy với $k$ chẵn, đa tạp vi phôi với $S^2 \times S^2$, và với $k$ lẻ, nó vi phôi với phép nổ của $\mathbb{C}P^2$. Với các tác động của đường tròn trên các đa tạp symplectic compact có số chiều $4$, Karshon đã đưa ra một phân loại [@karshon1999].

::: check chk:delz-reading
1. Tìm thể tích, $\chi$ và $b_2$ của đa tạp có hình chữ nhật $[0, 1] \times [0, 2]$ làm ảnh.
2. Một mặt cầu có số tự giao $1$ và diện tích $3$ là cạnh của một đa giác. Ta cắt một đầu của nó với $c = 1$. Diện tích mới và số tự giao mới của nó là bao nhiêu?
3. Vì sao $T^4$ với dạng chuẩn không có tác động trung thành nào của $T^2$ với một ánh xạ mômen?
:::
