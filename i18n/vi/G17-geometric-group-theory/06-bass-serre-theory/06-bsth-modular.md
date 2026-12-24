---
title: "Nhóm SL(2, Z)"
source: content/G17-geometric-group-theory/06-bass-serre-theory/06-bsth-modular.md
source_hash: "c7180e1b"
translator: agent
reviewed_by: ""
---

Các ma trận trong $SL(2, \mathbb{Z})$ đưa các cơ sở của $\mathbb{Z}^2$ đến các cơ sở. Từ các cơ sở, ta dựng một cây, và cây này chứng tỏ rằng nhóm là tích hỗn hợp của hai nhóm hữu hạn.

## Cây của các cơ sở

Ta xét các vectơ của $\mathbb{Z}^2$ sai khác dấu và viết $\pm v$. Một *cặp cơ sở* là một tập $\{ \pm v, \pm w \}$ sao cho $v, w$ là một cơ sở của $\mathbb{Z}^2$. Một *bộ ba cơ sở* là một tập $\{ \pm u, \pm v, \pm w \}$ trong đó hai vectơ bất kỳ tạo thành một cơ sở. Gọi $T$ là đồ thị có các đỉnh là các cặp cơ sở và các bộ ba cơ sở. Có một cạnh đi từ mỗi cặp đến mỗi bộ ba chứa nó.

Cho $v, w$ là một cơ sở. Một vectơ $xv + yw$ cùng với $v$ tạo thành một cơ sở khi và chỉ khi $y = \pm 1$, và cùng với $w$ khi và chỉ khi $x = \pm 1$. Vậy cặp $\{ \pm v, \pm w \}$ nằm trong đúng hai bộ ba, và vectơ thứ ba là $\pm(v + w)$ hoặc $\pm(v - w)$. Một bộ ba chứa ba cặp. Vậy các đỉnh của $T$ có bậc $2$ và $3$ (@fig:bsth-modular).

::: figure fig:bsth-modular {fig=g17-bsth-modular width=0.95}
Cây của các cơ sở của $\mathbb{Z}^2$. Mỗi chấm là một bộ ba cơ sở, và mỗi hình vuông trên một cạnh là một cặp cơ sở. Mỗi miền thuộc về một vectơ, và $p, q$ là viết tắt của $\pm(p, q)$. Ba miền quanh một chấm là bộ ba đó, và hai miền ở hai bên một hình vuông là cặp đó.
:::

::: theorem thm:bsth-sl2 (Nhóm SL(2, Z) là một tích hỗn hợp) {lean="none: Mathlib has the generators S and T and no amalgam; the statement is new"}
Đồ thị $T$ là một cây. Nhóm $SL(2, \mathbb{Z})$ tác động không đảo cạnh lên nó, và đồ thị thương là một cạnh. Với
$$ S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} , \qquad U = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix} , $$
lần lượt có cấp $4$ và $6$, và thỏa mãn $S^2 = U^3 = -I$, ta có $SL(2, \mathbb{Z}) = \langle S \rangle *_{\langle -I \rangle} \langle U \rangle \cong \mathbb{Z}/4 *_{\mathbb{Z}/2} \mathbb{Z}/6$.
:::

::: proof
*Tính liên thông.* Ta chứng tỏ rằng mỗi cặp $\{ \pm v, \pm w \}$ được nối với cặp gồm các vectơ đơn vị $e_1, e_2$. Ta dùng quy nạp theo $|v|^2 + |w|^2$. Giả sử $|v| \geq |w|$, và chọn dấu sao cho $k = v \cdot w \geq 0$. Vì $v, w$ là một cơ sở, ta có $|v|^2|w|^2 = \det(v, w)^2 + (v \cdot w)^2 = 1 + k^2$. Nếu $k = 0$, thì cả hai vectơ có độ dài $1$, và cặp này là $\{ \pm e_1, \pm e_2 \}$. Nếu $k \geq 1$, thì $|w|^4 \leq 1 + k^2 < (k + 1)^2$, nên $|w|^2 \leq k$. Do đó $|v - w|^2 = |v|^2 - 2k + |w|^2 < |v|^2$. Các cặp $\{ \pm v, \pm w \}$ và $\{ \pm(v - w), \pm w \}$ nằm trong cùng một bộ ba, và cặp thứ hai có tổng nhỏ hơn.

*Không có chu trình.* Giả sử một đường đi khép kín có độ dài dương mà các cạnh đôi một khác nhau. Nó đi qua một cặp, và ta có thể cho nó bắt đầu tại đó. Gọi $\{ \pm v, \pm w \}$ là cặp này, và chọn dấu sao cho bộ ba đầu tiên chứa $v + w$. Ta khẳng định rằng mọi cặp về sau có dạng $\{ \pm x, \pm y \}$ như sau. Các vectơ $x$ và $y$ là các tổ hợp của $v$ và $w$ với các hệ số $\geq 0$, và tổng các hệ số tăng lên. Nếu đường đi rời cặp $\{ \pm x, \pm y \}$ để đến bộ ba có $x + y$, thì cặp tiếp theo là $\{ \pm x, \pm(x + y) \}$ hoặc $\{ \pm y, \pm(x + y) \}$, và tổng đã tăng. Bộ ba kia tại cặp $\{ \pm x, \pm(x + y) \}$ chứa $2x + y$, tổng của hai vectơ. Vậy tình huống lặp lại. Đường đi không bao giờ trở về cặp đầu tiên.

*Tác động.* Một ma trận đưa các cặp đến các cặp và các bộ ba đến các bộ ba, nên không có cạnh nào bị đảo. Cho $v, w$ là một cơ sở. Sau khi đổi dấu $w$ nếu cần, ma trận có các cột $v, w$ có định thức $1$, và nó đưa cặp của $e_1, e_2$ đến cặp của $v, w$. Nhóm con ổn định của cặp đầu tiên này gồm $\pm I$ và $\pm S$, tức là các lũy thừa của $S$. Vì $Se_1 = e_2$ và $Se_2 = -e_1$, ma trận $S$ đổi chỗ hai bộ ba tại cặp này. Vậy có một quỹ đạo các cạnh, và đồ thị thương là một cạnh.

*Bộ ba.* Đặt $\Delta = \{ \pm e_1, \pm e_2, \pm(e_1 - e_2) \}$. Ta có $Ue_1 = e_2$, $Ue_2 = e_2 - e_1$ và $U(e_2 - e_1) = -e_1$. Vậy $U$ hoán vị vòng quanh ba phần tử của $\Delta$, và $U^3 = -I$. Giả sử một ma trận của nhóm con ổn định của $\Delta$ cố định $\pm(e_1 - e_2)$ và đổi chỗ $\pm e_1$ và $\pm e_2$. Nó đưa $e_1$ đến $\varepsilon e_2$ và $e_2$ đến $\delta e_1$, và định thức $-\varepsilon\delta = 1$ cho $\delta = -\varepsilon$. Vậy $e_1 - e_2$ được đưa đến $\varepsilon(e_1 + e_2)$, mâu thuẫn. Sau khi nhân với các lũy thừa của $U$, điều này loại trừ mọi phép đổi chỗ hai phần tử. Một ma trận cố định từng phần tử là $\pm I$. Vậy nhóm con ổn định có cấp $6$ và là $\langle U \rangle$. Cạnh giữa cặp đó và $\Delta$ có nhóm con ổn định $\langle S \rangle \cap \langle U \rangle = \{ \pm I \}$. Bây giờ ta áp dụng @thm:bsth-structure.
:::

Ta lấy thương theo $\pm I$ và được $PSL(2, \mathbb{Z}) \cong \mathbb{Z}/2 * \mathbb{Z}/3$. Điều này chứng minh khẳng định của @ex:svk-modular.

::: example ex:bsth-matrix (Viết một ma trận thành một từ)
Đặt $R = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $L = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$. Khi đó $R = S^{-1}U = -SU$ và $L = SU^{-1} = -SU^2$. Thuật toán Euclid viết một ma trận có các phần tử $\geq 0$ thành một tích của các ma trận $R$ và $L$: lấy hàng lớn hơn trừ đi hàng nhỏ hơn. Chẳng hạn, ta có
$$ \begin{pmatrix} 7 & 5 \\ 4 & 3 \end{pmatrix} = RLR^2L = - \, SU \cdot SU^2 \cdot SU \cdot SU \cdot SU^2 . $$
Đây là dạng chuẩn tắc của @thm:bsth-amalgam-normal, với $C = \{ \pm I \}$ và các đại diện $1, S$ và $1, U, U^2$.
:::

## Các nhóm con tự do có chỉ số hữu hạn

::: definition def:bsth-virtually-free (Nhóm tự do ảo)
Một **nhóm tự do ảo** là một nhóm có một nhóm con tự do với chỉ số hữu hạn.
:::

::: corollary cor:bsth-sl2-free (Các nhóm con không xoắn) {lean="none: no Mathlib theorem on these subgroups"}
Mỗi nhóm con không xoắn $H$ của $SL(2, \mathbb{Z})$ là tự do. Nếu chỉ số $n$ của nó hữu hạn, thì $n$ chia hết cho $12$, và hạng của $H$ là $1 + \frac{n}{12}$. Nhóm con hoán tử có chỉ số $12$. Nó là tự do với cơ sở
$$ [S, U] = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \qquad [S, U^2] = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} . $$
:::

::: proof
Các nhóm con ổn định trong $T$ hữu hạn, nên $H$ tác động tự do, và ta có thể áp dụng @thm:bsth-free cho nó. Giả sử $n$ hữu hạn. Các nhóm $\langle S \rangle$, $\langle U \rangle$ và $\langle -I \rangle$ tác động từ bên phải lên $n$ lớp kề $Hg$. Chúng tác động tự do, vì $H$ không xoắn. Vậy đồ thị thương $H \backslash T$ có $\frac{n}{4}$ cặp, $\frac{n}{6}$ bộ ba và $\frac{n}{2}$ cạnh. Do đó $12$ là ước của $n$, và theo @eq:bsth-rank, hạng là $\frac{n}{2} - \frac{n}{4} - \frac{n}{6} + 1$.

Theo @thm:bsth-sl2, có một đồng cấu đến $\mathbb{Z}/12$ với $S \mapsto 3$ và $U \mapsto 2$, vì $4 \cdot 3 = 6 \cdot 2 = 0$ và $2 \cdot 3 = 3 \cdot 2$. Nó là toàn ánh, và nó là đơn ánh trên $\langle S \rangle$ và trên $\langle U \rangle$. Vậy hạt nhân $K$ của nó không có phần tử chung $\neq 1$ với một liên hợp nào của các nhóm này. Theo @prop:bsth-finite, nhóm $K$ không xoắn. Nó có chỉ số $12$, nên hạng của nó là $2$.

Đặt $x = [S, U]$ và $y = [S, U^2]$. Vì $S^2$ và $U^3$ nằm trong tâm, ta tính được $SxS^{-1} = x^{-1}$, $SyS^{-1} = y^{-1}$, $UxU^{-1} = x^{-1}y$ và $UyU^{-1} = x^{-1}$. Vậy $\langle x, y \rangle$ là chuẩn tắc. Trong nhóm thương, $S$ và $U$ giao hoán với nhau và $S^2 = U^3$, nên cấp của nó không quá $12$. Vì $\langle x, y \rangle \leq K$, cả hai nhóm bằng nhóm con hoán tử. Hai phần tử sinh ra $F_2$ là một cơ sở (@thm:wmet-malcev).
:::

Vậy $SL(2, \mathbb{Z})$ là tự do ảo, và nó tựa đẳng cự với $F_2$.

::: check chk:bsth-modular
1. Hai bộ ba nào chứa cặp $\{ \pm(1, 0), \pm(2, 1) \}$?
2. Vì sao $SL(2, \mathbb{Z})$ không có nhóm con tự do nào có chỉ số $6$?
3. Viết $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ thành một từ theo $S$ và $U$.
:::
