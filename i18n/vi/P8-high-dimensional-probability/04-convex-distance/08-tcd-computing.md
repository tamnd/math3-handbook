---
title: "Tính toán"
source: content/P8-high-dimensional-probability/04-convex-distance/08-tcd-computing.md
source_hash: "e69031f5"
translator: agent
reviewed_by: ""
---

Theo định nghĩa, $d_T(x, A)$ là cận trên đúng theo mọi cách đặt giá. @prop:tcd-hull biến nó thành một bài toán hình học: tìm điểm gần $0$ nhất trong bao lồi $V$ của một tập hữu hạn $U \subseteq \{0, 1\}^n$. Ta giữ một điểm $v = \sum_j w_j u_j$ của bao lồi cùng với các trọng số của nó, rồi cải thiện dần điểm này.

Mỗi điểm của bao lồi cho hai cận, và hai cận này cho ta biết khi nào nên dừng.

::: proposition prop:tcd-certify (Một cận sai số cho mỗi điểm) {lean="none: dùng khoảng cách lồi"}
Đặt $U = U(x, A)$ và $V = V(x, A)$, và cho $v \in V$ với $v \ne 0$. Khi đó
$$ \frac{\min_{u \in U} \langle v, u \rangle}{\lvert v \rvert} \le d_T(x, A) \le \lvert v \rvert . $$ {#eq:tcd-certify}
:::

::: proof
Cận trên là @prop:tcd-hull. Các tọa độ của $v$ không âm, nên $\alpha = v/\lvert v \rvert$ là một cách chọn được phép trong @eq:tcd-convex-distance. Cách chọn này cho cận dưới.
:::

Nếu hai cận bằng nhau thì $v$ là điểm gần nhất.

::: algorithm alg:tcd-least-norm (Chuẩn nhỏ nhất trong một bao lồi)
Đầu vào: các vectơ $u_1, \ldots, u_N$ không có tọa độ âm, và một sai số cho phép $\tau > 0$.

1. Cho $v$ là vectơ ngắn nhất trong các vectơ này. Gán cho nó trọng số $1$ và gán cho các vectơ khác trọng số $0$.
2. Nếu $\lvert v \rvert \le \tau$, trả về hai cận $0$ và $\lvert v \rvert$.
3. Cho $u_p$ là vectơ có giá trị $\langle v, u_j \rangle$ nhỏ nhất theo mọi $j$, và cho $u_q$ là vectơ có giá trị này lớn nhất theo mọi $j$ có trọng số $w_j$ dương.
4. Nếu $\lvert v \rvert - \langle v, u_p \rangle / \lvert v \rvert \le \tau$, trả về hai cận $\langle v, u_p \rangle / \lvert v \rvert$ và $\lvert v \rvert$.
5. Đặt $s = \min\big( w_q, \langle v, u_q - u_p \rangle / \lvert u_q - u_p \rvert^2 \big)$. Chuyển trọng số $s$ từ $u_q$ sang $u_p$, nên $v$ trở thành $v + s(u_p - u_q)$. Quay lại bước 2.
:::

Hàm `LeastNorm` trong `examples/P8/convexdist/convexdist.go` là thuật toán này, và hàm `Distance` áp dụng nó cho các vectơ sai khác của một điểm và một tập.

*Vì sao thuật toán đúng.* Các cận được trả về là đúng, theo @prop:tcd-certify. Ở bước 5 ta có $\langle v, u_q \rangle \ge \lvert v \rvert^2 > \langle v, u_p \rangle$, vì $\lvert v \rvert^2$ là một trung bình của các giá trị $\langle v, u_j \rangle$ với các trọng số dương. Vậy $\lvert v + s(u_p - u_q) \rvert$ giảm theo $s$ từ $0$ đến $\langle v, u_q - u_p \rangle / \lvert u_q - u_p \rvert^2$, và mỗi bước làm cho $v$ ngắn hơn. Các điểm $v$ hội tụ đến điểm gần nhất, nên vòng lặp kết thúc với mỗi $\tau > 0$ [@mitchell1974].

Với @ex:tcd-two-points, một bước là đủ. Điểm bắt đầu là $v = (0, 0, 1)$, với $u_p = (1, 1, 0)$ và $u_q = v$. Khi đó $s = \min(1, \frac13)$, và điểm mới là $(\frac13, \frac13, \frac23)$. Bây giờ cả hai cận bằng $\sqrt{2/3}$.

Phần kiểm thử của gói xác minh @eq:tcd-talagrand với cả $255$ tập con khác rỗng của $\{0, 1\}^3$ và ba phân phối của các bit.

::: check chk:tcd-computing
1. Thuật toán trả về gì nếu $x \in A$?
2. Bao lồi của các vectơ sai khác $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$ có điểm gần nhất là $\frac13 (1, 1, 1)$. Với $v = (\frac12, \frac12, 0)$, @eq:tcd-certify cho những cận nào?
:::
