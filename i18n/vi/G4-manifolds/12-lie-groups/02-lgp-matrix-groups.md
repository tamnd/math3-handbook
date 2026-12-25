---
title: Các nhóm ma trận
source: content/G4-manifolds/12-lie-groups/02-lgp-matrix-groups.md
source_hash: "569b13cf"
translator: agent
reviewed_by: ""
---

Các phép quay của mặt phẳng là các ma trận $\begin{pmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{pmatrix}$, và tích của chúng cộng các góc lại, như với $e^{it} \in S^1$. Vậy $SO(2)$ và $S^1$ là cùng một nhóm Lie dưới hai dạng, một dạng nằm trong $\mathrm{GL}_2(\mathbb{R})$ và một dạng nằm trong $\mathbb{C}$. Nhiều nhóm Lie nằm trong $\mathrm{GL}_n(\mathbb{R})$ dưới dạng các tập mức, và Chương 3 đã tìm ra một vài nhóm như vậy.

## Các nhóm con là đa tạp con

Cho $H$ là một nhóm con của một nhóm Lie $G$ đồng thời là một đa tạp con nhúng. Phép nhân $H \times H \to G$ là thu hẹp của $m$, nên nó trơn, và các giá trị của nó nằm trong $H$. Theo @thm:sie-immersed-smooth, nó trơn khi xem là ánh xạ vào $H$, và điều tương tự đúng với phép lấy nghịch đảo. Vậy $H$ là một nhóm Lie.

::: definition def:lgp-matrix-lie-group (Nhóm Lie ma trận)
Một **nhóm Lie ma trận** là một nhóm con của $\mathrm{GL}_n(\mathbb{R})$ vừa là một tập con đóng vừa là một đa tạp con nhúng của $\mathrm{GL}_n(\mathbb{R})$.
:::

::: lean def:lgp-matrix-lie-group
:::

Theo @sec:lgp-closed-subgroups, điều kiện thứ hai suy ra từ điều kiện thứ nhất: mỗi nhóm con đóng của $\mathrm{GL}_n(\mathbb{R})$ là một đa tạp con. Một ma trận phức $A + iB$ tác động trên $\mathbb{C}^n = \mathbb{R}^{2n}$ như ma trận thực $\begin{pmatrix} A & -B \\ B & A \end{pmatrix}$. Điều này đặt $\mathrm{GL}_n(\mathbb{C})$ vào trong $\mathrm{GL}_{2n}(\mathbb{R})$ như một nhóm con đóng, nên các nhóm ma trận phức cũng được tính là nhóm Lie ma trận.

Ta viết $A^* = \bar{A}^{\mathsf{T}}$ cho ma trận chuyển vị liên hợp và $J = \operatorname{diag}(1, 1, -1)$. Các nhóm trong mệnh đề sau là nhóm trực giao $O(n)$, nhóm trực giao đặc biệt $SO(n)$ và nhóm tuyến tính đặc biệt $SL(n, \mathbb{R})$. Chúng cũng gồm nhóm unita $U(n) = \{ A \in \mathrm{GL}_n(\mathbb{C}) : A^* A = I \}$, nhóm unita đặc biệt $SU(n) = \{ A \in U(n) : \det A = 1 \}$ và nhóm $O(2, 1)$ của @prop:sie-lorentz.

::: proposition prop:lgp-dimensions (Các nhóm cổ điển) {lean="none: Mathlib có các nhóm ma trận cổ điển, nhưng không có cấu trúc nhóm Lie của chúng"}
Mỗi nhóm trong bảng là một nhóm Lie ma trận, với số chiều và không gian tiếp xúc tại $I$ như được ghi.

| nhóm | số chiều | không gian tiếp xúc tại $I$ |
| --- | --- | --- |
| $O(n)$, $SO(n)$ | $n(n-1)/2$ | $B^{\mathsf{T}} = -B$ |
| $SL(n, \mathbb{R})$ | $n^2 - 1$ | $\operatorname{tr} B = 0$ |
| $U(n)$ | $n^2$ | $B^* = -B$ |
| $SU(n)$ | $n^2 - 1$ | $B^* = -B$ và $\operatorname{tr} B = 0$ |
| $O(2, 1)$ | $3$ | $B^{\mathsf{T}} J + J B = 0$ |

Các nhóm $O(n)$, $SO(n)$, $U(n)$ và $SU(n)$ compact, còn $SL(n, \mathbb{R})$ với $n \ge 2$ và $O(2, 1)$ thì không.
:::

::: proof
Mỗi nhóm được xác định bởi các phương trình đa thức theo các phần tử của ma trận, nên nó đóng trong $\mathrm{GL}_n$. Các nhóm $O(n)$ và $SO(n)$ là @prop:sie-orthogonal-group, $SL(n, \mathbb{R})$ là tập mức của $\det$ ngay sau đó, và $O(2, 1)$ là @prop:sie-lorentz. Các ma trận $\operatorname{diag}(t, 1/t, 1, \dots, 1)$ cho thấy $SL(n, \mathbb{R})$ không bị chặn.

Với $U(n)$, đặt $F(A) = A^* A$, một ánh xạ từ $M(n, \mathbb{C}) = \mathbb{R}^{2n^2}$ vào không gian $\mathrm{Herm}(n)$ các ma trận với $C^* = C$, có số chiều thực $n^2$. Khi đó $dF_A(B) = B^* A + A^* B$. Với $A \in U(n)$ và $C \in \mathrm{Herm}(n)$, ma trận $B = AC/2$ cho $B^* A + A^* B = C$, đúng như với $O(n)$. Vậy $I$ là một giá trị chính quy, $U(n)$ có số chiều $2n^2 - n^2 = n^2$, và không gian tiếp xúc của nó tại $I$ là $\ker dF_I = \{ B : B^* + B = 0 \}$. Các cột của một ma trận unita là các vectơ đơn vị của $\mathbb{C}^n$, nên $U(n)$ bị chặn và compact.

Với $SU(n)$, ánh xạ $\det \colon U(n) \to S^1$ có giá trị trong $S^1$, vì $|\det A|^2 = \det(A^* A) = 1$. Đường cong $A \operatorname{diag}(e^{it}, 1, \dots, 1)$ nằm trong $U(n)$, và định thức $e^{it} \det A$ của nó chạy quanh $S^1$ với tốc độ khác không. Vậy $d\det_A$ là toàn ánh lên $T S^1$, và $SU(n) = \det^{-1}(1)$ là một tập mức chính quy có số chiều $n^2 - 1$. Không gian tiếp xúc của nó là hạt nhân của $d\det_I(B) = \operatorname{tr} B$ trên $T_I U(n)$.
:::

Bảng cho $U(1) = S^1$ với $n = 1$ và $SO(2) = S^1$ với $n = 2$, cả hai có số chiều $1$. $SO(3)$ và $O(2, 1)$ đều có số chiều $3$, và @sec:lgp-link-g2 so sánh chúng.

## Nhóm SU(2) là mặt cầu

Một ma trận $A \in SU(2)$ có cột thứ nhất là một vectơ đơn vị $(\alpha, \beta) \in \mathbb{C}^2$, và cột thứ hai của nó là một vectơ đơn vị trực giao với cột thứ nhất. Một vectơ như vậy có dạng $\lambda(-\bar{\beta}, \bar{\alpha})$ với $|\lambda| = 1$, và khi đó $\det A = \lambda(|\alpha|^2 + |\beta|^2) = \lambda$. Vậy điều kiện $\det A = 1$ buộc
$$ A = \begin{pmatrix} \alpha & -\bar{\beta} \\ \beta & \bar{\alpha} \end{pmatrix} , \qquad |\alpha|^2 + |\beta|^2 = 1 . $$ {#eq:lgp-su2}
Ánh xạ $A \mapsto (\alpha, \beta)$ là thu hẹp của một ánh xạ tuyến tính, và nó là một vi phôi từ $SU(2)$ lên $S^3 \subset \mathbb{C}^2$. Nó tương thích với cấu trúc nhóm của $S^3$ đã tìm trong @sec:lgp-lie-groups. Gửi quaternion $q = a + bi + cj + dk$ tới
$$ \varphi(q) = \begin{pmatrix} a + bi & -c - di \\ c - di & a - bi \end{pmatrix} . $$ {#eq:lgp-quaternion-matrix}
Ánh xạ $\varphi$ tuyến tính, và bằng phép nhân trực tiếp ta có $\varphi(i)^2 = \varphi(j)^2 = \varphi(k)^2 = -I$ và $\varphi(i)\varphi(j) = \varphi(k)$. Vậy $\varphi$ tương thích với các quy tắc @eq:lgp-hamilton và có tính nhân, với $\det \varphi(q) = |q|^2$. Nó có dạng @eq:lgp-su2 với $\alpha = a + bi$ và $\beta = c - di$. Vậy $\varphi$ là một đẳng cấu nhóm Lie từ các quaternion đơn vị lên $SU(2)$.

## Các thành phần

Nhóm $O(2)$ gồm hai đường tròn, các phép quay và các phép phản xạ (@fig:sie-orthogonal). Tương tự, $\det \colon O(n) \to \{ 1, -1 \}$ tách $O(n)$ thành hai tập vừa đóng vừa mở $SO(n)$ và $\det^{-1}(-1)$. Với $n = 3$, tập thứ nhất liên thông: mỗi phép quay là $R(\mathbf{n}, \theta)$ với một trục $\mathbf{n}$ nào đó (@lem:smf-axis), và $t \mapsto R(\mathbf{n}, t\theta)$ nối nó với $I$. Phép nhân với $\operatorname{diag}(1, 1, -1)$ biến $SO(3)$ lên tập còn lại. Vậy $O(3)$ có đúng hai thành phần. @fig:lgp-orthogonal minh họa chúng qua ảnh của khung chuẩn: một phép quay giữ khung là khung thuận, còn thành phần kia biến nó thành khung nghịch.

::: figure fig:lgp-orthogonal {fig=g4-lgp-orthogonal width=1.0}
Hai thành phần của các nhóm trực giao. (a) $O(2)$ tác động lên khung $\mathbf{e}_1, \mathbf{e}_2$: ảnh qua bốn phép quay giữ chiều quay từ vectơ thứ nhất sang vectơ thứ hai, còn ảnh qua bốn phép phản xạ đảo ngược chiều đó. (b) $O(3)$ tác động lên $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$: một phép quay cho một khung thuận, còn phép quay đó theo sau bởi $\operatorname{diag}(1, 1, -1)$ cho một khung nghịch.
:::

Thành phần của một nhóm Lie $G$ chứa $e$ là thành phần đơn vị $G_e$ của nó. Với $O(3)$, đó là $SO(3)$. Một lập luận về đường đi cho thấy $G_e$ là một nhóm con, mở trong $G$. Bổ đề sau cho thấy một mảnh nhỏ của một nhóm liên thông chi phối toàn bộ nhóm như thế nào.

::: lemma lem:lgp-generated (Một lân cận sinh ra cả nhóm)
Cho $G$ là một nhóm Lie liên thông, và cho $U$ là một tập mở chứa $e$. Khi đó mỗi phần tử của $G$ là một tích $u_1 u_2 \cdots u_k$ của các phần tử của $U$ và nghịch đảo của chúng.
:::

::: proof
Gọi $H$ là tập các tích như vậy, một nhóm con của $G$. Với $h \in H$, tập mở $hU$ nằm trong $H$, nên $H$ mở. Mỗi lớp kề $gH$ cũng mở, vì là ảnh của $H$ qua vi phôi $L_g$. Phần bù của $H$ là một hợp các lớp kề, nên nó mở, và $H$ đóng. Vì $G$ liên thông và $H \ne \emptyset$, ta có $H = G$.
:::

::: lean lem:lgp-generated
:::

## Nhóm Lorentz và hyperboloid

G2 đã dựng mặt phẳng hyperbolic như tầng trên $\mathbf{H}^2 = \{ x^2 + y^2 - z^2 = -1, z > 0 \}$ (@def:hyb-hyperboloid) và tìm các chuyển động của nó trong nhóm $O^+(2, 1)$ gồm các ma trận của $O(2, 1)$ bảo toàn tầng trên (@def:hyb-lorentz-group). Theo @lem:hyb-keep-sheet, đó là các ma trận có $a_{33} > 0$, và theo @prop:sie-lorentz chúng tạo thành một nhóm con vừa mở vừa đóng của $O(2, 1)$. Vậy $O^+(2, 1)$ là một nhóm Lie ma trận có số chiều $3$. Nó chứa các phép quay $R_\theta$ quanh trục $z$ và các phép tăng tốc $B_t$ của G2, và @sec:lgp-actions chỉ ra rằng nó tác động trên $\mathbf{H}^2$ như $SO(3)$ tác động trên $S^2$.

::: check chk:lgp-matrix-groups
1. Tìm số chiều của $SO(4)$, $SL(3, \mathbb{R})$ và $U(3)$.
2. Viết quaternion $\frac{1}{2}(1 + i + j + k)$ thành một ma trận của $SU(2)$ theo @eq:lgp-quaternion-matrix, và kiểm tra rằng định thức của nó bằng $1$.
3. Chứng minh rằng $\mathrm{GL}_n(\mathbb{R})$ có hai thành phần, là các tập $\det > 0$ và $\det < 0$, biết rằng tập thứ nhất liên thông. Tập nào là thành phần đơn vị?
:::
