---
title: Lời giải
source: content/S16-euclidean-geometry/05-parallelograms/solutions.md
source_hash: "d5435fa5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pgm-properties
1. $\angle D = 107^\circ$, và $\angle A = \angle C = 180^\circ - 107^\circ = 73^\circ$.
2. 5, 5, 7 và 7. Hai đường chéo cắt nhau tại trung điểm của mỗi đường.
3. Các hàng 1, 2 và 9. Chúng dùng @thm:pll-parallel-alternate, mà chứng minh của nó dùng Tiên đề 6.
:::

::: answer chk:pgm-tests
1. Không. Điểm $X$ là trung điểm của $KM$ nhưng không phải là trung điểm của $LN$. Thật ra $KLMN$ hoàn toàn không phải là hình bình hành, vì theo @thm:pgm-properties (c), hai đường chéo của một hình bình hành cắt nhau tại trung điểm của mỗi đường.
2. Không. Một hình cánh diều $ABCD$ với $BA = BC$ và $DA = DC$ có $\angle A = \angle C$, và hai góc này có thể bằng $75^\circ$ trong khi $\angle B = 120^\circ$ và $\angle D = 90^\circ$. Dấu hiệu (b) cần cả hai cặp góc đối.
3. Dấu hiệu (c). Giao điểm $O$ là dữ kiện cho trước, và nó chứng tỏ rằng $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$. Các dấu hiệu khác cần tính lồi để có được sự kiện này từ @lem:pgm-diagonals.
:::

::: answer chk:pgm-special
1. Một hình chữ nhật, theo @thm:pgm-rectangle-rhombus (a).
2. Một hình thoi. Theo @thm:pgm-tests (c), nó là một hình bình hành, và theo @thm:pgm-rectangle-rhombus (b), một hình bình hành có hai đường chéo vuông góc là hình thoi.
3. Có. Nó là hình chữ nhật, nên là hình bình hành, và các cạnh đối của nó bằng nhau. Khi hai cạnh kề nhau bằng nhau thì cả bốn cạnh đều bằng nhau.
:::

::: answer chk:pgm-midpoint
1. 3, 4 và 5,5.
2. $AX = 4.5$. Theo @thm:pgm-midpoint-converse, $X$ là trung điểm của $AC$.
3. Hàng 6 đi từ hai góc so le trong bằng nhau đến hai đường thẳng song song. Đây là dấu hiệu @thm:pll-alternate-parallel, chỉ cần các Tiên đề 1 đến 5. Hàng 8 đi theo chiều ngược lại, từ hai đường thẳng song song đến các góc bằng nhau, và chiều này cần Tiên đề 6.
:::

::: answer chk:pgm-intercepts
1. 4 cm. Ba đoạn trên cát tuyến thứ hai bằng nhau, và tổng của chúng bằng 12 cm.
2. $10 + 16 = 26$.
3. Một hình vuông. Hai đường chéo của hình vuông bằng nhau và vuông góc, nên hình bình hành trung điểm vừa là hình thoi vừa là hình chữ nhật.
:::

## Bài tập

::: solution exr:pgm-angles
(a) $\angle C = 64^\circ$, và $\angle B = \angle D = 180^\circ - 64^\circ = 116^\circ$.

(b) $2 \cdot (11 + 6) = 34$.

(c) $AC = 2 \cdot 4.5 = 9$ và $OD = \tfrac{1}{2} \cdot 13 = 6.5$.

(d) $\angle A + 3 \angle A = 180^\circ$, nên $\angle A = \angle C = 45^\circ$ và $\angle B = \angle D = 135^\circ$.
:::

::: solution exr:pgm-which-test
(a) Có, dấu hiệu (d).

(b) Không. Một hình thang cân không phải là hình chữ nhật có $AB \parallel DC$ và $AD = BC$.

(c) Có, dấu hiệu (c).

(d) Có, dấu hiệu (b).

(e) Không. Một hình cánh diều với $AB = AD = 2$ và $CB = CD = 4$.

(f) Không. Cũng hình cánh diều đó có hai đường chéo vuông góc.
:::

::: solution exr:pgm-midsegment-numbers
(a) $EF = \tfrac{1}{2} BC = 6$, $FD = \tfrac{1}{2} CA = 5$ và $DE = \tfrac{1}{2} AB = 4$.

(b) Chu vi tam giác $DEF$ bằng $15$, bằng một nửa chu vi $30$ của tam giác $ABC$.

(c) $DE$ nối trung điểm của $BC$ và $CA$, nên $DE \parallel AB$.
:::

::: solution exr:pgm-family-table
| Tính chất | Hình bình hành | Hình chữ nhật | Hình thoi | Hình vuông |
| --- | --- | --- | --- | --- |
| Hai đường chéo cắt nhau tại trung điểm của mỗi đường | luôn đúng | luôn đúng | luôn đúng | luôn đúng |
| Hai đường chéo bằng nhau | không luôn đúng | luôn đúng | không luôn đúng | luôn đúng |
| Hai đường chéo vuông góc | không luôn đúng | không luôn đúng | luôn đúng | luôn đúng |
| Mỗi đường chéo là đường phân giác của hai góc | không luôn đúng | không luôn đúng | luôn đúng | luôn đúng |
| Hai góc kề nhau có tổng bằng $180^\circ$ | luôn đúng | luôn đúng | luôn đúng | luôn đúng |
:::

::: solution exr:pgm-intercepts-numbers
(a) Cả bốn đoạn trên cát tuyến thứ hai đều bằng $4.2$, theo @thm:pgm-equal-intercepts áp dụng cho từng bộ ba đường thẳng liên tiếp. Vậy $B_1 B_5 = 4 \cdot 4.2 = 16.8$ và $B_2 B_4 = 2 \cdot 4.2 = 8.4$.

(b) Không. Hãy dời cát tuyến thứ hai dọc theo các đường thẳng mà giữ nguyên phương của nó. Các đoạn vẫn bằng $4.2$, nhưng $A_1 B_1$ thay đổi.
:::

::: solution exr:pgm-true-false
(a) Đúng. Theo @thm:pgm-tests (c), nó là một hình bình hành, và theo @thm:pgm-rectangle-rhombus (a), một hình bình hành có hai đường chéo bằng nhau là hình chữ nhật.

(b) Sai. Lấy $A = (0, 1)$, $C = (4, 1)$, $B = (1, 3)$ và $D = (1, -1)$. Hai đường chéo có độ dài 4 và vuông góc, nhưng $AB = \sqrt{5}$ và $BC = \sqrt{13}$. Hai đường chéo không cắt nhau tại trung điểm của mỗi đường, nên tứ giác này thậm chí không phải là hình bình hành.

(c) Đúng. Cho $\angle A = 90^\circ$. Khi đó $\angle C = 90^\circ$, và $\angle B = \angle D = 180^\circ - 90^\circ = 90^\circ$, theo @thm:pgm-properties và các góc trong cùng phía.

(d) Đúng. Cho $\angle A = \angle B = \angle C = 90^\circ$. Các đường thẳng $AD$ và $BC$ đều vuông góc với $AB$, nên chúng song song theo @cor:pll-corresponding-parallel. Đường thẳng $DC$ vuông góc với $BC$, nên nó cũng vuông góc với $AD$ theo @cor:pll-perp-to-parallel. Vậy $\angle D = 90^\circ$.

(e) Sai. Một hình cánh diều có các cạnh 2, 2, 4 và 4.

(f) Đúng. Nếu $AB = BC$ thì $CD = AB$ và $DA = BC$ theo @thm:pgm-properties, nên cả bốn cạnh đều bằng nhau.
:::

::: solution exr:pgm-bisectors
Các góc $\angle A$ và $\angle B$ là hai góc trong cùng phía tạo bởi hai đường thẳng song song $AD$ và $BC$ với cát tuyến $AB$, nên $\angle A + \angle B = 180^\circ$. Trong tam giác $ABX$, góc tại $A$ bằng $\tfrac{1}{2} \angle A$ và góc tại $B$ bằng $\tfrac{1}{2} \angle B$. Theo định lý tổng ba góc (@thm:pll-angle-sum),
$$ \angle AXB = 180^\circ - \tfrac{1}{2} (\angle A + \angle B) = 180^\circ - 90^\circ = 90^\circ. $$
:::

::: solution exr:pgm-crossed-proof
(a) Các tam giác $ABC$ và $CDA$ có $AB = CD$, $BC = DA$ và cạnh chung $AC$. Theo trường hợp c.c.c, $\triangle ABC \cong \triangle CDA$, và do đó $\angle BAC = \angle DCA$.

(b) Các góc $\angle BAC$ và $\angle DCA$ là hai góc so le trong chỉ khi $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$. Trong khung bắt chéo, $B$ và $D$ nằm cùng một phía, nên hai góc đó không phải là hai góc so le trong, và không áp dụng được @thm:pll-alternate-parallel.
:::

::: solution exr:pgm-midpoint-parallelogram
Các đoạn thẳng $AC$ và $MP$ có cùng trung điểm $N$. Theo @thm:pgm-tests (c), $AMCP$ là một hình bình hành, nên $CP \parallel AM$ và $CP = AM$ theo @thm:pgm-properties. Vì $M$ nằm trên $AB$ và $AM = MB$, ta có $CP \parallel MB$ và $CP = MB$. Tứ giác $MBCP$ lồi, nên theo @thm:pgm-tests (d) nó là một hình bình hành. Vậy $MP = BC$ và $MP \parallel BC$, và $MN = \tfrac{1}{2} MP = \tfrac{1}{2} BC$.

Giả thiết này thay thế các hàng 7 và 8. Dấu hiệu (d) dùng @lem:pgm-diagonals để có được hai phía khác nhau của một đường chéo, rồi dùng các góc so le trong bằng nhau. Nếu không có giả thiết này, ta sẽ phải chứng minh lại hàng 7.
:::

::: solution exr:pgm-medial
Theo @thm:pgm-midpoint, mỗi đường trung bình bằng một nửa cạnh mà nó song song: $EF = \tfrac{1}{2} BC$, $FD = \tfrac{1}{2} CA$ và $DE = \tfrac{1}{2} AB$. Ngoài ra $AF = FB = \tfrac{1}{2} AB$, $BD = DC = \tfrac{1}{2} BC$ và $CE = EA = \tfrac{1}{2} CA$. Vậy mỗi tam giác trong bốn tam giác có các cạnh $\tfrac{1}{2} AB$, $\tfrac{1}{2} BC$ và $\tfrac{1}{2} CA$. Theo trường hợp c.c.c,
$$ \triangle AFE \cong \triangle FBD \cong \triangle EDC \cong \triangle DEF. $$
Trong mỗi tam giác, chữ cái đầu tiên là đỉnh nằm giữa hai cạnh $\tfrac{1}{2} AB$ và $\tfrac{1}{2} CA$, và chữ cái thứ hai là đỉnh nằm giữa $\tfrac{1}{2} AB$ và $\tfrac{1}{2} BC$.
:::

::: solution exr:pgm-diagonal-points
Cho $O$ là trung điểm của $AC$, nơi hai đường chéo của $ABCD$ cắt nhau. Điểm $E$ nằm trên tia $AB$ và $F$ nằm trên tia $CD$. Vì vậy $E$ nằm ở phía của đường thẳng $AC$ có chứa $B$, và $F$ nằm ở phía có chứa $D$, theo @lem:prf-ray-one-side. Đây là hai phía khác nhau, theo @lem:pgm-diagonals. Do đó $\angle OAE = \angle BAC$ và $\angle OCF = \angle DCA$ là hai góc so le trong tạo bởi hai đường thẳng song song $AB$ và $DC$, và chúng bằng nhau. Với $AO = CO$ và $AE = CF$, trường hợp c.g.c cho $\triangle AOE \cong \triangle COF$. Vậy $OE = OF$ và $\angle AOE = \angle COF$.

Tia đối của tia $OE$ tạo với $OC$ một góc bằng $\angle AOE$, vì hai góc đối đỉnh, và nó nằm ở phía có chứa $D$. Theo @def:prf-axiom-protractor (b), ở phía đó chỉ có một tia tạo thành góc này, và $OF$ là một tia như vậy. Vậy $F$ nằm trên tia đối của tia $OE$, và $O$ nằm giữa $E$ và $F$. Do đó $O$ là trung điểm của $EF$. Hai đường chéo $AC$ và $EF$ của $AECF$ cắt nhau tại trung điểm của mỗi đường, và @thm:pgm-tests (c) chứng tỏ rằng $AECF$ là một hình bình hành. Đoạn thẳng $EF$ đi qua $O$.
:::

::: solution exr:pgm-varignon-shapes
(a) Theo @thm:pgm-varignon, $PQ \parallel AC$ và $QR \parallel BD$. Nếu $AC \perp BD$ thì theo @cor:pll-perp-to-parallel, đường thẳng $PQ$ vuông góc với $BD$, và do đó vuông góc với $QR$. Vậy hình bình hành $PQRS$ có một góc vuông tại $Q$. Theo @exr:pgm-true-false (c), nó là một hình chữ nhật.

(b) $PQ = \tfrac{1}{2} AC$ và $QR = \tfrac{1}{2} BD$. Nếu $AC = BD$ thì hai cạnh kề nhau của $PQRS$ bằng nhau, nên nó là một hình thoi theo @exr:pgm-true-false (f).

(c) Với hình vuông, cả (a) và (b) đều áp dụng được, nên $PQRS$ là một hình vuông. Hình thang cân có hai đường chéo bằng nhau (@exr:pgm-isosceles-trapezoid), nên $PQRS$ là một hình thoi.
:::

::: solution exr:pgm-construct
Vẽ một tia từ một đầu mút $A$ của đoạn thẳng $AB$. Dùng compa, đánh dấu bảy đoạn bằng nhau $AP_1 = P_1 P_2 = \dots = P_6 P_7$ trên tia đó. Nối $P_7$ với $B$. Qua $P_1, \dots, P_6$, vẽ các đường thẳng song song với $P_7 B$ bằng cách sao chép góc tại $P_7$. Chúng cắt $AB$ tại sáu điểm, chia nó thành bảy phần bằng nhau. Lý do là @thm:pgm-equal-intercepts cho tám đường thẳng song song, với đường thẳng qua $A$ song song với $P_7 B$, như trong @ex:pgm-divide.
:::

::: hint exr:pgm-isosceles-trapezoid
Nếu $\angle A = 90^\circ$ thì hình thang là hình chữ nhật. Nếu không, hãy hạ các đường vuông góc $DD'$ và $CC'$ xuống đường thẳng $AB$, và so sánh các tam giác $AD'D$ và $BC'C$ bằng trường hợp g.g.c.
:::

::: solution exr:pgm-isosceles-trapezoid
Nếu $\angle A = \angle B = 90^\circ$ thì $ABCD$ có $\angle C = \angle D = 90^\circ$ theo các góc trong cùng phía, nên nó là hình chữ nhật, và @thm:pgm-properties cùng @thm:pgm-rectangle-rhombus cho ta kết quả. Nếu không, cho $D'$ và $C'$ là chân các đường vuông góc kẻ từ $D$ và $C$ xuống đường thẳng $AB$ (@thm:pll-perpendicular-exists). Các đoạn thẳng $DD'$ và $CC'$ là các đoạn vuông góc nằm giữa hai đường thẳng song song $AB$ và $DC$, nên $DD' = CC'$ theo @cor:pgm-parallel-segments. Trong tam giác $AD'D$, góc tại $A$ bằng $\angle A$ nếu $D'$ nằm trên tia $AB$, và bằng $180^\circ - \angle A$ nếu $D'$ nằm trên tia đối. Nếu $\angle A < 90^\circ$ thì trường hợp thứ hai không thể xảy ra, vì khi đó tam giác có hai góc ít nhất bằng $90^\circ$. Nếu $\angle A > 90^\circ$ thì trường hợp thứ nhất không thể xảy ra vì cùng lý do. Điều tương tự đúng tại $B$, và $\angle A = \angle B$. Vậy trong cả hai trường hợp, các góc của hai tam giác tại $A$ và tại $B$ bằng nhau. Các tam giác $AD'D$ và $BC'C$ có hai góc bằng nhau này, các góc vuông tại $D'$ và $C'$, và $DD' = CC'$. Theo trường hợp g.g.c (@thm:pll-aas), chúng bằng nhau, nên $AD = BC$.

Bây giờ các tam giác $DAB$ và $CBA$ có $DA = CB$, $\angle DAB = \angle CBA$ và cạnh chung $AB$. Theo trường hợp c.g.c, chúng bằng nhau, nên $DB = CA$.
:::

::: hint exr:pgm-trapezoid-midsegment
Cho $K$ là trung điểm của đường chéo $AC$. Hãy dùng định lý đường trung bình trong các tam giác $ACD$ và $CAB$, rồi dùng Tiên đề 6 để chứng tỏ rằng $M$, $K$ và $N$ nằm trên một đường thẳng.
:::

::: solution exr:pgm-trapezoid-midsegment
Cho $K$ là trung điểm của $AC$. Trong tam giác $ADC$, $MK$ là một đường trung bình, nên $MK \parallel DC$ và $MK = \tfrac{1}{2} DC$. Trong tam giác $CBA$, $KN$ là một đường trung bình, nên $KN \parallel AB$ và $KN = \tfrac{1}{2} AB$. Đường thẳng $MK$ song song với $DC$, và $DC \parallel AB$, nên $MK \parallel AB$ theo @cor:pll-transitive. Các đường thẳng $MK$ và $KN$ đi qua $K$ và song song với $AB$, nên theo Tiên đề 6, chúng là cùng một đường thẳng. Vậy $M$, $K$ và $N$ nằm trên một đường thẳng song song với $AB$.

Theo @lem:pgm-diagonals, $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$. Điểm $M$ nằm trên tia $AD$ và $N$ nằm trên tia $CB$, nên $M$ và $N$ cũng nằm ở hai phía khác nhau, theo @lem:prf-ray-one-side. Vì vậy đoạn thẳng $MN$ cắt đường thẳng $AC$, và giao điểm là $K$, điểm chung duy nhất của hai đường thẳng $MN$ và $AC$. Vậy $K$ nằm giữa $M$ và $N$, và
$$ MN = MK + KN = \tfrac{1}{2} DC + \tfrac{1}{2} AB = \tfrac{1}{2} (AB + DC). $$
:::

::: hint exr:pgm-third
Vẽ đường thẳng qua $M$ song song với $BQ$. Nó cắt $AC$ tại $Y$. Hãy dùng @thm:pgm-midpoint-converse trong tam giác $BCQ$ rồi trong tam giác $AMY$.
:::

::: solution exr:pgm-third
Cho đường thẳng qua $M$ song song với $BQ$ cắt $AC$ tại $Y$. Trong tam giác $CBQ$, $M$ là trung điểm của $CB$, và đường thẳng $MY$ song song với $BQ$. Theo @thm:pgm-midpoint-converse, $Y$ là trung điểm của $CQ$, nên $QY = YC$. Trong tam giác $AMY$, $P$ là trung điểm của $AM$, và đường thẳng $BQ$ đi qua $P$ và song song với $MY$. Lại theo @thm:pgm-midpoint-converse, đường thẳng $BQ$ cắt $AY$ tại trung điểm của nó. Đường thẳng $BQ$ chỉ cắt đường thẳng $AC$ tại $Q$, nên $Q$ là trung điểm của $AY$, và $AQ = QY$. Vậy $AQ = QY = YC$, và $AQ = \tfrac{1}{3} AC$.
:::

::: hint exr:pgm-varignon-dent
Trước hết hãy chứng tỏ rằng các đường thẳng $QR$ và $PS$ khác nhau, nhờ hai phía của đường thẳng $BD$. Khi đó các đường thẳng $PQ$ và $SR$ cũng không thể là cùng một đường thẳng.
:::

::: solution exr:pgm-varignon-dent
Đoạn đầu của chứng minh @thm:pgm-varignon không dùng tính lồi: nó cho $PQ \parallel AC \parallel SR$ và $QR \parallel BD \parallel PS$ cùng với các độ dài. Chỉ phần chứng minh rằng các đường thẳng khác nhau là phải thay đổi, vì bây giờ $B$ và $D$ nằm cùng một phía của đường thẳng $AC$.

Hãy dùng đường thẳng $BD$. Điểm $Q$ nằm trên tia $BC$ và $R$ nằm trên tia $DC$, nên cả hai nằm ở phía có chứa $C$, theo @lem:prf-ray-one-side. Các điểm $P$ và $S$ nằm trên các tia $BA$ và $DA$, nên cả hai nằm ở phía có chứa $A$. Hai phía này khác nhau, nên đường thẳng $QR$, vốn không cắt $BD$, nằm ở phía có chứa $C$, và đường thẳng $PS$ nằm ở phía có chứa $A$. Vậy các đường thẳng $QR$ và $PS$ khác nhau, và song song theo @cor:pll-transitive. Nếu các đường thẳng $PQ$ và $SR$ là một đường thẳng thì $P$, $Q$, $R$ và $S$ đều nằm trên nó, và các đường thẳng $QR$ và $PS$ cũng sẽ là đường thẳng này. Điều này sai. Vậy $PQ$ và $SR$ là hai đường thẳng song song khác nhau, và $PQRS$ là một hình bình hành.
:::

::: hint exr:pgm-square-inside
Hãy chứng tỏ rằng bốn tam giác $HAE$, $EBF$, $FCG$ và $GDH$ bằng nhau. Sau đó tìm góc $\angle HEF$ từ các góc tại $E$ dọc theo đường thẳng $AB$.
:::

::: solution exr:pgm-square-inside
Cho cạnh của hình vuông là $a$ và $AE = x$. Khi đó $EB = FC = GD = HA = a - x$. Các tam giác $HAE$, $EBF$, $FCG$ và $GDH$ có một góc vuông nằm giữa hai cạnh $a - x$ và $x$, nên chúng bằng nhau theo trường hợp c.g.c. Vậy $HE = EF = FG = GH$, và $EFGH$ là một hình thoi, nên là một hình bình hành theo @prop:pgm-special-parallelogram.

Từ $\triangle HAE \cong \triangle EBF$ ta có $\angle AHE = \angle BEF$. Trong tam giác $HAE$, $\angle AHE + \angle AEH = 90^\circ$, theo định lý tổng ba góc. Vậy $\angle AEH + \angle BEF = 90^\circ$. Các góc $\angle AEH$, $\angle HEF$ và $\angle FEB$ lấp đầy góc bẹt tại $E$, nên $\angle HEF = 180^\circ - 90^\circ = 90^\circ$. Một hình bình hành có một góc vuông là hình chữ nhật, theo @exr:pgm-true-false (c). Một hình chữ nhật có bốn cạnh bằng nhau là hình vuông.
:::

::: hint exr:pgm-centroid
Cho $X$ và $Y$ là trung điểm của $BG$ và $CG$. Hãy chứng tỏ rằng $MNYX$ là một hình bình hành có hai đường chéo là $MY$ và $NX$, và chúng cắt nhau tại $G$.
:::

::: solution exr:pgm-centroid
Cho $X$ và $Y$ là trung điểm của $GB$ và $GC$. Trong tam giác $ABC$, $MN \parallel BC$. Trong tam giác $GBC$, $XY \parallel BC$. Trong tam giác $BAG$, $MX \parallel AG$, và trong tam giác $CAG$, $NY \parallel AG$. Các đường thẳng $MN$ và $XY$ khác nhau. Thật vậy, $X$ nằm trên đường thẳng $BN$, và đường thẳng này chỉ cắt đường thẳng $MN$ tại $N$. Nhưng $X \ne N$, vì $X$ nằm giữa $B$ và $G$, còn $G$ nằm giữa $B$ và $N$. Vậy $X$ không nằm trên đường thẳng $MN$. Do đó $MN \parallel XY$ theo @cor:pll-transitive. Tương tự, $MX \parallel NY$. Vậy $MNYX$ là một hình bình hành.

Hai đường chéo của nó là $MY$, nằm trên đường thẳng $CM$, và $NX$, nằm trên đường thẳng $BN$. Hai đường thẳng này cắt nhau tại $G$, nên hai đường chéo cắt nhau tại $G$. Theo @thm:pgm-properties (c), $GX = GN$ và $GY = GM$. Vì $X$ là trung điểm của $BG$ nên $BG = 2 \, GX = 2 \, GN$. Tương tự, $CG = 2 \, GY = 2 \, GM$.

Bây giờ cho đường trung tuyến kẻ từ $A$, đến trung điểm của $BC$, cắt $BN$ tại $G'$. Cùng lập luận đó cho các đường trung tuyến kẻ từ $A$ và từ $B$ cho ta $BG' = 2 \, G'N$. Vậy $G$ và $G'$ là các điểm của đoạn thẳng $BN$ với $BG = BG' = \tfrac{2}{3} BN$. Theo tiên đề thước thẳng, chỉ có một điểm như vậy, nên $G' = G$. Ba đường trung tuyến đi qua $G$.
:::

::: hint exr:pgm-bimedians
Hãy chứng tỏ rằng $PK$ và $LR$ đều song song với $BC$, và $PL$ và $KR$ đều song song với $AD$. Với phần thứ hai, hãy dùng các đường chéo của hai hình bình hành.
:::

::: solution exr:pgm-bimedians
Trong tam giác $ABC$, $PK$ là một đường trung bình, nên $PK \parallel BC$. Trong tam giác $DBC$, $LR$ là một đường trung bình, nên $LR \parallel BC$. Trong tam giác $BAD$, $PL \parallel AD$, và trong tam giác $CAD$, $KR \parallel AD$. Nếu các đường thẳng $PK$ và $LR$ là cùng một đường thẳng thì $P$, $K$, $L$ và $R$ nằm trên nó, và đường thẳng này sẽ song song với $BC$ và, qua $PL$, với $AD$. Khi đó $AD \parallel BC$, điều này sai. Vậy $PK$ và $LR$ là hai đường thẳng khác nhau, cùng song song với $BC$, nên chúng song song với nhau. Tương tự, $PL \parallel KR$. Vậy $PKRL$ là một hình bình hành. Hai đường chéo của nó là $PR$ và $KL$, và chúng cắt nhau tại trung điểm của mỗi đường theo @thm:pgm-properties (c). Vậy trung điểm của $KL$ là trung điểm của $PR$.

Theo @thm:pgm-varignon, $PQRS$ là một hình bình hành, với hai đường chéo $PR$ và $QS$. Chúng cắt nhau tại trung điểm của mỗi đường, nên trung điểm của $QS$ cũng là trung điểm của $PR$. Vậy cả ba đoạn thẳng có cùng trung điểm.
:::

::: hint exr:pgm-ruler-only
Đặt thước sao cho hai mép của nó đi qua $A$ và $B$, và kẻ cả hai đường thẳng. Sau đó đặt thước chéo qua $AB$ theo hướng kia và kẻ thêm hai đường thẳng. Hãy tìm một hình bình hành có đường chéo $AB$.
:::

::: solution exr:pgm-ruler-only
Đặt thước sao cho một mép đi qua $A$ và mép kia đi qua $B$. Điều này làm được vì $AB > 3$ cm. Kẻ đường thẳng $\ell$ dọc theo mép đi qua $A$ và đường thẳng $m$ dọc theo mép đi qua $B$. Sau đó đặt thước chéo qua $AB$ theo độ nghiêng kia, lại với $A$ trên một mép và $B$ trên mép kia, và kẻ các đường thẳng $\ell'$ qua $A$ và $m'$ qua $B$. Cho $\ell$ cắt $m'$ tại $X$, và cho $m$ cắt $\ell'$ tại $Y$. Trong tứ giác $AXBY$, $AX$ nằm trên $\ell$ và $BY$ nằm trên $m$, là hai đường thẳng song song, và $XB$ nằm trên $m'$ và $YA$ nằm trên $\ell'$, cũng là hai đường thẳng song song. Vậy $AXBY$ là một hình bình hành. Kẻ đường thẳng $XY$ dọc theo một mép thước. Theo @thm:pgm-properties (c), nó cắt $AB$ tại trung điểm của $AB$.
:::
