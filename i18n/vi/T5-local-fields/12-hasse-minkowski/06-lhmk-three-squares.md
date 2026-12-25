---
title: "Ba bình phương"
source: content/T5-local-fields/12-hasse-minkowski/06-lhmk-three-squares.md
source_hash: "d19bef46"
translator: agent
reviewed_by: ""
---

Những số nào là tổng của ba bình phương? Ta thử các số đầu tiên: $1$, $2 = 1 + 1$, $3 = 1 + 1 + 1$, $4$, $5 = 4 + 1$, $6 = 4 + 1 + 1$. Số $7$ thì không được. @fig:lhmk-three-squares cho thấy các số đến $256$, xếp thành các hàng tám số. Các số không viết được lấp đầy cột của $7$, và có thêm một vài số trong các cột của $4$ và $8$.

::: figure fig:lhmk-three-squares {fig=t5-lhmk-three-squares width=0.95}
Các số từ $1$ đến $256$ trong bốn khối với các hàng tám số. Bên trái mỗi hàng là số đầu tiên của hàng. Một ô được tô là một số không phải là tổng của ba bình phương. Cột của $7$, $15$, $23$ và tiếp theo được tô hết. Các ô được tô khác là $4$ và $16$ nhân với các số như vậy.
:::

::: theorem thm:lhmk-three-squares (Ba bình phương) {lean="none: thư viện này chỉ có một chiều, cho một lớp số modulo 8"}
Cho $n \geq 1$ là một số nguyên. Khi đó $n = x^2 + y^2 + z^2$ có nghiệm với $x, y, z \in \mathbb{Z}$ khi và chỉ khi $n$ không có dạng $4^a(8b + 7)$ với $a, b \geq 0$.
:::

Đây là [[three-square-theorem|định lý ba bình phương]]. T1 đã phát biểu nó (@prop:sqs-three-squares) và chứng minh rằng điều kiện này là cần (@prop:sqs-three-squares-obstruction). Bây giờ ta có thể chứng minh chiều khó. Định lý Hasse-Minkowski cho các số hữu tỉ $x, y, z$. Bổ đề sau biến chúng thành các số nguyên.

::: lemma lem:lhmk-davenport-cassels (Davenport và Cassels) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $Q$ là một dạng toàn phương xác định dương $k$ biến trên $\mathbb{Q}$ với $Q(x) \in \mathbb{Z}$ với mọi $x \in \mathbb{Z}^k$. Giả sử với mỗi $x \in \mathbb{Q}^k$, có $y \in \mathbb{Z}^k$ với
$$ Q(x - y) < 1 . $$ {#eq:lhmk-near}
Nếu $Q$ biểu diễn một số nguyên $n \geq 1$ trên $\mathbb{Q}$ thì nó biểu diễn $n$ trên $\mathbb{Z}$.
:::

Đây là **bổ đề Davenport-Cassels**.

::: proof
*Kế hoạch.* Lấy một nghiệm hữu tỉ có mẫu số nhỏ nhất, và một điểm nguyên gần nó. Đường thẳng qua hai điểm này cắt mặt $Q = n$ tại một điểm thứ hai. Ta chứng tỏ rằng điểm này có mẫu số nhỏ hơn.

Gọi $B$ là dạng song tuyến tính với $Q(x + y) = Q(x) + 2B(x, y) + Q(y)$. Với $x, y \in \mathbb{Z}^k$, số $2B(x, y)$ là số nguyên. Gọi $t \geq 1$ là số nguyên nhỏ nhất sao cho có $x \in \mathbb{Z}^k$ với $Q(x) = t^2n$. Ta phải chứng tỏ $t = 1$.

Theo @eq:lhmk-near, có $y \in \mathbb{Z}^k$ sao cho $z = \frac1tx - y$ thỏa mãn $Q(z) < 1$. Nếu $z = 0$ thì $\frac1tx = y$ là một điểm nguyên với $Q(y) = n$, nên $t = 1$. Giả sử $z \neq 0$. Khi đó $0 < Q(z) < 1$, vì $Q$ xác định dương. Ta định nghĩa các số nguyên
$$ a = Q(y) - n , \qquad b = 2nt - 2B(x, y) , \qquad t' = at + b , $$ {#eq:lhmk-dc-numbers}
và vectơ $x' = ax + by \in \mathbb{Z}^k$. Hai phép tính ngắn kết thúc chứng minh. Thứ nhất, ta có
$$ \begin{aligned} Q(x') &= a^2Q(x) + 2ab\,B(x, y) + b^2Q(y) \\ &= a^2t^2n + ab(2nt - b) + b^2(n + a) = n(at + b)^2 = t'^2n . \end{aligned} $$
Thứ hai, ta có
$$ \begin{aligned} tt' &= at^2 + bt = t^2Q(y) - nt^2 + 2nt^2 - 2tB(x, y) \\ &= t^2Q(y) - 2tB(x, y) + Q(x) = t^2\,Q\bigl( \tfrac1tx - y \bigr) = t^2Q(z) . \end{aligned} $$
Vậy $t' = tQ(z)$ và $0 < t' < t$. Khi đó $x'$ và $t'$ mâu thuẫn với cách chọn $t$.
:::

@fig:lhmk-davenport-cassels cho thấy một bước.

::: figure fig:lhmk-davenport-cassels {fig=t5-lhmk-davenport-cassels width=0.75}
Bước này trên đường tròn $x^2 + y^2 = 13$. Điểm hữu tỉ $(\frac{18}5, \frac15)$ ở gần điểm nguyên $(4, 0)$. Đường thẳng qua hai điểm này cắt lại đường tròn tại $(-2, 3)$. Mẫu số giảm từ $5$ xuống $1$.
:::

Chứng minh này là một thuật toán: lặp lại bước trên cho đến khi $t = 1$. Nhân tử $Q(z)$ cho biết mẫu số giảm bao nhiêu lần.

::: example ex:lhmk-three-squares (Hai bước cho số 19)
Ta có $43^2 + 15^2 + 15^2 = 2299 = 11^2 \cdot 19$. Vậy $\frac1{11}(43, 15, 15)$ là một nghiệm hữu tỉ với $n = 19$. Điểm nguyên gần nhất là $y = (4, 1, 1)$ với $Q(y) = 18$. Các số trong @eq:lhmk-dc-numbers là
$$ a = -1 , \qquad b = 2 \cdot 19 \cdot 11 - 2(172 + 30) = 14 , \qquad t' = -11 + 14 = 3 , $$
và $x' = -(43, 15, 15) + 14(4, 1, 1) = (13, -1, -1)$. Quả thật, $169 + 1 + 1 = 9 \cdot 19$.

Ở bước thứ hai, $\frac13(13, -1, -1)$ gần $(4, 0, 0)$. Bây giờ $a = -3$, $b = 114 - 104 = 10$ và $t' = -9 + 10 = 1$. Điểm mới là $-3(13, -1, -1) + 10(4, 0, 0) = (1, 3, 3)$, và $1 + 9 + 9 = 19$.
:::

::: proof of=thm:lhmk-three-squares
Điều kiện là cần theo @prop:sqs-three-squares-obstruction. Ta chứng tỏ rằng nó là đủ. Đặt $Q = \langle 1, 1, 1 \rangle$, và cho $n \geq 1$ không có dạng $4^a(8b + 7)$. Trước hết, ta chứng tỏ rằng $Q$ biểu diễn $n$ trên $\mathbb{Q}$. Theo @cor:lhmk-represents, ta có thể xét từng chỗ.

- Với $v = \infty$, điều này đúng vì $n > 0$.
- Với $p$ lẻ, dạng $Q$ đẳng hướng theo @prop:lqfm-unimodular. Vậy nó phổ dụng.
- Với $p = 2$, ta có $d(Q) = 1$, và theo @cor:lqfm-values, $Q$ biểu diễn mỗi số không thuộc lớp của $-1$. Đặt $n = 4^an'$, trong đó $n'$ không chia hết cho $4$. Nếu $n'$ chẵn thì $n$ không thuộc lớp của một phần tử khả nghịch. Nếu $n'$ lẻ thì $n' \not\equiv 7 \pmod 8$, nên $-n'$ không đồng dư với $1$ modulo $8$ và không là bình phương trong $\mathbb{Q}_2$. Trong cả hai trường hợp, $n$ không thuộc lớp của $-1$.

Bây giờ ta dùng @lem:lhmk-davenport-cassels. Dạng $Q$ xác định dương và có giá trị nguyên trên $\mathbb{Z}^3$. Với $x \in \mathbb{Q}^3$, chọn $y \in \mathbb{Z}^3$ với $\lvert x_i - y_i \rvert \leq \frac12$ với mỗi $i$. Khi đó $Q(x - y) \leq \frac34 < 1$. Vậy $Q$ biểu diễn $n$ trên $\mathbb{Z}$.
:::

::: corollary cor:lhmk-triangular (Ba số tam giác) {lean="none: chứng minh cần định lý ba bình phương, mà thư viện này chưa phát biểu"}
Mỗi số nguyên $n \geq 0$ là tổng của ba số tam giác $\frac{m(m + 1)}2$ với $m \geq 0$.
:::

::: proof
Số $8n + 3$ là tổng của ba bình phương, $8n + 3 = x^2 + y^2 + z^2$. Một bình phương là $0$, $1$ hoặc $4$ modulo $8$, và tổng chỉ có thể là $3$ modulo $8$ nếu cả ba bình phương là $1$. Vậy $x$, $y$, $z$ lẻ, và ta có thể lấy chúng dương. Ta viết $x = 2k + 1$, $y = 2l + 1$, $z = 2m + 1$. Khi đó $x^2 = 8 \cdot \frac{k(k + 1)}2 + 1$, và với $y$ và $z$ cũng vậy. Do đó ta có
$$ n = \frac{k(k + 1)}2 + \frac{l(l + 1)}2 + \frac{m(m + 1)}2 . $$
:::

Ngày 10 tháng 7 năm 1796, Gauss ghi định lý này vào nhật ký của mình, kèm theo từ EUREKA. Chẳng hạn, $8 \cdot 5 + 3 = 43 = 25 + 9 + 9$ cho $5 = 3 + 1 + 1$.

Bốn bình phương thì luôn đủ. Nếu $n = 4^a(8b + 7)$ thì $8b + 6$ là tổng của ba bình phương, nên $8b + 7$ là tổng của bốn bình phương, và $n$ cũng vậy. Đây là một chứng minh thứ hai của định lý Lagrange (@thm:sqs-four-squares).

::: pitfall pit:lhmk-near (Điều kiện về khoảng cách là cần thiết)
Dạng $x^2 + 11y^2$ có giá trị nguyên và xác định dương. Nó biểu diễn $3$ trên $\mathbb{Q}$, vì $3 = \left(\frac12\right)^2 + 11\left(\frac12\right)^2$. Trên $\mathbb{Z}$, nó không biểu diễn $3$. Điều kiện @eq:lhmk-near không đúng với $x = \left(\frac12, \frac12\right)$: giá trị nhỏ nhất của $Q(x - y)$ là $3$.
:::

::: check chk:lhmk-three-squares
1. Những số nào trong các số $96$, $112$, $1000$ và $2023$ là tổng của ba bình phương?
2. Bắt đầu với $\left(\frac75, \frac15\right)$ trên $x^2 + y^2 = 2$ và thực hiện một bước của bổ đề.
3. Điều kiện @eq:lhmk-near đúng với những dạng nào trong các dạng $x^2 + y^2$, $x^2 + 2y^2$, $x^2 + 3y^2$ và $x^2 + xy + y^2$?
:::
