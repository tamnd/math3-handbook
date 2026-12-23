---
title: Đường đối cực và các định lý Pascal và Brianchon
source: content/G2-classical-geometry/09-projective-maps/06-pmap-pascal.md
source_hash: "5f528089"
translator: agent
reviewed_by: ""
---

Một cônic cho một ánh xạ từ điểm đến đường thẳng. Nhờ nó, các tiếp tuyến của một cônic trở thành một cônic của mặt phẳng đối ngẫu, và mỗi định lý về các điểm của một cônic cho một định lý về các tiếp tuyến của nó. Trong mục này $F$ là một trường với $1 + 1 \ne 0$, và $C = C_S$ là một cônic xạ ảnh.

::: definition def:pmap-polar (Đường đối cực)
**Đường đối cực** của điểm $P = [p]$ đối với $C_S$ là đường thẳng có tọa độ $[Sp]$. Nó là tập các điểm $[x]$ với $p^{\mathsf T} S x = 0$.
:::

::: lean def:pmap-polar
:::

Vì $S$ khả nghịch, mọi đường thẳng là đường đối cực của đúng một điểm: đường thẳng $[l]$ là đường đối cực của $[S^{-1} l]$.

::: proposition prop:pmap-polar-symmetry (Đường đối cực và tiếp tuyến) {lean="none: thư viện này chưa phát biểu kết quả này"}
1. Điểm $Q$ nằm trên đường đối cực của $P$ khi và chỉ khi $P$ nằm trên đường đối cực của $Q$.
2. Nếu $P$ nằm trên $C$, đường đối cực của nó chỉ cắt $C$ tại $P$, và mọi đường thẳng khác qua $P$ cắt $C$ tại một điểm thứ hai. Vậy đường đối cực của $P$ là tiếp tuyến tại $P$.
3. Nếu $P$ không nằm trên $C$ và đường đối cực của nó cắt $C$ tại $T_1$ và $T_2$, thì $PT_1$ và $PT_2$ là các tiếp tuyến tại $T_1$ và $T_2$.
:::

::: proof
Phần 1 đúng vì $S$ đối xứng: $p^{\mathsf T} S q = q^{\mathsf T} S p$.

Với phần 2, cho $Q = [q] \ne P$. Các điểm của đường thẳng $PQ$ khác $P$ là $[\lambda p + q]$, và
$$(\lambda p + q)^{\mathsf T} S (\lambda p + q) = 2\lambda\, p^{\mathsf T} S q + q^{\mathsf T} S q,$$
vì $p^{\mathsf T} S p = 0$. Nếu $p^{\mathsf T} S q \ne 0$, một giá trị của $\lambda$ cho một điểm thứ hai của $C$. Nếu $p^{\mathsf T} S q = 0$, đường thẳng $PQ$ là đường đối cực của $P$. Khi đó $q^{\mathsf T} S q \ne 0$. Nếu không, dạng triệt tiêu trên mặt phẳng $U$ sinh bởi $p$ và $q$, nên $U$ nằm trong không gian trực giao $U^{\perp}$ của chính nó, mà không gian này có số chiều $1$. Vậy đường đối cực chỉ cắt $C$ tại $P$.

Với phần 3, $T_1$ nằm trên đường đối cực của $P$, nên theo phần 1, $P$ nằm trên đường đối cực của $T_1$. Theo phần 2, đây là tiếp tuyến tại $T_1$. Điều tương tự đúng với $T_2$.
:::

Với đường tròn đơn vị, với $S = \operatorname{diag}(1, 1, -1)$, đường đối cực của điểm $(p_1, p_2)$ là đường thẳng $p_1 x + p_2 y = 1$. Với một điểm nằm ngoài đường tròn, nó là đường thẳng $T_1T_2$ của @fig:pmap-polar. Với một điểm nằm trên đường tròn, nó là tiếp tuyến, như phần 2 nói. Với tâm, nó là đường thẳng ở vô cực.

::: figure fig:pmap-polar {fig=g2-pmap-polar width=0.55}
Đường đối cực của một điểm $P$ nằm ngoài một đường tròn. Hai tiếp tuyến từ $P$ tiếp xúc với đường tròn tại $T_1$ và $T_2$, và đường đối cực của $P$ là đường thẳng $T_1T_2$.
:::

Sáu điểm phân biệt $A, B, C, D, E, F$ của một cônic, lấy theo thứ tự này, tạo thành một hình lục giác, như trong @fig:pmap-pascal, với các cạnh $AB$, $BC$, $CD$, $DE$, $EF$ và $FA$. Các cạnh $AB$ và $DE$ là hai cạnh đối nhau, $BC$ và $EF$ cũng vậy, và $CD$ và $FA$ cũng vậy. Hai cạnh đối nhau là hai đường thẳng phân biệt, vì một đường thẳng cắt một cônic tại nhiều nhất hai điểm.

::: theorem thm:pmap-pascal (Định lý Pascal) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A, B, C, D, E, F$ là sáu điểm phân biệt của một cônic xạ ảnh. Khi đó các điểm $X = AB \cap DE$, $Y = BC \cap EF$ và $Z = CD \cap FA$ nằm trên một đường thẳng.
:::

::: proof
Theo @thm:pmap-conic-normal-form, ta có thể lấy cônic $xz = y^2$, với các điểm $p(s) = [1 : s : s^2]$ với $s \in F$ và $p(\infty) = [0 : 0 : 1]$ của @prop:pmap-conic-parametrization. Một ma trận khả nghịch cỡ $2 \times 2$ tác động trên $[s:t]$, và do đó tác động trên $[s^2 : st : t^2]$ bởi một ánh xạ tuyến tính của $F^3$. Ánh xạ này khả nghịch, và nó biến cônic thành chính nó. Theo @thm:pmap-three-points, nó có thể đưa ba điểm bất kỳ của cônic đến ba điểm bất kỳ khác. Vậy ta có thể lấy $A = p(\infty)$, $B = p(0)$ và $C = p(1)$, và $D = p(d)$, $E = p(e)$, $F = p(f)$.

Với $s \ne t$ hữu hạn, đường thẳng qua $p(s)$ và $p(t)$ là $[st : -(s + t) : 1]$, và đường thẳng qua $p(s)$ và $p(\infty)$ là $[s : -1 : 0]$. Bạn có thể kiểm tra cả hai bằng cách thế vào. Giao điểm của các cạnh đối nhau là
$$X = [1 : 0 : -de], \quad Y = [e + f - 1 : ef : ef], \quad Z = [1 : f : f + df - d].$$
Khai triển định thức của ma trận có các hàng này theo hàng thứ nhất:
$$1 \cdot \big(ef(f + df - d) - ef \cdot f\big) - de\big((e + f - 1)f - ef\big) = def(f - 1) - def(f - 1) = 0.$$
Vậy $X$, $Y$ và $Z$ nằm trên một đường thẳng.
:::

::: figure fig:pmap-pascal {fig=g2-pmap-pascal width=0.85}
Định lý Pascal cho sáu điểm trên một đường elip. Hình lục giác $ABCDEF$ tự cắt. Ba cặp cạnh đối nhau của nó cắt nhau tại $X$, $Y$ và $Z$, và ba điểm này nằm trên một đường thẳng.
:::

Ta gọi @thm:pmap-pascal là **định lý Pascal**, và đường thẳng qua $X$, $Y$ và $Z$ là đường thẳng Pascal của hình lục giác. Pascal tìm ra định lý cho đường tròn khi mười sáu tuổi, và từ đường tròn ông có được định lý cho mọi cônic bằng phép chiếu [@pascal1640]. Nếu thay cônic bằng một cặp đường thẳng, với $A$, $C$, $E$ trên một đường thẳng và $B$, $D$, $F$ trên đường thẳng kia, thì cùng phát biểu đó là định lý Pappus. Ta đã chứng minh nó trong @thm:rpp-pappus. Trên $\mathbb{R}$, bạn lại có được nó từ định lý Pascal bằng một giới hạn trong @exr:pmap-pappus.

Một đường thẳng $[l]$ tiếp xúc với $C_S$ khi $l = Sp$ với một điểm $[p]$ của $C_S$. Vì $p = S^{-1}l$, điều này nghĩa là $l^{\mathsf T} S^{-1} l = 0$. Vậy các tiếp tuyến của $C_S$ tạo thành cônic $C_{S^{-1}}$ của mặt phẳng đối ngẫu. Định lý đối ngẫu của định lý Pascal giờ đây là một định lý độc lập, được vẽ trong @fig:pmap-brianchon.

::: theorem thm:pmap-brianchon (Định lý Brianchon) {lean="none: chứng minh cần định lý Pascal và đối ngẫu cho cônic, mà thư viện này chưa phát biểu"}
Cho $a_1, \dots, a_6$ là sáu tiếp tuyến phân biệt của một cônic xạ ảnh, và cho $V_i = a_i \cap a_{i+1}$, với $a_7 = a_1$. Khi đó các đường thẳng $V_1V_4$, $V_2V_5$ và $V_3V_6$ đi qua một điểm.
:::

::: proof
Các đường thẳng $a_1, \dots, a_6$ là sáu điểm của cônic $C_{S^{-1}}$ của mặt phẳng đối ngẫu. Áp dụng @thm:pmap-pascal cho hình lục giác $a_1 a_2 \cdots a_6$ ở đó. Các cạnh của nó là các điểm $V_i$. Giao điểm của các cạnh đối nhau là các đường thẳng $V_1V_4$, $V_2V_5$ và $V_3V_6$, và chúng nằm trên một đường thẳng của mặt phẳng đối ngẫu. Tức là chúng đi qua một điểm.
:::

::: figure fig:pmap-brianchon {fig=g2-pmap-brianchon width=0.6}
Định lý Brianchon. Sáu tiếp tuyến của một đường elip tạo thành một hình lục giác với các đỉnh $V_1, \dots, V_6$. Ba đường chéo $V_1V_4$, $V_2V_5$ và $V_3V_6$ cắt nhau tại một điểm.
:::

Brianchon tìm ra định lý của mình năm 1806 bằng cách lấy đối cực của hình vẽ của Pascal [@brianchon1806]. Việc này diễn ra hơn 150 năm sau Pascal, và nó là một trong những lần dùng đối ngẫu đầu tiên.

::: check chk:pmap-pascal
1. Tìm đường đối cực của điểm $(0, 3)$ đối với đường tròn đơn vị.
2. Với cônic $xz = y^2$, với những điểm $P$ nào thì đường đối cực của $P$ là đường thẳng ở vô cực của bản đồ $z = 1$?
3. Trên $\mathbb{F}_5$, một cônic có bao nhiêu hình lục giác gồm các điểm phân biệt, xem như các danh sách có thứ tự gồm sáu điểm?
:::
