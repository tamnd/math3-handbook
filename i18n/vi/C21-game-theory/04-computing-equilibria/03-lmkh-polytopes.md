---
title: "Các đa diện phản ứng tốt nhất"
source: content/C21-game-theory/04-computing-equilibria/03-lmkh-polytopes.md
source_hash: "e83952a0"
translator: agent
reviewed_by: ""
---

Phép liệt kê giá xem mỗi cặp giá là một bài toán mới. Một phương pháp tốt hơn nhìn vào hình học của mọi phản ứng tốt nhất cùng một lúc. Nếu ta cộng một hằng số $c$ vào mọi phần tử của $A$, thì lợi ích $x^{\mathsf T} A y$ tăng thêm $c$ với mọi cặp chiến lược hỗn hợp. Vậy các phản ứng tốt nhất không đổi, và các cân bằng cùng tính không suy biến cũng không đổi. Điều tương tự đúng với $B$. Vậy trong mục này và mục sau, ta giả sử mọi phần tử của $A$ và $B$ đều dương.

::: definition def:lmkh-labels (Các đa diện phản ứng tốt nhất và các nhãn) {lean="none: không dự định nối với Lean"}
Cho $(A, B)$ là một trò chơi hai ma trận $m \times n$ với $A > 0$ và $B > 0$. Các **đa diện phản ứng tốt nhất** của nó là
$$ P = \{ x \in \mathbb{R}^m : x \ge 0 , \ B^{\mathsf T} x \le \mathbf 1 \} , \qquad Q = \{ y \in \mathbb{R}^n : y \ge 0 , \ A y \le \mathbf 1 \} . $$
Các nhãn là các số $1, \dots, m + n$: các hàng là $1, \dots, m$ và các cột là $m + 1, \dots, m + n$. Một điểm $x \in P$ có nhãn $i$ nếu $x_i = 0$, và có nhãn $m + j$ nếu $(B^{\mathsf T} x)_j = 1$. Một điểm $y \in Q$ có nhãn $m + j$ nếu $y_j = 0$, và có nhãn $i$ nếu $(A y)_i = 1$. Ta viết $L(x)$ và $L(y)$ cho các tập nhãn. Một cặp $(x, y) \in P \times Q$ là **đủ nhãn** nếu $L(x) \cup L(y) = \{ 1, \dots, m + n \}$.
:::

Mỗi [[best-response-polytope]] là một tập đa diện (@def:cvxs-polyhedron), và nó bị chặn: nếu $x \in P$, thì $x_i B_{i1} \le (B^{\mathsf T} x)_1 \le 1$, nên $0 \le x_i \le 1 / B_{i1}$. Vậy nó là một đa diện lồi theo @prop:cvxs-minkowski-weyl-bounded. Mỗi nhãn của $P$ thuộc về đúng một trong $m + n$ bất đẳng thức của nó, và ta nói rằng nhãn đó là nhãn của bất đẳng thức đó. Nhãn $i$ nói "hàng $i$ không được chơi" khi nó đến từ $x$, và nói "hàng $i$ là một phản ứng tốt nhất" khi nó đến từ $y$. Một [[completely-labeled-pair]] nói rằng mọi hàng hoặc không được dùng hoặc là một phản ứng tốt nhất, và mọi cột cũng vậy. Đây là điều kiện về giá @eq:sgam-support nói bằng lời khác.

::: proposition prop:lmkh-labels (Các cân bằng là các cặp đủ nhãn) {lean="none: không dự định nối với Lean"}
Cho $A > 0$ và $B > 0$. Nếu $(x, y) \in P \times Q$ là đủ nhãn và $(x, y) \ne (0, 0)$, thì $x \ne 0$, $y \ne 0$, và
$$ \bar x = \frac{x}{\mathbf 1^{\mathsf T} x} , \qquad \bar y = \frac{y}{\mathbf 1^{\mathsf T} y} $$
là một cân bằng Nash. Mọi cân bằng Nash $(\bar x, \bar y)$ đều có được theo cách này từ đúng một cặp đủ nhãn, cụ thể là $x = \bar x / \max_j (B^{\mathsf T} \bar x)_j$ và $y = \bar y / \max_i (A \bar y)_i$.
:::

::: proof
Điểm $x = 0$ có các nhãn $1, \dots, m$ và không có nhãn nào khác, vì $B^{\mathsf T} 0 = 0$. Nếu $x = 0$, thì các nhãn $m + 1, \dots, m + n$ phải đến từ $y$, nên $y_j = 0$ với mọi $j$, và $(x, y) = (0, 0)$. Tương tự, $y = 0$ buộc $x = 0$. Vậy $x \ne 0$ và $y \ne 0$, và $\bar x \in \Delta_m$, $\bar y \in \Delta_n$.

Cho $\bar x_i > 0$. Khi đó $x_i > 0$, nên $i \notin L(x)$, và nhãn $i$ đến từ $y$: $(A y)_i = 1$. Vì $A y \le \mathbf 1$, hàng $i$ cho phần tử lớn nhất của $A y$, nên cũng cho phần tử lớn nhất của $A \bar y = A y / \mathbf 1^{\mathsf T} y$, và nó là một phản ứng tốt nhất với $\bar y$. Tương tự, mọi cột trong giá của $\bar y$ là một phản ứng tốt nhất với $\bar x$. Theo @prop:sgam-support, $(\bar x, \bar y)$ là một cân bằng.

Ngược lại, cho $(\bar x, \bar y)$ là một cân bằng, và cho $u = \max_i (A \bar y)_i$ và $v = \max_j (B^{\mathsf T} \bar x)_j$. Các số này dương vì $A, B > 0$. Khi đó $x = \bar x / v \in P$ và $y = \bar y / u \in Q$. Với mỗi hàng $i$, hoặc $\bar x_i = 0$, và $i \in L(x)$, hoặc $i$ là một phản ứng tốt nhất với $\bar y$ theo @prop:sgam-support, nên $(A y)_i = 1$ và $i \in L(y)$. Điều tương tự đúng với các cột, nên $(x, y)$ là đủ nhãn, và phép chuẩn hóa của nó là $(\bar x, \bar y)$. Nếu một cặp đủ nhãn $(x', y')$ có phép chuẩn hóa $(\bar x, \bar y)$, thì $x' = s \bar x$ với một $s > 0$ nào đó, và một cột $j$ nào đó trong giá của $\bar y$ cho $(B^{\mathsf T} x')_j = 1$ và $(B^{\mathsf T} \bar x)_j = v$. Vậy $s = 1 / v$ và $x' = x$. Tương tự, $y' = y$.
:::

Cặp $(0, 0)$ cũng là đủ nhãn, nhưng nó không phải là cân bằng. Nó thường được gọi là cân bằng nhân tạo, và nó là điểm xuất phát của thuật toán của @sec:lmkh-algorithm. Thuật toán đi dọc theo các cạnh của $P$ và $Q$, nên ta cần hình dạng của các đa diện lồi này trong một trò chơi không suy biến. Một đỉnh của $P$ là một điểm cực biên (@def:cvxs-extreme-point). Theo @prop:cvxs-extreme-active, $x \in P$ là một đỉnh khi và chỉ khi các bất đẳng thức xảy ra dấu bằng tại $x$ gồm $m$ bất đẳng thức có các pháp tuyến độc lập tuyến tính.

::: lemma lem:lmkh-simple (Các đa diện lồi của một trò chơi không suy biến) {lean="none: không dự định nối với Lean"}
Cho $(A, B)$ là một trò chơi không suy biến với $A > 0$ và $B > 0$.

1. Mọi điểm của $P$ có nhiều nhất $m$ nhãn.
2. Một điểm của $P$ là một đỉnh khi và chỉ khi nó có đúng $m$ nhãn. Các pháp tuyến của $m$ bất đẳng thức của nó độc lập tuyến tính, và đỉnh đó là điểm duy nhất có các nhãn này.
3. Cho $u$ là một đỉnh của $P$ và $k \in L(u)$. Các điểm của $P$ có tập nhãn chứa $L(u) \setminus \{ k \}$ tạo thành một đoạn thẳng từ $u$ đến một đỉnh thứ hai $u'$, và $L(u') = (L(u) \setminus \{ k \}) \cup \{ \ell \}$ với một nhãn $\ell \notin L(u)$.
4. Ngược lại, nếu mọi đỉnh của $P$ có nhiều nhất $m$ nhãn và mọi đỉnh của $Q$ có nhiều nhất $n$ nhãn, thì trò chơi là không suy biến.

Điều tương tự đúng với $Q$, với $n$ thay cho $m$.
:::

::: proof
Phần 1. Điểm $0$ có $m$ nhãn $1, \dots, m$. Cho $x \in P$, $x \ne 0$, có giá $I$, và cho $\bar x = x / \mathbf 1^{\mathsf T} x$. Các nhãn của $x$ trong $\{ 1, \dots, m \}$ là $m - |I|$ hàng nằm ngoài $I$. Nếu $x$ có nhãn $m + j$, thì $(B^{\mathsf T} x)_j = 1 \ge (B^{\mathsf T} x)_l$ với mọi $l$, nên $j \in \mathrm{BR}_2(\bar x)$. Theo tính không suy biến, có nhiều nhất $|I|$ chỉ số $j$ như vậy. Vậy $x$ có nhiều nhất $m$ nhãn.

Phần 2. Một đỉnh có $m$ bất đẳng thức xảy ra dấu bằng với các pháp tuyến độc lập, nên nó có ít nhất $m$ nhãn, và theo phần 1 thì có đúng $m$ nhãn. Ngược lại, cho $x \in P$ có đúng $m$ nhãn, và giả sử các pháp tuyến của các bất đẳng thức của chúng phụ thuộc. Khi đó có một $d \ne 0$ trực giao với cả $m$ pháp tuyến, và trên đường thẳng $x + t d$, $m$ bất đẳng thức vẫn là đẳng thức. Đường thẳng cắt tập bị chặn $P$ theo một đoạn thẳng, và $m$ phương trình không làm đoạn thẳng dừng lại. Vậy tại một đầu mút của đoạn thẳng, một bất đẳng thức khác của $P$ xảy ra dấu bằng. Đầu mút đó có $m + 1$ nhãn, điều này mâu thuẫn với phần 1. Vậy các pháp tuyến độc lập, và $x$ là một đỉnh, và là nghiệm duy nhất của $m$ phương trình của nó.

Phần 3. $m - 1$ phương trình của các nhãn trong $L(u) \setminus \{ k \}$ có các pháp tuyến độc lập, nên các nghiệm của chúng tạo thành một đường thẳng đi qua $u$. Cho $a$ là pháp tuyến của bất đẳng thức $a^{\mathsf T} z \le b$ của nhãn $k$. Nó độc lập với $m - 1$ pháp tuyến kia, nên ta có thể chọn một hướng $d$ của đường thẳng với $a^{\mathsf T} d < 0$. Các điểm $u - t d$ với $t > 0$ vi phạm bất đẳng thức của $k$, nên chúng không nằm trong $P$. Các điểm $u + t d$ với $t > 0$ nhỏ nằm trong $P$: bất đẳng thức của $k$ trở thành chặt, $m - 1$ bất đẳng thức kia vẫn là đẳng thức, và các bất đẳng thức chặt tại $u$ vẫn chặt. Vì $P$ bị chặn, có một $t^* > 0$ lớn nhất với $u + t^* d \in P$, và tại $u' = u + t^* d$, một bất đẳng thức mới xảy ra dấu bằng. Nhãn $\ell$ của nó không nằm trong $L(u)$. Theo phần 1, $u'$ có đúng các nhãn $(L(u) \setminus \{ k \}) \cup \{ \ell \}$, và theo phần 2, nó là một đỉnh.

Phần 4. Cho $\bar x \in \Delta_m$ có giá $I$ và cho $v = \max_j (B^{\mathsf T} \bar x)_j$. Điểm $x = \bar x / v$ của $P$ có các nhãn của các hàng nằm ngoài $I$ và các nhãn $m + j$ của các cột $j \in \mathrm{BR}_2(\bar x)$. Giả sử $|\mathrm{BR}_2(\bar x)| > |I|$, để $x$ có một tập $M$ gồm ít nhất $m + 1$ nhãn. Các điểm của $P$ tại đó các bất đẳng thức của $M$ là đẳng thức tạo thành một tập lồi compact khác rỗng $F$. Theo @thm:cvxs-minkowski, nó có một điểm cực biên $z$. Nếu $z = \frac12 (a + b)$ với $a, b \in P$, thì mỗi bất đẳng thức của $M$ là một đẳng thức tại $a$ và tại $b$, nên $a, b \in F$ và $a = b = z$. Vậy $z$ là một đỉnh của $P$ có ít nhất $m + 1$ nhãn. Trường hợp của $Q$ là như vậy.
:::

Vậy tính không suy biến của một trò chơi là một phép kiểm tra hữu hạn: liệt kê các đỉnh của $P$ và $Q$, và đếm các nhãn của chúng. Mỗi đỉnh được xác định bởi tập nhãn của nó, nên $P$ có nhiều nhất $\binom{m + n}{m}$ đỉnh. Theo phần 3, mỗi đỉnh nằm trên đúng $m$ cạnh loại này, một cạnh cho mỗi nhãn mà ta bỏ, và các đa diện lồi có tính chất này được gọi là đơn. Nếu ta bỏ một nhãn tại một đỉnh và đi theo cạnh, thì ta nhận đúng một nhãn mới tại đầu kia.

Lấy trò chơi $3 \times 2$
$$ A = \begin{pmatrix} 6 & 1 \\ 4 & 2 \\ 1 & 3 \end{pmatrix} , \qquad B = \begin{pmatrix} 5 & 4 \\ 4 & 5 \\ 3 & 1 \end{pmatrix} . $$ {#eq:lmkh-example}
Ở đây $P \subset \mathbb{R}^3$ có các bất đẳng thức $x \ge 0$ (các nhãn $1, 2, 3$), $5 x_1 + 4 x_2 + 3 x_3 \le 1$ (nhãn $4$) và $4 x_1 + 5 x_2 + x_3 \le 1$ (nhãn $5$). Đa giác $Q \subset \mathbb{R}^2$ có $y \ge 0$ (các nhãn $4, 5$), $6 y_1 + y_2 \le 1$ (nhãn $1$), $4 y_1 + 2 y_2 \le 1$ (nhãn $2$) và $y_1 + 3 y_2 \le 1$ (nhãn $3$). Các đỉnh và các nhãn của chúng có trong bảng, và @fig:lmkh-polytopes vẽ chúng.

| Đỉnh của $P$ | Các nhãn | Đỉnh của $Q$ | Các nhãn |
| --- | --- | --- | --- |
| $(0, 0, 0)$ | $1, 2, 3$ | $(0, 0)$ | $4, 5$ |
| $(0, 0, \frac13)$ | $1, 2, 4$ | $(0, \frac13)$ | $3, 4$ |
| $(0, \frac2{11}, \frac1{11})$ | $1, 4, 5$ | $(\frac1{10}, \frac3{10})$ | $2, 3$ |
| $(0, \frac15, 0)$ | $1, 3, 5$ | $(\frac18, \frac14)$ | $1, 2$ |
| $(\frac19, \frac19, 0)$ | $3, 4, 5$ | $(\frac16, 0)$ | $1, 5$ |
| $(\frac15, 0, 0)$ | $2, 3, 4$ | | |

Mọi đỉnh của $P$ có ba nhãn và mọi đỉnh của $Q$ có hai nhãn, nên theo phần 4 của @lem:lmkh-simple, trò chơi là không suy biến. Có ba cặp đủ nhãn khác $(0, 0)$:

- $(\frac15, 0, 0)$ với $(\frac16, 0)$, cặp này cho cân bằng thuần $\bar x = (1, 0, 0)$, $\bar y = (1, 0)$;
- $(\frac19, \frac19, 0)$ với $(\frac18, \frac14)$, cặp này cho $\bar x = (\frac12, \frac12, 0)$, $\bar y = (\frac13, \frac23)$;
- $(0, \frac2{11}, \frac1{11})$ với $(\frac1{10}, \frac3{10})$, cặp này cho $\bar x = (0, \frac23, \frac13)$, $\bar y = (\frac14, \frac34)$.

Ta gọi chúng là $E_1$, $E_2$ và $E_3$. Lợi ích của người chơi hàng là $1 / \mathbf 1^{\mathsf T} y$ và lợi ích của người chơi cột là $1 / \mathbf 1^{\mathsf T} x$: $(6, 5)$, $(\frac83, \frac92)$ và $(\frac52, \frac{11}3)$. Chẳng hạn, với $E_2$, $A \bar y = (\frac83, \frac83, \frac73)$ và $B^{\mathsf T} \bar x = (\frac92, \frac92)$.

::: figure fig:lmkh-polytopes {fig=c21-lmkh-polytopes width=0.9}
Các đa diện phản ứng tốt nhất của trò chơi @eq:lmkh-example. Bên trái: $P$, với sáu đỉnh của nó và các nhãn của chúng; các cạnh bị khuất là các nét đứt. Bên phải: $Q$, với nhãn của mỗi cạnh. Ba cân bằng $E_1$, $E_2$ và $E_3$ là các cặp đỉnh mà các nhãn của chúng gộp lại là $1, \dots, 5$.
:::

Đa diện lồi $P$ cũng là tập các nghiệm chấp nhận được của một quy hoạch tuyến tính ở dạng của C4. Thêm các biến bù $r = \mathbf 1 - B^{\mathsf T} x$. Khi đó $P$ là tập các $(x, r) \ge 0$ với $B^{\mathsf T} x + r = \mathbf 1$, và các nhãn của một điểm là các biến $x_i$ và $r_j$ bằng số 0 tại điểm đó. Theo @prop:lpsx-bfs-extreme, các đỉnh của $P$ tương ứng với các nghiệm cơ sở chấp nhận được của hệ này (@def:lpsx-basic-solution), và các nhãn của một đỉnh là các biến phi cơ sở của nó. Phần 1 của @lem:lmkh-simple nói rằng không biến cơ sở nào bằng số 0, nên không nghiệm cơ sở chấp nhận được nào là suy biến theo nghĩa của @def:lpsx-degenerate. Đây là lý do của từ không suy biến.

::: check chk:lmkh-polytopes
1. Điểm $(\frac1{10}, \frac1{10}, 0)$ của $P$ trong @eq:lmkh-example có các nhãn nào?
2. Vì sao $(0, 0)$ là đủ nhãn?
3. Trong trò chơi @eq:lmkh-example, những đỉnh nào của $Q$ có nhãn $2$?
:::
