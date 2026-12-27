---
title: "Các sự kiện đầu tiên về ảnh"
source: content/G16-symplectic-geometry/05-moment-maps/08-momt-image.md
source_hash: "7499e0b4"
translator: agent
reviewed_by: ""
---

Bây giờ ta đã có các ánh xạ mômen, và ta hỏi chúng cho ta biết điều gì. Chúng cho các hằng số của chuyển động, hạng của chúng được biết từ các nhóm con ổn định, và với một xuyến chúng chặn số chiều của nhóm. Trong mục này $\mu$ là một ánh xạ mômen của một tác động symplectic của $G$ lên $(M, \omega)$ với $\dim M = 2n$.

## Các hằng số của chuyển động

::: theorem thm:momt-noether (Định lý Noether) {lean="none: Mathlib has no Hamiltonian fields"}
Cho $H$ là một hàm trơn trên $M$. Nếu $H(g \cdot x) = H(x)$ với mọi $g$ và $x$, thì $\mu$ không đổi dọc theo mỗi quỹ đạo của trường $X_H$. Nếu $G$ liên thông, thì chiều ngược lại cũng đúng.
:::

::: proof
Đạo hàm của một hàm $f$ dọc theo dòng của $X_g$ là $\omega(X_f, X_g) = \{f, g\}$. Vậy đạo hàm của $\mu_\xi$ dọc theo dòng của $X_H$ là $\{\mu_\xi, H\}$. Đạo hàm của $H$ dọc theo dòng của $\xi_M = X_{\mu_\xi}$ là $\{H, \mu_\xi\} = -\{\mu_\xi, H\}$. Vậy một đạo hàm là $0$ khi và chỉ khi đạo hàm kia cũng vậy. Nếu $H$ bất biến, thì đạo hàm thứ hai là $0$ với mỗi $\xi$, và $\mu$ không đổi dọc theo dòng của $X_H$. Ngược lại, nếu $\mu$ không đổi dọc theo dòng, thì $H(\exp(t\xi) \cdot x) = H(x)$ với mọi $\xi$ và $t$. Các phần tử này sinh ra một $G$ liên thông (@lem:lgp-generated).
:::

Chứng minh này ngắn vì cả hai phát biểu đều nói rằng $\{H, \mu_\xi\} = 0$. Trong C8, định lý bắt đầu từ một hàm Lagrange (@thm:symn-momentum-map), và nó cần một không gian cấu hình. Ở đây nó đúng cả trên mặt cầu và trên mỗi quỹ đạo đối phụ hợp. Trong bài toán hai vật của @ex:momt-two-body, nó cho sáu hằng số, là các thành phần của $P$ và của $L$.

## Vi phân

::: proposition prop:momt-differential (Hạt nhân và ảnh của vi phân) {lean="none: Mathlib has no moment maps"}
Cho $x \in M$, cho $G \cdot x$ là quỹ đạo của nó và $\mathfrak{g}_x = \{ \xi : \xi_M(x) = 0 \}$ là đại số Lie của nhóm con ổn định của nó. Khi đó
$$ \ker d\mu_x = \bigl( T_x(G \cdot x) \bigr)^\omega , \qquad \operatorname{im} d\mu_x = \{ \eta \in \mathfrak{g}^* : \eta(\xi) = 0 \text{ với mọi } \xi \in \mathfrak{g}_x \} . $$ {#eq:momt-differential}
Nói riêng, $\mu$ là một phép ngập tại $x$ khi và chỉ khi nhóm con ổn định của $x$ là rời rạc.
:::

::: proof
Với $v \in T_xM$ ta có $\langle d\mu_x(v), \xi\rangle = \omega(\xi_M(x), v)$. Theo @lem:momt-orbit, các vectơ $\xi_M(x)$ là không gian tiếp xúc của quỹ đạo. Vậy $d\mu_x(v) = 0$ khi và chỉ khi $v$ nằm trong phần bù symplectic của nó. Cũng công thức này cho thấy ảnh nằm trong tập ở vế phải. Số chiều của ảnh là
$$ 2n - \dim\bigl( T_x(G \cdot x) \bigr)^\omega = \dim T_x(G \cdot x) = \dim\mathfrak{g} - \dim\mathfrak{g}_x $$
theo @prop:slin-complement, và đây là số chiều của tập ở vế phải. Ánh xạ $d\mu_x$ là toàn ánh khi và chỉ khi $\mathfrak{g}_x = 0$, tức là khi nhóm con Lie $G_x$ là rời rạc.
:::

@fig:momt-differential cho thấy mệnh đề với đường tròn quay $z_1$ trong $\mathbb{C}^2$, nên $\mu = \pi\lvert z_1\rvert^2$. Với một tác động của đường tròn, nếu quỹ đạo là một đường cong, thì tập mức của $\mu$ qua $x$ là một siêu mặt. Nó chứa quỹ đạo, và quỹ đạo có phương mà theo đó $\omega$ bằng không trên siêu mặt.

::: figure fig:momt-differential {fig=g16-momt-differential width=0.95}
(a) Tập mức của $\mu = \pi\lvert z_1\rvert^2$ qua $x$, trong không gian $p_2 = 0$ với các tọa độ $(q_1, p_1, q_2)$. Nó là một mặt trụ chứa quỹ đạo của $x$. Một vectơ $v$ cắt ngang tập mức làm thay đổi $\mu$. (b) Không gian đối ngẫu của đại số Lie, một đường thẳng, với ảnh của $v$.
:::

Nếu nhóm con ổn định của $x$ là rời rạc, thì $\mu$ phủ một lân cận của $\mu(x)$. Vậy một điểm biên của ảnh chỉ có thể đến từ các điểm có nhóm con ổn định với số chiều dương. Trong @fig:momt-simplex, đó là các điểm nằm phía trên các cạnh và các đỉnh.

## Các xuyến

::: proposition prop:momt-torus-orbits (Các quỹ đạo của một xuyến) {lean="none: Mathlib has no moment maps"}
Cho một xuyến $T$ tác động symplectic lên $(M, \omega)$ với một ánh xạ mômen $\mu$. Khi đó $\mu$ không đổi trên mỗi quỹ đạo, và mỗi quỹ đạo là một đa tạp con đẳng hướng.
:::

::: proof
Móc của đại số Lie là $0$, nên các trường $\xi_M$ giao hoán. Hàm $f = \omega(\xi_M, \zeta_M)$ không đổi dọc theo dòng của $\zeta_M$, vì dòng này giữ nguyên $\omega$, $\xi_M$ và $\zeta_M$. Nó là đạo hàm của $\mu_\xi$ theo hướng $\zeta_M$. Vậy $\mu_\xi(\exp(t\zeta) \cdot x) = \mu_\xi(x) + tf(x)$ với mọi $t \in \mathbb{R}$. Quỹ đạo của $x$ compact, nên vế trái bị chặn, và $f(x) = 0$. Vậy $\mu_\xi$ không đổi trên các quỹ đạo, và $\omega$ là $0$ trên các không gian tiếp xúc của chúng.
:::

Tính compact là cần thiết. Các phép tịnh tiến của mặt phẳng là một nhóm giao hoán có một ánh xạ mômen, và quỹ đạo của chúng là cả mặt phẳng (@prop:momt-heisenberg).

::: theorem thm:momt-torus-dimension (Số chiều của một xuyến tác động) {lean="none: Mathlib has no moment maps"}
Cho một xuyến $T$ tác động symplectic và trung thành lên một đa tạp symplectic liên thông $M$ có số chiều $2n$, với một ánh xạ mômen. Khi đó $\dim T \le n$.
:::

*Trung thành* nghĩa là chỉ có phần tử đơn vị tác động như ánh xạ đồng nhất.

::: proof
Cho $k = \dim T$, $T = \mathbb{R}^k/\mathbb{Z}^k$. Nếu nhóm con ổn định của một $x$ nào đó là rời rạc, thì quỹ đạo của $x$ có số chiều $k$. Nó đẳng hướng theo @prop:momt-torus-orbits, nên $k \le n$ (@prop:slin-complement). Ta chứng tỏ rằng có một điểm như vậy. Giả sử mỗi nhóm con ổn định có số chiều dương.

*Bước 1: mỗi nhóm con ổn định chứa một đường tròn.* Cho $V \ne 0$ là đại số Lie của $T_x$. Nghịch ảnh $\Gamma$ của $T_x$ trong $\mathbb{R}^k$ là một nhóm con đóng chứa $\mathbb{Z}^k$ và $V$, và ở gần $0$ nó bằng $V$. Vậy ảnh của $\Gamma$ trong $\mathbb{R}^k/V$ là một nhóm con rời rạc, và nó chứa ảnh của $\mathbb{Z}^k$. Giả sử $\mathbb{Z}^k \to \mathbb{R}^k/V$ là đơn ánh. Khi đó các điểm của $\mathbb{Z}^k$ có chuẩn không quá $R$ có ít nhất $cR^k$ ảnh khác nhau, $c > 0$. Chúng nằm trong một hình cầu bán kính $R$ trong một không gian có số chiều không quá $k - 1$. Nhưng một nhóm con rời rạc có nhiều nhất $CR^{k - 1}$ điểm trong hình cầu này với $R \ge 1$, mâu thuẫn khi $R$ lớn. Vậy $V$ chứa một $v \in \mathbb{Z}^k$, $v \ne 0$, và đường tròn $S_v = \{ \exp(tv) \}$ nằm trong $T_x$.

*Bước 2: một đường tròn giữ cố định một tập mở.* Tập $M^v$ gồm các điểm mà $S_v$ giữ cố định là đóng. Theo Bước 1, họ đếm được các tập $M^v$, $v \in \mathbb{Z}^k \setminus \{0\}$, phủ $M$. Theo định lý Baire (@thm:cplt-baire-lch), một trong các tập đó có một điểm trong.

*Bước 3: đường tròn này giữ cố định $M$.* Cho $W \ne \emptyset$ là phần trong của $M^v$, và cho $y$ thuộc bao đóng của nó. Khi đó $S_v$ giữ cố định $y$, và theo tính liên tục, $d(\theta_g)_y = \mathrm{id}$ với mỗi $g \in S_v$, vì điều này đúng trên $W$. Lấy một mêtric mà $S_v$ giữ nguyên, một trung bình như trong @eq:darb-mean. Ánh xạ mũ @eq:darb-exp của nó tại $y$ thỏa mãn $\theta_g \circ \exp_y = \exp_y \circ\, d(\theta_g)_y$. Vậy $\theta_g$ là ánh xạ đồng nhất ở gần $y$, và $y \in W$. Vậy $W$ vừa mở vừa đóng, và $W = M$. Khi đó $S_v$ tác động như ánh xạ đồng nhất, và tác động không trung thành.
:::

Trong @ex:momt-torus và @ex:momt-cpn-simplex, cận này đạt được. Khi đó các quỹ đạo nằm phía trên các điểm trong của ảnh là các xuyến Lagrange. Chương 7 nghiên cứu trường hợp này. Ánh xạ mômen là cần thiết: $T^2$ tác động trung thành lên mặt $T^2$ bởi các phép tịnh tiến.

## Một đám mây các đường chéo

Cho $\mathcal{O}$ là quỹ đạo của $\operatorname{diag}(3, 1, 0)$, một đa tạp có số chiều $6$. Các ma trận của nó là $A = U\operatorname{diag}(3, 1, 0)\,U^*$ với $U \in U(3)$. Phần tử $a_{jj} = \sum_k \lvert u_{jk}\rvert^2\lambda_k$ là một trung bình của các trị riêng, với các trọng số lấy từ hàng $j$ của $U$. Hàm Go sau tính đường chéo:

```go file=examples/G16/moment/moment.go region=diagonal
// Diagonal returns the diagonal of u diag(spec) u* for a unitary matrix u.
func Diagonal(u [][]complex128, spec []float64) []float64 {
    d := make([]float64, len(u))
    for j, row := range u {
        for k, z := range row {
            d[j] += (real(z)*real(z) + imag(z)*imag(z)) * spec[k]
        }
    }
    return d
}
```

Theo @prop:momt-diagonal, đường chéo là $\frac1\pi$ nhân với ánh xạ mômen của một xuyến. Nó nằm trong mặt phẳng $a_{11} + a_{22} + a_{33} = 4$. @fig:momt-cloud cho thấy các đường chéo của 2000 ma trận ngẫu nhiên. Sáu điểm bất động có các đường chéo là các hoán vị của $(3, 1, 0)$, và đó là các đỉnh của một lục giác.

::: figure fig:momt-cloud {fig=g16-momt-cloud width=0.6}
Các đường chéo của 2000 ma trận Hermite ngẫu nhiên có các trị riêng $3$, $1$ và $0$, trong mặt phẳng mà ở đó tổng các tọa độ là $4$. Sáu đỉnh được đánh dấu là các hoán vị của $(3, 1, 0)$.
:::

Không điểm nào của bức tranh nằm ngoài lục giác, và các điểm có vẻ lấp đầy nó. Theo @prop:momt-differential, các đường chéo phủ một lân cận trong mặt phẳng này nếu chỉ các bội của $I$ trong xuyến giữ cố định ma trận. Vậy ảnh có các điểm trong. Nhưng vì sao ảnh là lồi, và vì sao nó dừng lại đúng ở các đường thẳng nối các đỉnh? Hình vuông của @ex:momt-two-spheres và đơn hình của @ex:momt-cpn-simplex có cùng dạng: bao lồi của các giá trị tại các điểm bất động. Chương 7 chứng minh điều này cho mỗi tác động của xuyến có ánh xạ mômen trên một đa tạp symplectic đóng liên thông.

::: check chk:momt-image
1. $SO(3)$ tác động lên $S^2$. Hạt nhân và ảnh của $d\mu_u$ trong @prop:momt-differential là gì?
2. Xuyến $T^3$ có thể tác động trung thành lên $S^2 \times S^2$ với một ánh xạ mômen không?
:::
