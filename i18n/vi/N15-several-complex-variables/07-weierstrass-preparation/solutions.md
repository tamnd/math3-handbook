---
title: "Lời giải"
source: content/N15-several-complex-variables/07-weierstrass-preparation/solutions.md
source_hash: "c59d66c4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wprp-opening
Ba số hạng của $-a_1$ là $0.0666667 - 0.0002963 - 0.0000009 = 0.0663694$, đã làm tròn, và hai số hạng của $a_2$ là $0.2 - 0.0011111 = 0.1988889$. Các số $0.0664$ và $0.1989$ khớp với chúng. Với $z = 0$, cả hai không điểm đều là $0$, nên tổng và tích bằng $0$.
:::

::: answer chk:wprp-germs
1. Mầm $z$ bằng $0$ khi $z = 0$, nên không chính quy theo $w$. Các mầm còn lại chính quy, với các cấp 3, 1 và $0$: khi $z = 0$, chúng là $w^3$, $w$ và $1$.
2. Ta có $f(L_b(z, w)) = (z + bw)^2 - w^2$, và khi $z = 0$, biểu thức này là $(b^2 - 1)w^2$. Vậy mọi $b$ trừ $1$ và $-1$ đều dùng được. Với $b = \pm 1$, mầm là $z^2 \pm 2zw$, và mầm này không chính quy theo $w$.
:::

::: answer chk:wprp-preparation
1. Mầm $w^3$ tự nó đã là một đa thức Weierstrass. Trong mầm thứ hai, $1 + z + w$ là một phần tử khả nghịch, nên đa thức là $w^2 - z$.
2. Với $0 < |w| \le 1$, ta có $|e^w - 1 - w| \ge |w|^2 \left( \frac12 - \sum_{m \ge 3} \frac{1}{m!} \right) = (3 - e)|w|^2 > 0$. Đây là điều kiện 1. Với $|w| = 1$ và $|z| \le 0.28$, cận là $3 - e > 0.28 \ge |z|$, nên tổng khác $0$. Đây là điều kiện 2.
:::

::: answer chk:wprp-division
1. Ta có $w^2 = (w + z)(w - z) + z^2$, nên phần dư là $z^2$. Với $g$ bất kỳ, phần dư là một hàm $r(z)$. Đặt $w = z$ trong $g = q \cdot (w - z) + r$. Ta được $r(z) = g(z, z)$.
2. Ta có $q = 0$ và $r = z$. Hàm $z$ đã là một đa thức theo $w$ có bậc nhỏ hơn 2, và phép chia là duy nhất.
:::

::: answer chk:wprp-noetherian
1. Mầm $w^2 - z^5$ bất khả quy: một sự phân tích sẽ cho ta $a \in \mathcal{O}_1$ với $a^2 = z^5$, nhưng cấp của một bình phương là số chẵn. Mầm $w^2 - z^4 = (w - z^2)(w + z^2)$ không bất khả quy.
2. Mỗi mầm khác $0$ trong $\mathcal{O}_1$ là $z^k$ nhân với một phần tử khả nghịch. Vậy $z$ là phần tử bất khả quy duy nhất, sai khác các phần tử khả nghịch.
:::

::: answer chk:wprp-closure
1. Phần dư của $z$ là $(r_0, r_1) = (z, 0)$, và $z^2$ không chia hết $z$. Bội $z^2$ thuộc $I$: bội này là $w \cdot zw - z(w^2 - z)$.
2. Câu trả lời là “không”. Giới hạn là $w^2 - z$, và mầm này không khả nghịch. Các phần tử khả nghịch không tạo thành một môđun. Iđêan sinh bởi các phần tử khả nghịch là toàn bộ $\mathcal{O}_2$, và giới hạn thuộc iđêan này, đúng như định lý nói.
:::

::: answer chk:wprp-puiseux
1. Các không điểm là $i^jz^{1/2}$ với $j = 0, 1, 2, 3$. Một vòng nhân $z^{1/2}$ với $-1$. Vậy một vòng đổi chỗ các không điểm với $j = 0, 2$ cho nhau, và các không điểm với $j = 1, 3$ cho nhau. Hoán vị này có hai chu trình, và đa thức không bất khả quy: $w^4 - z^2 = (w^2 - z)(w^2 + z)$.
2. Cạnh này đi từ $(0, 3)$ tới $(2, 0)$. Cạnh có hệ số góc $-\frac32$ và độ dài 2. Cả hai không điểm có cấp $\frac32$, và các hệ số đầu tiên là nghiệm của $X^2 - 1 = 0$. Chuỗi là $z^{3/2}$, tức là $h(t) = t^3$ và $d = 2$.
:::

::: answer chk:wprp-finite
1. Chiều bằng 1, theo @thm:wprp-noether, vì vành này là một mở rộng hữu hạn của $\mathbb{C}\{z\} = \mathcal{O}_1$. Cơ sở là $1, w, w^2$.
2. Theo @ex:wprp-ideal, $F$ thuộc $I$ khi và chỉ khi ba điều kiện tuyến tính trên các hệ số Taylor của nó đúng. Vậy $\mathcal{O}_2/I$ có số chiều 3 trên $\mathbb{C}$, và $d = 0$. Các điều kiện cho thấy $z$, $w$ và $w^2$ không thuộc $I$. Nhưng $z^2 \in I$, và $w^3 = wW + zw \in I$. Vậy $I$ chứa $z^j$ với $j \ge 2$ và $w^j$ với $j \ge 3$.
:::

## Bài tập

::: solution exr:wprp-orders
Ta đặt $z = 0$ và tìm lũy thừa đầu tiên của $w$.

1. Hàm $\sin w$ có một không điểm cấp 1. Mầm có cấp 1.
2. Ta được $w^2$, nên cấp theo $w$ là 2, và cấp của mầm là 2.
3. Mầm $z e^w$ bằng $0$ khi $z = 0$. Mầm này không chính quy theo $w$. Cấp của mầm là 1.
4. Ta có $\cos w - 1 = -\frac{w^2}{2} + \cdots$, nên cấp theo $w$ là 2. Phần đầu là $z^2 - \frac{w^2}{2}$, nên cấp của mầm là 2.
5. Ta có $w - \sin w = \frac{w^3}{6} - \cdots$, nên cấp theo $w$ là 3. Phần đầu là $zw$, nên cấp của mầm là 2.
:::

::: solution exr:wprp-units
Các giá trị tại $0$ là $1$, $0$, $1$ và $2$. Vậy mọi mầm trừ $e^z - 1$ đều khả nghịch. Nói chung, $f$ khả nghịch khi và chỉ khi $f(0) \ne 0$, theo @prop:wprp-ring. Hàm một biến $f(0, z_n)$ có giá trị $f(0)$ tại $z_n = 0$. Nếu $f(0) \ne 0$, thì $1/f(0, z_n)$ chỉnh hình ở gần $0$. Nếu $f(0) = 0$, thì $f(0, z_n)$ bằng $0$ tại điểm $z_n = 0$, và không có hàm chỉnh hình nào là nghịch đảo của nó tại đó.
:::

::: solution exr:wprp-sine
Theo $w$, mầm chính quy cấp 1. Không điểm của nó trên $z$ là $w = \arcsin z$, hàm ngược của hàm sin ở gần $0$. Vậy đa thức là
$$ W = w - \arcsin z = w - z - \frac{z^3}{6} - \frac{3z^5}{40} - \cdots . $$
Theo $z$, mầm cũng chính quy cấp 1, và $\sin w - z = (-1) \cdot (z - \sin w)$. Đa thức là $z - \sin w$, và phần tử khả nghịch là $-1$.
:::

::: solution exr:wprp-fourth
Ta có $w^4 = (w^2 + z)(w^2 - z) + z^2$. Vậy $q = w^2 + z$ và $r = z^2$.

Đặt $f = w^2 + zw - z$. Đây là một đa thức Weierstrass, và ta có thể dùng phép chia đa thức. Từ $w^2 = f + z - zw$, ta được
$$ w^4 = w^2f + zw^2 - zw^3 , \qquad w^3 = wf + zw - zw^2 . $$
Vậy $w^4 = (w^2 - zw)f + (z + z^2)w^2 - z^2w$, và lại dùng $w^2 = f + z - zw$, ta được
$$ w^4 = (w^2 - zw + z + z^2)f + (z^2 + z^3) - (2z^2 + z^3)w . $$
Phần dư là $r = z^2 + z^3 - (2z^2 + z^3)w$.
:::

::: solution exr:wprp-cubic-discriminant
Các hệ số là $a_1 = 0$, $a_2 = a$ và $a_3 = b$. Các hằng đẳng thức Newton cho $s_1 = 0$, $s_2 = -2a$ và $s_3 = -3b$. Từ $w_i^4 = -aw_i^2 - bw_i$, ta được $s_4 = -as_2 - bs_1 = 2a^2$. Với $s_0 = 3$, định thức là
$$ \begin{vmatrix} 3 & 0 & -2a \\ 0 & -2a & -3b \\ -2a & -3b & 2a^2 \end{vmatrix} = 3(-4a^3 - 9b^2) + 8a^3 = -4a^3 - 27b^2 . $$
Nếu mầm này trong $\mathcal{O}_1$ khác $0$, thì nó không có không điểm với $z \ne 0$ nhỏ, và tại đó ba không điểm của đa thức khác nhau. Ngoại lệ là $4a^3 = -27b^2$. Nếu $a = b = 0$, ta lấy $c = 0$. Nếu không, thì $3 \operatorname{ord} a = 2 \operatorname{ord} b$, nên $\operatorname{ord} a$ là số chẵn. Do đó $a = -3c^2$ với $c \in \mathcal{O}_1$, và $b^2 = 4c^6$. Ta chọn dấu của $c$ sao cho $b = 2c^3$. Vậy các ngoại lệ là các đa thức $(w - c)^2(w + 2c)$ với $c \in \mathcal{O}_1$ và $c(0) = 0$.
:::

::: solution exr:wprp-principal
Cho $I \ne 0$, và gọi $m$ là cấp nhỏ nhất của các phần tử của $I$. Một phần tử $f$ có cấp $m$ là $z^mu$ với một phần tử khả nghịch $u$, nên $z^m \in I$. Mỗi phần tử khác có cấp ít nhất là $m$, nên là một bội của $z^m$. Do đó $I = (z^m)$.

Nếu $f_1, \dots, f_s$ sinh ra $I$, thì mỗi tổ hợp có cấp không nhỏ hơn cấp nhỏ nhất của các $f_i$. Vậy $m = \min_i \operatorname{ord} f_i$. Giao của $(z^a)$ và $(z^b)$ gồm các mầm có cấp ít nhất là $a$ và ít nhất là $b$. Giao này sinh bởi $z^{\max(a, b)}$.
:::

::: solution exr:wprp-irreducible
1. Ta có $w^2 - z^2(1 + z^2) = (w - z\sqrt{1 + z^2})(w + z\sqrt{1 + z^2})$. Cả hai nhân tử có cấp 1, nên chúng bất khả quy.
2. Đa giác Newton có một cạnh, từ $(0, 4)$ tới $(3, 0)$. Vậy ba không điểm có cấp $\frac43$. Theo @lem:wprp-factors, một sự phân tích sẽ có một đa thức Weierstrass bậc 1 hoặc 2 làm nhân tử. Sai khác dấu, số hạng tự do của nhân tử này là tích của một hoặc hai không điểm. Số hạng này có cấp $\frac43$ hoặc $\frac83$. Nhưng cấp của một mầm trong $\mathcal{O}_1$ là một số nguyên. Vậy $w^3 - z^4$ bất khả quy.
3. Mầm này là $(w - z)^2 - z^3$. Trong các tọa độ $(z, v)$ với $v = w - z$, nó là $v^2 - z^3$. Mầm này bất khả quy, vì $z^3$ không phải là một bình phương trong $\mathcal{O}_1$. Một phép đổi tọa độ là một tự đẳng cấu của $\mathcal{O}_2$, nên mầm đã cho bất khả quy.
:::

::: solution exr:wprp-entire
1. Gọi $I$ là tập các hàm nguyên $f$ có $f(m) = 0$ với mọi số nguyên $m$ trừ hữu hạn số. Tổng của hai hàm như vậy và mỗi bội của một hàm như vậy cũng thuộc loại này, nên $I$ là một iđêan. Giả sử $f_1, \dots, f_s$ sinh ra $I$. Khi đó có một số nguyên $N$ mà tại đó mọi $f_i$ bằng $0$, và do đó mọi phần tử của $I$ bằng $0$ tại $N$. Nhưng $\sin(\pi z)/(z - N)$ là hàm nguyên, thuộc $I$, và giá trị của nó tại $N$ là $\pi \cos \pi N \ne 0$. Ta gặp mâu thuẫn.
2. Các phần tử khả nghịch là các hàm nguyên không có không điểm. Cho $f$ bất khả quy. Hàm $f$ không khả nghịch, nên có một không điểm $a$, và $f = (z - a)g$ với một hàm nguyên $g$. Vì $z - a$ không khả nghịch, $g$ khả nghịch. Vậy $f$ có đúng một không điểm, và một tích của hữu hạn phần tử bất khả quy có hữu hạn không điểm. Nhưng $\sin \pi z$ có vô hạn không điểm. Trong một miền phân tích duy nhất, mỗi phần tử khác $0$ và không khả nghịch là một tích của hữu hạn phần tử bất khả quy. Vậy $\mathcal{O}(\mathbb{C})$ không phải là miền phân tích duy nhất.
:::

::: solution exr:wprp-no-isolated
Với $f = 0$, cả hai khẳng định đúng, vì $\mathcal{O}_n$ chứa mọi lũy thừa của $z_1$. Cho $f \ne 0$. Theo @lem:wprp-regular, ta có thể giả sử $f$ chính quy theo $z_n$. Cấp $k$ của nó ít nhất là 1, vì $f(0) = 0$. Theo @lem:wprp-good, mỗi lân cận của $0$ chứa một đa đĩa tốt $P' \times D$, và với mỗi $z' \in P'$ có một không điểm $(z', z_n)$ với $z_n \in D$. Vì $n - 1 \ge 1$, đa đĩa $P'$ có vô hạn điểm. Vậy có vô hạn không điểm.

Theo @prop:wprp-free, $\mathcal{O}_n/(f)$ là một môđun tự do trên $\mathcal{O}_{n - 1}$ có hạng $k \ge 1$. Vành $\mathcal{O}_{n - 1}$ chứa các lũy thừa của $z_1$, nên số chiều của nó trên $\mathbb{C}$ là vô hạn.

Các mầm $z$ và $w$ trong $\mathcal{O}_2$ có $0$ là không điểm chung duy nhất.
:::

::: solution exr:wprp-hensel-root
1. Ta áp dụng @lem:wprp-hensel với $\lambda_1 = \lambda$ và $k_1 = 1$. Bổ đề cho $F = (w - a)G$ với $a \in \mathcal{O}_{n - 1}$, $a(0) = \lambda$ và $G(0, \lambda) \ne 0$. Vậy $a$ là một không điểm. Giả sử $b$ cũng là một không điểm và $b(0) = \lambda$. Khi đó $(b - a) \, G(z', b(z')) = 0$, và $G(z', b(z'))$ có giá trị $G(0, \lambda) \ne 0$ tại $0$. Vậy mầm này khả nghịch, và $b = a$.
2. Cho $u$ là một phần tử khả nghịch, và đặt $F = w^m - u$. Đa thức $F(0, w) = w^m - u(0)$ có $m$ không điểm đơn khác nhau, vì $u(0) \ne 0$. Theo phần 1, mỗi không điểm này ứng với đúng một không điểm $a \in \mathcal{O}_{n - 1}$ của $F$. Giá trị tại $0$ của mỗi không điểm của $F$ là một trong $m$ số này. Vậy có đúng $m$ căn.
3. Ở đây $F = w^3 - w + z$ và $F(0, w) = w(w - 1)(w + 1)$, nên $\lambda = 1$ là không điểm đơn. Đặt $a = 1 + \alpha z + \beta z^2 + \cdots$. Khi đó
$$ a^3 = 1 + 3\alpha z + (3\beta + 3\alpha^2)z^2 + \cdots . $$
Hệ số của $z$ trong $a^3 - a + z$ là $2\alpha + 1$, nên $\alpha = -\frac12$. Hệ số của $z^2$ là $2\beta + 3\alpha^2$, nên $\beta = -\frac38$. Do đó $a = 1 - \frac{z}{2} - \frac{3z^2}{8} + \cdots$.
:::

::: solution exr:wprp-implicit
Ta dùng quy nạp theo $m$.

*Một phương trình.* Cho $m = 1$. Khi đó $\partial f/\partial y \ne 0$ tại $0$, nên $f(0, y)$ có một không điểm cấp 1. Mầm $f$ chính quy cấp 1 theo $y$. Theo @thm:wprp-preparation, $f = u \cdot (y - h(x))$ ở gần $0$ với $u$ không có không điểm. Vậy ở gần $0$, tập $f = 0$ là đồ thị của $h$.

*Từ $m - 1$ sang $m$.* Cột cuối của ma trận $(\partial f_i/\partial y_j)(0)$ khác $0$. Ta đánh số các phương trình sao cho $\partial f_m/\partial y_m \ne 0$ tại $0$. Đặt $y' = (y_1, \dots, y_{m - 1})$. Theo trường hợp thứ nhất, ở gần $0$, $f_m = 0$ có nghĩa là $y_m = \eta(x, y')$. Đặt $g_i(x, y') = f_i(x, y', \eta(x, y'))$ với $i < m$. Từ $f_m(x, y', \eta(x, y')) = 0$, ta được $\partial \eta/\partial y_j = -(\partial f_m/\partial y_j)/(\partial f_m/\partial y_m)$, nên
$$ \frac{\partial g_i}{\partial y_j} = \frac{\partial f_i}{\partial y_j} - \frac{\partial f_i}{\partial y_m} \cdot \frac{\partial f_m/\partial y_j}{\partial f_m/\partial y_m} \quad \text{tại } 0 . $$
Đây là ma trận mà ta nhận được nếu lấy các cột khác của $(\partial f_i/\partial y_j)$ trừ đi các bội của cột cuối, sao cho hàng cuối trở thành $(0, \dots, 0, \partial f_m/\partial y_m)$. Vậy định thức của $(\partial f_i/\partial y_j)(0)$ là $\partial f_m/\partial y_m$ nhân với định thức của $(\partial g_i/\partial y_j)(0)$, và định thức thứ hai khác $0$. Theo giả thiết quy nạp, ở gần $0$, tập $g_1 = \dots = g_{m - 1} = 0$ là một đồ thị $y' = h'(x)$. Vậy tập nghiệm của tất cả các phương trình là đồ thị của $h = (h', \eta(x, h'(x)))$.
:::

::: solution exr:wprp-monomials
Nếu một trong hai đơn thức là $1$, thì $I = \mathcal{O}_2$ và số chiều bằng $0$. Giả sử cả hai khác $1$.

Nếu $\mathcal{O}_2/I$ có số chiều hữu hạn, thì các lớp của $1, z, z^2, \dots$ phụ thuộc tuyến tính. Vậy có một đa thức khác không $p(z) = z^m \cdot (\text{phần tử khả nghịch})$ thuộc $I$, và $z^m \in I$. Đặt $w = 0$: một trong các phần tử sinh khác $0$ tại đó, nên nó là một lũy thừa $z^a$ với $a \ge 1$. Tương tự, phần tử sinh kia là $w^e$ với $e \ge 1$. Theo chiều ngược lại, cho $I = (z^a, w^e)$. Trước hết ta chia cho $w^e$, rồi chia các hệ số cho $z^a$. Vậy theo môđun $I$, mỗi mầm là một tổ hợp của các đơn thức $z^iw^j$ với $i < a$ và $j < e$. Một tổ hợp của các đơn thức này chỉ thuộc $I$ nếu nó bằng $0$, vì mỗi số hạng của một phần tử của $I$ là một bội của $z^a$ hoặc của $w^e$. Vậy số chiều là $ae$.

Trong $\mathcal{O}_n$, cùng lập luận đó cho thấy rằng các phần tử sinh gồm một lũy thừa của mỗi biến, hoặc gồm $1$. Vậy một iđêan thực sự có đối chiều hữu hạn cần ít nhất $n$ đơn thức, và $(z_1, \dots, z_n)$ có $n$ đơn thức. Bản thân iđêan $\mathcal{O}_n$ chỉ cần đơn thức $1$.
:::

::: solution exr:wprp-quartic
*Số hạng đầu tiên.* Các điểm của đa giác Newton là $(4, 0)$, $(2, 3)$, $(1, 5)$ và $(0, 6)$. Cạnh từ $(0, 6)$ tới $(4, 0)$ có hệ số góc $-\frac32$. Điểm $(2, 3)$ nằm trên cạnh này, và $(1, 5)$ nằm phía trên nó, vì cạnh có độ cao $4.5$ tại $1$. Vậy mọi không điểm có cấp $\frac32$, và các hệ số đầu tiên là nghiệm của $X^4 - 2X^2 + 1 = (X^2 - 1)^2 = 0$. Các không điểm bắt đầu bằng $\pm z^{3/2}$, mỗi dấu hai lần.

*Số hạng tiếp theo.* Ta viết
$$ W = (w^2 - z^3)^2 - 4z^5w - z^7 . $$
Đặt $z = t^4$ và $w = t^6 + v$, trong đó $v$ có cấp lớn hơn 6 theo $t$. Khi đó $w^2 - z^3 = 2t^6v + v^2$, và phương trình là $(2t^6v + v^2)^2 = 4t^{20}(t^6 + v) + t^{28}$. Các số hạng có cấp nhỏ nhất là $4t^{12}v^2$ và $4t^{26}$, nên $v = \pm t^7 + \cdots$. Ta thử $v = t^7$. Vế trái là $(2t^{13} + t^{14})^2 = 4t^{26} + 4t^{27} + t^{28}$. Vế phải là $4t^{26} + 4t^{27} + t^{28}$. Vậy $h(t) = t^6 + t^7$ là một nghiệm chính xác.

*Mọi không điểm.* Cùng với $h(t)$, hàm $h(\zeta t)$ cũng là một không điểm của $W(t^4, \cdot)$ với $\zeta^4 = 1$, vì $(\zeta t)^4 = t^4$. Nếu $h(\zeta t) = h(t)$ với mọi $t$, thì $\zeta^6 = \zeta^7 = 1$ và $\zeta = 1$. Vậy bốn không điểm $h(\zeta t)$ khác nhau, và chúng là tất cả các không điểm.

*Tính bất khả quy.* Theo @lem:wprp-factors, một sự phân tích trong $\mathcal{O}_2$ sẽ cho một đa thức Weierstrass $V \in \mathcal{O}_1[w]$ là một nhân tử của $W$, có bậc từ 1 đến 3. Tập các không điểm của $V(t^4, \cdot)$ không đổi nếu ta thay $t$ bằng $it$. Phép thay này chuyển $h(\zeta t)$ thành $h(i\zeta t)$, nên nó hoán vị bốn không điểm theo một chu trình. Các tập duy nhất mà phép thay này không làm thay đổi là tập rỗng và tập gồm cả bốn không điểm. Vậy không có $V$ nào như vậy.
:::

::: solution exr:wprp-circle
Chương trình lấy các tổng lũy thừa $s_m$ từ @eq:wprp-power-sums, trong đó tích phân được thay bằng giá trị trung bình trên $N$ bước bằng nhau trên đường tròn. Sau đó chương trình dùng @eq:wprp-newton-formulas.

```go file=examples/N15/weierstrass/circle.go region=circle
// Circle returns the coefficients a[1], ..., a[k] at one point z' of the
// Weierstrass polynomial of f, from N points on the circle |w| = r. Here f
// and df are the function w -> f(z', w) and its derivative.
func Circle(f, df func(complex128) complex128, k, N int, r float64) []complex128 {
    s := make([]complex128, k+1) // the power sums of the zeros
    for l := range N {
        w := cmplx.Rect(r, 2*math.Pi*float64(l)/float64(N))
        t := w * df(w) / f(w) / complex(float64(N), 0)
        for p := range s {
            s[p] += t
            t *= w
        }
    }
    a := make([]complex128, k+1)
    a[0] = 1
    for m := 1; m <= k; m++ {
        for j := range m {
            a[m] -= a[j] * s[m-j]
        }
        a[m] /= complex(float64(m), 0)
    }
    return a
}
```

Tại $z = 0.1$, các giá trị chính xác là $a_1 = -0.0663694455$ và $a_2 = 0.1988889407$, đã làm tròn. Các sai số của chương trình như sau.

| Số điểm | Sai số của $a_1$ | Sai số của $a_2$ |
|---|---|---|
| 8 | $8.7 \cdot 10^{-4}$ | $2.9 \cdot 10^{-4}$ |
| 16 | $2.1 \cdot 10^{-6}$ | $2.5 \cdot 10^{-7}$ |
| 32 | $3.4 \cdot 10^{-12}$ | $7.5 \cdot 10^{-13}$ |

Số điểm gấp đôi cho số chữ số đúng gấp khoảng hai lần. Lý do là một chuỗi hình học. Với $|\alpha| < 1$, giá trị trung bình của $w/(w - \alpha) = \sum_j \alpha^jw^{-j}$ trên $N$ điểm có $w^N = 1$ là $1 + \alpha^N + \alpha^{2N} + \cdots$. Tích phân cho $1$. Hai không điểm có giá trị tuyệt đối $0.446$, và $0.446^{32} < 10^{-11}$. Các không điểm khác của $f$ nằm xa bên ngoài đường tròn, và chúng cho các sai số còn nhỏ hơn.
:::

::: solution exr:wprp-completion
1. Theo @prop:wprp-ring, $\mathfrak{m}_n^k$ gồm các chuỗi không có số hạng bậc nhỏ hơn $k$. Vậy $\mathcal{O}_n/\mathfrak{m}_n^k = \mathbb{C}[z_1, \dots, z_n]/(z_1, \dots, z_n)^k$ với mỗi $k$. Đầy đủ hóa là giới hạn ngược của các vành này. Theo @prop:acmp-power-series, giới hạn này là $\hat{\mathcal{O}}_n$. Vành $\mathcal{O}_n$ là vành Noether và là vành địa phương theo @thm:wprp-noetherian, nên $\mathfrak{m}_n$ là căn Jacobson của nó. Theo @prop:flt-completion, $\hat{\mathcal{O}}_n$ phẳng trung thành trên $\mathcal{O}_n$.
2. Cho $A$ có $p$ hàng và $q$ cột, và đặt $M = A\mathcal{O}_n^q \subseteq \mathcal{O}_n^p$. Cho $\hat x$ là một nghiệm hình thức. Với mỗi $k$, gọi $x_k$ là vectơ gồm các phần bậc nhỏ hơn $k$ của $\hat x$. Đây là các đa thức. Khi đó $b - Ax_k = A(\hat x - x_k)$ không có số hạng bậc nhỏ hơn $k$, nên thuộc $\mathfrak{m}_n^k\mathcal{O}_n^p$. Do đó $b \in M + \mathfrak{m}_n^k\mathcal{O}_n^p$ với mỗi $k$. Theo @cor:acmp-embeds, $b \in M$.
3. Lấy phương trình $x_1 - x_2 = 0$ trong $\mathcal{O}_1$, và đặt $\hat x = (h, h)$ với $h = \sum_k k! \, z^k$. Chuỗi này chỉ hội tụ tại $z = 0$. Trong @prop:wprp-formal có một ẩn $h$ với $fh = g$ và $f \ne 0$, và nghiệm là duy nhất. Vậy nghiệm hình thức chính là nghiệm hội tụ.
:::

::: solution exr:wprp-closed-field
*Một trường.* Hai chuỗi Puiseux là các hàm của một căn chung $t = z^{1/d}$. Khi viết như vậy, chúng chỉnh hình với $t \ne 0$ nhỏ và có nhiều nhất là một cực điểm tại $0$. Tổng và tích có tính chất này, và $1/h$ với $h \ne 0$ cũng vậy, vì $h = t^mu$ với một phần tử khả nghịch $u$.

*Không điểm của các đa thức.* Cho $p(w) = w^m + \alpha_1w^{m - 1} + \dots + \alpha_m$ với $m \ge 1$ và các chuỗi Puiseux hội tụ $\alpha_j$. Chọn $d$ sao cho mọi $\alpha_j$ là các hàm của $t = z^{1/d}$ như trên. Chọn $N \ge 0$ sao cho mỗi $t^{jN}\alpha_j$ chỉnh hình ở gần $t = 0$ và có giá trị $0$ tại đó. Khi đó
$$ t^{mN}p(t^{-N}v) = v^m + t^N\alpha_1v^{m - 1} + t^{2N}\alpha_2v^{m - 2} + \dots + t^{mN}\alpha_m $$
là một đa thức Weierstrass theo $v$ trên vành $\mathcal{O}_1$ các mầm theo $t$. Theo @thm:wprp-noetherian và @lem:wprp-factors, đa thức này có một nhân tử bất khả quy là một đa thức Weierstrass, có một bậc $e \ge 1$ nào đó. Theo @thm:wprp-puiseux, nhân tử này có một không điểm $v = h(t^{1/e})$. Vậy $w = t^{-N}h(t^{1/e})$ là một không điểm của $p$. Đây là một chuỗi Puiseux hội tụ theo $z$ với mẫu số $de$.
:::

::: solution exr:wprp-determinacy
*Bước 1.* Cho $\mu = 0$. Khi đó $J = \mathcal{O}_n$, và có một $\partial_if(0) \ne 0$. Theo @thm:hsev-inverse, ánh xạ $\psi(z) = (z_1, \dots, f(z), \dots, z_n)$, với $f$ ở vị trí $i$, có một ánh xạ ngược chỉnh hình $\varphi$ ở gần $0$. Khi đó $f \circ \varphi = z_i$ là một đa thức.

Cho $\mu \ge 1$. Khi đó $J \ne \mathcal{O}_n$, nên mọi $\partial_if(0) = 0$. Đặt $V_k = (\mathfrak{m}_n^k + J)/J$, một dãy giảm các không gian con của $V_0 = \mathcal{O}_n/J$. Nếu $V_{k + 1} = V_k$, thì $\mathfrak{m}_nV_k = V_k$, và $V_k = 0$ theo @thm:jrad-nakayama. Vậy số chiều giảm ở mỗi bước cho đến khi bằng $0$. Số chiều bắt đầu bằng $\mu$, do đó $V_\mu = 0$ và $\mathfrak{m}_n^\mu \subseteq J$. Khi đó $\mathfrak{m}_n^{2\mu + 1} = \mathfrak{m}_n \cdot \mathfrak{m}_n^\mu \cdot \mathfrak{m}_n^\mu \subseteq \mathfrak{m}_nJ^2$.

*Bước 2.* Mầm $g - f$ không có số hạng bậc nhỏ hơn $2\mu + 1$, nên $g - f \in \mathfrak{m}_n^{2\mu + 1} \subseteq \mathfrak{m}_nJ^2$ theo @prop:wprp-ring. Các tích $\partial_if \, \partial_jf$ sinh ra $J^2$. Vậy $g - f = \sum_{i, j} \partial_if \, \partial_jf \, H_{ij}$ với $H_{ij} \in \mathfrak{m}_n$.

*Bước 3.* Công thức Taylor theo $y$ là
$$ f(z + y) = f(z) + \sum_j \partial_jf(z) \, y_j + \sum_{a, b} y_ay_b \, q_{ab}(z, y) $$
với các hàm $q_{ab}$ chỉnh hình ở gần $(0, 0)$, vì các số hạng bậc ít nhất là 2 theo $y$ thuộc iđêan sinh bởi các tích $y_ay_b$. Đặt $y_j = \sum_i \partial_if(z) \, Y_{ij}$. Khi đó
$$ f(z + y) - f(z) = \sum_{i, j} \partial_if \, \partial_jf \, \left( Y_{ij} + \sum_{a, b} Y_{ia}Y_{jb} \, q_{ab}(z, y) \right) . $$
Vậy $f(z + y) = g(z)$ đúng nếu với mọi $i, j$, ta có
$$ Y_{ij} + \sum_{a, b} Y_{ia}Y_{jb} \, q_{ab}\Big( z, \Big( \sum_c \partial_cf(z) \, Y_{ce} \Big)_e \Big) = H_{ij}(z) . $$
Đây là $n^2$ phương trình đối với $n^2$ ẩn $Y_{ij}$, chỉnh hình ở gần $(z, Y) = (0, 0)$. Tại $(0, 0)$, cả hai vế bằng $0$, vì $H_{ij}(0) = 0$. Đạo hàm theo $Y$ tại $(0, 0)$ là ánh xạ đồng nhất, vì số hạng thứ hai là bậc hai theo $Y$. Theo định lý hàm ẩn (@thm:hsev-inverse), có một nghiệm chỉnh hình $Y(z)$ với $Y(0) = 0$.

Đặt $\varphi(z) = z + y(z)$ với $y_j = \sum_i \partial_if \, Y_{ij}$. Cả $\partial_if$ và $Y_{ij}$ đều bằng $0$ tại $0$, nên $y$ có cấp ít nhất là 2 và $\varphi'(0)$ là ánh xạ đồng nhất. Theo @thm:hsev-inverse, $\varphi$ là một phép đổi tọa độ chỉnh hình ở gần $0$. Phép đổi này thỏa mãn $f \circ \varphi = g$.

Một kết quả mạnh hơn nói rằng đa thức Taylor bậc $\mu + 1$ là đủ. Đó là Định lý 9.3.3 trong các ghi chép của L. Nicolaescu [@nicolaescu2013]. Chứng minh ở đó khác: nó dùng dòng của một trường vectơ.
:::

::: solution exr:wprp-lean-division
So sánh các hệ số tại $X^{j + k}$ trong $WH$. Số hạng với $W_k = 1$ là $H_j$, và các số hạng khác là $W_iH_{j + k - i}$ với $i < k$ và $W_i \in I$, hoặc bằng $0$. Vậy $H_j = -\sum_{i < k} W_iH_{j + k - i}$. Nếu mọi hệ số của $H$ thuộc $I^m$, thì theo phương trình này, chúng thuộc $I^{m + 1}$. Bằng quy nạp, mỗi hệ số thuộc mọi lũy thừa của $I$, nên bằng $0$.

```lean
import Mathlib.RingTheory.Ideal.Operations
import Mathlib.RingTheory.PowerSeries.Basic

open PowerSeries Finset

theorem quotient_unique {R : Type*} [CommRing R] (I : Ideal R)
    (hI : ⨅ m : ℕ, I ^ m = ⊥) (k : ℕ) (W H : PowerSeries R)
    (h1 : coeff k W = 1) (hlt : ∀ i < k, coeff i W ∈ I)
    (hgt : ∀ i, k < i → coeff i W = 0)
    (h0 : ∀ j, coeff (j + k) (W * H) = 0) : H = 0 := by
  have key : ∀ m j, coeff j H ∈ I ^ m := by
    intro m
    induction m with
    | zero => intro j; simp
    | succ m ih =>
      intro j
      have h := h0 j
      rw [coeff_mul, ← add_sum_erase _ _ (a := (k, j))
        (by simp [add_comm]), h1, one_mul] at h
      rw [eq_neg_of_add_eq_zero_left h]
      refine neg_mem (sum_mem fun p hp => ?_)
      obtain ⟨hne, hp⟩ := mem_erase.1 hp
      have hs := mem_antidiagonal.1 hp
      rcases lt_trichotomy p.1 k with hl | he | hg
      · rw [pow_succ']
        exact Ideal.mul_mem_mul (hlt _ hl) (ih _)
      · exact absurd (Prod.ext he (by simp; omega)) hne
      · rw [hgt _ hg, zero_mul]
        exact zero_mem _
  ext j
  have : coeff j H ∈ ⨅ m : ℕ, I ^ m := by
    rw [Ideal.mem_iInf]
    exact fun m => key m j
  rw [hI] at this
  simpa using this
```
Chứng minh này biên dịch được với Mathlib. Với $WH = r$, trong đó $r$ có bậc nhỏ hơn $k$, giả thiết `h0` đúng. Trường hợp $R = \mathcal{O}_{n - 1}$, hoặc $R$ là vành các chuỗi hình thức, và $I$ là iđêan tối đại của nó, chính là tính duy nhất trong chương này.
:::
