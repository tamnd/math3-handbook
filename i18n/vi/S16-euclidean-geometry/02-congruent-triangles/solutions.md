---
title: Lời giải
source: content/S16-euclidean-geometry/02-congruent-triangles/solutions.md
source_hash: "4f62907d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cgr-matching
1. $YZ = VW$, và $\angle W = \angle Z$.
2. Có. Cả hai đều cho $A \to Q$, $B \to R$ và $C \to P$; chỉ khác thứ tự ta liệt kê các cặp.
3. Không. Mệnh đề thứ hai cho $C \to Q$, $A \to R$ và $B \to P$, đó là một phép tương ứng khác.
:::

::: answer chk:cgr-sas
1. Góc $\angle PQR$ tại $Q$, nơi hai cạnh gặp nhau.
2. Có: $\angle B$ nằm giữa $AB$ và $BC$, và $\triangle ABC \cong \triangle XYZ$.
3. Không. Góc tại $A$ không nằm giữa hai cạnh $AB$ và $BC$, nên đây không phải là c.g.c.
:::

::: answer chk:cgr-base-angles
1. $\angle Q = \angle R$, và cạnh đáy là $QR$.
2. $\angle C = \angle B = 73^\circ$. Không cần đến các độ dài.
3. Phép tương ứng $A \to A$, $B \to B$, $C \to C$ chỉ cho $\angle B = \angle B$. Ta cần phép tương ứng đưa $B$ tới $C$.
:::

::: answer chk:cgr-asa
1. $KM$.
2. $B \to Q$ và $C \to R$, nên $A \to P$, và $\triangle ABC \cong \triangle PQR$.
3. Trên tia đối, $C'$ sẽ tạo với $DE$ góc $180^\circ - \angle EDF$, theo tính chất hai góc kề bù. Khi đó hàng 2 sẽ sai, và c.g.c không áp dụng được.
:::

::: answer chk:cgr-sss
1. $A \to Y$, $B \to Z$ và $C \to X$, nên $\triangle ABC \cong \triangle YZX$.
2. Khi đó đoạn thẳng $CG$ cắt đường thẳng $AB$ tại một điểm $H$, theo tiên đề chia mặt phẳng, và hai tam giác cân $ACG$ và $BCG$ tồn tại.
3. Có. Đường chéo chia khung thành hai tam giác. Theo c.c.c, các góc của mỗi tam giác được cố định, nên các góc của khung, là các góc của các tam giác hoặc tổng của chúng, cũng được cố định.
:::

::: answer chk:cgr-using
1. c.c.c, với cạnh chung $AC$.
2. Không. Góc tại $P$ không nằm giữa $PQ$ và $QR$. Đây là c.c.g, không phải là một trường hợp bằng nhau.
3. Bước 4. Điểm $E$ nằm ngoài đoạn $AB$ về phía $B$, nên $AB = AE - EB$ chứ không phải $AE + EB$. Hình vẽ đặt $P$ nằm trong tam giác, và chứng minh đã đọc điều này từ hình vẽ.
:::

## Bài tập

::: solution exr:cgr-list-parts
(a) $PQ = ST$, $QR = TU$, $RP = US$, $\angle P = \angle S$, $\angle Q = \angle T$ và $\angle R = \angle U$.

(b) $\angle R = \angle U$, và $QR = TU$.

(c) $\triangle RPQ \cong \triangle UST$.
:::

::: solution exr:cgr-find-matching
(a) $K \to X$, $L \to Z$ và $M \to Y$.

(b) c.g.c: $KL = XZ$, $\angle L = \angle Z$ và $LM = ZY$, và góc nằm giữa hai cạnh. Vậy $\triangle KLM \cong \triangle XZY$.

(c) $\angle X$.
:::

::: solution exr:cgr-which-test
(a) c.g.c, $\triangle ABC \cong \triangle DEF$. (b) g.c.g, $\triangle ABC \cong \triangle DEF$. (c) Không có trường hợp nào: góc tại $A$ không nằm giữa $AB$ và $BC$. (d) Không có trường hợp nào. (e) c.c.c, $\triangle ABC \cong \triangle EFD$. (f) g.c.g với phép tương ứng $C \to E$, $A \to D$, $B \to F$, nên $\triangle ABC \cong \triangle DFE$.
:::

::: solution exr:cgr-included
(a) $\angle HGI$, góc tại $G$. (b) $HI$. (c) Hai cạnh $HI$ và $IG$ gặp nhau tại $I$. Các góc tại $G$ và tại $H$ không xen giữa chúng.
:::

::: solution exr:cgr-letter-error
(a) Dữ kiện cho tương ứng $A \to E$, $B \to F$ và $C \to D$, chứ không phải $A \to D$, $B \to E$ và $C \to F$.

(b) $\triangle ABC \cong \triangle EFD$.

(c) Không. Dữ kiện cho $\angle A = \angle E$. Chúng không nói gì về $\angle A$ và $\angle D$.
:::

::: solution exr:cgr-base-angle-values
(a) $\angle C = 52^\circ$ và $\angle A = 180^\circ - 104^\circ = 76^\circ$.

(b) $\angle B + \angle C = 140^\circ$ và $\angle B = \angle C$, nên mỗi góc bằng $70^\circ$.

(c) $\angle A = \angle B = \angle C$, nên mỗi góc bằng $60^\circ$.
:::

::: solution exr:cgr-perp-midpoint
Phép tương ứng là $A \to B$, $M \to M$, $P \to P$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $AM = BM$ | $M$ là trung điểm của $AB$ |
| 2. $\angle AMP = \angle BMP = 90^\circ$ | $PM$ vuông góc với $AB$ |
| 3. $MP = MP$ | cùng một đoạn thẳng |
| 4. $\triangle AMP \cong \triangle BMP$ | c.g.c, với 1, 2 và 3 |
| 5. $PA = PB$ | các yếu tố tương ứng của 4 |
:::

::: solution exr:cgr-bisect-other
So sánh $\triangle AMD$ với $\triangle BMC$, với $A \to B$, $M \to M$, $D \to C$. Ta có $AM = BM$ và $DM = CM$, vì $M$ là trung điểm của cả hai đoạn thẳng. Hai góc $\angle AMD$ và $\angle BMC$ là hai góc đối đỉnh, nên chúng bằng nhau theo @thm:prf-vertical-angles. Theo c.g.c, $\triangle AMD \cong \triangle BMC$. Vậy $AD = BC$ và $\angle MAD = \angle MBC$.
:::

::: solution exr:cgr-quad-diagonal
(a) Phép tương ứng là $A \to C$, $B \to D$, $C \to A$. Khi đó $AB = CD$ và $BC = DA$ là giả thiết, và $CA = AC$ là cùng một đoạn thẳng. Theo c.c.c, $\triangle ABC \cong \triangle CDA$.

(b) Góc $\angle ABC$ tương ứng với $\angle CDA$, nên chúng bằng nhau.

(c) $\angle BAC$ tương ứng với $\angle DCA$, và $\angle BCA$ tương ứng với $\angle DAC$.
:::

::: solution exr:cgr-bisector-points
So sánh $\triangle ABP$ với $\triangle ACP$, với $A \to A$, $B \to C$, $P \to P$. Ta có $AB = AC$, $\angle BAP = \angle CAP$ vì $AP$ là tia phân giác của góc, và $AP = AP$. Theo c.g.c, $\triangle ABP \cong \triangle ACP$, nên $PB = PC$ và $\angle ABP = \angle ACP$.
:::

::: solution exr:cgr-medians-isosceles
Chứng minh thứ nhất. $AM = \tfrac{1}{2}AB = \tfrac{1}{2}AC = AN$. Trong $\triangle ABN$ và $\triangle ACM$, với $A \to A$, $B \to C$, $N \to M$: $AB = AC$, góc tại $A$ là cùng một góc trong cả hai tam giác, và $AN = AM$. Theo c.g.c, hai tam giác bằng nhau, nên $BN = CM$.

Chứng minh thứ hai. $MB = \tfrac{1}{2}AB = \tfrac{1}{2}AC = NC$. Hai góc $\angle MBC$ và $\angle NCB$ là hai góc ở đáy $\angle B$ và $\angle C$, nên chúng bằng nhau theo @thm:cgr-base-angles. Cùng với $BC = CB$, c.g.c cho $\triangle MBC \cong \triangle NCB$, với $M \to N$, $B \to C$, $C \to B$. Vậy $MC = NB$.
:::

::: solution exr:cgr-base-points
So sánh $\triangle ABD$ với $\triangle ACE$, với $A \to A$, $B \to C$, $D \to E$. Ta có $AB = AC$ và $BD = CE$. Điểm $D$ nằm trên tia $BC$ và $E$ nằm trên tia $CB$, nên $\angle ABD = \angle ABC$ và $\angle ACE = \angle ACB$. Hai góc này bằng nhau theo @thm:cgr-base-angles. Theo c.g.c, $\triangle ABD \cong \triangle ACE$, nên $AD = AE$.
:::

::: solution exr:cgr-overlap-columns
(a) Phép tương ứng là $A \to A$, $B \to C$, $E \to D$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $AB = AC$ | giả thiết |
| 2. $\angle BAE = \angle CAD$ | cùng một góc: $E$ nằm trên tia $AC$ và $D$ nằm trên tia $AB$ |
| 3. $AE = AD$ | giả thiết |
| 4. $\triangle ABE \cong \triangle ACD$ | c.g.c, với 1, 2 và 3 |
| 5. $BE = CD$ | các yếu tố tương ứng của 4 |

(b) $D$ nằm giữa $A$ và $B$, và $E$ nằm giữa $A$ và $C$, nên theo tiên đề thước thẳng $DB = AB - AD = AC - AE = EC$. Trong $\triangle DBC$ và $\triangle ECB$, với $D \to E$, $B \to C$, $C \to B$: $DB = EC$, $\angle DBC = \angle ECB$ theo @thm:cgr-base-angles, và $BC = CB$. Theo c.g.c, hai tam giác bằng nhau, nên $\angle BDC = \angle CEB$.
:::

::: solution exr:cgr-circular
Trong chương này, chứng minh của c.c.c (@thm:cgr-sss) dùng @thm:cgr-base-angles trong mỗi trường hợp. Vì vậy một chứng minh định lý về hai góc ở đáy bằng c.c.c đã giả định điều nó phải chứng minh: đó là lập luận vòng quanh. Lập luận của học sinh là một chứng minh đúng trong một cuốn sách mà ở đó c.c.c được chứng minh theo cách khác, hoặc được lấy làm tiên đề.
:::

::: solution exr:cgr-pond
So sánh $\triangle ACB$ với $\triangle DCE$, với $A \to D$, $C \to C$, $B \to E$. Ta có $CA = CD$ và $CB = CE$. Tia $CD$ là tia đối của tia $CA$, và tia $CE$ là tia đối của tia $CB$, nên $\angle ACB$ và $\angle DCE$ là hai góc đối đỉnh, bằng nhau theo @thm:prf-vertical-angles. Theo c.g.c, hai tam giác bằng nhau, nên $AB = DE = 46$ m.
:::

::: solution exr:cgr-ssa-draw
(a) Vẽ cạnh của góc tại $A$, và vẽ một đường tròn tâm $B$ bán kính 6 cm. Nó cắt cạnh đó tại hai điểm, nên có hai tam giác. Chúng có $AC \approx 9.2$ cm và $AC \approx 3.0$ cm.

(b) Chỉ có một tam giác, với $AC \approx 13.5$ cm. Đường tròn bán kính 9 cm cắt đường thẳng chứa cạnh đó hai lần, nhưng điểm thứ hai nằm trên tia đối, ở phía bên kia của $A$. Ở đó góc tại $A$ bằng $140^\circ$, không phải $40^\circ$.

(c) Không có tam giác nào. Khoảng cách từ $B$ đến đường thẳng chứa cạnh đó khoảng 5,1 cm, lớn hơn 4 cm, nên đường tròn bán kính 4 cm không chạm tới cạnh đó.
:::

::: solution exr:cgr-bisect-construction
$AB = AC$, vì $B$ và $C$ nằm trên một đường tròn tâm $A$. $BD = CD$, vì hai đường tròn có cùng bán kính. $AD = AD$. Theo c.c.c, $\triangle ABD \cong \triangle ACD$, với $A \to A$, $B \to C$, $D \to D$. Vậy $\angle BAD = \angle CAD$. Vì $D$ nằm trong góc, tia $AD$ là tia phân giác của $\angle BAC$.
:::

::: hint exr:cgr-pentagon
So sánh các tam giác $ABC$, $BCD$, $CDE$, $DEA$ và $EAB$. Mỗi tam giác có hai cạnh của ngũ giác và góc giữa chúng.
:::

::: solution exr:cgr-pentagon
(a) Trong $\triangle ABC$ và $\triangle BCD$, với $A \to B$, $B \to C$, $C \to D$: $AB = BC$, $\angle ABC = \angle BCD$ và $BC = CD$. Theo c.g.c, chúng bằng nhau, nên $AC = BD$. Tương tự, $BD = CE$, $CE = DA$ và $DA = EB$. Đó là năm đường chéo.

(b) Tam giác $ABC$ có $BA = BC$, nên $\angle BAC = \angle BCA$ theo @thm:cgr-base-angles. Tam giác $ACD$ có $AC = AD$ theo (a), nên nó là tam giác cân tại đỉnh $A$.
:::

::: hint exr:cgr-equilateral-outward
So sánh $\triangle ABQ$ với $\triangle APC$. Mỗi góc của một tam giác đều bằng $60^\circ$, theo @cor:cgr-equilateral và tổng các góc. Chỉ ra rằng $\angle BAQ = \angle PAC = \angle BAC + 60^\circ$.
:::

::: solution exr:cgr-equilateral-outward
Điểm $Q$ nằm ở phía bên kia của đường thẳng $AC$ so với $B$, và $\angle BAC + 60^\circ < 180^\circ$. Vậy theo tiên đề thước đo góc, $C$ nằm trong góc $\angle BAQ$, và $\angle BAQ = \angle BAC + \angle CAQ = \angle BAC + 60^\circ$. Tương tự, $\angle PAC = \angle PAB + \angle BAC = 60^\circ + \angle BAC$. Vậy $\angle BAQ = \angle PAC$. Ngoài ra $AB = AP$ và $AQ = AC$, vì chúng là các cạnh của các tam giác đều. Theo c.g.c, với $A \to A$, $B \to P$, $Q \to C$, ta được $\triangle ABQ \cong \triangle APC$. Vậy $BQ = PC$.
:::

::: hint exr:cgr-two-isosceles
Trước hết dùng c.c.c để chỉ ra rằng $AD$ là tia phân giác của $\angle BAC$. Sau đó cho $M$ là điểm mà đoạn thẳng $AD$ cắt đường thẳng $BC$, và so sánh $\triangle ABM$ với $\triangle ACM$.
:::

::: solution exr:cgr-two-isosceles
Trong $\triangle ABD$ và $\triangle ACD$, ta có $AB = AC$, $DB = DC$ và $AD = AD$. Theo c.c.c, $\triangle ABD \cong \triangle ACD$, nên $\angle BAD = \angle CAD$.

Hai điểm $A$ và $D$ nằm khác phía đối với đường thẳng $BC$, nên đoạn thẳng $AD$ cắt đường thẳng này tại một điểm $M$, theo @def:prf-axiom-plane. Đường thẳng $AD$ không đi qua $B$ hay $C$, nên $M$ không trùng với điểm nào trong hai điểm đó. $M$ nằm trên tia $AD$, nên $\angle BAM = \angle CAM$. Cùng với $AB = AC$ và $AM = AM$, c.g.c cho $\triangle ABM \cong \triangle ACM$. Vậy $BM = CM$ và $\angle AMB = \angle AMC$.

$M$ nằm trên đường thẳng $BC$ với $BM = CM$ và $B \ne C$. Theo tiên đề thước thẳng, số của $M$ nằm chính giữa số của $B$ và số của $C$, nên $M$ là trung điểm của $BC$. Khi đó $\angle AMB$ và $\angle AMC$ là hai góc kề bù, nên tổng của chúng bằng $180^\circ$. Chúng bằng nhau, nên mỗi góc bằng $90^\circ$.
:::

::: hint exr:cgr-hilbert
Dùng tiên đề hai lần, một lần với hai chữ $B$ và $C$ đổi chỗ cho nhau. Với cạnh thứ ba, lấy điểm $G$ trên tia $EF$ với $EG = BC$, và làm theo chứng minh của g.c.g.
:::

::: solution exr:cgr-hilbert
Cho $AB = DE$, $AC = DF$ và $\angle A = \angle D$. Tiên đề cho $\angle B = \angle E$. Áp dụng cho hai tam giác $ACB$ và $DFE$, với $AC = DF$, $AB = DE$ và $\angle A = \angle D$, nó cho $\angle C = \angle F$.

Còn phải chứng minh $BC = EF$. Theo tiên đề thước thẳng, tia $EF$ có một điểm $G$ với $EG = BC$. Áp dụng tiên đề cho hai tam giác $BAC$ và $EDG$: $BA = ED$, $BC = EG$, và $\angle ABC = \angle DEF = \angle DEG$, vì $G$ nằm trên tia $EF$. Vậy $\angle BAC = \angle EDG$. Khi đó $\angle EDG = \angle EDF$. Hai điểm $G$ và $F$ nằm trên một tia gốc $E$, nên chúng nằm cùng phía đối với đường thẳng $DE$, theo @lem:prf-ray-one-side. Theo tiên đề thước đo góc, hai tia $DG$ và $DF$ trùng nhau. Vậy $G$ nằm trên các đường thẳng $DF$ và $EF$, mà hai đường này chỉ cắt nhau tại $F$, theo @thm:prf-lines-meet-once. Vậy $G = F$, và $EF = EG = BC$. Cả sáu yếu tố đều bằng nhau.
:::

::: hint exr:cgr-quadrilateral-test
(b) Tìm mỗi độ dài bằng công thức khoảng cách. (c) Hãy hỏi điểm $D$ có thể nằm ở phía nào của đường thẳng $AC$.
:::

::: solution exr:cgr-quadrilateral-test
(a) Một hình vuông có cạnh 1 cm, và một hình thoi có cạnh 1 cm và một góc $60^\circ$.

(b) $AB = \sqrt{5}$ và $BC = \sqrt{13}$ trong cả hai tứ giác. $CD = CD' = \sqrt{4.25}$ và $DA = D'A = \sqrt{4.25}$, và $AC = 4$. Nhưng $BD = \sqrt{1 + 6.25} = \sqrt{7.25} \approx 2.69$ và $BD' = \sqrt{1 + 2.25} = \sqrt{3.25} \approx 1.80$. Tứ giác thứ nhất là tứ giác lồi, còn tứ giác thứ hai là một tứ giác lõm hình mũi tên.

(c) Theo c.c.c, tam giác $ABC$ được xác định bởi $AB$, $BC$ và $CA$, và tam giác $ACD$ bởi $AC$, $CD$ và $DA$. Nhưng hai tam giác có thể ghép với nhau dọc theo $AC$ theo hai cách: $D$ ở phía bên kia của đường thẳng $AC$ so với $B$, hoặc ở cùng phía. Hai cách đó cho $D$ và ảnh đối xứng $D'$ của nó.
:::
