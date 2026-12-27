---
title: "Lời giải"
source: content/C7-combinatorial-optimization/08-matroids/solutions.md
source_hash: "5a2da140"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mati-opening
1. Chuỗi là $i, d, f, a, e, b, h$. Các cạnh $i, f, e, h$ đi vào, và $d, a, b$ đi ra. Kết quả là $\{c, e, f, h, i\}$.
2. Có. Nó lấy $i$ và $h$, từ chối $g$ (màu 4 đã dùng), lấy $f$ và $e$, từ chối $d$ (màu 4), lấy $c$, và khi đó cây $\{c, e, f, h, i\}$ đã đủ.
3. Chẳng hạn $\{a, c, d, g, h\}$. Các màu là 1, 3, 4, 4, 5, và các cạnh nối cả sáu làng.
4. Một cây khung có năm cạnh, nên nó cần năm màu. Lấy $k = 4$: khi bỏ mọi cạnh, còn lại $6 > 4 + 1$ phần.
:::

::: answer chk:mati-rank
1. $r(S) = \min \{\lvert S \rvert, k\}$. Các mạch là mọi tập có $k + 1$ phần tử. Với $k = n$ thì không có mạch nào.
2. Mạch là $\{a, c, d, f\}$, tức là chu trình $1, 2, 3, 5$. Các rừng là $I - a + f$, $I - c + f$ và $I - d + f$.
3. Theo tính dưới môđun với $S + e$ và $T$, ta có $r(T + e) + r(S) \le r(S + e) + r(T)$, nếu $e \notin T$. Vậy $r(T + e) \le r(T)$.
4. Mỗi tập phụ thuộc chứa một mạch. Vậy mọi tập con của $E$ đều độc lập.
:::

::: answer chk:mati-dual
1. Các phần bù của các tập có $k$ phần tử là các tập có $n - k$ phần tử. Vậy đối ngẫu là $U_{n-k,n}$.
2. $r^*(\{b, h\}) = 2 + r(E \setminus \{b, h\}) - r(E) = 2 + 4 - 5 = 1$. Vậy $\{b, h\}$ là một mạch của matroid đối ngẫu. Đây là hai cạnh ở đỉnh 4, và mỗi cây khung chứa ít nhất một trong hai cạnh này.
3. Một tập $I$ độc lập trong $M / a$ nếu $I + a$ là một rừng. Các cơ sở là $\{b\}$ và $\{c\}$. Vậy $b$ và $c$ song song, như trong đồ thị sau khi nhập hai đầu của $a$.
4. Theo @eq:mati-dual-rank, $r^*(E) = \lvert E \rvert + r(\emptyset) - r(E)$, và $r(\emptyset) = 0$. Với một đồ thị phẳng đã vẽ có $n$ đỉnh, $m$ cạnh và $f$ mặt, đó là $(n - 1) + (f - 1) = m$, tức là công thức Euler.
:::

::: answer chk:mati-polytope
1. $y_{\{a\}} = 0$, $y_{\{a, b\}} = 3$, $y_{\{a, b, c\}} = 1$. Giá trị là $3 \cdot 2 + 1 \cdot 2 = 8 = 4 + 4$. Mọi tập, trừ $\{a, b\}$ và $\{a, b, c\}$, có số 0.
2. Có. Gọi $S$ là tập mọi phần tử có trọng số ít nhất bằng $t$. Nếu có một phần tử có trọng số nhỏ hơn, thì hệ số $y_S$ trong cận là dương, và mỗi cơ sở nặng nhất $B$ có $\lvert B \cap S \rvert = r(S)$. Vậy số phần tử của $B$ có trọng số ít nhất bằng $t$ là như nhau với mọi cơ sở nặng nhất.
3. Các bất đẳng thức $0 \le x_e \le 1$ và $x(E_i) \le d_i$ là đủ. Theo @eq:mati-partition-rank, bất đẳng thức cho một tập $S$ là tổng của các bất đẳng thức như vậy, một hoặc nhiều bất đẳng thức cho mỗi lớp.
4. $x = \tfrac13 (1, 1, 0) + \tfrac13 (1, 0, 1) + \tfrac13 (0, 1, 1)$.
:::

::: answer chk:mati-intersection
1. $S = E$ cho $r_1(E) + r_2(\emptyset) = 5$. $S = \emptyset$ cũng dùng được, vì có năm màu.
2. Giá trị lớn nhất là $r(E)$, và giá trị nhỏ nhất đạt được với $S = E$ và với $S = \emptyset$. Với các tập khác, $r(S) + r(E \setminus S) \ge r(E)$ chính là tính dưới môđun.
3. Một cơ sở chung $B$ là một cơ sở của $M_1$, và vì là một cơ sở của $M_1^*$ nên nó là phần bù của một cơ sở. Vậy $B$ và $E \setminus B$ đều là cơ sở của $M_1$.
4. $k = 1$ với màu 4: khi bỏ các cạnh màu này, còn lại $3 > 2$ phần.
:::

::: answer chk:mati-algorithm
1. Đường đi $i, d, f, a, e, b, h$. Nó cho $\{c, e, f, h, i\}$.
2. Các phần tử xuất phát và các phần tử đích là cùng những phần tử. Vậy mỗi đường đi chỉ có một phần tử, và thuật toán là cách chọn tham lam không có trọng số.
3. Không có cung nào của matroid thứ nhất, vì $I - y + x$ không bao giờ độc lập trong $M_1$. Các cung của matroid thứ hai không đi vào các phần tử ngoài $I$. Vậy không có cung nào đi vào $x$, và $x$ không phải là phần tử xuất phát.
4. Mỗi lần tìm kiếm, trừ lần cuối, thêm một phần tử, và $I$ có nhiều nhất $\lvert E \rvert$ phần tử.
:::

::: answer chk:mati-union
1. Hợp này có các tập độc lập là các tập có nhiều nhất $1 + 2 = 3$ phần tử. Đó là $U_{3,4}$.
2. Phân hoạch thành bốn đỉnh đơn lẻ. Có $6$ cạnh, và ba cây cần $3 \cdot 3 = 9$ cạnh.
3. Một rừng trên 7 đỉnh có nhiều nhất 6 cạnh, và $13 > 12$.
4. Một khuyên không nằm trong rừng nào, nên không có số rừng nào phủ được nó. Một khuyên cũng không nằm trong cây khung nào, và nó không bao giờ nối hai lớp. Vậy các khuyên không làm thay đổi gì ở cả hai vế của @thm:mati-tree-packing.
:::

::: answer chk:mati-weighted
1. Một cây khung có ba cạnh. Chỉ $a, b, c$ có $w_1 = 1$, và chúng tạo thành một tam giác, nên không cây nào có trọng số lớn hơn 2. Một cơ sở của matroid phân hoạch có một cạnh của mỗi màu. Các giá trị tốt nhất của $w_2$ là 0 với màu 3, 5 với màu 1 và 1 với màu 2. Tổng là 6. Tập $\{a, b, d\}$ có các trọng số $1 + 1 + 0 = 2$ và $0 + 5 + 1 = 6$.
2. Với $S = \{a, b, c\}$, $y^1_S = 1$ và số 0 cho mọi tập khác.
3. Chẳng hạn trung điểm của các vectơ của $\{a, b, d\}$ và $\{a, c, e\}$, là $(1, \tfrac12, \tfrac12, \tfrac12, \tfrac12)$. Không nghiệm nào có giá trị lớn hơn 8. Theo @thm:mati-intersection-polytope, mỗi nghiệm là một trung bình có trọng số của các tập độc lập chung, và không tập nào trong số đó có trọng số lớn hơn 8.
4. $w_1 = w$ và $w_2 = 0$.
:::

::: answer chk:mati-computing
1. Đếm các phần tử của $S$, và trả lời có nếu có nhiều nhất $k$ phần tử. Việc này cần nhiều nhất $\lvert S \rvert$ bước.
2. Tập $I$ là một rừng trên $n$ đỉnh. Ngoài ra, chỉ có $n - 1$ màu.
3. Thuật toán trả về một tập lớn nhất cho hai matroid đầu. Tập này có thể không độc lập trong matroid thứ ba, dù một tập khác có cùng kích thước thì tốt, hoặc dù một tập nhỏ hơn mới là câu trả lời đúng. Thử mọi tập độc lập chung của hai matroid có thể tốn thời gian cỡ hàm mũ.
4. Các phần tử là sáu cặp $(e, u)$ gồm một cạnh và một đầu của nó. Một tập là độc lập nếu mỗi đỉnh xuất hiện nhiều nhất một lần. Các cặp cần chọn là $\{(e, u), (e, v)\}$. Hai cạnh bất kỳ của một tam giác có một đỉnh chung, nên câu trả lời là một cặp.
:::

## Bài tập

::: solution exr:mati-double-edge-ranks
Hạng là $\min \{\lvert S \rvert, 2\}$ với mỗi tập, trừ $\{a, b\}$, và $r(\{a, b\}) = 1$. Các mạch là $\{a, b\}$, $\{a, c, d\}$ và $\{b, c, d\}$. Các cơ sở là mọi cặp, trừ $\{a, b\}$: có năm cơ sở.
:::

::: solution exr:mati-cycle-dual
Các cơ sở của $M$ là các tập có $n - 1$ cạnh. Vậy các cơ sở của $M^*$ là các tập có một phần tử, $r^*(S) = 1$ với $S \neq \emptyset$, và các mạch của $M^*$ là mọi cặp. Đây là matroid của một đồ thị có hai đỉnh và $n$ cạnh song song. Nó cũng là đồ thị đối ngẫu của chu trình: chu trình có hai mặt, và mỗi cạnh nằm giữa hai mặt này.
:::

::: solution exr:mati-not-a-matroid
Các cặp ghép là $\emptyset$, $\{a\}$, $\{b\}$, $\{c\}$ và $\{a, c\}$. Không thể thêm $a$ hay $c$ vào $\{b\}$, nên tiên đề trao đổi sai với $\{b\}$ và $\{a, c\}$. Với các trọng số $2, 3, 2$, thuật toán tham lam lấy $b$ và dừng với giá trị 3, nhưng $\{a, c\}$ có giá trị 4. Đường đi này là đồ thị hai phía với các đỉnh $1, 3$ ở một phía và $2, 4$ ở phía kia. Trong matroid phân hoạch thứ nhất, $b$ và $c$ có chung đầu 3 và thuộc một lớp, còn $a$ thuộc lớp kia. Trong matroid thứ hai, $a$ và $b$ có chung đầu 2 và thuộc một lớp. Mọi giới hạn là 1.
:::

::: solution exr:mati-arboricity-k7
Một rừng trên 7 đỉnh có nhiều nhất 6 cạnh, và $K_7$ có 21 cạnh. Vì $21 > 3 \cdot 6$, ta cần ít nhất 4 rừng. Nói chung, một tập $U$ có $u$ đỉnh cho $\binom{u}{2} / (u - 1) = u / 2$. Vậy theo @thm:mati-arboricity, số rừng phủ của $K_n$ là $\lceil n / 2 \rceil$ với $n \ge 2$.

Với $K_7$, lấy các đỉnh $0, \dots, 6$. Bốn rừng sau phủ mọi cạnh:

- cạnh $0, 1$ và đường đi $2, 6, 3, 5, 4$;
- các đường đi $1, 2, 0, 3$ và $4, 6, 5$;
- đường đi $2, 3, 1, 4, 0, 5$;
- đường đi $3, 4, 2, 5, 1, 6, 0$.

Chúng có $5 + 5 + 5 + 6 = 21$ cạnh. Chúng đến từ bốn đường zigzag trong $K_8$ sau khi bỏ đỉnh 7. Đường zigzag thứ nhất là $0, 1, 7, 2, 6, 3, 5, 4$, và ta được các đường còn lại bằng cách cộng $1$, $2$ và $3$ theo môđun 8.
:::

::: solution exr:mati-circuit-elimination
1. Giả sử $J = (C_1 \cup C_2) - e$ độc lập. Khi đó $J + e$ chứa đúng một mạch, theo @lem:mati-unique-circuit. Nhưng nó chứa $C_1$ và $C_2$, và đó là một mâu thuẫn.
2. Đặt $W = C_1 \cup C_2$. Phần tử $f$ không làm tăng hạng của $C_1 - f$, nên nó không làm tăng hạng của $W - f$. Do đó $r(W - f) = r(W)$. Phần tử $e$ thuộc $C_2 \subseteq W - f$, và nó không làm tăng hạng của $C_2 - e$. Vậy tập $S = W - e - f$ có hạng $r(S) = r(W - f) = r(W)$. Do đó $f$ không làm tăng hạng của $S$. Gọi $K$ là một tập con độc lập tối đại của $S$. Tập $K + f$ phụ thuộc, và mạch của nó chứa $f$ và không chứa $e$.
:::

::: solution exr:mati-rank-to-independent
*Các bước nhỏ.* Theo tính chất thứ nhất, $r(\emptyset) = 0$. Tính chất thứ ba với $S$ và $\{e\}$, trong đó $e \notin S$, cho $r(S + e) \le r(S) + r(\{e\}) \le r(S) + 1$.

*Không tăng.* Giả sử $r(S + e) = r(S)$ với mỗi $e \in T$. Ta thêm lần lượt từng phần tử của $T$ vào $S$. Gọi $S'$ là tập ở một thời điểm nào đó, với $r(S') = r(S)$, và lấy $e \in T \setminus S'$. Tính chất thứ ba với $S'$ và $S + e$ cho $r(S' + e) + r(S) \le r(S') + r(S + e)$. Vậy $r(S' + e) \le r(S)$, và theo tính chất thứ hai thì dấu bằng xảy ra.

*Các tiên đề.* Tập rỗng độc lập. Giả sử $r(S) = \lvert S \rvert$ và $e \in S$. Theo phần các bước nhỏ, $r(S - e) \ge \lvert S \rvert - 1$, nên $S - e$ độc lập. Lặp lại điều này, ta thấy mỗi tập con của $S$ độc lập. Bây giờ gọi $I$ và $J$ là hai tập độc lập với $\lvert I \rvert < \lvert J \rvert$, và giả sử $I + e$ phụ thuộc với mỗi $e \in J \setminus I$. Khi đó $r(I + e) = \lvert I \rvert = r(I)$ với các $e$ này. Vì hạng không tăng, $r(I \cup J) = \lvert I \rvert < \lvert J \rvert = r(J)$. Điều này mâu thuẫn với tính chất thứ hai.

*Hạng.* Gọi $K$ là một tập con độc lập tối đại của $S$. Khi đó $r(K + e) = r(K)$ với mỗi $e \in S \setminus K$, nên $r(S) = r(K) = \lvert K \rvert$. Vậy $r$ là hàm hạng của matroid này.
:::

::: solution exr:mati-common-representatives
1. Gọi $M$ là matroid ngang trong đó một tập là độc lập nếu các phần tử của nó đại diện cho các tập $B_j$ khác nhau. Theo @exr:mati-transversal, với $X = E$ và $Y = \{1, \dots, n\}$, hàm hạng của nó là giá trị nhỏ nhất trên $T \subseteq S$ của $\lvert S \setminus T \rvert + \lvert N(T) \rvert$, trong đó $N(T)$ là tập các $j$ sao cho $B_j$ có phần tử chung với $T$. Gọi $J$ là tập các $j$ còn lại. Với một $J$ cố định, tập $T$ tốt nhất là $S \setminus B(J)$. Vậy
$$ r(S) = \min_J \big( \lvert S \cap B(J) \rvert + n - \lvert J \rvert \big) . $$
Theo @prop:mati-rado, các phần tử này tồn tại khi và chỉ khi $r(A(I)) \ge \lvert I \rvert$ với mỗi $I$. Đó là điều kiện $\lvert A(I) \cap B(J) \rvert + n - \lvert J \rvert \ge \lvert I \rvert$ với mọi $I$ và $J$.
2. Ở đây $\lvert A(I) \rvert = d \lvert I \rvert$ và $\lvert B(J) \rvert = d \lvert J \rvert$, và có $nd$ em. Vậy $\lvert A(I) \cap B(J) \rvert \ge d(\lvert I \rvert + \lvert J \rvert - n)$. Nếu số trong ngoặc dương, thì vế phải ít nhất bằng $\lvert I \rvert + \lvert J \rvert - n$. Nếu số đó không dương, thì điều kiện vẫn đúng.
:::

::: solution exr:mati-arborescence
Gọi $M_1$ là matroid của đồ thị nhận được khi ta bỏ qua các hướng. Trong $M_2$, nhiều nhất một cung được đi vào mỗi đỉnh $v \neq r$, và không cung nào được đi vào $r$. Đây là một matroid phân hoạch có các giới hạn 1 và một giới hạn 0. Một tập gồm $n - 1$ cung độc lập trong cả hai matroid thì không có chu trình, và có đúng một cung đi vào mỗi $v \ne r$. Vậy nó là một cây có hướng từ gốc $r$: từ $v$, hãy đi ngược theo các cung đi vào. Vì không có chu trình, hành trình này kết thúc ở $r$. Ngược lại, mỗi cây có hướng từ gốc $r$ độc lập trong cả hai matroid.

Giả sử từ $r$ tới được mỗi đỉnh. Khi đó $r_1(E) = r_2(E) = n - 1$. Lấy một tập cung $S$, và gọi $c$ là số thành phần của đồ thị $(V, S)$. Mỗi thành phần không chứa $r$ có một cung đi vào từ bên ngoài, vì từ $r$ tới được các đỉnh của nó. Cung này không thuộc $S$. Vậy các cung của $E \setminus S$ đi vào ít nhất $c - 1$ đỉnh khác nhau và khác $r$, và $r_1(S) + r_2(E \setminus S) \ge (n - c) + (c - 1) = n - 1$. Theo @cor:mati-common-base, có một cơ sở chung.
:::

::: solution exr:mati-greedy-half
Gọi $e_1, \dots, e_m$ là thứ tự này, đặt $w(e_{m+1}) = 0$ và $S_i = \{e_1, \dots, e_i\}$. Gọi $I$ là kết quả, và gọi $J$ là một tập độc lập chung nặng nhất. Một phần tử $x \in S_i \setminus I$ đã bị từ chối, nên $(I \cap S_i) + x$ phụ thuộc trong $M_1$ hoặc trong $M_2$. Gọi $A$ là tập các phần tử thuộc loại thứ nhất, và gọi $B$ là phần còn lại của $S_i \setminus I$. Khi đó $I \cap S_i$ là một tập con độc lập tối đại của $(I \cap S_i) \cup A$ trong $M_1$. Vậy $J$ có nhiều nhất $\lvert I \cap S_i \rvert$ phần tử ở đó, và tương tự có nhiều nhất $\lvert I \cap S_i \rvert$ phần tử trong $B$. Do đó $\lvert J \cap S_i \rvert \le 2 \lvert I \cap S_i \rvert$, và
$$ w(J) = \sum_{i=1}^{m} (w(e_i) - w(e_{i+1})) \lvert J \cap S_i \rvert \le 2 \sum_{i=1}^{m} (w(e_i) - w(e_{i+1})) \lvert I \cap S_i \rvert = 2 w(I) . $$
Với đường đi của @exr:mati-not-a-matroid và các trọng số $1, 1 + \varepsilon, 1$, cách chọn tham lam cho $1 + \varepsilon$, và giá trị tối ưu là 2. Với ba matroid, cùng chứng minh này có ba tập $A, B, C$, và nó cho một phần ba.
:::

::: solution exr:mati-red-edges
Gọi $T$ là một cây khung có $p$ cạnh đỏ và $T'$ là một cây khung có $q$ cạnh đỏ. Nếu $T \neq T'$, lấy một cạnh $e \in T' \setminus T$. Chu trình trong $T + e$ chứa một cạnh $f \notin T'$, và $T + e - f$ là một cây khung có thêm một cạnh của $T'$ (@prop:tree-exchange). Ta lặp lại điều này cho đến khi tới $T'$. Trong mỗi bước, số cạnh đỏ thay đổi nhiều nhất 1. Vậy mỗi số từ $p$ đến $q$ đều xuất hiện.

Gọi $R$ là tập các cạnh đỏ. Một rừng lớn nhất gồm các cạnh đỏ có thể mở rộng thành một cây khung, nên $q = r(R)$. Một rừng lớn nhất gồm các cạnh xanh cũng có thể mở rộng, nên $p = r(E) - r(E \setminus R)$.
:::

::: solution exr:mati-dual-minors
Cả hai matroid trong đẳng thức thứ nhất có tập nền $E \setminus S$. Lấy $T \subseteq E \setminus S$. Theo @eq:mati-dual-rank, áp dụng cho $M \setminus S$, trong matroid thứ nhất, $T$ có hạng
$$ \lvert T \rvert + r(E \setminus (S \cup T)) - r(E \setminus S) . $$
Theo @eq:mati-contraction-rank, trong matroid thứ hai, $T$ có hạng $r^*(T \cup S) - r^*(S)$. Đó là
$$ \big( \lvert T \rvert + \lvert S \rvert + r(E \setminus (S \cup T)) - r(E) \big) - \big( \lvert S \rvert + r(E \setminus S) - r(E) \big) , $$
tức là cùng một số. Vậy hai matroid bằng nhau. Dùng điều này với $M^*$ thay cho $M$: $(M^* \setminus S)^* = M / S$. Lấy đối ngẫu của cả hai vế, ta được đẳng thức thứ hai.

Với một đồ thị phẳng đã vẽ, liên thông, có cạnh $e$: nếu ta xóa $e$ trong $G$, thì ta co $e^*$ trong $G^*$, vì hai mặt ở hai bên $e$ trở thành một. Nếu ta co $e$ trong $G$, thì ta xóa $e^*$ trong $G^*$.
:::

::: solution exr:mati-edge-connected
Lấy một phân hoạch thành $p \ge 2$ lớp. Ít nhất $2k$ cạnh đi ra khỏi mỗi lớp, và mỗi cạnh giữa các lớp được đếm ở hai lớp. Vậy có ít nhất $\tfrac12 \cdot 2k p = kp$ cạnh chạy giữa các lớp. Số này lớn hơn $k(p - 1)$. Sau khi bỏ $k$ cạnh bất kỳ, còn lại ít nhất $kp - k = k(p - 1)$ cạnh trong số đó. Với $p = 1$ thì không cần gì. Vậy @thm:mati-tree-packing cho ta các cây trong cả hai trường hợp.

Với $k \ge 2$, lấy đồ thị hai phía đầy đủ có $2k - 1$ đỉnh ở mỗi phía. Nó là $(2k - 1)$-liên thông cạnh. Nó có $(2k - 1)^2 = 4k^2 - 4k + 1$ cạnh, còn $k$ cây cần $k(4k - 3) = 4k^2 - 3k$ cạnh, và số này lớn hơn. Với $k = 2$, đó là $K_{3,3}$ có 9 cạnh, còn hai cây cần 10 cạnh.
:::

::: solution exr:mati-shannon
*Nối thắng.* Sau mỗi lượt của Nối, hãy co các cạnh đã cố định, sao cho hai đầu của một cạnh đã cố định trở thành một đỉnh. Ta chứng minh: nếu trước một lượt của Cắt, đồ thị có hai cây khung $T_1, T_2$ không có cạnh chung, thì Nối có thể khôi phục điều này. Đồ thị trở nên nhỏ hơn, và cuối cùng nó có một đỉnh. Khi đó các cạnh đã cố định chứa một cây khung.

Giả sử Cắt xóa $e$. Nếu $e \in T_1$, thì $T_1 - e$ có hai phần, và $T_2$ chứa một cạnh $f$ giữa hai phần này. Nối cố định $f$. Sau khi co $f$, cả $T_1 - e$ và $T_2 - f$ đều là cây khung, và chúng không có cạnh chung. Nếu $e \in T_2$, hãy đổi tên hai cây cho nhau. Nếu $e$ không thuộc cây nào, Nối cố định một cạnh $f \in T_1$. Sau khi co, $T_1 - f$ là một cây khung. Các cạnh của $T_2$ vẫn nối mọi đỉnh, và ta bỏ một cạnh của chu trình mà phép co tạo ra trong $T_2$.

*Cắt thắng.* Nếu không có hai cây như vậy, thì theo @thm:mati-tree-packing, có một phân hoạch thành $p$ lớp với nhiều nhất $2(p - 1) - 1 = 2p - 3$ cạnh giữa các lớp. Ở đây $p \ge 2$. Cắt luôn xóa một cạnh chưa được cố định nằm giữa các lớp. Cắt đi trước, nên Nối cố định được nhiều nhất $p - 2$ cạnh trong số này. Nhưng một cây khung cần ít nhất $p - 1$ cạnh như vậy.

Lehman nghiên cứu các trò chơi như thế trên các matroid [@lehman1964].
:::

::: solution exr:mati-base-exchange-edges
1. Gọi $C$ là mạch trong $B' + x$. Giả sử $B - x + y$ phụ thuộc với mỗi $y \in C \setminus B$. Khi đó không phần tử nào của $C - x$ làm tăng hạng của $B - x$, nên $(B - x) \cup (C - x)$ có hạng $\lvert B \rvert - 1$ (@lem:mati-no-gain). Phần tử $x$ không làm tăng hạng của $C - x$. Vậy $(B - x) \cup C$ cũng có hạng $\lvert B \rvert - 1$, nhưng nó chứa $B$. Đây là một mâu thuẫn. Vậy có một $y \in C \setminus B$ sao cho $B - x + y$ là một cơ sở. Khi đó $y \in B'$, và $B' - y + x$ là một cơ sở theo @lem:mati-unique-circuit.
2. Giả sử $B' = B - x + y$. Gán cho các phần tử của $B \cap B'$ trọng số 2, cho các phần tử $x$ và $y$ trọng số 1, và cho mọi phần tử khác trọng số 0. Gọi $r$ là kích thước của một cơ sở. Các cơ sở $B$ và $B'$ có trọng số $2r - 1$. Một cơ sở không chứa toàn bộ $B \cap B'$ có trọng số nhiều nhất là $2(r - 2) + 2 = 2r - 2$. Một cơ sở chứa $B \cap B'$ và khác $B$ và $B'$ có trọng số $2r - 2$. Vậy các điểm của đa diện có trọng số lớn nhất tạo thành đoạn thẳng từ $\chi^B$ đến $\chi^{B'}$ (@prop:pldy-linear-over-hull), và đoạn thẳng này là một cạnh.

   Bây giờ giả sử $\lvert B \setminus B' \rvert \ge 2$. Lấy $x$ và $y$ từ phần 1, và đặt $B_1 = B - x + y$ và $B_2 = B' - y + x$. Khi đó $\chi^{B_1} + \chi^{B_2} = \chi^B + \chi^{B'}$. Các cơ sở $B_1$ và $B_2$ khác $B$ và $B'$. Nếu đoạn thẳng này là một cạnh, thì nó là một mặt chứa trung điểm của $\chi^{B_1}$ và $\chi^{B_2}$. Một mặt chứa trung điểm của hai điểm thuộc đa diện thì chứa cả hai điểm đó. Nhưng trong đoạn thẳng này, chỉ có $\chi^B$ và $\chi^{B'}$ là góc của đa diện.
:::

::: solution exr:mati-transversal
Với $y \in Y$, gọi $M_y$ là matroid trên $X$ có các tập độc lập là $\emptyset$ và các tập $\{x\}$ với $xy \in E(G)$. Đây là một matroid có hạng không quá 1. Một tập $I$ là hợp của các tập $I_y$ với $I_y$ độc lập trong $M_y$ khi và chỉ khi ta có thể cho mỗi $x \in I$ một đỉnh kề $y$ của riêng nó. Đó là một cặp ghép phủ $I$. Vậy theo @thm:mati-union, họ này là một matroid.

Hạng $r_y(T)$ là 1 nếu $y$ có một đỉnh kề trong $T$, và là 0 nếu $y$ không có đỉnh kề nào trong $T$. Tổng trên mọi $y$ là $\lvert N(T) \rvert$. Vậy
$$ r(S) = \min_{T \subseteq S} \big( \lvert S \setminus T \rvert + \lvert N(T) \rvert \big) . $$
Có một cặp ghép phủ $X$ khi và chỉ khi $r(X) = \lvert X \rvert$, tức là $\lvert N(T) \rvert \ge \lvert T \rvert$ với mỗi $T \subseteq X$. Đây là định lý Hall.
:::

::: solution exr:mati-weighted-algorithm
1. Với một cung $y \to x$, tập $I - y + x$ độc lập trong $M_1$ và có $k$ phần tử. Vậy $w_1(I) - w_1(y) + w_1(x) \le w_1(I)$, và độ dài này không âm. Điều tương tự đúng cho $M_2$. Trên đường đi $x_0, y_1, \dots, y_m, x_m$, tổng độ dài các cung là
$$ \sum_{i=1}^{m} \big( w_2(y_i) - w_2(x_{i-1}) \big) + \sum_{i=1}^{m} \big( w_1(y_i) - w_1(x_i) \big) = \sum_{i=1}^{m} w(y_i) - \sum_{i=0}^{m} w(x_i) + w_1(x_0) + w_2(x_m) . $$
2. Nếu có cung $y \to x$, thì $d(x) \le d(y) + w_1(y) - w_1(x)$. Điều này nói rằng $w_1'(x) \le w_1'(y)$. Nếu có cung $x \to y$, thì $d(y) \le d(x) + w_2(y) - w_2(x)$, và điều này nói rằng $w_2'(x) \le w_2'(y)$. Nếu không tới được phần tử đầu tiên của cung, thì giá trị $d$ của nó là số lớn đã nói, và bất đẳng thức cũng đúng. Đoạn đầu của một đường đi ngắn nhất là một đường đi ngắn nhất đến mỗi phần tử của nó, nên dấu bằng xảy ra trên đường đi.
3. Với một phần tử xuất phát $x$, đường đi chỉ gồm một phần tử $x$ cho $d(x) \le -w_1(x)$, nên $w_1'(x) \le 0$. Với phần tử đầu tiên $x_0$ của đường đi thì dấu bằng xảy ra. Lấy $y \in I$. Vì $I + x_0$ độc lập trong $M_1$, có cung $y \to x_0$, và $w_1'(y) \ge w_1'(x_0) = 0$.

   Gọi $J$ là một tập độc lập trong $M_1$. Với $t > 0$, gọi $E_t$ là tập các phần tử có $w_1' \ge t$. Nó không chứa phần tử xuất phát nào. Với $x \in E_t \setminus I$, tập $I + x$ có một mạch, và với mỗi $y \neq x$ trong mạch này, có cung $y \to x$. Vậy $w_1'(y) \ge t$, và mạch này nằm trong $(I \cap E_t) + x$. Vậy $I \cap E_t$ là một tập con độc lập tối đại của $E_t$, và $\lvert J \cap E_t \rvert \le \lvert I \cap E_t \rvert$. Gọi $t_1 > \dots > t_s > 0$ là các giá trị dương của $w_1'$, và đặt $t_{s+1} = 0$. Khi đó
$$ w_1'(J) \le \sum_{j=1}^{s} (t_j - t_{j+1}) \lvert J \cap E_{t_j} \rvert \le \sum_{j=1}^{s} (t_j - t_{j+1}) \lvert I \cap E_{t_j} \rvert = w_1'(I) . $$
Đẳng thức cuối đúng vì $w_1' \ge 0$ trên $I$.

   Với $M_2$, gọi $\lambda$ là độ dài nhỏ nhất của một đường đi từ một phần tử xuất phát đến một phần tử đích. Với một phần tử đích $x$, ta có $w_2'(x) = -(d(x) - w_2(x)) \le -\lambda$, và dấu bằng xảy ra với $x_m$. Với $y \in I$, có cung $x_m \to y$, nên $w_2'(y) \ge -\lambda$. Cùng chứng minh trên, với các trọng số $w_2' + \lambda$, cho thấy không có tập độc lập nào của $M_2$ có trọng số $w_2' + \lambda$ lớn hơn $I$.
4. *Matroid thứ nhất.* Nối $y_i$ với $x_j$, trong đó $i, j \ge 1$, nếu có cung $y_i \to x_j$. Các cặp $y_i, x_i$ là một cặp ghép hoàn hảo với $w_1'(y_i) = w_1'(x_i)$. Giả sử có một cặp ghép hoàn hảo thứ hai. Tổng của $w_1'(y) - w_1'(x)$ trên các cặp của nó cũng là 0, và không số hạng nào âm. Vậy dấu bằng xảy ra trong mỗi cặp. Có một cặp $y_i, x_j$ với $j > i$. Đường đi đi thẳng từ $y_i$ đến $x_j$ có cùng độ dài và có ít cung hơn. Điều này mâu thuẫn với cách chọn. Vậy cặp ghép hoàn hảo là duy nhất, và $I' - x_0$ độc lập trong $M_1$ (@lem:mati-exchange).

   Không $x_i$ nào với $i \ge 1$ là phần tử xuất phát. Giả sử có một $x_i$ như vậy. Khi đó $w_1'(x_i) \le 0$ theo phần 3, và ta cũng có $w_1'(x_i) = w_1'(y_i) \ge 0$. Vậy $d(x_i) = -w_1(x_i)$, và đường đi bắt đầu ở $x_i$ sẽ có cùng độ dài và có ít cung hơn. Bây giờ bước cuối trong chứng minh của @lem:mati-path cho thấy $I'$ độc lập trong $M_1$. Với $M_2$, ta dùng các cặp $x_{i-1}, y_i$ và các trọng số $w_2' + \lambda$ theo cùng cách đó.
5. Trên đường đi, các trọng số $w_1'$ của $y_i$ và $x_i$ bằng nhau, và $w_1'(x_0) = 0$. Vậy $w_1'(I') = w_1'(I)$, và không có tập độc lập nào của $M_1$ nặng hơn. Ngoài ra, $w_2' + \lambda$ có cùng một tổng trên $I'$ và trên $I$. Vậy $I'$ có trọng số $w_2' + \lambda$ lớn nhất trong mọi tập độc lập của $M_2$, và có trọng số $w_2'$ lớn nhất trong các tập có $k + 1$ phần tử. Với mỗi tập độc lập chung $J$ có $k + 1$ phần tử, ta được $w(J) = w_1'(J) + w_2'(J) \le w_1'(I') + w_2'(I') = w(I')$. Vậy $I'$ là một tập nặng nhất, và $w = w_1' + w_2'$ là một phép tách cho bước tiếp theo.
:::

::: solution exr:mati-random-rainbow
Hàm `Try` trong `examples/C7/matroid`, với 1000 đồ thị trong mỗi hàng, cho:

| $m$ | Liên thông và có 9 màu | Có một cây đủ mọi màu | Cách tham lam tìm được |
| ---: | ---: | ---: | ---: |
| 15 | 104 | 92 | 18 |
| 20 | 359 | 343 | 74 |
| 25 | 554 | 552 | 178 |
| 30 | 766 | 766 | 250 |
| 40 | 918 | 918 | 447 |

Nếu đồ thị liên thông và có đủ mọi màu, thì trong gần như mọi trường hợp đều có một cây có đủ mọi màu. Nhưng số lần cách chọn tham lam bỏ lỡ cây ấy nhiều hơn số lần nó tìm được. Các số của bạn sẽ khác, vì chúng phụ thuộc vào các số ngẫu nhiên.
:::

::: solution exr:mati-lean-bound
Chia $I$ thành $I \cap S$ và $I \setminus S$. Cả hai phần đều độc lập, và một tập con độc lập của một tập có số phần tử không vượt quá hạng của tập đó. Các kích thước và các hạng thuộc $\mathbb{N} \cup \{\infty\}$, nên $E$ có thể vô hạn.

```lean
import Mathlib

/-- The easy half of the matroid intersection theorem. -/
theorem encard_le_eRk_add_eRk {α : Type*} {M₁ M₂ : Matroid α} {E I : Set α}
    (hE : M₂.E = E) (h₁ : M₁.Indep I) (h₂ : M₂.Indep I) (S : Set α) :
    I.encard ≤ M₁.eRk S + M₂.eRk (E \ S) := by
  have hI : I ⊆ E := hE ▸ h₂.subset_ground
  have hS : (I ∩ S).encard ≤ M₁.eRk S :=
    (h₁.subset Set.inter_subset_left).encard_le_eRk_of_subset Set.inter_subset_right
  have hT : (I \ S).encard ≤ M₂.eRk (E \ S) :=
    (h₂.subset Set.sdiff_subset).encard_le_eRk_of_subset (Set.sdiff_subset_sdiff_left hI)
  calc I.encard = (I \ S).encard + (I ∩ S).encard := (Set.encard_sdiff_add_encard_inter I S).symm
    _ ≤ M₂.eRk (E \ S) + M₁.eRk S := add_le_add hT hS
    _ = M₁.eRk S + M₂.eRk (E \ S) := add_comm _ _
```
:::
