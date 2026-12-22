---
title: Phép co cạnh và đồ thị 3-liên thông
source: content/D3-graph-theory/01-graph-connectivity/04-kcon-three-connected.md
source_hash: "0404ab6d"
translator: agent
reviewed_by: ""
---

Phân tích tai dựng một đồ thị 2-liên thông từ một chu trình. Với các đồ thị 3-liên thông có một cách đi xuống tương tự, bằng cách co một cạnh sao cho đồ thị vẫn 3-liên thông. Chương 12 dùng nó để chứng minh định lý Kuratowski bằng quy nạp.

## Phép co cạnh

::: definition def:kcon-contraction (Phép co một cạnh)
Cho $e = xy$ là một cạnh của một đồ thị $G$. **Phép co cạnh** $e$ cho đồ thị $G/e$. Nó bỏ đi $x$ và $y$, thêm một đỉnh mới $v_e$, và nối $v_e$ với mỗi đỉnh khác kề với $x$ hoặc với $y$ trong $G$.
:::

::: lean def:kcon-contraction
:::

Vậy $G/e$ có $n - 1$ đỉnh và $m - 1 - t$ cạnh, trong đó $t$ là số tam giác của $G$ chứa $e$. Một phép co không nối hai thành phần liên thông, nên $G/e$ liên thông khi $G$ liên thông. Một tập $S$ các đỉnh của $G/e$ không chứa $v_e$ cũng là một tập đỉnh của $G$, và $(G - S)/e = G/e - S$.

Phép co có thể làm mất độ liên thông. @fig:kcon-contraction cho thấy [lăng trụ]{.idx}, hai tam giác $abc$ và $a'b'c'$ được nối bởi các cạnh $aa'$, $bb'$ và $cc'$. Nó là 3-liên thông, và phép co nó theo $aa'$ cũng vậy, nhưng phép co nó theo $ab$ thì không.

::: figure fig:kcon-contraction {fig=d3-kcon-contraction width=1.0}
Trái: lăng trụ, vốn 3-liên thông. Giữa: phép co $aa'$ cho bánh xe có tâm $w$ và vành $b\,c\,c'\,b'$, với $\kappa = 3$. Phải: phép co $ab$ để lại $c$ có bậc 2, nên $\kappa = 2$.
:::

Bước đầu tiên tìm xem một phép co xấu trông như thế nào.

::: lemma lem:kcon-bad-contraction (Một phép co xấu cho một bộ ba tách) {lean="none: Mathlib has no edge contraction and no vertex connectivity; to move separating sets through a contraction is long"}
Cho $G$ là 3-liên thông có ít nhất năm đỉnh, và cho $e = xy$ là một cạnh sao cho $G/e$ không 3-liên thông. Khi đó $G$ có một đỉnh $z \notin \{x, y\}$ sao cho $\{x, y, z\}$ là một tập tách của $G$.
:::

::: proof
Đồ thị $G/e$ có $n - 1 \ge 4$ đỉnh, nên nó có một tập tách $S$ với nhiều nhất hai đỉnh. Nếu $v_e \notin S$, thì $G - S$ co thành đồ thị không liên thông $G/e - S$, nên $G - S$ không liên thông, điều này không thể xảy ra. Vậy $v_e \in S$. Nếu $S = \{v_e\}$, thì $G - \{x, y\} = G/e - v_e$ không liên thông, cũng không thể. Vậy $S = \{v_e, z\}$, và $G - \{x, y, z\} = G/e - S$ không liên thông.
:::

## Bổ đề Thomassen

Một đồ thị 3-liên thông có nhiều nhất bốn đỉnh là $K_4$, và mọi phép co của $K_4$ cho $K_3$, vốn không 3-liên thông. Mọi đồ thị 3-liên thông khác đều có một cạnh tốt [@thomassen1980].

::: theorem thm:kcon-contractible-edge (Bổ đề Thomassen) {lean="none: needs edge contraction and 3-connectivity, which Mathlib does not have; the proof is long"}
Mọi đồ thị 3-liên thông $G$ khác $K_4$ đều có một cạnh $e$ sao cho $G/e$ là 3-liên thông.
:::

::: proof
Đồ thị có ít nhất năm đỉnh. Ta dùng một nhận xét: nếu $T$ là một tập tách có kích thước 3 trong một đồ thị 3-liên thông, mỗi đỉnh $t \in T$ có một láng giềng trong mọi thành phần liên thông của $G - T$. Thật vậy, nếu $t$ không có láng giềng nào trong thành phần $C$, thì $T \setminus \{t\}$ tách $C$ khỏi các thành phần khác, một tập tách có kích thước 2.

Giả sử không cạnh nào tốt. Theo @lem:kcon-bad-contraction, mỗi cạnh $xy$ có một đỉnh $z$ sao cho $\{x, y, z\}$ tách $G$. Trong mọi cạnh $xy$ và mọi đỉnh $z$ như thế, chọn chúng sao cho $G - \{x, y, z\}$ có một thành phần liên thông $C$ với ít đỉnh nhất có thể. Theo nhận xét, $z$ có một láng giềng $v \in C$. Cạnh $zv$ cũng xấu, nên có một đỉnh $w$ sao cho $\{z, v, w\}$ tách $G$.

Các đỉnh trong $x$ và $y$ khác $w$ nằm trong cùng một thành phần liên thông của $G - \{z, v, w\}$, vì $xy$ là một cạnh. Vậy $G - \{z, v, w\}$ có một thành phần liên thông $D$ không chứa $x$ cũng không chứa $y$. Theo nhận xét, $v$ có một láng giềng $u \in D$. Đỉnh $u$ này không phải là $x$, $y$ hay $z$, nên nó nằm trong $G - \{x, y, z\}$, và nó kề với $v \in C$; do đó $u \in C$. Bây giờ $D$ là một đồ thị con liên thông của $G - \{x, y, z\}$ gặp $C$, nên $D \subseteq C$. Và $v \in C$ không thuộc $D$. Vậy $D$ có ít đỉnh hơn $C$, mâu thuẫn với cách chọn $C$.
:::

Vậy co các cạnh tốt dẫn từ bất kỳ đồ thị 3-liên thông nào xuống $K_4$. Đường đi ngược lên là một [phép tách đỉnh]{.idx}, phép ngược của một phép co, và nó giữ đồ thị 3-liên thông.

::: corollary cor:kcon-from-k4 (Mọi đồ thị 3-liên thông đều đến từ $K_4$) {lean="none: rests on thm:kcon-contractible-edge"}
Một đồ thị $G$ là 3-liên thông khi và chỉ khi có một dãy đồ thị $G_0 = K_4, G_1, \dots, G_k = G$ sao cho mỗi $G_{i+1}$ có một cạnh $xy$, với cả hai đầu có bậc ít nhất 3, mà $G_{i+1}/xy = G_i$.
:::

::: proof
Nếu $G$ là 3-liên thông, @thm:kcon-contractible-edge cho dãy đi xuống. Một cạnh tốt $xy$ của một đồ thị 3-liên thông có cả hai đầu bậc ít nhất 3, như mọi đỉnh khác.

Với chiều ngược lại, cho $G_i$ là 3-liên thông và $H = G_{i+1}$, với $H/xy = G_i$. Cho $S$ là một tập gồm nhiều nhất hai đỉnh của $H$; ta chứng minh $H - S$ liên thông. Nếu $S$ tránh $x$ và $y$, thì $(H - S)/xy = G_i - S$ liên thông, nên $H - S$ liên thông. Nếu $S = \{x, y\}$, thì $H - S = G_i - v_{xy}$, vốn liên thông. Nếu $S$ chứa $x$ nhưng không chứa $y$, gọi $S'$ là $S$ với $x$ được thay bởi $v_{xy}$. Khi đó $H - S$ là $G_i - S'$ cùng với $y$. Phần thứ nhất liên thông, và $y$ có một láng giềng trong đó, vì $y$ có bậc ít nhất 3. Trường hợp $y$ thay cho $x$ cũng tương tự.
:::

## Bánh xe

::: definition def:kcon-wheel (Bánh xe)
Với $n \ge 3$, **bánh xe** $W_n$ là chu trình $C_n$, gọi là [vành]{.idx}, cùng với một đỉnh nữa, gọi là [tâm]{.idx}, kề với mọi đỉnh của vành. Các cạnh tại tâm là các [nan hoa]{.idx}.
:::

::: lean def:kcon-wheel
:::

Bánh xe $W_3$ là $K_4$, và đồ thị ở giữa của @fig:kcon-contraction là $W_4$. Mọi bánh xe đều 3-liên thông: không có tâm thì còn lại một chu trình, và tâm nối mọi đỉnh khác. Phép co một cạnh vành của $W_n$, với $n \ge 4$, cho $W_{n-1}$. Phép co một nan hoa thì không 3-liên thông.

Tutte đòi hỏi nhiều hơn: một phép co không gộp cạnh nào, tức là $e$ không nằm trên tam giác nào. Các bánh xe là những đồ thị mà điều này không thực hiện được. Trong $W_n$ với $n \ge 4$, xóa bất kỳ cạnh nào cũng để lại một đỉnh bậc 2, và mỗi cạnh vành nằm trên một tam giác với tâm.

::: theorem thm:kcon-tutte-wheel (Định lý bánh xe của Tutte) {lean="none: needs wheels, edge contraction and 3-connectivity, which Mathlib does not have; the proof is long"}
Cho $G$ là một đồ thị 3-liên thông không phải là bánh xe. Khi đó $G$ có một cạnh $e$ sao cho $G - e$ là 3-liên thông, hoặc $e$ không nằm trên tam giác nào và $G/e$ là 3-liên thông.
:::

Chứng minh của Tutte nằm trong [@tutte1961]. Vậy mọi đồ thị 3-liên thông đều đến từ một bánh xe bằng cách thêm cạnh và tách đỉnh. @cor:kcon-from-k4 bắt đầu từ $K_4 = W_3$ chỉ với các phép tách, nhưng các phép tách đó có thể thêm nhiều cạnh cùng lúc.

::: check chk:kcon-three-connected
1. Co một cạnh của $K_{3,3}$. Kết quả có 3-liên thông không?
2. Những cạnh nào của khối lập phương $Q_3$ là tốt, theo nghĩa của @thm:kcon-contractible-edge?
3. Vì sao phép co một nan hoa của $W_n$, với $n \ge 4$, để lại hai đỉnh bậc 2?
:::
