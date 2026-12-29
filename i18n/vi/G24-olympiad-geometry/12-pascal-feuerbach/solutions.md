---
title: "Lời giải"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/solutions.md
source_hash: "b3351080"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pbf-pascal
1. Không. Trong @fig:pbf-opening, hai đường thẳng này khác nhau. Chúng có một điểm chung, vì hai đường thẳng $CD$ và $FA$ của hình thứ nhất là hai cạnh đối nhau $AB$ và $DE$ của hình thứ hai.
2. Ở bước chính. Phép phối cảnh từ $D$ đến đường thẳng $AB$ cần $D \notin AB$, và phần chứng minh $U \ne X$ cũng cần điều này: một điểm chung $U = X$ sẽ là $D$.
3. Lục giác $BBCDDA$. Các cặp cạnh đối nhau của nó là $t_B$ và $t_D$, $BC$ và $DA$, $CD$ và $AB$. Ta cần $t_B \nparallel t_D$, tức là $BD$ không phải là đường kính.
4. Điểm $O$, hoặc $\infty$ khi $\ell_0 \parallel m_0$.
:::

::: answer chk:pbf-brianchon
1. Hai tiếp tuyến kề nhau $a$ và $b$ không song song, nên $A$ và $B$ không phải là hai đầu mút của một đường kính.
2. Tại $O$. Các cạnh đối nhau của lục giác $ABCDEF$ song song, nên đây là trường hợp (c).
3. Ở đẳng thức $f(I) = 0$. Điểm $I$ cách mỗi cạnh một khoảng $r$, và $\lvert AB \rvert + \lvert CD \rvert = \lvert BC \rvert + \lvert DA \rvert$ nhờ các đoạn tiếp tuyến bằng nhau. Phần (b) lại dùng việc $I$ nằm trên các đường phân giác.
4. Đường thẳng $AC$ là một trục đối xứng, nên trung điểm $N$ của $BD$ nằm trên $AC$. Hình cánh diều này không phải là hình bình hành, nên $M \ne N$, và đường thẳng Newton là $AC$. Tâm $I$ là giao điểm của đường phân giác của góc $B$ với $AC$.
:::

::: answer chk:pbf-feuerbach
1. $\delta = \tfrac12 \lvert 15 - 13 \rvert = 1$. Với $K = 84$ và $s = 21$, $R = abc/(4K) = 65/8$, $r = K/s = 4$ và $r_a = K/(s - a) = 12$. Vậy $\lvert NI \rvert = \tfrac{65}{16} - 4 = \tfrac{1}{16}$ và $\lvert NI_a \rvert = \tfrac{65}{16} + 12 = \tfrac{257}{16}$.
2. Cả bốn bước trước trường hợp $b = c$. Ở đây $\delta = 0$, nên không có phép nghịch đảo, và $H_a = D = M$.
3. Ở bước “Tiếp xúc trong hay tiếp xúc ngoài”. Điều kiện này cho $\operatorname{pow}(D, \nu) < 0$, nên điểm $D$ của $\omega$ nằm bên trong $\nu$.
4. Điểm $T$ nằm trên $t$, ảnh của $\nu$, và theo @thm:ivc-line-circle (c), tâm $M$ không nằm trên đường thẳng này.
:::

::: answer chk:pbf-coordinates
1. Cả ba tọa độ dương, nên điểm này nằm bên trong tam giác.
2. Mỗi số hạng $(s - a)(b - c)^2$ bằng $0$ hoặc dương. Nếu có một hiệu của hai cạnh khác $0$ thì có ít nhất hai hiệu khác $0$. Vậy với một tam giác không đều, tổng này dương.
3. Ở bước “Ký hiệu mới”: $\alpha$, $\beta$, $\gamma$ khác $0$, và phương trình của $L$ có phép chia cho chúng. Trường hợp hai cạnh bằng nhau được xét trước.
:::

::: answer chk:pbf-olympiad
1. Theo (i), điểm $X$ nằm trên đường thẳng $ED$. Ba điểm $E$, $D$, $B$ của $\Gamma_2$ không nằm trên một đường thẳng, nên $B$ không nằm trên $ED$, và $X \ne B$. Lời giải thứ hai cần có đường thẳng $FX$. Theo (iv), đường thẳng $EF$ là $EB$, nên $F$ không nằm trên $ED$, và $X \ne F$.
2. Cả ba lời giải đều dùng (vii), mà (vii) dùng thứ tự của $A$, $E$, $D$, $M$, $B$ trên $\Gamma_2$. Lời giải thứ nhất còn dùng việc $F$ nằm giữa $B$ và $E$, lời giải thứ hai dùng (vii) để loại trừ trường hợp ba tâm thẳng hàng, và lời giải thứ ba dùng (vii) để loại trừ phép tịnh tiến.
3. Nếu hai đường thẳng này song song thì theo @cor:pbf-pascal-tangent (b), $AS' \parallel BS$, nên $\angle AS'B = 90^\circ$. Khi đó $AB$ là một đường kính của $\Omega$, và góc tại $C$ vuông. Nhưng tam giác này nhọn.
:::

## Lời giải các bài tập

::: solution exr:pbf-menelaus
Đặt $X = AB \cap DE$, $Y = BC \cap EF$, $Z = CD \cap FA$. Như trong bước đầu tiên của chứng minh @thm:pbf-pascal, $P$, $Q$, $R$ không nằm trên $\Gamma$. Vậy không có điểm nào trong sáu điểm là đỉnh của $PQR$. Ngoài ra $X$ khác $P$ và khác $R$. Chẳng hạn, nếu $X = P$ thì $X$ nằm trên $CD$ và $DE$, nên $X = D$ theo (P1), vô lý. Tương tự, $Y$ và $Z$ không phải là đỉnh.

Đường thẳng $DE$ cắt $QR$, $RP$, $PQ$ lần lượt tại $E$, $X$, $D$. Đường thẳng $BC$ cắt chúng lần lượt tại $Y$, $B$, $C$, và đường thẳng $FA$ lần lượt tại $F$, $A$, $Z$. Theo @thm:cev-menelaus (a) cho $PQR$,
$$ \frac{\overline{QE}}{\overline{ER}} \cdot \frac{\overline{RX}}{\overline{XP}} \cdot \frac{\overline{PD}}{\overline{DQ}} = -1 , \qquad \frac{\overline{QY}}{\overline{YR}} \cdot \frac{\overline{RB}}{\overline{BP}} \cdot \frac{\overline{PC}}{\overline{CQ}} = -1 , \qquad \frac{\overline{QF}}{\overline{FR}} \cdot \frac{\overline{RA}}{\overline{AP}} \cdot \frac{\overline{PZ}}{\overline{ZQ}} = -1 . $$
Nhân ba đẳng thức với nhau. Sáu mẫu số đổi dấu khi ta viết chúng từ đỉnh, chẳng hạn $\overline{BP} = -\overline{PB}$. Các thừa số tại $P$ cho $\overline{PC} \cdot \overline{PD} / (\overline{PA} \cdot \overline{PB}) = 1$ theo @prop:rax-power. Tương tự, các thừa số tại $Q$ và tại $R$ cho $1$. Vậy
$$ \frac{\overline{QY}}{\overline{YR}} \cdot \frac{\overline{RX}}{\overline{XP}} \cdot \frac{\overline{PZ}}{\overline{ZQ}} = -1 , $$
và theo @thm:cev-menelaus (a), $X$, $Y$, $Z$ nằm trên một đường thẳng. Chúng khác nhau theo bước đầu tiên của chứng minh @thm:pbf-pascal.
:::

::: solution exr:pbf-three-tangents
Tiếp tuyến tại $A$ song song với $BC$ khi và chỉ khi $OA \perp BC$, tức là $b = c$. Vậy $X$ tồn tại. Điểm này khác $A$, nên nó nằm bên ngoài $\Gamma$, và theo @prop:rax-power, $\overline{XB} \cdot \overline{XC} = \lvert XA \rvert^2 > 0$. Do đó $X$ không nằm giữa $B$ và $C$. Hai tam giác $XAB$ và $XCA$ có chung góc tại $X$ và $\lvert XA \rvert / \lvert XB \rvert = \lvert XC \rvert / \lvert XA \rvert$, nên chúng đồng dạng (c.g.c). Do đó $c/b = \lvert XA \rvert / \lvert XC \rvert$, và
$$ \frac{\lvert XB \rvert}{\lvert XC \rvert} = \frac{\lvert XB \rvert \lvert XC \rvert}{\lvert XC \rvert^2} = \frac{\lvert XA \rvert^2}{\lvert XC \rvert^2} = \frac{c^2}{b^2} . $$
Giả sử các tiếp tuyến tại $B$ và $C$ lần lượt cắt $CA$ và $AB$ tại $Y$ và $Z$. Tương tự, $\overline{BX}/\overline{XC} = -c^2/b^2$, $\overline{CY}/\overline{YA} = -a^2/c^2$ và $\overline{AZ}/\overline{ZB} = -b^2/a^2$. Tích của chúng là $-1$, và không có điểm nào là đỉnh, nên theo @thm:cev-menelaus (a), $X$, $Y$, $Z$ nằm trên một đường thẳng.
:::

::: solution exr:pbf-conic
Nếu $x^2 + y^2 = p^2$ thì điểm $\varphi(x, y) = (x, qy/p)$ thỏa mãn $x^2/p^2 + (qy/p)^2/q^2 = 1$. Ánh xạ $\varphi$ là tuyến tính và có ánh xạ ngược $(x, y) \mapsto (x, py/q)$. Vậy nó biến đường tròn thành toàn bộ đường elip, biến đường thẳng thành đường thẳng, biến các đường thẳng song song thành các đường thẳng song song, và biến giao điểm thành giao điểm. Lấy sáu điểm khác nhau của đường elip. Ảnh của chúng qua ánh xạ ngược là sáu điểm khác nhau của đường tròn, các cạnh ứng với các cạnh, và các cặp cạnh đối nhau ứng với các cặp cạnh đối nhau. Áp dụng @thm:pbf-pascal cho đường tròn, rồi lấy ảnh của kết quả qua $\varphi$.
:::

::: solution exr:pbf-polar-pascal
Đường thẳng $AB$ không đi qua $O$, nên $AB$ không phải là đường kính, và $t_A \nparallel t_B$. Tương tự, $t_C \nparallel t_D$. Áp dụng @ex:pbf-tangents cho các điểm $A$, $C$, $B$, $D$ theo thứ tự này. Ví dụ đó cần $AC \nparallel BD$, $CB \nparallel DA$ và $t_A \nparallel t_B$, và cho ta $X \ne Y$ và $U \in XY$. Áp dụng ví dụ đó cho $C$, $A$, $D$, $B$, ta được $V \in XY$.

Điểm $U$ nằm bên ngoài $\omega$, và theo @prop:plh-la-hire (c), đường đối cực của nó là $AB$. Điểm $P \ne O$ nằm trên $AB$, nên theo @prop:plh-la-hire (b), $U$ nằm trên đường đối cực của $P$. Tương tự, $V$ nằm trên đường đối cực của $P$. Hai đường đối cực $AB$ và $CD$ của $U$ và $V$ khác nhau, nên $U \ne V$, và đường đối cực của $P$ là $UV = XY$.
:::

::: solution exr:pbf-four-tangents
Các tiếp điểm nằm bên trong bốn cạnh, nên chúng khác nhau. Theo @cor:pbf-circumscribed, $LN$ và $KM$ cắt nhau tại một điểm $Y$. Áp dụng @ex:pbf-tangents cho $K$, $L$, $N$, $M$ theo thứ tự này. Ở đây $KL$ và $NM$ cắt nhau tại $X$, $LN$ và $MK$ cắt nhau tại $Y$, và $t_K$ và $t_N$ cắt nhau tại $A$. Vậy $X \ne Y$ và $A \in XY$. Áp dụng ví dụ đó cho $L$, $K$, $M$, $N$. Ở đây $t_L$ và $t_M$ cắt nhau tại $C$, nên $C \in XY$. Vì $A \ne C$ nên đường thẳng $XY$ là $AC$, và $X$ nằm trên $AC$.
:::

::: solution exr:pbf-distance
(a) Đặt $p = a + b + c$, $q = ab + bc + ca$ và $e = abc$. Khi đó $a^3 + b^3 + c^3 = p^3 - 3pq + 3e$, và tổng của sáu số hạng dạng $a^2 b$ là $pq - 3e$. Vậy vế trái là $p^3 - 3pq + 3e - (pq - 3e) + 3e = p^3 - 4pq + 9e$. Với $s = \tfrac12 p$, $(s - a)(s - b)(s - c) = s^3 - ps^2 + qs - e = -\tfrac18 p^3 + \tfrac12 pq - e$. Vậy vế phải cũng là $p^3 - 4pq + 9e$.

(b) Theo chứng minh của @prop:bry-incircle-nine-point, $\operatorname{pow}(P, \omega) - \operatorname{pow}(P, \nu) = \tfrac12 f(P)$ với một điểm $P$ viết bằng tọa độ chuẩn hóa. Theo @prop:tcc-exradius (c) và $K = \tfrac12 ab \sin C$ với $\sin C = c/(2R)$ (@prop:law-area, @thm:law-sines-circle), $abc = 4RK = 4Rrs$. Theo công thức Heron, $(s - a)(s - b)(s - c) = K^2/s = r^2 s$. Theo (a),
$$ f(I) = \frac{4Rrs - 8r^2 s}{2s} = 2r(R - 2r) . $$
Vậy $\operatorname{pow}(I, \nu) = -r^2 - r(R - 2r) = r^2 - Rr$. Khi đó $\lvert NI \rvert^2 = \tfrac14 R^2 - Rr + r^2 = (\tfrac12 R - r)^2$, và từ $R \ge 2r$ (@thm:tcc-euler-relation (c)), ta được $\lvert NI \rvert = \tfrac12 R - r$.

(c) Theo @cor:bry-circles-named (c), các phương tích đối với $\nu$ là $\tfrac14 (b^2 + c^2 - a^2)$, $\tfrac14 (c^2 + a^2 - b^2)$, $\tfrac14 (a^2 + b^2 - c^2)$. Lấy các phương tích đối với $\omega_a$ trừ đi các số này, ta được $\tfrac12 (a + b)(a + c)$, $\tfrac12 (b - c)(b + a)$, $\tfrac12 (c - b)(c + a)$. Đây là một nửa các hệ số của $f$ với $-a$ thay cho $a$. Gọi dạng mới này là $g$. Tại $I_a = \tfrac{1}{2(s - a)} (-a, b, c)$, từ (a) với $-a$ thay cho $a$, ta được
$$ g(I_a) = \frac{-abc - 8s(s - b)(s - c)}{2(s - a)} , $$
vì $s$ trở thành $s - a$, và $s - a$, $s - b$, $s - c$ lần lượt trở thành $s$, $-(s - c)$, $-(s - b)$. Ta có $K = r_a(s - a)$, nên $abc = 4R r_a (s - a)$ và $s(s - b)(s - c) = K^2/(s - a) = r_a^2 (s - a)$. Vậy $g(I_a) = -2r_a(R + 2r_a)$, và $\operatorname{pow}(I_a, \nu) = -r_a^2 + r_a(R + 2r_a) = r_a^2 + Rr_a$. Do đó $\lvert NI_a \rvert^2 = (\tfrac12 R + r_a)^2$.
:::

::: solution exr:pbf-four-points
Ở đây $s = 21$, và $s - a$, $s - b$, $s - c$ lần lượt là $7$, $6$, $8$. Từ công thức của @sec:pbf-coordinates, ta được $F_a = (84 : -5832 : -5046) = (14 : -972 : -841)$. Cùng chứng minh đó, với $-b$ thay cho $b$ hoặc $-c$ thay cho $c$, cho kết quả
$$ F_b = \bigl( -(s - c)(b + c)^2 : s(c - a)^2 : -(s - a)(a + b)^2 \bigr) = (-896 : 3 : -841) , $$
$$ F_c = \bigl( -(s - b)(b + c)^2 : -(s - a)(c + a)^2 : s(a - b)^2 \bigr) = (-224 : -243 : 1) . $$
Với $F = (14 : 3 : 4)$, ta dùng $S_A = 99$, $S_B = 70$, $S_C = 126$, nên $(u, v, w) = (\tfrac{99}{2}, 35, 63)$ theo @cor:bry-circles-named (c). Khi đó $a^2 yz + b^2 zx + c^2 xy = 2352 + 12600 + 7098 = 22050$ và $(ux + vy + wz)(x + y + z) = 1050 \cdot 21 = 22050$, nên @eq:bry-circle đúng. Chỉ có $F$ nằm bên trong tam giác: các tọa độ của nó cùng dấu, còn mỗi điểm trong ba điểm kia có cả tọa độ dương và tọa độ âm.
:::

::: solution exr:pbf-simson
Lấy $O$ làm gốc tọa độ. Theo @thm:tcc-nine-point, $N = \tfrac12 H$ và $\lvert NF \rvert = \tfrac12 R$. Vậy $\lvert P \rvert = \lvert 2F - H \rvert = 2 \lvert F - N \rvert = R$, và $P$ nằm trên $\Gamma$. Nếu $P$ không phải là đỉnh thì theo @prop:tcc-simson-midpoint, đường thẳng Simson của nó đi qua trung điểm của $PH$, và trung điểm này là $F$. Chứng minh chỉ dùng $F \in \nu$, nên nó cũng đúng với $F_a$.
:::

::: solution exr:pbf-pappus-ratios
Gọi $u$ và $v$ lần lượt là vectơ chỉ phương của hai đường thẳng, và lấy $O$ làm gốc tọa độ. Viết $A = \alpha u$, $C = \gamma u$, $E = \varepsilon u$ và $B = \beta v$, $D = \delta v$, $F = \varphi v$, với các số khác $0$. Hai vectơ $xu + yv$ và $x'u + y'v$ song song khi và chỉ khi $xy' = x'y$. Ta có $B - A = -\alpha u + \beta v$ và $E - D = \varepsilon u - \delta v$, nên $AB \parallel DE$ khi và chỉ khi $\alpha\delta = \beta\varepsilon$. Đây là đẳng thức giữa các tỉ số $\overline{OA}/\overline{OE} = \overline{OB}/\overline{OD}$. Tương tự, từ $BC \parallel EF$ ta được $\gamma\varphi = \beta\varepsilon$. Vậy $\gamma\varphi = \alpha\delta$, và điều này có nghĩa là $CD \parallel FA$.
:::

::: solution exr:pbf-ruler-tangent
Vẽ $AB$ và $DE$, chúng cắt nhau tại $X$. Vẽ $BC$ và $EA$, chúng cắt nhau tại $Y$. Vẽ $XY$ và $CD$, chúng cắt nhau tại $Z$. Tiếp tuyến tại $A$ là đường thẳng $AZ$.

Chứng minh: lục giác $AABCDE$ có các cạnh $t_A$, $AB$, $BC$, $CD$, $DE$, $EA$, và các cặp cạnh đối nhau của nó là $t_A$ và $CD$, $AB$ và $DE$, $BC$ và $EA$. Nếu $t_A \parallel CD$ thì theo @cor:pbf-pascal-tangent (b), $XY \parallel CD$, vô lý. Vậy theo @cor:pbf-pascal-tangent (a), $X$, $Y$ và $t_A \cap CD$ nằm trên một đường thẳng. Đường thẳng $XY$ khác $CD$, vì nếu $X \in CD$ thì $X = D$ theo (P1), vô lý. Vậy $t_A \cap CD = Z$, và $Z \ne A$ vì $A \notin CD$. Cách dựng cần $AB \nparallel DE$, $BC \nparallel EA$ và $XY \nparallel CD$. Nếu một trong các điều kiện này không đúng, hãy đặt các tên $B$, $C$, $D$, $E$ cho bốn điểm theo một thứ tự khác.
:::

::: solution exr:pbf-incentre-line
Điểm $B_1$ là điểm chính giữa của cung $CA$ không chứa $B$, và $C_1$ là điểm chính giữa của cung $AB$ không chứa $C$. Vậy sáu điểm $C$, $C_1$, $P$, $B_1$, $B$, $A$ khác nhau. Lấy lục giác $CC_1PB_1BA$. Hai cạnh đối nhau $CC_1$ và $B_1B$ của nó là các đường phân giác kẻ từ $C$ và $B$, và chúng cắt nhau tại $I$. Hai cạnh $C_1P$ và $BA$ cắt nhau tại $X$, và $PB_1$ và $AC$ cắt nhau tại $Y$. Theo @thm:pbf-pascal (a), $I$, $X$, $Y$ nằm trên một đường thẳng.
:::

::: solution exr:pbf-common-tangent
Theo @prop:pbf-feuerbach-coordinates, tiếp tuyến chung tại $F$ là trục đẳng phương $L$ của @prop:bry-incircle-nine-point. Một điểm với $x = 0$ nằm trên $L$ khi và chỉ khi $(b - c) \bigl( (b - a) y - (c - a) z \bigr) = 0$, tức là $(b - a) y = (c - a) z$. Nếu $b + c \ne 2a$ thì bộ ba $(0 : c - a : b - a)$ có tổng khác $0$, và nó là giao điểm cần tìm. Nếu $b + c = 2a$ thì $c - a = -(b - a)$. Khi đó một điểm của $L$ với $x = 0$, viết bằng tọa độ chuẩn hóa, thỏa mãn $(b - a)(y + z) = 0$, vô lý. Vậy $L$ không cắt $BC$, và $L \parallel BC$.

Với $a = 14$, $b = 15$, $c = 13$, ta có $b + c = 28 = 2a$, nên tiếp tuyến này song song với $BC$. Phương trình của nó là $-x + 2y + 2z = 0$, và $F = (14 : 3 : 4)$ thỏa mãn phương trình này. Trong tọa độ chuẩn hóa, phương trình là $x = \tfrac23$. Đường thẳng này cách $BC$ một khoảng $\tfrac23 h_a = 8 = 2r$, nên $F$ là điểm xuyên tâm đối của $D$ trên $\omega$.
:::

::: solution exr:pbf-feuerbach-line
Gọi $\sigma$ là phép đối xứng qua $AI$. Nó biến $\omega$ thành chính nó và biến $BC$ thành $t$, nên $T = \sigma(D)$ là tiếp điểm của $t$ và $\omega$. Theo nhận xét sau @def:pbf-feuerbach-point, $F = \iota(T)$. Vậy $F$ nằm trên tia $MT$, với $\overline{MT} \cdot \overline{MF} = \delta^2 = \tfrac14 (b - c)^2$.

Điểm $T$ không nằm trên $BC$. Nếu không, nó thuộc $t \cap BC = \{S\}$, nên $S \in \omega \cap BC = \{D\}$, nhưng $\lvert MS \rvert < \lvert MD \rvert$ theo @lem:pbf-foot-bisector (c). Vậy $S$, $H_a$, $T$ không nằm trên một đường thẳng. Nếu $F = T$ thì ba điểm này nằm trên một đường tròn, và khẳng định đúng. Nếu $F \ne T$ thì hai đường thẳng $BC$ và $MT$ khác nhau và cắt nhau tại $M$. Các điểm $S$, $H_a$, $T$, $F$ đều khác $M$, và $\overline{MS} \cdot \overline{MH_a} = \delta^2 = \overline{MT} \cdot \overline{MF}$ theo @lem:pbf-foot-bisector (b). Vậy theo @thm:rax-power-converse, bốn điểm này nằm trên một đường tròn.
:::

::: solution exr:pbf-midpoint-distances
Vì $R > 2r$ nên $\omega$ tiếp xúc trong với $\nu$ tại $F$ (@thm:pbf-feuerbach). Theo @prop:hmt-tangent-circles, $F$ là tâm vị tự ngoài, nên phép vị tự $h$ có tâm $F$ và tỉ số $k = 2r/R < 1$ biến $\nu$ thành $\omega$. Xét một điểm $X \ne F$ của $\nu$. Đường thẳng $FX$ cắt $\omega$ tại $F$ và tại $h(X)$, điểm này nằm giữa $F$ và $X$ với $\lvert X h(X) \rvert = (1 - k) \lvert XF \rvert$. Theo @prop:rax-power,
$$ \operatorname{pow}(X, \omega) = (1 - k) \lvert XF \rvert^2 , $$
và điều này cũng đúng khi $X = F$. Theo @lem:pbf-foot-bisector (a), $\operatorname{pow}(M_a, \omega) = \lvert M_a D \rvert^2 = \tfrac14 (b - c)^2$. Lấy các đỉnh khác trong vai trò của $A$, ta được phương tích của $M_b$ và $M_c$ lần lượt là $\tfrac14 (c - a)^2$ và $\tfrac14 (a - b)^2$. Vậy
$$ \lvert FM_a \rvert = \lambda \lvert b - c \rvert , \quad \lvert FM_b \rvert = \lambda \lvert c - a \rvert , \quad \lvert FM_c \rvert = \lambda \lvert a - b \rvert , \qquad \lambda = \frac{1}{2\sqrt{1 - k}} . $$
Nếu chẳng hạn $a \ge b \ge c$ thì $\lvert c - a \rvert = \lvert a - b \rvert + \lvert b - c \rvert$, nên $\lvert FM_b \rvert = \lvert FM_a \rvert + \lvert FM_c \rvert$. Với $a = 14$, $b = 15$, $c = 13$, các khoảng cách lần lượt là $\sqrt{65}$, $\tfrac12 \sqrt{65}$, $\tfrac12 \sqrt{65}$.
:::

::: solution exr:pbf-simson-antipodes
Lấy $\Gamma$ làm đường tròn đơn vị, với $P = p$ và $P' = -p$. Theo @prop:cxg-foot, chân các đường vuông góc kẻ từ $P$ đến $BC$ và $CA$ lần lượt là $\tfrac12 (b + c + p - bc/p)$ và $\tfrac12 (c + a + p - ca/p)$. Hiệu của chúng là
$$ w = \tfrac12 (a - b)(p - c)/p \ne 0 , \qquad \overline{w} = \tfrac12 (a - b)(p - c)/(abc) , $$
nên $w/\overline{w} = abc/p$. Với $P'$, hiệu $w'$ thỏa mãn $w'/\overline{w'} = -abc/p$. Vậy $w/w' = -\overline{w}/\overline{w'}$, và theo @prop:cxg-lines (b), hai đường thẳng Simson vuông góc với nhau.

Theo @prop:tcc-simson-midpoint, hai đường thẳng này lần lượt đi qua các trung điểm $X = \tfrac12 (p + h)$ và $X' = \tfrac12 (-p + h)$ của $PH$ và $P'H$, với $h = a + b + c$. Theo @prop:cxg-orthocentre, $N = \tfrac12 h$, nên $X - N = \tfrac12 p$ và $X' - N = -\tfrac12 p$. Gọi $Z$ là giao điểm của hai đường thẳng. Khi đó $(Z - X) \perp (Z - X')$ hoặc $Z \in \{X, X'\}$, nên tích vô hướng $(Z - N - \tfrac12 p) \cdot (Z - N + \tfrac12 p) = \lvert Z - N \rvert^2 - \tfrac14$ bằng $0$. Do đó $Z$ nằm trên $\nu$.
:::

::: hint exr:pbf-imo2019
Làm theo [@imo2019sl, Bài G3, Lời giải 2]. Giả sử $PQ$ cắt $AC$ và $BC$ lần lượt tại $E$ và $F$. Khi đó $C$, $E$, $P$, $P_1$ nằm trên một đường tròn $\omega_P$, và $C$, $F$, $Q$, $Q_1$ nằm trên một đường tròn $\omega_Q$. Nếu $PP_1$ và $QQ_1$ cắt nhau tại $R$, áp dụng @thm:pbf-pappus cho lục giác $AB_1PBA_1Q$: các điểm $C$, $R$ và $T = PB \cap QA$ nằm trên một đường thẳng. Gọi $S$ là giao điểm của đường thẳng này với $PQ$. Từ $AB \parallel PQ$, ta được $\overline{SP} \cdot \overline{SE} = \overline{SQ} \cdot \overline{SF}$, nên $RC$ là trục đẳng phương của $\omega_P$ và $\omega_Q$, và $\overline{RP} \cdot \overline{RP_1} = \overline{RQ} \cdot \overline{RQ_1}$. Nếu $PP_1 \parallel QQ_1$ thì theo định lý Pappus, $CT$ song song với cả hai đường thẳng này.
:::

::: hint exr:pbf-imo2021
Làm theo [@imo2021sl, Bài G2]. Đường thẳng $CI$ là đường phân giác ngoài của góc $TCZ$, nên $I$ là điểm chính giữa của cung $TCZ$ của $\Omega$ và $\lvert IT \rvert = \lvert IZ \rvert$. Tương tự, $\lvert IX \rvert = \lvert IY \rvert$. Phép đối xứng qua đường thẳng đi qua $I$ và tâm của $\Omega$ đổi chỗ $X$ với $Y$ và $T$ với $Z$, nên $\lvert XT \rvert = \lvert YZ \rvert$. Gọi $P$, $Q$, $R$, $S$ lần lượt là tiếp điểm của đường tròn nội tiếp với $AB$, $BC$, $CD$, $DA$. Từ các cặp tam giác vuông bằng nhau, ta được $\lvert XP \rvert = \lvert YS \rvert$ và $\lvert RT \rvert = \lvert QZ \rvert$. Cộng thêm độ dài các đoạn tiếp tuyến.
:::

::: hint exr:pbf-imo2011
Làm theo [@imo2011sl, Bài G8, Lời giải 1]. Giả sử $\ell$ tiếp xúc với $\Gamma$ tại $T$, và gọi $A''$ là điểm của $\Gamma$ có $\lvert AA'' \rvert = \lvert AT \rvert$, với $A'' \ne T$ khi $AT$ không phải là đường kính. Định nghĩa $B''$ và $C''$ theo cùng cách đó. Khi đó $\ell_a \parallel B''C''$, $\ell_b \parallel C''A''$, $\ell_c \parallel A''B''$. Đặt $A' = \ell_b \cap \ell_c$, $B' = \ell_c \cap \ell_a$, $C' = \ell_a \cap \ell_b$. Chỉ ra rằng $B''C \cap BC''$ là ảnh đối xứng của $T$ qua $BC$, nên điểm này nằm trên $\ell_a$. Chỉ ra rằng $BB'$ và $CC'$ cắt nhau tại một điểm $I$ của $\Gamma$. Giả sử $B'B''$ cắt lại $\Gamma$ tại $K$. Theo @thm:pbf-pascal cho lục giác $KB''CIBC''$, $C'$ nằm trên $KC''$. Vậy $K$ là tâm của phép vị tự biến $A'B'C'$ thành $A''B''C''$, và hai đường tròn tiếp xúc với nhau tại $K$.
:::
