---
title: Lời giải
source: content/S16-euclidean-geometry/04-isosceles-and-bisectors/solutions.md
source_hash: "ceb10649"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:iso-converse
1. $\angle X = \angle Z$, nên hai cạnh đối diện với chúng bằng nhau: $YZ = XY$. $\angle Y = 180^\circ - 144^\circ = 36^\circ$.
2. $180^\circ - 2 \cdot 35^\circ = 110^\circ$.
3. $4x + 40 = 180$, nên $x = 35$, và các góc là $70^\circ$, $70^\circ$ và $40^\circ$. Hai góc bằng nhau, nên tam giác là tam giác cân theo @thm:iso-converse.
4. Theo @prop:iso-apex-line, tia phân giác của $\angle A$ là đường thẳng đi qua trung điểm của $BC$ và vuông góc với $BC$. Vậy $BD = 5$ cm và $\angle ADB = 90^\circ$.
:::

::: answer chk:iso-larger-side
1. $\angle C = 180^\circ - 72^\circ - 54^\circ = 54^\circ$. Góc lớn nhất là $\angle A$, nên cạnh dài nhất là $BC$. Vì $\angle B = \angle C$ nên hai cạnh $AC$ và $AB$ bằng nhau.
2. Góc đối diện với cạnh 8.
3. $KL = LM$, nên $\angle M = \angle K$ (các góc đối diện với $KL$ và $LM$). Cạnh dài nhất là $KM = 9$, nên góc lớn nhất là $\angle L$.
:::

::: answer chk:iso-triangle-inequality
1. Có: $6 + 7 = 13 > 12$. Không: $6 + 7 = 13$ không lớn hơn 13.
2. $7 - 3 < x < 7 + 3$, nên $x$ là 5, 6, 7, 8 hoặc 9.
3. $AB + BC = AC$, nên ba điểm thẳng hàng và $B$ nằm giữa $A$ và $C$.
:::

::: answer chk:iso-shortest
1. Không: theo @thm:iso-shortest, mọi đoạn thẳng từ $P$ đến $\ell$ đều dài ít nhất 5 cm. Không: chỉ đoạn thẳng đến chân đường vuông góc dài 5 cm, các đoạn khác dài hơn.
2. Có, theo trường hợp cạnh huyền-cạnh góc vuông (@thm:iso-rhs).
3. Có, theo trường hợp c.g.c: góc vuông xen giữa hai cạnh góc vuông. Hãy cho cạnh góc vuông 5 của tam giác này tương ứng với cạnh góc vuông 5 của tam giác kia.
:::

::: answer chk:iso-perp-bisector
1. $MA = 5$ cm, và $\angle PMA = 90^\circ$ theo @thm:iso-perp-bisector.
2. Đường tròn tâm $O$ bán kính 3 cm.
3. $90^\circ$, vì đường thẳng $PQ$ là đường trung trực của $AB$ (@cor:iso-two-points).
:::

::: answer chk:iso-angle-bisector
1. 4 cm, theo @thm:iso-angle-bisector (a).
2. $35^\circ$. Góc này nhỏ hơn $90^\circ$, nên các chân nằm trên hai cạnh (@exr:iso-feet-on-arms), và theo @thm:iso-angle-bisector (b), $P$ nằm trên tia phân giác.
3. Để chứng minh rằng các chân nằm trên hai cạnh của góc: một tam giác không thể có một góc vuông và một góc tù.
:::

## Bài tập

::: solution exr:iso-find-angles
(a) $\angle R = 180^\circ - 40^\circ - 70^\circ = 70^\circ = \angle Q$. Hai cạnh đối diện với $Q$ và $R$ bằng nhau: $PR = PQ$ (@thm:iso-converse).

(b) $2\angle C + 2\angle C + \angle C = 180^\circ$, nên $\angle C = 36^\circ$ và $\angle A = \angle B = 72^\circ$. Hai cạnh đối diện với $A$ và $B$ bằng nhau: $BC = AC$.

(c) $\angle X = 180^\circ - 120^\circ = 60^\circ$ (hai góc kề bù), nên $\angle Z = 60^\circ$. Cả ba góc bằng nhau, và tam giác là tam giác đều theo @cor:iso-equilateral.
:::

::: solution exr:iso-order-sides
(a) $\angle C = 70^\circ$. Theo @thm:iso-larger-side, thứ tự của các cạnh là thứ tự của các góc đối diện: $BC < AC < AB$.

(b) Góc đối diện với $DE$ là $\angle F$, đối diện với $EF$ là $\angle D$, đối diện với $DF$ là $\angle E$. Vậy $\angle F < \angle D < \angle E$.
:::

::: solution exr:iso-which-lengths
(a) Không, $4 + 5 < 10$. Không có ba điểm nào có các khoảng cách này, vì $AB + BC \ge AC$ với mọi điểm. (b) Có, $6 + 6 > 11$. (c) Không, $1.5 + 2.5 = 4$: ba điểm thẳng hàng, và điểm có khoảng cách 1,5 và 2,5 đến hai điểm kia nằm giữa chúng. (d) Có, $7 + 24 > 25$.
:::

::: solution exr:iso-isosceles-third
Theo @cor:iso-difference, $9 < x < 21$, nên $x$ là một trong 11 số từ 10 đến 20. Nếu tam giác là tam giác cân thì $x$ bằng 6 hoặc 15, và chỉ 15 thỏa mãn. Chu vi là $6 + 15 + 15 = 36$ cm.
:::

::: solution exr:iso-locus-words
(a) Các điểm nằm trên đường trung trực của $AB$ và trên đường tròn tâm $A$ bán kính 5 cm. Có hai điểm như vậy, mỗi điểm nằm ở một phía của $AB$, và mỗi điểm cách trung điểm của $AB$ 4 cm (theo định lý Pythagore, $\sqrt{25 - 9} = 4$).

(b) Hai đường thẳng song song với $\ell$, mỗi đường nằm ở một phía của $\ell$, và mỗi đường cách $\ell$ 2 cm.

(c) Tia phân giác của góc vuông, bỏ đi đỉnh của nó, theo @thm:iso-angle-bisector và @exr:iso-feet-on-arms.
:::

::: solution exr:iso-true-false
(a) Đúng: hai góc bằng nhau (@thm:iso-converse). (b) Đúng: $AB$ đối diện với $\angle C$ và $AC$ đối diện với $\angle B$ (@thm:iso-larger-side). (c) Đúng, theo @cor:iso-longest-side. (d) Sai: góc lớn nhất đối diện với cạnh dài nhất, là 5.
:::

::: solution exr:iso-distance-numbers
(a) Không: mọi đoạn thẳng từ $P$ đến $\ell$ đều dài ít nhất 6 cm (@thm:iso-shortest). Với 6 cm, có một điểm, đó là chân $F$. Với 10 cm, có hai điểm, mỗi điểm ở một phía của $F$ (@ex:iso-rhs-use cho thấy chúng cách đều $F$).

(b) $FQ = \sqrt{10^2 - 6^2} = 8$ cm.
:::

::: solution exr:iso-apex-bisector
Lấy $X$ trên tia đối của tia $AB$, sao cho $\angle XAC$ là góc ngoài tại $A$, và gọi $AY$ là đường phân giác của nó, với $AY \parallel BC$. Khi đó $\angle YAC = \angle C$ (hai góc so le trong) và $\angle XAY = \angle B$ (hai góc đồng vị), theo @thm:pll-parallel-alternate. Vì $\angle XAY = \angle YAC$ nên ta có $\angle B = \angle C$, và $AB = AC$ theo @thm:iso-converse.
:::

::: solution exr:iso-equal-altitudes
Hai tam giác $BEC$ và $CFB$ có góc vuông tại $E$ và $F$, cạnh huyền chung $BC$, và $BE = CF$. Theo @thm:iso-rhs, với $B \leftrightarrow C$, $E \leftrightarrow F$, $C \leftrightarrow B$, chúng bằng nhau. Vậy $\angle ECB = \angle FBC$. Vì $E$ nằm trên đoạn thẳng $AC$ và $F$ nằm trên $AB$, điều này nói rằng $\angle C = \angle B$, và $AB = AC$ theo @thm:iso-converse.
:::

::: solution exr:iso-converse-alt
Cho $\angle B = \angle C$, và giả sử $AB \ne AC$; chẳng hạn $AC > AB$ (trường hợp kia tương tự, với $B$ và $C$ đổi chỗ cho nhau). Theo @thm:iso-larger-side (a), $\angle B > \angle C$, mâu thuẫn. Vậy $AB = AC$.

Chứng minh của @thm:iso-larger-side (a) dùng Tiên đề 2, định lý về hai góc ở đáy, bất đẳng thức góc ngoài và Tiên đề 4 (c). Nó không dùng @thm:iso-converse, nên chứng minh mới không bị vòng quanh.
:::

::: solution exr:iso-hypotenuse
$AB > AC$ và $AB > BC$ theo @cor:iso-longest-side. $AB < AC + BC$ là bất đẳng thức tam giác. Cộng $AC < AB$ và $BC < AB$, ta được $AC + BC < 2AB$.
:::

::: solution exr:iso-cevian-shorter
Hai góc $\angle ADB$ và $\angle ADC$ là hai góc kề bù, nên một trong hai góc lớn hơn hoặc bằng $90^\circ$. Nếu $\angle ADB \ge 90^\circ$ thì nó là góc lớn nhất của $\triangle ADB$, nên $AB > AD$ theo @cor:iso-longest-side (hoặc @thm:iso-larger-side nếu nó bằng $90^\circ$). Nếu $\angle ADC \ge 90^\circ$ thì tương tự $AC > AD$, và $AB > AC > AD$.
:::

::: solution exr:iso-quadrilateral-diagonals
Trong các tam giác $OAB$, $OBC$, $OCD$ và $ODA$, bất đẳng thức tam giác cho $AB < OA + OB$, $BC < OB + OC$, $CD < OC + OD$ và $DA < OD + OA$. Cộng lại, $p < 2(OA + OC) + 2(OB + OD) = 2(AC + BD)$, vì $O$ nằm giữa $A$ và $C$ và nằm giữa $B$ và $D$.

Trong các tam giác $ABC$, $ACD$, $ABD$ và $BCD$: $AC < AB + BC$, $AC < CD + DA$, $BD < AB + DA$ và $BD < BC + CD$. Cộng lại, $2(AC + BD) < 2p$.
:::

::: solution exr:iso-half-perimeter
Bất đẳng thức tam giác trong các tam giác $PAB$, $PBC$ và $PCA$ cho $PA + PB > AB$, $PB + PC > BC$ và $PC + PA > CA$. Cộng lại, $2(PA + PB + PC) > AB + BC + CA$.
:::

::: solution exr:iso-three-villages
Giả sử có hai điểm $P \ne Q$, mỗi điểm cách đều $A$, $B$ và $C$. Theo @cor:iso-two-points, đường thẳng $PQ$ là đường trung trực của $AB$ và cũng là đường trung trực của $BC$. Vậy hai đường thẳng $AB$ và $BC$ đều vuông góc với $PQ$, và cả hai đều đi qua $B$. Theo @thm:pll-perpendicular-exists, chỉ có một đường thẳng như vậy, nên $A$, $B$ và $C$ nằm trên một đường thẳng. Điều này mâu thuẫn với giả thiết.
:::

::: solution exr:iso-find-error
Câu đầu tiên lấy $m$ đi qua $P$. Đó chính là điều ta muốn chứng minh, nên chứng minh bị vòng quanh (@pit:prf-circular). Hơn nữa, chứng minh này chỉ ra $PA = PB$, điều đã cho trong giả thiết. Một chứng minh đúng là nửa sau của chứng minh @thm:iso-perp-bisector: nối $P$ với trung điểm $M$, chứng minh $\triangle PMA \cong \triangle PMB$ theo trường hợp c.c.c, và kết luận rằng $PM \perp AB$.
:::

::: solution exr:iso-feet-on-arms
Vì $P$ nằm trong góc nên $\angle AOP < \angle AOB \le 90^\circ$ theo Tiên đề 4 (c). Nếu $F = O$ thì $\angle AOP = 90^\circ$, điều này sai. Nếu $F$ nằm trên tia đối của tia $OA$ thì $\angle POF = 180^\circ - \angle AOP > 90^\circ$, và $\triangle POF$ có một góc vuông tại $F$ và một góc tù tại $O$, trái với @thm:pll-angle-sum. Vậy $F$ nằm trên tia $OA$ và $F \ne O$.
:::

::: hint exr:iso-two-lines-locus
Gọi $F$ và $G$ là các chân trên $\ell_1$ và $\ell_2$. Trước hết hãy chứng minh rằng $F \ne O$ và $G \ne O$ khi $PF = PG$. Sau đó dùng trường hợp cạnh huyền-cạnh góc vuông trong các tam giác $OFP$ và $OGP$.
:::

::: solution exr:iso-two-lines-locus
Gọi $F$ và $G$ là chân các đường vuông góc kẻ từ $P$ đến $\ell_1$ và $\ell_2$.

Cho đường thẳng $OP$ chia đôi một trong bốn góc. Đường thẳng $OP$ gồm hai tia đối nhau. Nếu một tia chia đôi một góc thì tia kia chia đôi góc đối đỉnh với góc đó, theo @thm:prf-vertical-angles. Vậy tia $OP$ chia đôi một trong bốn góc, và @thm:iso-angle-bisector (a) cho $PF = PG$.

Ngược lại, cho $PF = PG$. Điểm $P$ không nằm trên đường thẳng nào trong hai đường thẳng: nếu $P$ nằm trên $\ell_1$ thì $PF = 0 = PG$ và $P$ nằm trên cả hai đường thẳng, nên $P = O$. Vậy $P$ nằm trong một trong bốn góc. Gọi $r_1$ trên $\ell_1$ và $r_2$ trên $\ell_2$ là hai cạnh của góc đó, $\theta$ là số đo của nó, và $a$ là góc giữa $r_1$ và tia $OP$. Theo Tiên đề 4 (c), góc giữa tia $OP$ và $r_2$ bằng $\theta - a$. Nếu $F$ nằm trên $r_1$ thì $\angle FOP = a$; nếu $F$ nằm trên tia đối thì $\angle FOP = 180^\circ - a$ (hai góc kề bù). Tương tự, $\angle GOP$ bằng $\theta - a$ hoặc $180^\circ - \theta + a$.

Các chân khác $O$: nếu $F = O$ thì $PG = PF = PO$, nên $G = O$ theo @thm:iso-shortest, và cả hai đường thẳng đều vuông góc với $OP$ tại $O$, trái với @thm:prf-perpendicular-unique. Vậy các tam giác vuông $OFP$ và $OGP$ tồn tại. Chúng có chung cạnh huyền $OP$ và $PF = PG$, nên chúng bằng nhau theo @thm:iso-rhs, và $\angle FOP = \angle GOP$. Trong bốn trường hợp, hai trường hợp cho $\theta = 180^\circ$, điều này sai. Hai trường hợp còn lại cho $a = \theta - a$ và $180^\circ - a = 180^\circ - \theta + a$. Cả hai đều nói rằng $\theta = 2a$, nên tia $OP$ chia đôi góc giữa $r_1$ và $r_2$.
:::

::: hint exr:iso-inside-point
Dùng bất đẳng thức tam giác hai lần, trong $\triangle PDC$ và trong $\triangle BAD$.
:::

::: solution exr:iso-inside-point
Trong $\triangle PDC$, $PC < PD + DC$. Vậy
$$PB + PC < PB + PD + DC = BD + DC,$$
vì $P$ nằm giữa $B$ và $D$. Trong $\triangle BAD$, $BD < BA + AD$. Vậy
$$BD + DC < BA + AD + DC = AB + AC,$$
vì $D$ nằm giữa $A$ và $C$. Gộp lại, $PB + PC < AB + AC$. Đây là Mệnh đề I.21 của Euclid.
:::

::: hint exr:iso-ssa-larger
Nếu $AC < DF$, hãy chọn $G$ trên tia $DF$ với $DG = AC$, và xét $\triangle EGF$.
:::

::: solution exr:iso-ssa-larger
Nếu $AC = DF$ thì hai tam giác bằng nhau theo trường hợp c.g.c. Giả sử $AC \ne DF$, chẳng hạn $AC < DF$ (trường hợp kia tương tự, với hai tam giác đổi chỗ cho nhau). Trên tia $DF$, chọn $G$ với $DG = AC$; khi đó $G$ nằm giữa $D$ và $F$. Theo trường hợp c.g.c, $\triangle ABC \cong \triangle DEG$, nên $EG = BC = EF$. Trong tam giác cân $EGF$, hai góc ở đáy $\angle EGF$ và $\angle EFG$ bằng nhau, và tổng của chúng nhỏ hơn $180^\circ$, nên $\angle EGF < 90^\circ$. Vậy $\angle EGD = 180^\circ - \angle EGF > 90^\circ$, và trong $\triangle DEG$, cạnh $DE$ đối diện với góc này là cạnh dài nhất (@cor:iso-longest-side): $DE > EG$. Điều này nói rằng $AB > BC$, trái với $BC \ge AB$. Vậy $AC = DF$.
:::

::: hint exr:iso-polygon-inequality
Dùng quy nạp theo $n$, và bất đẳng thức $AB + BC \ge AC$ với ba điểm bất kỳ.
:::

::: solution exr:iso-polygon-inequality
Với $n = 2$, cả hai vế đều bằng $A_1A_2$. Giả sử khẳng định đúng với $n$ điểm, và lấy $n + 1$ điểm. Theo khẳng định cho $A_1, \ldots, A_n$,
$$A_1A_n \le A_1A_2 + \cdots + A_{n-1}A_n.$$
Với ba điểm bất kỳ, $A_1A_{n+1} \le A_1A_n + A_nA_{n+1}$: đây là bất đẳng thức tam giác khi ba điểm không thẳng hàng, và nó suy ra từ tiên đề thước thẳng (Tiên đề 2) khi ba điểm thẳng hàng. Vậy
$$A_1A_{n+1} \le A_1A_2 + \cdots + A_{n-1}A_n + A_nA_{n+1}.$$
:::

::: hint exr:iso-heron-reflection
Lấy điểm đối xứng của $B$ qua $\ell$: gọi $H$ là chân đường vuông góc kẻ từ $B$, và $B'$ là điểm trên tia đối của tia $HB$ với $HB' = HB$. Khi đó $XB = XB'$ với mỗi $X$ trên $\ell$.
:::

::: solution exr:iso-heron-reflection
Cho $H$ và $B'$ như trong gợi ý. Đường thẳng $\ell$ vuông góc với $BB'$ tại trung điểm $H$ của nó, nên nó là đường trung trực của $BB'$, và $XB = XB'$ với mỗi $X$ của $\ell$ (@thm:iso-perp-bisector). Hai điểm $A$ và $B'$ nằm ở hai phía khác nhau của $\ell$, nên đoạn thẳng $AB'$ cắt $\ell$ tại một điểm $X_0$ (Tiên đề 3). Với mọi $X$ của $\ell$,
$$AX + XB = AX + XB' \ge AB' = AX_0 + X_0B' = AX_0 + X_0B,$$
và bất đẳng thức là chặt trừ khi $X$ nằm trên đoạn thẳng $AB'$, tức là trừ khi $X = X_0$. Vậy $X_0$ là điểm tốt nhất. Tại $X_0$, hai đường thẳng $X_0A$ và $X_0B$ tạo với $\ell$ hai góc bằng nhau: góc tới bằng góc phản xạ.
:::

::: hint exr:iso-median-half-sum
Kéo dài $AM$ về phía $M$ đến $D$ với $MD = AM$, và so sánh $\triangle AMB$ với $\triangle DMC$.
:::

::: solution exr:iso-median-half-sum
Chọn $D$ trên tia đối của tia $MA$ với $MD = MA$. Hai tam giác $AMB$ và $DMC$ có $MA = MD$, $MB = MC$, và các góc tại $M$ bằng nhau (hai góc đối đỉnh, @thm:prf-vertical-angles). Theo trường hợp c.g.c, chúng bằng nhau, nên $DC = AB$. Điểm $C$ không nằm trên đường thẳng $AD$, vì đường thẳng đó chỉ cắt đường thẳng $BC$ tại $M$. Trong $\triangle ACD$, $AD < AC + CD$, tức là $2AM < AC + AB$.
:::

::: hint exr:iso-hinge
Chép $\triangle DEF$ lên $AB$: lấy $G$ nằm cùng phía với $C$ đối với $AB$ sao cho $\angle BAG = \angle EDF$ và $AG = AC$. Sau đó cho tia phân giác của $\angle GAC$ cắt $BC$ tại $K$, và chứng minh $KG = KC$.
:::

::: solution exr:iso-hinge
Theo Tiên đề 4 (b) và Tiên đề 2, chọn $G$ nằm cùng phía với $C$ đối với đường thẳng $AB$ sao cho $\angle BAG = \angle D$ và $AG = DF = AC$. Vì $\angle BAG < \angle BAC$ nên tia $AG$ nằm trong $\angle BAC$, và $G \ne C$. Theo trường hợp c.g.c, $\triangle ABG \cong \triangle DEF$, nên $BG = EF$.

Tia phân giác của $\angle GAC$ nằm trong $\angle BAC$, nên nó cắt đoạn thẳng $BC$ tại một điểm $K$. Hai tam giác $AGK$ và $ACK$ có $AG = AC$, cạnh chung $AK$ và các góc tại $A$ bằng nhau, nên chúng bằng nhau theo trường hợp c.g.c, và $KG = KC$. Khi đó
$$BC = BK + KC = BK + KG \ge BG = EF.$$
Dấu bằng chỉ xảy ra khi $K$ nằm trên đoạn thẳng $BG$. Khi đó $G$ nằm trên đường thẳng $BC$, trên tia $KC$, với $KG = KC$, nên $G = C$, điều này sai. Vậy $BC > EF$.

Mệnh đề đảo: nếu $AB = DE$, $AC = DF$ và $BC > EF$ thì $\angle A > \angle D$. Nếu $\angle A = \angle D$ thì trường hợp c.g.c cho $BC = EF$; nếu $\angle A < \angle D$ thì định lý cho $BC < EF$. Cả hai đều mâu thuẫn với $BC > EF$.
:::

::: hint exr:iso-steiner-lehmus
Giả sử $\angle B > \angle C$. Trong $\triangle DBC$ và $\triangle ECB$, dùng @exr:iso-hinge để có $CD > BE$. Sau đó chọn $F$ sao cho $BDFE$ là một hình bình hành (Chương 5), để $DF = BE$ và $EF = BD = CE$. So sánh các góc của các tam giác $CEF$ và $CDF$ tại $C$ và tại $F$, và dùng @thm:iso-larger-side để có $CD < DF = BE$, mâu thuẫn.
:::
