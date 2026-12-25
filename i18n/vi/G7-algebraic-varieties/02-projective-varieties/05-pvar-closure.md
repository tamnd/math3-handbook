---
title: "Bao đóng xạ ảnh"
source: content/G7-algebraic-varieties/02-projective-varieties/05-pvar-closure.md
source_hash: "7520f633"
translator: agent
reviewed_by: ""
---

## Thuần nhất hóa

Một đa tạp afin trong $\mathbb{A}^n \cong U_0$ có một bao đóng trong $\mathbb{P}^n$. Để tìm các phương trình của nó, ta cần các dạng trong chứng minh của @prop:pvar-pieces.

::: definition def:pvar-homogenization (Thuần nhất hóa)
Cho $f \in k[x_1, \dots, x_n]$ khác không có bậc $d$. Phép **thuần nhất hóa** cho từ $f$ dạng
$$ f^{\mathrm{h}} = x_0^d \, f\!\left( \frac{x_1}{x_0}, \dots, \frac{x_n}{x_0} \right) \in S_d . $$
Phép **khử thuần nhất hóa** cho từ một dạng $F \in S$ đa thức $F(1, x_1, \dots, x_n)$.
:::

::: lean def:pvar-homogenization
:::

Trong thực hành mỗi đơn thức của $f$ nhận lũy thừa của $x_0$ nâng bậc của nó lên $d$. Với $f = x_2 - x_1^2$ ta được $f^{\mathrm{h}} = x_0x_2 - x_1^2$. Trong mặt phẳng với các chữ $x, y, z$ biến thêm vào là $z$, và thuần nhất hóa của $y^2 - x^3 + x$ là $y^2z - x^3 + xz^2$.

::: lemma lem:pvar-homogenization (Các quy tắc thuần nhất hóa) {lean="none: the rules for homogenization and dehomogenization need the degrees of the terms of products of multivariate polynomials, which Mathlib does not give as a short proof"}
Cho $f$ và $g$ là các đa thức khác không trong $k[x_1, \dots, x_n]$, và cho $F \ne 0$ là một dạng trong $S$.

1. Khử thuần nhất hóa của $f^{\mathrm{h}}$ là $f$, và $x_0$ không là ước của $f^{\mathrm{h}}$.
2. Nếu $f$ là khử thuần nhất hóa của $F$ thì $F = x_0^e f^{\mathrm{h}}$, trong đó $x_0^e$ là lũy thừa cao nhất của $x_0$ là ước của $F$.
3. $(fg)^{\mathrm{h}} = f^{\mathrm{h}} g^{\mathrm{h}}$.
:::

::: proof
@exr:pvar-homogenize-product chứng minh phần 3.

1. Đặt $x_0 = 1$ trong định nghĩa. Một đơn thức của $f$ có bậc $d$ không nhận nhân tử $x_0$ nào, nên $x_0 \nmid f^{\mathrm{h}}$.
2. Viết $F = \sum_j x_0^j F_j$, trong đó $F_j$ là một dạng bậc $\deg F - j$ theo $x_1, \dots, x_n$. Các $F_j$ có các bậc khác nhau, nên $f = \sum_j F_j$ khác $0$, và $\deg f = \deg F - e$ với chỉ số $e$ nhỏ nhất mà $F_e \ne 0$. Lũy thừa $x_0^e$ này là lũy thừa cao nhất của $x_0$ trong $F$. Bây giờ $f^{\mathrm{h}} = \sum_j x_0^{\deg f - (\deg F - j)} F_j = \sum_j x_0^{j - e} F_j$, và $x_0^e f^{\mathrm{h}} = F$.
:::

## Bao đóng của một đa tạp afin

::: definition def:pvar-closure (Bao đóng xạ ảnh)
Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin. Với $\mathbb{A}^n = U_0 \subseteq \mathbb{P}^n$, ta gọi là **bao đóng xạ ảnh** $\overline{X}$ của $X$ bao đóng của $X$ trong $\mathbb{P}^n$. Các điểm của $\overline{X}$ với $x_0 = 0$ là *các điểm ở vô cực* của $X$.
:::

::: lean def:pvar-closure
:::

::: theorem thm:pvar-closure (Các phương trình của bao đóng) {lean="none: Mathlib has no projective closure of an affine variety and no homogenization of an ideal, so the equations of the closure have no statement there"}
Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin, và cho $J \subseteq S$ là iđêan sinh bởi mọi $f^{\mathrm{h}}$ với $f \in I(X)$, $f \ne 0$. Khi đó $I(\overline{X}) = J$ và $\overline{X} = V(J)$. Hơn nữa $\overline{X} \cap \mathbb{A}^n = X$.
:::

::: proof
Cho $F \ne 0$ là một dạng với khử thuần nhất hóa $f$. Theo @lem:pvar-homogenization, $F = x_0^ef^{\mathrm{h}}$. Tại một điểm $(a_1, \dots, a_n)$ của $\mathbb{A}^n$ dạng $F$ bằng không khi và chỉ khi $f(a_1, \dots, a_n) = 0$. Vậy $F$ triệt tiêu trên $X$ khi và chỉ khi $f \in I(X)$. Trong trường hợp đó $F \in J$. Ngược lại mỗi phần tử sinh $f^{\mathrm{h}}$ của $J$ triệt tiêu trên $X$. Vậy các dạng trong $J$ chính là các dạng triệt tiêu trên $X$.

Bao đóng của $X$ là giao của mọi tập đóng $V(T)$ chứa $X$. Đó là các tập mà mọi dạng trong $T$ triệt tiêu trên $X$, nghĩa là $T \subseteq J$. Tập nhỏ nhất trong số chúng là $V(J)$, nên $\overline{X} = V(J)$. Một dạng triệt tiêu trên $X$ thì triệt tiêu trên $\overline{X}$, vì tập không điểm của nó là đóng. Vậy $\overline{X}$ và $X$ có cùng các dạng, là các dạng của $J$. Cả $I(\overline{X})$ và $J$ được sinh bởi các dạng, nên $I(\overline{X}) = J$.

Cuối cùng cho $a \in \mathbb{A}^n$ nằm trong $V(J)$. Khi đó $f(a) = f^{\mathrm{h}}(1, a_1, \dots, a_n) = 0$ với mọi $f \in I(X)$, và $a \in X$, vì $X$ là tập không điểm của $I(X)$.
:::

Với một phương trình thì không có gì trục trặc, và các điểm ở vô cực đến từ các số hạng có bậc cao nhất.

::: corollary cor:pvar-hypersurface-closure (Bao đóng của một siêu mặt) {lean="none: Mathlib has no projective closure of an affine variety, so the closure of a hypersurface and its points at infinity have no statement there"}
Cho $f \in k[x_1, \dots, x_n]$ có bậc $d \ge 1$, và cho $f_d$ là phần thuần nhất bậc $d$ của nó. Bao đóng xạ ảnh của $V(f)$ là $V(f^{\mathrm{h}})$. Các điểm ở vô cực của nó là các điểm $[0 : a_1 : \dots : a_n]$ với $f_d(a_1, \dots, a_n) = 0$.
:::

::: proof
Cho $f = c\,p_1^{m_1} \cdots p_r^{m_r}$ với các $p_i$ bất khả quy khác nhau, và cho $g = p_1 \cdots p_r$. Khi đó $I(V(f)) = (g)$ theo @prop:avar-hypersurface. Mỗi phần tử khác không của $(g)$ là $hg$, với thuần nhất hóa $h^{\mathrm{h}}g^{\mathrm{h}}$. Vậy iđêan $J$ của định lý là $(g^{\mathrm{h}})$. Theo quy tắc tích $f^{\mathrm{h}} = c\,(p_1^{\mathrm{h}})^{m_1} \cdots (p_r^{\mathrm{h}})^{m_r}$ có cùng các không điểm với $g^{\mathrm{h}} = p_1^{\mathrm{h}} \cdots p_r^{\mathrm{h}}$. Nếu ta đặt $x_0 = 0$ trong $f^{\mathrm{h}}$ thì chỉ còn lại các số hạng không có $x_0$, và tổng của chúng là $f_d$.
:::

::: example ex:pvar-closures (Ba bao đóng trong mặt phẳng)
Ở đây đường thẳng ở vô cực là $z = 0$.

- Parabol $y = x^2$ có bao đóng $x^2 = yz$. Với $z = 0$ ta được $x^2 = 0$, nên điểm duy nhất ở vô cực là $[0 : 1 : 0]$, là phương của trục.
- Hypebol $xy = 1$ có bao đóng $xy = z^2$. Với $z = 0$ ta được $xy = 0$. Các điểm ở vô cực là $[1 : 0 : 0]$ và $[0 : 1 : 0]$, là các phương của hai đường tiệm cận.
- Đường bậc ba $y = x^3$ có bao đóng $yz^2 = x^3$. Với $z = 0$ ta được $x^3 = 0$, và điểm duy nhất ở vô cực lại là $[0 : 1 : 0]$.
:::

Parabol và đường bậc ba có cùng một điểm ở vô cực, nhưng chúng trông khác nhau ở gần điểm đó. Trong mảnh $y \ne 0$ điểm này là gốc tọa độ. Với $y = 1$ parabol trở thành $z = x^2$, một cung trông trơn. Đường bậc ba trở thành $z^2 = x^3$, một đường cong có một điểm nhọn, là một *điểm lùi* (@fig:pvar-cubic-infinity). Chương 5 nói một điểm trơn nghĩa là gì, và chứng tỏ rằng một điểm lùi thì không trơn.

::: figure fig:pvar-cubic-infinity {fig=g7-pvar-cubic-infinity width=0.92}
Đường cong $yz^2 = x^3$ trong hai mảnh. (a) Mảnh $z = 1$: đồ thị của $y = x^3$. (b) Mảnh $y = 1$: đường cong $z^2 = x^3$ gần điểm ở vô cực $[0 : 1 : 0]$, nơi nó có một điểm lùi. Các con số là các giá trị của $t$ của các điểm $[t : t^3 : 1]$, là $(t^{-2}, t^{-3})$ ở (b).
:::

::: example ex:pvar-two-ellipses (Hai elip)
Trên $\mathbb{C}$ lấy $x^2 + 4y^2 = 4$ và $4x^2 + y^2 = 4$. Bốn lần phương trình thứ nhất trừ phương trình thứ hai là $15y^2 = 12$, nên $y^2 = \tfrac45$, và khi đó $x^2 = 4 - \tfrac{16}{5} = \tfrac45$. Hai elip gặp nhau tại bốn điểm với $x^2 = y^2 = \tfrac45$. Ở vô cực ta cần $x^2 + 4y^2 = 0$ và $4x^2 + y^2 = 0$. Điều này cho $x = y = 0$, và đó không phải là một điểm. Vậy các bao đóng gặp nhau tại bốn điểm, tất cả là các điểm thực của mặt phẳng afin.
:::

## Các phần tử sinh là không đủ

@thm:pvar-closure đòi hỏi thuần nhất hóa của *mọi* phần tử của $I(X)$. Khi $I(X)$ có nhiều phần tử sinh, các thuần nhất hóa của chúng có thể xác định một tập lớn hơn.

::: example ex:pvar-extra-line (Một đường thẳng không thuộc về bao đóng)
Cho $X = \{ (t, t^2, t^3) : t \in k \}$ trong $\mathbb{A}^3$. Iđêan $I(X)$ được sinh bởi $x_2 - x_1^2$ và $x_3 - x_1^3$: modulo hai đa thức này mọi đa thức là một đa thức theo $x_1$, và một đa thức triệt tiêu với mọi $x_1 = t$ thì bằng $0$. Hãy thuần nhất hóa các phần tử sinh:
$$ x_0x_2 - x_1^2 , \qquad x_0^2x_3 - x_1^3 . $$ {#eq:pvar-two-generators}
Nếu $x_0 = 0$ thì cả hai phương trình nói rằng $x_1 = 0$. Vậy tập không điểm chứa cả đường thẳng $x_0 = x_1 = 0$, và nó không nằm trong bao đóng của $X$. Đa thức $x_1x_3 - x_2^2$ cũng nằm trong $I(X)$, vì $t \cdot t^3 = (t^2)^2$, và nó đã là một dạng. Trên đường thẳng $x_0 = x_1 = 0$ nó nói rằng $x_2 = 0$. Vậy bao đóng có nhiều nhất một điểm ở vô cực, là $[0 : 0 : 0 : 1]$. @prop:pvar-twisted-cubic chứng tỏ rằng điểm này nằm trong bao đóng, và bao đóng là tập không điểm của ba dạng bậc $2$.
:::

Thuật toán tìm đủ các phần tử sinh của $I(X)$ dùng một cơ sở Gröbner cho một thứ tự so sánh các bậc trước [@coxlittleoshea2015, Chapter 8].

::: check chk:pvar-closure
1. Thuần nhất hóa $y^2 = x^3 + x^2$ và tìm các điểm ở vô cực.
2. Trong mảnh $y \ne 0$, bao đóng của $y = x^4$ cho đường cong afin nào?
3. Cho một dạng $F$ mà $V(F)$ không phải là bao đóng của $V(F) \cap \mathbb{A}^2$.
:::
