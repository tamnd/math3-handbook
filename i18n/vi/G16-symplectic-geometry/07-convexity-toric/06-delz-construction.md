---
title: "Các đa tạp toric và các đa diện Delzant"
source: content/G16-symplectic-geometry/07-convexity-toric/06-delz-construction.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một xuyến tác động trung thành với một ánh xạ mômen có số chiều không quá một nửa số chiều của đa tạp (@thm:momt-torus-dimension). Bây giờ ta nghiên cứu trường hợp đẳng thức.

::: definition def:delz-toric-manifold (Đa tạp symplectic toric) {lean="none: Mathlib has no symplectic manifolds"}
Một **đa tạp symplectic toric** là một đa tạp symplectic compact liên thông $(M, \omega)$ có số chiều $2n$ với một tác động trung thành của $T^n = \mathbb{R}^n/\mathbb{Z}^n$ và một ánh xạ mômen đã chọn $\mu \colon M \to \mathbb{R}^n$. Số $n$ là $\ge 1$.
:::

Không gian xạ ảnh với tác động của @ex:momt-cpn-simplex là một đa tạp toric, và một tích của $n$ mặt cầu cũng vậy.

::: proposition prop:delz-image (Ảnh của một đa tạp toric) {lean="none: Mathlib has no moment maps"}
Cho $(M, \omega, \mu)$ là một đa tạp symplectic toric có ảnh $\Delta$. Cho $x \in M$, và cho $m$ là số chiều của nhóm con ổn định $H$ của nó.

1. $H$ liên thông, và $m$ trọng của nó tại $x$ là một cơ sở của dàn của $\mathfrak{h}^*$. Trong @cor:delz-orbit-form, nhóm $\Gamma$ là tầm thường, và $F$ là một vi phôi lên ảnh của nó.
2. Mỗi thớ của $\mu$ là một quỹ đạo, và $\mu$ cho một phép đồng phôi $M/T^n \to \Delta$.
3. Có một cơ sở $u_1, \dots, u_n$ của $\mathbb{Z}^n$ sao cho ở gần $\mu(x)$, tập $\Delta$ bằng $\mu(x) + \{\sum_j s_ju_j : s_1, \dots, s_m \ge 0\}$.
:::

::: proof
*Phần 1.* Ta dùng ánh xạ $F \colon K \times D \times B \to M$ của @cor:delz-orbit-form. Ở đây $r = n - m$ và $B \subseteq \mathbb{C}^m$. Cho $h = \gamma + h_0$ với $\gamma \in \Gamma$ và $h_0 \in H_0$ tác động như ánh xạ đồng nhất trên $\mathbb{C}^m$. Theo các tính chất 2 và 4
$$ h \cdot F(q, a, z) = F(q + \gamma, a, h_0 \cdot z) = F(q, a, \gamma \cdot h_0 \cdot z) = F(q, a, z) . $$
Vậy $h$ giữ cố định một tập mở. Một phép đẳng cự của một đa tạp liên thông mà giữ cố định một tập mở là ánh xạ đồng nhất, và $T$ giữ nguyên một mêtric. Vì tác động trung thành, $h = 0$. Do đó $H$ đẳng cấu với một nhóm con đóng của nhóm các ma trận unita chéo cỡ $m \times m$. Nhóm này là một xuyến có số chiều $m = \dim H$, nên nhóm con là cả xuyến. Vậy $H$ liên thông, và $\Gamma = K \cap H$ tầm thường vì $H = \Gamma \times H_0$. Đẳng cấu $h \mapsto (\langle w_1, h\rangle, \dots, \langle w_m, h\rangle)$ từ $H$ đến $(\mathbb{R}/\mathbb{Z})^m$ biến dàn của $\mathfrak{h}$ thành $\mathbb{Z}^m$. Vậy $w_1, \dots, w_m$ là một cơ sở của dàn đối ngẫu. Theo tính chất 4, $F$ đơn ánh.

*Phần 2.* Trong ảnh của $F$, giá trị của $\mu$ xác định $a$ và các số $\lvert z_j\rvert^2$, vì các $w_j$ độc lập tuyến tính. Nhóm $K$ dời $q$ đến mỗi giá trị, và $H$ thay đổi các argument của các $z_j$ theo mọi cách. Vậy phần của thớ của $\mu(x)$ nằm trong ảnh của $F$ là một quỹ đạo. Do đó mỗi quỹ đạo là mở trong thớ của nó. Các thớ là liên thông theo @thm:delz-convexity, nên mỗi thớ là một quỹ đạo. Song ánh liên tục $M/T^n \to \Delta$ đi từ một không gian compact đến một không gian Hausdorff.

*Phần 3.* Theo @lem:delz-subtorus, dàn $\mathbb{Z}^n$ trong $\mathfrak{t}^*$ là tổng của các dàn của $\mathfrak{h}^*$ và $\mathfrak{k}^* = \mathfrak{h}^\circ$. Lấy $u_j = w_j$ với $j \le m$, và một cơ sở của dàn của $\mathfrak{h}^\circ$ với $j > m$. Khi đó $C_x$ là nón đã cho, và @thm:delz-convexity cho điều khẳng định.
:::

## Điều kiện trên đa diện

::: definition def:delz-delzant-polytope (Đa diện Delzant) {lean="none: planned for a later Lean file of this chapter"}
Một **đa diện Delzant** là một tập lồi compact khác rỗng $\Delta \subset \mathbb{R}^n$ với tính chất sau. Mỗi $a \in \Delta$ có một cơ sở $u_1, \dots, u_n$ của $\mathbb{Z}^n$ và một số $m$ sao cho $\Delta$ bằng $a + \{\sum_j s_ju_j : s_1, \dots, s_m \ge 0\}$ ở gần $a$.
:::

Vậy ảnh của một đa tạp toric là một đa diện Delzant. Tại một đỉnh, $m = n$, và $n$ cạnh đi ra từ đỉnh theo các phương $u_1, \dots, u_n$. Một vectơ nguyên là *nguyên thủy* nếu nó không phải là một bội $pv$ của một vectơ nguyên $v$ với $p \ge 2$. Trong mặt phẳng, điều kiện nói rằng các vectơ cạnh nguyên thủy tại mỗi đỉnh có định thức $\pm 1$. @fig:delz-delzant cho thấy các đa giác có và không có tính chất này.

::: figure fig:delz-delzant {fig=g16-delz-delzant width=0.98}
Các đa giác có các đỉnh nguyên. Các mũi tên là các vectơ cạnh nguyên thủy. (a), (b) và (c) là các đa giác Delzant. (d) Tại đỉnh được đánh dấu, hai vectơ có định thức $2$. (e) Một đỉnh với định thức $3$.
:::

::: lemma lem:delz-facets (Các bất đẳng thức) {lean="none: planned for a later Lean file of this chapter"}
1. Cho $\Delta$ là một đa diện Delzant. Có các vectơ nguyên thủy khác nhau $\nu_1, \dots, \nu_d \in \mathbb{Z}^n$ và các số $c_1, \dots, c_d$ với
$$ \Delta = \{ a \in \mathbb{R}^n : s_i(a) \ge 0 \text{ với } i = 1, \dots, d \} , \qquad s_i(a) = \langle a, \nu_i\rangle - c_i . $$ {#eq:delz-facets}
Với mỗi $a \in \Delta$, các $\nu_i$ với $s_i(a) = 0$ là một phần của một cơ sở của $\mathbb{Z}^n$.
2. Cho $\Delta$ là một tập compact khác rỗng có dạng @eq:delz-facets với các vectơ nguyên $\nu_i$. Nếu tại mỗi đỉnh các $\nu_i$ với $s_i = 0$ là một phần của một cơ sở của $\mathbb{Z}^n$, thì $\Delta$ là một đa diện Delzant.
:::

::: proof
*Phần 1.* Cho $a \in \Delta$ với cơ sở $u_1, \dots, u_n$, và cho $\nu^a_1, \dots, \nu^a_n$ là cơ sở đối ngẫu của $\mathbb{Z}^n$. Trong một hình cầu $B_a$ quanh $a$, tập $\Delta$ được cho bởi $\langle b - a, \nu^a_j\rangle \ge 0$ với $j \le m$. Vì $\Delta$ lồi, các bất đẳng thức này đúng trên cả $\Delta$. Hữu hạn hình cầu $B_a$ phủ $\Delta$. Ta lấy mọi bất đẳng thức thuộc về các tâm của chúng. Cho $\Delta'$ là tập mà ở đó tất cả các bất đẳng thức này đúng, nên $\Delta \subseteq \Delta'$. Giả sử $p \in \Delta'$ không nằm trong $\Delta$. Trên một đoạn thẳng từ một điểm của $\Delta$ đến $p$, cho $b$ là điểm cuối cùng nằm trong $\Delta$. Nó nằm trong một trong các hình cầu $B_a$. Các điểm theo ngay sau $b$ nằm trong $B_a$ và thỏa mãn các bất đẳng thức của nó, nên chúng nằm trong $\Delta$. Đây là một mâu thuẫn. Vậy $\Delta = \Delta'$.

Bây giờ cho $a \in \Delta$ là một điểm bất kỳ, và cho $\langle\,\cdot\,, \nu\rangle \ge c$ là một trong các bất đẳng thức đã chọn với $\langle a, \nu\rangle = c$. Khi đó $\langle u_j, \nu\rangle \ge 0$ với $j \le m$ và $\langle u_j, \nu\rangle = 0$ với $j > m$. Vậy $\nu = \sum_{j \le m} \lambda_j\nu^a_j$ với $\lambda_j \ge 0$. Tập $\Delta \cap \{\langle\,\cdot\,, \nu\rangle = c\}$ chứa một mảnh mở của siêu phẳng, theo cách chọn $\nu$. Trên mảnh này $\sum_j \lambda_j\langle b - a, \nu^a_j\rangle = 0$ với mọi số hạng $\ge 0$. Vậy $\langle b - a, \nu^a_j\rangle = 0$ nếu $\lambda_j > 0$. Các $\nu^a_j$ độc lập, do đó chỉ có một $\lambda_j$ dương. Cả hai vectơ là nguyên thủy, nên $\nu = \nu^a_j$. Điều này chứng minh khẳng định cuối. Từ đó cũng suy ra rằng với các bất đẳng thức khác nhau, các vectơ khác nhau. Thật vậy, với các vectơ bằng nhau, chỉ $c$ lớn hơn mới có thể cho các điểm của $\Delta$ trên siêu phẳng.

*Phần 2.* Cho $a \in \Delta$, và cho $I$ là tập các $i$ với $s_i(a) = 0$. Tập các $b \in \Delta$ với $s_i(b) = 0$ với mọi $i \in I$ là compact. Điểm lớn nhất $v$ của nó theo thứ tự từ điển là một đỉnh của $\Delta$. Thật vậy, nếu $v$ là trung điểm của hai điểm của $\Delta$, thì $s_i \ge 0$ cho $s_i = 0$ tại cả hai điểm với $i \in I$, và một trong hai điểm lớn hơn. Vậy các $\nu_i$ với $i \in I$ là một phần của một cơ sở của $\mathbb{Z}^n$. Ở gần $a$, các bất đẳng thức khác là nghiêm ngặt. Cơ sở đối ngẫu của cơ sở này cho dạng của định nghĩa.
:::

Các $\nu_i$ là các *pháp tuyến trong* nguyên thủy của các mặt bên, và $s_i$ đo xem $a$ cách mặt bên thứ $i$ bao xa. Một tập $\{s_i = 0\} \cap \Delta$ được gọi là một *mặt đối chiều một*. Trong mặt phẳng, nó là một cạnh.

::: example ex:delz-not-delzant (Hai tam giác)
Tam giác có các đỉnh $(0, 0)$, $(a, 0)$, $(0, a)$ có các pháp tuyến $(1, 0)$, $(0, 1)$ và $(-1, -1)$. Hai pháp tuyến bất kỳ trong đó là một cơ sở của $\mathbb{Z}^2$, nên nó là một đa diện Delzant với mỗi số thực $a > 0$. Tam giác có các đỉnh $(0, 0)$, $(2, 0)$, $(0, 1)$ có các vectơ cạnh $(0, -1)$ và $(2, -1)$ tại đỉnh $(0, 1)$. Định thức của chúng là $2$. Theo @prop:delz-image, không đa tạp toric nào có tam giác này làm ảnh.
:::

Điều kiện này nói về các số nguyên, nên một chương trình có thể kiểm tra nó một cách chính xác. Hàm sau đi quanh một đa giác có các đỉnh nguyên theo thứ tự ngược chiều kim đồng hồ.

```go file=examples/G16/toric/toric.go region=delzant
// IsDelzant tests a convex polygon with integer corners in counterclockwise order.
func IsDelzant(p []Vec) bool {
    d := len(p)
    for i := range p {
        in, _ := Primitive(p[(i+d-1)%d], p[i])
        out, _ := Primitive(p[i], p[(i+1)%d])
        if Det(in, out) != 1 {
            return false
        }
    }
    return true
}
```

## Cách dựng của Delzant

::: theorem thm:delz-construction (Delzant) {lean="none: Mathlib has no symplectic quotients"}
Cho $\Delta \subset \mathbb{R}^n$ là một đa diện Delzant. Khi đó có một đa tạp symplectic toric $(M_\Delta, \omega_\Delta, \mu_\Delta)$ với $\mu_\Delta(M_\Delta) = \Delta$.
:::

Ý tưởng nằm trong @fig:delz-reduction. Ánh xạ $a \mapsto (s_1(a), \dots, s_d(a))$ nhúng $\mathbb{R}^n$ vào $\mathbb{R}^d$ như một không gian con afin, và $\Delta$ là phần nằm trong góc tọa độ $[0, \infty)^d$. Góc tọa độ là ảnh của $\mathbb{C}^d$ qua ánh xạ mômen của $T^d$. Một không gian con afin của $\mathbb{R}^d$ có các phương hữu tỉ là tập mà trên đó ánh xạ mômen của một xuyến con $N$ có một giá trị cố định. Vậy ta rút gọn $\mathbb{C}^d$ theo $N$.

::: figure fig:delz-reduction {fig=g16-delz-reduction width=0.95}
Trường hợp của tam giác. (a) Tam giác trong mặt phẳng với các tọa độ $a_1$ và $a_2$ và các pháp tuyến trong. (b) Mặt phẳng $s_1 + s_2 + s_3 = c$ cắt góc tọa độ của $\mathbb{R}^3$ theo cùng tam giác đó. Mũi tên là phương của đường tròn chéo $N$.
:::

::: proof
*Bước 1. Xuyến $N$.* Ta dùng @eq:delz-facets. Điểm lớn nhất của $\Delta$ theo thứ tự từ điển là một đỉnh. Ta đánh số các mặt bên sao cho $\nu_1, \dots, \nu_n$ là các pháp tuyến ở đó. Chúng là một cơ sở của $\mathbb{Z}^n$. Ánh xạ tuyến tính $\beta \colon \mathbb{R}^d \to \mathbb{R}^n$ với $\beta(e_i) = \nu_i$ đưa $\mathbb{Z}^d$ lên toàn bộ $\mathbb{Z}^n$. Nó xác định một đồng cấu $\beta \colon T^d \to T^n$, và đồng cấu này là toàn ánh. Cho $N$ là hạt nhân của nó,
$$ N = \Bigl\{ t \in T^d : \sum_{i = 1}^d t_i\nu_i \in \mathbb{Z}^n \Bigr\} . $$ {#eq:delz-kernel}
Các tọa độ $t_{n + 1}, \dots, t_d$ của một điểm của $N$ có thể được chọn tự do, và chúng xác định các tọa độ khác. Vậy $N$ là một xuyến có số chiều $d - n$ với đại số Lie $\mathfrak{n} = \ker\beta$.

*Bước 2. Mức.* Theo @ex:momt-torus, $T^d$ tác động lên $\mathbb{C}^d$ với ánh xạ mômen $\pi(\lvert z_1\rvert^2, \dots, \lvert z_d\rvert^2)$. Hạn chế của nó về $\mathfrak{n}$ là một ánh xạ mômen $\mu_N$ của $N$. Ánh xạ chuyển vị $\beta^* \colon \mathbb{R}^n \to \mathbb{R}^d$ là $\beta^*a = (\langle a, \nu_i\rangle)_i$. Nó đơn ánh, và ảnh của nó là $\mathfrak{n}^\circ$ vì ảnh nằm trong $\mathfrak{n}^\circ$ và có cùng số chiều $n$. Cho $c = (c_1, \dots, c_d)$, và cho $Z$ là mức của $\mu_N$ ứng với giá trị $-c|_{\mathfrak{n}}$. Một điểm $z$ nằm trong $Z$ khi và chỉ khi vectơ có các tọa độ $\pi\lvert z_i\rvert^2 + c_i$ thuộc $\mathfrak{n}^\circ$. Vậy
$$ Z = \{ z \in \mathbb{C}^d : \text{có một } a \in \mathbb{R}^n \text{ với } \pi\lvert z_i\rvert^2 = s_i(a) \text{ với mọi } i \} . $$ {#eq:delz-level}
Điểm $a = a(z)$ là duy nhất và phụ thuộc liên tục vào $z$. Mọi $s_i(a)$ là $\ge 0$, nên $a \in \Delta$. Mỗi $a \in \Delta$ đều xuất hiện. Tập $Z$ đóng, và nó bị chặn vì $\Delta$ compact. Nó liên thông, vì nó là ảnh của $\Delta \times \mathbb{R}^d$ qua $(a, \theta) \mapsto (\sqrt{s_i(a)/\pi}\,e^{i\theta_i})_i$.

*Bước 3. Tác động của $N$ trên $Z$ là tự do.* Cho $t \in N$ và $t \cdot z = z$. Khi đó $t_i = 0$ với mọi $i$ mà $z_i \ne 0$. Cho $I$ là tập các $i$ khác. Với các chỉ số này $s_i(a(z)) = 0$, nên các $\nu_i$ với $i \in I$ là một phần của một cơ sở của $\mathbb{Z}^n$. Vì $\sum_{i \in I} t_i\nu_i \in \mathbb{Z}^n$, mọi $t_i$ là số nguyên. Vậy $t = 0$ trong $T^d$.

Theo @thm:redu-mwm, cho mức @eq:redu-central-level, $Z$ là một đa tạp con và $M_\Delta = Z/N$ là một đa tạp symplectic. Dạng $\omega_\Delta$ của nó thỏa mãn $p^*\omega_\Delta = \iota^*\omega_0$ với phép chiếu $p \colon Z \to M_\Delta$ và phép bao hàm $\iota$. Nó compact và liên thông, và số chiều của nó là $2d - 2(d - n) = 2n$.

*Bước 4. Tác động của $T^n$.* Xuyến $T^d$ tác động lên $Z$, giao hoán với $N$ và giữ nguyên $\iota^*\omega_0$. Vậy $T^d/N = T^n$ tác động lên $M_\Delta$ và giữ nguyên $\omega_\Delta$. Một cách tường minh, cho $\lambda \colon \mathbb{R}^n \to \mathbb{R}^d$ là ánh xạ tuyến tính với $\lambda(\nu_i) = e_i$ với $i \le n$. Khi đó $\beta\lambda = 1$, và $t \in T^n$ tác động bởi $t \cdot p(z) = p(\lambda(t) \cdot z)$. Ánh xạ $z \mapsto a(z)$ bất biến dưới $T^d$. Nó cho $\mu_\Delta \colon M_\Delta \to \mathbb{R}^n$ có ảnh $\Delta$. Với $\xi \in \mathbb{R}^n$ và $z \in Z$
$$ \langle a(z), \xi\rangle = \langle\beta^*a(z), \lambda(\xi)\rangle = \pi\sum_{i = 1}^d \lambda(\xi)_i\lvert z_i\rvert^2 + \langle c, \lambda(\xi)\rangle . $$
Sai khác một hằng số, đây là hàm Hamilton của $\lambda(\xi)$ trên $\mathbb{C}^d$. Trường của $\lambda(\xi)$ trên $Z$ chiếu xuống trường của $\xi$ trên $M_\Delta$. Vậy $\mu_\Delta$ là một ánh xạ mômen.

*Bước 5. Tính trung thành.* Cho $t \in T^n$ tác động như ánh xạ đồng nhất. Lấy $z \in Z$ phía trên một điểm trong của $\Delta$, nên mọi $z_i \ne 0$. Khi đó $\lambda(t) \cdot z = t' \cdot z$ với $t' \in N$. Do đó $\lambda(t) = t'$, và $t = \beta(\lambda(t)) = 0$.
:::

::: example ex:delz-triangle (Tam giác và khoảng)
Với tam giác có các đỉnh $(0, 0)$, $(c, 0)$, $(0, c)$ ta có $s = (a_1, a_2, c - a_1 - a_2)$. Điều kiện trong @eq:delz-kernel là $t_1 = t_3 = t_2$ trong $\mathbb{R}/\mathbb{Z}$, nên $N$ là đường tròn chéo. Mức là mặt cầu $\pi\lvert z\rvert^2 = c$, và $M_\Delta$ là $\mathbb{C}P^2$ có đường thẳng với diện tích $c$ (@ex:redu-cpn). Ánh xạ mômen là $\pi(\lvert z_1\rvert^2, \lvert z_2\rvert^2)$ trên mặt cầu. Theo cùng cách đó, một khoảng có độ dài $c$ cho $\mathbb{C}P^1$, một mặt cầu có diện tích $c$. Một tích của các đa diện cho tích của các đa tạp, nên một hình chữ nhật có các cạnh $a$ và $b$ cho $S^2 \times S^2$ với các diện tích $a$ và $b$.
:::

## Các bản đồ tại các đỉnh

Cách dựng cho ngay các tọa độ. Cho $v$ là một đỉnh của $\Delta$, cho $\nu_1, \dots, \nu_n$ là các pháp tuyến với $s_i(v) = 0$, và cho $u_1, \dots, u_n$ là cơ sở đối ngẫu của $\mathbb{Z}^n$. Cho $U_v$ là tập các $a \in \Delta$ với $s_i(a) > 0$ với $i > n$.

::: proposition prop:delz-corner-chart (Các bản đồ tại đỉnh) {lean="none: Mathlib has no symplectic quotients"}
Cho $B_v \subseteq \mathbb{C}^n$ là tập các $z$ với $a := v + \pi\sum_{j \le n} \lvert z_j\rvert^2u_j \in U_v$. Khi đó
$$ \Psi_v \colon B_v \to M_\Delta , \qquad \Psi_v(z) = p\Bigl(z_1, \dots, z_n, \sqrt{s_{n + 1}(a)/\pi}, \dots, \sqrt{s_d(a)/\pi}\Bigr) $$ {#eq:delz-corner-chart}
là một vi phôi symplectic từ $(B_v, \omega_0)$ lên $\mu_\Delta^{-1}(U_v)$. Nó đẳng biến đối với tác động có các trọng $u_1, \dots, u_n$ trên $\mathbb{C}^n$, và $\mu_\Delta(\Psi_v(z)) = a$.
:::

::: proof
Với $j \le n$ ta có $s_j(a) = \pi\lvert z_j\rvert^2$. Vậy điểm $\hat\Psi(z)$ trong dấu ngoặc nằm trong $Z$ phía trên $a$, và $\hat\Psi$ trơn vì các căn là căn của các hàm dương. Cả $d - n$ tọa độ cuối là thực, nên chúng đóng góp $0$ vào $\hat\Psi^*\omega_0$. Do đó $\Psi_v^*\omega_\Delta = \omega_0$, và $\Psi_v$ là một vi phôi địa phương.

Nếu $\hat\Psi(z') = t \cdot \hat\Psi(z)$ với $t \in N$, thì $t_i = 0$ với $i > n$, vì các tọa độ này dương. Theo Bước 1 của chứng minh trước, $t = 0$. Vậy $\Psi_v$ đơn ánh. Nếu $z \in Z$ nằm phía trên một điểm của $U_v$, thì $z_i \ne 0$ với $i > n$. Theo Bước 1, có một $t \in N$ làm cho các tọa độ này dương. Vậy $\Psi_v$ là toàn ánh. Mỗi phần tử nâng của $t \in T^n$ lên $T^d$ cho cùng một ánh xạ trên $M_\Delta$, nên ta có thể dùng $\lambda$ của đỉnh $v$. Với $t = \sum_j \tau_j\nu_j$ ta có $\lambda(t) = (\tau_1, \dots, \tau_n, 0, \dots, 0)$ và $\tau_j = \langle u_j, t\rangle$, và điều này cho các trọng.
:::

Vậy $M_\Delta$ được phủ bởi các bản đồ, mỗi đỉnh một bản đồ. Với $\mathbb{C}P^n$, đó là các bản đồ của @prop:darb-ball-in-cpn. Phía trên các điểm trong còn có các tọa độ đơn giản hơn nữa. Cho $\Delta^\circ$ là phần trong của $\Delta$, và
$$ R(a) = p\Bigl(\sqrt{s_1(a)/\pi}, \dots, \sqrt{s_d(a)/\pi}\Bigr) , \qquad a \in \Delta . $$ {#eq:delz-real-part}

::: corollary cor:delz-angle-coordinates (Các góc phía trên phần trong) {lean="none: Mathlib has no symplectic quotients"}
Ánh xạ $T^n \times \Delta^\circ \to \mu_\Delta^{-1}(\Delta^\circ)$, $(t, a) \mapsto t \cdot R(a)$, là một vi phôi. Nó kéo lùi $\omega_\Delta$ thành $\sum_{k = 1}^n dt_k \wedge da_k$.
:::

::: proof
Trong một bản đồ tại đỉnh, $t \cdot R(a)$ có các tọa độ $z_j = \sqrt{s_j/\pi}\,e^{-2\pi i\tau_j}$ với $t = \sum_j \tau_j\nu_j$ và $s_j = \langle a - v, \nu_j\rangle$. Mọi $s_j$ dương. Vậy ánh xạ là một vi phôi, và $\omega_0 = \sum_j d\tau_j \wedge ds_j$. Bây giờ $\sum_k dt_k \wedge da_k = \sum_{j, k} (\nu_j)_k\,d\tau_j \wedge da_k = \sum_j d\tau_j \wedge ds_j$.
:::

::: check chk:delz-construction
1. Tam giác có các đỉnh $(0, 0)$, $(3, 0)$, $(0, 3)$ có phải là một đa diện Delzant không? $M_\Delta$ là gì?
2. Với tam giác $(0, 0)$, $(2, 0)$, $(0, 1)$, các pháp tuyến là $(1, 0)$, $(0, 1)$ và $(-1, -2)$. Tìm $N$, và tìm một điểm của $Z$ có nhóm con ổn định trong $N$ không tầm thường.
3. $N$ là gì với hình chữ nhật $[0, a] \times [0, b]$?
:::
