---
title: "Các bài toán Olympic"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/05-pbf-olympiad.md
source_hash: "e7ad50ab"
translator: agent
reviewed_by: ""
---

Bài toán thứ nhất có ba lời giải sau một phần chung. Bài toán thứ hai được giải bằng định lý Pascal với một tiếp tuyến.

## IMO 2016, Bài 1

::: example ex:pbf-imo2016 (IMO 2016, Bài 1)
Tam giác $BCF$ vuông tại $B$. Điểm $A$ nằm trên đường thẳng $CF$ với $\lvert FA \rvert = \lvert FB \rvert$, và $F$ nằm giữa $A$ và $C$. Điểm $D$ thỏa mãn $\lvert DA \rvert = \lvert DC \rvert$, và $AC$ là đường phân giác của $\angle DAB$. Điểm $E$ thỏa mãn $\lvert EA \rvert = \lvert ED \rvert$, và $AD$ là đường phân giác của $\angle EAC$. Gọi $M$ là trung điểm của $CF$, và gọi $X$ là đỉnh thứ tư của hình bình hành $AMXE$, với $AM \parallel EX$ và $AE \parallel MX$. Chứng minh rằng các đường thẳng $BD$, $FX$ và $ME$ cùng đi qua một điểm [@imo2016].
:::

Ba tam giác cân có cùng góc ở đáy che giấu một tam giác $DAB$ có tâm đường tròn nội tiếp là $F$ và một tâm đường tròn bàng tiếp là $C$, như trong @fig:pbf-imo2016. Ba lời giải dựa theo danh sách rút gọn các bài toán đề xuất [@imo2016sl, Bài G1].

::: figure fig:pbf-imo2016 {fig=g24-pbf-imo2016 width=0.85}
Hình vẽ của IMO 2016, Bài 1. Đường tròn $\Gamma_2$ đi qua $A$, $E$, $D$, $M$, $B$, và ba đường thẳng cắt nhau tại $Z$.
:::

::: proof
*Các góc.* Đặt $\theta = \angle FAB = \angle FBA$. Góc $BFC$ là góc ngoài của tam giác $ABF$, nên nó bằng $2\theta$, và $2\theta < 90^\circ$. Các tam giác $ABF$, $ACD$ và $ADE$ là tam giác cân với góc ở đáy $\theta$, và $\angle ABC = 90^\circ + \theta$, vì $F$ nằm giữa $A$ và $C$.

*(i) Đường thẳng $ED$.* Tia $AD$ chia đôi góc $EAC < 90^\circ$, nên $E$ và $C$ nằm khác phía đối với $AD$. Hai góc so le trong $EDA$ và $DAC$ đều bằng $\theta$, nên tia đi từ $D$ đến $E$ ngược hướng với tia đi từ $A$ đến $C$. Vì $X - E = M - A$ nên điểm $X$ nằm trên tia gốc $E$ đi qua $D$.

*(ii) $\lvert DA \rvert = \lvert DB \rvert$.* Hai tam giác $ABF$ và $ACD$ đồng dạng, nên $\lvert AB \rvert / \lvert AC \rvert = \lvert AF \rvert / \lvert AD \rvert$. Cùng với $\angle BAC = \angle FAD = \theta$, điều này cho thấy hai tam giác $ABC$ và $AFD$ đồng dạng, và $\angle AFD = \angle ABC = 90^\circ + \theta$. Gọi $K$ là trung điểm của $AB$. Khi đó $FK \perp AB$ và $\angle AFK = 90^\circ - \theta$. Vì $K$ và $D$ nằm khác phía đối với $AC$ nên các điểm $K$, $F$, $D$ nằm trên một đường thẳng, là đường trung trực của $AB$.

*(iii) Tâm đường tròn nội tiếp.* Hai đường thẳng $AC$ và $DK$ là các đường phân giác trong của tam giác $DAB$ tại $A$ và tại $D$, và chúng cắt nhau tại $F$. Vậy $F$ là tâm đường tròn nội tiếp của $DAB$. Đường thẳng $BC$ vuông góc với đường phân giác $BF$, nên $C$ là tâm đường tròn bàng tiếp góc $A$.

*(iv) Đường tròn $\Gamma_2$.* Góc $AED$ bằng $180^\circ - 2\theta$, và $\angle ABD = \angle BAD = 2\theta$. Tia $AC$ nằm giữa $AD$ và $AB$, nên $E$ và $B$ nằm khác phía đối với $AD$, và tứ giác $ABDE$ có một đường tròn ngoại tiếp $\Gamma_2$. Điểm $E$ của $\Gamma_2$ nằm trên đường trung trực của $AD$, khác phía với $B$ đối với $AD$. Theo @thm:cyq-arc-midpoint cho $DAB$, các điểm $B$, $F$, $E$ thẳng hàng và $\lvert EA \rvert = \lvert ED \rvert = \lvert EF \rvert$.

*(v) Điểm $M$.* Theo @cor:tcc-incentre-excentre (b) cho $DAB$, trung điểm $M$ của $FC$ nằm trên $\Gamma_2$, thuộc cung $DB$ không chứa $A$, và $\lvert MB \rvert = \lvert MD \rvert = \lvert MF \rvert = \lvert MC \rvert$. Gọi $\Gamma_1$ là đường tròn có tâm $M$ và đi qua bốn điểm này.

*(vi) Một hình thoi.* Phép đối xứng $\rho$ qua đường thẳng $DF$ đổi chỗ $A$ và $B$, nên nó giữ nguyên $\Gamma_2$ và biến đường thẳng $BF$ thành $AF$. Vậy $\rho(E)$ là một điểm chung của $\Gamma_2$ và $AC$, mà các điểm chung đó là $A$ và $M$. Vì $E \ne B$ nên $\rho(E) = M$. Vậy $E$ và $M$ đối xứng với nhau qua $DF$, và cả hai nằm trên đường trung trực của $DF$, vì $\lvert ED \rvert = \lvert EF \rvert$. Hai đường chéo $EM$ và $DF$ cắt nhau tại trung điểm của mỗi đường, và $EFMD$ là một hình thoi với
$$ D - E = M - F , \qquad \lvert EF \rvert = \lvert FM \rvert = \lvert MD \rvert = \lvert DE \rvert . $$ {#eq:pbf-rhombus}

*(vii) $BD$ cắt $EM$.* Trên $\Gamma_2$, điểm $E$ thuộc cung $AD$ không chứa $B$, và $M$ thuộc cung $DB$ không chứa $A$. Vậy $D$ và $B$ nằm khác phía đối với dây cung $EM$, và hai dây cung $BD$ và $EM$ cắt nhau tại một điểm $Z$.

*Lời giải thứ nhất: một phép đối xứng.* Theo (v), @eq:pbf-rhombus và (iv), $\lvert MB \rvert = \lvert MF \rvert = \lvert EF \rvert = \lvert EA \rvert = \lvert MX \rvert$. Tâm đường tròn nội tiếp $F$ nằm bên trong $\Gamma_2$, nên nó nằm giữa $B$ và $E$, và $\lvert EB \rvert = \lvert EF \rvert + \lvert FB \rvert = \lvert FM \rvert + \lvert FA \rvert = \lvert AM \rvert = \lvert EX \rvert$. Vậy $B$ và $X$ cách $E$ những khoảng bằng nhau, và cách $M$ những khoảng bằng nhau. Điểm $X$ nằm trên đường thẳng $ED$ còn $B$ thì không, nên $X$ là ảnh đối xứng của $B$ qua $EM$. Phép đối xứng $\sigma$ qua $EM$ biến tia $EB$ thành tia $EX$, và theo (i), tia này chứa $D$. Vì $\lvert EF \rvert = \lvert ED \rvert$ nên $\sigma(F) = D$. Vậy $\sigma$ biến đường thẳng $BD$ thành đường thẳng $XF$, và nó giữ nguyên điểm $Z$ của $EM$. Do đó $Z$ nằm trên $XF$.

*Lời giải thứ hai: tâm đẳng phương.* Theo (iv), @eq:pbf-rhombus và (v), $\lvert MX \rvert = \lvert AE \rvert = \lvert EF \rvert = \lvert MF \rvert$, nên $X \in \Gamma_1$. Đường thẳng $EX$ song song với $AC = FM$, và tam giác $AEF$ cân. Vậy theo @prop:dan-isosceles,
$$ \measuredangle FEX \equiv \measuredangle(FE, FA) \equiv \measuredangle(AF, AE) \equiv \measuredangle FMX . $$
Đường thẳng $FX$ chỉ cắt $AC$ tại $F$ và chỉ cắt $ED$ tại $X$, nên nó không đi qua $E$ và cũng không đi qua $M$. Vậy theo @thm:dan-concyclic, $E$, $F$, $M$, $X$ nằm trên một đường tròn $\Gamma_3$. Các trục đẳng phương của $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ là các đường thẳng $BD$, $FX$, $EM$. Các tâm khác nhau, vì $M$ nằm trên $\Gamma_2$ và $\Gamma_3$, và $F$ nằm bên trong $\Gamma_2$ nhưng nằm trên $\Gamma_3$. Theo (vii), $BD$ và $EM$ cắt nhau tại một điểm. Vậy @thm:rax-radical-centre (b) loại trừ trường hợp ba tâm thẳng hàng, và theo (a), $Z$ nằm trên $FX$.

*Lời giải thứ ba: các cạnh song song.* Xét hai tam giác $DMF$ và $BEX$. Theo @eq:pbf-rhombus, $DM \parallel EB$, và theo (i), $MF \parallel EX$. Từ $X = E + M - A$ và @eq:pbf-rhombus, ta được $X - D = F - A$. Vì $A + B = 2K$ nên $X - B = (D - K) + (F - K)$, và theo (ii), cả hai vectơ ở vế phải vuông góc với $AB$. Vậy $XB \parallel FD$. Theo @thm:hmt-parallel-triangles, có một phép vị tự hoặc một phép tịnh tiến biến $D$, $M$, $F$ lần lượt thành $B$, $E$, $X$. Nếu là phép tịnh tiến thì $DB \parallel ME$, trái với (vii). Vậy đó là phép vị tự, và tâm của nó nằm trên $DB$, $ME$ và $FX$.
:::

## IMO 2023, Bài 2

::: example ex:pbf-imo2023 (IMO 2023, Bài 2)
Tam giác nhọn $ABC$ có $\lvert AB \rvert < \lvert AC \rvert$ và có đường tròn ngoại tiếp $\Omega$. Gọi $S$ là điểm chính giữa của cung của $\Omega$ từ $B$ đến $C$ chứa $A$. Đường thẳng đi qua $A$ và vuông góc với $BC$ cắt $BS$ tại $D$ và cắt lại $\Omega$ tại $E \ne A$. Đường thẳng đi qua $D$ và song song với $BC$ cắt đường thẳng $BE$ tại $L$. Đường tròn $\omega$ đi qua $B$, $D$ và $L$ cắt lại $\Omega$ tại $P \ne B$. Chứng minh rằng tiếp tuyến của $\omega$ tại $P$ và đường thẳng $BS$ cắt nhau trên đường phân giác trong của $\angle BAC$ [@imo2023].
:::

Tiếp tuyến tại $P$ gợi ý dùng @cor:pbf-pascal-tangent với đỉnh kép $P$, và việc cần làm là tìm thêm bốn điểm của $\omega$ [@imo2023sl, Bài G4, Lời giải 2]. @fig:pbf-imo2023 cho thấy lục giác $PPMBDT$.

::: figure fig:pbf-imo2023 {fig=g24-pbf-imo2023 width=0.85}
Hình vẽ của IMO 2023, Bài 2. Lục giác $PPMBDT$ nội tiếp $\omega$, và đường thẳng Pascal của nó là đường phân giác $AS'$.
:::

::: proof
*Vị trí của các điểm.* Gọi $S'$ là điểm của $\Omega$ đối diện với $S$ trên đường kính đi qua $S$. Nó là điểm chính giữa của cung $BC$ còn lại, nên theo @thm:cyq-arc-midpoint, $AS'$ là đường phân giác của $\angle BAC$, và $SS' \perp BC$. Lấy $\Omega$ làm đường tròn đơn vị với $S = (0, 1)$ và $B = (-p, -q)$, $C = (p, -q)$, trong đó $p > 0$. Tam giác nhọn, nên tâm đường tròn ngoại tiếp của nó nằm bên trong tam giác, cùng phía với $A$ và $S$, và $q > 0$. Đặt $A = (x, y)$. Khi đó $x < 0$ vì $\lvert AB \rvert < \lvert AC \rvert$, và $x > -p$ vì góc tại $B$ nhọn, nên $y > q$. Bây giờ $E = (x, -y)$, và $D$ nằm hẳn giữa $B$ và $S$, bên trong $\Omega$. Điểm $L$ có cùng tung độ với $D$, lớn hơn $-q$. Vậy $L$ nằm trên phần kéo dài của $EB$ về phía $B$, bên ngoài $\Omega$, và $L$ nằm bên trái $B$. Nói riêng, $L \ne D$, và $L$ không nằm trên $AE$ và cũng không nằm trên $SS'$.

*Điểm $P$.* Đường thẳng $SL$ không phải là tiếp tuyến $y = 1$, nên nó cắt lại $\Omega$ tại một điểm $P_0$. Ở đây $P_0 \ne L$, $S'$, $E$, vì $L$ không nằm trên đường nào trong ba đường $\Omega$, $SS'$, $SE$ (nó nằm trên $BE$, và $L \ne E$). Ta cũng có $P_0 \ne B$, vì hai đường thẳng $SB$ và $DL$ chỉ cắt nhau tại $D \ne L$. Hai đường thẳng $SS'$, $S'B$ lần lượt vuông góc với $BC$, $BS$, và $DL \parallel BC$. Vậy
$$ \measuredangle LP_0B \equiv \measuredangle SP_0B \equiv \measuredangle SS'B \equiv \measuredangle(BC, BS) \equiv \measuredangle LDB . $$
Cả $P_0$ và $D$ đều không nằm trên $LB = BE$, nên $P_0 \in \omega$ theo @thm:dan-concyclic. Hai đường tròn $\omega \ne \Omega$ chỉ cắt nhau tại $B$ và $P$, nên $P_0 = P$. Vậy $L$, $P$, $S$ thẳng hàng. Nếu $P = A$ thì $LA$ là một đường kính của $\omega$, vì $LD \perp DA$. Khi đó $\angle ABE = 90^\circ$, và $AE$ là một đường kính của $\Omega$, nên $A = S$, vô lý.

*Điểm $T$.* Vì $P \ne S$, $S'$ nên đường thẳng $PS'$ cắt $AE$ tại một điểm $T$, và $T \ne P$ vì $P \ne A$, $E$. Góc $SPS'$ vuông, nên $PT \perp PL$. Nếu $T = D$ thì $LD$ là một đường kính của $\omega$, nên $BE \perp BS$, cũng như $BS'$. Khi đó $E = S'$ và $A = S$, vô lý. Vậy $T \ne D$, và $DT \perp DL$. Bây giờ $P$ và $D$ nằm trên đường tròn đường kính $LT$, đường tròn này là $\omega$, và $T \in \omega$.

*Điểm $M$.* Phép đối xứng qua đường thẳng đi qua tâm và song song với $BC$ đổi chỗ $A$ với $E$ và $S$ với $S'$. Vậy theo @prop:dan-reflection (b),
$$ \measuredangle LPA \equiv \measuredangle SPA \equiv \measuredangle SEA \equiv \measuredangle EAS' \equiv \measuredangle EBS' \equiv \measuredangle LBS' . $$
Nếu $PA \parallel BS'$ thì từ đây ta được $PL = BL$ và $P \in BE$, vô lý. Vậy $AP$ cắt $BS'$ tại một điểm $M$, khác $B$ và khác $P$. Các đường thẳng $AP$ và $BS'$ lần lượt chỉ cắt $SP$ và $BE$ tại $P$ và $B$, nên cả hai đều không chứa $L$. Do đó $M \ne L$, các điểm $P$ và $B$ không nằm trên $LM$, và từ chính đẳng thức trên cùng với @thm:dan-concyclic, $M$ nằm trên $\omega$.

*Định lý Pascal.* Năm điểm $P$, $M$, $B$, $D$, $T$ của $\omega$ khác nhau. Thật vậy, $D$ nằm bên trong $\Omega$, $B \notin AE$, $M \ne D$ vì $BS'$ chỉ cắt $BS$ tại $B$, và $M \ne T$ vì $AP$ chỉ cắt $AE$ tại $A \notin PS'$. Trong lục giác $PPMBDT$, đường thẳng $PM$ cắt $DT$ tại $A$, và $MB$ cắt $TP$ tại $S'$. Nếu tiếp tuyến tại $P$ song song với $BD$ thì theo @cor:pbf-pascal-tangent (b), $AS' \parallel BS$. Vì $BS \perp BS'$ nên từ đây ta được $\angle AS'B = 90^\circ$. Khi đó $AB$ là một đường kính của $\Omega$ và $\angle ACB = 90^\circ$, vô lý. Vậy tiếp tuyến tại $P$ cắt $BD$ tại một điểm $X$. Theo @cor:pbf-pascal-tangent (a), $X$ nằm trên $AS'$, đường phân giác của $\angle BAC$.
:::

::: check chk:pbf-olympiad

1. Trong @ex:pbf-imo2016, vì sao $X \ne B$, và vì sao lời giải thứ hai cần $X \ne F$?
2. Lời giải nào trong ba lời giải dùng thứ tự của các điểm trên $\Gamma_2$, và dùng ở đâu?
3. Trong @ex:pbf-imo2023, vì sao tiếp tuyến tại $P$ không song song với $BD$?
:::
