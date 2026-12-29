---
title: "Lời giải"
source: content/G24-olympiad-geometry/02-angle-chasing/solutions.md
source_hash: "d29032a8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cyq-altitudes
1. Có bốn đường tròn đi qua $E$: các đường tròn có đường kính $BC$, $AB$, $AH$ và $CH$. Điểm $E$ là chân đường cao trên $CA$, nên hai đường tròn có đường kính $CA$ và $BH$ không chứa nó.
2. Cả hai góc bằng $130^\circ$. Trong tam giác nhọn, $\angle BHC = 180^\circ - \angle A$ (@ex:dan-bhc, @ex:dan-orthocentre), và phép đối xứng qua $BC$ giữ nguyên các góc thông thường, nên $\angle BH_aC = \angle BHC$. Điều này phù hợp với @thm:cyq-reflect-orthocentre: $H_a$ là một điểm của $\Gamma$ nằm khác phía với $A$ đối với $BC$, và từ đó ta nhìn dây cung $BC$ dưới góc $180^\circ - 50^\circ$.
3. Ở một chỗ. Phép đối xứng giữ nguyên các điểm của $BC$ và không giữ nguyên điểm nào khác, nên khi $H$ không nằm trên $BC$ thì $H'$ cũng không nằm trên $BC$. Bước cuối cần điều này, vì để dùng @thm:dan-concyclic với dây cung $BC$, cả hai điểm $H'$ và $A$ phải nằm ngoài đường thẳng $BC$. Góc $\measuredangle BHC$ chỉ cần $H \ne B$ và $H \ne C$.
4. $\angle AFE = 70^\circ$. Tam giác nhọn, nên $F$ nằm giữa $A$ và $B$, còn $E$ nằm giữa $A$ và $C$. Khi đó $BCEF$ là một tứ giác lồi có bốn đỉnh nằm trên một đường tròn, nên $\angle BFE = 180^\circ - \angle C$ theo @thm:cir-cyclic, và $\angle AFE = 180^\circ - \angle BFE = \angle C = 70^\circ$. Nói theo cách của (1): $\measuredangle AFE \equiv \measuredangle BCA$, và hai tam giác $AFE$ và $BCA$ chạy cùng chiều, nên các góc thông thường bằng nhau. Tính chất về vị trí ở đây là $F$ nằm trên tia $AB$ và $E$ nằm trên tia $AC$.
:::

::: answer chk:cyq-antiparallel
1. Cả hai câu trả lời đều là có, và $\angle AQP = 50^\circ$. Góc tại $A$ bằng $70^\circ$. Vì $P$ và $Q$ nằm bên trong hai cạnh, $\angle BPQ = 180^\circ - 60^\circ = 120^\circ$, và $\angle BPQ + \angle QCB = 180^\circ$. Tứ giác $BPQC$ lồi, nên nó là tứ giác nội tiếp theo @thm:cir-cyclic-converse, và $PQ$ là đường thẳng đối song theo @prop:cyq-antiparallel (c). Tổng các góc trong $APQ$ cho $\angle AQP = 180^\circ - 70^\circ - 60^\circ = 50^\circ = \angle B$.
2. Khi và chỉ khi $\lvert AB \rvert = \lvert AC \rvert$. Theo @prop:cyq-antiparallel (b), tiếp tuyến song song với $BC$ khi và chỉ khi $BC$ đối song với chính nó, tức là $\measuredangle(AB, BC) \equiv \measuredangle(BC, CA)$. Điều này có nghĩa là $\measuredangle ABC \equiv \measuredangle BCA$, và @prop:dan-isosceles đổi nó thành $\lvert AB \rvert = \lvert AC \rvert$.
3. $20^\circ$. Ở đây $\angle A = 60^\circ$, và $D$ nằm giữa $B$ và $C$, nên $\angle BAD = 90^\circ - 50^\circ = 40^\circ$. Theo @prop:cyq-circumradius-altitude, $\angle BAO = \angle DAC = 90^\circ - 70^\circ = 20^\circ$. Vậy góc giữa $AO$ và $AD$ là $40^\circ - 20^\circ = 20^\circ$, bằng $\lvert \angle B - \angle C \rvert$.
:::

::: answer chk:cyq-arc-midpoint
1. $\angle BIC = 90^\circ + 40^\circ = 130^\circ$. Điểm $L$ nằm trên $\Gamma$ và khác phía với $A$ đối với $BC$, nên $ABLC$ là một tứ giác nội tiếp lồi, và $\angle BLC = 180^\circ - 80^\circ = 100^\circ$ theo @thm:cir-cyclic.
2. Từ $\cos A = 1 - 2\sin^2(A/2)$ ta được $\sin^2(A/2) = 16/65$, nên $\sin(A/2) = 4/\sqrt{65}$. Góc $\angle BAL$ bằng $A/2$, và định lý sin trong tam giác $ABL$, có đường tròn ngoại tiếp là $\Gamma$, cho $\lvert LB \rvert = 2R\sin(A/2) = \tfrac{65}{4} \cdot \tfrac{4}{\sqrt{65}} = \sqrt{65}$. Đường tròn nội tiếp tiếp xúc với $AB$ tại một điểm $T$ với $\lvert IT \rvert = r$ và $\angle TAI = A/2$, nên $\lvert AI \rvert = r/\sin(A/2) = \sqrt{65}$. Vậy $\lvert AI \rvert = \lvert IL \rvert$, và $I$ là trung điểm của $AL$ trong tam giác này. Trong hệ tọa độ có $B = (0, 0)$ và $C = (14, 0)$, ta tìm được $A = (5, 12)$, $I = (6, 4)$ và $L = (7, -4)$, và đúng là $I = \tfrac12(A + L)$.
3. Ở ba chỗ. Hai phép tách góc $\angle PBA + \angle PBC = \angle B$ và $\angle PCA + \angle PCB = \angle C$ cần $P$ nằm trong các góc tại $B$ và $C$. Bước chuyển từ $\angle BPC = \angle BIC$ sang góc định hướng cần $P$ và $I$ nằm cùng phía đối với $BC$.
:::

::: answer chk:cyq-miquel
1. Trực tâm $H$. Theo @prop:cyq-six-circles, các đường tròn $AFHE$, $BDHF$ và $CEHD$ tồn tại, và chúng là các đường tròn $AEF$, $BFD$ và $CDE$.
2. Tâm đường tròn ngoại tiếp $O$. Điểm $O$ nằm trên đường trung trực của $AB$ (@thm:iso-perp-bisector), và đường này đi qua $F$, nên $OF \perp AB$ khi $O \ne F$. Cũng vậy, $OE \perp CA$ khi $O \ne E$. Nếu $O \ne E, F$ thì $\angle AFO = \angle AEO = 90^\circ$, và theo @cor:cir-semicircle (b), $F$ và $E$ nằm trên đường tròn đường kính $AO$; đường tròn này là $AEF$. Nếu $O = F$ hoặc $O = E$ thì hiển nhiên $O$ nằm trên đường tròn $AEF$. Tại $B$ và $C$ cũng vậy.
3. Chẳng hạn, nếu $B$ nằm trên đường thẳng $CD$ thì ba đường thẳng $AB$, $BC$, $CD$ cùng đi qua $B$, và bốn đường thẳng không tạo thành một tứ giác toàn phần. Khi đó không áp dụng được @thm:cyq-miquel.
:::

::: answer chk:cyq-method
1. Bước $\measuredangle FRA \equiv \measuredangle FEA$ cần bốn điểm khác nhau $R$, $A$, $E$, $F$ của một đường tròn; vì thế ta đã chỉ ra rằng $R$ không phải là $A$, $E$ hoặc $F$. Bước cuối cần $F \ne K$ và cần các điểm $B$ và $R$ nằm ngoài đường thẳng $FK$; trường hợp $R = K$ đã được giải quyết trước đó.
2. Với điểm thứ tư: tìm một dây cung $XY$ của $\omega$ và một điểm $Z$ của $\omega$, rồi chứng minh $\measuredangle XPY \equiv \measuredangle XZY$ và dùng @thm:dan-concyclic. Với điểm giả định: gọi $P'$ là giao điểm thứ hai của một đường thẳng đi qua $P$ với $\omega$, rồi chứng minh $P' = P$, chẳng hạn vì cả hai điểm cùng nằm trên hai đường thẳng khác nhau.
:::

::: answer chk:cyq-olympiad
1. Ở hai chỗ. Ngũ giác nằm về một phía của đường thẳng $AB$, nên đoạn thẳng $CT$ không cắt đường thẳng này, và $T$ nằm giữa $C$ và $Q$. Ngoài ra, đối với mỗi đường thẳng chứa một cạnh, $T$ và các đỉnh còn lại nằm về cùng một phía, và điều này cho biết chiều của các tam giác $TBC$ và $TDE$.
2. Hai tam giác đồng dạng $TBQ$ và $TES$ cho $\lvert TQ \rvert / \lvert TS \rvert = \lvert TB \rvert / \lvert TE \rvert$. Dùng $\lvert TB \rvert = \lvert TD \rvert$ và $\lvert TE \rvert = \lvert TC \rvert$, rồi nhân chéo.
3. Điểm $T$. Phép quay tâm $T$ biến $B$ thành $D$ biến tam giác $TBC$ thành một tam giác $TDC'$ bằng tam giác $TBC$ và chạy cùng chiều với nó. Chứng minh đã chỉ ra rằng $TDE$ cũng có hai tính chất này, nên $C' = E$. Tâm của một phép quay như thế luôn nằm trên các đường trung trực của $BD$ và $CE$, và $T$ nằm trên cả hai đường đó.
:::

## Lời giải các bài tập

::: solution exr:cyq-orthic-angles
Đường tròn đường kính $CA$ đi qua $F$ và $D$ (@prop:cyq-six-circles). Tam giác nhọn, nên $F$ và $D$ nằm bên trong các cạnh $AB$ và $BC$ (@lem:dan-foot), và $AFDC$ là một tứ giác nội tiếp lồi. Theo @thm:cir-cyclic, $\angle BDF = 180^\circ - \angle FDC = \angle A$. Tương tự, đường tròn đường kính $AB$ cho $\angle CDE = \angle A$. Vậy $\angle EDF = 180^\circ - 2\angle A = 100^\circ$, và cũng như thế $\angle DEF = 180^\circ - 2\angle B = 50^\circ$, $\angle EFD = 180^\circ - 2\angle C = 30^\circ$. Tứ giác $AFHE$ có các góc vuông tại $E$ và $F$, nên $\angle FHE = 180^\circ - \angle A$, và $\angle BHC = \angle FHE = 140^\circ$ vì là hai góc đối đỉnh.
:::

::: solution exr:cyq-antiparallel-numbers
Góc tại $A$ bằng $180^\circ - 70^\circ - 40^\circ = 70^\circ$. Đường thẳng $PQ$ đối song với $BC$ theo @prop:cyq-antiparallel (c), nên với góc thông thường ta có $\angle APQ = \angle C = 40^\circ$ và $\angle AQP = \angle B = 70^\circ$. Theo @prop:cyq-circumradius-altitude (b), $PQ \perp AO$, nên góc cần tìm bằng $90^\circ$. Các góc tại $A$ và $Q$ đều bằng $70^\circ$, nên tam giác $APQ$ cân với $\lvert PQ \rvert = \lvert AP \rvert$.
:::

::: solution exr:cyq-touch-points
Theo @thm:cir-tangent-radius, $IE \perp CA$ và $IF \perp AB$. Vậy $\angle AEI = \angle AFI = 90^\circ$, và theo @cor:cir-semicircle (b), các điểm $E$ và $F$ nằm trên đường tròn đường kính $AI$. Đường tròn này đi qua $A$, $E$, $F$, ba điểm không thẳng hàng, nên nó là đường tròn $AEF$ (@prop:cir-three-points). Nó chứa $I$, và bán kính của nó là $\tfrac12 \lvert AI \rvert$. Theo cùng cách đó, hai đường tròn còn lại đi qua $I$, với bán kính $\tfrac12 \lvert BI \rvert$ và $\tfrac12 \lvert CI \rvert$. Vậy $I$ là điểm chung trong @thm:cyq-miquel-triangle ứng với $D$, $E$, $F$.
:::

::: solution exr:cyq-no-other-circle
Bảy điểm đôi một khác nhau (@prop:cyq-six-circles). Có sáu đường thẳng, mỗi đường chứa ba điểm trong số đó: $B$, $D$, $C$; $C$, $E$, $A$; $A$, $F$, $B$; $A$, $H$, $D$; $B$, $H$, $E$; và $C$, $H$, $F$. Một đường thẳng cắt một đường tròn tại nhiều nhất hai điểm (@cor:cir-line-twice), nên một bộ bốn điểm chứa một trong các bộ ba này không nằm trên một đường tròn. Mỗi bộ ba nằm trong $4$ bộ bốn điểm. Không có bộ bốn điểm nào chứa hai bộ ba, vì hai bộ ba trên hai đường thẳng khác nhau có chung nhiều nhất một điểm. Vậy $24$ trong $35$ bộ bị loại. Sáu trong $11$ bộ còn lại là các bộ của @prop:cyq-six-circles. Năm bộ cuối cùng là $D, E, F, A$ và $D, E, F, H$ và $D, E, F, B$ và $D, E, F, C$ và $A, B, C, H$.

Đường tròn duy nhất đi qua $A$, $E$, $F$ là đường tròn đường kính $AH$, và nó chứa $H$. Nếu $D$ nằm trên nó thì nó chứa ba điểm $A$, $H$, $D$ của một đường thẳng. Đường tròn đi qua $E$, $F$, $H$ cũng là đường tròn đó, nên bộ $D, E, F, H$ cũng bị loại. Theo cùng cách đó, đường tròn $BFD$ chứa $H$, nên nó không chứa điểm $E$ của đường thẳng $BH$. Đường tròn $CDE$ chứa $H$, nên nó không chứa điểm $F$ của đường thẳng $CH$.

Cuối cùng, giả sử $A$, $B$, $C$, $H$ cùng nằm trên một đường tròn. Điểm $H$ không nằm trên đường thẳng $BC$, vì nếu không thì nó nằm trên $BC$ và trên $AD$, nên $H = D$. Theo @thm:dan-concyclic, $\measuredangle BHC \equiv \measuredangle BAC$, và theo @ex:dan-orthocentre, $\measuredangle BHC \equiv \measuredangle CAB \equiv -\measuredangle BAC$. Vậy $2\measuredangle BAC \equiv 0$, và $\measuredangle BAC \equiv 0$ hoặc $\measuredangle BAC \equiv 90^\circ$. Khả năng thứ nhất làm cho $A$, $B$, $C$ thẳng hàng, còn khả năng thứ hai là có góc vuông tại $A$. Cả hai đều bị loại trừ.
:::

::: solution exr:cyq-area-orthic
Các chân đường cao nằm bên trong các cạnh (@lem:dan-foot). Theo @lem:ctr-crossbar, tia $AO$ cắt $BC$ tại một điểm nằm giữa $B$ và $C$, nên $B$ và $C$, và do đó $F$ và $E$, nằm khác phía đối với đường thẳng $AO$. Theo @prop:cyq-circumradius-altitude (b), $EF \perp AO$, nên $EF$ cắt $AO$ tại một điểm $X$ nằm giữa $E$ và $F$. Các tam giác $AOF$ và $AOE$ có đáy $AO$ và chiều cao $\lvert FX \rvert$ và $\lvert XE \rvert$, nên tổng diện tích của chúng là $\tfrac12 R \lvert EF \rvert$. Cắt các tam giác $OAB$, $OBC$, $OCA$ tại $F$, $D$, $E$; ta được sáu tam giác nhỏ lấp đầy $ABC$, vì $O$ nằm bên trong. Ghép chúng thành từng cặp tại $A$, $B$ và $C$, rồi cộng lại.
:::

::: solution exr:cyq-arc-tangent
*(a)* Theo @thm:cyq-arc-midpoint, $L$ nằm trên đường trung trực của $BC$, và $O$ cũng vậy. Vì $L \ne O$, đường thẳng $OL$ vuông góc với $BC$. Tiếp tuyến tại $L$ vuông góc với $OL$ (@thm:cir-tangent-radius), nên nó song song với $BC$.

*(b)* Điểm $K$ nằm giữa $A$ và $L$, vì $A$ và $L$ nằm khác phía đối với $BC$. Hai đường chéo $AL$ và $BC$ của $ABLC$ cắt nhau tại $K$, nên $A$ và $B$ nằm cùng phía đối với đường thẳng $LC$, và @cor:cir-same-arc cho $\angle LBK = \angle LBC = \angle LAC = \tfrac12 \angle A = \angle LAB$. Hai tam giác $LBK$ và $LAB$ còn có cùng góc tại $L$, nên chúng đồng dạng theo @thm:smr-aa. Do đó $\lvert LB \rvert / \lvert LA \rvert = \lvert LK \rvert / \lvert LB \rvert$.
:::

::: solution exr:cyq-pivot
Một điểm chung của ba đường tròn không phải là đỉnh. Chẳng hạn, $A$ không nằm trên đường tròn $BFD$, vì nếu không thì đường tròn này chứa ba điểm $A$, $F$, $B$ của một đường thẳng (@cor:cir-line-twice). Vậy $M$, $A$, $E$, $F$ là bốn điểm khác nhau của đường tròn $AEF$, và không có ba điểm nào trong chúng thẳng hàng. Với dây cung $MA$, @thm:dan-concyclic cho $\measuredangle MFA \equiv \measuredangle MEA$. Vì $F$ nằm trên $AB$ và $E$ nằm trên $CA$, điều này có nghĩa là $\measuredangle(MF, AB) \equiv \measuredangle(ME, CA)$. Đường tròn $CDE$ với dây cung $MC$ cho $\measuredangle MDC \equiv \measuredangle MEC$, tức là $\measuredangle(MD, BC) \equiv \measuredangle(ME, CA)$. Nếu $MF \perp AB$ thì giá trị chung là $90^\circ$, nên $MD \perp BC$ và $ME \perp CA$.
:::

::: solution exr:cyq-outer-bisectors
Gọi $J'$ là ảnh đối xứng của $I$ qua $L$. Theo @thm:cyq-arc-midpoint, $\lvert LB \rvert = \lvert LI \rvert = \lvert LC \rvert$, nên $B$, $C$, $I$, $J'$ nằm trên đường tròn tâm $L$ đường kính $IJ'$. Điểm $J'$ không phải là $B$, vì nếu không thì $\angle ICB = 90^\circ$, trong khi góc này bằng $\tfrac12 \angle C$. Vậy @cor:cir-semicircle (a) cho $BJ' \perp BI$, và $BJ'$ là đường phân giác ngoài tại $B$. Theo cùng cách đó, $CJ'$ là đường phân giác ngoài tại $C$. Đường phân giác ngoài tại $B$ không đi qua $C$, vì $\angle IBC = \tfrac12 \angle B$ khác $90^\circ$. Vậy hai đường phân giác ngoài là hai đường thẳng khác nhau đi qua $J'$, và $J = J'$. Do đó $J$ nằm trên đường thẳng $AI$, và $L$ là trung điểm của $IJ$.
:::

::: solution exr:cyq-pedal-line
Điểm $P$ không nằm trên đường thẳng chứa cạnh nào, nên $P \ne X, Y, Z$. Nếu hai trong ba chân đường vuông góc trùng nhau thì khẳng định đúng. Nếu không, ta chỉ ra rằng $\measuredangle(YX, YP) \equiv \measuredangle(CB, CP)$. Nếu $X$ và $Y$ khác $C$ thì $X$ và $Y$ nằm trên đường tròn đường kính $PC$ (@cor:cir-semicircle), và đẳng thức này chính là @thm:dan-concyclic. Nếu $Y = C$ thì đường thẳng $YX$ là $CB$. Nếu $X = C$ thì cả hai vế bằng $90^\circ$. Theo cùng cách đó, $\measuredangle(YZ, YP) \equiv \measuredangle(AB, AP)$. Theo @thm:dan-concyclic trong $\Gamma$, $\measuredangle BCP \equiv \measuredangle BAP$. Vậy $\measuredangle(YX, YP) \equiv \measuredangle(YZ, YP)$, và $X$, $Y$, $Z$ thẳng hàng theo @cor:dan-collinear.
:::

::: solution exr:cyq-doubled-orthic
*(a)* Đường thẳng $HD$ vuông góc với $BC$ và cắt $BC$ tại $D$, nên $D$ là trung điểm của $HH_a$, và $H_a - H = 2(D - H)$. Với $E$ và $F$ cũng vậy. Do đó $H_b - H_c = 2(E - F)$, và $H_bH_c \parallel EF$.

*(b)* Phép biến hình $X \mapsto H + 2(X - H)$ giữ nguyên các góc và biến mỗi đường thẳng đi qua $H$ thành chính nó. Nó biến $DEF$ thành $H_aH_bH_c$. Theo @thm:cyq-orthic-incentre (a), các đường thẳng $HD$, $HE$, $HF$ chia đôi các góc của $DEF$, nên chính các đường thẳng đó chia đôi các góc của $H_aH_bH_c$, và $H$ là tâm đường tròn nội tiếp của tam giác này. Đường tròn ngoại tiếp của $H_aH_bH_c$ là $\Gamma$ (@thm:cyq-reflect-orthocentre). Đường phân giác tại $H_a$ là đường thẳng $AD$, và nó cắt lại $\Gamma$ tại $A$. Theo @thm:cyq-arc-midpoint, $A$ là điểm chính giữa của cung $H_bH_c$ không chứa $H_a$.
:::

::: solution exr:cyq-brahmagupta
Điểm $X$ không nằm trên $AD$, và $M \ne A$: nếu không thì $AC \perp BC$ và $AC \perp BD$, nên $C$ sẽ nằm trên $BD$. Hai đường thẳng $XA$ và $XC$ trùng nhau, và $XM$ là đường vuông góc với $BC$. Vậy
$$ \measuredangle AXM \equiv \measuredangle(AC, BC) + 90^\circ . $$
Theo @thm:dan-concyclic và $BD \perp AC$, $\measuredangle MAX = \measuredangle DAC \equiv \measuredangle DBC \equiv 90^\circ + \measuredangle(AC, BC)$. Vậy $\measuredangle MAX \equiv \measuredangle AXM$, và $\lvert MA \rvert = \lvert MX \rvert$ theo @prop:dan-isosceles. Đổi chỗ $A$ với $D$ và $B$ với $C$: cùng các bước đó cho $\lvert MD \rvert = \lvert MX \rvert$. Vậy $M$ là điểm của đường thẳng $AD$ cách đều $A$ và $D$, tức là trung điểm của $AD$.
:::

::: hint exr:cyq-four-centres
Gọi $O_1$ và $O_3$ là tâm của hai trong bốn đường tròn, với dây cung chung $MP$. Đường thẳng $O_1O_3$ là đường trung trực của $MP$. Dùng tiếp tuyến tại $M$ và @prop:dan-tangent để chỉ ra rằng $\measuredangle(O_1M, O_1O_3) \equiv \measuredangle MXP$ với mọi điểm $X$ khác $M$ và $P$ của đường tròn thứ nhất. Dùng điều này để chứng minh rằng $M$ và tâm của ba đường tròn bất kỳ trong bốn đường tròn cùng nằm trên một đường tròn. Hai đường tròn như thế có chung $M$ và hai tâm.
:::

::: hint exr:cyq-quad-bisectors
Giả sử $A$, $B$, $C$, $D$ chạy ngược chiều kim đồng hồ, và gọi $a$, $b$, $c$, $d$ là các đường phân giác. Khi đó $\measuredangle(AB, a) \equiv \tfrac12\angle A$ và $\measuredangle(b, AB) \equiv \tfrac12\angle B$, nên $\measuredangle SPQ = \measuredangle(a, b) \equiv -\tfrac12(\angle A + \angle B)$. Tương tự, $\measuredangle SRQ = \measuredangle(d, c) \equiv \tfrac12(\angle C + \angle D)$. Các góc của $ABCD$ có tổng bằng $360^\circ$. Kết thúc bằng @thm:dan-concyclic.
:::

::: solution exr:cyq-imo2014
Hai tam giác $BPA$ và $BAC$ có góc chung tại $B$ và $\angle BAP = \angle BCA$, nên chúng đồng dạng (@thm:smr-aa). Tương tự, $AQC$ và $BAC$ đồng dạng. Vậy $\angle BPA = \angle AQC = \angle A$, và $\lvert BP \rvert / \lvert PA \rvert = \lvert AB \rvert / \lvert AC \rvert = \lvert AQ \rvert / \lvert QC \rvert$. Cùng với $\lvert PM \rvert = \lvert PA \rvert$ và $\lvert QN \rvert = \lvert QA \rvert$, điều này cho $\lvert BP \rvert / \lvert PM \rvert = \lvert NQ \rvert / \lvert QC \rvert$. Ta cũng có $\angle BPM = 180^\circ - \angle A = \angle NQC$. Theo @thm:smr-sas, $BPM$ và $NQC$ đồng dạng, nên $\angle MBC = \angle MBP = \angle CNQ$.

Các điểm $M$ và $N$ nằm khác phía với $A$ đối với $BC$. Trong tam giác $NQC$, $\angle CNQ + \angle NCQ = 180^\circ - \angle NQC = \angle A$. Vậy $\angle MBC + \angle NCB = \angle A < 180^\circ$, hai tia $BM$ và $CN$ cắt nhau tại một điểm $S$ ở phía đó, và $\angle BSC = 180^\circ - \angle A$. Hai bộ ba $B$, $S$, $C$ và $B$, $A$, $C$ chạy ngược chiều nhau (@lem:dan-orientation), nên theo @prop:dan-signed, $\measuredangle BSC \equiv \measuredangle BAC$. Theo @thm:dan-concyclic, $S$ nằm trên đường tròn ngoại tiếp.
:::

::: hint exr:cyq-imo2018
Cho đường thẳng $FD$ cắt lại $\Gamma$ tại $X$. Vì $\lvert FB \rvert = \lvert FD \rvert$, @prop:dan-isosceles và @thm:dan-concyclic cho $\measuredangle AXD \equiv \measuredangle XDA$, nên $\lvert AX \rvert = \lvert AD \rvert$. Theo cùng cách đó, đường thẳng $GE$ cắt lại $\Gamma$ tại $Y$ với $\lvert AY \rvert = \lvert AE \rvert$. Vậy $X$, $Y$, $D$, $E$ nằm trên đường tròn tâm $A$ bán kính $\lvert AD \rvert$. Áp dụng @thm:dan-reim cho đường tròn này và $\Gamma$.
:::

::: hint exr:cyq-imo2024
Gọi $A'$ là ảnh đối xứng của $A$ qua $I$. Phép đối xứng qua $I$ biến đường thẳng $AC$ thành tiếp tuyến kia của $\omega$ song song với $AC$, nên $A'$ nằm trên đường thẳng đi qua $X$ đã nói. Do đó $XA' \parallel AC$, và $\measuredangle(XA', XB) \equiv \measuredangle ACB \equiv \measuredangle APB$, nên $B$, $X$, $A'$, $P$ cùng nằm trên một đường tròn. Với $C$, $Y$, $A'$, $P$ cũng vậy. Vì $IK$ và $IL$ nối các trung điểm trong các tam giác $AA'C$ và $AA'B$, chúng song song với $A'C$ và $A'B$, nên $\angle KIL = \angle CA'B$. Kết thúc bằng tổng các góc của $A'BC$, và dùng $\lvert AB \rvert < \lvert AC \rvert < \lvert BC \rvert$ để xác định vị trí của $X$, $Y$ và $A'$.
:::
