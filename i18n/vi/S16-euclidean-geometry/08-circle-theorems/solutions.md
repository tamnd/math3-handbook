---
title: "Lời giải"
source: content/S16-euclidean-geometry/08-circle-theorems/solutions.md
source_hash: "df898fe4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cir-chords
1. 5. Chân $M$ của đường vuông góc kẻ từ $O$ là trung điểm của dây cung, nên $MB = 12$, và $OM^2 = 13^2 - 12^2 = 25$.
2. @cor:cir-line-twice: một đường thẳng và một đường tròn có nhiều nhất hai điểm chung, dù bán kính bằng bao nhiêu.
3. 9 cm, theo @prop:cir-equal-chords.
:::

::: answer chk:cir-tangents
1. $PO = 13$. Tam giác $OAP$ vuông tại $A$ (@thm:cir-tangent-radius), nên $PO^2 = 5^2 + 12^2 = 169$.
2. Hai điểm, một điểm và không có điểm nào, theo @prop:cir-line-distance.
3. $50^\circ$. Các góc của hình cánh diều $OAPB$ tại $A$ và $B$ là góc vuông, và tổng bốn góc của nó bằng $360^\circ$, nên $\angle APB = 360^\circ - 90^\circ - 90^\circ - 130^\circ$.
:::

::: answer chk:cir-inscribed
1. $70^\circ$ trên cung lớn và $110^\circ$ trên cung nhỏ, theo @thm:cir-inscribed.
2. $56^\circ$. Theo @cor:cir-semicircle, $\angle ACB = 90^\circ$, nên $\angle ABC = 90^\circ - 34^\circ$.
3. Trong Trường hợp 3, tâm không nằm trong tam giác $ABC$. Vì vậy các góc của tam giác tại $A$, $B$ và $C$ không phải là tổng của các góc ở đáy, và phép tính của Trường hợp 2 không còn đúng.
:::

::: answer chk:cir-cyclic
1. $\angle C = 180^\circ - 75^\circ = 105^\circ$ và $\angle D = 180^\circ - 110^\circ = 70^\circ$, theo @thm:cir-cyclic.
2. Có. Hình cánh diều là tứ giác lồi, và $\angle B + \angle D = 90^\circ + 90^\circ = 180^\circ$, nên theo @thm:cir-cyclic-converse (áp dụng cho cặp $B$, $D$) nó là tứ giác nội tiếp.
3. $40^\circ$ ở phía bên kia, theo @thm:cir-tangent-chord, và $180^\circ - 40^\circ = 140^\circ$ ở cùng phía, như trong chứng minh của @thm:cir-cyclic.
:::

::: answer chk:cir-power
1. $PD = 6 \cdot 4 / 3 = 8$, theo @thm:cir-intersecting-chords.
2. $\sqrt{5 \cdot 20} = 10$, theo @prop:cir-tangent-secant.
3. Phương tích bằng $3^2 - 5^2 = -16$, và $PA \cdot PB = 16$, theo @prop:cir-power.
:::

## Lời giải các bài tập

::: solution exr:cir-chord-numbers
Theo @thm:cir-chord-perp, đường vuông góc kẻ từ $O$ cắt dây cung tại trung điểm của nó, nên theo định lý Pythagore $r^2 = d^2 + (c/2)^2$.

(a) $d^2 = 169 - 25 = 144$, nên $d = 12$.

(b) $(c/2)^2 = 625 - 49 = 576$, nên $c/2 = 24$ và $c = 48$.

(c) $r^2 = 36 + 64 = 100$, nên $r = 10$.
:::

::: solution exr:cir-words
(a) Đúng: đường kính là một đoạn thẳng có hai đầu mút nằm trên đường tròn.

(b) Đúng, theo định nghĩa tiếp tuyến của đường tròn (@def:cir-tangent).

(c) Đúng, theo @thm:cir-chord-perp (a).

(d) Sai. Góc nội tiếp bằng nửa góc ở tâm, khi chúng cùng chắn một cung nhỏ (@thm:cir-inscribed).

(e) Sai. Một hình thoi không phải hình vuông thì không phải là tứ giác nội tiếp (@ex:cir-rectangle-cyclic). Chỉ có hình chữ nhật là hình bình hành nội tiếp (@exr:cir-parallelogram).

(f) Đúng. Ba đỉnh của một tam giác không thẳng hàng, nên áp dụng được @prop:cir-three-points.
:::

::: solution exr:cir-angle-numbers
(a) $\angle ACB = 42^\circ$ theo @thm:cir-inscribed (a). Điểm $D$ nằm khác phía với $O$ đối với $AB$, nên $\angle ADB = 180^\circ - 42^\circ = 138^\circ$ theo @thm:cir-inscribed (b).

(b) $\angle AOB = 2 \cdot 62^\circ = 124^\circ$, và $\angle ADB = 180^\circ - 62^\circ = 118^\circ$.

(c) $\angle ACB = 90^\circ$ theo @cor:cir-semicircle, nên $\angle CBA = 90^\circ - 27^\circ = 63^\circ$.
:::

::: solution exr:cir-cyclic-numbers
(a) Theo @thm:cir-cyclic, $\angle C = 180^\circ - 68^\circ = 112^\circ$ và $\angle D = 180^\circ - 97^\circ = 83^\circ$.

(b) $2x + 3x = 180$, nên $x = 36$, và hai góc là $72^\circ$ và $108^\circ$.

(c) Hai góc $\angle ABC$ và $\angle CBE$ là hai góc kề bù, nên $\angle ABC = 106^\circ$. Khi đó $\angle D = 180^\circ - 106^\circ = 74^\circ$. Góc ngoài tại $B$ bằng góc trong tại đỉnh đối diện $D$.
:::

::: solution exr:cir-power-numbers
(a) $8 \cdot 3 = 4 \cdot PD$, nên $PD = 6$, theo @thm:cir-intersecting-chords.

(b) $PB = PA + AB = 16$, nên $PT^2 = 4 \cdot 16 = 64$ và $PT = 8$, theo @prop:cir-tangent-secant.

(c) $3 \cdot 10 = 5 \cdot PD$, nên $PD = 6$ và $CD = PD - PC = 1$, theo @prop:cir-secants.
:::

::: solution exr:cir-tangent-numbers
(a) Góc $\angle OAP$ là góc vuông (@thm:cir-tangent-radius), nên $PA^2 = 10^2 - 6^2 = 64$ và $PA = 8$.

(b) Các góc của hình cánh diều $OAPB$ tại $A$ và $B$ là góc vuông, nên $\angle AOB = 360^\circ - 180^\circ - \angle APB \approx 180^\circ - 74^\circ = 106^\circ$. @exr:cir-tangent-angle chứng minh quy tắc này.
:::

::: solution exr:cir-diameter-longest
Mọi đường kính đều có độ dài $2r$. Cho $AB$ là một dây cung không phải đường kính. Khi đó $O$ không nằm trên đường thẳng $AB$ (xem chứng minh của @thm:cir-chord-perp), và $OAB$ là một tam giác. Theo bất đẳng thức tam giác (@thm:iso-triangle-inequality), $AB < OA + OB = 2r$.
:::

::: solution exr:cir-parallel-chords
Trong tứ giác lồi $ABDC$, các cạnh là $AB$, $BD$, $DC$ và $CA$, và bốn đỉnh nằm trên đường tròn, nên nó là tứ giác nội tiếp. Hai góc đối tại $A$ và $D$ cho $\angle BAC + \angle BDC = 180^\circ$ (@thm:cir-cyclic). Hai đường thẳng $AB$ và $CD$ song song, và vì tứ giác lồi nên $B$ và $D$ nằm cùng phía đối với cát tuyến $AC$. Vậy tổng hai góc trong cùng phía bằng $180^\circ$: $\angle BAC + \angle ACD = 180^\circ$ (@thm:pll-parallel-alternate cùng với hai góc kề bù). Do đó $\angle ACD = \angle BDC$.

Hai điểm $B$ và $D$ nằm cùng phía đối với đường thẳng $AC$, nên theo @cor:cir-same-arc, $\angle ADC = \angle ABC$. Với cát tuyến $BC$, hai đường thẳng song song cho hai góc so le trong bằng nhau $\angle ABC = \angle BCD$, vì $A$ và $D$ nằm khác phía đối với $BC$ (@lem:pgm-diagonals). Vậy $\angle ADC = \angle BCD$.

Hai tam giác $ACD$ và $BDC$ có cạnh chung $CD$, $\angle ACD = \angle BDC$ và $\angle ADC = \angle BCD$. Theo trường hợp g.c.g (@thm:cgr-asa), với $A \to B$, $C \to D$, $D \to C$, chúng bằng nhau. Vậy $AC = BD$.
:::

::: solution exr:cir-tangent-angle
Theo @thm:cir-equal-tangents (c), đường thẳng $OP$ là đường trung trực của $AB$; gọi $Y$ là giao điểm của nó với $AB$, cũng là trung điểm của $AB$. Trong tam giác vuông $OAP$, các góc tại $O$ và $P$ là góc nhọn, nên chân $Y$ của đường vuông góc kẻ từ $A$ nằm giữa $O$ và $P$. Nếu không, một trong hai tam giác $AYO$ và $AYP$ sẽ có hai góc không nhỏ hơn $90^\circ$, trái với @cor:pll-one-obtuse. Vì $Y$ nằm giữa $A$ và $B$, nó nằm trong cả hai góc $\angle AOB$ và $\angle APB$, nên
$$\angle AOB + \angle APB = (\angle AOY + \angle YOB) + (\angle APY + \angle YPB).$$
Trong các tam giác vuông $OAP$ và $OBP$, tổng hai góc nhọn bằng $90^\circ$ (@cor:pll-angle-facts), nên $\angle AOP + \angle APO = 90^\circ$ và $\angle BOP + \angle BPO = 90^\circ$. Tổng bằng $180^\circ$.

Nếu $C$ nằm trên cung lớn thì nó nằm cùng phía với $O$, nên $\angle ACB = \tfrac{1}{2}\angle AOB$ theo @thm:cir-inscribed (a), và $\angle APB = 180^\circ - 2\angle ACB$.
:::

::: solution exr:cir-pitot
Gọi $K$, $L$, $M$ và $N$ là các tiếp điểm của đường tròn với $AB$, $BC$, $CD$ và $DA$. Theo @thm:cir-equal-tangents (a), hai đoạn tiếp tuyến kẻ từ mỗi đỉnh bằng nhau: $AK = AN = a$, $BK = BL = b$, $CL = CM = c$ và $DM = DN = d$. Mỗi tiếp điểm nằm trên cạnh tương ứng, nên $AB = a + b$, $CD = c + d$, $BC = b + c$ và $DA = d + a$. Cả hai tổng $AB + CD$ và $BC + DA$ đều bằng $a + b + c + d$.
:::

::: solution exr:cir-parallelogram
Hình bình hành có các góc đối bằng nhau, $\angle A = \angle C$ (@thm:pgm-properties). Nếu nó là tứ giác nội tiếp thì $\angle A + \angle C = 180^\circ$ (@thm:cir-cyclic), nên $\angle A = \angle C = 90^\circ$, và tương tự $\angle B = \angle D = 90^\circ$. Vậy nó là hình chữ nhật.

Cho $ABCD$ là một hình thang với $AB \parallel DC$; nó là tứ giác lồi. Hai đường thẳng song song cho $\angle A + \angle D = 180^\circ$ và $\angle B + \angle C = 180^\circ$, vì đó là các cặp góc trong cùng phía đối với các cát tuyến $AD$ và $BC$. Nếu $ABCD$ là tứ giác nội tiếp thì $\angle A + \angle C = 180^\circ$, nên $\angle C = \angle D$, và $\angle A = 180^\circ - \angle D = 180^\circ - \angle C = \angle B$. Ngược lại, nếu $\angle A = \angle B$ thì $\angle A + \angle C = \angle B + \angle C = 180^\circ$, và theo @thm:cir-cyclic-converse $ABCD$ là tứ giác nội tiếp.
:::

::: solution exr:cir-median-right
Điểm $M$ là trung điểm của $AB$, nên $MA = MB = \tfrac{1}{2}AB = MC$. Vậy $A$, $B$ và $C$ nằm trên đường tròn tâm $M$ bán kính $MA$, và $AB$ là một đường kính của đường tròn này. Theo @cor:cir-semicircle (a), $\angle ACB = 90^\circ$.
:::

::: solution exr:cir-horizon
Tính theo kilômét, với $2R = 12\,742$. Như trong @ex:cir-horizon, khoảng cách đến đường chân trời từ độ cao $h$ là $\sqrt{h(2R + h)}$. Với hải đăng, $\sqrt{0.045 \cdot 12\,742.045} \approx \sqrt{573.4} \approx 23.9$ km. Với con tàu, $\sqrt{0.010 \cdot 12\,742.01} \approx \sqrt{127.4} \approx 11.3$ km. Tia nhìn giữa hai ngọn đèn phải đi phía trên mặt biển. Ở khoảng cách xa nhất, nó chạm mặt biển tại một điểm nằm trên đường chân trời của cả hai ngọn đèn, nên khoảng cách xấp xỉ $23.9 + 11.3 = 35.2$ km.
:::

::: solution exr:cir-common-chord
Hai tâm khác nhau: hai đường tròn cùng tâm và có một điểm chung thì có cùng bán kính, nên chúng là cùng một đường tròn. Tâm $O_1$ cách đều $A$ và $B$, vì cả hai điểm đều nằm trên đường tròn thứ nhất, và điều tương tự đúng với $O_2$. Theo @thm:iso-perp-bisector, cả hai tâm nằm trên đường trung trực của $AB$. Hai điểm phân biệt xác định một đường thẳng, nên đường thẳng $O_1 O_2$ chính là đường trung trực này.
:::

::: solution exr:cir-altitudes
Các góc $\angle BEC$ và $\angle BFC$ là góc vuông, nên theo @cor:cir-semicircle (b), các điểm $E$ và $F$ nằm trên đường tròn đường kính $BC$. Trong một tam giác nhọn, chân các đường vuông góc nằm trên các cạnh, nên $E$ nằm giữa $A$ và $C$, và $F$ nằm giữa $A$ và $B$.

Hai điểm $E$ và $B$ nằm khác phía đối với đường thẳng $CF$. Thật vậy, $F$ nằm giữa $A$ và $B$, nên $A$ và $B$ nằm khác phía, và $E$ nằm trên tia $CA$, nên nó nằm cùng phía với $A$. Như trong chứng minh của @thm:cir-cyclic, $\angle FEC + \angle FBC = 180^\circ$. Hai góc $\angle AEF$ và $\angle FEC$ là hai góc kề bù, nên $\angle AEF = 180^\circ - \angle FEC = \angle FBC = \angle ABC$.
:::

::: solution exr:cir-arc-locus
Gọi $M$ là trung điểm của $AB$. Điểm này nằm bên trong đường tròn (@lem:cir-inside), nên đường thẳng $MP$ là một cát tuyến, và nó cắt đường tròn tại một điểm $P'$ của tia $MP$. Điểm $P'$ nằm cùng phía với $P$ và $C$ đối với $AB$ (@lem:prf-ray-one-side), nên $\angle AP'B = \angle ACB = \angle APB$ theo @cor:cir-same-arc. Nếu $P \ne P'$ thì một trong hai điểm nằm giữa $M$ và điểm kia, và lập luận về góc ngoài trong chứng minh của @thm:cir-cyclic-converse cho thấy các góc tại $P$ và $P'$ khác nhau. Vậy $P = P'$.
:::

::: solution exr:cir-tangent-chord-converse
Tiếp tuyến tại $A$ không phải là đường thẳng $AB$, nên nó có các điểm ở cả hai phía của $AB$; gọi $T'$ là một điểm như vậy nằm cùng phía với $T$. Theo @thm:cir-tangent-chord, $\angle T'AB = \angle ACB = \angle TAB$. Hai tia $AT$ và $AT'$ nằm cùng phía đối với đường thẳng $AB$ và tạo với $AB$ cùng một góc, nên theo Tiên đề 4 (b) chúng trùng nhau. Vậy $T$ nằm trên tiếp tuyến tại $A$.
:::

::: solution exr:cir-two-tangent-circles
Gọi $O_1$ và $O_2$ là hai tâm. Cả hai bán kính $O_1 P$ và $O_2 P$ đều vuông góc với $\ell$ (@thm:cir-tangent-radius), và hai đường tròn nằm khác phía đối với $\ell$, nên $P$ nằm giữa $O_1$ và $O_2$ trên cùng một đường thẳng $m \perp \ell$.

Nếu đường thẳng $AB$ là $m$ thì các tiếp tuyến tại $A$ và $B$ đều vuông góc với $m$, nên chúng song song. Ngược lại, các tam giác $O_1 PA$ và $O_2 PB$ là tam giác cân. Các góc của chúng tại $P$ là hai góc đối đỉnh, nên bằng nhau, và do đó các góc ở đáy cũng bằng nhau: $\angle O_1 AP = \angle O_2 BP$. Đây là hai góc so le trong của hai đường thẳng $O_1 A$, $O_2 B$ với cát tuyến $AB$, nên $O_1 A \parallel O_2 B$ (@thm:pll-alternate-parallel). Tiếp tuyến tại $A$ vuông góc với $O_1 A$, nên nó cũng vuông góc với $O_2 B$ (@cor:pll-perp-to-parallel). Tiếp tuyến tại $B$ cũng vuông góc với $O_2 B$. Hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thì song song (@cor:pll-corresponding-parallel), nên chỉ cần chỉ ra hai tiếp tuyến là hai đường thẳng phân biệt. Tiếp tuyến tại $A$ chỉ cắt đường tròn thứ nhất tại $A$, còn đường thẳng $AB$ chứa thêm điểm $P \ne A$ của đường tròn đó, nên tiếp tuyến tại $A$ không phải là đường thẳng $AB$. Một đường thẳng đi qua cả $A$ và $B$ là đường thẳng $AB$, nên tiếp tuyến tại $A$ không đi qua $B$, và nó không phải là tiếp tuyến tại $B$. Vậy hai tiếp tuyến phân biệt, và chúng song song.
:::

::: solution exr:cir-all-isosceles
(a) Theo @thm:cir-inscribed, một góc nội tiếp bằng nửa số đo của cung bị chắn. Hai góc bằng nhau $\angle BAP$ và $\angle CAP$ chắn các cung $BP$ và $CP$ không chứa $A$, nên hai cung này có số đo bằng nhau. Cả hai đều nhỏ hơn $180^\circ$, vì mỗi góc bằng nửa $\angle A < 180^\circ$, nên chúng là các cung nhỏ với các góc ở tâm bằng nhau $\angle BOP = \angle COP$. Theo @prop:cir-equal-chords, $PB = PC$, và theo @thm:iso-perp-bisector, $P$ nằm trên đường trung trực của $BC$.

Đường phân giác tại $A$ và đường trung trực của $BC$ là hai đường thẳng phân biệt. Nếu chúng trùng nhau thì $A$ nằm trên đường trung trực của $BC$, và $AB = AC$. Hai đường thẳng phân biệt cắt nhau tại nhiều nhất một điểm, nên $P$ là giao điểm của chúng, chính là điểm $P$ của @pit:cgr-all-isosceles.

(b) Đoạn thẳng $BC$ cắt đường thẳng $AP$ tại $D$, nên $B$ và $C$ nằm khác phía đối với đường thẳng $AP$. Cả hai điểm nằm trên đường tròn, nên như trong chứng minh của @thm:cir-cyclic với dây cung $AP$, $\angle ABP + \angle ACP = 180^\circ$. Nếu cả hai đều là góc vuông thì các tam giác $ABP$ và $ACP$ có góc vuông tại $B$ và $C$, có các góc bằng nhau tại $A$ và có cạnh chung $AP$. Theo trường hợp g.g.c (@thm:pll-aas), chúng bằng nhau, và $AB = AC$.

(c) Theo (b), một trong hai góc là góc tù và góc kia là góc nhọn. Đặt tên các điểm sao cho $\angle ABP > 90^\circ > \angle ACP$.

Chân $E$ không phải là $B$, vì $\angle ABP \ne 90^\circ$. Nếu $E$ nằm trên tia $BA$ thì tam giác $PBE$ có một góc vuông tại $E$ và góc tù $\angle PBE = \angle PBA$ tại $B$, trái với @cor:pll-one-obtuse. Vậy $E$ nằm trên tia đối của tia $BA$: nó nằm trên đường thẳng $AB$ về phía sau $B$, ngoài cạnh $AB$.

Chân $F$ không phải là $C$, vì $\angle ACP \ne 90^\circ$, và không phải là $A$, vì $\angle PAC = \tfrac{1}{2}\angle A < 90^\circ$. Nếu $F$ nằm về phía sau $C$ thì tam giác $PCF$ có một góc vuông tại $F$ và góc $\angle PCF = 180^\circ - \angle ACP > 90^\circ$ tại $C$. Nếu $F$ nằm về phía sau $A$ thì tam giác $PAF$ có một góc vuông tại $F$ và góc $\angle PAF = 180^\circ - \angle PAC > 90^\circ$ tại $A$. Cả hai đều không thể xảy ra, nên $F$ nằm giữa $A$ và $C$, trên cạnh tương ứng.

Vậy ở bước 4 của chứng minh sai, $AC = AF + FC$ nhưng $AB = AE - EB$, và kết luận không còn đúng.
:::

::: solution exr:cir-power-line
Điểm $P$ nằm trên đường thẳng $AB$ nhưng không nằm giữa $A$ và $B$, nên theo @lem:cir-inside nó nằm bên ngoài cả hai đường tròn. Gọi $PT_1$ và $PT_2$ là các đoạn tiếp tuyến đến hai đường tròn. Theo @prop:cir-tangent-secant, $PT_1^2 = PA \cdot PB$ và $PT_2^2 = PA \cdot PB$. Vậy $PT_1 = PT_2$.

Cho một tiếp tuyến chung tiếp xúc với hai đường tròn tại $T_1$ và $T_2$, và cắt đường thẳng $AB$ tại $M$. Mỗi điểm của một tiếp tuyến khác tiếp điểm đều nằm bên ngoài đường tròn, nên theo @lem:cir-inside, $M$ không nằm giữa $A$ và $B$. Nếu $M$ trùng $A$ thì $A$ nằm trên cả hai tiếp tuyến, nên nó là tiếp điểm của mỗi tiếp tuyến, và $T_1 = T_2 = A$. Điều này không thể xảy ra. Khi đó cả hai tâm nằm trên đường vuông góc với tiếp tuyến tại $A$ (@thm:cir-tangent-radius). Chúng cũng nằm trên đường trung trực của $AB$, là đường không đi qua $A$. Hai đường thẳng này khác nhau, nên chúng có nhiều nhất một điểm chung. Vậy hai đường tròn có cùng tâm và cùng đi qua $A$, nên chúng là cùng một đường tròn. Cũng như vậy, $M$ không trùng $B$. Vậy theo phần đầu, $MT_1 = MT_2$. Vì $T_1 \ne T_2$ nằm trên một đường thẳng đi qua $M$, và $M$ cách đều chúng, nên $M$ là trung điểm của $T_1 T_2$.
:::
