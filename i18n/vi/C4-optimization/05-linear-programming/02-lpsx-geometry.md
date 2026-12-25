---
title: "Hình học của một bài toán quy hoạch tuyến tính"
source: content/C4-optimization/05-linear-programming/02-lpsx-geometry.md
source_hash: "b40b2254"
translator: agent
reviewed_by: ""
---

Các góc của miền khẩu phần là những điểm mà tại đó hai trong năm đường thẳng $2x_1 + x_2 = 4$, $x_1 + x_2 = 3$, $x_1 + 3x_2 = 6$, $x_1 = 0$, $x_2 = 0$ gặp nhau và ba ràng buộc còn lại được thỏa. Ở dạng chuẩn, một góc được tìm bằng cách cho $n - m$ biến bằng không rồi giải ra $m$ biến còn lại. Mục này làm cho mối liên hệ đó trở nên chính xác và chứng minh rằng có một góc là tối ưu.

## Các nghiệm cơ sở

Ta viết $A_j$ cho cột $j$ của $A$. Với một danh sách $B = (B(1), \dots, B(m))$ gồm $m$ chỉ số cột phân biệt, $A_B$ là ma trận cỡ $m \times m$ với các cột $A_{B(1)}, \dots, A_{B(m)}$, và $x_B = (x_{B(1)}, \dots, x_{B(m)})$. Các chỉ số còn lại tạo thành tập $N$.

::: definition def:lpsx-basic-solution (Cơ sở và nghiệm cơ sở)
Một *cơ sở* của $A$ là một danh sách $B$ gồm $m$ chỉ số cột sao cho $A_B$ khả nghịch. **Nghiệm cơ sở** của nó là điểm $x$ với
$$ x_B = A_B^{-1} b , \qquad x_j = 0 \ \text{với } j \in N . $$ {#eq:lpsx-basic}
Các biến $x_j$ với $j$ thuộc $B$ là biến cơ sở, và các biến còn lại là biến phi cơ sở.
:::

::: lean def:lpsx-basic-solution
:::

Nghiệm cơ sở thỏa $Ax = A_B x_B = b$, nhưng nó có thể có thành phần âm.

::: definition def:lpsx-basic-feasible (Nghiệm cơ sở chấp nhận được)
Một nghiệm cơ sở với $x_B \ge 0$ là một **nghiệm cơ sở chấp nhận được**, và khi đó $B$ là một cơ sở chấp nhận được.
:::

::: lean def:lpsx-basic-feasible
:::

Bài toán khẩu phần @eq:lpsx-diet-standard có $\binom53 = 10$ danh sách gồm ba cột. Cả mười danh sách đều cho ma trận khả nghịch, và bốn trong số đó cho nghiệm cơ sở chấp nhận được:

| cơ sở | $(x_1, x_2)$ | các biến cơ sở còn lại | chi phí |
| --- | --- | --- | --- |
| $x_2, s_2, s_3$ | $(0, 4)$ | $s_2 = 1$, $s_3 = 6$ | $8$ |
| $x_1, x_2, s_3$ | $(1, 2)$ | $s_3 = 1$ | $7$ |
| $x_1, x_2, s_1$ | $(\frac32, \frac32)$ | $s_1 = \frac12$ | $\frac{15}2$ |
| $x_1, s_1, s_2$ | $(6, 0)$ | $s_1 = 8$, $s_2 = 3$ | $18$ |

Đây là bốn góc của @fig:lpsx-opening. Sáu cơ sở còn lại cho các điểm nằm ngoài miền. Chẳng hạn $x_1, x_2, s_2$ cho $(\frac65, \frac85)$ với $s_2 = -\frac15$: tại đó nhu cầu thứ nhất và thứ ba được đáp ứng vừa đủ, còn nhu cầu thứ hai thiếu $\frac15$.

::: proposition prop:lpsx-bfs-extreme (Các nghiệm cơ sở chấp nhận được là các điểm cực biên) {lean="none: Mathlib không có mối liên hệ giữa nghiệm cơ sở chấp nhận được và điểm cực biên, và chứng minh cần đại số tuyến tính dài"}
Cho $x \in P$, và cho $S = \{ j : x_j > 0 \}$ là giá của nó. Các khẳng định sau tương đương.

1. $x$ là một nghiệm cơ sở chấp nhận được của một cơ sở nào đó.
2. Các cột $A_j$ với $j \in S$ độc lập tuyến tính.
3. $x$ là một điểm cực biên của $P$.
:::

::: proof
*1 suy ra 2.* Nếu $x$ là nghiệm cơ sở của $B$, thì $S$ chứa trong $B$, và các cột của $A_B$ độc lập.

*2 suy ra 1.* Các cột $A_j$, $j \in S$, độc lập, và $A$ có hạng $m$. Vậy ta có thể thêm các cột của $A$ vào chúng cho đến khi có $m$ cột độc lập. Các chỉ số của chúng tạo thành một cơ sở $B$ chứa $S$. Vì $x_j = 0$ với $j \notin B$, phương trình $Ax = b$ cho $A_B x_B = b$, nên $x_B = A_B^{-1} b$ và $x$ là nghiệm cơ sở của $B$. Nó chấp nhận được vì $x \ge 0$.

*2 tương đương với 3.* Viết $P$ dưới dạng tập đa diện $\{ x : Ax \le b , \ -Ax \le -b , \ -x \le 0 \}$. Tại $x$ các ràng buộc tích cực là mọi hàng của $A$ và $-A$, và các hàng $-e_j^{\mathsf T}$ với $j \notin S$. Theo @prop:cvxs-extreme-active, $x$ là điểm cực biên khi và chỉ khi các hàng này sinh ra $\mathbb{R}^n$, tức là khi $d$ duy nhất trực giao với tất cả chúng là $d = 0$. Một vectơ $d$ trực giao với tất cả chúng khi $Ad = 0$ và $d_j = 0$ với $j \notin S$, tức là khi $\sum_{j \in S} d_j A_j = 0$. Vậy $x$ là điểm cực biên khi và chỉ khi điều này buộc $d = 0$, và đó chính là khẳng định 2.
:::

Một cơ sở xác định nghiệm cơ sở của nó, nhưng một nghiệm cơ sở chấp nhận được có thể thuộc về nhiều cơ sở. Điều này xảy ra khi $x_B$ có một thành phần bằng không, trường hợp của @sec:lpsx-degeneracy. Mỗi cơ sở cho nhiều nhất một điểm, nên $P$ có nhiều nhất $\binom{n}{m}$ điểm cực biên. Với $n = 2m$ số này xấp xỉ $4^m / \sqrt{\pi m}$, lớn hơn $10^{23}$ khi $m = 40$.

## Minkowski và Weyl

Một đa diện lồi là một tập đa diện bị chặn (@prop:cvxs-minkowski-weyl-bounded). Tập chấp nhận được của các bài toán quy hoạch tuyến tính thường không bị chặn, như miền khẩu phần. Đối với các tập này, ta cần dạng tổng quát của định lý, với các hướng mà theo đó tập đi ra vô cùng. Với các vectơ $d_1, \dots, d_l$ cho $\operatorname{cone} \{ d_1, \dots, d_l \} = \{ \sum_j \mu_j d_j : \mu \ge 0 \}$ là nón mà chúng sinh ra, với $\operatorname{cone} \emptyset = \{ 0 \}$. Một nón loại này là hữu hạn sinh.

::: lemma lem:lpsx-cone-generated (Nón đa diện là hữu hạn sinh) {lean="none: Mathlib không có chứng minh rằng một nón đa diện là sinh hữu hạn"}
Cho $M$ là một ma trận cỡ $k \times n$. Nón $K = \{ z \in \mathbb{R}^n : Mz \le 0 \}$ là hữu hạn sinh.
:::

::: proof
Cho $L = \{ z : Mz = 0 \}$, một không gian con, và $K' = K \cap L^\perp$. Mỗi $z \in K$ có dạng $z = u + w$ với $u \in L$ và $w \in L^\perp$, và $Mw = Mz \le 0$. Vậy $K = L + K'$. Không gian con $L$ được sinh như một nón bởi $\pm u_1, \dots, \pm u_r$ với một cơ sở $u_1, \dots, u_r$ của $L$. Còn phải chứng minh $K'$ là hữu hạn sinh.

Cho $g = -M^{\mathsf T} \mathbf 1$, trong đó $\mathbf 1$ là vectơ toàn số một. Với $z \in K'$ và $z \ne 0$ ta có $z \notin L$, nên $Mz \ne 0$, và một thành phần nào đó của $Mz \le 0$ là âm. Vậy $\langle g, z \rangle = -\sum_i (Mz)_i > 0$. Tập $T = \{ z \in K' : \langle g, z \rangle = 1 \}$ là một tập đa diện, vì $K'$ được cắt ra bởi $Mz \le 0$ và $\langle u_i, z \rangle = 0$. Nó bị chặn. Nếu không, có các $z_k \in T$ với $\lVert z_k \rVert \to \infty$, và một dãy con của $z_k / \lVert z_k \rVert$ hội tụ về một vectơ đơn vị $w$. Tập $K'$ là một nón đóng, nên $w \in K'$, và $\langle g, w \rangle = \lim 1 / \lVert z_k \rVert = 0$. Điều này mâu thuẫn với $\langle g, w \rangle > 0$. Vậy $T$ là một tập đa diện bị chặn, và theo @prop:cvxs-minkowski-weyl-bounded, $T = \operatorname{conv} \{ g_1, \dots, g_N \}$ với các điểm $g_i$ nào đó (hoặc $T$ rỗng). Mỗi $z \in K'$ với $z \ne 0$ có dạng $z = \langle g, z \rangle \, (z / \langle g, z \rangle)$, một bội dương của một điểm thuộc $T$. Do đó $K' = \operatorname{cone} \{ g_1, \dots, g_N \}$, và $K = \operatorname{cone} \{ \pm u_1, \dots, \pm u_r , g_1, \dots, g_N \}$.
:::

Chứng minh chỉ dùng nửa đầu của @prop:cvxs-minkowski-weyl-bounded, nửa mà Chương 1 đã chứng minh đầy đủ.

Bổ đề cho **định lý Minkowski-Weyl**: mọi tập đa diện là tổng của một đa diện lồi và một nón hữu hạn sinh, và mọi tổng như vậy là một tập đa diện.

::: theorem thm:lpsx-minkowski-weyl (Định lý Minkowski-Weyl) {lean="none: Mathlib không có định lý Minkowski Weyl"}
Một tập khác rỗng $Q \subseteq \mathbb{R}^n$ là một tập đa diện khi và chỉ khi có các điểm $v_1, \dots, v_k$ với $k \ge 1$ và các vectơ $d_1, \dots, d_l$ với $l \ge 0$ sao cho
$$ Q = \operatorname{conv} \{ v_1, \dots, v_k \} + \operatorname{cone} \{ d_1, \dots, d_l \} . $$ {#eq:lpsx-minkowski-weyl}
:::

::: proof
Cho $Q = \{ x : Ax \le b \}$ là một tập đa diện khác rỗng. Nón $C = \{ (x, t) \in \mathbb{R}^{n+1} : Ax - tb \le 0 , \ -t \le 0 \}$ là hữu hạn sinh theo @lem:lpsx-cone-generated. Mọi phần tử sinh đều có $t \ge 0$. Co giãn mỗi phần tử sinh có $t > 0$ về $t = 1$, và gọi chúng là $(v_i, 1)$. Gọi các phần tử sinh có $t = 0$ là $(d_j, 0)$. Bây giờ $x \in Q$ khi và chỉ khi $(x, 1) \in C$, tức là
$$ (x, 1) = \sum_i \alpha_i (v_i, 1) + \sum_j \beta_j (d_j, 0) , \qquad \alpha, \beta \ge 0 . $$
Thành phần cuối cho $\sum_i \alpha_i = 1$, nên đây chính là @eq:lpsx-minkowski-weyl. Có ít nhất một $v_i$, vì $Q$ khác rỗng.

Ngược lại, cho $Q$ được cho bởi @eq:lpsx-minkowski-weyl. Tập
$$ Q^\circ = \{ (a, \beta) \in \mathbb{R}^{n+1} : \langle a, v_i \rangle - \beta \le 0 \ \text{với mọi } i , \ \langle a, d_j \rangle \le 0 \ \text{với mọi } j \} $$
là một nón có dạng như trong @lem:lpsx-cone-generated, nên nó được sinh bởi hữu hạn cặp $(a_1, \beta_1), \dots, (a_r, \beta_r)$. Ta chứng minh rằng $Q = \{ x : \langle a_k, x \rangle \le \beta_k , \ k = 1, \dots, r \}$, một tập đa diện. Nếu $x = \sum_i \alpha_i v_i + \sum_j \mu_j d_j$ thuộc $Q$, thì $\langle a_k, x \rangle \le \sum_i \alpha_i \beta_k + 0 = \beta_k$ với mỗi $k$. Bây giờ cho $x \notin Q$. Khi đó hệ
$$ \sum_i \alpha_i (v_i, 1) + \sum_j \mu_j (d_j, 0) = (x, 1) , \qquad \alpha, \mu \ge 0 , $$
vô nghiệm. Theo bổ đề Farkas (@thm:cvxs-farkas), có một $(a', \beta') \in \mathbb{R}^{n+1}$ với $\langle a', v_i \rangle + \beta' \ge 0$ với mọi $i$, $\langle a', d_j \rangle \ge 0$ với mọi $j$, và $\langle a', x \rangle + \beta' < 0$. Đặt $a = -a'$ và $\beta = \beta'$. Khi đó $(a, \beta) \in Q^\circ$ và $\langle a, x \rangle > \beta$. Viết $(a, \beta) = \sum_k \gamma_k (a_k, \beta_k)$ với $\gamma \ge 0$. Nếu $x$ thỏa mọi bất đẳng thức $\langle a_k, x \rangle \le \beta_k$, thì cũng có $\langle a, x \rangle \le \beta$. Vậy $x$ vi phạm một trong số chúng.
:::

Với miền khẩu phần, ta có thể lấy bốn góc làm các $v_i$ và hai hướng $d_1 = (1, 0)$ và $d_2 = (0, 1)$: miền đó là tứ giác tạo bởi các góc cộng với góc phần tư. Với một đa diện lồi thì không có $d_j$ nào, và định lý lại là @prop:cvxs-minkowski-weyl-bounded.

## Có một góc là tối ưu

::: theorem thm:lpsx-fundamental (Định lý cơ bản của quy hoạch tuyến tính) {lean="none: Mathlib không có định lý cơ bản của quy hoạch tuyến tính"}
Xét bài toán @eq:lpsx-standard với $A$ có hạng $m$.

1. Nếu $P$ khác rỗng, thì $P$ có một nghiệm cơ sở chấp nhận được.
2. Nếu giá trị tối ưu $p^*$ hữu hạn, thì nó đạt được, và có một nghiệm cơ sở chấp nhận được là tối ưu.
:::

::: proof
1. Tập $P$ không chứa đường thẳng nào: nếu $x + td \in P$ với mọi $t$ thực, thì $x_j + t d_j \ge 0$ với mọi $t$ và mọi $j$, nên $d = 0$. Theo @prop:cvxs-pointed, $P$ có một điểm cực biên, và theo @prop:lpsx-bfs-extreme nó là một nghiệm cơ sở chấp nhận được.

2. Viết $P$ như trong @eq:lpsx-minkowski-weyl. Nếu $\langle c, d_j \rangle < 0$ với một $j$ nào đó, thì $v_1 + t d_j \in P$ với mọi $t \ge 0$, và chi phí dần tới $-\infty$. Vậy $\langle c, d_j \rangle \ge 0$ với mọi $j$. Với $x = \sum_i \alpha_i v_i + \sum_j \mu_j d_j$ thuộc $P$,
$$ \langle c, x \rangle \ge \sum_i \alpha_i \langle c, v_i \rangle \ge \min_i \langle c, v_i \rangle . $$
Vậy cực tiểu trên $P$ đạt được tại một điểm $v_i$. Tập $F = \{ x \in P : \langle c, x \rangle = p^* \}$ các điểm tối ưu là một tập đa diện khác rỗng không chứa đường thẳng nào, nên nó có một điểm cực biên $x^*$ theo @prop:cvxs-pointed. Điểm này cũng là điểm cực biên của $P$. Thật vậy, cho $x^* = (1 - t) y + t z$ với $y, z \in P$ và $0 < t < 1$. Khi đó $\langle c, y \rangle \ge p^*$, $\langle c, z \rangle \ge p^*$, và trung bình của chúng với các trọng số $1 - t$ và $t$ bằng $p^*$, nên cả hai đều bằng $p^*$. Do đó $y, z \in F$, và $y = z = x^*$. Theo @prop:lpsx-bfs-extreme, $x^*$ là một nghiệm cơ sở chấp nhận được.
:::

Vậy về nguyên tắc, một bài toán quy hoạch tuyến tính ở dạng chuẩn có thể giải bằng một phép tìm kiếm hữu hạn. Tính nghiệm cơ sở của mỗi cơ sở trong nhiều nhất $\binom{n}{m}$ cơ sở, giữ lại các nghiệm chấp nhận được, và lấy nghiệm rẻ nhất. Đây là @alg:cvxs-vertices của Chương 1 viết bằng ngôn ngữ cơ sở. Phép tìm kiếm cho biết $P$ có rỗng hay không, nhưng không cho biết $p^*$ có hữu hạn hay không. Phương pháp đơn hình trả lời cả hai câu hỏi và xem xét ít cơ sở hơn nhiều.

::: check chk:lpsx-geometry
Với bài toán khẩu phần, hãy tính nghiệm cơ sở của cơ sở $x_2, s_1, s_2$. Nó có chấp nhận được không? Nó là điểm nào của mặt phẳng?
:::
