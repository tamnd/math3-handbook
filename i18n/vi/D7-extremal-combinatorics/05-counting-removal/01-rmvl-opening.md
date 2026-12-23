---
title: "Sáu điểm, ba bộ ba"
source: content/D7-extremal-combinatorics/05-counting-removal/01-rmvl-opening.md
source_hash: "39bb8463"
translator: agent
reviewed_by: ""
---

::: definition def:rmvl-six-three (Điều kiện sáu điểm)
Một tập $S$ gồm các bộ ba điểm thỏa mãn *điều kiện sáu điểm* nếu không có tập nào gồm không quá 6 điểm chứa 3 bộ ba của $S$. Cho các số nguyên $n \ge 3$, $v \ge 4$ và $e \ge 2$. Gọi $f(n; v, e)$ là số lớn nhất các bộ ba trên $n$ điểm sao cho không có tập nào gồm không quá $v$ điểm trong đó chứa $e$ bộ ba. Vậy $f(n; 6, 3)$ là kích thước lớn nhất của một tập các bộ ba trên $n$ điểm thỏa mãn điều kiện sáu điểm.
:::

Với $n \le 6$, mọi bộ ba đều nằm trên không quá 6 điểm, nên $f(4; 6, 3) = f(5; 6, 3) = f(6; 6, 3) = 2$. Một phép tìm kiếm bằng máy tính cho các giá trị tiếp theo là 3, 4 và 6 với $n = 7$, 8 và 9 (@sec:rmvl-computing).

Hai bộ ba có thể có hai điểm chung. Khi đó chúng tách rời khỏi mọi bộ ba khác, và ta mất rất ít nếu cấm điều này. Ta gọi một tập các bộ ba là *tuyến tính* nếu hai bộ ba bất kỳ của nó có không quá một điểm chung.

::: lemma lem:rmvl-linear (Chỉ cần xét các hệ tuyến tính)
Cho $S$ là một tập các bộ ba trên $n$ điểm thỏa mãn điều kiện sáu điểm. Khi đó $S$ có một tập con tuyến tính với ít nhất $\lvert S \rvert - \frac{n}{4}$ bộ ba.
:::

::: proof
Xét hai bộ ba của $S$ có hai điểm chung. Chúng cùng nhau phủ một tập $Q$ gồm 4 điểm. Nếu một bộ ba thứ ba có một điểm trong $Q$ thì ba bộ ba này nằm trên không quá 6 điểm. Vậy mọi bộ ba khác của $S$ đều rời với $Q$. Do đó các tập $Q$ của các cặp bộ ba khác nhau thì rời nhau, và có không quá $\frac{n}{4}$ tập như vậy. Trong mỗi $Q$, ta xóa một trong hai bộ ba.
:::

## Đồ thị của các bộ ba

Cho $S$ là một tập các bộ ba. *Đồ thị của các bộ ba* $G_S$ có các đỉnh là các điểm, và hai điểm kề nhau nếu có một bộ ba của $S$ chứa cả hai. Mỗi bộ ba cho một tam giác của $G_S$. Có thể còn có những tam giác khác, với ba cạnh đến từ ba bộ ba khác nhau.

::: proposition prop:rmvl-triangles (Mỗi cạnh nằm trong đúng một tam giác)
Cho $S$ là một tập tuyến tính các bộ ba. Khi đó $S$ thỏa mãn điều kiện sáu điểm khi và chỉ khi mỗi tam giác của $G_S$ là một bộ ba của $S$. Trong trường hợp này, mỗi cạnh của $G_S$ nằm trong đúng một tam giác của $G_S$.
:::

::: proof
Cho $xyz$ là một tam giác của $G_S$ không phải là một bộ ba của $S$. Các cạnh của nó đến từ ba bộ ba khác nhau: nếu một bộ ba chứa hai trong các cạnh này thì nó chính là $xyz$. Gọi ba bộ ba đó là $\{x, y, u\}$, $\{y, z, v\}$, $\{x, z, w\}$. Chúng nằm trên không quá 6 điểm $x, y, z, u, v, w$. Vậy $S$ không thỏa mãn điều kiện.

Bây giờ cho ba bộ ba $T_1, T_2, T_3$ của $S$ nằm trên 6 điểm. Theo nguyên lý bao hàm và loại trừ, ta có
$$ 6 \ge \lvert T_1 \cup T_2 \cup T_3 \rvert = 9 - \lvert T_1 \cap T_2 \rvert - \lvert T_1 \cap T_3 \rvert - \lvert T_2 \cap T_3 \rvert + \lvert T_1 \cap T_2 \cap T_3 \rvert . $$
Mỗi giao trong ba giao của hai bộ ba có không quá một điểm. Vậy cả ba giao đều có đúng một điểm, và không có điểm nào nằm trong cả ba bộ ba. Ba điểm chung này khác nhau, và hai điểm bất kỳ trong chúng nằm trong một trong các bộ ba. Vậy chúng tạo thành một tam giác của $G_S$. Nếu tam giác này là một bộ ba của $S$ thì nó có hai điểm chung với $T_1$, nên nó chính là $T_1$. Khi đó điểm chung của $T_2$ và $T_3$ cũng nằm trong $T_1$, nhưng không có điểm nào nằm trong cả ba bộ ba.

Với câu cuối cùng, mỗi cạnh nằm trong một bộ ba của $S$, và do đó nằm trong một tam giác. Nếu mọi tam giác đều là bộ ba thì một tam giác thứ hai có cạnh này sẽ là một bộ ba thứ hai chứa cùng hai điểm đó.
:::

## Các bộ ba từ một tập không có cấp số cộng

Các hệ lớn đến từ đâu? Một tập số *không có ba số hạng lập thành cấp số cộng* nếu nó không chứa $a$, $a + d$, $a + 2d$ với $d \ne 0$. Nói cách khác, với các phần tử $x, y, z$ của tập đó, ta chỉ có $x + y = 2z$ khi $x = y = z$. Định nghĩa này cũng dùng được cho các thặng dư modulo một số lẻ $m$, với đồng dư thức $x + y \equiv 2z$ thay cho phương trình.

::: proposition prop:rmvl-construction (Các bộ ba từ cấp số cộng)
Cho $m$ là một số nguyên dương lẻ, và cho $A$ là một tập các thặng dư modulo $m$ sao cho $x + y \equiv 2z \pmod m$ với $x, y, z \in A$ chỉ xảy ra khi $x = y = z$. Lấy ba lớp rời nhau $X$, $Y$, $Z$, mỗi lớp có $m$ điểm mang tên là các thặng dư modulo $m$. Khi đó $m \lvert A \rvert$ bộ ba
$$ \{x, \; x + a, \; x + 2a\} \quad \text{với } x \in X, \; x + a \in Y, \; x + 2a \in Z, \; a \in A , $$
tạo thành một hệ tuyến tính trên $3m$ điểm thỏa mãn điều kiện sáu điểm.
:::

::: proof
Hai điểm bất kỳ trong ba điểm xác định $x$ và $a$. Với các điểm trong $X$ và $Z$, điều này đúng vì $m$ lẻ, nên $2a$ xác định $a$. Vậy các bộ ba này khác nhau, và hệ là tuyến tính.

Bây giờ lấy một tam giác của đồ thị của các bộ ba. Không có cạnh nào nối hai điểm của cùng một lớp, nên tam giác có các điểm $x \in X$, $y \in Y$ và $z \in Z$. Ba cạnh cho $a, b, c \in A$ với $y \equiv x + a$, $z \equiv y + b$ và $z \equiv x + 2c$. Vậy $a + b \equiv 2c$, và theo giả thiết $a = b = c$. Do đó tam giác này là bộ ba ứng với $x$ và $a$. Khẳng định suy ra từ @prop:rmvl-triangles.
:::

::: example ex:rmvl-mod-nine (36 bộ ba trên 27 điểm)
Cho $m = 9$ và $A = \{1, 2, 4, 5\}$. Các tổng của hai phần tử khác nhau là $3, 5, 6, 6, 7$ và $0$ modulo 9. Các số gấp đôi $2z$ là $2, 4, 8, 1$. Không có số nào nằm trong cả hai danh sách, nên $A$ không có cấp số cộng modulo 9. Ta được $9 \cdot 4 = 36$ bộ ba trên 27 điểm, đó là hệ của @fig:rmvl-opening. Đồ thị của nó có $3 \cdot 36 = 108$ cạnh, và mỗi cạnh nằm trong đúng một tam giác. Một hệ tuyến tính trên 27 điểm có không quá $\frac{1}{3} \binom{27}{2} = 117$ bộ ba, nên 36 là một tỉ lệ đáng kể so với mức mà các hệ tuyến tính cho phép.
:::

@fig:rmvl-tripartite cho thấy đồ thị của một hệ nhỏ hơn.

::: figure fig:rmvl-tripartite {fig=d7-rmvl-tripartite width=0.62}
Đồ thị của hệ với $m = 3$ và $A = \{0, 1\}$. Mỗi lớp trong ba lớp $X$, $Y$, $Z$ có các điểm 0, 1, 2. Ba tam giác có cạnh nét liền là các bộ ba với $a = 0$, và ba tam giác có cạnh nét đứt ứng với $a = 1$. Một bộ ba được tô bóng. Mỗi cạnh trong 18 cạnh nằm trong một trong 6 tam giác này, và đồ thị không có tam giác nào khác.
:::

Số bộ ba là $m \lvert A \rvert$. Vậy câu hỏi mở đầu gắn với một câu hỏi về các số: tập $A$ có thể lớn đến mức nào? Nếu có các tập với $\lvert A \rvert \ge cm$ cho một số $c > 0$ cố định và mọi $m$ đủ lớn thì ta được $c m^2$ bộ ba. Ta sẽ thấy rằng cả hai điều này đều không thể xảy ra, và lý do là một mệnh đề về các tam giác trong đồ thị.

::: pitfall pit:rmvl-even (Môđun chẵn)
Với $m = 4$, tập $A = \{0, 2\}$ không có ba thặng dư khác nhau lập thành cấp số cộng. Nhưng $0 + 0 \equiv 2 \cdot 2 \pmod 4$, nên $A$ không thỏa mãn điều kiện của @prop:rmvl-construction. Các bộ ba $\{x, x, x\}$ và $\{x, x + 2, x\}$ trong các lớp $X, Y, Z$ có hai điểm chung. Với $m$ lẻ, hai thặng dư khác nhau $a$ và $c$ không bao giờ thỏa mãn $a + a \equiv 2c$.
:::

::: check chk:rmvl-opening
1. Hãy cho 4 bộ ba trên 8 điểm thỏa mãn điều kiện sáu điểm.
2. Tập $\{1, 2, 3\}$ có một cấp số cộng modulo 9. Tìm 6 điểm trong hệ của nó chứa 3 bộ ba.
3. Vì sao một hệ tuyến tính trên $n$ điểm có không quá $\frac{n(n-1)}{6}$ bộ ba?
:::
