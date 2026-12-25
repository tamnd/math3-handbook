---
title: "Lời giải"
source: content/G7-algebraic-varieties/09-blowing-up/solutions.md
source_hash: "186d7a3d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:blw-opening
1. Ta được $x^2y_1^2 = x^3$, tức là $x^2(y_1^2 - x) = 0$. Đường cong mới là parabol $x = y_1^2$. Nó chỉ cắt đường thẳng $x = 0$ tại gốc tọa độ.
2. Đó là các điểm $(0, y)$ với $y \ne 0$. Một điểm có $x \ne 0$ là ảnh của $(x, y/x)$, và gốc tọa độ là ảnh của mọi điểm $(0, y_1)$.
3. Phương trình $xy_1 = cx$ cho $y_1 = c$ với $x \ne 0$. Vậy các đường thẳng đi qua gốc tọa độ trở thành các đường thẳng nằm ngang $y_1 = c$. Chúng song song, và chúng cắt đường thẳng $x = 0$ tại các điểm khác nhau.
:::

::: answer chk:blw-point
1. Bản đồ thứ nhất là tập $u \ne 0$, nên thiếu điểm $[0 : 1]$. Điểm này ứng với đường thẳng $x = 0$.
2. Bên ngoài $p$ ánh xạ là một đẳng cấu. Cho $p$ là gốc của một không gian afin, và cho $t$ là một phần tử đơn trị hóa của $X$ tại $p$. Khi đó $x_i = ta_i$ với các hàm $a_i$ chính quy gần $p$. Không phải mọi $a_i(p)$ bằng $0$, vì các $x_i$ sinh ra iđêan tối đại. Vậy gần $p$ phép chiếu $\pi_p = [a_1 : \dots : a_n]$ là một cấu xạ, kể cả tại $p$. Đồ thị của nó đóng (@prop:mrat-graph) và chứa một điểm nằm trên $p$. Đồ thị này là $\widetilde{X}$, và $\sigma$ là một đẳng cấu.
3. Tập $X$ là hợp của mặt phẳng $x = 0$ và đường thẳng $y = z = 0$. Mặt phẳng cho đường thẳng $x = 0$ của $\mathbb{P}^2$, và đường thẳng cho điểm $[1 : 0 : 0]$. Vậy $E$ là hợp của một đường thẳng và một điểm không nằm trên nó.
:::

::: answer chk:blw-strict
1. Điểm của $E$ còn thiếu trong bản đồ thứ nhất là hướng của $x = 0$. Theo @prop:blw-strict, dùng trong bản đồ thứ hai, biến đổi ngặt chỉ chứa các hướng của các tiếp tuyến của $f$.
2. Tại hai điểm, là các hướng của $x = 0$ và của $y = 0$. Tiếp tuyến $y = 0$ có bội $1$, nên điểm của nó là trơn. Tiếp tuyến $x = 0$ có bội $2$, nên điểm của nó có bội $1$ hoặc $2$.
3. Đa thức này bất khả quy, vì $y$ không phải là bình phương. Vậy mọi phần tử của $I(X)$ là một bội của nó, và phần thấp nhất của nó xác định nón tiếp xúc. Tại gốc tọa độ phần này là $z^2$, và nón là mặt phẳng $z = 0$. Tại $(0, 1, 0)$ ta đặt $y = 1 + v$ và được $z^2 - x^2 - x^2v$ với phần thấp nhất $z^2 - x^2$. Nón là hợp của hai mặt phẳng $z = x$ và $z = -x$. Trong đặc số $2$ nó là một mặt phẳng duy nhất $z = x$.
:::

::: answer chk:blw-resolution
1. Bội là $2$, và biến đổi ngặt là trơn. Vậy $\delta = 1$. Trong $k[t^2, t^3]$ số mũ duy nhất còn thiếu là $1$, và ta lại được một số mũ.
2. Biến đổi ngặt có $m$ điểm khác nhau nằm trên $p$, mỗi điểm ứng với một tiếp tuyến. Mỗi tiếp tuyến có bội $1$, nên các điểm này trơn theo @prop:blw-strict. Do đó $\delta(p) = m(m - 1)/2$.
3. Với $f = x$ phần tử $x$ là $0$ trong $\mathcal{O} = R/(x)$, nên $\mathcal{O}[1/x]$ là vành không và không chứa $\mathcal{O}$. Đường cong $x = 0$ trơn, nhưng biến đổi ngặt của nó không có điểm nào trong bản đồ thứ nhất.
:::

::: answer chk:blw-noether
1. Tại gốc tọa độ các bội là $2$ và $1$. Các biến đổi ngặt là $x = y_1^2$ và $y_1 = 0$. Chúng cắt nhau tại gốc của bản đồ thứ nhất, đều với bội $1$, và có tiếp tuyến khác nhau ở đó. Vậy có một điểm vô cùng gần chung, và $i = 2 \cdot 1 + 1 \cdot 1 = 3$. Đây là cấp của $y = t^3$ trên đường cong có điểm lùi.
2. Iđêan $(y - x^2, x^5)$ cho $i = 5$. Cả hai đường cong đều trơn, nên mọi tích các bội là $1$, và có năm điểm chung: gốc tọa độ và bốn điểm vô cùng gần.
3. Trên $E$ có $m$ điểm chung, mỗi điểm ứng với một tiếp tuyến, và cả hai đường cong có bội $1$ tại đó. Vậy tổng trong @eq:blw-noether chứa $m \cdot m$ và thêm $m$ số hạng, mỗi số hạng bằng $1$.
:::

::: answer chk:blw-genus
1. Theo @prop:blw-double, $\delta = 2$. Vậy $g = 3 - 2 = 1$.
2. Thứ nhất, giống sẽ không lớn hơn $3 - 3 - 1 < 0$. Thứ hai, gọi $L$ là đường thẳng đi qua hai điểm đó. Nó cắt đường bậc bốn ít nhất $3 + 2 = 5$ lần, nên nó là một thành phần theo định lý Bézout.
3. Ở đây $d = 3$, và điểm kỳ dị duy nhất $[0 : 0 : 1]$ có bội $2$ rồi $1$. Vậy $g = 1 - 1 = 0$.
:::

::: answer chk:blw-maps
1. Ánh xạ $\sigma$ co $E_1, E_2, E_3$, và $\tau$ co $L_1, L_2, L_3$. Lấy biến đổi ngặt của một đường thẳng $y = cx$ với $c \ne 0$. Ánh xạ $\sigma$ chuyển nó thành toàn bộ đường thẳng này, và $\tau$ chuyển nó thành toàn bộ đường thẳng $x' = cy'$.
2. Trong mặt phẳng afin $z = 1$ cấu xạ này là phép chiếu thứ hai $B \to \mathbb{P}^1$. Thớ của nó trên $[u : v]$ là biến đổi ngặt của đường thẳng đi qua $p_3$ có hướng này. Biến đổi ngặt đẳng cấu với đường thẳng, nên mọi thớ đẳng cấu với $\mathbb{P}^1$. Đường cong $E$ cắt mỗi thớ tại một điểm.
:::

::: answer chk:blw-classes
1. Lớp là $(3; 2)$, nên số này là $9 - 4 = 5$.
2. Lớp của một đường thẳng như vậy là $(1; 1)$. Tích của hai lớp này là $1 - 1 = 0$, nên hai đường thẳng khác nhau cho các đường cong rời nhau theo @thm:blw-classes.
3. Cả hai lớp là $(2; 1, 1, 1, 1)$ và tích của chúng là $4 - 4 = 0$. Nếu hai đường conic không có thành phần chung thì các biến đổi ngặt không có điểm chung nào.
:::

## Bài tập

::: solution exr:blw-two-charts
Trong bản đồ thứ nhất $y = xy_1$ cho $x^2y_1 = x^3 + x^3y_1^3$. Ta chia cho $x^2$:
$$ y_1 = x(1 + y_1^3) . $$
Với $x = 0$ ta được $y_1 = 0$. Vậy bản đồ này cho thấy nhánh có tiếp tuyến $y = 0$.

Trong bản đồ thứ hai $x = x_1y$ cho $x_1 = y(1 + x_1^3)$ theo cùng một cách. Nó cắt $E$, tức là $y = 0$, tại điểm $x_1 = 0$, và nó cho thấy nhánh có tiếp tuyến $x = 0$. Gần hai điểm này cả hai phương trình đều có phần tuyến tính, là $y_1 - x$ và $x_1 - y$, nên biến đổi ngặt trơn ở đó.
:::

::: solution exr:blw-cone-point
Cho $f = x^2 + y^2 - z^2 - z^3$. Xem như một đa thức theo $x$, nó là $x^2 - (z^3 + z^2 - y^2)$. Biểu thức trong ngoặc có bậc lẻ $3$, nên nó không phải là bình phương trong $k[y, z]$. Do đó $f$ bất khả quy và $I(X) = (f)$. Phần thấp nhất của $gf$ là $g_*f_*$. Vậy $C_0X$ là nón $x^2 + y^2 = z^2$.

Trong đặc số $2$ ta có $x^2 + y^2 - z^2 = (x + y + z)^2$. Đa thức $f$ vẫn bất khả quy, và nón tiếp xúc là mặt phẳng $x + y + z = 0$.
:::

::: solution exr:blw-seven
Với $y = xy_1$ phương trình $y^2 = x^7$ trở thành $y_1^2 = x^5$. Các bước tiếp theo cho $y_2^2 = x^3$ và $y_3^2 = x$. Đường cong cuối cùng trơn. Trong mỗi bước chỉ có một điểm nằm trên gốc tọa độ. Vậy cần ba phép nổ, tại các điểm bội $2$, và $\delta = 1 + 1 + 1 = 3$.

Với $x = t^2$ và $y = t^7$ vành của đường cong là $k[t^2, t^7]$, và bao đóng nguyên của nó là $k[t]$. Các số mũ không xuất hiện là $1, 3, 5$. Có ba số như vậy.
:::

::: solution exr:blw-line-class
Đường thẳng $L$ có bậc $1$ và có bội $1$ tại $p_1, p_2, p_3$. Vậy biến đổi ngặt của nó có lớp $(1; 1, 1, 1, 0)$ với số tự giao $1 - 3 = -2$. Đường thẳng $M$ chứa $p_1$ và $p_4$, nhưng không chứa $p_2$ và $p_3$, vì $L$ và $M$ chỉ có điểm chung $p_1$. Vậy biến đổi ngặt của nó có lớp $(1; 1, 0, 0, 1)$ với số tự giao $1 - 2 = -1$. Tích là $1 - 1 = 0$. Theo @thm:blw-classes các biến đổi ngặt rời nhau, mặc dù $L$ và $M$ cắt nhau tại $p_1$.
:::

::: solution exr:blw-ordinary
Cho $p$ là gốc của một mặt phẳng afin, và chọn tọa độ sao cho $x = 0$ không phải là tiếp tuyến. Khi đó mọi điểm của biến đổi ngặt nằm trên $p$ đều ở trong bản đồ thứ nhất. Chúng là các không điểm của $f_m(1, y_1)$. Đa thức này có bậc $m$, vì hệ số của $y^m$ trong $f_m$ khác $0$. Các không điểm $c$ của nó ứng với các tiếp tuyến $y = cx$, với cùng các bội. Vậy có $m$ điểm khác nhau nằm trên $p$ khi và chỉ khi có $m$ tiếp tuyến khác nhau.

Trong trường hợp này mỗi tiếp tuyến có bội $r = 1$. Theo phần 3 của @prop:blw-strict điểm $q$ của nó là một điểm trơn trên $f_1$, và $E$ không tiếp xúc với $f_1$ tại $q$. Vậy $\delta(q) = 0$ với mọi điểm này, và @eq:blw-delta cho $\delta(p) = m(m - 1)/2$.
:::

::: solution exr:blw-near-34
1. Phần thấp nhất của $f = y^3 - x^4$ là $y^3$. Vậy bội là $3$, và hướng duy nhất là $y_1 = 0$. Ta được $f_1 = y_1^3 - x$. Đường cong này trơn, nên mọi bội sau đó là $1$ hoặc $0$. Do đó $\delta = 3$. Với $x = t^3$ và $y = t^4$ ta có vành $k[t^3, t^4]$. Các số mũ còn thiếu là $1, 2, 5$, có ba số.

2. *Đường thẳng $y = 0$.* Các bội tại gốc tọa độ là $3$ và $1$. Các biến đổi ngặt $y_1^3 = x$ và $y_1 = 0$ cắt nhau tại gốc $q_1$ của bản đồ thứ nhất, và ở đó các tiếp tuyến $x = 0$ và $y_1 = 0$ của chúng khác nhau. Vậy số giao là $3 \cdot 1 + 1 \cdot 1 = 4$.

*Đường thẳng $x = 0$.* Nó không phải là tiếp tuyến của $f$. Vậy không có điểm nào của $E$ nằm trên cả hai biến đổi ngặt, và số giao là $3 \cdot 1 = 3$.

*Đường cong có điểm lùi $y^2 = x^3$.* Các bội tại gốc tọa độ là $3$ và $2$. Các biến đổi ngặt là $y_1^3 = x$ và $y_1^2 = x$. Cả hai đều trơn tại $q_1$ với tiếp tuyến $x = 0$. Ta đặt $x = x_1y_1$ và được $y_1^2 = x_1$ và $y_1 = x_1$. Các đường cong này trơn tại gốc $q_2$ của bản đồ này, với các tiếp tuyến khác nhau. Vậy số giao là $3 \cdot 2 + 1 \cdot 1 + 1 \cdot 1 = 8$. Ta có thể kiểm tra điều này trên đường cong có điểm lùi với $x = t^2$, $y = t^3$. Ở đó $f = t^9 - t^8$ có cấp $8$.
:::

::: solution exr:blw-not-affine
Giả sử $B$ là afin. Khi đó tập con đóng $E$ cũng afin. Nhưng $E$ đẳng cấu với $\mathbb{P}^1$, nên nó xạ ảnh và vô hạn. Điều này mâu thuẫn với @cor:mrat-affine-projective.

Bây giờ cho $h$ là một hàm chính quy trên $B$. Trên bản đồ thứ nhất nó là một đa thức theo $x$ và $y_1 = y/x$, và trên bản đồ thứ hai nó là một đa thức theo $y$ và $x_1 = x/y$. Ta so sánh hai đa thức này trong trường $k(x, y)$. Đa thức thứ nhất là một tổ hợp các đơn thức $x^{a - b}y^b$ với $a, b \ge 0$. Vậy trong mọi đơn thức của $h$ số mũ của $y$ ít nhất là $0$. Đa thức thứ hai là một tổ hợp các đơn thức $x^cy^{e - c}$ với $c, e \ge 0$. Vậy số mũ của $x$ cũng ít nhất là $0$. Các đơn thức $x^iy^j$ khác nhau với $i, j \in \mathbb{Z}$ độc lập tuyến tính, nên hai tổ hợp bằng nhau theo từng số hạng. Do đó $h$ là một đa thức $f(x, y)$. Đây là một đẳng thức trong $k(x, y) = k(B)$, và vì vậy $h = f \circ \sigma$ trên $B$.
:::

::: solution exr:blw-a6
1. Theo @prop:blw-double một điểm kiểu $A_6$ có $\delta = 3$. Một đường bậc bốn có $(d - 1)(d - 2)/2 = 3$. Vậy @thm:blw-genus nói rằng $g = 3 - 3 - s$, trong đó $s \ge 0$ là tổng của $\delta$ trên các điểm kỳ dị khác. Vì $g \ge 0$, ta được $s = 0$ và $g = 0$. Mỗi điểm kỳ dị có $\delta \ge 1$, nên không có điểm kỳ dị nào khác. Theo @prop:cdiv-low-genus mô hình trơn đẳng cấu với $\mathbb{P}^1$. Khi đó trường hàm của đường bậc bốn là $k(t)$, và đường bậc bốn hữu tỉ.

2. Trong phần $z = 1$ phương trình là $(y - x^2)^2 = xy^3$, với tiếp tuyến kép $y = 0$. Với $y = xy_1$ ta được $(y_1 - x)^2 = x^2y_1^3$. Đường cong này chỉ có điểm $y_1 = 0$ nằm trên gốc tọa độ, với phần thấp nhất $(y_1 - x)^2$. Với $y_1 = x(1 + w)$ ta được $w^2 = x^3(1 + w)^3$, có một điểm kép với phần thấp nhất $w^2$. Với $w = xw_1$ ta được $w_1^2 = x(1 + xw_1)^3$, và đường cong này trơn tại gốc tọa độ. Vậy các bội là $2, 2, 2$ rồi $1$, và $\delta = 3$.

Với khẳng định thứ hai, đặt $x = c^2$, $y = c^4$ và $z = 1 + c^3$. Khi đó
$$ yz - x^2 = c^4(1 + c^3) - c^4 = c^7 , \qquad (yz - x^2)^2 = c^{14} = c^2 \cdot c^{12} = xy^3 . $$
Với $c \ne 0$ ta chia $c^7$ cho $xy = c^6$ và tìm được
$$ c = \frac{yz - x^2}{xy} . $$
Với $c = 0$ điểm này là $[0 : 0 : 1]$, tức là điểm kiểu $A_6$.
:::

::: solution exr:blw-conics
Một đường conic chứa $p_1$ khi và chỉ khi phương trình của nó không có số hạng $x^2$, và tương tự với $p_2$ và $p_3$. Ta dùng việc $\kappa$ là nghịch đảo của chính nó trên tập $xyz \ne 0$.

*Các đường conic đi qua cả ba điểm.* Phương trình là $ayz + bxz + cxy = 0$. Với $[x' : y' : z'] = [yz : xz : xy]$ nó nói rằng $ax' + by' + cz' = 0$. Đường conic bất khả quy khi và chỉ khi $abc \ne 0$. Thật vậy, nếu $a = 0$ thì $x$ chia hết phương trình, và tương tự với $b$ và $c$. Đảo lại, cho phương trình là tích của hai dạng tuyến tính với các hệ số $l_i$ và $m_i$. Khi đó $l_im_i = 0$ với $i = 1, 2, 3$. Vậy một trong hai dạng có hai hệ số bằng $0$, và nó là một bội của một tọa độ. Khi đó một trong các số $a, b, c$ bằng $0$. Một đường conic bất khả quy không phải là một đường thẳng tọa độ, nên nó có vô hạn điểm với $xyz \ne 0$. Ảnh của chúng nằm trên đường thẳng $ax' + by' + cz' = 0$, và bao đóng của tập ảnh này là đường thẳng đó. Đường thẳng chứa $p_1$ khi và chỉ khi $a = 0$, và tương tự với hai điểm kia. Vậy ta được các đường thẳng với $abc \ne 0$, chúng không chứa điểm nào trong ba điểm, và mỗi đường thẳng như vậy đều xuất hiện.

*Các đường conic chỉ đi qua $p_1$ và $p_2$.* Phương trình là
$$ \alpha z^2 + ayz + bxz + cxy = 0 , \qquad \alpha \ne 0 . $$
Đặt $x = y'z'$, $y = x'z'$ và $z = x'y'$, rồi chia cho $x'y'$:
$$ \alpha x'y' + ax'z' + by'z' + cz'^2 = 0 . $$
Nếu $c = 0$ thì $z$ chia hết phương trình thứ nhất, nên $c \ne 0$ với một đường conic bất khả quy. Hai phương trình là tích của các dạng tuyến tính với cùng một điều kiện $\alpha c = ab$. Với phương trình thứ nhất, tích đó là $(cx + az)(cy + bz)$, sai khác một hằng số. Với phương trình thứ hai, tích đó là $(\alpha x' + bz')(\alpha y' + az')$. Để thấy rằng không có tích nào khác, chú ý rằng các số hạng $x^2$ và $y^2$ không xuất hiện. Nếu một nhân tử không chứa cả $x$ lẫn $y$ thì nó là một bội của $z$, và khi đó $c$ hoặc $\alpha$ bằng $0$. Vậy một nhân tử chứa $x$ nhưng không chứa $y$, và nhân tử kia chứa $y$ nhưng không chứa $x$. Vậy ảnh của các đường conic này là các đường conic bất khả quy đi qua $p_1$ và $p_2$ nhưng không đi qua $p_3$. Vì $\kappa \circ \kappa = \mathrm{id}$, ánh xạ $\kappa$ hoán vị họ này.
:::

::: solution exr:blw-quadric
*Phép chiếu thứ nhất.* Ta dùng các mặt phẳng $X = 1$, $Y = 1$ và $Z = 1$ của $\mathbb{P}^2$. Trên $Z = 1$ phương trình thứ nhất là $Xb = a$. Vậy $[a : b] = [X : 1]$ được xác định bởi điểm đang xét. Phương trình thứ hai là $Xd = Yc$, và đây là @eq:blw-plane với $X, Y$ thay cho $x, y$ và $[c : d]$ thay cho $[u : v]$. Vậy trên mặt phẳng này $B_2$ là phép nổ tại điểm $X = Y = 0$, tức là $p_3$. Trên $Y = 1$ ta được $[c : d] = [X : 1]$ và $Xb = Za$, là phép nổ tại $p_2$. Trên $X = 1$ ta được $[a : b] = [1 : Z]$ và $[c : d] = [1 : Y]$, nên phép chiếu là một đẳng cấu ở đó. Điều này chứng minh khẳng định thứ nhất. Nói riêng, $B_2$ bất khả quy.

*Phép chiếu kia.* Gọi nó là $\rho$. Với $([a : b], [c : d]) \ne o$ điểm $[X : Y : Z] = [ac : ad : bc]$ thỏa mãn cả hai phương trình. Các tọa độ của nó không cùng bằng $0$: từ $ac = ad = 0$ suy ra $a = 0$, và khi đó $bc = 0$ cho $c = 0$. Ta chứng tỏ rằng nó là điểm duy nhất. Nếu $a = c = 1$ thì $Z = Xb$ và $Y = Xd$. Nếu $a = 1$ và $c = 0$ thì $d \ne 0$, và vì vậy $X = 0$ và $Z = 0$. Nếu $a = 0$ và $c = 1$ thì $X = 0$ và $Y = 0$. Vậy trên phần bù của $o$ tập $B_2$ là đồ thị của cấu xạ $[ac : ad : bc]$. Trong phép nhúng Segre với các tọa độ $[ac : ad : bc : bd]$ điểm $o$ là $[0 : 0 : 0 : 1]$, và cấu xạ này là phép chiếu $\pi_o$. Vì $B_2$ đóng và bất khả quy, nó là bao đóng của đồ thị này. Theo @def:blw-variety nó là phép nổ mặt bậc hai tại $o$.

*Các đường cong.* Trên $o$ ta có $a = c = 0$, và các phương trình nói rằng $X = 0$. Vậy đường cong ngoại lệ là $\{ X = 0 \} \times \{ o \}$. Trên một điểm của đường thẳng $X = 0$ có $Y \ne 0$ và $Z \ne 0$ các phương trình cho $a = 0$ và $c = 0$. Vậy biến đổi ngặt của đường thẳng này nằm trong đường cong ngoại lệ. Cả hai đều là đường cong bất khả quy, nên chúng bằng nhau.

Một điểm khác $o$ của đường thẳng $a = 0$ của mặt bậc hai được chuyển thành $[0 : 0 : bc] = p_3$. Các điểm của $B_2$ nằm trên $p_3$ thỏa mãn $Za = 0$, nên $a = 0$, và $[c : d]$ là tùy ý. Do đó đường cong nằm trên $p_3$ là biến đổi ngặt của đường thẳng $a = 0$. Theo cùng một cách, đường cong nằm trên $p_2$ là biến đổi ngặt của đường thẳng $c = 0$.
:::

::: solution exr:blw-cone-resolved
Đặt $C = V(F) \subseteq \mathbb{P}^2$. Ta làm việc trong bản đồ với các tọa độ $x, y_1, z_1$, trong đó $y = xy_1$ và $z = xz_1$. Hai bản đồ kia tương tự. Ta có
$$ F(x, xy_1, xz_1) = x^dF(1, y_1, z_1) . $$
Gọi $C_1 \subseteq \mathbb{A}^2$ là đường cong $F(1, y_1, z_1) = 0$, tức là phần $x \ne 0$ của $C$. Trong bản đồ này đồ thị của phép chiếu từ $0$ gồm các điểm của $\mathbb{A}^1 \times C_1$ có $x \ne 0$. Bao đóng của nó là $\mathbb{A}^1 \times C_1$, vì $\mathbb{A}^1 \setminus \{ 0 \}$ trù mật trong $\mathbb{A}^1$. Đường cong $C_1$ trơn, nên $\mathbb{A}^1 \times C_1$ trơn: nó được cho bởi đa thức $F(1, y_1, z_1)$, và các đạo hàm của đa thức này không có không điểm chung trên nó. Vậy $\widetilde{X}$ trơn có số chiều $2$.

Tập $E$ được cho bởi $x = 0$ trong bản đồ này, nên nó là $\{ 0 \} \times C_1$. Ba bản đồ hợp lại cho $E = \{ 0 \} \times C$.

Nếu $d = 1$ thì $X$ là một mặt phẳng và trơn. Cho $d \ge 2$. Một dạng trơn không có nhân tử bội, nên $F$ sinh ra $I(X)$. Mọi đạo hàm của $F$ triệt tiêu tại $0$, nên $T_0X$ có số chiều $3$, còn $X$ có số chiều $2$. Do đó $X$ trơn tại $0$ chỉ với $d = 1$.
:::

::: solution exr:blw-hyperelliptic
Cho $f = \alpha\prod_i(x - a_i)$ với các $a_i$ khác nhau. Đa thức $y^2 - f(x)$ bất khả quy, vì $f$ không phải là bình phương. Một điểm kỳ dị của đường cong afin sẽ thỏa mãn $2y = 0$ và $f'(x) = 0$, và khi đó $x$ là một nghiệm bội. Vậy đường cong afin trơn. Với $z = 0$ phương trình của đường cong xạ ảnh cho $x = 0$, nên điểm khác duy nhất là $[0 : 1 : 0]$. Ở đó ta dùng các tọa độ $x, z$ với $y = 1$.

*Bậc $5$.* Phương trình là $z^3 = \alpha\prod(x - a_iz)$. Bội là $3$, và tiếp tuyến duy nhất là $z = 0$. Với $z = xz_1$ ta được
$$ z_1^3 = \alpha x^2\prod(1 - a_iz_1) . $$
Điểm duy nhất nằm trên điểm thứ nhất là gốc tọa độ. Nó có bội $2$ với tiếp tuyến $x = 0$. Với $x = x_1z_1$ ta được $z_1 = \alpha x_1^2\prod(1 - a_iz_1)$, và đường cong này trơn tại gốc tọa độ. Vậy
$$ g = 6 - 3 - 1 = 2 . $$

*Bậc $6$.* Bây giờ $z^4 = \alpha\prod(x - a_iz)$, với bội $4$ và tiếp tuyến $z = 0$. Với $z = xz_1$ ta được $z_1^4 = \alpha x^2\prod(1 - a_iz_1)$, một điểm bội $2$ với tiếp tuyến $x = 0$. Với $x = x_1z_1$ ta được $z_1^2 = \alpha x_1^2\prod(1 - a_iz_1)$. Đây là một điểm nút, và phép nổ tiếp theo cho hai điểm trơn. Vậy
$$ g = 10 - 6 - 1 - 1 = 2 . $$

Trong @ex:cdiv-double-covering ta đã tìm được giống $m$ với các bậc $2m + 1$ và $2m + 2$, ở đây với $m = 2$. Các điểm nằm trên vô cực cũng khớp: một điểm với bậc $5$, hai điểm với bậc $6$.
:::

::: solution exr:blw-dual-cubic
*Ánh xạ là đơn ánh.* Gọi $\gamma : C \to C^*$ là ánh xạ $p \mapsto T_pC$, với các tọa độ $[F_x(p) : F_y(p) : F_z(p)]$. Nó là một cấu xạ, vì $C$ trơn, và ảnh của nó đóng. Vậy ảnh là $C^*$. Nếu đường thẳng $L$ là tiếp tuyến tại $p$ và tại $q \ne p$ thì $i_p(F, L) + i_q(F, L) \ge 4 > 3$, và $L$ là một thành phần của $C$. Nhưng $C$ bất khả quy. Vậy $\gamma$ là đơn ánh, và $C^*$ là một đường cong bất khả quy.

*Phép giải kỳ dị.* Gọi $\nu : C' \to C^*$ là phép giải kỳ dị của @thm:blw-resolution. Theo @prop:cdiv-extend ánh xạ hữu tỉ $\nu^{-1} \circ \gamma$ là một cấu xạ $\gamma' : C \to C'$, và $\nu \circ \gamma' = \gamma$. Vậy $\gamma'$ là đơn ánh. Theo @thm:cdiv-hurwitz nó chỉ phân nhánh tại hữu hạn điểm. Một thớ không chứa các điểm như vậy gồm $\deg \gamma'$ điểm (@thm:cdiv-degree). Do đó $\deg \gamma' = 1$, và $\gamma'$ là một đẳng cấu (@cor:cdiv-fields). Vậy $\gamma$ là một phép giải kỳ dị của $C^*$.

*Các số giao.* Cho $M$ là một đường thẳng của mặt phẳng đối ngẫu. Nó gồm các đường thẳng đi qua một điểm $[a : b : c]$ của $\mathbb{P}^2$. Phương trình của nó, hợp với $\gamma$, là dạng $G = aF_x + bF_y + cF_z$ bậc $2$. Dạng này khác $0$: nếu không thì $F$ sẽ chỉ phụ thuộc vào hai biến, trong các tọa độ thích hợp, và $C$ sẽ có một điểm kỳ dị. Vậy $F$ không chia hết $G$, và $M$ không phải là thành phần của $C^*$. Đặt $P = \gamma(p)$. Ta dùng phần 4 của @lem:blw-ring cho mọi phép nổ trên $P$. Cuối cùng ta được vành của điểm duy nhất $p$ nằm trên $P$. Vậy $i_P(C^*, M)$ là cấp tại $p$ của phương trình của $M$ hợp với $\gamma$.

*Bậc.* Theo @prop:bzt-order và định lý Bézout
$$ \deg C^* = \sum_P i_P(C^*, M) = \sum_{p \in C}i_p(F, G) = 3 \cdot 2 = 6 . $$

*Các điểm kỳ dị.* Cho $p$ là gốc của các tọa độ afin $u, v$, với tiếp tuyến $v = 0$. Hàm $u$ là một phần tử đơn trị hóa, và $v = au^2 + bu^3 + \cdots$ trên $C$. Tiếp tuyến tại điểm $(u, v)$ là $V - v = v'(U - u)$ với đạo hàm $v' = dv/du$. Các hệ số của nó là $[-v' : 1 : uv' - v]$, với
$$ v' = 2au + 3bu^2 + \cdots , \qquad uv' - v = au^2 + 2bu^3 + \cdots . $$
Điểm $P$ là $[0 : 1 : 0]$. Vậy các đường thẳng $M$ đi qua $P$ cho các hàm $\lambda v' + \mu(uv' - v)$ với $(\lambda, \mu) \ne 0$. Theo @prop:bzt-multiplicities, $m_P(C^*)$ là cấp nhỏ nhất của các hàm này.

Nếu $p$ không phải là điểm uốn thì $a \ne 0$. Cấp nhỏ nhất là $1$, và $P$ là một điểm trơn của $C^*$. Nếu $p$ là một điểm uốn thì $a = 0$ và $b \ne 0$, vì $i_p(F, T_pC) \le 3$. Khi đó $v'$ có cấp $2$ và $uv' - v$ có cấp $3$. Vậy $P$ là một điểm kép. Với mọi đường thẳng $M$ có $\lambda \ne 0$ số giao là $2$. Vậy các đường thẳng này không phải là tiếp tuyến, và đường thẳng có $\lambda = 0$ là tiếp tuyến duy nhất. Nó có số giao $3$, và theo @exr:pcrv-one-tangent điểm $P$ là một điểm lùi.

Theo @cor:bzt-flexes các số $i_p(F, T_pC) - 2$ có tổng $9$. Mỗi điểm uốn cho $1$, nên có chín điểm uốn. Vì $\gamma$ là đơn ánh, $C^*$ có chín điểm lùi. Công thức giống cho $5 \cdot 4/2 - 9 = 1$, và đây là giống của $C$.
:::

::: solution exr:blw-total
Cho $s, t$ là các tham số địa phương tại $p$. Chúng sinh ra $\mathfrak{m}_p$, nên
$$ f = \sum_{i = 0}^m a_is^{m - i}t^i , \qquad a_i \in \mathcal{O}_{S, p} . $$
Không phải mọi $a_i$ đều nằm trong $\mathfrak{m}_p$, vì $f \notin \mathfrak{m}_p^{m + 1}$. Tại một điểm $q = (p, [1 : c])$ của $E$ ta dùng @prop:blw-local. Ở đó $e = s$ là một phương trình của $E$, và $b = t/s$ là một hàm chính quy, đồng thời là một tọa độ trên $E$. Ta được
$$ f \circ \sigma = s^mf' , \qquad f' = \sum_{i = 0}^m (a_i \circ \sigma)\,b^i . $$
Trên $E$ ta có $f' = \sum_i a_i(p)b^i$, một đa thức theo $b$ khác $0$. Vậy $f'$ không triệt tiêu trên toàn bộ $E$. Với $q = (p, [0 : 1])$ ta đổi chỗ $s$ và $t$. Vậy $E$ xuất hiện trong biến đổi toàn phần với bội đúng bằng $m$.

Khi đó, với một đường cong phẳng bậc $d$, biến đổi toàn phần có lớp $(d; 0, \dots, 0)$ theo @eq:blw-total-class. Tích với lớp $(0; 0, \dots, -1, \dots, 0)$ của $E_i$ là $d \cdot 0 - 0 \cdot (-1) = 0$.
:::

::: solution exr:blw-noether-ordinary
Cho $C = V(F)$ bất khả quy bậc $d$. Gọi $N(C)$ là tổng của $\delta(p)$ trên các điểm bội của $C$ không phải là điểm bội thường. Giả sử $p$ là một điểm như vậy, với $m = m_p(F) \ge 2$. Vậy $d \ge 2$, và $C$ không chứa đường thẳng nào. Ta tìm một phép biến đổi sao cho $N(D) < N(C)$ với đường cong mới $D$. Khi đó khẳng định suy ra bằng quy nạp.

*Các đường thẳng tổng quát.* Cho $q$ là một điểm của $\mathbb{P}^2$ với $\mu = m_q(F) \ge 0$. Ta khẳng định rằng mọi đường thẳng đi qua $q$, trừ hữu hạn đường, có hai tính chất sau. Chúng cắt $C$ bên ngoài $q$ tại $d - \mu$ điểm khác nhau, mỗi điểm với số giao $1$, và chúng không tiếp xúc với $C$ tại $q$. Lấy $q$ làm gốc tọa độ, $f = F(x, y, 1)$, và xét các đường thẳng $y = cx$. Theo @eq:blw-strict, $f(x, cx) = x^\mu f_1(x, c)$. Đa thức $f_1(x, y_1)$ bất khả quy: với $\mu \ge 1$ đây là @prop:blw-strict, và chứng minh cũng như vậy với $\mu = 0$. Nó có bậc $d - \mu$ theo $x$. Số này khác $0$, vì nếu không thì $f$ là một dạng và $C$ gồm các đường thẳng. Trong đặc số $0$ đa thức bất khả quy $f_1$ tách được trên $k(y_1)$, nên biệt thức của nó là một đa thức khác không theo $y_1$. Ta lấy $c$ không phải là không điểm của biệt thức, của $f_\mu(1, c)$ và của hệ số cao nhất $f_d(1, c)$. Khi đó đa thức $f_1(x, c)$ có $d - \mu$ nghiệm khác nhau, và không nghiệm nào bằng $0$.

*Các tọa độ.* Lấy $p = [0 : 0 : 1]$, và chọn hai đường thẳng đi qua $p$ tổng quát theo nghĩa này làm các đường thẳng $x = 0$ và $y = 0$. Chọn một điểm $p_1$ trên $y = 0$ không nằm trên $C$. Bây giờ lấy một đường thẳng đi qua $p_1$, tổng quát theo cùng nghĩa đó, và cắt đường thẳng $x = 0$ tại một điểm $p_2 \ne p$ ngoài $C$. Chỉ có hữu hạn đường thẳng đi qua $p_1$ bị loại. Chọn đường thẳng này làm $z = 0$. Vậy $C$ chứa $p = p_3$ nhưng không chứa $p_1$ và $p_2$. Mỗi đường thẳng tọa độ cắt $C$ bên ngoài $p$ tại các điểm khác nhau với số giao $1$: các đường thẳng $x = 0$ và $y = 0$ tại $d - m$ điểm, đường thẳng $z = 0$ tại $d$ điểm.

*Đường cong mới.* Ta dùng $\sigma$ và $\tau$ từ @prop:blw-cremona. Gọi $\widetilde{C} \subseteq G$ là biến đổi ngặt của $C$ đối với $\sigma$, và đặt $D = \tau(\widetilde{C})$. Đây là ảnh của $C$ qua $\kappa$. Đường cong $\widetilde{C}$ cũng là biến đổi ngặt của $D$ đối với $\tau$. Nó không cắt $E_1$ và $E_2$. Ánh xạ $\tau$ là một đẳng cấu bên ngoài các đường cong $L_1, L_2, L_3$, và nó co chúng thành ba điểm $p_1', p_2', p_3'$. Vậy $D$ có ba loại điểm.

Thứ nhất, các điểm ngoài $p_1', p_2', p_3'$ không đến từ $E_3$. Gần chúng $\kappa$ cho một đẳng cấu giữa $C$ và $D$. Vậy các điểm bội thường vẫn là điểm bội thường, và $\delta$ không thay đổi.

Thứ hai, các điểm của $\widetilde{C}$ trên $E_3$. Các điểm này nằm trên $p$, và chúng không thuộc $L_1$ hay $L_2$, vì $x = 0$ và $y = 0$ không tiếp xúc với $C$ tại $p$. Chúng không thuộc $L_3$, vì $L_3$ và $E_3$ rời nhau. Vậy $\tau$ là một đẳng cấu gần chúng. Theo @eq:blw-delta tổng các $\delta$ của chúng là $\delta(p) - m(m - 1)/2$.

Thứ ba, các điểm $p_i'$. Biến đổi ngặt $\widetilde{C}$ của $D$ cắt đường cong ngoại lệ $L_1$ trên $p_1'$ tại $d - m$ điểm mà $C$ có trên đường thẳng $x = 0$ ngoài $p$. Tại mỗi điểm đó số giao là $1$. Bội của $D$ tại $p_1'$ là tổng các số này (@thm:blw-classes), nên nó là $d - m$. Bội này bằng số các điểm nằm trên $p_1'$. Vậy theo @exr:blw-ordinary điểm $p_1'$ là một điểm bội thường hoặc một điểm trơn của $D$. Điều tương tự đúng với $p_2'$, và với $p_3'$ có $d$ điểm.

Tổng cộng $N(D) \le N(C) - m(m - 1)/2 < N(C)$.
:::

::: solution exr:blw-double-points
Cho một mặt có phương trình $h = 0$. Trong mỗi bản đồ của một phép nổ, ta thế vào $h$ rồi chia cho lũy thừa cao nhất của tọa độ của $E$, như trong @eq:blw-strict. Kết quả là phương trình của biến đổi ngặt. Thật vậy, mọi thành phần của tập không điểm của nó có số chiều $2$. Do đó một thành phần nằm trên tâm sẽ là toàn bộ mặt phẳng mà trên đó tọa độ của $E$ bằng $0$. Khi đó tọa độ này sẽ chia hết kết quả, nhưng ta đã chia cho lũy thừa cao nhất của nó.

1. Gọi $X_n$ là mặt $xy = z^{n + 1}$ với $n \ge 0$. Mặt $X_0$ đẳng cấu với một mặt phẳng. Với $n \ge 1$ điểm kỳ dị duy nhất là $0$, vì các đạo hàm $y$ và $x$ chỉ triệt tiêu khi $x = y = 0$, và khi đó $z = 0$. Gọi $A$ là đường thẳng $x = z = 0$ và $B$ là đường thẳng $y = z = 0$ trên $X_n$. Ta chứng minh hai khẳng định bằng quy nạp với $n \ge 1$. Các đường cong ngoại lệ lập thành một xích $C_1, \dots, C_n$ gồm các đường cong đẳng cấu với $\mathbb{P}^1$, và các đường cong cắt nhau thì có một điểm chung. Các biến đổi ngặt của $A$ và $B$ rời nhau, biến đổi ngặt của $A$ chỉ cắt $C_1$, và biến đổi ngặt của $B$ chỉ cắt $C_n$.

*Một phép nổ.* Trong bản đồ ứng với $x$ ta được $y_1 = x^{n - 1}z_1^{n + 1}$. Mặt này là một đồ thị, nên nó trơn. Bản đồ ứng với $y$ tương tự. Trong bản đồ ứng với $z$ ta được
$$ x_1y_1 = z^{n - 1} . $$
Theo @thm:blw-tangent-cone, với $n = 1$ tập $E$ là đường conic $xy = z^2$ trong $\mathbb{P}^2$, và với $n \ge 2$ nó là hợp của hai đường thẳng $E' = \{ x = 0 \}$ và $E'' = \{ y = 0 \}$ của $\mathbb{P}^2$. Các biến đổi ngặt của $A$ và $B$ cắt $E$ tại các điểm $[0 : 1 : 0]$ và $[1 : 0 : 0]$ và rời nhau.

*Trường hợp $n = 1$.* Mặt trong bản đồ ứng với $z$ là $x_1y_1 = 1$, và mặt này trơn. Đường conic $E$ đẳng cấu với $\mathbb{P}^1$ và chứa cả hai điểm. Đây là khẳng định với một chấm.

*Trường hợp $n \ge 2$.* Mặt trong bản đồ ứng với $z$ là $X_{n - 2}$. Trên mặt này $E'$ là đường thẳng $x_1 = z = 0$, và $E''$ là đường thẳng $y_1 = z = 0$. Đó là các đường thẳng $A$ và $B$ của $X_{n - 2}$. Với $n = 2$ mặt mới trơn, và hai đường cong $E'$ và $E''$ cắt nhau tại một điểm. Với $n \ge 3$ điểm kỳ dị duy nhất là gốc của bản đồ này. Theo giả thiết quy nạp phép giải kỳ dị của nó cho một xích $C_1, \dots, C_{n - 2}$. Biến đổi ngặt của $E'$ chỉ cắt $C_1$, biến đổi ngặt của $E''$ chỉ cắt $C_{n - 2}$, và hai biến đổi ngặt này rời nhau. Vậy $E', C_1, \dots, C_{n - 2}, E''$ là một xích gồm $n$ đường cong. Phép nổ một đường thẳng tại một điểm của nó đẳng cấu với đường thẳng đó (@chk:blw-point), nên $E'$ và $E''$ vẫn đẳng cấu với $\mathbb{P}^1$. Các điểm $[0 : 1 : 0] \in E'$ và $[1 : 0 : 0] \in E''$ không nằm trong bản đồ ứng với $z$. Vậy biến đổi ngặt của $A$ chỉ cắt $E'$, và biến đổi ngặt của $B$ chỉ cắt $E''$.

2. Cho $h = x^2 + yz(y + z)$. Tại một điểm kỳ dị $2x = 0$, nên $x = 0$ và $yz(y + z) = 0$. Đây là phương trình của ba đường thẳng khác nhau trong mặt phẳng $x = 0$, và mọi đạo hàm chỉ cùng triệt tiêu tại điểm chung $0$ của chúng. Phần thấp nhất của $h$ là $x^2$. Vậy $E$ là đường thẳng $x = 0$ của $\mathbb{P}^2$, và bản đồ ứng với $x$ không chứa điểm nào của nó. Trong bản đồ $x = yx_1$, $z = yz_1$ ta được
$$ x_1^2 + yz_1(1 + z_1) = 0 , $$
và $E$ là đường thẳng $x_1 = y = 0$. Trên $E$ các đạo hàm theo $x_1$ và theo $z_1$ bằng $0$, và đạo hàm theo $y$ là $z_1(1 + z_1)$. Vậy các điểm kỳ dị là $z_1 = 0$ và $z_1 = -1$. Theo tính đối xứng, bản đồ ứng với $z$ có các điểm kỳ dị $y_1 = 0$ và $y_1 = -1$, và điểm sau lại là $z_1 = -1$. Vậy có ba điểm kỳ dị trên $E$, mỗi điểm ứng với một trong các đường thẳng $y = 0$, $z = 0$ và $y + z = 0$.

Tại $z_1 = 0$ phần thấp nhất là $q = x_1^2 + yz_1$. Tại $z_1 = -1$ ta đặt $z_1 = -1 + w$ và được phần thấp nhất $x_1^2 - yw$. Điểm thứ ba giống như điểm thứ nhất. Trong mỗi trường hợp $q$ là một đường conic trơn. Ta nổ một điểm như vậy. Trong một bản đồ phương trình mới là $q(1, v, w) + x_1(\cdots) = 0$, hoặc cùng dạng đó với một tọa độ khác ở vị trí của $x_1$. Trên đường cong ngoại lệ, tức là đường conic $q = 0$, một đạo hàm của $q(1, v, w)$ khác $0$. Vậy mặt mới trơn ở đó, và đường cong ngoại lệ mới đẳng cấu với $\mathbb{P}^1$. Biến đổi ngặt của đường thẳng $E$ cắt đường conic tại một điểm, là hướng của $E$. Ba đường conic nằm trên các điểm khác nhau, nên chúng rời nhau. Sơ đồ có bốn chấm, và chấm của $E$ được nối với ba chấm kia.
:::

::: solution exr:blw-compute
Đa thức $x^b + 1$ có $b$ nghiệm đơn. Vậy $y^a - (x^b + 1)$ bất khả quy theo tiêu chuẩn Eisenstein trong $k[x][y]$, và đường cong afin trơn. Nếu $\lvert a - b \rvert \le 1$ thì đường cong xạ ảnh cũng trơn ở vô cực. Nếu $b \ge a + 2$ thì điểm kỳ dị duy nhất là $[0 : 1 : 0]$ với phương trình $z^{b - a} = x^b + z^b$. Nếu $a \ge b + 2$ thì đó là $[1 : 0 : 0]$ với phương trình $y^a = z^{a - b} + z^a$. Chương trình tìm được các số sau. Với $a = 1$ hoặc $b = 1$ giống là $0$.

| $a$ | $b = 2$ | $b = 3$ | $b = 4$ | $b = 5$ | $b = 6$ | $b = 7$ |
| --- | --- | --- | --- | --- | --- | --- |
| $2$ | $0$ | $1$ | $1$ | $2$ | $2$ | $3$ |
| $3$ | $1$ | $1$ | $3$ | $4$ | $4$ | $6$ |
| $4$ | $1$ | $3$ | $3$ | $6$ | $7$ | $9$ |
| $5$ | $2$ | $4$ | $6$ | $6$ | $10$ | $12$ |
| $6$ | $2$ | $4$ | $7$ | $10$ | $10$ | $15$ |
| $7$ | $3$ | $6$ | $9$ | $12$ | $15$ | $15$ |

*Công thức.* Gọi $C$ là mô hình trơn, và đặt $e = \gcd(a, b)$, $a = ea'$, $b = eb'$. Hàm $x : C \to \mathbb{P}^1$ có bậc $a$. Trên một nghiệm của $x^b + 1$ ta có $a \operatorname{ord}_P y = e_P$. Vậy có một điểm, với chỉ số phân nhánh $a$. Trên các điểm khác của $k$ có $a$ giá trị khác nhau của $y$, và chỉ số là $1$. Cho $P$ là một điểm nằm trên $\infty$. Khi đó $a \operatorname{ord}_P y = -be_P$, nên $a'$ chia hết $e_P$, và có nhiều nhất $e$ điểm nằm trên $\infty$. Hàm $w = y^{a'}/x^{b'}$ thỏa mãn $w^e = 1 + x^{-b}$, nên $w(P)$ là một căn bậc $e$ của đơn vị. Các tự đẳng cấu $y \mapsto \varepsilon y$ với $\varepsilon^a = 1$ nhân $w$ với $\varepsilon^{a'}$, và các số này là mọi căn bậc $e$ của đơn vị. Vậy cả $e$ giá trị đều xuất hiện. Do đó có đúng $e$ điểm nằm trên $\infty$, mỗi điểm có chỉ số $a'$. Công thức Riemann và Hurwitz cho
$$ 2g - 2 = -2a + b(a - 1) + (a - e) , \qquad g = \frac{(a - 1)(b - 1) + 1 - \gcd(a, b)}{2} . $$
Công thức này khớp với bảng.
:::

::: solution exr:blw-lean
Khẳng định thứ nhất là một đồng nhất thức trong một vành giao hoán. Trong khẳng định thứ hai, hai phương trình chỉ khác nhau một nhân tử $x^2$ sau khi ta khử mẫu.

```lean
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

example {R : Type*} [CommRing R] (x s : R) :
    (x * s) ^ 2 - x ^ 3 - x ^ 2 = x ^ 2 * (s ^ 2 - x - 1) := by
  ring

example {k : Type*} [Field k] {x y : k} (hx : x ≠ 0) :
    y ^ 2 = x ^ 3 + x ^ 2 ↔ (y / x) ^ 2 = x + 1 := by
  rw [div_pow, div_eq_iff (pow_ne_zero 2 hx)]
  constructor <;> intro h <;> linear_combination h
```
:::
