---
title: Phép quay
source: content/S12-geometry-and-transformations/04-slides-flips-turns/04-mov-turns.md
source_hash: "5fc58dc9"
translator: agent
reviewed_by: ""
---

Một phép quay giữ cố định một điểm của trang giấy bằng một chiếc ghim và xoay trang giấy quanh điểm đó. Trong S7, Chương 4, bạn đã xoay một bản can để kiểm tra [[turn-symmetry|đối xứng quay]]. Một phép quay có một tâm và một góc, và ta cũng phải nói rõ chiều quay. Trong cuốn sách này, một phép quay luôn đi theo chiều ngược với chiều chuyển động của kim đồng hồ. S7, Chương 1 gọi chiều này là chiều [[anticlockwise|ngược chiều kim đồng hồ]].

::: definition def:mov-turn (Phép quay)
Cho $O$ là một điểm và $\theta$ là một góc tính bằng độ. **Phép quay** quanh điểm $O$ một góc $\theta$ là phép biến đổi để $O$ ở nguyên chỗ, và biến mỗi điểm $P$ khác thành điểm $P'$ có hai tính chất sau:

1. $OP' = OP$;
2. góc từ tia $OP$ đến tia $OP'$, đo ngược chiều kim đồng hồ, bằng $\theta$.

Điểm $O$ là **tâm quay**.
:::

Trong @fig:mov-turn-def, phép quay một góc $70^\circ$ biến $P$ thành $P'$. Điểm $P$ di chuyển trên một đường tròn tâm $O$, vì khoảng cách từ nó đến $O$ giữ nguyên. Chữ $\theta$ là chữ cái Hy Lạp theta. Ta dùng nó cho số đo của một góc.

::: figure fig:mov-turn-def {fig=s12-mov-turn-def width=0.5}
Phép quay tâm $O$ góc $70^\circ$. Các đoạn thẳng $OP$ và $OP'$ có cùng độ dài, và góc từ $OP$ đến $OP'$, ngược chiều kim đồng hồ, bằng $70^\circ$.
:::

Ba phép quay có tên riêng. Phép quay một phần tư vòng là phép quay một góc vuông, $90^\circ$. **Phép quay nửa vòng** là phép quay một góc $180^\circ$. Phép quay một góc $360^\circ$ là [[full-turn|một vòng]], và nó đưa mọi điểm trở về chỗ ban đầu. Một phép quay $90^\circ$ theo chiều kim đồng hồ đưa mỗi điểm tới cùng chỗ mà một phép quay $270^\circ$ ngược chiều kim đồng hồ đưa nó tới. Vì vậy ta không cần chiều thứ hai.

## Phép quay nửa vòng quanh gốc tọa độ

::: proposition prop:mov-half-turn (Phép quay nửa vòng quanh gốc tọa độ)
Phép quay nửa vòng quanh gốc tọa độ $O$ là phép biến đổi $(x, y) \mapsto (-x, -y)$.
:::

::: proof
Lấy một điểm $P(x, y)$ khác $O$, và đặt $Q = (-x, -y)$. Để đi từ $O$ đến $P$, bạn đi sang phải $x$ và lên trên $y$. Để đi từ $O$ đến $Q$, bạn đi cùng đường đó theo hướng ngược lại: sang trái $x$ và xuống dưới $y$. Vậy $Q$ nằm trên đường thẳng $PO$, ở phía bên kia của $O$, và $OQ = OP$. Tia $OQ$ chỉ ngược hướng với tia $OP$, nên góc từ $OP$ đến $OQ$ là một góc bẹt, $180^\circ$. Vậy $Q$ có hai tính chất của ảnh của $P$, và $Q = P'$. Gốc tọa độ đi tới $(-0, -0) = (0, 0)$, nên nó không di chuyển.
:::

Chứng minh cho thấy $O$ là trung điểm của mỗi đoạn thẳng $PP'$. @fig:mov-half-turn cho thấy một tam giác và ảnh của nó. Hãy so sánh phép quay nửa vòng với các ảnh đối xứng của S10. Quy tắc $(x, y) \mapsto (-x, -y)$ là phép lật qua trục $x$ rồi phép lật qua trục $y$. Trong S7, Chương 4, bạn đã thấy cùng sự kiện này: hai trục đối xứng vuông góc với nhau cho một phép quay nửa vòng.

::: figure fig:mov-half-turn {fig=s12-mov-half-turn width=0.65}
Phép quay nửa vòng quanh gốc tọa độ biến $A(2, 1)$, $B(5, 1)$, $C(3, 3)$ thành $A'(-2, -1)$, $B'(-5, -1)$, $C'(-3, -3)$. Mỗi đoạn nét đứt từ một điểm đến ảnh của nó có trung điểm là gốc tọa độ.
:::

## Phép quay một phần tư vòng quanh gốc tọa độ

Một phép quay một phần tư vòng thay đổi bốn hướng của lưới. Nó biến “sang phải” thành “lên trên”, “lên trên” thành “sang trái”, “sang trái” thành “xuống dưới” và “xuống dưới” thành “sang phải”. Ta dùng điều này để tìm quy tắc.

::: proposition prop:mov-quarter-turn (Phép quay một phần tư vòng quanh gốc tọa độ)
Phép quay một phần tư vòng quanh gốc tọa độ, ngược chiều kim đồng hồ, là phép biến đổi $(x, y) \mapsto (-y, x)$.
:::

::: proof
Đặt $P = (x, y)$ và $E = (x, 0)$. Để đi từ $O$ đến $P$, bạn đi từ $O$ đến $E$ dọc theo trục $x$, rồi từ $E$ đến $P$ theo một góc vuông. Phép quay biến đường đi này thành một đường đi từ $O$ đến $E'$ và từ $E'$ đến $P'$. Theo sự kiện cơ bản về các phép biến đổi, hai phần có cùng độ dài như trước, và chỗ rẽ $E'$ có một góc vuông.

Trước hết, giả sử $x > 0$ và $y > 0$, như trong @fig:mov-quarter-turn. Phần thứ nhất đi sang phải $x$, nên sau phép quay nó đi lên trên $x$, và $E' = (0, x)$. Tại $E$, đường đi rẽ sang trái của nó và đi lên trên $y$. Một phép quay không lật úp bản can, nên một chỗ rẽ trái vẫn là một chỗ rẽ trái (@prop:mov-sense). Tại $E'$, đường đi cũng rẽ sang trái của nó. Bên trái của “lên trên” là “sang trái”. Vậy $P' = (0 - y, \; x) = (-y, x)$.

Nếu $x$ hoặc $y$ âm, một phần của đường đi đi theo chiều ngược lại, và phép quay đổi hướng của nó theo cùng cách. Chẳng hạn, nếu $x < 0$, phần thứ nhất đi sang trái $-x$, nên sau phép quay nó đi xuống dưới $-x$, lại tới $(0, x)$. Vậy trong mọi trường hợp, $P' = (-y, x)$.
:::

::: figure fig:mov-quarter-turn {fig=s12-mov-quarter-turn width=0.6}
Phép quay một phần tư vòng quanh gốc tọa độ biến $P(4, 2)$ thành $P'(-2, 4)$. Đường đi sang phải 4 và lên trên 2 trở thành đường đi lên trên 4 và sang trái 2. Góc $POP'$ là một góc vuông.
:::

Phép quay một phần tư vòng biến $(1, 0)$ thành $(0, 1)$, một điểm trên tia dương của trục $x$ thành một điểm trên tia dương của trục $y$. Đây là một cách kiểm tra chiều quay rất tốt. Quy tắc $(x, y) \mapsto (y, -x)$ biến $(1, 0)$ thành $(0, -1)$: đó là phép quay một phần tư vòng theo chiều kim đồng hồ, tức là phép quay $270^\circ$ ngược chiều kim đồng hồ.

::: pitfall pit:mov-quarter-sign (Dấu trừ đặt ở tọa độ thứ nhất mới)
Một bạn học sinh quay $(3, 5)$ một phần tư vòng và viết $(5, -3)$. Đó là phép quay theo chiều kim đồng hồ. Hãy kiểm tra với $(1, 0)$: phép quay một phần tư vòng ngược chiều kim đồng hồ phải cho $(0, 1)$. Ảnh đúng là $(-5, 3)$: đổi chỗ hai tọa độ, rồi đổi dấu tọa độ thứ nhất mới.
:::

## Phép quay quanh một điểm khác

Tâm của một phép quay không nhất thiết là gốc tọa độ. Hãy dời tâm về gốc tọa độ bằng một phép trượt, quay ở đó, rồi trượt trở lại.

::: example ex:mov-turn-about-p (Phép quay một phần tư vòng quanh điểm (2, 1))
Quay $A(4, 5)$ một phần tư vòng quanh $P(2, 1)$.

Bước 1. Đi từ $P$ đến $A$: sang phải $4 - 2 = 2$ và lên trên $5 - 1 = 4$. Vậy đường đi từ $P$ đến $A$ là $(2, 4)$.

Bước 2. Quay đường đi một phần tư vòng: $(2, 4) \mapsto (-4, 2)$.

Bước 3. Đi theo $(-4, 2)$ từ $P$: $A' = (2 - 4, \; 1 + 2) = (-2, 3)$.

Tổng quát, phép quay một phần tư vòng quanh $P(p, q)$ biến điểm $(p + u, \; q + v)$ thành điểm $(p - v, \; q + u)$.
:::

## Tìm tâm quay

Bạn thấy một hình và ảnh của nó qua một phép quay, nhưng không thấy tâm. Tâm nằm ở đâu? Tâm $O$ cách đều $A$ và $A'$, vì $OA' = OA$. Các điểm cách đều $A$ và $A'$ là các điểm của đường trung trực của $AA'$, theo @prop:ruc-equidistant. Chương 5 chứng minh sự kiện này (@thm:cng-equidistant).

::: proposition prop:mov-find-centre (Tâm nằm trên các đường trung trực)
Nếu một phép quay biến $A$ thành $A'$ và $B$ thành $B'$, với $A' \ne A$ và $B' \ne B$, thì tâm của nó nằm trên đường trung trực của $AA'$ và trên đường trung trực của $BB'$. Nếu hai đường trung trực cắt nhau, thì tâm là giao điểm của chúng.
:::

::: proof
Tâm $O$ có $OA = OA'$, nên nó nằm trên đường trung trực của $AA'$ theo @prop:ruc-equidistant. Tương tự, nó nằm trên đường trung trực của $BB'$. Hai đường thẳng cắt nhau có đúng một điểm chung, nên $O$ là điểm đó.
:::

@fig:mov-find-centre cho thấy cách làm. Vẽ các đoạn thẳng $AA'$ và $BB'$, vẽ các đường trung trực của chúng bằng thước và compa, rồi đánh dấu điểm mà chúng cắt nhau.

::: figure fig:mov-find-centre {fig=s12-mov-find-centre width=0.7}
Phép quay biến $ABC$ thành $A'B'C'$ có tâm $O$ nằm trên đường trung trực của $AA'$ và trên đường trung trực của $BB'$. Hai đường trung trực nét đứt cắt nhau tại $O$.
:::

::: check chk:mov-turns
1. Quay điểm $(5, -2)$ nửa vòng và một phần tư vòng quanh gốc tọa độ.
2. Một phép quay một phần tư vòng quanh gốc tọa độ biến một điểm thành $(-3, 7)$. Đó là điểm nào?
3. Phép quay nào quanh gốc tọa độ cho cùng kết quả như hai phép quay một phần tư vòng? Hãy kiểm tra bằng các quy tắc.
4. Quay $(6, 1)$ một phần tư vòng quanh $(3, 3)$.
:::
