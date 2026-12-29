---
title: "Định lý Helly tìm được gì"
source: content/G26-convex-geometry/01-helly/05-cvxh-uses.md
source_hash: "e71503f3"
translator: agent
reviewed_by: ""
---

Định lý Helly biến một câu hỏi về mọi tập của một họ thành một câu hỏi về $n + 1$ tập trong số chúng. Mục này trình bày bốn ứng dụng.

## Điểm trung tâm

Trung vị của $N$ số có ít nhất $N/2$ số ở mỗi phía, nếu ta đếm các số bằng nó ở cả hai phía. Trong $\mathbb{R}^n$ ta hỏi điều tương tự với các nửa không gian. Một nửa không gian đóng là một tập $\{x : \langle u, x \rangle \ge a\}$ với $u \ne 0$, và một nửa không gian mở là một tập $\{x : \langle u, x \rangle > a\}$ với $u \ne 0$. Phần bù của một nửa không gian đóng là một nửa không gian mở.

Cho $x_1, \dots, x_N$ là các điểm của $\mathbb{R}^n$, trong đó cho phép các điểm trùng nhau và mỗi điểm được đếm theo số lần nó xuất hiện. Độ sâu của một điểm $q$ là giá trị nhỏ nhất của số các chỉ số $i$ với $x_i \in H$, lấy trên mọi nửa không gian đóng $H$ chứa $q$. Một **điểm trung tâm** của các điểm là một điểm có độ sâu ít nhất $N/(n + 1)$.

Lấy các đỉnh $x_1 = (0, 0)$, $x_2 = (2, 0)$, $x_3 = (0, 2)$ và $x_4 = (2, 2)$ của một hình vuông. Tâm $(1, 1)$ của nó là trung điểm của $x_1 x_4$ và của $x_2 x_3$. Nếu một nửa không gian đóng $H$ chứa trung điểm của hai điểm, thì nó chứa một trong hai điểm đó. Vậy $H$ chứa ít nhất hai đỉnh, và nửa mặt phẳng $\{(x, y) : x \ge 1\}$ chứa đúng hai đỉnh. Độ sâu của tâm là $2 \ge 4/3$.

::: theorem thm:cvxh-centerpoint (Điểm trung tâm tồn tại) {lean="none: Mathlib không có điểm trung tâm"}
Cho $x_1, \dots, x_N$ là các điểm của $\mathbb{R}^n$ với $N \ge 1$, và cho phép các điểm trùng nhau. Khi đó có một điểm $c \in \operatorname{conv}\{x_1, \dots, x_N\}$ sao cho mỗi nửa không gian đóng chứa $c$ đều chứa $x_i$ với ít nhất $N/(n + 1)$ chỉ số $i$.
:::

::: proof
Với một tập $U \subseteq \mathbb{R}^n$, gọi $m(U)$ là số các chỉ số $i$ với $x_i \in U$, và đặt $C_U = \operatorname{conv}\{x_i : x_i \in U\}$. Gọi $\mathcal{U}$ là họ gồm $\mathbb{R}^n$ và mọi nửa không gian mở $U$ với $m(U) > nN/(n + 1)$. Tập $C_U$ chỉ phụ thuộc vào các chỉ số trong $U$, nên chỉ có hữu hạn tập $C_U$ với $U \in \mathcal{U}$, nhiều nhất $2^N$ tập. Ta liệt kê chúng là $C_1, \dots, C_k$ và thêm các bản sao của $C_{\mathbb{R}^n}$ cho đến khi $k \ge n + 1$.

Bất kỳ $n + 1$ tập nào trong số này cũng có điểm chung. Cho $U_1, \dots, U_{n+1} \in \mathcal{U}$. Mỗi $U_j$ bỏ sót ít hơn $N - nN/(n + 1) = N/(n + 1)$ chỉ số. Vậy ít hơn $N$ chỉ số bị một $U_j$ nào đó bỏ sót, và có một chỉ số $i$ với $x_i$ nằm trong mọi $U_j$. Khi đó $x_i$ nằm trong mọi $C_{U_j}$. Theo @thm:cvxh-helly có một điểm $c$ nằm trong mọi tập $C_U$. Nói riêng, $c \in C_{\mathbb{R}^n} = \operatorname{conv}\{x_1, \dots, x_N\}$.

Cho $H$ là một nửa không gian đóng với $c \in H$, và gọi $U$ là phần bù của nó, một nửa không gian mở. Giả sử $m(U) > nN/(n + 1)$. Khi đó $U \in \mathcal{U}$, và $c \in C_U \subseteq U$, vì $U$ là tập lồi. Điều này sai, nên $m(U) \le nN/(n + 1)$. Do đó $H$ chứa $x_i$ với ít nhất $N - nN/(n + 1) = N/(n + 1)$ chỉ số.
:::

Cận $N/(n + 1)$ có thể là tốt nhất. Lấy chín điểm trong ba cụm:
$$A = \{(0, 0), (1, 0), (0, 1)\}, \quad B = \{(12, 0), (11, 0), (11, 1)\}, \quad C = \{(6, 10), (5, 9), (7, 9)\}.$$
Định lý cho một điểm có độ sâu ít nhất $9/3 = 3$. Không có điểm nào có độ sâu $4$. Thật vậy, các điểm của $A \cup C$ thỏa $10x - 7y \le 10$, các điểm của $B \cup C$ thỏa $10x + 7y \ge 110$, và các điểm của $A \cup B$ thỏa $y \le 1$. Không có điểm $q$ nào thỏa cả ba bất đẳng thức, vì $y \le 1$ cho $10x \le 17$ và $10x \ge 103$. Giả sử $q$ có $10x - 7y > 10$. Khi đó nửa mặt phẳng đóng nơi $10x - 7y$ ít nhất bằng giá trị của nó tại $q$ chứa $q$ và không chứa điểm nào của $A \cup C$, nên nó chứa nhiều nhất ba điểm của $B$. Hai trường hợp kia cũng vậy. Vậy độ sâu lớn nhất đúng bằng $3$.

Chương trình tính độ sâu trong mặt phẳng bằng số học chính xác. Để tìm một điểm có độ sâu lớn, nó thử các điểm đã cho và các giao điểm của những đường thẳng đi qua hai trong số các điểm đó.

```go file=examples/G26/helly/helly.go region=centerpoint
// Centerpoint returns a candidate of largest depth and its depth. The
// set of points of depth at least k is an intersection of closed
// half-planes whose edges pass through two of the points, so when it is
// not empty one of its corners is a candidate.
func Centerpoint(pts []Vec) (Vec, int) {
    var best Vec
    d := -1
    for _, q := range Candidates(pts) {
        if e := Depth(q, pts); e > d {
            best, d = q, e
        }
    }
    return best, d
}
```

Với chín điểm, độ sâu tốt nhất nó tìm được là $3$, đúng số mà ta tìm được bằng chứng minh. Với hình vuông, nó tìm được độ sâu $2$.

## Định lý Jung

Một tập có đường kính $D$ nằm trong hình cầu bán kính $D$ có tâm tại mỗi điểm của nó. Định lý Jung cho một bán kính nhỏ hơn. Đường kính của một tập bị chặn khác rỗng $A$ là $\operatorname{diam} A = \sup\{|x - y| : x, y \in A\}$.

::: theorem thm:cvxh-jung (Định lý Jung) {lean="none: Mathlib không có định lý này"}
Cho $A \subseteq \mathbb{R}^n$ là tập khác rỗng và bị chặn với $\operatorname{diam} A = D$. Khi đó $A$ nằm trong một hình cầu đóng bán kính
$$R_n = D\sqrt{\frac{n}{2(n + 1)}}.$$
Nếu $A$ là tập các đỉnh của một đơn hình có số chiều $n$ mà mọi cạnh đều có độ dài $D$, thì không có hình cầu đóng nào có bán kính nhỏ hơn chứa $A$.
:::

Đây là **định lý Jung**. Hệ số $\sqrt{n/(2(n + 1))}$ bằng $0.5$ với $n = 1$, $0.5774$ với $n = 2$, $0.6124$ với $n = 3$ và $0.6742$ với $n = 10$. Nó tăng tới $\sqrt{1/2} \approx 0.7071$. Với $n = 1$, định lý nói rằng một tập có đường kính $D$ trên đường thẳng nằm trong một khoảng có độ dài $D$.

::: proof
Kế hoạch có bốn bước.

1. Một tập hữu hạn có một hình cầu nhỏ nhất chứa nó.
2. Tâm của hình cầu này nằm trong bao lồi của các điểm trên biên của nó.
3. Một tổng các bình phương cho cận đối với một tập hữu hạn.
4. Áp dụng định lý Helly cho các hình cầu để có cận đối với $A$.

Bước 1 đến 3. Cho $F = \{x_1, \dots, x_m\}$ là một tập hữu hạn sao cho $|x_i - x_j| \le D$ với mọi $i, j$. Đặt $r(z) = \max_i |z - x_i|$, một hàm liên tục. Theo @thm:extreme-value-rn, hàm này có một giá trị nhỏ nhất trên hình cầu đóng tâm $x_1$ bán kính $D$, tại một điểm $c$. Bên ngoài hình cầu này $r(z) \ge |z - x_1| > D \ge r(x_1)$, nên $R = r(c)$ là giá trị nhỏ nhất của $r$ trên $\mathbb{R}^n$. Gọi $S$ là tập các $i$ với $|c - x_i| = R$, và $K = \operatorname{conv}\{x_i : i \in S\}$.

Ta chứng minh rằng $c \in K$. Giả sử không phải vậy. Tập $K$ compact theo @cor:cvxh-hull-compact, nên theo @thm:extreme-value-rn nó có một điểm $p$ gần $c$ nhất. Cho $y \in K$ và $t \in (0, 1]$. Điểm $p + t(y - p)$ nằm trong $K$, nên
$$|c - p|^2 \le |c - p - t(y - p)|^2 = |c - p|^2 - 2t\langle c - p, y - p \rangle + t^2 |y - p|^2.$$
Ta chia cho $t$ và cho $t \to 0$. Điều này cho $\langle c - p, y - p \rangle \le 0$. Đặt $v = p - c \ne 0$. Khi đó với mọi $y \in K$
$$\langle v, y - c \rangle = \langle v, p - c \rangle - \langle c - p, y - p \rangle \ge |v|^2.$$
Với $s \in (0, 2)$ và $i \in S$, điều này cho
$$|c + sv - x_i|^2 = R^2 - 2s\langle v, x_i - c \rangle + s^2 |v|^2 \le R^2 - s(2 - s)|v|^2 < R^2.$$
Với $i \notin S$ ta có $|c - x_i| < R$, và điều này vẫn đúng tại $c + sv$ với $s$ nhỏ. Vậy $r(c + sv) < R$ với $s > 0$ nhỏ. Điều này không thể xảy ra, và do đó $c \in K$.

Theo @thm:cvxh-caratheodory ta có thể viết $c = \sum_{i \in S'} \lambda_i x_i$ với $S' \subseteq S$, mọi $\lambda_i > 0$, $\sum_i \lambda_i = 1$, và các điểm độc lập afin. Vậy $S'$ có $s \le n + 1$ phần tử. Cố định $j \in S'$. Vì $\sum_{i \in S'} \lambda_i (x_i - c) = 0$ và $|x_i - c| = R$ với $i \in S'$,
$$\sum_{i \in S'} \lambda_i |x_i - x_j|^2 = \sum_{i \in S'} \lambda_i \big(|x_i - c|^2 - 2\langle x_i - c, x_j - c \rangle + |x_j - c|^2\big) = 2R^2.$$
Số hạng với $i = j$ bằng $0$, và các số hạng khác nhiều nhất là $\lambda_i D^2$. Vậy $2R^2 \le (1 - \lambda_j)D^2$. Lấy tổng theo $s$ phần tử $j \in S'$ ta được $2sR^2 \le (s - 1)D^2$. Vì $(s - 1)/s$ tăng theo $s$ và $s \le n + 1$,
$$R^2 \le \frac{s - 1}{2s} D^2 \le \frac{n}{2(n + 1)} D^2.$$
Vậy $F$ nằm trong hình cầu đóng tâm $c$ bán kính $R_n$.

Bước 4. Với $x \in A$, gọi $B_x$ là hình cầu đóng tâm $x$ bán kính $R_n$. Một điểm $z$ nằm trong mọi $B_x$ khi và chỉ khi $A$ nằm trong hình cầu đóng tâm $z$ bán kính $R_n$. Nếu $A$ hữu hạn, Bước 3 áp dụng được cho $F = A$. Nếu không, các hình cầu $B_x$ lập thành một họ vô hạn các tập lồi compact. Với mỗi $n + 1$ điểm $y_0, \dots, y_n$ của $A$, Bước 3 áp dụng cho $F = \{y_0, \dots, y_n\}$ cho một điểm trong $B_{y_0} \cap \dots \cap B_{y_n}$. Vậy @cor:cvxh-helly-infinite cho một điểm nằm trong mọi $B_x$.

Trường hợp dấu bằng. Cho $v_0, \dots, v_n$ là các đỉnh, với $|v_i - v_j| = D$ khi $i \ne j$, và $g = \frac{1}{n+1}\sum_i v_i$. Vì $\sum_i (v_i - g) = 0$,
$$\sum_{i, j} |v_i - v_j|^2 = \sum_{i, j} \big(|v_i - g|^2 + |v_j - g|^2 - 2\langle v_i - g, v_j - g \rangle\big) = 2(n + 1)\sum_i |v_i - g|^2.$$
Vế trái bằng $n(n + 1)D^2$, nên $\sum_i |v_i - g|^2 = nD^2/2$. Tương tự, $\sum_i |v_i - q|^2 = (n + 1)|q - g|^2 + nD^2/2$ với mỗi điểm $q$. Nếu hình cầu tâm $q$ bán kính $r$ chứa mọi $v_i$, thì $(n + 1)r^2 \ge nD^2/2$, và do đó $r \ge R_n$.
:::

Một đơn hình như vậy tồn tại trong $\mathbb{R}^n$. Các điểm $(D/\sqrt{2})e_i$ với $i = 1, \dots, n + 1$ cách nhau một khoảng $D$. Chúng nằm trong tập $a + W$, trong đó $a = (D/\sqrt{2})e_1$ và $W = \{x \in \mathbb{R}^{n+1} : x_1 + \dots + x_{n+1} = 0\}$ có số chiều $n$. Theo @cor:orth-basis-exists, không gian $W$ có một cơ sở trực chuẩn $w_1, \dots, w_n$. Ánh xạ $a + w \mapsto (\langle w, w_1 \rangle, \dots, \langle w, w_n \rangle)$ từ $a + W$ vào $\mathbb{R}^n$ giữ nguyên mọi khoảng cách.

## Đường thẳng đi qua các đoạn thẳng

::: proposition prop:cvxh-transversal (Đường thẳng chung của các đoạn thẳng song song) {lean="none: Mathlib không có phát biểu này"}
Cho $S_1, \dots, S_m$ là hữu hạn đoạn thẳng thẳng đứng $S_i = \{a_i\} \times [b_i, c_i]$ trong $\mathbb{R}^2$ với $b_i \le c_i$. Hai đoạn trong số đó có thể nằm trên cùng một đường thẳng đứng. Giả sử ba đoạn bất kỳ trong số chúng cắt một đường thẳng chung. Khi đó có một đường thẳng cắt mọi đoạn.
:::

::: proof
Nếu mọi $a_i$ bằng nhau, đường thẳng đứng $x = a_1$ cắt mọi đoạn. Nếu $m \le 2$, một đường thẳng đi qua một điểm của mỗi đoạn là đủ. Vậy cho $m \ge 3$, và giả sử không phải mọi $a_i$ đều bằng nhau.

Một đường thẳng không thẳng đứng có dạng $y = sx + t$. Nó cắt $S_i$ khi và chỉ khi $(s, t)$ nằm trong
$$Q_i = \{(s, t) \in \mathbb{R}^2 : b_i \le a_i s + t \le c_i\}.$$
Mỗi $Q_i$ là tập lồi, vì nó là tập nằm giữa hai đường thẳng song song. Ta chứng minh rằng ba tập bất kỳ $Q_i, Q_j, Q_k$ có điểm chung. Có một đường thẳng chung $L$ của $S_i$, $S_j$ và $S_k$. Nếu $L$ không thẳng đứng, nó cho một điểm của $Q_i \cap Q_j \cap Q_k$. Nếu $L$ thẳng đứng, thì $a_i = a_j = a_k = a$, và có một chỉ số $l$ với $a_l \ne a$. Một đường thẳng chung của $S_i$, $S_j$ và $S_l$ không thẳng đứng, nên nó cắt đường thẳng $x = a$ tại một điểm, và điểm này nằm trong $S_i \cap S_j$. Vậy ba khoảng $[b_i, c_i]$, $[b_j, c_j]$ và $[b_k, c_k]$ cắt nhau từng đôi một. Theo @prop:cvxh-intervals chúng có một điểm chung $y_0$, và $(0, y_0) \in Q_i \cap Q_j \cap Q_k$. Bây giờ @thm:cvxh-helly trong $\mathbb{R}^2$ cho một điểm $(s, t)$ nằm trong mọi $Q_i$. Đường thẳng $y = sx + t$ cắt mọi đoạn.
:::

Chẳng hạn, các đoạn $S_1 = \{0\} \times [0, 1]$, $S_2 = \{1\} \times [1, 2]$ và $S_3 = \{2\} \times [3, 4]$ cho các điều kiện $t \in [0, 1]$, $s + t \in [1, 2]$ và $2s + t \in [3, 4]$. Điểm $(s, t) = (1.5, 0)$ thỏa các điều kiện này, nên đường thẳng $y = 1.5x$ cắt cả ba đoạn. Thêm $S_4 = \{3\} \times [0, 1]$. Một đường thẳng đi qua $S_2$ và $S_3$ có hệ số góc ít nhất là $3 - 2 = 1$. Tại $x = 3$ nó có độ cao ít nhất là $3 + 1 = 4 > 1$. Vậy $S_2$, $S_3$ và $S_4$ không có đường thẳng chung, và không có đường thẳng nào cắt cả bốn đoạn. Ba đoạn này cho thấy giả thiết của mệnh đề không thỏa ở đây.

## Định lý Kirchberger

Hai tập $P$ và $Q$ trong $\mathbb{R}^n$ được tách ngặt bởi một siêu phẳng $\{x : \langle u, x \rangle = c\}$ với $u \ne 0$ nếu $\langle u, p \rangle < c$ với mọi $p \in P$ và $\langle u, q \rangle > c$ với mọi $q \in Q$. Nếu $Q$ rỗng và $P$ hữu hạn, một siêu phẳng ở rất xa luôn làm được việc này.

::: theorem thm:cvxh-kirchberger (Định lý Kirchberger) {lean="none: Mathlib không có định lý này"}
Cho $P$ và $Q$ là các tập hữu hạn khác rỗng trong $\mathbb{R}^n$. Giả sử với mỗi tập $T \subseteq P \cup Q$ có nhiều nhất $n + 2$ điểm, các tập $T \cap P$ và $T \cap Q$ được tách ngặt bởi một siêu phẳng. Khi đó $P$ và $Q$ được tách ngặt bởi một siêu phẳng.
:::

Đây là **định lý Kirchberger**.

::: proof
Nếu $P \cup Q$ có nhiều nhất $n + 2$ điểm, lấy $T = P \cup Q$. Nếu không, với $p \in P$ và $q \in Q$ xét các tập
$$U_p = \{(u, c) \in \mathbb{R}^{n+1} : \langle u, p \rangle - c < 0\}, \qquad V_q = \{(u, c) \in \mathbb{R}^{n+1} : \langle u, q \rangle - c > 0\}.$$
Mỗi tập là một nửa không gian mở của $\mathbb{R}^{n+1}$, nên nó là tập lồi. Lấy $n + 2$ tập trong số này, và gọi $T$ là tập các điểm $p$ và $q$ của chúng. Khi đó $T$ có nhiều nhất $n + 2$ điểm, và một siêu phẳng $\{\langle u, x \rangle = c\}$ tách ngặt $T \cap P$ và $T \cap Q$ cho một điểm $(u, c)$ nằm trong $n + 2$ tập đó. Vậy @thm:cvxh-helly trong $\mathbb{R}^{n+1}$ cho một điểm $(u, c)$ nằm trong mọi tập $U_p$ và $V_q$. Nếu $u = 0$, thì $-c < 0$ nhờ một điểm của $P$ và $-c > 0$ nhờ một điểm của $Q$, điều này không thể xảy ra. Vậy $u \ne 0$, và siêu phẳng $\{\langle u, x \rangle = c\}$ tách ngặt $P$ và $Q$.
:::

Không thể giảm số $n + 2$. Trên đường thẳng lấy $P = \{0, 2\}$ và $Q = \{1\}$. Hai điểm bất kỳ trong ba điểm được tách ngặt, nhưng $P$ và $Q$ thì không, vì $1$ nằm giữa $0$ và $2$.

::: check chk:cvxh-uses

1. Tìm độ sâu của đỉnh $(2, 2)$ của hình vuông trong bài.
2. Một tập trong mặt phẳng có đường kính $2$. Tìm bán kính mà @thm:cvxh-jung cho.
3. Chứng minh rằng không có đường thẳng nào cắt ba đoạn thẳng $\{0\} \times [0, 1]$, $\{1\} \times [0, 1]$ và $\{2\} \times [5, 6]$.
:::
