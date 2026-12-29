---
title: "Lời giải"
source: content/G24-olympiad-geometry/07-lengths-sines/solutions.md
source_hash: "14d6b1d9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lgt-ratio
1. Theo @eq:lgt-ratio, $\lvert BD \rvert / \lvert DC \rvert = 6 \sin 30^\circ / (4 \sin 90^\circ) = 3/4$.
2. Đặt $A = 2\alpha$. Đường phân giác ngoài tạo với tia $AC$ góc $90^\circ - \alpha$ và tạo với tia $AB$ góc $90^\circ + \alpha$. Hai sin bằng nhau, nên $\lvert BE \rvert / \lvert EC \rvert = c/b$.
3. Với $D = B$, độ dài $\lvert BD \rvert$ bằng $0$, và góc $BAD$ không xác định.
:::

::: answer chk:lgt-sine-ceva
1. Theo @lem:dan-foot, các chân đường cao nằm bên trong các cạnh. Các góc là $\angle BAD = 90^\circ - B$, $\angle DAC = 90^\circ - C$, và cứ thế vòng quanh tam giác. Vế trái của @eq:lgt-sine-ceva là $\dfrac{\cos B}{\cos C} \cdot \dfrac{\cos C}{\cos A} \cdot \dfrac{\cos A}{\cos B} = 1$. Vậy ba đường cao cắt nhau tại một điểm.
2. Ba góc còn lại là $\angle PAC = A - \theta$, $\angle PBA = B - \theta$ và $\angle PCB = C - \theta$. Khi đó @eq:lgt-sine-ceva cho điểm $P$ trở thành $\sin^3\theta = \sin(A - \theta)\sin(B - \theta)\sin(C - \theta)$.
3. Nhờ điều kiện này, $\varphi - x$ và $\varphi - y$ nằm giữa $0^\circ$ và $180^\circ$, nên sin của chúng đều dương. Điều kiện này cũng cho $\sin\varphi > 0$.
:::

::: answer chk:lgt-isogonal
1. Đường thẳng $AP$ là đường phân giác, và đường phân giác là đường đẳng giác của chính nó. Vậy $\ell_A = AP$, và $P^*$ nằm trên đường thẳng này.
2. Theo @prop:lgt-symmedian-ratio, $\lvert BS \rvert / \lvert SC \rvert = 169/225$. Vì $\lvert BS \rvert + \lvert SC \rvert = 14$, ta được $\lvert BS \rvert = 14 \cdot 169/394 = 1183/197$ và $\lvert SC \rvert = 1575/197$.
3. Tiếp tuyến tại $B$ chỉ cắt $\Gamma$ tại $B$. Điểm $B$ không nằm trên tiếp tuyến tại $C$, nên $T \ne B$, và $T$ không nằm trên $\Gamma$. Vậy $T \ne A$.
:::

::: answer chk:lgt-stewart
1. Ở đây $m = 2$ và $n = 4$. Khi đó $16 \cdot 2 + 25 \cdot 4 = 6(d^2 + 8)$, nên $d^2 = 14$ và $\lvert AD \rvert = \sqrt{14}$.
2. Ở đây $\overline{BE} = 8$, $\overline{EC} = -2$ và $\overline{BC} = 6$. Khi đó $16 \cdot 8 - 25 \cdot 2 = 6(d^2 - 16)$, nên $d^2 = 29$ và $\lvert AE \rvert = \sqrt{29}$.
3. Theo @eq:lgt-stewart, đường trung tuyến có $m_a^2 = \tfrac12 (b^2 + c^2) - \tfrac14 a^2$. Trừ đi giá trị trong @cor:lgt-bisector, ta được $(b - c)^2 \bigl( \tfrac12 - a^2/(4(b + c)^2) \bigr)$. Thừa số thứ hai dương vì $a < b + c$. Vậy hai độ dài bằng nhau khi và chỉ khi $b = c$.
:::

::: answer chk:lgt-ptolemy
1. Các đỉnh nằm trên một đường tròn, và mỗi đường chéo bằng $d = \sqrt{p^2 + q^2}$. Định lý nói rằng $p \cdot p + q \cdot q = d \cdot d$, chính là định lý Pythagore.
2. Với thứ tự $0, 1, 3, 4$, ta có $1 \cdot 1 + 2 \cdot 4 = 9$ và $3 \cdot 3 = 9$, nên dấu bằng xảy ra. Với thứ tự $0, 3, 1, 4$, ta có $3 \cdot 3 + 2 \cdot 4 = 17$ và $1 \cdot 1 = 1$.
3. Không. Dấu bằng chỉ xảy ra khi bốn điểm nằm trên một đường thẳng hoặc trên một đường tròn. Chúng không nằm trên một đường thẳng, và một đường tròn cắt đường thẳng đi qua $A$, $B$, $C$ tại nhiều nhất hai điểm (@cor:cir-line-twice).
:::

::: answer chk:lgt-olympiad
1. Ở đây $a = b = 2$ và $\gamma = 30^\circ$. Cả hai diện tích đều bằng $\tfrac18 \cdot 4 \tan 30^\circ = \sqrt3/6$.
2. Định lý Ceva dạng sin cần các chân của ba đường cevian nằm bên trong các cạnh. Bất đẳng thức tại $A$ dùng $\alpha + \alpha' = A$, và điều này đúng vì tia $AP$ nằm bên trong góc $BAC$.
:::

## Lời giải các bài tập

::: solution exr:lgt-ratio-outside
Ở đây $\angle DAC = 90^\circ - 60^\circ = 30^\circ$. Theo @eq:lgt-ratio, $\lvert BD \rvert / \lvert DC \rvert = 6 \sin 90^\circ / (4 \sin 30^\circ) = 3$. Định lý côsin cho $a^2 = 36 + 16 - 24 = 28$, nên $a = 2\sqrt7$. Vì $D$ nằm trên phần kéo dài về phía $C$, ta có $\lvert BD \rvert = a + \lvert DC \rvert = 3 \lvert DC \rvert$. Vậy $\lvert DC \rvert = \sqrt7$ và $\lvert BD \rvert = 3\sqrt7$.
:::

::: solution exr:lgt-median-stewart
Theo @eq:lgt-stewart với $m = n$ tại trung điểm, đường trung tuyến kẻ từ $B$ có $m_b^2 = \tfrac12(a^2 + c^2) - \tfrac14 b^2 = 182.5 - 56.25 = 505/4$. Đường trung tuyến kẻ từ $C$ có $m_c^2 = \tfrac12(a^2 + b^2) - \tfrac14 c^2 = 210.5 - 42.25 = 673/4$. Cùng với $m_a^2 = 148 = 592/4$, tổng bằng $1770/4 = 442.5$. Mặt khác, $\tfrac34 (196 + 225 + 169) = \tfrac34 \cdot 590 = 442.5$.
:::

::: solution exr:lgt-pentagon
Gọi $ABCDE$ là ngũ giác đó, và gọi $d$ là độ dài đường chéo. Các điểm $A$, $B$, $C$, $D$ nằm trên đường tròn ngoại tiếp của ngũ giác theo thứ tự này. Các cạnh của tứ giác $ABCD$ là $\lvert AB \rvert = \lvert BC \rvert = \lvert CD \rvert = 1$ và $\lvert DA \rvert = d$, còn hai đường chéo $AC$ và $BD$ đều bằng $d$. Định lý Ptolemy cho $1 + d = d^2$. Nghiệm dương là $d = \tfrac12(1 + \sqrt5)$.
:::

::: solution exr:lgt-ceva-test
Điểm $P$ nằm bên trong tam giác, nên $F$ nằm bên trong cạnh $AB$. Ở đây $\angle DAC = 50^\circ$ và $\angle EBA = 40^\circ$. Đặt $x = \angle ACF$, nên $\angle FCB = 40^\circ - x$. Theo @thm:lgt-sine-ceva, ta có
$$ \frac{\sin x}{\sin(40^\circ - x)} = \frac{\sin 50^\circ \sin 40^\circ}{\sin 30^\circ \sin 20^\circ} . $$
Ta có $\sin 50^\circ \sin 40^\circ = \sin 50^\circ \cos 50^\circ = \tfrac12 \cos 10^\circ$ và $\sin 20^\circ = 2 \sin 10^\circ \cos 10^\circ$. Vậy vế phải bằng $1/(2\sin 10^\circ) = \sin 30^\circ / \sin 10^\circ$. Giá trị $x = 30^\circ$ là một nghiệm của phương trình, và @lem:lgt-one-angle với $\varphi = 40^\circ$ cho thấy đó là nghiệm duy nhất. Vậy $\angle ACF = 30^\circ$.
:::

::: solution exr:lgt-bisector-trig
Đặt $d = \lvert AD \rvert$. Điểm $D$ nằm bên trong cạnh $BC$, và hai góc $BAD$ và $DAC$ đều bằng $\tfrac12 A$. Diện tích tam giác $ABC$ bằng tổng diện tích của hai phần, nên theo @prop:law-area, ta có
$$ \tfrac12 bc \sin A = \tfrac12 c d \sin \tfrac12 A + \tfrac12 b d \sin \tfrac12 A . $$
Với $\sin A = 2 \sin\tfrac12 A \cos \tfrac12 A$ (@thm:dha-double), ta được $d = 2bc \cos(\tfrac12 A)/(b + c)$. Tiếp theo, $4bc \cos^2 \tfrac12 A = 2bc(1 + \cos A) = (b + c)^2 - a^2$ theo @thm:dha-double và định lý côsin. Vậy $d^2 = bc\bigl((b + c)^2 - a^2\bigr)/(b + c)^2$, đúng như trong @cor:lgt-bisector.
:::

::: solution exr:lgt-heptagon
Gọi $A_0, A_1, \dots, A_6$ là các đỉnh theo thứ tự. Khi đó $a = \lvert A_0 A_1 \rvert$, $b = \lvert A_0 A_2 \rvert$ và $c = \lvert A_0 A_3 \rvert$, và mọi đoạn thẳng nối hai đỉnh đều có một trong ba độ dài này. Các điểm $A_0$, $A_1$, $A_2$, $A_4$ nằm trên đường tròn theo thứ tự này. Các cạnh của tứ giác tạo bởi bốn điểm này là $a$, $a$, $b$, $c$, còn hai đường chéo $A_0 A_2$ và $A_1 A_4$ lần lượt bằng $b$ và $c$. Định lý Ptolemy cho $ab + ac = bc$. Chia hai vế cho $abc$, ta được đẳng thức cần chứng minh.
:::

::: solution exr:lgt-tangent-ratio
Tiếp tuyến $t$ tại $A$ vuông góc với $OA$ (@thm:cir-tangent-radius). Nó song song với $BC$ khi và chỉ khi $OA \perp BC$, tức là khi và chỉ khi $A$ nằm trên đường trung trực của $BC$, nghĩa là $b = c$. Ở đây $b \ne c$, nên $t$ cắt đường thẳng $BC$ tại một điểm $T$. Theo @thm:cir-tangent-radius, $\lvert OT \rvert^2 = R^2 + \lvert AT \rvert^2 > R^2$, nên $T$ nằm bên ngoài $\Gamma$, và @lem:cir-inside cho thấy $T$ không nằm giữa $B$ và $C$.

Sin của góc giữa hai tia gốc $A$ chỉ phụ thuộc vào hai đường thẳng chứa hai tia đó, vì $\sin(180^\circ - \theta) = \sin\theta$. Theo @prop:dan-tangent, $\measuredangle(t, AB) \equiv \measuredangle ACB$, nên $\sin \angle BAT = \sin C$. Theo cùng cách đó, $\sin \angle TAC = \sin B$. Theo @lem:lgt-ratio và định lý sin, ta có
$$ \frac{\lvert BT \rvert}{\lvert TC \rvert} = \frac{c \sin C}{b \sin B} = \frac{c^2}{b^2} . $$
Vì $T$ không nằm giữa $B$ và $C$, tỉ số đại số là số âm (@prop:rax-signed-ratio).
:::

::: solution exr:lgt-isogonal-parallel
Hệ thức @eq:lgt-isogonal vẫn đúng khi ta đổi chỗ hai cạnh, nên $\measuredangle(AB, \ell_A) \equiv \measuredangle(AP, AC)$ và $\measuredangle(BA, \ell_B) \equiv \measuredangle(BP, BC)$. Theo @prop:dan-laws, ta có
$$ \measuredangle(\ell_A, \ell_B) \equiv \measuredangle(\ell_A, AB) + \measuredangle(AB, \ell_B) \equiv \measuredangle CAP + \measuredangle PBC . $$
Hai điểm $A$ và $B$ không nằm trên đường thẳng $CP$, vì một đường thẳng cắt $\Gamma$ tại nhiều nhất hai điểm. Theo @thm:dan-concyclic cho dây cung $CP$, $\measuredangle CAP \equiv \measuredangle CBP \equiv -\measuredangle PBC$. Vậy $\measuredangle(\ell_A, \ell_B) \equiv 0$, và $\ell_A \parallel \ell_B$. Với $\ell_B$ và $\ell_C$ cũng vậy.
:::

::: solution exr:lgt-twenty-forty
(a) Ở đây $B = C = 50^\circ$, nên $\angle PBA = 40^\circ$ và $\angle PCA = 20^\circ$. Đặt $x = \angle PAB$, nên $\angle PAC = 80^\circ - x$. Theo @thm:lgt-sine-ceva, ta có
$$ \frac{\sin x}{\sin(80^\circ - x)} = \frac{\sin 40^\circ \sin 30^\circ}{\sin 10^\circ \sin 20^\circ} = \frac{\sin 40^\circ}{2 \sin 10^\circ \sin 20^\circ} . $$
Vì $\sin 40^\circ = 2 \sin 20^\circ \cos 20^\circ = 2 \sin 20^\circ \sin 70^\circ$, vế phải bằng $\sin 70^\circ / \sin 10^\circ$. Vậy $x = 70^\circ$ là một nghiệm, và theo @lem:lgt-one-angle, đây là nghiệm duy nhất. Do đó $\angle PAB = 70^\circ$.

(b) Ở đây $B = C = 40^\circ$, nên $\angle PBA = 30^\circ$ và $\angle PCA = 20^\circ$. Đặt $x = \angle PAB$. Khi đó ta có
$$ \frac{\sin x}{\sin(100^\circ - x)} = \frac{\sin 30^\circ \sin 20^\circ}{\sin 10^\circ \sin 20^\circ} = \frac{1}{2 \sin 10^\circ} . $$
Vì $\sin 20^\circ = 2 \sin 10^\circ \sin 80^\circ$, vế phải bằng $\sin 80^\circ / \sin 20^\circ$. Vậy $\angle PAB = 80^\circ$ và $\angle PAC = 20^\circ$, cũng theo @lem:lgt-one-angle.
:::

::: solution exr:lgt-ptolemy-addition
Bán kính bằng $\tfrac12$. Theo @cor:cir-semicircle, hai góc $ABC$ và $ADC$ vuông, nên $\lvert AB \rvert = \cos x$, $\lvert BC \rvert = \sin x$, $\lvert AD \rvert = \cos y$ và $\lvert CD \rvert = \sin y$. Hai điểm $B$ và $D$ nằm khác phía đối với $AC$, nên $\angle BAD = x + y < 180^\circ$. Theo @thm:law-sines-circle, $\lvert BD \rvert = \sin(x + y)$. Theo tiêu chuẩn khác phía trong @sec:lgt-ptolemy, $A$ và $C$ tách $B$ và $D$. Vì vậy @thm:lgt-ptolemy cho $\cos x \sin y + \sin x \cos y = 1 \cdot \sin(x + y)$.
:::

::: solution exr:lgt-symmedian-distances
Với một điểm $X \ne A$ và một đường thẳng $\ell$ đi qua $A$, khoảng cách từ $X$ đến $\ell$ bằng $\lvert AX \rvert \sin\theta$, trong đó $\theta$ là một góc giữa đường thẳng $AX$ và $\ell$. Gọi $M$ là trung điểm của $BC$. Phép đối xứng qua đường phân giác biến đường thẳng $AM$ thành đường đối trung và đổi chỗ $AB$ và $AC$. Vì vậy đường đối trung tạo với $AB$ góc $\angle MAC$ và tạo với $AC$ góc $\angle BAM$. Theo @ex:lgt-median-angles, tỉ số của hai khoảng cách là
$$ \frac{\sin \angle MAC}{\sin \angle BAM} = \frac{c}{b} . $$
Gọi $K$ là điểm Lemoine, và gọi $d_a$, $d_b$, $d_c$ lần lượt là các khoảng cách từ $K$ đến $BC$, $CA$, $AB$. Các đường đối trung kẻ từ $A$ và từ $B$ cho $d_c / d_b = c/b$ và $d_a / d_c = a/c$. Vậy $d_a = ta$, $d_b = tb$, $d_c = tc$ với một số $t > 0$. Điểm $K$ nằm bên trong tam giác, nên ba tam giác $KBC$, $KCA$, $KAB$ ghép lại thành $ABC$. Gọi $S$ là diện tích của $ABC$. Khi đó $2S = a d_a + b d_b + c d_c = t(a^2 + b^2 + c^2)$. Vậy $d_a = 2Sa/(a^2 + b^2 + c^2)$, và với $d_b$ và $d_c$ cũng vậy.
:::

::: solution exr:lgt-distance-product
Điểm $P$ không nằm trên đường thẳng chứa cạnh nào, nên $P \ne A$, và theo @thm:lgt-isogonal, điều này cũng đúng với $P^*$. Gọi $\theta_1$ là một góc giữa hai đường thẳng $AP$ và $AB$, và $\theta_2$ là một góc giữa hai đường thẳng $AP$ và $AC$. Phép đối xứng qua đường phân giác biến $AP$ thành $AP^*$ và đổi chỗ $AB$ và $AC$. Vì vậy $AP^*$ tạo với $AB$ góc $\theta_2$ và tạo với $AC$ góc $\theta_1$. Như trong @exr:lgt-symmedian-distances, ta có
$$ d_c(P) \, d_c(P^*) = \lvert AP \rvert \sin\theta_1 \cdot \lvert AP^* \rvert \sin\theta_2 = d_b(P) \, d_b(P^*) . $$
Lập luận tương tự tại $B$ cho $d_a(P) \, d_a(P^*) = d_c(P) \, d_c(P^*)$.
:::

::: solution exr:lgt-fermat
(a) Theo @cor:lgt-equilateral cho tam giác $XBC$, $\lvert PB \rvert + \lvert PC \rvert \ge \lvert PX \rvert$. Vậy tổng đã cho lớn hơn hoặc bằng $\lvert PA \rvert + \lvert PX \rvert \ge \lvert AX \rvert$.

(b) Đặt tên các đỉnh sao cho $A$, $B$, $C$ chạy ngược chiều kim đồng hồ. Khi đó $B$, $A$, $C$ và $C$, $B$, $A$ chạy theo chiều kim đồng hồ. Điểm $F$ nằm cùng phía với $A$ đối với đường thẳng $BC$, và cùng phía với $B$ đối với đường thẳng $CA$. Vì vậy $B$, $F$, $C$ và $C$, $F$, $A$ chạy theo chiều kim đồng hồ. Điểm $X$ nằm khác phía với $A$ đối với $BC$, nên $B$, $X$, $C$ và $C$, $B$, $X$ chạy ngược chiều kim đồng hồ. Theo @prop:dan-signed, $\measuredangle BFC \equiv 120^\circ$ và $\measuredangle BXC \equiv -60^\circ \equiv 120^\circ$. Vậy $F$ nằm trên đường tròn $\omega$ đi qua $B$, $C$, $X$ (@thm:dan-concyclic), và khác phía với $X$ đối với $BC$. Theo @cor:lgt-equilateral, $\lvert FB \rvert + \lvert FC \rvert = \lvert FX \rvert$. Tiếp theo, áp dụng @thm:dan-concyclic cho dây cung $CX$, ta được $\measuredangle CFX \equiv \measuredangle CBX \equiv -60^\circ \equiv 120^\circ \equiv \measuredangle CFA$. Ở đây $F$ và $B$ không nằm trên đường thẳng $CX$, vì $F$ nằm trên $\omega$ và khác $C$ và $X$. Vậy hai đường thẳng $FX$ và $FA$ trùng nhau, và $F$ nằm trên đường thẳng $AX$. Đường thẳng này cắt $BC$ tại một điểm $Y$ của cạnh, và chỉ những điểm nằm giữa $A$ và $Y$ mới nằm bên trong tam giác. Vậy $F$ nằm giữa $A$ và $X$, và $\lvert FA \rvert + \lvert FX \rvert = \lvert AX \rvert$.

(c) Với một điểm $F$ nằm bên trong tam giác, tia $BF$ nằm bên trong góc $ABC$. Tổng các góc của hai tam giác $FBC$ và $ABC$ cho $\angle BFC = \angle A + \angle ABF + \angle ACF > \angle A$. Vậy $\angle A < 120^\circ$, và với $B$ và $C$ cũng vậy.

(d) Đặt $\mathbf{e}_B = (B - A)/c$ và $\mathbf{e}_C = (C - A)/b$. Với một vectơ đơn vị $\mathbf{e}$ và mọi vectơ $\mathbf{w}$, $\lvert \mathbf{w} \rvert \ge \mathbf{e} \cdot \mathbf{w}$. Vậy ta có
$$ \lvert PB \rvert + \lvert PC \rvert \ge \mathbf{e}_B \cdot (B - P) + \mathbf{e}_C \cdot (C - P) = c + b - (\mathbf{e}_B + \mathbf{e}_C) \cdot (P - A) . $$
Ở đây $\lvert \mathbf{e}_B + \mathbf{e}_C \rvert^2 = 2 + 2\cos A \le 1$, nên số hạng cuối nhỏ hơn hoặc bằng $\lvert PA \rvert$. Vậy tổng đã cho lớn hơn hoặc bằng $b + c$, và $P = A$ cho đúng $b + c$.
:::

::: hint exr:lgt-erdos-mordell
Gọi $Y$ và $Z$ lần lượt là chân các đường vuông góc kẻ từ $P$ đến $CA$ và $AB$. Theo @prop:tcc-pedal-sides, $\lvert YZ \rvert = \lvert PA \rvert \sin A$. Nếu $y > 0$ và $z > 0$ thì hai tia $PY$ và $PZ$ lần lượt vuông góc với $CA$ và $AB$ và hướng ra ngoài tam giác. Vì vậy $\angle ZPY = 180^\circ - A$ và $\lvert YZ \rvert^2 = y^2 + z^2 + 2yz\cos A$. Công thức này cũng đúng khi $y = 0$ hoặc $z = 0$. Ta có
$$ y^2 + z^2 + 2yz\cos A - (y\sin C + z\sin B)^2 = (y\cos C - z\cos B)^2 , $$
nên $\lvert PA \rvert \ge (cy + bz)/a$. Hãy cộng ba bất đẳng thức loại này. Hệ số của $x$ là $b/c + c/b \ge 2$. Khi $P$ nằm bên trong tam giác, dấu bằng buộc $a = b = c$, rồi $x = y = z$. Khi $P$ nằm trên cạnh $BC$, các hệ số của $y$ và $z$ buộc $a = b = c$, và bất đẳng thức tại $B$ chỉ trở thành đẳng thức khi $z \cos A = x \cos C$, nên $z = 0$ và $P = B$. Tại đỉnh $A$, tổng bằng $b + c > 2h_a$.
:::

::: hint exr:lgt-imo2001-1
Chân đường cao $P$ nằm bên trong cạnh $BC$, và $\lvert PC \rvert = b\cos C = 2R \sin B \cos C$. Theo @prop:rax-power, $R^2 - \lvert OP \rvert^2 = \lvert PB \rvert \lvert PC \rvert$. Vì vậy $\lvert OP \rvert > \lvert PC \rvert$ khi và chỉ khi $R^2 > a \lvert PC \rvert$, tức là $4 \sin A \sin B \cos C < 1$. Ta có $4 \sin B \cos C = 2\bigl(\sin A - \sin(C - B)\bigr) \le 2(1 - \tfrac12) = 1$, và $\sin A < 1$. Trong tam giác $OPC$, góc đối diện với cạnh lớn hơn là góc lớn hơn, nên $\angle COP < \angle OCP$. Tam giác $OBC$ cân và có $\angle BOC = 2A$, nên $\angle OCP = 90^\circ - A$.
:::

::: hint exr:lgt-imo2001-5
Lấy bán kính đường tròn ngoại tiếp bằng $\tfrac12$, nên $a = \sin 60^\circ$, $b = \sin B$, $c = \sin C$. Dùng @thm:smr-angle-bisector để tính $\lvert BP \rvert$ và $\lvert AQ \rvert$, và dùng @exr:lgt-bisector-trig để tính $\lvert QB \rvert$. Đặt $u = \tfrac12 B - 30^\circ$, nên $-30^\circ < u < 30^\circ$. Khi đó $b + c = \sqrt3 \cos 2u$, $a + c = 2 \sin(60^\circ - u) \cos u$ và $b = 2 \sin(u + 30^\circ) \sin(60^\circ - u)$. Chia hai vế cho $c$, ta viết điều kiện thành $1 + \dfrac{a}{b + c} = \dfrac{b + 2a \cos\frac12 B}{a + c}$. Ở vế phải, thừa số $\sin(60^\circ - u)$ được rút gọn. Điều kiện trở thành
$$ \cos u \, (2\cos 2u + 1) = \cos 2u \, \bigl( 2\sin(u + 30^\circ) + \sqrt3 \bigr) . $$
Dùng @eq:lgt-product, ta đưa điều kiện này về dạng $\sin v \, (\cos v - \sqrt3 \sin w) = 0$, trong đó $v = \tfrac32 u - 15^\circ$ và $w = \tfrac12 u + 15^\circ$. Thừa số thứ hai bằng $2\sin(60^\circ - 2w)\sin w + \cos(60^\circ + w) > 0$. Vậy $v = 0$, và các góc là $A = 60^\circ$, $B = 80^\circ$, $C = 40^\circ$. Mọi bước đều làm ngược lại được, nên tam giác này có tính chất đã cho.
:::
