---
title: "Lời giải"
source: content/G24-olympiad-geometry/05-triangle-circles/solutions.md
source_hash: "bbee06c8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tcc-nine-point
1. $\lvert AH \rvert = 6$ theo @prop:tcc-ah-om. Chứng minh bằng vectơ không dùng hình vẽ, nên đáp số như nhau với mọi góc tại $A$.
2. Cả ba đỉnh cách $O$ một khoảng $5$, nên $O$ là tâm đường tròn ngoại tiếp. Khi đó $H = A + B + C = (1, -2)$, $N = \tfrac12 H = (0.5, -1)$, và bán kính là $\tfrac12 R = 2.5$.
3. Ở đây $H = A$. Do đó $A_1 = A$, $B_1 = M_c$ và $C_1 = M_b$, và chân các đường cao kẻ từ $B$ và $C$ đều là $A$. Chỉ còn lại nhiều nhất năm điểm: $M_a$, $M_b$, $M_c$, $D$ và $A$.
:::

::: answer chk:tcc-excircles
1. $s = 9$. Theo @prop:tcc-tangent-lengths, $\lvert BD \rvert = s - b = 3$, $\lvert CD \rvert = s - c = 2$, $\lvert BD' \rvert = s - c = 2$ và $\lvert CD' \rvert = s - b = 3$. Vì $\lvert BM \rvert = 2.5$, ta được $\lvert MD \rvert = 0.5$.
2. $r = K/s = 2\sqrt6/3$ và $r_a = K/(s - a) = 3\sqrt6/2$, theo @prop:tcc-exradius (c).
3. Không điểm nào. Vì $\lvert AE_a \rvert = s > b$ và $\lvert AF_a \rvert = s > c$, điểm $E_a$ nằm ở phía bên kia $C$ và $F_a$ nằm ở phía bên kia $B$.
:::

::: answer chk:tcc-excentral
1. Theo @thm:tcc-excentral (c), các góc là $70^\circ$, $60^\circ$ và $50^\circ$.
2. $\lvert II_a \rvert = 4R \sin 30^\circ = 10$ theo @ex:tcc-ii-a, và bán kính đường tròn ngoại tiếp là $2R = 10$ theo @cor:tcc-incentre-excentre (d).
3. Chiều đảo của định lý Ceva cho phép ba đường thẳng song song với nhau. Bổ đề chỉ ra rằng hai đường thẳng nối hai đỉnh với hai điểm nằm bên trong các cạnh đối diện cắt nhau, nên ba đường thẳng không song song.
:::

::: answer chk:tcc-euler-relation
1. $\lvert OI \rvert^2 = 25 - 20 = 5$, nên $\lvert OI \rvert = \sqrt5$.
2. Không. Theo @thm:tcc-euler-relation (c), $R \ge 2r$, mà $3 < 4$.
3. Cạnh huyền là $5$, nên $R = 5/2$, và $r = s - 5 = 1$ theo @exr:tcc-right-radii. Khi đó $\lvert OI \rvert^2 = 25/4 - 5 = 5/4$ và $\lvert OI \rvert = \sqrt5/2$. Với $C = (0, 0)$, $A = (4, 0)$, $B = (0, 3)$, ta được $O = (2, 1.5)$ và $I = (1, 1)$, và $\lvert OI \rvert^2 = 1 + 0.25$.
:::

::: answer chk:tcc-simson
1. Đoạn thẳng $CP$ là một đường kính. Theo @cor:cir-semicircle (a), $\angle CAP = \angle CBP = 90^\circ$. Cùng với $\angle ACB = 90^\circ$, điều này cho thấy $CAPB$ là một hình chữ nhật. Vì vậy $P_a = B$ và $P_b = A$, và đường thẳng Simson là $AB$. Ở đây $H = C$, và trung điểm của $PC$ là $O$, điểm này nằm trên $AB$.
2. $\lvert P_b P_c \rvert = a \lvert PA \rvert / (2R) = 6 \cdot 4 / 10 = 2.4$.
3. Trong Trường hợp 2, $P_a = P$, nên đường thẳng $P_a P$ trong (1) không xác định.
:::

::: answer chk:tcc-olympiad
1. $s = 6.2$. Do đó $\lvert BS \rvert = c = 3.6$, $\lvert BM \rvert = s - c = 2.6$ và $\lvert ST \rvert = 2s = 12.4$.
2. Điểm $A$ không nằm trên $BJ$, nên $A' \ne A$, và $AA' \perp BJ$. Chỉ có một đường thẳng đi qua $A$ và vuông góc với $BJ$, và $AF$ là đường thẳng đó.
3. Lấy $A = (0, 0)$, $B = (1, 0)$, $C = (1, 1)$, $D = (0, 1)$. Khi đó $P = A$, $Q = C$ và $R = (\tfrac12, \tfrac12)$, nên $\lvert RP \rvert = \lvert RQ \rvert = \sqrt2/2$. Cả hai đường phân giác đều là đường thẳng $BD$, đường này cắt $AC$ tại $R$. Cả hai điều kiện đều đúng.
:::

## Lời giải các bài tập

::: solution exr:tcc-four-triangles
Điểm $H$ không nằm trên đường thẳng chứa cạnh nào. Chẳng hạn, gọi $D$ là chân đường cao kẻ từ $A$. Nếu $H$ nằm trên $BC$ thì $H = D$. Nếu $D \ne B$ thì $BH = BC$ vuông góc với $CA$; nếu $D = B$ thì $CB$ là đường cao kẻ từ $C$ và vuông góc với $AB$. Cả hai khả năng đều cho một góc vuông. Vậy $HBC$ là một tam giác. Các đường cao của nó là các đường thẳng $HA \perp BC$, $BA \perp HC$ và $CA \perp HB$, nên trực tâm của nó là $A$. Theo @thm:tcc-nine-point, đường tròn chín điểm của nó đi qua trung điểm của $BC$, $BA$, $CA$, tức là $M_a$, $M_c$, $M_b$. Ba điểm này không thẳng hàng, vì chúng tạo thành tam giác trung bình (@def:tcc-medial). Theo @prop:cir-three-points, chỉ có một đường tròn đi qua chúng, và đó là đường tròn chín điểm của $ABC$. Điều này cũng đúng với $HCA$ và $HAB$.
:::

::: solution exr:tcc-numbers
Đặt $B = (0, 0)$ và $C = (14, 0)$. Điểm $A = (x, y)$ có $x^2 + y^2 = 169$ và $(x - 14)^2 + y^2 = 225$, nên $x = 5$ và $y = 12$. Khi đó $K = \tfrac12 \cdot 14 \cdot 12 = 84$ và $s = 21$. Do đó $r = 84/21 = 4$, và $r_a = 84/7 = 12$, $r_b = 84/6 = 14$, $r_c = 84/8 = 21/2$ (@prop:tcc-exradius (c)). Theo @thm:law-sines-circle, $K = \tfrac12 bc \sin A = abc/(4R)$, nên $R = 2730/336 = 65/8$. Khi đó $r_a + r_b + r_c = 73/2 = 4R + r$, và
$$ \frac1{12} + \frac1{14} + \frac2{21} = \frac{7 + 6 + 8}{84} = \frac14 = \frac1r . $$
Theo @thm:tcc-euler-relation, $\lvert OI \rvert^2 = 4225/64 - 65 = 65/64$. Tính bằng tọa độ, $O = (7, 33/8)$ và $I = (s - b, r) = (6, 4)$, và ta lại được $\lvert OI \rvert^2 = 1 + 1/64$.
:::

::: solution exr:tcc-antipode
Điểm $P$ không phải là $B$, vì nếu không thì $AB$ là một đường kính và góc tại $C$ vuông. Theo cùng cách đó, $P \ne C$. Theo @cor:cir-semicircle (a), $\angle ABP = 90^\circ$, nên $P_c = B$. Theo cùng cách đó, $P_b = C$. Vậy đường thẳng Simson là $BC$, và $P_a$ nằm trên nó. Theo @thm:cyq-reflect-orthocentre (b), $P$ là ảnh đối xứng của $H$ qua $M_a$. Vì vậy trung điểm của $PH$ là $M_a$, điểm này nằm trên $BC$, đúng như @prop:tcc-simson-midpoint nói.
:::

::: solution exr:tcc-right-radii
Đường tròn nội tiếp tiếp xúc với $CB$ tại $D$ và với $CA$ tại $E$, với $\lvert CD \rvert = \lvert CE \rvert = s - c$ (@prop:tcc-tangent-lengths). Tứ giác $CDIE$ có góc vuông tại $C$, $D$, $E$, nên nó là một hình chữ nhật, và $r = \lvert ID \rvert = \lvert CE \rvert = s - c$. Đường tròn bàng tiếp góc $A$ tiếp xúc với các đường thẳng $CB$ và $CA$ lần lượt tại $D_a$ và $E_a$, với $\lvert CD_a \rvert = \lvert CE_a \rvert = s - b$. Cùng lập luận với hình chữ nhật như trên cho $r_a = s - b$. Đổi vai trò của các chữ cái, ta thấy độ dài các đoạn tiếp tuyến kẻ từ $C$ đến các đường tròn bàng tiếp góc $B$ và góc $C$ lần lượt là $s - a$ và $s$, nên $r_b = s - a$ và $r_c = s$. Với $3, 4, 5$: $s = 6$, $K = 6$, và $r = 1$, $r_a = 2$, $r_b = 3$, $r_c = 6$. Các số này phù hợp với $K/s$, $K/(s - a)$, $K/(s - b)$, $K/(s - c)$.
:::

::: solution exr:tcc-exradii-area
Theo @prop:tcc-exradius (c), $1/r_a = (s - a)/K$, và với $r_b$ và $r_c$ cũng vậy. Do đó tổng bằng $(3s - a - b - c)/K = s/K = 1/r$.
:::

::: solution exr:tcc-heron
Đường tròn nội tiếp tiếp xúc với $BC$ tại $D$ với $\lvert BD \rvert = s - b$, và $I$ nằm phía trên $BC$, cách $BC$ một khoảng $r$. Vậy $I = (s - b, r)$. Đường tròn bàng tiếp góc $A$ tiếp xúc với $BC$ tại $D_a$ với $\lvert BD_a \rvert = s - c$ (@prop:tcc-excentres (b)). Bán kính $I_a D_a$ vuông góc với $BC$, nên mọi điểm của đường thẳng $BC$ đều cách $I_a$ một khoảng ít nhất là $r_a$. Mọi điểm khác $F_a$ của bán kính $I_a F_a$ đều cách $I_a$ một khoảng nhỏ hơn $r_a$, nên không nằm trên $BC$. Tiếp điểm $F_a$ nằm trên tia $AB$ ở phía bên kia $B$ (@prop:tcc-excentres (a)), nên $F_a$ và $A$ nằm khác phía đối với $BC$. Vì vậy $I_a$ và $A$ cũng nằm khác phía đối với $BC$, và $I_a$ cách $BC$ một khoảng $r_a$, nên $I_a = (s - c, -r_a)$. Theo @prop:tcc-excentres, $BI_a \perp BI$, nên tích vô hướng của hai vectơ cho $(s - b)(s - c) - r r_a = 0$. Cùng với @prop:tcc-exradius (c), ta được
$$ K^2 = rs \cdot r_a (s - a) = s(s - a)(s - b)(s - c) . $$
Ngoài ra, $r r_a r_b r_c = K^4 / \bigl(s(s - a)(s - b)(s - c)\bigr) = K^2$.
:::

::: solution exr:tcc-sum-exradii
Theo @prop:tcc-exradius (c), ta có
$$ r_a + r_b + r_c - r = K \left( \frac1{s - b} + \frac1{s - c} + \frac1{s - a} - \frac1s \right) = K \left( \frac{a}{(s - b)(s - c)} + \frac{a}{s(s - a)} \right) . $$
Hằng đẳng thức $(s - b)(s - c) + s(s - a) = 2s^2 - s(a + b + c) + bc = bc$ biến biểu thức trong ngoặc thành $abc / \bigl(s(s - a)(s - b)(s - c)\bigr)$. Theo công thức Heron (@exr:tcc-heron), biểu thức này bằng $abc/K^2$. Vậy hiệu bằng $abc/K = 4R$, vì $K = \tfrac12 bc \sin A$ và $\sin A = a/(2R)$ (@thm:law-sines-circle).
:::

::: solution exr:tcc-from-oha
Lấy $O$ làm gốc tọa độ. Theo @prop:tcc-ah-om và @prop:midpoint-vector, $\mathbf{m}_a = \tfrac12(\mathbf{b} + \mathbf{c}) = \tfrac12(\mathbf{h} - \mathbf{a})$. Nếu $H \ne A$ thì đường thẳng $AH$ là đường cao kẻ từ $A$, nên $BC$ là đường thẳng đi qua $M_a$ và vuông góc với $AH$. Đường thẳng này cắt đường tròn có tâm $O$ và đi qua $A$ tại hai điểm, và đó là $B$ và $C$. Nếu $H = A$ thì góc tại $A$ vuông và $M_a = O$. Với mỗi đường kính $BC$ không chứa $A$, tam giác $ABC$ có cùng điểm $O$ và cùng trực tâm $H = A$.
:::

::: solution exr:tcc-orthic-sides
(a) Điểm $H$ nằm trên cả ba đường cao, nên chân các đường vuông góc kẻ từ $H$ đến các đường thẳng chứa cạnh là $D$, $E$, $F$. Theo @prop:tcc-pedal-sides, $\lvert EF \rvert = \lvert HA \rvert \sin A$. Theo @prop:tcc-ah-om, $\lvert HA \rvert = 2 \lvert OM_a \rvert$. Vì $OM_a \perp BC$ (@thm:cir-chord-perp), ta có $\lvert OM_a \rvert^2 = R^2 - \tfrac14 a^2 = R^2 \cos^2 A$, do $a = 2R \sin A$. Góc $A$ nhọn, nên $\lvert OM_a \rvert = R \cos A$, và $\lvert EF \rvert = 2R \sin A \cos A = R \sin 2A$.

(b) Vì $\angle BEC = \angle BFC = 90^\circ$, hai điểm $E$ và $F$ nằm trên đường tròn đường kính $BC$ (@cor:cir-semicircle (b)), có bán kính $\tfrac12 a$. Tam giác nhọn, nên $E$ nằm bên trong cạnh $CA$ và $F$ nằm bên trong cạnh $AB$. Theo @thm:law-sines-circle trong tam giác $BEF$, $\lvert EF \rvert = a \sin \angle EBF$. Trong tam giác vuông $ABE$, $\angle EBF = \angle EBA = 90^\circ - A$. Vậy $\lvert EF \rvert = a \cos A = R \sin 2A$.
:::

::: solution exr:tcc-ai-aia
Gọi $\omega$ là đường tròn có tâm $L$ và đi qua $B$, $C$, $I$, $I_a$ (@cor:tcc-incentre-excentre (b)). Theo @prop:tcc-exradius (a), $I$ và $I_a$ nằm trên cùng một tia gốc $A$, nên @prop:rax-power cho $\operatorname{pow}(A, \omega) = \overline{AI} \cdot \overline{AI_a} = \lvert AI \rvert \lvert AI_a \rvert$.

Phép đối xứng qua đường thẳng $AL$ biến $\omega$ thành chính nó, vì $L$ nằm trên đường thẳng này. Nó biến tia $AC$ thành tia $AB$. Vì vậy ảnh $C^*$ của $C$ là một điểm của $\omega$ nằm trên tia $AB$ với $\lvert AC^* \rvert = b$.

Nếu $b \ne c$ thì $C^* \ne B$, và đường thẳng $AB$ cắt $\omega$ tại $B$ và $C^*$. Do đó $\operatorname{pow}(A, \omega) = \overline{AB} \cdot \overline{AC^*} = cb$. Nếu $b = c$ thì đường thẳng $AL$ là trục đối xứng của tam giác và đi qua $O$, nên $AL$ là một đường kính của $\Gamma$. Theo @cor:cir-semicircle (a), $AB \perp LB$, nên $AB$ tiếp xúc với $\omega$ tại $B$ (@thm:cir-tangent-radius (a)), và $\operatorname{pow}(A, \omega) = \lvert AB \rvert^2 = c^2 = bc$. Trong cả hai trường hợp, $\lvert AI \rvert \lvert AI_a \rvert = bc$.
:::

::: solution exr:tcc-pedal-centres
Chân các đường vuông góc kẻ từ $O$ là các trung điểm $M_a$, $M_b$, $M_c$ (@thm:cir-chord-perp), và @prop:tcc-pedal-sides cho $\lvert M_b M_c \rvert = R \sin A = \tfrac12 a$, phù hợp với @thm:pgm-midpoint.

Chân các đường vuông góc kẻ từ $I$ là các tiếp điểm $D$, $E$, $F$. Trong tam giác vuông $AFI$, $r = \lvert AI \rvert \sin \tfrac12 A$. Do đó $\lvert EF \rvert = \lvert AI \rvert \sin A = 2r \cos \tfrac12 A$. Các tiếp điểm nằm bên trong các cạnh, nên chúng khác nhau, và chúng nằm trên đường tròn nội tiếp. Vậy $DEF$ là một tam giác có bán kính đường tròn ngoại tiếp $r$, và @thm:law-sines-circle cho $\lvert EF \rvert = 2r \sin \angle EDF$. Do đó $\sin \angle EDF = \cos \tfrac12 A$, và $\angle EDF$ bằng $90^\circ - \tfrac12 A$ hoặc $90^\circ + \tfrac12 A$. Điều này cũng đúng tại $E$ và $F$. Nếu một góc, chẳng hạn góc tại $D$, có dấu cộng thì tổng ba góc ít nhất là $270^\circ - \tfrac12(B + C) + \tfrac12 A = 180^\circ + A$. Vậy cả ba góc đều có dấu trừ.
:::

::: solution exr:tcc-poncelet
Gọi $O$ và $R$ là tâm và bán kính của $\Gamma$, và gọi $I$ và $r$ là tâm và bán kính của $\omega$. Theo @thm:tcc-euler-relation (a), $\lvert OI \rvert^2 = R^2 - 2Rr < R^2$, nên $I$ nằm bên trong $\Gamma$. Đường thẳng $PI$ cắt lại $\Gamma$ tại một điểm $L$, và $I$ nằm giữa $P$ và $L$ (@lem:cir-inside). Đặt $\rho = \lvert LI \rvert$. Khi đó $0 < \rho < \lvert LP \rvert \le 2R$.

*Hai điểm $Q$, $Q'$.* Đường tròn có tâm $L$ và bán kính $\rho$ cắt $\Gamma$ tại hai điểm $Q$, $Q'$ (@prop:cns-two-circles (a), với $d = R$). Hai điểm này khác $P$, vì $\lvert LP \rvert > \rho$. Với một điểm $X$ của $\Gamma$, $\lvert LX \rvert^2 = 2R^2 - 2 (\mathbf{x} - \mathbf{o}) \cdot (\mathbf{l} - \mathbf{o})$. Các điểm $X$ có $(\mathbf{x} - \mathbf{o}) \cdot (\mathbf{l} - \mathbf{o}) = R^2 - \tfrac12 \rho^2$ tạo thành một đường thẳng vuông góc với $OL$, và đường thẳng này chứa $Q$ và $Q'$. Vì vậy $\lvert LX \rvert < \rho$ khi và chỉ khi $X$ nằm về phía chứa $L$ của đường thẳng $QQ'$. Do đó $P$ và $L$ nằm khác phía đối với $QQ'$.

*Tâm đường tròn nội tiếp.* Đường thẳng $OL$ là đường trung trực của $QQ'$. Theo @thm:cyq-arc-midpoint cho tam giác $PQQ'$, đường phân giác của góc tại $P$ của tam giác này là đường thẳng $PL$, và tâm đường tròn nội tiếp $I'$ của nó có $\lvert LI' \rvert = \lvert LQ \rvert = \rho$. Điểm $I'$ nằm bên trong tam giác, nên nằm bên trong $\Gamma$, do đó nằm trên đoạn thẳng $PL$. Trên đoạn thẳng này chỉ có $I$ cách $L$ một khoảng $\rho$. Vậy $I' = I$.

*Bán kính.* Gọi $r'$ là bán kính đường tròn nội tiếp của $PQQ'$. Đường tròn ngoại tiếp của tam giác này là $\Gamma$, nên @thm:tcc-euler-relation (a) cho $R^2 - 2Rr' = \lvert OI \rvert^2 = R^2 - 2Rr$, và $r' = r$. Vậy đường tròn nội tiếp của $PQQ'$ là $\omega$.
:::

::: solution exr:tcc-simson-angle
Điểm $P$ không phải là đỉnh, nên ta ở trong Trường hợp 3 của chứng minh của @thm:tcc-simson. Đẳng thức (1) ở đó nói rằng $\measuredangle(s_P, P_a P) \equiv \measuredangle ACP$, và $P_a P \perp BC$. Theo @prop:dan-laws, ta có
$$ \measuredangle(s_P, BC) \equiv \measuredangle(s_P, P_a P) + \measuredangle(P_a P, BC) \equiv \measuredangle ACP + 90^\circ . $$
Điều này cũng đúng với $Q$. Trừ hai đồng dư thức cho nhau, ta được $\measuredangle(s_P, s_Q) \equiv \measuredangle ACP - \measuredangle ACQ \equiv \measuredangle QCP$. Nếu $PQ$ là một đường kính thì $C \ne P, Q$, và $\angle QCP = 90^\circ$ theo @cor:cir-semicircle (a). Vậy $s_P \perp s_Q$.
:::

::: hint exr:tcc-fagnano
Gọi $DEF$ là tam giác trực tâm, với $D$ trên $BC$, $E$ trên $CA$ và $F$ trên $AB$. Lấy ảnh đối xứng $X_1$ và $X_2$ của $X$ lần lượt qua $AB$ và $AC$. Chu vi của $XYZ$ là $\lvert X_1 Z \rvert + \lvert ZY \rvert + \lvert Y X_2 \rvert \ge \lvert X_1 X_2 \rvert$. Tam giác $AX_1X_2$ cân với góc tại $A$ bằng $2A$, nên $\lvert X_1 X_2 \rvert = 2 \lvert AX \rvert \sin A \ge 2 \lvert AD \rvert \sin A$. Với $X = D$, đường thẳng $X_1 X_2$ đi qua $F$ và $E$, vì $AB$ và $AC$ là các đường phân giác ngoài của tam giác trực tâm (@thm:cyq-orthic-incentre (a)).
:::

::: hint exr:tcc-imo2002
Đường kính đi qua $A$ vuông góc với dây cung $EF$, nên $A$ là điểm chính giữa của một cung $EF$. Tam giác $AOE$ đều, nên cung này kéo dài $60^\circ$ về mỗi phía của $A$. Vì $\angle AOC > 60^\circ$, cung này không chứa $C$. Theo @thm:cyq-arc-midpoint cho tam giác $CEF$, tâm đường tròn nội tiếp của tam giác này là điểm của đoạn thẳng $CA$ cách $A$ một khoảng $\lvert AE \rvert = R$. Mặt khác, $OD \perp AB$ và $AC \perp AB$, nên $ADOJ$ là một hình bình hành, và $\lvert AJ \rvert = \lvert OD \rvert = R$.
:::

::: hint exr:tcc-imo1994
Đường tròn có tâm $O$ và đi qua $B$ tiếp xúc với $AB$ tại $B$ và với $AC$ tại $C$. Nếu $OQ \perp EF$ thì $Q$ và $B$ nằm trên đường tròn đường kính $OE$, còn $Q$ và $C$ nằm trên đường tròn đường kính $OF$. Dùng chuỗi góc với $\angle OEQ = \angle OBQ$ và $\angle OFQ = \angle OCQ$ để thấy rằng tam giác $OEF$ cân. Với chiều đảo, lấy đường thẳng đi qua $Q$ và vuông góc với $OQ$. Chỉ ra rằng chỉ có một đoạn thẳng nhận $Q$ làm trung điểm và có hai đầu nằm trên hai đường thẳng $AB$ và $AC$.
:::
