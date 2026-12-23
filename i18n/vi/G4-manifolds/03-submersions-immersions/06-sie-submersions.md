---
title: Phép ngập và ánh xạ Hopf
source: content/G4-manifolds/03-submersions-immersions/06-sie-submersions.md
source_hash: "c25d615d"
translator: agent
reviewed_by: ""
---

Một phép ngập $\pi \colon M \to N$ địa phương là một phép chiếu $(\mathbf{x}, \mathbf{y}) \mapsto \mathbf{x}$. Mục này rút ra ba hệ quả: lát cắt địa phương tồn tại, phép ngập là ánh xạ mở, và tính trơn của các ánh xạ đi ra từ $N$ có thể kiểm tra trên $M$. Sau đó mục này nghiên cứu ánh xạ Hopf $S^3 \to S^2$, một phép ngập có các thớ là đường tròn.

## Lát cắt địa phương

::: theorem thm:sie-submersion-sections (Lát cắt địa phương) {lean="none: chứng minh cần định lý hàm ngược cho đa tạp, mà Mathlib không có"}
Một ánh xạ trơn $\pi \colon M \to N$ là một phép ngập khi và chỉ khi mỗi điểm $p \in M$ nằm trong ảnh của một lát cắt địa phương trơn của $\pi$. Một lát cắt như vậy là một ánh xạ trơn $\sigma \colon V \to M$ trên một tập mở $V \ni \pi(p)$ với $\pi \circ \sigma = \mathrm{id}_V$ và $\sigma(\pi(p)) = p$.
:::

::: proof
Cho $\pi$ là một phép ngập và $p \in M$. Theo @cor:sie-local-forms, có các bản đồ $(U, \varphi)$ tại $p$ và $(V_0, \psi)$ tại $\pi(p)$, với $\pi(U) \subseteq V_0$, trong đó $\psi \circ \pi \circ \varphi^{-1}(\mathbf{x}, \mathbf{y}) = \mathbf{x}$, ở đây $\mathbf{x} \in \mathbb{R}^n$ và $\mathbf{y} \in \mathbb{R}^{m-n}$. Sau một phép tịnh tiến, $\varphi(p) = \mathbf{0}$. Thu nhỏ $U$ sao cho $\varphi(U) = A \times B$ là tích của các quả cầu mở tâm $\mathbf{0}$. Vì $\psi(\pi(p)) = \mathbf{0}$ nằm trong $A$, tập $V = \psi^{-1}(A)$ là một lân cận mở của $\pi(p)$. Đặt
$$ \sigma(q) = \varphi^{-1}\big( \psi(q), \mathbf{0} \big) , \qquad q \in V . $$
Ánh xạ này trơn, $\sigma(\pi(p)) = \varphi^{-1}(\mathbf{0}) = p$, và $\psi(\pi(\sigma(q))) = \psi(q)$, nên $\pi(\sigma(q)) = q$.

Ngược lại, cho $\sigma$ là một lát cắt địa phương với $\sigma(\pi(p)) = p$. Theo quy tắc dây chuyền, $d\pi_p \circ d\sigma_{\pi(p)} = \mathrm{id}$ trên $T_{\pi(p)}N$. Vậy $d\pi_p$ là toàn ánh.
:::

@fig:sie-section cho thấy một lát cắt địa phương của phép ngập $F(x, y) = x + y^2/4$ từ $\mathbb{R}^2$ lên $\mathbb{R}$. Lát cắt là một đường cong qua $p$ cắt mỗi đường mức gần $p$ đúng một lần.

::: figure fig:sie-section {fig=g4-sie-section width=1.0}
Một lát cắt địa phương. (a) Các đường mức $x + y^2/4 = c$ của phép ngập $F(x, y) = x + y^2/4$, và một đường cong $\sigma$ qua $p = (0.5, 1)$ cắt mỗi đường mức gần $p$ đúng một lần, với $F(\sigma(c)) = c$. (b) Miền xác định của $\sigma$, một khoảng quanh $F(p) = 0.75$.
:::

::: proposition prop:sie-open-map (Phép ngập là ánh xạ mở) {lean="none: chứng minh cần định lý về các lát cắt địa phương của một phép ngập, mà thư viện này chưa phát biểu"}
Một phép ngập $\pi \colon M \to N$ biến tập mở thành tập mở. Nếu $M$ compact, khác rỗng và $N$ liên thông thì một phép ngập $\pi \colon M \to N$ là toàn ánh, và $N$ compact.
:::

::: proof
Cho $W \subseteq M$ là một tập mở và $p \in W$. Lấy một lát cắt địa phương $\sigma \colon V \to M$ với $\sigma(\pi(p)) = p$. Tập $\sigma^{-1}(W)$ mở, chứa $\pi(p)$, và nằm trong $\pi(W)$, vì $q = \pi(\sigma(q))$ với $\sigma(q) \in W$. Vậy $\pi(W)$ mở. Nếu $M$ compact thì $\pi(M)$ compact, nên đóng trong không gian Hausdorff $N$, và nó cũng mở. Nếu $N$ liên thông và $M$ khác rỗng thì $\pi(M) = N$.
:::

Vậy không có phép ngập nào từ một đa tạp compact khác rỗng vào $\mathbb{R}^n$ với $n \ge 1$, vì $\mathbb{R}^n$ liên thông và không compact. Nói riêng, mỗi hàm trơn trên một đa tạp compact khác rỗng có một điểm tới hạn, điều này cũng suy ra từ sự tồn tại của giá trị lớn nhất.

## Ánh xạ đi ra từ một thương

Một phép ngập toàn ánh hoạt động giống một ánh xạ thương, và tính trơn của các ánh xạ đi ra từ đích của nó có thể kiểm tra ở tầng trên.

::: corollary cor:sie-characteristic (Ánh xạ trơn qua một phép ngập) {lean="none: chứng minh cần định lý về các lát cắt địa phương của một phép ngập, mà thư viện này chưa phát biểu"}
Cho $\pi \colon M \to N$ là một phép ngập toàn ánh và $P$ là một đa tạp.

1. Một ánh xạ $G \colon N \to P$ trơn khi và chỉ khi $G \circ \pi$ trơn.
2. Nếu $F \colon M \to P$ trơn và là hằng trên mỗi thớ $\pi^{-1}(q)$ thì có đúng một ánh xạ trơn $G \colon N \to P$ với $G \circ \pi = F$.
:::

::: proof
Nếu $G$ trơn thì $G \circ \pi$ cũng trơn. Ngược lại, cho $G \circ \pi$ trơn và $q \in N$. Vì $\pi$ là toàn ánh, $q = \pi(p)$ với một $p$ nào đó. Lấy một lát cắt địa phương $\sigma$ trên $V \ni q$. Trên $V$, $G = G \circ \pi \circ \sigma$, một hợp của các ánh xạ trơn. Vậy $G$ trơn gần mỗi điểm.

Với phần 2, định nghĩa $G(q) = F(p)$ với một $p$ bất kỳ có $\pi(p) = q$. Giá trị này không phụ thuộc vào cách chọn $p$, vì $F$ là hằng trên thớ, và $G \circ \pi = F$. Vì $\pi$ là toàn ánh, $G$ là ánh xạ duy nhất như vậy, và nó trơn theo phần 1.
:::

Ánh xạ thương $\pi \colon S^2 \to \mathbb{R}P^2$ là một phép ngập toàn ánh, vì nó là một vi phôi địa phương theo @prop:tgt-double-cover. Ánh xạ $F(x, y, z) = (x^2, y^2, z^2, xy, yz, zx)$ từ $S^2$ vào $\mathbb{R}^6$ nhận cùng một giá trị tại $\mathbf{p}$ và $-\mathbf{p}$. Theo @cor:sie-characteristic, nó cho một ánh xạ trơn $G \colon \mathbb{R}P^2 \to \mathbb{R}^6$.

## Ánh xạ Hopf

Viết các điểm của $\mathbb{C}^2 = \mathbb{R}^4$ dưới dạng $(z_1, z_2)$ với $z_1 = x_1 + i x_2$ và $z_2 = x_3 + i x_4$, và các điểm của $\mathbb{R}^3$ dưới dạng $(w, h)$ với $w \in \mathbb{C}$ và $h \in \mathbb{R}$. Mặt cầu $S^3$ là tập $|z_1|^2 + |z_2|^2 = 1$. **Ánh xạ Hopf** là
$$ H \colon S^3 \to S^2 , \qquad H(z_1, z_2) = \big( 2 z_1 \bar{z}_2, \; |z_1|^2 - |z_2|^2 \big) . $$ {#eq:sie-hopf}
Nó là thu hẹp của một ánh xạ đa thức $\mathbb{R}^4 \to \mathbb{R}^3$, nên nó trơn trên $S^3$.

::: proposition prop:sie-hopf-map (Ánh xạ Hopf) {lean="none: thư viện này chưa phát biểu kết quả này"}
Ánh xạ $H$ nhận giá trị trong $S^2$, nó là một phép ngập toàn ánh, và thớ qua $(z_1, z_2)$ là đường tròn $\{ (\lambda z_1, \lambda z_2) : |\lambda| = 1 \}$.
:::

::: proof
*Giá trị trong $S^2$.* $|2 z_1 \bar{z}_2|^2 + (|z_1|^2 - |z_2|^2)^2 = (|z_1|^2 + |z_2|^2)^2 = 1$.

*Một công thức trong bản đồ.* Cho $\varphi_N(w, h) = w/(1 - h)$ là bản đồ chiếu nổi của @eq:smf-stereographic, trên $S^2$ bỏ đi cực bắc $N = (0, 1)$, viết với giá trị phức. Trên $S^3$, $1 - h = 1 - |z_1|^2 + |z_2|^2 = 2|z_2|^2$. Vậy trên tập mở $\{ z_2 \ne 0 \} = H^{-1}(S^2 \setminus \{N\})$,
$$ \varphi_N \circ H(z_1, z_2) = \frac{2 z_1 \bar{z}_2}{2 |z_2|^2} = \frac{z_1}{z_2} . $$ {#eq:sie-hopf-chart}
Tương tự, với $\varphi_S(w, h) = w/(1 + h)$ và $1 + h = 2|z_1|^2$, ta được $\varphi_S \circ H = \bar{z}_2/\bar{z}_1$ trên $\{ z_1 \ne 0 \}$.

*Các thớ.* Trước hết, $H(\lambda z) = H(z)$ khi $|\lambda| = 1$, vì $\lambda \bar\lambda = 1$. Cho $H(z) = H(z')$. Tọa độ thứ ba và $|z_1|^2 + |z_2|^2 = 1$ cho $|z_1| = |z_1'|$ và $|z_2| = |z_2'|$. Nếu $z_2 \ne 0$, @eq:sie-hopf-chart cho $z_1/z_2 = z_1'/z_2'$, nên $z' = \lambda z$ với $\lambda = z_2'/z_2$, và $|\lambda| = 1$. Nếu $z_2 = 0$ thì $z_2' = 0$ và $z' = \lambda z$ với $\lambda = z_1'/z_1$.

*Toàn ánh.* $H(1, 0) = N$, và với $a \in \mathbb{C}$, điểm $(a, 1)/\sqrt{1 + |a|^2}$ được biến thành $\varphi_N^{-1}(a)$ theo @eq:sie-hopf-chart.

*Phép ngập.* Cho $z \in S^3$ với $z_2 \ne 0$. Các vectơ $\mathbf{v} = (-\bar{z}_2, \bar{z}_1)$ và $i\mathbf{v}$ trực giao với $z$ trong $\mathbb{R}^4$, nên chúng nằm trong $T_z S^3 = z^\perp$. Hàm $f(z) = z_1/z_2$ trơn trên tập mở $z_2 \ne 0$ của $\mathbb{C}^2$, và đạo hàm của nó theo một vectơ $(a, b)$ là $(a z_2 - z_1 b)/z_2^2$. Với $c \in \mathbb{C}$ và vectơ $c\mathbf{v}$, ta được
$$ \frac{-c \bar{z}_2 z_2 - z_1 c \bar{z}_1}{z_2^2} = -\frac{c}{z_2^2} . $$
Khi $c$ chạy khắp $\mathbb{C}$, các giá trị này lấp đầy $\mathbb{C} = \mathbb{R}^2$. Vậy vi phân của $\varphi_N \circ H$ tại $z$ là toàn ánh, và $H$ là một phép ngập tại $z$. Tại các điểm có $z_2 = 0$ ta có $z_1 \ne 0$, và cùng phép tính đó với $\bar{z}_2/\bar{z}_1$ cho các giá trị $\bar{c}/\bar{z}_1^2$, cũng lấp đầy $\mathbb{C}$.
:::

Hướng $iz$ của thớ là vectơ tiếp xúc thứ ba tại $z$, và $dH_z(iz) = 0$. Trong cơ sở trực chuẩn $iz, \mathbf{v}, i\mathbf{v}$ của $T_zS^3$, ma trận của $dH_z$ có một cột bằng không, và hai cột còn lại là hai vectơ trực giao có độ dài $2$.

Để nhìn thấy các thớ, ta chiếu $S^3$ bỏ đi điểm $(0, i)$ vào $\mathbb{R}^3$ bằng phép chiếu nổi $(x_1, x_2, x_3, x_4) \mapsto (x_1, x_2, x_3)/(1 - x_4)$. Một đường tròn trong $S^3$ được biến thành một đường tròn trong $\mathbb{R}^3$, hoặc thành một đường thẳng nếu nó đi qua $(0, i)$. Thớ trên $N$ là tập $\{ (e^{it}, 0) \}$, được biến thành đường tròn đơn vị của mặt phẳng $(x_1, x_2)$. Thớ trên cực nam là $\{ (0, e^{it}) \}$, đi qua $(0, i)$ và được biến thành trục $x_3$. @fig:sie-hopf vẽ hai thớ này và các thớ trên sáu điểm của một vĩ tuyến. Hai thớ bất kỳ móc vào nhau một lần: thớ này đi qua đĩa mà thớ kia bao quanh.

::: figure fig:sie-hopf {fig=g4-sie-hopf width=1.0}
Ánh xạ Hopf. (a) Cực bắc, cực nam và sáu điểm trên vĩ tuyến $30^\circ$ bắc của $S^2$. (b) Các thớ của chúng trong $S^3$, vẽ trong $\mathbb{R}^3$ bằng phép chiếu nổi. Thớ trên cực bắc là đường tròn đơn vị, thớ trên cực nam là trục thẳng đứng, và sáu thớ còn lại nằm trên một mặt xuyến bao quanh đường tròn đơn vị. Hai thớ bất kỳ trong số đó móc vào nhau.
:::

Ánh xạ Hopf là trường hợp đầu tiên của một họ. Mặt cầu $S^{2n+1} \subseteq \mathbb{C}^{n+1}$ được biến lên không gian xạ ảnh phức bởi $z \mapsto [z]$, và các thớ lại là các đường tròn $\lambda z$. Với $n = 1$, $\mathbb{C}P^1$ là mặt cầu $S^2$, và qua bản đồ $z_1/z_2$ ánh xạ này chính là $H$. Ánh xạ thương $S^n \to \mathbb{R}P^n$ là phiên bản thực, với các thớ gồm hai điểm $\pm\mathbf{p}$.

## Tính vi phân của ánh xạ Hopf

Thuật toán dưới đây kiểm tra mệnh đề bằng số tại các điểm ngẫu nhiên của $S^3$.

::: algorithm alg:sie-hopf (Vi phân của ánh xạ Hopf)
Đầu vào: một điểm $z = (z_1, z_2)$ của $S^3$ và một bước $h$.

1. Lập cơ sở $iz$, $\mathbf{v} = (-\bar{z}_2, \bar{z}_1)$, $i\mathbf{v}$ của $T_zS^3$, dưới dạng các vectơ của $\mathbb{R}^4$.
2. Với mỗi vectơ cơ sở $\mathbf{u}$, tính $dH_z(\mathbf{u}) = J\mathbf{u}$, trong đó $J$ là ma trận Jacobi cỡ $3 \times 4$ của công thức đa thức @eq:sie-hopf trên $\mathbb{R}^4$, tìm bằng sai phân trung tâm với bước $h$ như trong @alg:tgt-pushforward.
3. Đặt ba kết quả làm các cột của một ma trận $3 \times 3$, và tính các giá trị kỳ dị của nó bằng @alg:sie-rank.

Đầu ra: ma trận của $dH_z$ và các giá trị kỳ dị của nó.
:::

```go file=examples/G4/rank/rank.go region=hopf
// Hopf returns the Hopf map of the point (z1, z2) of S^3 in C^2: the point (2 z1 conj(z2), |z1|^2 - |z2|^2) of
// S^2 in C x R = R^3.
func Hopf(z1, z2 complex128) [3]float64 {
    w := 2 * z1 * cmplx.Conj(z2)
    a, b := cmplx.Abs(z1), cmplx.Abs(z2)
    return [3]float64{real(w), imag(w), a*a - b*b}
}

// HopfReal is the Hopf map as a map from R^4 to R^3, with z1 = x0 + i x1 and z2 = x2 + i x3. Its formula makes
// sense on all of R^4, so tangent.Jacobian can differentiate it.
func HopfReal(x []float64) []float64 {
    p := Hopf(complex(x[0], x[1]), complex(x[2], x[3]))
    return p[:]
}

// Fibre returns the point e^{it} (z1, z2) of the fibre of the Hopf map through (z1, z2).
func Fibre(z1, z2 complex128, t float64) (complex128, complex128) {
    e := cmplx.Exp(complex(0, t))
    return e * z1, e * z2
}

// TangentBasis returns an orthonormal basis of the tangent space of S^3 at (z1, z2), as vectors of R^4: the
// direction i z of the fibre, then w = (-conj(z2), conj(z1)) and i w, which span the complex line orthogonal to z.
func TangentBasis(z1, z2 complex128) [3][]float64 {
    vec := func(a, b complex128) []float64 { return []float64{real(a), imag(a), real(b), imag(b)} }
    w1, w2 := -cmplx.Conj(z2), cmplx.Conj(z1)
    return [3][]float64{vec(1i*z1, 1i*z2), vec(w1, w2), vec(1i*w1, 1i*w2)}
}

// HopfDifferential returns the 3 x 3 matrix of dH at (z1, z2) in the basis TangentBasis of the tangent space of
// S^3 and the standard basis of R^3.
func HopfDifferential(z1, z2 complex128) [][]float64 {
    x := []float64{real(z1), imag(z1), real(z2), imag(z2)}
    basis := TangentBasis(z1, z2)
    out := make([][]float64, 3)
    for i := range out {
        out[i] = make([]float64, 3)
    }
    for j, v := range basis {
        col := tangent.Pushforward(HopfReal, x, v, 1e-6)
        for i := 0; i < 3; i++ {
            out[i][j] = col[i]
        }
    }
    return out
}
```

Tại $200$ điểm ngẫu nhiên của $S^3$, các phép thử thấy $|H(z)| = 1$ với sai số dưới $10^{-12}$, thấy $H$ là hằng dọc theo thớ $e^{it}z$, và thấy các giá trị kỳ dị $2, 2, 0$ với sai số dưới $10^{-6}$. Vậy hạng bằng $2$ tại mỗi điểm, đúng như @prop:sie-hopf-map khẳng định.

::: check chk:sie-submersions
1. Tính $H(1/\sqrt{2}, i/\sqrt{2})$.
2. Phép chiếu $\mathbb{R}^2 \to \mathbb{R}$, $(x, y) \mapsto x$, thu hẹp lên đường tròn $S^1$, có phải là một phép ngập không?
3. Dùng @prop:sie-open-map để chứng minh rằng không có phép ngập nào từ $S^2$ lên $S^1 \times \mathbb{R}$.
:::
