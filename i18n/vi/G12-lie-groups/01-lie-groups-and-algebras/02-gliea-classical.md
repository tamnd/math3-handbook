---
title: "Các nhóm cổ điển"
source: content/G12-lie-groups/01-lie-groups-and-algebras/02-gliea-classical.md
source_hash: "d7b48689"
translator: agent
reviewed_by: ""
---

G4 đã tìm số chiều của $SO(n)$, $U(n)$, $SL(n, \mathbb{R})$ và ba nhóm khác, mỗi lần một nhóm (@prop:lgp-dimensions). Điều mới ở đây là các nhóm trên các quaternion, và một chứng minh chung cho mọi nhóm bảo toàn một dạng.

## Ma trận quaternion

Cho $\mathbb{H}$ là đại số các quaternion. Ta nhân các vectơ của $\mathbb{H}^n$ với vô hướng ở bên phải. Khi đó một ma trận $A \in M(n, \mathbb{H})$ tác động ở bên trái, và $A(va) = (Av)a$. Viết $v = z + jw$ với $z, w \in \mathbb{C}^n$. Cách viết này đồng nhất $\mathbb{H}^n$ với $\mathbb{C}^{2n}$. Phép nhân bên phải với $i$ là phép nhân với số phức $i$. Vì $zj = j\bar z$ và $jwj = -\bar w$, phép nhân bên phải với $j$ là ánh xạ
$$ J(z, w) = (-\bar w, \bar z) , \qquad J^2 = -I . $$ {#eq:gliea-j}
Nó tuyến tính liên hợp: $J(\lambda v) = \bar\lambda J(v)$ với $\lambda \in \mathbb{C}$.

::: proposition prop:gliea-quaternionic (Ma trận quaternion viết thành ma trận phức) {lean="none: thư viện này chưa phát biểu kết quả này"}
Đại số thực $M(n, \mathbb{H})$ đẳng cấu với đại số các ma trận $B \in M(2n, \mathbb{C})$ có $BJ = JB$. Ma trận $A = P + jQ$ với $P, Q \in M(n, \mathbb{C})$ ứng với
$$ B = \begin{pmatrix} P & -\bar Q \\ Q & \bar P \end{pmatrix} , $$ {#eq:gliea-quaternionic}
và $A^*$ ứng với $B^*$.
:::

::: proof
Một ánh xạ tuyến tính thực của $\mathbb{H}^n$ là phép nhân với một ma trận trên $\mathbb{H}$ đúng khi nó giao hoán với các phép nhân bên phải với $i$ và $j$. Điều kiện thứ nhất nói rằng nó là một ma trận phức $B$, và điều kiện thứ hai nói rằng $BJ = JB$. Từ $Pj = j\bar P$ và $jQj = -\bar Q$ ta được
$$ (P + jQ)(z + jw) = (Pz - \bar Q w) + j(Qz + \bar P w) , $$
tức là @eq:gliea-quaternionic. Cuối cùng, $(P + jQ)^* = P^* - Q^*j = P^* - jQ^{\mathsf{T}}$. Ma trận phức của nó có các hàng $(P^*, Q^*)$ và $(-Q^{\mathsf{T}}, P^{\mathsf{T}})$, và đó là $B^*$.
:::

Với $n = 1$ và $|P|^2 + |Q|^2 = 1$, đó là các ma trận của $SU(2)$. Các quaternion đơn vị là trường hợp đầu tiên của một họ mới.

::: definition def:gliea-sp (Nhóm symplectic compact)
**Nhóm symplectic compact** là $Sp(n) = \{ A \in M(n, \mathbb{H}) : A^*A = I \}$, nhóm các ma trận bảo toàn dạng $v^*w$ trên $\mathbb{H}^n$.
:::

::: lean def:gliea-sp
:::

Vậy $Sp(1) = SU(2)$. Các nhóm $Sp(2n, \mathbb{R})$ và $Sp(2n, \mathbb{C})$ gồm các ma trận $2n \times 2n$ thực và phức có $A^{\mathsf{T}} J_n A = J_n$, ở đó $J_n$ có các khối $0, I$ ở hàng thứ nhất và $-I, 0$ ở hàng thứ hai.

::: pitfall pit:gliea-symplectic-names
Các tên trông giống nhau, còn các nhóm thì không. $Sp(n)$ compact, và con số của nó đếm các tọa độ quaternion. $Sp(2n, \mathbb{R})$ không compact, và con số của nó là cỡ của ma trận. Một số sách viết $Sp(2n)$ hoặc $USp(2n)$ cho $Sp(n)$ của ta, và $Sp(n, \mathbb{R})$ cho $Sp(2n, \mathbb{R})$ của ta. $Sp(n)$ là giao của $U(2n)$ và $Sp(2n, \mathbb{C})$ (@exr:gliea-sp-intersection).
:::

## Một bảng chung

Cho $I_{p,q}$ là ma trận đường chéo có $p$ phần tử $1$ rồi đến $q$ phần tử $-1$. Các nhóm $O(p, q)$ và $U(p, q)$ gồm các ma trận trên $\mathbb{R}$ có $A^{\mathsf{T}} I_{p,q} A = I_{p,q}$ và các ma trận trên $\mathbb{C}$ có $A^* I_{p,q} A = I_{p,q}$. Một chữ $S$ trong tên thêm điều kiện $\det A = 1$.

::: proposition prop:gliea-classical-dimensions (Các nhóm cổ điển) {lean="none: Mathlib có các nhóm ma trận cổ điển, nhưng không có cấu trúc nhóm Lie của chúng"}
Cho $n \ge 1$ và $m = p + q \ge 1$. Mỗi nhóm trong bảng là một [[matrix-lie-group|nhóm Lie ma trận]], với số chiều và đại số Lie như đã ghi. Cột cuối nói khi nào nhóm compact.

| nhóm | số chiều | đại số Lie | compact |
| --- | --- | --- | --- |
| $GL(n, \mathbb{R})$, $GL(n, \mathbb{C})$, $GL(n, \mathbb{H})$ | $n^2$, $2n^2$, $4n^2$ | mọi ma trận | không bao giờ |
| $SL(n, \mathbb{R})$, $SL(n, \mathbb{C})$ | $n^2 - 1$, $2n^2 - 2$ | $\operatorname{tr} X = 0$ | $n = 1$ |
| $O(p, q)$, $SO(p, q)$ | $m(m - 1)/2$ | $X^{\mathsf{T}} I_{p,q} + I_{p,q} X = 0$ | $pq = 0$ |
| $O(n, \mathbb{C})$, $SO(n, \mathbb{C})$ | $n(n - 1)$ | $X^{\mathsf{T}} + X = 0$ | $n = 1$ |
| $U(p, q)$ | $m^2$ | $X^* I_{p,q} + I_{p,q} X = 0$ | $pq = 0$ |
| $SU(p, q)$ | $m^2 - 1$ | như trên, và $\operatorname{tr} X = 0$ | $pq = 0$ |
| $Sp(2n, \mathbb{R})$, $Sp(2n, \mathbb{C})$ | $n(2n + 1)$, $2n(2n + 1)$ | $X^{\mathsf{T}} J_n + J_n X = 0$ | không bao giờ |
| $Sp(n)$ | $n(2n + 1)$ | $X^* + X = 0$ trên $\mathbb{H}$ | luôn luôn |
:::

::: proof
Các ma trận trên $\mathbb{C}$ và $\mathbb{H}$ là các ma trận thực có cỡ lớn hơn. Các nhóm $GL$ là các tập mở gồm các ma trận.

*Các nhóm của một dạng.* Cho $\mathbb{K}$ là $\mathbb{R}$, $\mathbb{C}$ hoặc $\mathbb{H}$. Cho $A^\tau$ là $A^{\mathsf{T}}$ (không dùng cho $\mathbb{H}$) hoặc $A^*$, sao cho $(AB)^\tau = B^\tau A^\tau$. Cho $S$ khả nghịch với $S^\tau = \varepsilon S$ và $\varepsilon = \pm 1$. Mỗi nhóm trong bảng có một điều kiện $A^\tau S A = S$ là một trường hợp của điều này. Ánh xạ $F(A) = A^\tau S A$ nhận giá trị trong không gian thực $W$ gồm các ma trận $C$ có $C^\tau = \varepsilon C$, và
$$ dF_A(B) = B^\tau S A + A^\tau S B . $$
Cho $F(A) = S$ và $C \in W$. Khi đó $A^\tau S$ khả nghịch, nên có $B$ sao cho $A^\tau S B = \frac12 C$. Lấy $\tau$ ta được $B^\tau S A = \varepsilon \cdot \frac12 C^\tau = \frac12 C$. Vậy $dF_A(B) = C$, và $S$ là một giá trị chính quy của $F$. Theo @thm:sie-regular-level-set, nhóm là một đa tạp con nhúng đóng, với không gian tiếp xúc $\{ X : X^\tau S + SX = 0 \}$ tại $I$.

*Số chiều.* Ánh xạ $X \mapsto C = SX$ đưa không gian này lên toàn bộ không gian các $C$ có $C^\tau = -\varepsilon C$, vì $(SX)^\tau = \varepsilon X^\tau S$. Với $A^{\mathsf{T}}$ và $\varepsilon = 1$, đó là các ma trận phản đối xứng, có số chiều $m(m-1)/2$ trên $\mathbb{R}$ hoặc $\mathbb{C}$. Với $J_n$ ta có $\varepsilon = -1$, và $C$ là ma trận đối xứng cỡ $2n$, điều này cho $n(2n+1)$. Với $A^*$ và $\varepsilon = 1$ ta có $C^* = -C$. Trên $\mathbb{C}$ có $m$ phần tử thuần ảo trên đường chéo và $m(m-1)/2$ phần tử phức tự do, nên số chiều là $m^2$. Trên $\mathbb{H}$ có $3n$ số thực trên đường chéo và $4 \cdot n(n-1)/2$ số thực ở phía trên nó, tổng cộng là $n(2n+1)$.

*Định thức 1.* Trên $GL$ ta có $d(\det)_A(AB) = \det A \operatorname{tr} B$, nên $1$ là một giá trị chính quy của $\det$, và không gian tiếp xúc của $SL$ tại $I$ là $\operatorname{tr} X = 0$. Với $O(p, q)$ và $O(n, \mathbb{C})$, điều kiện cho $(\det A)^2 = 1$. Vậy phần có $\det A = 1$ vừa mở vừa đóng, với cùng không gian tiếp xúc. Với $U(p, q)$, điều kiện cho $|\det A| = 1$, và $\det \colon U(p, q) \to S^1$ trơn. Vi phân của nó tại $A$ là $AX \mapsto \det A \operatorname{tr} X$. Vi phân này là toàn ánh lên đường thẳng tiếp xúc $i\mathbb{R} \det A$, vì ta được phép lấy $X = isI$ với $s$ thực. Vậy $SU(p, q)$ có số chiều ít hơn một.

*Tính compact.* Mọi nhóm trừ $GL$ là các tập đóng gồm các ma trận, nên mỗi nhóm compact đúng khi nó bị chặn. Nếu $A^*A = I$ thì mọi phần tử của ma trận có giá trị tuyệt đối không quá $1$. Điều này bao gồm $Sp(n)$ và các trường hợp $pq = 0$. Với $n = 1$, $SL$ là $\{1\}$ và $O(1, \mathbb{C})$ là $\{1, -1\}$. Các nhóm $GL$ chứa $tI$ với mọi $t > 0$. Trong các trường hợp khác, hãy lấy
$$ \begin{pmatrix} \cosh t & \sinh t \\ \sinh t & \cosh t \end{pmatrix} , \qquad \begin{pmatrix} \cosh t & i\sinh t \\ -i\sinh t & \cosh t \end{pmatrix} , \qquad \begin{pmatrix} e^t & 0 \\ 0 & e^{-t} \end{pmatrix} . $$
Ma trận thứ nhất, trong một tọa độ dương và một tọa độ âm, nằm trong $SO(p, q)$ và $SU(p, q)$. Ma trận thứ hai nằm trong $SO(2, \mathbb{C})$. Ma trận thứ ba, trong các tọa độ $1, 2$ hoặc trong các tọa độ $k, n + k$, nằm trong $SL(2)$ và $Sp(2n)$. Tất cả đều không bị chặn khi $t \to \infty$.
:::

::: example ex:gliea-dimensions (Bốn số chiều)
$SU(3)$ có số chiều $9 - 1 = 8$, $Sp(2)$ có $2 \cdot 5 = 10$, $SO(5)$ có $5 \cdot 4/2 = 10$, và $SO(1, 3)$ có $4 \cdot 3/2 = 6$. Hai số chiều $10$ không phải là ngẫu nhiên: Chương 4 cho thấy $Sp(2)$ và $SO(5)$ có các đại số Lie đẳng cấu với nhau.
:::

@fig:gliea-classical xếp các nhóm theo các vô hướng và theo dạng.

::: figure fig:gliea-classical {fig=g12-gliea-classical width=1.0}
Các nhóm của một dạng, với số chiều thực của chúng. Mỗi hàng ứng với một trong $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$ và mỗi cột là một loại dạng, và $m = p + q$. Các nhóm compact được tô nền. Các nhóm $O(p, q)$ và $U(p, q)$ được vẽ cho $pq > 0$, khi chúng không compact. Trên $\mathbb{H}$ chỉ có cột Hermite được điền, vì ở đó văn bản không dùng dạng nào khác.
:::

::: check chk:gliea-classical
1. Vì sao $SO(n, \mathbb{C})$ không compact với $n \ge 2$, mặc dù $A^{\mathsf{T}} A = I$?
2. Những ma trận $X$ nào tạo thành đại số Lie của $Sp(1)$? So sánh với $\mathfrak{su}(2)$.
3. Tìm số chiều của $SU(2, 1)$ và của $Sp(4, \mathbb{R})$.
:::
