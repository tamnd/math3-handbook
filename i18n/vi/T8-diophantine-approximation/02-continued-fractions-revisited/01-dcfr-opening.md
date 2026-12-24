---
title: "Hai số có cùng phần đuôi"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/01-dcfr-opening.md
source_hash: "92a701fa"
translator: agent
reviewed_by: ""
---

Các số $\sqrt2$ và $\frac{3+\sqrt2}{7}$ có các thương riêng
$$ \sqrt2 = [1; 2, 2, 2, 2, \dots], \qquad \frac{3+\sqrt2}{7} = [0; 1, 1, 1, 2, 2, 2, \dots] . $$
Từ một chỗ nào đó trở đi, hai danh sách giống nhau (@fig:dcfr-tails). Làm thế nào để thấy điều này mà không cần các khai triển? Câu trả lời là một hệ thức giữa hai số với các hệ số nguyên.

## Tích của các ma trận

Cho $\xi$ vô tỉ, với các thương riêng $a_0, a_1, \dots$, các phân số hội tụ $p_n/q_n$ và các thương đầy đủ $x_n = [a_n; a_{n+1}, \dots]$, nên $x_0 = \xi$ (@sec:cfr-finite). Hệ thức truy hồi của T1 là một tích các ma trận có định thức $-1$ (@thm:cfr-recurrence):
$$ \begin{pmatrix} a_0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} a_1 & 1 \\ 1 & 0 \end{pmatrix}\cdots\begin{pmatrix} a_n & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} p_n & p_{n-1} \\ q_n & q_{n-1} \end{pmatrix}, \qquad \xi = \frac{p_n x_{n+1} + p_{n-1}}{q_n x_{n+1} + q_{n-1}} . $$ {#eq:dcfr-matrix}
Một ma trận với các hàng $(a, b)$ và $(c, d)$ tác động lên một số vô tỉ $x$ theo quy tắc $x \mapsto \frac{ax+b}{cx+d}$. Mẫu số khác $0$, vì $x$ vô tỉ và $(c, d) \neq (0, 0)$. Một tích các ma trận tác động như phép hợp.

::: definition def:dcfr-equivalent (Các số tương đương)
Hai số thực vô tỉ $\xi$ và $\eta$ là tương đương nếu $\eta = \frac{a\xi + b}{c\xi + d}$ với các số nguyên $a, b, c, d$ nào đó thỏa mãn $ad - bc = \pm1$.
:::

Các ma trận nguyên có định thức $\pm1$ tạo thành một nhóm, nên đây là một quan hệ tương đương. Theo @eq:dcfr-matrix, mỗi $\xi$ tương đương với mọi thương đầy đủ của nó.

::: example ex:dcfr-root-two (Một ma trận nối hai số)
Ta có $\frac{3+\sqrt2}{7} = [0; 1, 1, \sqrt2]$, và tích của các ma trận ứng với $0, 1, 1$ có các hàng $(1, 1)$ và $(2, 1)$. Vậy
$$ \frac{\sqrt2 + 1}{2\sqrt2 + 1} = \frac{(\sqrt2+1)(2\sqrt2-1)}{7} = \frac{3+\sqrt2}{7}, \qquad 1\cdot1 - 1\cdot2 = -1 . $$
Hai số này tương đương.
:::

::: pitfall pit:dcfr-determinant
Các hệ số nguyên là chưa đủ. Ma trận với các hàng $(2, 0)$ và $(0, 1)$ đưa $\sqrt2$ đến $2\sqrt2 = [2; 1, 4, 1, 4, \dots]$, nhưng định thức của nó là $2$. Theo định lý tiếp theo, hai số này không tương đương.
:::

## Định lý Serret

::: theorem thm:dcfr-serret (Serret) {lean="none: Mathlib has no theorem about two numbers with the same tail"}
Cho $\xi$ và $\eta$ là các số thực vô tỉ với các thương đầy đủ $x_n$ và $y_n$. Chúng tương đương khi và chỉ khi $x_m = y_k$ với $m, k \geq 0$ nào đó, tức là các thương riêng trùng nhau từ một chỗ nào đó trở đi, sau một phép dịch.
:::

Để chứng minh, ta phải nhận ra một liên phân số trong một ma trận. Bổ đề tiếp theo làm việc này khi cột thứ nhất lớn hơn cột thứ hai.

::: lemma lem:dcfr-tail (Một thương đầy đủ từ một ma trận) {lean="none: a step of the theorem of Serret, not in Mathlib"}
Cho $P, P', Q, Q'$ là các số nguyên với $PQ' - P'Q = \pm1$ và $Q > Q' > 0$. Cho $x > 1$ vô tỉ và $\eta = \frac{Px + P'}{Qx + Q'}$. Khi đó $x$ là một thương đầy đủ của $\eta$.
:::

::: proof
Các số $P$ và $Q$ nguyên tố cùng nhau, và $Q \geq 2$. Vậy $P/Q$ không là số nguyên. Theo @prop:cfr-rational-finite, nó có đúng hai khai triển hữu hạn, và độ dài của chúng hơn kém nhau một. Do đó ta có thể viết $P/Q = [b_0; b_1, \dots, b_m]$ với $m \geq 1$ và với $(-1)^{m-1} = PQ' - P'Q$. Số nguyên $b_0$ có thể âm, và $b_i \geq 1$ với $i \geq 1$.

Cho $p_i/q_i$ là các phân số hội tụ của khai triển này. Khi đó $p_m = P$ và $q_m = Q$, vì cả hai phân số đều tối giản với mẫu số dương. Theo @prop:cfr-determinant, $Pq_{m-1} - p_{m-1}Q = (-1)^{m-1} = PQ' - P'Q$. Do đó $P(Q' - q_{m-1}) = Q(P' - p_{m-1})$, và $Q$ là ước của $Q' - q_{m-1}$. Ở đây $0 < Q' < Q$ và $0 < q_{m-1} \leq q_m = Q$, nên $\lvert Q' - q_{m-1}\rvert < Q$. Hiệu này bằng $0$, và khi đó cũng có $P' = p_{m-1}$. Theo @thm:cfr-recurrence, $\eta = \frac{p_m x + p_{m-1}}{q_m x + q_{m-1}} = [b_0; b_1, \dots, b_m, x]$. Thay $x > 1$ bằng khai triển vô hạn của chính nó, có thương riêng đầu tiên ít nhất bằng $1$. Đây là một khai triển vô hạn của $\eta$, và một số vô tỉ chỉ có một khai triển như vậy (@sec:cfr-infinite). Vậy $x$ là thương đầy đủ của $\eta$ có chỉ số $m + 1$.
:::

Bây giờ ta chứng minh @thm:dcfr-serret. Kế hoạch như sau. Viết $\eta$ theo một thương đầy đủ $x_{n+1}$ của $\xi$, xét ma trận mới với $n$ lớn, và thấy rằng cột thứ nhất của nó lớn hơn cột thứ hai.

::: proof
Trước hết, giả sử $x_m = y_k$. Theo @eq:dcfr-matrix, $\xi$ tương đương với $x_m$ và $\eta$ tương đương với $y_k$. Vậy $\xi$ và $\eta$ tương đương. (Với $m = 0$ thì không có gì phải chứng minh, vì $x_0 = \xi$.)

Bây giờ cho $\eta = \frac{a\xi+b}{c\xi+d}$ với $ad - bc = \pm1$. Nếu $c\xi + d < 0$, ta đổi dấu cả bốn số nguyên. Vậy ta có thể giả sử $c\xi + d > 0$. Với $n \geq 2$, thay @eq:dcfr-matrix vào:
$$ \eta = \frac{P x_{n+1} + P'}{Q x_{n+1} + Q'}, \qquad Q = cp_n + dq_n, \quad Q' = cp_{n-1} + dq_{n-1}, $$
với $P = ap_n + bq_n$ và $P' = ap_{n-1} + bq_{n-1}$. Định thức $PQ' - P'Q$ là tích của hai định thức $\pm1$. Ta so sánh $Q$ và $Q'$. Vì
$$ Q = q_n(c\xi + d) + c\,(p_n - q_n\xi), \qquad Q' = q_{n-1}(c\xi+d) + c\,(p_{n-1} - q_{n-1}\xi) $$
và $p_n - q_n\xi \to 0$ (@thm:cfr-error), ta được $Q' \to \infty$. Hiệu $Q - Q'$ là $(q_n - q_{n-1})(c\xi + d)$ cộng với một số hạng tiến đến $0$. Vì $q_n - q_{n-1} \geq q_{n-2}$, nên cũng có $Q - Q' \to \infty$. Với $n$ lớn ta có $Q > Q' > 0$, và $x_{n+1} > 1$ là vô tỉ. Theo @lem:dcfr-tail, số $x_{n+1}$ là một thương đầy đủ của $\eta$.
:::

## Cùng hình ảnh đó trong một cơ sở khác

Trong T1, các phân số hội tụ của $\xi$ là các đỉnh của hai đường gấp khúc, gọi là các cánh buồm, ở hai phía của đường thẳng $y = \xi x$ (@fig:cfr-lattice-sail). Một ma trận có định thức $\pm1$ đưa dàn $\mathbb{Z}^2$ đến chính nó và đưa đường thẳng của $\xi$ đến đường thẳng của $\eta$ (@fig:dcfr-geodesic).

::: figure fig:dcfr-geodesic {fig=t8-dcfr-geodesic width=1.0}
Các đường thẳng có hệ số góc $\sqrt2$ và $\frac{3+\sqrt2}{7}$, với các phân số hội tụ là các điểm $(q_n, p_n)$ và hai cánh buồm đi qua chúng. Ma trận của @ex:dcfr-root-two đưa các đỉnh được đánh dấu bên trái đến các đỉnh được đánh dấu bên phải. Các đỉnh $(0, 1)$ và $(1, 0)$ bên phải không là ảnh của đỉnh nào.
:::

Trong hình, ánh xạ là $(q, p) \mapsto (2p + q, p + q)$. Nó đưa các đỉnh $(1, 1)$, $(2, 3)$, $(5, 7)$ của $\sqrt2$ đến các đỉnh $(3, 2)$, $(8, 5)$, $(19, 12)$ của $\frac{3+\sqrt2}{7}$. Phần đầu của một cánh buồm phụ thuộc vào các trục, và ánh xạ làm các trục di chuyển. Xa $0$, cánh buồm chỉ phụ thuộc vào đường thẳng, và các số tương đương có chung phần này.

::: check chk:dcfr-opening
1. Tìm thương đầy đủ đầu tiên mà $\sqrt2$ và $1 + \sqrt2$ có chung, và một ma trận nối hai số đó.
2. Ma trận nào nối $\xi$ và $\xi + 5$? Ma trận nào nối $\xi$ và $1/\xi$?
3. Chứng minh của @lem:dcfr-tail dùng ở đâu việc một số hữu tỉ có hai khai triển?
:::
