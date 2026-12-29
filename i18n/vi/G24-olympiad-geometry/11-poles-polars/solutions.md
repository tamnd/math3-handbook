---
title: "Lời giải"
source: content/G24-olympiad-geometry/11-poles-polars/solutions.md
source_hash: "879417be"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plh-cross-ratio
1. $(A, B; C, D) = \dfrac{2 \cdot 2}{1 \cdot 3} = \dfrac43$, và $(A, B; D, C) = \dfrac34$, là giá trị nghịch đảo.
2. Đó là giá trị $\overline{AC}/\overline{BC} = 2/1 = 2$, theo @lem:plh-fourth-point (a).
3. Theo @eq:plh-pencil, $\dfrac{\sin 45^\circ \sin 45^\circ}{\sin(-45^\circ) \sin 135^\circ} = -1$.
4. Khi các điểm nằm trên đường tròn theo thứ tự $A$, $B$, $C$, $D$, hai điểm $A$ và $C$ tách $B$ và $D$, nhưng $A$ và $B$ không tách $C$ và $D$. Theo @prop:plh-circle (c), $(A, C; B, D)_\Gamma$ âm và $(A, B; C, D)_\Gamma$ dương.
:::

::: answer chk:plh-harmonic
1. Từ $(0, 6; 2, d) = \dfrac{2 (d - 6)}{-4 d} = -1$ ta được $d = -6$. Với $M = 3$, $\overline{MC} \cdot \overline{MD} = (-1)(-9) = 9 = \lvert MA \rvert^2$.
2. Theo @prop:plh-bisectors và tỉ số $\lvert PA \rvert / \lvert PB \rvert = 2$, ta có $\lvert CA \rvert = 2$, $\lvert CB \rvert = 1$, $\lvert DA \rvert = 6$ và $\lvert DB \rvert = 3$. Vậy $\lvert CD \rvert = 1 + 3 = 4$.
3. Đó là trung điểm $M$, có điểm liên hợp là $\infty$, và hai điểm $A$ và $B$, vì với hai điểm này, tỉ số kép bằng $0$ hoặc không xác định.
4. Không. Vì $\lvert MC \rvert \lvert MD \rvert = \lvert MA \rvert^2$ nên hai độ dài $\lvert MC \rvert$ và $\lvert MD \rvert$ không thể cùng nhỏ hơn $\lvert MA \rvert$.
:::

::: answer chk:plh-harmonic-quad
1. Có, vì $\lvert AB \rvert \lvert CD \rvert = \lvert BC \rvert \lvert DA \rvert$ và $A$, $C$ tách $B$, $D$. Ở đây $AC$ là đường kính, nên các tiếp tuyến tại $A$ và $C$ vuông góc với $AC$ và song song với $BD$. Chúng không cắt $BD$.
2. Từ @eq:plh-harmonic-sides ta được $\lvert DA \rvert = 2 \cdot 4 / 3 = 8/3$. Theo @thm:lgt-ptolemy, $\lvert AC \rvert \lvert BD \rvert = 2 \cdot 4 + 3 \cdot 8/3 = 16$.
3. Ta cần $\lvert CD \rvert = \lvert DA \rvert$ với $D$ nằm trên cung $AC$ không chứa $B$. Vậy $D$ là điểm chính giữa của cung này, tức là điểm đối diện với $B$ trên đường kính đi qua $B$.
:::

::: answer chk:plh-polar
1. Theo @prop:plh-la-hire (a), đường đối cực của $P$ là $4x = 4$, tức là $x = 1$. Đường đối cực của $X$ là $x + y = 4$.
2. Đường thẳng $x = 1$ cắt $x^2 + y^2 = 4$ tại $(1, \sqrt3)$ và $(1, -\sqrt3)$.
3. $Q = (1, 0)$, và $(C, D; P, Q) = \dfrac{(4 - 2)(1 + 2)}{(4 + 2)(1 - 2)} = -1$.
4. Có. Điểm $P$ nằm trên đường đối cực $x + y = 4$ của $X$, nên $X$ nằm trên đường đối cực của $P$. Quả thật, $X$ nằm trên $x = 1$.
:::

::: answer chk:plh-brocard
1. Chỉ có $R$. Hai cạnh $AB$ và $CD$ của tứ giác lồi, khi kéo dài, cắt nhau ở bên ngoài $\omega$, và $AD$ và $BC$ cũng vậy. Hai đường chéo cắt nhau ở bên trong.
2. Đường thẳng chứa một cạnh là đường đối cực của một đỉnh $P$. Với điểm $O$, ta có $P \cdot O = 0 \ne r^2$, nên $O$ không nằm trên đường đối cực này.
3. Trên đường đối cực của $P$, theo @prop:plh-la-hire (c). Đó là đường thẳng $QR$.
:::

::: answer chk:plh-olympiad
1. Các tiếp tuyến kẻ từ $B$ tiếp xúc với $\omega$ tại $M$ và $K$, nên $MK$ là đường đối cực của $B$. Đường đối cực của $B$ vuông góc với $IB$ theo @def:plh-polar.
2. $R$ nằm trên $\ell$, còn khoảng cách từ $I$ đến $\ell$ là $\lvert IB \rvert > 0$.
3. Đó là góc tại $I$. Côsin của góc này là $R \cdot S / (\lvert IR \rvert \lvert IS \rvert) = r^2 / (\lvert IR \rvert \lvert IS \rvert)$.
:::

## Lời giải các bài tập

::: solution exr:plh-harmonic-mean
Theo định nghĩa, $(A, B; C, D) = \dfrac{c (d - b)}{(c - b) d}$. Giá trị này là $-1$ khi và chỉ khi $c(d - b) = -d(c - b)$, tức là $2cd = bc + bd$. Chia cho $bcd \ne 0$, ta thấy điều này tương đương với $2/b = 1/c + 1/d$. Vậy $b$ là trung bình điều hòa của $c$ và $d$.

Với $b = 10$ và $c = 4$, $1/d = 1/5 - 1/4 = -1/20$, nên $d = -20$. Kiểm tra: $(0, 10; 4, -20) = \dfrac{4 \cdot (-30)}{(-6)(-20)} = -1$.
:::

::: solution exr:plh-six-values
Theo @exr:rax-euler-four, $\overline{AB} \cdot \overline{CD} - \overline{AC} \cdot \overline{BD} + \overline{AD} \cdot \overline{BC} = 0$. Vậy
$$ 1 - k = \frac{\overline{BC} \cdot \overline{AD} - \overline{AC} \cdot \overline{BD}}{\overline{BC} \cdot \overline{AD}} = \frac{\overline{AB} \cdot \overline{CD}}{\overline{CB} \cdot \overline{AD}} = (A, C; B, D) . $$
Bốn thứ tự trong @eq:plh-swaps đặt $A$ vào từng vị trí trong bốn vị trí, nên mỗi thứ tự có cùng giá trị với một thứ tự mà $A$ đứng đầu. Khi $A$ đứng đầu, quy tắc trên và quy tắc nghịch đảo cho
$$ \begin{aligned} &(A, B; C, D) = k, \quad (A, B; D, C) = \tfrac1k, \quad (A, C; B, D) = 1 - k, \\ &(A, C; D, B) = \tfrac{1}{1 - k}, \quad (A, D; C, B) = 1 - \tfrac{1}{1 - k} = \tfrac{k}{k - 1}, \quad (A, D; B, C) = \tfrac{k - 1}{k} . \end{aligned} $$
Với $k = -1$, các giá trị là $-1$, $2$ và $\tfrac12$.
:::

::: solution exr:plh-apollonius-numbers
Trên trục $x$, phương trình $\lvert x \rvert = 3 \lvert x - 4 \rvert$ cho $x = 3$ hoặc $x = 6$. Vậy $C = (3, 0)$ và $D = (6, 0)$. Theo @prop:plh-apollonius (b), $\overline{AN} = \tfrac98 \cdot 4 = \tfrac92$ và $\rho = \tfrac{3 \cdot 4}{8} = \tfrac32$. Vậy $N = (\tfrac92, 0)$, là trung điểm của $CD$.

Với $X$, ta có $\lvert XN \rvert^2 = (\tfrac{9}{10})^2 + (\tfrac65)^2 = \tfrac{81 + 144}{100} = \tfrac94 = \rho^2$. Hơn nữa, $\lvert XA \rvert^2 = \tfrac{729 + 36}{25} = \tfrac{765}{25}$ và $\lvert XB \rvert^2 = \tfrac{49 + 36}{25} = \tfrac{85}{25}$, và thương của hai số này là $9$. Cuối cùng, $\overline{NA} \cdot \overline{NB} = \tfrac92 \cdot \tfrac12 = \rho^2$, đúng như @prop:plh-apollonius (c).
:::

::: solution exr:plh-fourth-harmonic
Vì $AQ \nparallel FB$ và $BQ \nparallel FA$ nên hai điểm $U$ và $V$ tồn tại. Điểm $Q$ không nằm trên đường nào trong ba đường thẳng $FA$, $FB$ và $\ell$, nên trong bốn đường thẳng $FA$, $FB$, $AQ$, $BQ$ không có ba đường nào cùng đi qua một điểm. Chúng cắt nhau tại $F$, $A$, $B$, $Q$, $U$, $V$, với các cặp điểm đối diện $\{F, Q\}$, $\{A, B\}$, $\{U, V\}$.

Áp dụng @thm:plh-quadrilateral với $A$, $U$, $B$, $V$, $Q$, $F$ lần lượt thay cho $A$, $B$, $C$, $D$, $E$, $F$. Đường chéo $AB$ cắt $UV$ tại $D$ và cắt $FQ$ tại $C$, nên $(A, B; D, C) = -1$, và $(A, B; C, D) = -1$. Theo phần (b), nếu $UV \parallel \ell$ thì $C$ là trung điểm, và trường hợp này đã bị loại.
:::

::: solution exr:plh-feet
Bốn đường thẳng $AB$, $AC$, $BE$, $CF$ cắt nhau tại $A$, $B$, $C$, $E$, $F$ và trực tâm $H$ nằm bên trong tam giác. Các cặp điểm đối diện là $\{A, H\}$, $\{B, C\}$, $\{E, F\}$. Áp dụng @thm:plh-quadrilateral với $B$, $E$, $C$, $F$, $H$, $A$ lần lượt thay cho $A$, $B$, $C$, $D$, $E$, $F$. Các đường chéo là $BC$, $EF$ và $AH$.

Nếu $EF \parallel BC$ thì theo phần (b), $D$ là trung điểm của $BC$, và khi đó $\lvert AB \rvert = \lvert AC \rvert$. Vậy $T$ tồn tại, $AH$ cắt $BC$ tại $D$, và phần (a) cho $(B, C; T, D) = -1$. Do đó $(B, C; D, T) = -1$, và @prop:plh-midpoint cho $\overline{MD} \cdot \overline{MT} = \lvert MB \rvert^2$.
:::

::: solution exr:plh-chord-tangents
Hai tiếp tuyến tại $C$ và $D$ cắt nhau tại một điểm $T$ nằm bên ngoài $\omega$, vì $CD$ không phải là đường kính. Theo @prop:plh-la-hire (c), đường đối cực của $T$ đi qua $C$ và $D$, nên đó là đường thẳng $CD$, và $P$ nằm trên đường này. Theo @prop:plh-la-hire (b), $T$ nằm trên đường đối cực của $P$.

Nếu $CD$ là đường kính thì đường thẳng này là $OP$. Các tiếp tuyến tại $C$ và $D$ vuông góc với $OP$, và đường đối cực của $P$ cũng vậy. Vậy hai tiếp tuyến song song và không cắt nhau. Đường đối cực của $P$ song song với cả hai, hoặc trùng với một trong hai khi $P$ là $C$ hoặc $D$.
:::

::: solution exr:plh-harmonic-apollonius
Theo @eq:plh-harmonic-sides, $\lvert BA \rvert / \lvert BC \rvert = \lvert DA \rvert / \lvert DC \rvert = k$, với $k \ne 1$. Theo @prop:plh-apollonius (a), cả $B$ và $D$ đều nằm trên đường tròn Apollonius $\sigma$ của $A$ và $C$ với tỉ số $k$. Trong các đường tròn Apollonius của $A$ và $C$, chỉ có $\sigma$ đi qua $B$, vì điểm $B$ xác định tỉ số.

Theo @def:plh-apollonius, $\sigma$ có một đường kính $C_1 D_1$ với $(A, C; C_1, D_1) = -1$. Theo @eq:plh-swaps, $(C_1, D_1; A, C) = -1$. Bây giờ áp dụng @prop:plh-midpoint cho đoạn thẳng $C_1 D_1$, ta thấy $\sigma$ trực giao với mọi đường tròn đi qua $A$ và $C$, và $\Gamma$ là một trong số đó.
:::

::: solution exr:plh-gergonne
Gọi $\omega$ là đường tròn nội tiếp. Các tiếp tuyến kẻ từ $A$ tiếp xúc với $\omega$ tại $E$ và $F$, nên $EF$ là đường đối cực của $A$ (@prop:plh-la-hire (c)). Ta có $EF \nparallel BC$, vì $\lvert AB \rvert \ne \lvert AC \rvert$. Điểm $T$ nằm trên tiếp tuyến $BC$ và không phải là $D$, nên $T$ nằm bên ngoài $\omega$. Theo @prop:plh-la-hire (b) và (c), đường đối cực của $T$ đi qua $A$ và $D$. Vậy đó là đường thẳng $AD$.

Đường thẳng $TEF$ cắt $AD$ tại một điểm $Q$. Theo @thm:plh-polar-harmonic, $(E, F; T, Q) = -1$; trường hợp $\infty$ không xảy ra, vì khi đó $T$, một điểm nằm bên ngoài $\omega$, là trung điểm của $EF$. Chiếu từ $A$ lên $BC$: các điểm $E$, $F$, $T$, $Q$ lần lượt biến thành $C$, $B$, $T$, $D$. Theo @thm:plh-perspectivity, $(C, B; T, D) = -1$, nên $(B, C; D, T) = -1$.
:::

::: solution exr:plh-polar-h
Gọi $\sigma$ là đường tròn đường kính $BC$, có tâm $M$. Đường tròn này đi qua $E$ và $F$ (@cor:cir-semicircle). Áp dụng @lem:plh-diagonal-polar cho các điểm $B$, $F$, $E$, $C$ của $\sigma$ lần lượt thay cho $A$, $B$, $C$, $D$. Khi đó $BF \cap EC = A$, $BC \cap FE = T$ và $BE \cap FC = H$. Vậy đường đối cực của $A$ là đường thẳng $TH$, và $TH \perp MA$ theo @def:plh-polar.

Hơn nữa, $AH \perp MT$, vì $AH$ là đường cao ứng với cạnh $BC$. Vậy $H$ nằm trên hai đường cao của tam giác $AMT$, và $H$ là trực tâm của $AMT$. Khi đó $MH$ là đường cao thứ ba, và $MH \perp AT$.
:::

::: solution exr:plh-butterfly
Các đường thẳng $AP$, $AQ$, $AD$, $AB$ cắt $PQ$ lần lượt tại $P$, $Q$, $X$, $M$. Theo @thm:plh-perspectivity và @prop:plh-circle (a), $(P, Q; X, M) = (P, Q; D, B)_\Gamma$. Các đường thẳng $CP$, $CQ$, $CD$, $CB$ cắt $PQ$ lần lượt tại $P$, $Q$, $M$, $Y$, nên ta cũng có $(P, Q; M, Y) = (P, Q; D, B)_\Gamma$.

Đặt $M = 0$, $P = -p$, $Q = p$, $X = x$ và $Y = y$ trên đường thẳng này. Khi đó
$$ (P, Q; X, M) = -\frac{x + p}{x - p}, \qquad (P, Q; M, Y) = -\frac{y - p}{y + p} . $$
Vì hai giá trị bằng nhau nên $(x + p)(y + p) = (x - p)(y - p)$, do đó $2p(x + y) = 0$ và $y = -x$. Vậy $M$ là trung điểm của $XY$.
:::

::: solution exr:plh-imo1990
Đường thẳng $EC$ cũng là $ED$, và đường thẳng $ME$ cũng là $MA$ và $MB$. Theo @prop:dan-tangent cho đường tròn $DEM$, $\measuredangle(EG, EC) \equiv \measuredangle EMD = \measuredangle BMD = \measuredangle AMD$. Theo @thm:dan-concyclic, $\measuredangle ECG = \measuredangle DCA \equiv \measuredangle DBM$ và $\measuredangle ECF = \measuredangle DCB \equiv \measuredangle DAM$.

Vậy hai góc định hướng của tam giác $GEC$ là số đối của hai góc định hướng của tam giác $DMB$, và điều này cũng đúng với cặp góc thứ ba theo @prop:dan-triangle-sum. Theo @prop:dan-signed và @thm:law-sines, $\lvert EG \rvert / \lvert CE \rvert = \lvert MD \rvert / \lvert MB \rvert$. Tương tự, từ hai tam giác $FEC$ và $DMA$, $\lvert EF \rvert / \lvert CE \rvert = \lvert MD \rvert / \lvert MA \rvert$. Vậy
$$ \frac{EG}{EF} = \frac{\lvert MA \rvert}{\lvert MB \rvert} = \frac{t}{1 - t} . $$
:::

::: solution exr:plh-brocard-parallel
Phép đối xứng qua trục $y$ đổi chỗ $A$ với $B$ và $C$ với $D$, nên nó đổi chỗ hai đường thẳng $AD$ và $BC$, và đổi chỗ $AC$ và $BD$. Vậy mỗi cặp đường thẳng cắt nhau trên trục này. Trên $AD$, điểm có $x = 0$ ứng với tham số $a/(a + c)$ tính từ $A$, và trên $AC$, điểm đó ứng với tham số $a/(a - c)$ tính từ $A$. Vậy
$$ Q = \left(0, \frac{hc + ak}{a + c}\right), \qquad R = \left(0, \frac{ak - hc}{a - c}\right) . $$
Với $a^2 = 1 - h^2$ và $c^2 = 1 - k^2$, $Q \cdot R = \dfrac{a^2 k^2 - h^2 c^2}{a^2 - c^2} = \dfrac{k^2 - h^2}{k^2 - h^2} = 1$. Vậy $Q \ne O$, và $R$ nằm trên đường đối cực của $Q$ theo @prop:plh-la-hire (a).
:::

::: hint exr:plh-ruler-tangent-point
Vẽ $A$, $B$, $C$, $D$ trên $\omega$. Theo @lem:plh-diagonal-polar cho $U$, $A$, $B$, $C$, đường đối cực của $UA \cap BC$ là đường thẳng $XY$, với $X = UC \cap AB$ và $Y = UB \cap AC$. Tương tự, $U$, $A$, $B$, $D$ cho một đường thẳng $X'Y'$. Cực của hai đường thẳng này đều nằm trên $UA$, nên cả hai đường thẳng đều đi qua cực $Z$ của $UA$ (@prop:plh-la-hire (b)). Khi đó $Z = XY \cap X'Y'$, và $UZ$ là tiếp tuyến tại $U$. Nếu hai đường thẳng cần cắt nhau lại song song, hãy chọn các điểm khác trên $\omega$.
:::

::: hint exr:plh-self-polar
Đường đối cực của $P$ là $QR$, và đường này vuông góc với $OP$, nên $O$ nằm trên đường cao kẻ từ $P$. Theo @prop:plh-la-hire (a), $P \cdot Q = Q \cdot R = R \cdot P = r^2$. Vậy $(Q - P) \cdot (R - P) = \lvert OP \rvert^2 - r^2$: góc tại $P$ tù khi và chỉ khi $P$ nằm bên trong $\omega$. Nếu không có góc nào tù, hãy viết $O = \alpha P + \beta Q + \gamma R$ với $\alpha, \beta, \gamma \ge 0$ có tổng bằng $1$, và tính $O \cdot P = 0$ để đi đến mâu thuẫn.
:::

::: hint exr:plh-imo2017
Trước hết, $\measuredangle(KR, KA) \equiv \measuredangle RSJ = \measuredangle TSJ \equiv \measuredangle(AT, AK)$, nên $KR \parallel AT$. Gọi $K^*$ là ảnh đối xứng của $K$ qua $S$. Khi đó $RKTK^*$ là hình bình hành, nên $K^*$ nằm trên $AT$ và $TK \parallel RK^*$. Theo @prop:dan-tangent, $\measuredangle RAK^* = \measuredangle(\ell, RK) \equiv \measuredangle RSK$, nên $A$, $R$, $S$, $K^*$ cùng nằm trên một đường tròn. Khi đó $\measuredangle(TK, TS) = \measuredangle K^*RS \equiv \measuredangle K^*AS = \measuredangle TAS \equiv \measuredangle TJS$. Cuối cùng, áp dụng @prop:dan-tangent.
:::

::: solution exr:plh-imo2010
Theo @prop:rax-power, $\overline{SA} \cdot \overline{SB} = \lvert SC \rvert^2 > 0$. Vậy $A$ và $B$ nằm trên cùng một tia gốc $S$, và chúng là hai điểm nghịch đảo của nhau đối với đường tròn $\sigma$ có tâm $S$ và bán kính $\lvert SC \rvert$. Cả $P$ và $C$ đều nằm trên $\sigma$. Theo @prop:plh-apollonius (d), $\lvert PA \rvert / \lvert PB \rvert = \lvert SA \rvert / \lvert SC \rvert = \lvert CA \rvert / \lvert CB \rvert$.

Điểm $P$ nằm bên trong $\Gamma$, nên $\lvert PA \rvert \lvert PK \rvert = \lvert PC \rvert \lvert PM \rvert$ theo @prop:rax-power, và hai góc $MPK$ và $CPA$ là hai góc đối đỉnh. Theo @thm:smr-sas, hai tam giác $PMK$ và $PAC$ đồng dạng, và $\lvert MK \rvert = \lvert AC \rvert \lvert PM \rvert / \lvert PA \rvert$. Tương tự, $\lvert ML \rvert = \lvert BC \rvert \lvert PM \rvert / \lvert PB \rvert$. Tỉ số của hai độ dài này là $1$.
:::
