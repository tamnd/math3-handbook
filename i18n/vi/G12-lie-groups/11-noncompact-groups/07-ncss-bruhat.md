---
title: "Các nhóm con parabolic và phân tích Bruhat"
source: content/G12-lie-groups/11-noncompact-groups/07-ncss-bruhat.md
source_hash: "1e5436b8"
translator: agent
reviewed_by: ""
---

Ta làm đơn giản một ma trận bằng các phép biến đổi cộng một hàng vào một hàng phía trên và một cột vào một cột phía sau. Cuối cùng còn lại một hoán vị. Mục này tìm ý nghĩa của nó.

Cho $M = Z_K(\mathfrak{a})$ và $B = MAN$. Với $SL(n, \mathbb{R})$, nhóm $M$ gồm các ma trận đường chéo có các phần tử $\pm1$, và $B$ là nhóm mọi ma trận tam giác trên có định thức $1$.

::: definition def:ncss-parabolic (Các nhóm con parabolic chuẩn) {lean="none: định nghĩa dùng một cơ sở của hệ nghiệm hạn chế, mà thư viện này chưa định nghĩa"}
Cho $I$ là một tập con của cơ sở $\{\alpha_1, \dots, \alpha_r\}$, và cho $\Phi_I$ là tập các nghiệm hạn chế nằm trong không gian sinh bởi $I$. Cho
$$ \mathfrak{q}_I = \mathfrak{g}_0 \oplus \bigoplus_{\alpha \in \Phi^+ \cup \Phi_I} \mathfrak{g}_\alpha , \qquad P_I = \{ g \in G : \operatorname{Ad}(g)\mathfrak{q}_I = \mathfrak{q}_I \} . $$ {#eq:ncss-parabolic}
Các nhóm $P_I$ là **các nhóm con parabolic thực chuẩn** của $G$, gọi ngắn gọn là các nhóm con parabolic chuẩn.
:::

::: proposition prop:ncss-parabolic (Nhóm nhỏ nhất và nhóm lớn nhất) {lean="none: phát biểu dùng các nhóm con parabolic chuẩn, mà thư viện này chưa định nghĩa"}
$P_I$ là một nhóm con đóng có đại số Lie $\mathfrak{q}_I$. Với tập rỗng, nó là $B = MAN$, và với cả cơ sở, nó là $G$.
:::

::: proof
Đại số Lie của $P_I$ là $\{X : [X, \mathfrak{q}_I] \subseteq \mathfrak{q}_I\}$. Nó chứa đại số con $\mathfrak{q}_I$. Nó được $\operatorname{ad}\mathfrak{a}$ giữ, nên nếu nó lớn hơn thì nó chứa một $E \ne 0$ nào đó trong một không gian $\mathfrak{g}_\beta$ không nằm trong $\mathfrak{q}_I$. Với $H \in \mathfrak{a}$ có $\beta(H) = 1$, ta được $[E, H] = -E \notin \mathfrak{q}_I$, mâu thuẫn. Nếu $I$ là cả cơ sở thì $\mathfrak{q}_I = \mathfrak{g}$.

Cho $I$ rỗng. Các nhóm $M$, $A$ và $N$ nằm trong $P_I$, theo @lem:ncss-root-spaces. Cho $g = kan \in P_I$. Khi đó $k \in P_I$. Vì $\operatorname{Ad}(k)$ giao hoán với $\theta$, nó giữ $\mathfrak{q}_I \cap \theta\mathfrak{q}_I = \mathfrak{g}_0$ và $\mathfrak{g}_0 \cap \mathfrak{p} = \mathfrak{a}$. Vậy $k \in N_K(\mathfrak{a})$, và nó hoán vị các nghiệm trong $\Phi^+$. Do đó nó giữ buồng $\mathfrak{a}^+$. Theo @thm:ncss-restricted-system, nó tác động trên $\mathfrak{a}$ bởi một phần tử của $W$, và phần tử duy nhất như vậy giữ $\mathfrak{a}^+$ là $1$. Vậy $k \in M$.
:::

Với $SL(n, \mathbb{R})$, tập $I$ nói các số kề nhau $t_i, t_{i + 1}$ nào thuộc cùng một khối. Khi đó $P_I$ là nhóm các ma trận tam giác trên theo khối ứng với các khối này. Có $2^{n - 1}$ nhóm như vậy.

## Các lớp kép {#sec:ncss-double-cosets}

Cho $\mathbb{F}$ là $\mathbb{R}$ hoặc $\mathbb{C}$, cho $G = SL(n, \mathbb{F})$, và cho $B$ là nhóm mọi ma trận tam giác trên trong $G$. Với một hoán vị $w$ của $1, \dots, n$, chọn một ma trận $\dot w \in G$ có $\dot we_j = \pm e_{w(j)}$. Tập $BwB = B\dot wB$ không phụ thuộc vào các dấu. Một *nghịch thế* của $w$ là một cặp $i < j$ có $w(i) > w(j)$, và $\ell(w)$ là số các nghịch thế. Với một ma trận $g$, cho $r_{ij}(g)$ là hạng của góc *dưới bên trái* của nó, gồm các hàng $i, \dots, n$ và các cột $1, \dots, j$. Hạng này là $0$ với $i = n + 1$ và với $j = 0$.

::: theorem thm:ncss-bruhat (Phân tích Bruhat của $SL(n)$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. $SL(n, \mathbb{F})$ là hợp rời của các tập $BwB$ theo $n!$ hoán vị $w$.
2. Một ma trận $g$ nằm trong $BwB$ đúng với hoán vị $w$ mà $w(j) = i$ khi và chỉ khi
$$ r_{ij}(g) - r_{i + 1, j}(g) - r_{i, j - 1}(g) + r_{i + 1, j - 1}(g) = 1 . $$ {#eq:ncss-corners}
3. Mỗi $g \in BwB$ là $u\dot wb$ với đúng một $b \in B$ và đúng một $u$ trong nhóm $N_w$ gồm các ma trận tam giác trên unipotent mà phần tử $u_{ik}$ với $i < k$ là $0$ trừ khi $w^{-1}(i) > w^{-1}(k)$. Số các phần tử có thể khác không là $\ell(w)$.
:::

Đây là **phân tích Bruhat của một nhóm thực**, ở đây là của $SL(n, \mathbb{F})$ xem như một nhóm Lie thực.

::: proof
*Sự tồn tại.* Tích $gb$ với $b \in B$ có được từ $g$ nếu ta nhân các cột với các số và cộng các bội của một cột vào các cột phía sau. Cho $w(1)$ là hàng của phần tử khác không thấp nhất của cột thứ nhất. Nhân cột này với một số để phần tử đó trở thành phần tử $\pm1$ của $\dot w$, và trừ các bội của cột thứ nhất khỏi các cột phía sau cho đến khi phần còn lại của hàng $w(1)$ là $0$. Tiếp tục với cột thứ hai. Phần tử khác không thấp nhất của nó nằm trong một hàng khác $w(2)$. Cột thứ hai có số $0$ trong hàng $w(1)$, nên các số $0$ ở đó vẫn còn. Sau $n$ bước, hàng $w(j)$ có phần tử của $\dot w$ trong cột $j$ và có các số $0$ ở bên phải phần tử này. Trong cột $j$, mọi phần tử phía dưới hàng $w(j)$ là $0$. Vậy kết quả là $u\dot w$, trong đó $u$ có các số $1$ trên đường chéo. Phần tử $u_{ik}$ với $k = w(j)$, sai khác dấu, là phần tử trong hàng $i$ và cột $j$. Nó là $0$ trừ khi $i \le k$ và $j \le w^{-1}(i)$. Vậy $u \in N_w$. Tích của các số đã nhân vào các cột là $1$, vì $\det u\dot w = 1$. Do đó $g \in N_w\dot wB$.

*Các tập này rời nhau.* Phép nhân từ bên trái với một phần tử của $B$ cộng vào một hàng các bội của các hàng phía dưới và nhân hàng này với một số. Phép nhân từ bên phải làm điều tương tự với các cột và các cột phía trước. Vậy cả hai giữ nguyên các số $r_{ij}$. Với $\dot w$, số $r_{ij}$ đếm các $l \le j$ có $w(l) \ge i$. Vậy vế trái của @eq:ncss-corners là $1$ nếu $w(j) = i$, và là $0$ nếu không. Do đó $g$ xác định $w$.

*Tính duy nhất.* Ta có $\dot wE_{jl}\dot w^{-1} = \pm E_{w(j)w(l)}$. Vậy $N_w = N \cap \dot wN^-\dot w^{-1}$, trong đó $N^-$ là nhóm các ma trận tam giác dưới unipotent. Nói riêng, $N_w$ là một nhóm. Cho $u\dot wb = u'\dot wb'$. Khi đó $\dot w^{-1}(u'^{-1}u)\dot w = b'b^{-1}$ nằm trong $N^- \cap B = \{1\}$. Các phần tử $u_{ik}$ có thể khác không ứng với các cặp $i < k$ có $w^{-1}(i) > w^{-1}(k)$, và số các cặp này bằng số các nghịch thế của $w$.
:::

Tập $G/B$ là *đa tạp cờ*. Lớp kề $gB$ tương ứng với cờ $V_1 \subset V_2 \subset \dots \subset \mathbb{F}^n$ mà trong đó $V_j$ là không gian sinh bởi $j$ cột đầu của $g$. Theo phần 3, $G/B$ là hợp rời của $n!$ *ô* $BwB/B$. Ô của $w$ là ảnh của một ánh xạ đa thức đơn ánh $\mathbb{F}^{\ell(w)} \to G/B$, nên nó có số chiều $\ell(w)$ trên $\mathbb{F}$.

::: example ex:ncss-flags (Các cờ trong $\mathbb{R}^3$)
Một cờ là một điểm $p$ của mặt phẳng xạ ảnh cùng với một đường thẳng $L$ đi qua nó. Cho $(p_0, L_0)$ là cờ của $e_1, e_2, e_3$. Sáu ô có các số chiều $0, 1, 1, 2, 2, 3$ (@fig:ncss-bruhat). Ta viết $w$ thành $w(1)w(2)w(3)$.

| $w$ | số chiều | vị trí của cờ $(p, L)$ |
| --- | --- | --- |
| $123$ | $0$ | $p = p_0$ và $L = L_0$ |
| $213$ | $1$ | $p \ne p_0$ và $L = L_0$ |
| $132$ | $1$ | $p = p_0$ và $L \ne L_0$ |
| $231$ | $2$ | $p \in L_0$, $p \ne p_0$ và $L \ne L_0$ |
| $312$ | $2$ | $p \notin L_0$ và $p_0 \in L$ |
| $321$ | $3$ | $p \notin L_0$ và $p_0 \notin L$ |
:::

::: figure fig:ncss-bruhat {fig=g12-ncss-bruhat width=1.0}
Sáu ô của các cờ trong $\mathbb{R}^3$. Điểm và đường thẳng màu đen là $p_0$ và $L_0$. Điểm và đường thẳng có màu là một cờ của ô.
:::

Ô lớn nhất ứng với hoán vị $w$ đảo ngược thứ tự. Nó mở và trù mật, và nó gồm các $g$ mà mọi góc dưới bên trái đều có hạng lớn nhất (@exr:ncss-big-cell).

Với một $G$ tổng quát, cùng định lý đó đúng với nhóm Weyl của các nghiệm hạn chế: $G$ là hợp rời của các tập $B\dot wB$ với $w \in W$, trong đó $\dot w \in N_K(\mathfrak{a})$ tác động như $w$. Ô của $w$ có số chiều $\sum m_\alpha$ theo các $\alpha \in \Phi^+$ có $w^{-1}\alpha \notin \Phi^+$. Ta phát biểu điều này mà không chứng minh [@bruhat1956; @knapp2023].

::: check chk:ncss-bruhat
1. Với $n = 2$, mô tả hai tập $BwB$ bằng một phần tử của ma trận.
2. $P_I$ nào của $SL(3, \mathbb{R})$ cố định điểm $p_0$, và $P_I$ nào cố định đường thẳng $L_0$?
3. Tính hạng của các góc của $\begin{pmatrix} 1 & 2 & 0 \\ 1 & 2 & -1 \\ 0 & 1 & 1 \end{pmatrix}$ và hoán vị $w$ của ma trận này.
:::
