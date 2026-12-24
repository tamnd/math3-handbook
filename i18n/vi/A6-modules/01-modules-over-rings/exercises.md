---
title: Bài tập
source: content/A6-modules/01-modules-over-rings/exercises.md
source_hash: "20ea6c6d"
translator: agent
reviewed_by: ""
---

::: exercise exr:lmod-z6-z4 {level=1}
Xét $M = \mathbb{Z}/6 \oplus \mathbb{Z}/4$ như một $\mathbb{Z}$-môđun.

1. Tìm số $n > 0$ nhỏ nhất sao cho $nM = 0$, và suy ra $M$ là một môđun trên $\mathbb{Z}/n$.
2. Tìm môđun con $2M$ và số phần tử của nó.
3. Tìm các phần tử $m$ với $2m = 0$. Có bao nhiêu phần tử như vậy?
:::

::: exercise exr:lmod-nilpotent {level=1}
Cho $A = \begin{pmatrix} 1 & -1 \\ 1 & -1 \end{pmatrix}$ trên $\mathbb{Q}$, và cho $V_A$ là $\mathbb{Q}[x]$-môđun của @sec:lmod-concrete.

1. Chứng minh rằng $A^2 = 0$, do đó $x^2$ triệt tiêu $V_A$.
2. Tìm mọi môđun con của $V_A$.
3. Tìm một ma trận khả nghịch $P$ với $PAP^{-1} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, và từ đó suy ra một đẳng cấu giữa $V_A$ và $V_N$.
:::

::: exercise exr:lmod-left-ideals {level=1}
Cho $W$ là một không gian con của không gian các hàng $k^2$, và cho $L_W$ là tập các ma trận trong $M_2(k)$ có cả hai hàng nằm trong $W$.

1. Chứng minh rằng $L_W$ là một iđêan trái của $M_2(k)$ có số chiều $2\dim W$.
2. Chứng minh rằng mọi iđêan trái của $M_2(k)$ có số chiều $2$ đều là $L_W$ với một đường thẳng $W$ nào đó. (Gợi ý: một ma trận khác không $A$ trong iđêan có một hàng $w \neq 0$, chẳng hạn hàng $i$, và $E_{1i}A$ và $E_{2i}A$ đặt hàng đó vào hàng này hoặc hàng kia.)
3. $M_2(\mathbb{F}_2)$ có bao nhiêu iđêan trái có số chiều $2$?
:::

::: exercise exr:lmod-matrices-bimodule {level=1}
Chứng minh rằng các ma trận $m \times n$ trên $k$ tạo thành một $(M_m(k), M_n(k))$-song môđun. Tập các ma trận $m \times n$ có cột cuối bằng $0$ có phải là một song môđun con không?
:::

::: exercise exr:lmod-transpose-op {level=2}
Cho $R$ là một vành và $n \geq 1$.

1. Chứng minh rằng phép chuyển vị là một đẳng cấu vành $M_n(R)^{\mathrm{op}} \to M_n(R^{\mathrm{op}})$.
2. Suy ra $M_n(k) \cong M_n(k)^{\mathrm{op}}$ với mọi trường $k$.
3. Dùng phép chuyển vị để biến các hàng $k^n$, một $M_n(k)$-môđun phải, thành một $M_n(k)$-môđun trái, và chứng minh rằng môđun này đẳng cấu với môđun các cột.
:::

::: exercise exr:lmod-end-zn {level=2}
Cho $n \geq 2$.

1. Chứng minh rằng $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/n) \cong \mathbb{Z}/n$ như các vành.
2. Chứng minh rằng các phần tử lũy đẳng của $\mathbb{Z}/n$ tương ứng với các cách phân tích $n = ab$ với $\gcd(a, b) = 1$, và rằng nếu $n$ có $r$ ước nguyên tố phân biệt thì có $2^r$ phần tử lũy đẳng.
3. Liệt kê các phần tử lũy đẳng của $\mathbb{Z}/60$ và sự phân tích của $\mathbb{Z}/60$ mà mỗi phần tử cho ta.
:::

::: exercise exr:lmod-c2-modules {level=2}
Cho $C_2 = \{1, g\}$. Một $\mathbb{Q}[C_2]$-môđun có số chiều $2$ là $\mathbb{Q}^2$ cùng với một ma trận $T$ ứng với $g$, thỏa $T^2 = I$.

1. Chứng minh rằng $T$ chéo hóa được, với các trị riêng thuộc $\{1, -1\}$. (Gợi ý: $v = \frac12(v + Tv) + \frac12(v - Tv)$.)
2. Suy ra có đúng ba môđun như vậy, sai khác đẳng cấu, và chỉ ra chúng.
3. Trên $\mathbb{F}_2$, chứng minh rằng $T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ cho một $\mathbb{F}_2[C_2]$-môđun không phải là tổng trực tiếp của hai đường thẳng. Bước nào của phần 1 không còn đúng?
:::

::: exercise exr:lmod-quaternion-op {level=2}
Chứng minh rằng $q \mapsto \bar q$ là một đẳng cấu vành $\mathbb{H} \to \mathbb{H}^{\mathrm{op}}$. Suy ra mọi $\mathbb{H}$-môđun phải là một $\mathbb{H}$-môđun trái với $q \cdot m = m\bar q$, và viết tác động trái của $i$ lên môđun phải $\mathbb{H}$.
:::

::: exercise exr:lmod-ibn-op {level=2}
Chứng minh rằng $R$ có số cơ sở bất biến khi và chỉ khi $R^{\mathrm{op}}$ có số cơ sở bất biến. (Gợi ý: chuyển vị các ma trận của @prop:lmod-iso-matrices.) Vậy ta có thể phát biểu điều kiện này bằng môđun phải.
:::

::: exercise exr:lmod-rotation-c3 {level=2}
Cho $C_3 = \langle g \rangle$ tác động lên $\mathbb{R}^2$ bằng phép quay $T$ một góc $2\pi/3$, như trong @fig:lmod-group-action.

1. Chứng minh rằng $\mathbb{R}[C_3]$-môđun $\mathbb{R}^2$ chỉ có các môđun con $0$ và $\mathbb{R}^2$.
2. Trên $\mathbb{C}$, tìm các môđun con của $\mathbb{C}^2$ với cùng ma trận $T$.
3. Tìm $\operatorname{End}_{\mathbb{R}[C_3]}(\mathbb{R}^2)$, và chứng minh rằng nó là một trường đẳng cấu với $\mathbb{C}$.
:::

::: exercise exr:lmod-compute-pairs {level=2 compute=true}
Một cấu trúc $k[x, y]$-môđun trên $k^2$ là một cặp $(A_1, A_2)$ gồm hai ma trận $2 \times 2$ với $A_1A_2 = A_2A_1$, và hai cặp $(A_1, A_2)$ và $(B_1, B_2)$ cho các môđun đẳng cấu đúng khi $(B_1, B_2) = (PA_1P^{-1}, PA_2P^{-1})$ với một ma trận khả nghịch $P$ nào đó. Trên $\mathbb{F}_2$, hãy viết một chương trình liệt kê các cặp giao hoán và xếp chúng vào các lớp. Có bao nhiêu cặp và bao nhiêu lớp? Hãy kiểm tra số cặp bằng tay từ số chiều của các tâm hóa tử.
:::

::: exercise exr:lmod-lean-units {level=2 lean=true}
Trong Mathlib, ma trận đơn vị cơ sở $E_{ij}$ với phần tử $a$ là `Matrix.single i j a`. Chứng minh rằng $E_{12}$ và $E_{21}$ không giao hoán trong $M_2(\mathbb{Z})$. Các chỉ số chạy trên `Fin 2`, nên $E_{12}$ là `Matrix.single 0 1 1`.

```lean
example : Matrix.single (0 : Fin 2) (1 : Fin 2) (1 : ℤ) * Matrix.single 1 0 1 ≠
    Matrix.single 1 0 1 * Matrix.single 0 1 1 := by
  sorry
```

Hai tích này bằng gì?
:::

::: exercise exr:lmod-end-right {level=3}
Chứng minh dạng tương tự của @thm:lmod-end-of-r cho môđun phải: vành các tự đồng cấu của môđun phải $R_R$ đẳng cấu với chính $R$, qua $a \mapsto \lambda_a$ với $\lambda_a(r) = ar$. Vì sao ở đây không có vành đối? Suy ra nếu $R$ giao hoán thì cả hai định lý đều nói rằng $\operatorname{End}_R(R) \cong R$.
:::

::: exercise exr:lmod-t2-summands {level=3}
Cho $R = T_2(k)$, vành các ma trận tam giác trên $2 \times 2$.

1. Tìm mọi phần tử lũy đẳng của $R$. (Gợi ý: đường chéo của một phần tử lũy đẳng là $(0, 0)$, $(1, 0)$, $(0, 1)$ hoặc $(1, 1)$.)
2. Chứng minh rằng ${}_R R = Re_{11} \oplus Re_{22}$, và mô tả $Re_{11}$ và $Re_{22}$ như các môđun, dựa vào môđun các cột.
3. Dùng @thm:lmod-end-of-r và @thm:lmod-summands-idempotents để tìm mọi cách phân tích ${}_R R = N \oplus K$ với $N$ và $K$ khác không. Có phải $N$ và $K$ luôn đẳng cấu với $Re_{11}$ và $Re_{22}$ không?
:::

::: exercise exr:lmod-double-commutant {level=3}
Cho $J = J_3(0)$ là khối Jordan lũy linh cỡ $3$ trên $k$.

1. Chứng minh rằng tâm hóa tử $\{J\}'$ là tập các đa thức $a + bJ + cJ^2$, và có số chiều $3$.
2. Chứng minh rằng tâm hóa tử kép $\{J\}''$ bằng $\{J\}'$.
3. Chạy @alg:lmod-commutant bằng tay trên $9$ ẩn của phần 1, hoặc bằng gói chương trình, và kiểm tra số chiều $3$.
:::

::: exercise exr:lmod-weyl-charp {level=3}
Cho $k$ là một trường có đặc số $p > 0$, và cho $A_1$ là thương của đại số tự do $k\langle X, \partial \rangle$ của @ex:lmod-path-algebras theo iđêan hai phía sinh bởi $\partial X - X\partial - 1$, sao cho @eq:lmod-weyl đúng trong $A_1$. (Trên một trường có đặc số $p$, vành này lớn hơn vành các toán tử của @def:lmod-weyl-algebra, vì $\partial^p$ tác động như $0$ trên $k[x]$.)

1. Chứng minh rằng phép nhân với $x$ và đạo hàm $d/dx$ tác động trên thương $k[x]/(x^p)$, và chúng thỏa mãn @eq:lmod-weyl. Vậy $A_1$ có một môđun có số chiều $p$, khác với trường hợp đặc số $0$.
2. Chứng minh rằng mọi $A_1$-môđun có số chiều hữu hạn $n$ trên $k$ đều có $p \mid n$. (Gợi ý: lập luận dùng vết của @prop:lmod-weyl-no-finite.)
3. Chứng minh rằng $X^p$ và $\partial^p$ giao hoán với $X$ và $\partial$ trong $A_1$, nên chúng nằm trong tâm của $A_1$.
:::

::: exercise exr:lmod-kronecker {level=4 source=gabriel1972}
Một biểu diễn của quiver Kronecker có vectơ số chiều $(1, 1)$ là một cặp vô hướng $(a, b)$, tức là hai ánh xạ $k \to k$.

1. Chứng minh rằng $(a, b)$ và $(a', b')$ đẳng cấu khi và chỉ khi $(a', b') = c(a, b)$ với một $c \neq 0$ nào đó.
2. Chứng minh rằng $(0, 0)$ phân tích được và mọi cặp khác đều không phân tích được. Suy ra các biểu diễn không phân tích được có số chiều $(1, 1)$ tương ứng với các điểm của đường thẳng xạ ảnh trên $k$.
3. Kết luận rằng trên một trường vô hạn, quiver Kronecker có vô hạn biểu diễn không phân tích được, khác với $A_2$. Điều này phù hợp với định lý Gabriel, vì đồ thị của quiver Kronecker không phải là một sơ đồ Dynkin.
:::

::: exercise exr:lmod-hamilton {level=4 source=hamilton1844}
Hamilton định nghĩa các quaternion bởi $i^2 = j^2 = k^2 = ijk = -1$. Xét $\mathbb{H}$ như một môđun trái trên chính nó.

1. Chứng minh rằng nó chỉ có các môđun con $0$ và $\mathbb{H}$.
2. Dùng @thm:lmod-end-of-r và @exr:lmod-quaternion-op để chứng minh rằng $\operatorname{End}_\mathbb{H}(\mathbb{H}) \cong \mathbb{H}$.
3. Với $\mathbb{C} = \mathbb{R} + \mathbb{R}i$ tác động từ bên phải, $\mathbb{H}$ có $\mathbb{C}$-cơ sở $1$, $j$. Viết các ma trận phức $2 \times 2$ của phép nhân trái với $i$, $j$ và $k$, và dùng chúng để kiểm tra $ijk = -1$.
4. Chứng minh rằng $\mathbb{R}^4 = \mathbb{H}$ với phép nhân trái là một môđun trên $\mathbb{H}$, nhưng $\mathbb{R}^3$ không là môđun trên $\mathbb{H}$ với bất kỳ tác động nào. (Gợi ý: một môđun trên một vành chia là một không gian vectơ trên vành chia đó.)
:::
