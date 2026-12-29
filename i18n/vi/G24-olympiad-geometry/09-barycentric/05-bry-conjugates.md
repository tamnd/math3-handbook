---
title: "Tiếp tuyến và điểm liên hợp đẳng giác"
source: content/G24-olympiad-geometry/09-barycentric/05-bry-conjugates.md
source_hash: "787123bf"
translator: agent
reviewed_by: ""
---

Phương trình của đường tròn ngoại tiếp, $a^2 yz + b^2 zx + c^2 xy = 0$, không có phần bậc nhất. Vì vậy ta dễ dàng tìm được các tiếp tuyến tại các đỉnh. Phương trình này cũng giải thích một kết quả của Chương 7: một điểm nằm ngoài các đường thẳng chứa cạnh không có điểm liên hợp đẳng giác khi và chỉ khi nó nằm trên đường tròn ngoại tiếp.

::: example ex:bry-tangents (Tiếp tuyến tại các đỉnh)
Chỉ ra rằng tiếp tuyến tại $A$ của đường tròn ngoại tiếp $\Gamma$ có phương trình $c^2 y + b^2 z = 0$. Sau đó tìm giao điểm của hai tiếp tuyến tại $B$ và $C$.
:::

*Từ hình vẽ đến ý tưởng.* Tiếp tuyến tại $A$ là đường thẳng đi qua $A$ và chỉ cắt $\Gamma$ tại $A$ (@def:cir-tangent). Phương trình của một đường thẳng đi qua $A = (1 : 0 : 0)$ không có số hạng chứa $x$. Nếu ta chọn đúng đường thẳng thì trên đường thẳng đó, các số hạng chứa $x$ trong phương trình của $\Gamma$ triệt tiêu.

::: proof
Đường thẳng $c^2 y + b^2 z = 0$ đi qua $A$. Các điểm của nó có $y = b^2 k$ và $z = -c^2 k$ với một số $k$ nào đó. Phương trình của $\Gamma$ trở thành $-a^2 b^2 c^2 k^2 + x(-b^2 c^2 k + c^2 b^2 k) = -a^2 b^2 c^2 k^2 = 0$. Vậy $k = 0$, và đường thẳng chỉ cắt $\Gamma$ tại $A$. Đó là tiếp tuyến tại $A$.

Tương tự, hai tiếp tuyến tại $B$ và $C$ có phương trình lần lượt là $c^2 x + a^2 z = 0$ và $b^2 x + a^2 y = 0$. Với hai đường thẳng này, $\mathbf{w} = (-a^4, a^2 b^2, a^2 c^2)$ có tổng $2a^2 S_A$. Nếu $\angle A \ne 90^\circ$ thì tổng này khác $0$, và theo @prop:bry-parallel, hai tiếp tuyến cắt nhau tại
$$ T_A = (-a^2 : b^2 : c^2) . $$
Nếu $\angle A = 90^\circ$ thì tổng bằng $0$ và hai tiếp tuyến song song.
:::

## Điểm liên hợp đẳng giác

Cho $P = (p : q : r)$. Theo @eq:bry-foot, nếu $q + r \ne 0$ thì đường thẳng $AP$ cắt $BC$ tại $(0 : q : r)$. Mệnh đề sau cho thấy nếu $b^2 r + c^2 q \ne 0$ thì đường đẳng giác của $AP$ (@def:lgt-isogonal) cắt $BC$ tại $(0 : b^2 r : c^2 q)$, và tỉ số mới trên $BC$ bằng $c^2/b^2$ nhân với nghịch đảo của tỉ số cũ.

::: proposition prop:bry-isogonal (Điểm liên hợp đẳng giác) {lean="none: G24 không viết Lean; điểm liên hợp đẳng giác không có trong Mathlib"}
Cho $P = (p : q : r)$ là một điểm nằm ngoài các đường thẳng chứa cạnh, nên $p$, $q$, $r$ đều khác $0$. Đường đẳng giác của $AP$ tại $A$ có phương trình $c^2 q\, y = b^2 r\, z$. Đặt
$$ \mathbf{t} = (a^2 qr ,\; b^2 rp ,\; c^2 pq) = pqr \Bigl( \frac{a^2}{p} ,\; \frac{b^2}{q} ,\; \frac{c^2}{r} \Bigr) . $$

(a) Nếu $P$ không nằm trên đường tròn ngoại tiếp $\Gamma$ thì tổng của $\mathbf{t}$ khác $0$, và $P^* = (a^2/p : b^2/q : c^2/r)$ là điểm liên hợp đẳng giác của $P$.

(b) Nếu $P$ nằm trên $\Gamma$ thì tổng của $\mathbf{t}$ bằng $0$, và $\mathbf{t}$ là một vectơ dịch chuyển dọc theo cả ba đường đẳng giác; ba đường này song song với nhau.
:::

::: proof
Với một điểm $X = (x, y, z)$ viết bằng tọa độ chuẩn hóa, gọi $\delta_c(X)$ là khoảng cách đại số từ $X$ đến $AB$, dương ở phía chứa $C$. Định nghĩa $\delta_b(X)$ theo cùng cách đó, với $AC$ và $B$. Từ các diện tích trong @thm:bry-areas và quy tắc về dấu trong @sec:bry-areas, ta có
$$ \delta_c(X) = \frac{2K z}{c} , \qquad \delta_b(X) = \frac{2K y}{b} . $$
Gọi $\varphi$ là phép đối xứng qua đường phân giác của góc $A$. Phép đối xứng này biến đường thẳng $AB$ thành $AC$. Tâm đường tròn nội tiếp $I$ nằm trên đường phân giác, nên $\varphi(I) = I$. Điểm $I$ nằm bên trong tam giác (@thm:ctr-incentre), nên nó nằm cùng phía với $C$ đối với $AB$ và cùng phía với $B$ đối với $AC$. Vậy $\varphi$ biến nửa mặt phẳng bờ $AB$ chứa $C$ thành nửa mặt phẳng bờ $AC$ chứa $B$. Vì $\varphi$ bảo toàn khoảng cách, $\delta_b(\varphi X) = \delta_c(X)$ và $\delta_c(\varphi X) = \delta_b(X)$.

Đường thẳng $AP$ có phương trình $ry - qz = 0$, tức là $r b\, \delta_b - q c\, \delta_c = 0$. Một điểm $X$ nằm trên ảnh đối xứng của đường thẳng này khi và chỉ khi $\varphi X$ nằm trên $AP$, tức là khi và chỉ khi $r b\, \delta_c(X) = q c\, \delta_b(X)$. Theo hai công thức trên, đẳng thức này là $c^2 q\, y = b^2 r\, z$.

Bộ ba $\mathbf{t}$ thỏa mãn phương trình này, vì cả hai vế đều trở thành $b^2 c^2 pqr$. Tương tự, nó thỏa mãn phương trình của các đường đẳng giác tại $B$ và $C$. Tổng của $\mathbf{t}$ là $a^2 qr + b^2 rp + c^2 pq$, và tổng này bằng $0$ khi và chỉ khi $P$ nằm trên $\Gamma$ (@cor:bry-circles-named (a)).

(a) Điểm $\mathbf{t}$ nằm trên cả ba đường đẳng giác. Đường đẳng giác tại $A$ không chứa $B$, vì $c^2 q \ne 0$. Vậy hai đường đẳng giác tại $A$ và $B$ khác nhau, và điểm chung $P^*$ của chúng trong @thm:lgt-isogonal (a) là điểm có bộ ba $\mathbf{t}$.

(b) Bây giờ $\mathbf{t}$ là một vectơ dịch chuyển khác $\mathbf{0}$, và nó dọc theo từng đường trong ba đường thẳng này (@sec:bry-lines). Vậy ba đường thẳng đều song song với $\mathbf{t}$, đúng như @thm:lgt-isogonal (b) khẳng định.
:::

Từ bảng của @prop:bry-centres, ta có ba ví dụ. Với $I = (a : b : c)$ ta được $I^* = (a : b : c)$, nên $I^* = I$. Với trọng tâm, ta được $G^* = (a^2 : b^2 : c^2)$, điểm Lemoine. Nếu tam giác không có góc vuông thì $H = (1/S_A : 1/S_B : 1/S_C)$, và $H^* = (a^2 S_A : b^2 S_B : c^2 S_C) = O$.

## Đường tròn nội tiếp và đường tròn chín điểm

Trong @cor:bry-circles-named, có hai đường tròn mà phương tích của các đỉnh có dạng đơn giản, nên từ @cor:bry-radical-axis, ta tìm được ngay trục đẳng phương của chúng.

::: proposition prop:bry-incircle-nine-point (Đường tròn nội tiếp và đường tròn chín điểm) {lean="none: G24 không viết Lean; Mathlib có đường tròn chín điểm, nhưng không có trục đẳng phương này"}
Nếu tam giác $ABC$ không đều thì đường tròn nội tiếp và đường tròn chín điểm có tâm khác nhau, và trục đẳng phương của chúng có phương trình
$$ (a - b)(a - c)\, x + (b - c)(b - a)\, y + (c - a)(c - b)\, z = 0 . $$
Nếu tam giác $ABC$ đều thì hai đường tròn trùng nhau.
:::

::: proof
Ta có $4(s - a)^2 = (b + c - a)^2 = a^2 + b^2 + c^2 + 2bc - 2ab - 2ac$. Vậy
$$ (s - a)^2 - \tfrac14 (b^2 + c^2 - a^2) = \tfrac12 (a^2 - ab - ac + bc) = \tfrac12 (a - b)(a - c) . $$
Theo @thm:bry-circle (a), với một điểm $P$ viết bằng tọa độ chuẩn hóa, phương tích của $P$ đối với đường tròn nội tiếp trừ đi phương tích của $P$ đối với đường tròn chín điểm bằng $\tfrac12 f(P)$. Ở đây $f(P)$ là vế trái của phương trình trong mệnh đề.

Nếu tam giác đều thì cả ba hệ số bằng $0$. Các đỉnh có cùng phương tích đối với hai đường tròn, nên hai đường tròn có cùng phương trình và cùng các điểm. Nếu tam giác không đều thì tổng của các hệ số là $a^2 + b^2 + c^2 - ab - bc - ca = \tfrac12 \bigl( (a - b)^2 + (b - c)^2 + (c - a)^2 \bigr) > 0$. Với cạnh có độ dài ở giữa, chẳng hạn $b$ với $a \le b \le c$, hệ số $(b - c)(b - a)$ không dương. Nếu ba hệ số bằng nhau thì tổng của chúng là $3(b - c)(b - a) \le 0$, mâu thuẫn. Vậy chúng không đồng thời bằng nhau, và $f$ không phải là hàm hằng.

Nếu hai đường tròn có cùng tâm $Q$, với các bán kính $\rho$ và $\rho'$, thì hiệu của hai phương tích là hằng số $\rho'^2 - \rho^2$ (@def:cir-power). Vậy hai tâm khác nhau, và theo @cor:bry-radical-axis, trục đẳng phương có phương trình $f(P) = 0$.
:::

Công thức cũng đúng với tam giác cân. Mệnh đề không cho ta biết điều gì về vị trí tương đối của hai đường tròn. Ta sẽ trở lại với chúng trong Chương 12.

::: check chk:bry-conjugates
1. Tìm điểm liên hợp đẳng giác của điểm Gergonne.
2. Tiếp tuyến của $\Gamma$ tại $A$ cắt đường thẳng $BC$ tại điểm nào? Khi nào không có điểm như vậy?
3. Cho $b = c \ne a$. Trục đẳng phương của đường tròn nội tiếp và đường tròn chín điểm là đường thẳng nào? Hãy giải thích bằng tiếp điểm của đường tròn nội tiếp trên $BC$.
:::
