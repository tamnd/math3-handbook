---
title: "Nhóm symplectic"
source: content/G16-symplectic-geometry/01-linear-algebra/03-slin-group.md
source_hash: "a1635540"
translator: agent
reviewed_by: ""
---

Các ánh xạ symplectic từ $\mathbb{R}^{2n}$ vào chính nó lập thành một nhóm ma trận. C8 đã cho các phép kiểm tra cho các phần tử của nó (@prop:cano-linear). Điều mới ở đây là các trị riêng, đại số Lie của nó và giao của nó với nhóm unita.

## Các ma trận giữ nguyên dạng

::: definition def:slin-group (Nhóm symplectic) {lean="none: Mathlib has Matrix.symplecticGroup, but not the group of a symplectic vector space, and math3-lean has no tie for it yet"}
**Nhóm symplectic** $\operatorname{Sp}(2n)$ là nhóm các ma trận thực $P$ cỡ $2n \times 2n$ với $\omega_0(Pv, Pw) = \omega_0(v, w)$ với mọi $v, w \in \mathbb{R}^{2n}$. Với một không gian vectơ symplectic $(V, \omega)$, nhóm các ánh xạ symplectic $V \to V$ của nó là $\operatorname{Sp}(V, \omega)$.
:::

Một ma trận symplectic có nghịch đảo, vì $Pv = 0$ cho $\omega_0(v, w) = 0$ với mọi $w$. Các cột của $P$ lập thành một cơ sở symplectic, và mỗi cơ sở symplectic đều có được theo cách này. Một số sách còn viết $Sp(n)$ cho một nhóm compact gồm các ma trận quaternion.

Ta đồng nhất $\mathbb{R}^{2n}$ với $\mathbb{C}^n$ qua $z_j = q_j + ip_j$. Cho $J_0$ là phép nhân với $i$. Viết thành ma trận với các khối cỡ $n$,
$$ J_0 = \begin{pmatrix} 0 & -I \\ I & 0 \end{pmatrix} , \qquad J_0(q, p) = (-p, q) , \qquad J_0^2 = -I , \qquad J_0^{\mathsf T} = -J_0 . $$ {#eq:slin-j0}
Từ công thức @eq:slin-standard-form ta đọc ra
$$ \omega_0(v, w) = \langle J_0v, w \rangle , \qquad \langle v, w \rangle = \omega_0(v, J_0w) , \qquad \sum_j z_j(v)\,\overline{z_j(w)} = \langle v, w \rangle - i\,\omega_0(v, w) . $$ {#eq:slin-hermitian}
Ma trận mà C8 gọi là $J$ chính là $-J_0$, nên ở đó trường của $H$ là $J\nabla H$ còn ở đây là $X_H = -J_0\nabla H$. Dạng và trường thì như nhau. Viết theo ma trận, $P$ là symplectic khi và chỉ khi
$$ P^{\mathsf T}J_0P = J_0 , \quad\text{hoặc}\quad PJ_0P^{\mathsf T} = J_0 , \quad\text{hoặc}\quad P^{-1} = -J_0P^{\mathsf T}J_0 . $$ {#eq:slin-matrix-tests}
Đây là @prop:cano-linear, với các điều kiện không đổi khi $J$ trở thành $-J$. Phép kiểm tra thứ hai nói rằng $P^{\mathsf T}$ cũng là symplectic, nên các hàng của $P$ cũng lập thành một cơ sở symplectic. Cũng mệnh đề đó cho $\det P = 1$. Lý do là $P$ còn giữ nguyên tích $\omega_0 \wedge \dots \wedge \omega_0$ có $n$ nhân tử, bằng $\pm n!$ nhân với dạng thể tích.

## Các nhóm trị riêng

::: proposition prop:slin-eigenvalues (Trị riêng của một ma trận symplectic) {lean="none: Mathlib has the group and its determinant, but not the symmetry of the eigenvalues"}
Cho $P \in \operatorname{Sp}(2n)$, và cho $\lambda \in \mathbb{C}$ là một trị riêng của $P$ có bội đại số $m$. Khi đó $1/\lambda$, $\bar\lambda$ và $1/\bar\lambda$ là các trị riêng có bội $m$. Nếu $1$ hoặc $-1$ là một trị riêng, thì bội của nó là số chẵn.
:::

::: proof
Theo @eq:slin-matrix-tests, $P^{-1} = J_0^{-1}P^{\mathsf T}J_0$, nên $P^{-1}$ đồng dạng với $P^{\mathsf T}$ và có cùng đa thức đặc trưng với $P$. Các trị riêng của $P^{-1}$ là nghịch đảo của các trị riêng của $P$. Vậy $\lambda$ và $1/\lambda$ có cùng bội. Đa thức này là thực, nên $\bar\lambda$ cũng có cùng bội với $\lambda$.

Các trị riêng khác $1$ và $-1$ chia thành các cặp $\{ \lambda, 1/\lambda \}$ có hai phần tử khác nhau và có tích $1$. Vậy số trị riêng bằng $1$ hoặc $-1$ là số chẵn, khi ta tính cả bội. Tích của mọi trị riêng là $\det P = 1$. Vậy $-1$ có bội chẵn, và khi đó $1$ cũng có bội chẵn.
:::

Vậy một trị riêng nằm ngoài đường thẳng thực và ngoài đường tròn đơn vị thuộc một nhóm bốn trị riêng. Một trị riêng thực khác $1$ và $-1$ thuộc một cặp $\lambda, 1/\lambda$, và một trị riêng trên đường tròn đơn vị thuộc một cặp $\lambda, \bar\lambda$ (@fig:slin-eigenvalues). Cho $P$ thay đổi liên tục. Một trị riêng đơn trên đường tròn không thể rời đường tròn: ở ngoài đường tròn, $\lambda$ và $1/\bar\lambda$ sẽ là hai trị riêng gần cùng một điểm.

::: figure fig:slin-eigenvalues {fig=g16-slin-eigenvalues width=0.95}
Các nhóm trị riêng của một ma trận symplectic và đường tròn đơn vị. (a) Các cặp của $\lambda$ và $\kappa$ trên đường tròn đơn vị. (b) Hai cặp trên đường thẳng thực. (c) Một nhóm bốn trị riêng $\lambda, \bar\lambda, 1/\lambda, 1/\bar\lambda$. Trong (c) mỗi đường nét đứt qua $0$ nối một trị riêng với nghịch đảo của số phức liên hợp của nó.
:::

## Đại số Lie

Nhóm $\operatorname{Sp}(2n)$ là một nhóm con đóng của $\mathrm{GL}_{2n}(\mathbb{R})$, nên nó là một nhóm Lie theo @thm:lgp-closed-subgroup.

::: proposition prop:slin-lie-algebra (Các hàm Hamilton toàn phương) {lean="none: Mathlib has the Lie algebra of the group, but not the group as a Lie group"}
Đại số Lie của $\operatorname{Sp}(2n)$ là
$$ \mathfrak{sp}(2n) = \{ X : X^{\mathsf T}J_0 + J_0X = 0 \} = \{ -J_0S : S \text{ đối xứng} \} . $$ {#eq:slin-lie-algebra}
Số chiều của nó, và số chiều của $\operatorname{Sp}(2n)$, là $n(2n + 1)$. Trường $z \mapsto -J_0Sz$ là trường Hamilton của $\frac12\langle Sz, z \rangle$.
:::

::: proof
Theo @thm:lgp-closed-subgroup, $X$ thuộc đại số Lie khi và chỉ khi $e^{tX^{\mathsf T}}J_0e^{tX} = J_0$ với mọi $t$. Đạo hàm tại $t = 0$ cho $X^{\mathsf T}J_0 + J_0X = 0$. Ngược lại, phương trình này làm cho đạo hàm của $e^{tX^{\mathsf T}}J_0e^{tX}$ bằng không với mọi $t$. Đặt $S = J_0X$, nên $X = -J_0S$. Phương trình nói rằng $X^{\mathsf T}J_0 = -S$, và $X^{\mathsf T}J_0 = S^{\mathsf T}J_0J_0 = -S^{\mathsf T}$. Vậy nó đúng khi và chỉ khi $S$ đối xứng. Các ma trận đối xứng cỡ $2n$ có số chiều $2n(2n + 1)/2$. Gradient của $\frac12\langle Sz, z \rangle$ là $Sz$, và $X_H = -J_0\nabla H$.
:::

Chẳng hạn $S = 2\pi I$ cho $H = \pi|z|^2$, và dòng là $e^{-2\pi tJ_0}$, tức là $z \mapsto e^{-2\pi it}z$. Nó quay mỗi mặt phẳng của $q_j$ và $p_j$ theo chiều kim đồng hồ, một vòng trong mỗi đơn vị thời gian.

## Các ma trận unita

Một ma trận phức $X + iY$ cỡ $n \times n$ tác động lên $\mathbb{C}^n = \mathbb{R}^{2n}$ như ma trận thực có các khối $X, -Y$ ở hàng thứ nhất và $Y, X$ ở hàng thứ hai. Các ma trận thực có dạng này là các ma trận giao hoán với $J_0$. Theo nghĩa này, $\mathrm{GL}_n(\mathbb{C})$ và $U(n)$ là các nhóm con của $\mathrm{GL}_{2n}(\mathbb{R})$.

::: proposition prop:slin-unitary (Hai trong ba) {lean="none: planned for the Lean file of this chapter"}
Giao của hai nhóm bất kỳ trong các nhóm $\operatorname{Sp}(2n)$, $O(2n)$ và $\mathrm{GL}_n(\mathbb{C})$ là $U(n)$.
:::

::: proof
Ma trận $P$ thuộc $O(2n)$ nếu $P^{\mathsf T}P = I$, thuộc $\mathrm{GL}_n(\mathbb{C})$ nếu $PJ_0 = J_0P$, và thuộc $\operatorname{Sp}(2n)$ nếu $P^{\mathsf T}J_0P = J_0$. Nếu $P^{\mathsf T} = P^{-1}$, thì điều kiện thứ ba chính là điều kiện thứ hai. Nếu $P$ giao hoán với $J_0$ và là symplectic, thì $J_0 = P^{\mathsf T}J_0P = P^{\mathsf T}PJ_0$, nên $P^{\mathsf T}P = I$. Vậy hai điều kiện bất kỳ kéo theo điều kiện thứ ba. Một ma trận phức là unita khi và chỉ khi nó giữ nguyên tích Hermite trong @eq:slin-hermitian. Phần thực của tích này là tích trong, và phần ảo là $-\omega_0$. Vậy $U(n)$ là tập các ma trận thỏa mãn cả ba điều kiện.
:::

Với $n = 1$, nhóm $\operatorname{Sp}(2)$ là $SL(2, \mathbb{R})$ có số chiều $3$, và $U(1)$ là nhóm các phép quay.

::: check chk:slin-group
1. Ma trận $P \in \operatorname{Sp}(4)$ có trị riêng $\frac12(1 + i)$. Tìm ba trị riêng còn lại.
2. Một ma trận trong $\operatorname{Sp}(4)$ có thể có các trị riêng $2, \frac12, 1, -1$ hay không?
3. Tìm ma trận $S$ và hàm Hamilton toàn phương ứng với $X = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ trong $\mathfrak{sp}(2)$.
4. Cho $P$ là một ma trận symplectic đồng thời đối xứng và trực giao. Chứng tỏ rằng $P^2 = I$ và $P$ tuyến tính phức.
:::
