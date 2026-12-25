---
title: "Đường bậc ba xoắn và các điểm ở vị trí tổng quát"
source: content/G7-algebraic-varieties/02-projective-varieties/07-pvar-twisted-cubic.md
source_hash: "15ce27c4"
translator: agent
reviewed_by: ""
---

## Đường bậc ba xoắn

Đường conic hạng $3$ là ảnh của $[s : t] \mapsto [s^2 : st : t^2]$. Hãy lấy thêm một bậc, và đường thẳng uốn ra khỏi mọi mặt phẳng.

::: definition def:pvar-twisted-cubic (Đường bậc ba xoắn)
Ta gọi là **đường bậc ba xoắn** tập
$$ C = \{ [s^3 : s^2t : st^2 : t^3] : [s : t] \in \mathbb{P}^1 \} \subset \mathbb{P}^3 . $$
Ảnh của $C$ qua một ánh xạ xạ ảnh của $\mathbb{P}^3$ cũng được gọi là một đường bậc ba xoắn.
:::

::: lean def:pvar-twisted-cubic
:::

Một thừa số $\lambda$ ở $s$ và $t$ cho thừa số $\lambda^3$ ở bốn tọa độ, và chúng không cùng bằng $0$. Trong mảnh $x_0 \ne 0$ ta lấy $s = 1$, và $C$ là đường cong afin $(t, t^2, t^3)$ của @ex:pvar-extra-line. Điểm duy nhất còn lại là $[0 : 0 : 0 : 1]$, với $s = 0$ (@fig:pvar-twisted).

::: figure fig:pvar-twisted {fig=g7-pvar-twisted width=0.55}
Các điểm thực của đường bậc ba xoắn trong mảnh $x_0 = 1$, là đường cong $(t, t^2, t^3)$ với $-1 \le t \le 1$, nằm trong một hình hộp. Các đường cong màu xám là các bóng của nó trên hai bức tường và sàn: $x_2 = x_1^2$, $x_3 = x_1^3$ và $x_3^2 = x_2^3$.
:::

Các điểm của $C$ thỏa mãn ba phương trình bậc $2$:
$$ Q_1 = x_0x_2 - x_1^2 , \qquad Q_2 = x_0x_3 - x_1x_2 , \qquad Q_3 = x_1x_3 - x_2^2 . $$ {#eq:pvar-three-quadrics}

::: proposition prop:pvar-twisted-cubic (Các phương trình của đường bậc ba xoắn) {lean="none: Mathlib has no projective closure, and the ideal of the twisted cubic needs a computation with polynomial ideals that Mathlib does not give"}
1. $C = V(Q_1, Q_2, Q_3)$, nên $C$ là một đa tạp xạ ảnh.
2. $C$ là bao đóng xạ ảnh của đường cong afin $\{ (t, t^2, t^3) : t \in k \}$.
3. $I(C) = (Q_1, Q_2, Q_3)$.
:::

::: proof
1. Đặt $x_i = s^{3 - i}t^i$. Cả ba dạng trở thành $0$, nên $C \subseteq V(Q_1, Q_2, Q_3)$. Ngược lại cho $p = [a_0 : a_1 : a_2 : a_3]$ là một không điểm chung. Nếu $a_0 \ne 0$, ta có thể lấy $a_0 = 1$. Khi đó $a_2 = a_1^2$ và $a_3 = a_1a_2 = a_1^3$, nên $p$ là điểm của $C$ với $[s : t] = [1 : a_1]$. Nếu $a_0 = 0$ thì $Q_1$ cho $a_1 = 0$, và $Q_3$ cho $a_2 = 0$. Vậy $p = [0 : 0 : 0 : 1]$, là điểm với $s = 0$.
2. Cho $X$ là đường cong afin. Tập $C$ là đóng theo phần 1 và chứa $X$, nên $\overline{X} \subseteq C$. Tập $C$ có nhiều hơn $X$ một điểm. Cho $F$ là một dạng bậc $d$ triệt tiêu trên $X$. Khi đó $F(s^3, s^2t, st^2, t^3)$ là một dạng theo $s$ và $t$ triệt tiêu tại mọi $[1 : t]$. Đó là vô số không điểm, nên nó là đa thức không (@prop:pvar-line-hypersurface). Vậy $F$ cũng triệt tiêu tại điểm cuối cùng, và $C \subseteq \overline{X}$.
3. Đây là @exr:pvar-cubic-ideal.
:::

::: example ex:pvar-planes-cubic (Mặt phẳng gặp đường bậc ba xoắn tại nhiều nhất ba điểm)
Một mặt phẳng $c_0x_0 + c_1x_1 + c_2x_2 + c_3x_3 = 0$ gặp $C$ tại nơi $c_0s^3 + c_1s^2t + c_2st^2 + c_3t^3 = 0$. Đây là một dạng khác không bậc $3$ theo hai biến, nên theo @prop:pvar-line-hypersurface nó có ít nhất một và nhiều nhất ba không điểm. Mặt phẳng $x_3 = x_1$ cho $t^3 - s^2t = t(t - s)(t + s)$, nên nó gặp $C$ tại các điểm với $t/s = 0$, $1$ và $-1$.
:::

Một đường thẳng trong $\mathbb{P}^3$ được cắt ra bởi hai phương trình. Nhưng không có hai mặt nào trong ba mặt bậc hai của ta là đủ, và @fig:pvar-two-quadrics cho thấy mặt thứ nhất và mặt thứ ba có gì chung.

::: proposition prop:pvar-two-quadrics (Hai trong ba mặt bậc hai) {lean="none: the zero sets of two of the three quadrics are a computation with points of P^3 that Mathlib does not give as a short proof"}
$$ V(Q_1, Q_2) = C \cup \{ x_0 = x_1 = 0 \} , \quad V(Q_1, Q_3) = C \cup \{ x_1 = x_2 = 0 \} , \quad V(Q_2, Q_3) = C \cup \{ x_2 = x_3 = 0 \} . $$
Không đường thẳng nào trong ba đường thẳng này nằm trong $C$.
:::

::: proof
Theo phần 1 của @prop:pvar-twisted-cubic, $C$ nằm trong mỗi tập của ba tập này, và mỗi đường thẳng cũng vậy, như ta thấy từ các phương trình. Một đường thẳng nằm trong $C$ thì nằm trong một mặt phẳng, trái với @ex:pvar-planes-cubic. Bây giờ lấy một không điểm chung $a$ của hai dạng.

- Cho $Q_1(a) = Q_2(a) = 0$. Nếu $a_0 \ne 0$ thì $a \in C$ như trong chứng minh của @prop:pvar-twisted-cubic, vì ở đó ta chỉ dùng hai dạng này. Nếu $a_0 = 0$ thì $a_1^2 = 0$, và $a$ nằm trên đường thẳng.
- Cho $Q_1(a) = Q_3(a) = 0$. Khi đó $a_1^2a_2^2 = a_0a_2 \cdot a_1a_3$, nên $a_1a_2(a_1a_2 - a_0a_3) = 0$. Nếu $a_1a_2 \ne 0$ thì $Q_2(a) = 0$ và $a \in C$. Nếu $a_1 = 0$ thì $Q_3$ cho $a_2 = 0$. Nếu $a_2 = 0$ thì $Q_1$ cho $a_1 = 0$. Trong cả hai trường hợp $a$ nằm trên đường thẳng.
- Trường hợp $Q_2(a) = Q_3(a) = 0$ là trường hợp thứ nhất sau phép đổi tọa độ $x_i \mapsto x_{3 - i}$, vốn đổi chỗ $Q_1$ và $Q_3$ và giữ nguyên $Q_2$ và $C$.
:::

::: figure fig:pvar-two-quadrics {fig=g7-pvar-two-quadrics width=0.55}
Các mặt bậc hai $x_2 = x_1^2$ và $x_1x_3 = x_2^2$ trong mảnh $x_0 = 1$. Chúng gặp nhau theo đường bậc ba xoắn, được vẽ đậm, và theo đường thẳng đứng $x_1 = x_2 = 0$. Mặt thứ nhất là một mặt trụ trên một parabol, và mặt thứ hai là một mặt nón có đỉnh tại gốc tọa độ.
:::

Hai đa thức $f, g \in I(C)$ không bao giờ sinh ra $I(C)$. Iđêan này là thuần nhất. Nó không chứa hằng số khác không nào, và theo @ex:pvar-planes-cubic không chứa dạng khác không nào có bậc $1$, nên mọi phần của $f$ và $g$ có bậc ít nhất $2$. Phần bậc $2$ của $af + bg$ là $a(0)f_2 + b(0)g_2$. Các dạng này sinh ra một không gian có số chiều nhiều nhất $2$, còn $Q_1, Q_2, Q_3$ là độc lập.

## Các điểm ở vị trí tổng quát tuyến tính

::: definition def:pvar-general-position (Vị trí tổng quát tuyến tính)
Cho $n \ge 1$. Một tập hữu hạn gồm $m \ge n + 1$ điểm của $\mathbb{P}^n$ gồm **các điểm ở vị trí tổng quát tuyến tính** nếu không có $n + 1$ điểm nào trong số chúng nằm trong một siêu phẳng. Nói cách khác, $n + 1$ vectơ tọa độ bất kỳ trong số các vectơ tọa độ của chúng là một cơ sở của $k^{n + 1}$.
:::

::: lean def:pvar-general-position
:::

Trên $\mathbb{P}^1$ điều này nói rằng các điểm là khác nhau. Trong $\mathbb{P}^2$ nó nói rằng không có ba điểm nào trong số chúng nằm trên một đường thẳng. Theo @ex:pvar-planes-cubic một tập bất kỳ gồm ít nhất bốn điểm của đường bậc ba xoắn là ở vị trí tổng quát tuyến tính trong $\mathbb{P}^3$.

::: proposition prop:pvar-frames (Di chuyển các điểm) {lean="none: Mathlib has no projective maps of P^n, so the unique map that moves n + 2 points in general position has no statement there"}
Cho $n \ge 1$, và cho $p_0, \dots, p_{n + 1}$ và $q_0, \dots, q_{n + 1}$ là hai danh sách gồm $n + 2$ điểm của $\mathbb{P}^n$ ở vị trí tổng quát tuyến tính. Có đúng một ánh xạ xạ ảnh $T$ với $T(p_i) = q_i$ với mọi $i$.
:::

::: proof
@exr:pvar-frames chứng minh rằng có nhiều nhất một ánh xạ như vậy. Ta xây dựng một ánh xạ. Cho $e_0, \dots, e_n$ là cơ sở chính tắc và $u = e_0 + \dots + e_n$. Chỉ cần tìm một ánh xạ xạ ảnh đưa $[e_0], \dots, [e_n], [u]$ đến $p_0, \dots, p_{n + 1}$. Sau đó ta làm như vậy với các $q_i$, và hợp ánh xạ thứ hai với nghịch đảo của ánh xạ thứ nhất.

Chọn các vectơ $a_i$ với $p_i = [a_i]$. Các vectơ $a_0, \dots, a_n$ là một cơ sở, nên $a_{n + 1} = c_0a_0 + \dots + c_na_n$ với $c_i \in k$. Nếu một $c_i$ nào đó bằng $0$ thì $a_{n + 1}$ và $n$ vectơ $a_j$ với $j \le n$ và $j \ne i$ là phụ thuộc, trái với giả thiết. Vậy mọi $c_i \ne 0$. Ma trận $A$ với các cột $c_0a_0, \dots, c_na_n$ là khả nghịch, và $Ae_i = c_ia_i$, $Au = a_{n + 1}$. Vậy $[e_i] \mapsto p_i$ và $[u] \mapsto p_{n + 1}$.
:::

Trên $\mathbb{P}^1$ mệnh đề này nói rằng ba điểm khác nhau bất kỳ có thể được chuyển đến ba điểm khác nhau bất kỳ khác.

## Đường conic đi qua năm điểm

Một dạng bậc $2$ theo $x, y, z$ có sáu hệ số, và một điều kiện $Q(p) = 0$ là một phương trình tuyến tính cho chúng. Vậy năm điểm hẳn sẽ xác định một đường conic. Đúng thế, với một ngoại lệ.

::: proposition prop:pvar-five-points (Đường conic đi qua năm điểm) {lean="none: Mathlib has no count of the conditions that five points put on a conic, which needs the linear algebra of the space of quadratic forms in three variables"}
Cho $p_1, \dots, p_5$ là năm điểm khác nhau của $\mathbb{P}^2$, không có bốn điểm nào trong số chúng nằm trên một đường thẳng. Khi đó có đúng một đường conic đi qua năm điểm: sai khác một thừa số hằng, có đúng một dạng khác không $Q$ bậc $2$ với $Q(p_i) = 0$ với mọi $i$. Nếu không có ba điểm nào trong số các điểm nằm trên một đường thẳng thì $Q$ là bất khả quy.
:::

::: proof
Các dạng bậc $2$ là một không gian có số chiều $6$ theo @eq:pvar-dim-forms. Năm phương trình tuyến tính để lại một không gian có số chiều ít nhất $1$, nên có một dạng $Q \ne 0$.

*Ba điểm nằm trên một đường thẳng.* Cho $p_1, p_2, p_3$ nằm trên đường thẳng $\ell = 0$, và cho $Q$ là một dạng khác không bất kỳ bậc $2$ triệt tiêu tại năm điểm. Trên đường thẳng này $Q$ có ít nhất ba không điểm, nhiều hơn bậc của nó, nên nó triệt tiêu trên cả đường thẳng. Trong các tọa độ với $\ell = x$, một dạng triệt tiêu khi $x = 0$ thì chia hết cho $x$. Vậy $Q = \ell m$ với một dạng tuyến tính $m$. Các điểm $p_4$ và $p_5$ không nằm trên $\ell = 0$, vì không có bốn điểm nào nằm trên một đường thẳng. Do đó $m$ triệt tiêu tại $p_4$ và $p_5$, và nó là phương trình của đường thẳng đi qua chúng, sai khác một thừa số. Vậy $Q$ là duy nhất sai khác một thừa số.

*Không có ba điểm nào nằm trên một đường thẳng.* Giả sử $Q$ và $Q'$ triệt tiêu tại năm điểm và không tỉ lệ với nhau. Cho $\ell = 0$ là đường thẳng đi qua $p_1$ và $p_2$, và chọn một điểm thứ ba $p$ trên đó. Điều kiện $aQ(p) + bQ'(p) = 0$ là một phương trình tuyến tính cho $(a, b)$, trong đó ta tính với một vectơ tọa độ cố định của $p$. Nó có một nghiệm $(a, b) \ne (0, 0)$. Dạng $R = aQ + bQ'$ khác $0$, và nó có ba không điểm $p_1, p_2, p$ trên đường thẳng. Như trên, $R = \ell m$. Các điểm $p_3, p_4, p_5$ không nằm trên $\ell = 0$, nên chúng nằm trên đường thẳng $m = 0$. Nhưng không có ba điểm nào trong số các điểm nằm trên một đường thẳng, là một mâu thuẫn.

Nếu $Q$ là một tích của hai dạng tuyến tính thì năm điểm nằm trên hai đường thẳng, và ba điểm trong số chúng nằm trên một trong hai đường. Vậy nếu không có ba điểm nào nằm trên một đường thẳng thì $Q$ là bất khả quy.
:::

Giả thiết này không thể bỏ bớt. Nếu $p_1, \dots, p_4$ nằm trên đường thẳng $\ell = 0$ thì mọi đường conic $\ell m = 0$ với $m(p_5) = 0$ đi qua năm điểm, và có vô số đường thẳng $m$ như vậy.

::: example ex:pvar-five-points (Một đường conic đi qua năm điểm)
Lấy $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$, $[1 : 1 : 1]$ và $[1 : 2 : 3]$. Ba điểm đầu tiên nói rằng $x^2$, $y^2$ và $z^2$ có hệ số $0$. Vậy $Q = axy + byz + cxz$, và hai điểm kia cho
$$ a + b + c = 0 , \qquad 2a + 6b + 3c = 0 . $$
Thay $c = -a - b$ vào phương trình thứ hai: $-a + 3b = 0$. Với $b = 1$ ta được $a = 3$ và $c = -4$, nên
$$ Q = 3xy + yz - 4xz . $$ {#eq:pvar-five}
Trong mảnh $z = 1$ đường conic là $y = 4x/(3x + 1)$, một hypebol đi qua $(0, 0)$, $(1, 1)$ và $(\tfrac13, \tfrac23)$. Hai điểm ở vô cực của nó là hai điểm đầu tiên của danh sách (@fig:pvar-five).
:::

::: figure fig:pvar-five {fig=g7-pvar-five width=0.95}
Đường conic $3xy + yz - 4xz = 0$ đi qua năm điểm. (a) Mảnh $z = 1$: ba trong số các điểm được nhìn thấy, và hai điểm kia ở vô cực theo phương của các trục. (b) Điểm $[x : y : z]$ được vẽ tại khối tâm của các khối lượng $x, y, z$ đặt tại các đỉnh $A, B, C$ của một tam giác, và cả năm điểm được nhìn thấy.
:::

Ở (b) khối tâm không đổi khi ta nhân cả ba khối lượng với một số, nên nó chỉ phụ thuộc vào điểm $[x : y : z]$. Một khối lượng có thể âm, và khi đó điểm nằm ngoài tam giác. Đường thẳng ở vô cực của hình này là $x + y + z = 0$.

::: check chk:pvar-twisted-cubic
1. Mặt phẳng $x_0 = x_3$ gặp đường bậc ba xoắn trên $\mathbb{C}$ tại những điểm nào?
2. Các điểm $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[1 : 1 : 0]$ và $[0 : 0 : 1]$ có ở vị trí tổng quát tuyến tính trong $\mathbb{P}^2$ không?
3. Tìm đường conic đi qua $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[1 : 1 : 0]$, $[0 : 0 : 1]$ và $[1 : 1 : 1]$.
:::
