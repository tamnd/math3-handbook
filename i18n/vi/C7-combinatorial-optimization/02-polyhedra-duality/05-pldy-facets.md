---
title: "Các mặt tối đa"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/05-pldy-facets.md
source_hash: "c3f8a56c"
translator: agent
reviewed_by: ""
---

Một mô tả của một đa diện lồi có thể có những hàng không làm việc gì. Tam giác với các hàng $x_1 \ge 0$, $x_2 \ge 0$ và $x_1 + x_2 \le 2$ không thay đổi nếu ta thêm $x_1 \le 2$, hoặc $x_1 + 2x_2 \le 5$. Những hàng nào phải có mặt? Câu trả lời là các mặt lớn nhất có thể.

## Số chiều

*Số chiều* của một tập đa diện khác rỗng $P$ là số chiều của [[affine-hull-rn|bao afin]] của nó. Nó là số $k$ nếu $P$ chứa $k + 1$ điểm độc lập afin và không chứa nhiều hơn. Tập rỗng có số chiều $-1$. Một điểm có số chiều 0, và $P \subseteq \mathbb{R}^n$ có *số chiều đầy đủ* nếu số chiều của nó là $n$. Ta có thể đọc số chiều từ các hàng luôn luôn chặt.

::: lemma lem:pldy-dimension (Số chiều của một tập đa diện) {lean="none: Mathlib không phát biểu kết quả ở dạng này"}
Cho $P = \{x \in \mathbb{R}^n : Ax \le b\}$ khác rỗng, và gọi $I$ là tập các hàng chặt tại mỗi điểm của $P$.

1. Có một điểm $x_0 \in P$ với $a_i x_0 < b_i$ cho mỗi hàng $i \notin I$.
2. Bao afin của $P$ là $\{x : A_I x = b_I\}$, và $\dim P = n - \operatorname{rank} A_I$.
:::

::: proof
1. Với mỗi $i \notin I$ có một điểm $x^i \in P$ với $a_i x^i < b_i$. Gọi $x_0$ là trung bình của các điểm này. Nó nằm trong $P$, và hàng $i$ là bất đẳng thức nghiêm ngặt tại $x_0$, vì nó nghiêm ngặt tại $x^i$ và đúng tại các điểm còn lại. Nếu mọi hàng đều nằm trong $I$, hãy lấy một $x_0 \in P$ bất kỳ.
2. Bao afin nằm trong $\{x : A_I x = b_I\}$, vì tập này là afin và chứa $P$. Ngược lại, cho $A_I z = b_I$ và $z \ne x_0$. Với một $\varepsilon > 0$ nhỏ, điểm $p = x_0 + \varepsilon (z - x_0)$ thỏa mãn các hàng của $I$ với dấu bằng và các hàng còn lại với dấu $<$. Vậy $p \in P$, và $z$ nằm trên đường thẳng qua các điểm $x_0$ và $p$ của $P$.
:::

Với các cặp ghép hoàn hảo của bốn thị trấn (@ex:pldy-k4), bốn phương trình có hạng 4 trong $\mathbb{R}^6$, và không bất đẳng thức $x_e \ge 0$ nào luôn luôn chặt. Vậy số chiều là $6 - 4 = 2$, đúng như tam giác trong @fig:pldy-hull cho thấy.

## Các mặt tối đa và hệ nhỏ nhất

::: definition def:pldy-facet (Mặt tối đa)
Một **mặt tối đa** của một tập đa diện $P$ là một mặt khác rỗng $F$ của $P$ với $\dim F = \dim P - 1$.
:::

::: lean def:pldy-facet
:::

Các mặt tối đa của một đa giác là các cạnh của nó, và các mặt tối đa của hình chóp là năm mặt hai chiều của nó. Gọi một hàng của một hệ $Ax \le b$ là *thừa* nếu hệ bỏ hàng này đi vẫn có cùng tập nghiệm.

::: theorem thm:pldy-facets (Các mặt tối đa và mô tả nhỏ nhất) {lean="none: không có trong Mathlib"}
Cho $P = \{x \in \mathbb{R}^n : Ax \le b\}$ có số chiều đầy đủ $n$, và giả sử không hàng $a_i$ nào bằng 0.

1. Với mỗi mặt tối đa $F$ của $P$ có một hàng $i$ với $F = \{x \in P : a_i x = b_i\}$.
2. Nếu không hàng nào thừa, thì mỗi hàng xác định một mặt tối đa, và các hàng khác nhau xác định các mặt tối đa khác nhau.
3. Nếu không hàng nào thừa, thì hệ là duy nhất: mỗi hệ khác của $P$ không có hàng thừa đều có cùng các hàng đó, sai khác thứ tự và các thừa số dương.
:::

::: proof
Không hàng nào chặt tại mọi điểm của $P$, vì $a_i \ne 0$ và $P$ có số chiều đầy đủ. Vậy theo @lem:pldy-dimension có một điểm $x_0$ với $a_i x_0 < b_i$ cho mọi $i$.

1. Cho $F = \{x \in P : cx = \delta\}$ là một mặt tối đa. Theo @thm:pldy-faces ta cũng có $F = \{x \in P : A_I x = b_I\}$, với $I \ne \emptyset$ vì $F \ne P$. Lấy $i \in I$. Bao afin của $F$ có số chiều $n - 1$. Nó nằm trong siêu phẳng $\{x : a_i x = b_i\}$ và trong siêu phẳng $\{x : cx = \delta\}$, trong đó $c \ne 0$ vì $\emptyset \ne F \ne P$. Vậy cả ba bằng nhau, và $F = P \cap \{x : cx = \delta\} = P \cap \{x : a_i x = b_i\}$.
2. Hàng $i$ không thừa. Vậy có một điểm $z$ với $a_i z > b_i$ và $a_j z \le b_j$ cho mọi $j \ne i$. Trên đoạn thẳng từ $x_0$ đến $z$ có một điểm $w$ với $a_i w = b_i$, và $w \ne z$. Với $j \ne i$, hàng $j$ nghiêm ngặt tại $x_0$ và đúng tại $z$, nên nó nghiêm ngặt tại $w$. Khi đó mọi điểm của siêu phẳng $a_i x = b_i$ gần $w$ đều nằm trong $P$. Vậy mặt mà hàng $i$ xác định có số chiều $n - 1$. Điểm $w$ nằm trên mặt này và không nằm trên mặt $\{x \in P : a_j x = b_j\}$ nào khác. Vậy các mặt tối đa khác nhau.
3. Một hàng $0x \le \beta$ trong một hệ của tập khác rỗng $P$ luôn là hàng thừa, nên một hệ như trong phát biểu không có hàng nào bằng 0. Theo các phần 1 và 2, các hàng của nó tương ứng với các mặt tối đa của $P$, mỗi mặt tối đa một hàng. Bao afin của một mặt tối đa là siêu phẳng $\{x : a_i x = b_i\}$. Siêu phẳng này xác định cặp $(a_i, b_i)$ sai khác một thừa số khác 0. Vì $a_i x_0 < b_i$, dấu của thừa số cũng được xác định.
:::

Nếu một hệ có các hàng thừa, hãy xóa một hàng, rồi xem lại. Sau hữu hạn bước thì không còn hàng nào thừa. Theo phần 1, *mọi* hệ của $P$ đều có ít nhất một hàng cho mỗi mặt tối đa. Vậy các mặt tối đa là những bất đẳng thức mà không mô tả nào thiếu được, và gộp lại thì chúng là đủ. Có khi mỗi hàng trong hai hàng là thừa nếu xét riêng, nhưng cả hai cùng lúc thì không: trong $x_1 \le 1$, $2x_1 \le 2$, bỏ hàng nào cũng được, nhưng không bỏ được cả hai. Vì vậy ta xóa từng hàng một. @fig:pldy-facets cho thấy hai hàng thừa.

::: figure fig:pldy-facets {fig=c7-pldy-facets width=0.7}
Tam giác với các mặt tối đa $x_1 = 0$, $x_2 = 0$ và $x_1 + x_2 = 2$. Đường nét đứt $x_1 = 2$ thuộc về một hàng thừa. Nó chạm tam giác tại góc $(2, 0)$, một mặt có số chiều 0. Đường chấm $x_1 + 2x_2 = 5$ thuộc về một hàng thừa xác định mặt rỗng.
:::

## Cách chứng minh rằng một bất đẳng thức là một mặt tối đa

Cho $P \subseteq \mathbb{R}^n$ có số chiều đầy đủ, và cho $cx \le \delta$ hợp lệ với $c \ne 0$. Để chứng tỏ rằng nó xác định một mặt tối đa, hãy tìm $n$ điểm độc lập afin của $P$ với $cx = \delta$. Để chứng tỏ rằng nó không xác định một mặt tối đa, hãy viết nó thành tổng của hai bất đẳng thức hợp lệ không phải là bội của nó. Khi đó cả hai số hạng đều chặt trên toàn bộ mặt. Nếu mặt này là một mặt tối đa, thì bao afin của nó là siêu phẳng $cx = \delta$, và mỗi số hạng phải là một bội của $cx \le \delta$.

::: example ex:pldy-edge-facet (Một bất đẳng thức thôi không còn là mặt tối đa)
Trong đa diện lồi $Q$ của Mục 2.1, hàng $x_1 + x_2 \le 1$ chặt tại $(1, 0, 0)$, $(0, 1, 0)$ và $(1/2, 1/2, 1/2)$. Ba điểm này độc lập afin, nên hàng đó xác định một mặt tối đa của $Q$. Trong đa diện lồi đã sửa, điểm thứ ba không còn nữa. Ở đó, hàng này là tổng của $x_1 + x_2 + x_3 \le 1$ và $-x_3 \le 0$, và mặt mà nó xác định là cạnh nối $(1, 0, 0)$ và $(0, 1, 0)$. Một bất đẳng thức tốt hơn đã làm cho nó thành thừa.
:::

::: example ex:pldy-clique (Tập độc lập và clique)
Cho $G$ là một đồ thị có các đỉnh $1, \dots, n$, và cho $P$ là đa diện lồi của các tập độc lập của nó, tức là của các tập đỉnh không chứa cạnh nào. $P$ có số chiều đầy đủ, vì nó chứa 0 và $n$ vectơ đơn vị $e_v$. Cho $K$ là một tập các đỉnh đôi một được nối với nhau. Một tập độc lập chứa nhiều nhất một đỉnh trong số đó, nên $x(K) \le 1$ hợp lệ.

*Nếu không đỉnh nào ngoài $K$ được nối với mọi đỉnh của $K$, thì $x(K) \le 1$ xác định một mặt tối đa.* Để chứng minh điều này, ta cần $n$ điểm độc lập afin của $P$ nằm trên đó. Với $u \in K$, lấy $e_u$. Với $v \notin K$, có một đỉnh $u(v) \in K$ không được nối với $v$. Vậy $\{v, u(v)\}$ là độc lập, và ta lấy $e_v + e_{u(v)}$. Cả $n$ điểm đều thỏa mãn $x(K) = 1$. Chúng độc lập tuyến tính: hãy sắp thứ tự các đỉnh với $K$ đứng trước, khi đó ma trận của các điểm là ma trận tam giác với các số 1 trên đường chéo. Vậy chúng độc lập afin.

Nếu có một $v \notin K$ được nối với toàn bộ $K$, thì $x(K) + x_v \le 1$ hợp lệ, và $x(K) \le 1$ là tổng của nó và $-x_v \le 0$. Khi đó nó không xác định một mặt tối đa nào. Với đồ thị tam giác, $K = \{1, 2, 3\}$ cho cách sửa của Mục 2.1.
:::

## Khi số chiều không đầy đủ

Nếu số chiều không đầy đủ, thì tính duy nhất không còn đúng. Tam giác của các cặp ghép hoàn hảo của bốn thị trấn có số chiều 2 trong $\mathbb{R}^6$. Các mặt tối đa của nó là ba cạnh của nó. Cạnh $\alpha = 0$ được xác định bởi $x_{12} \ge 0$. Nhưng nó cũng được xác định bởi $x_{34} \ge 0$, vì $x_{12} = x_{34}$ trên đa diện lồi, và bởi $x_{13} + x_{14} \le 1$. Không có hai bất đẳng thức nào trong số này là bội của nhau. Chúng khác nhau ở các phương trình đúng trên cả đa diện lồi.

Trong trường hợp này, hãy lấy các phương trình của bao afin, và dùng $\dim P$ tọa độ để biểu diễn các tọa độ còn lại. Trong $\dim P$ tọa độ này, tập đa diện có số chiều đầy đủ, và @thm:pldy-facets áp dụng được. Vậy một bất đẳng thức cho mỗi mặt tối đa và $n - \dim P$ phương trình độc lập là đủ. Mỗi bất đẳng thức của mặt tối đa là duy nhất, sai khác một thừa số dương và việc cộng thêm các bội của các phương trình.

::: check chk:pldy-facets
1. Cho $P = \{x \in \mathbb{R}^2 : x \ge 0, \ x_1 + x_2 \le 2, \ x_1 \le 1, \ x_1 + 2x_2 \le 4\}$. Những hàng nào xác định các mặt tối đa, và hàng nào thừa?
2. Số chiều của đa diện lồi của mọi tập con của $\{1, \dots, n\}$ có đúng $k$ phần tử là bao nhiêu, với $0 < k < n$? Và với $k = 0$?
3. Trong @ex:pldy-clique, vì sao $-x_v \le 0$ xác định một mặt tối đa với mỗi đỉnh $v$?
:::
