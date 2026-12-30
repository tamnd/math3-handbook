---
title: Lời giải
source: content/S16-euclidean-geometry/06-similar-triangles/solutions.md
source_hash: "b110dc7a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smr-intercept
1. Theo @thm:smr-intercept, $AE / AC = AD / AB = 2/8$, nên $AE = 12 \cdot \tfrac{1}{4} = 3$ và $EC = 12 - 3 = 9$.
2. Theo @cor:smr-intercept-third, $DE / BC = AD / AB = \tfrac{1}{4}$, nên $DE = 2.5$.
3. Bước chỉ ra rằng $\operatorname{area}(BDE) = \operatorname{area}(CDE)$. Hai điểm $B$ và $C$ nằm trên một đường thẳng song song với $DE$, nên hai tam giác có chung đáy $DE$ thì có cùng chiều cao.
4. Nếu $AD : DB = \sqrt{2} : 1$ thì không có đoạn nào nằm vừa một số tự nhiên lần trong cả $AD$ và $DB$, vì khi đó $AD / DB$ sẽ là một phân số. Vậy không có đoạn bằng nhau nào để chia $AB$.
:::

::: answer chk:smr-converse
1. Có. $AD / AB = 4/10 = 0.4$ và $AE / AC = 6/15 = 0.4$, nên $DE$ song song với $BC$ theo @thm:smr-intercept-converse.
2. $AE / 15 = 3 / 10$, nên $AE = 4.5$.
3. Đánh dấu $4 + 3 = 7$ bước bằng nhau, nối bước thứ bảy với $B$, rồi vẽ đường song song đi qua bước thứ tư. Đường này cắt $AB$ tại $X$ với $AX : XB = 4 : 3$.
4. Bước cuối cùng, bước kết luận $E' = E$ từ $AE' / AC = AE / AC$.
:::

::: answer chk:smr-similar
1. $\angle Y = \angle Q$, và $YZ = 3 \cdot QR = 15$.
2. Tam giác thứ nhất có các góc $40^\circ$, $75^\circ$ và $180^\circ - 40^\circ - 75^\circ = 65^\circ$. Tam giác thứ hai có các góc $75^\circ$, $65^\circ$ và $40^\circ$. Vậy chúng đồng dạng theo @thm:smr-aa, và các đỉnh có góc $40^\circ$, có góc $75^\circ$ và có góc $65^\circ$ tương ứng với nhau.
3. Hai tam giác đều luôn đồng dạng: mọi góc của chúng đều bằng $60^\circ$, nên áp dụng được trường hợp g.g. Hai tam giác cân không nhất thiết đồng dạng: một tam giác có thể có góc $20^\circ$ xen giữa hai cạnh bằng nhau, còn tam giác kia có góc $100^\circ$.
4. Trường hợp g.c.g (@thm:cgr-asa), cho hai tam giác $AB'C'$ và $DEF$.
:::

::: answer chk:smr-sas-sss
1. Các cạnh 15, 21, 30 bằng 3 lần 5, 7, 10, nên tam giác đó đồng dạng theo @thm:smr-sss. Với 10, 14, 21, các tỉ số là $10/5 = 2$, $14/7 = 2$ và $21/10 = 2.1$, nên nó không đồng dạng.
2. Có. Các góc bằng nhau nằm ở $B$ và $E$, và các cạnh kề các góc này có tỉ số $DE / AB = 6/4 = 1.5$ và $EF / BC = 9/6 = 1.5$. Theo @thm:smr-sas, $\triangle ABC \sim \triangle DEF$.
3. Hai hình chữ nhật 3 x 5 và 6 x 10 đồng dạng: mọi góc đều là góc vuông, và các cạnh có tỉ số 2. Hai hình chữ nhật 3 x 5 và 5 x 7 thì không: $5/3 \ne 7/5$, và cách tương ứng còn lại cho $5/5 \ne 7/3$.
4. Trường hợp c.c.c (@thm:cgr-sss), cho hai tam giác $AB'C'$ và $DEF$.
:::

::: answer chk:smr-uses
1. $H = \tfrac{2}{3.2} \cdot 40 = 25$ m.
2. $AT = \tfrac{30}{10} \cdot 8 = 24$ m.
3. $BD / DC = 5/7$, nên $BD = \tfrac{5}{12} \cdot 9 = 3.75$.
4. Các tia nắng song song, mặt đất phẳng, và cây gậy cùng kim tự tháp đứng vuông góc với mặt đất.
:::

::: answer chk:smr-area
1. Chu vi là $3 \cdot 12 = 36$ cm, và diện tích là $3^2 \cdot 6 = 54\ \text{cm}^2$.
2. $k^2 = 50 / 8 = 6.25$, nên $k = 2.5$.
3. $AD / AB = 1/3$, nên tam giác $ADE$ có diện tích bằng $\tfrac{1}{9}$ diện tích của $ABC$, và hình thang $DBCE$ có diện tích bằng $\tfrac{8}{9}$.
4. Hình vẽ cắt một tam giác thành 4 bản sao nhỏ bằng một nửa, điều này cho $k = 2$. Với $k = 3$ ta có thể cắt thành 9 bản sao, nhưng với $k = \sqrt{2}$ thì điều này chỉ làm được với những tam giác đặc biệt, chẳng hạn tam giác vuông cân, được đường cao của nó cắt thành 2 bản sao bằng nhau. Chứng minh của @thm:smr-area-ratio áp dụng cho mọi $k$.
:::

## Bài tập

::: solution exr:smr-intercept-numbers
Theo @thm:smr-intercept, $AE / EC = AD / DB = 3/5$, nên $EC = 4.5 \cdot \tfrac{5}{3} = 7.5$ cm và $AC = 4.5 + 7.5 = 12$ cm. Theo @cor:smr-intercept-third, $DE / BC = AD / AB = 3/8$, nên $DE = 12 \cdot \tfrac{3}{8} = 4.5$ cm.
:::

::: solution exr:smr-converse-numbers
(a) $AD / DB = 6/4 = 1.5$ và $AE / EC = 9/6 = 1.5$. Hai tỉ số bằng nhau, nên $DE$ song song với $BC$ theo @thm:smr-intercept-converse.

(b) $AD / AB = 5/8 = 0.625$ và $AE / AC = 7/11 \approx 0.636$. Hai tỉ số khác nhau, nên $DE$ không song song với $BC$; nếu nó song song thì @thm:smr-intercept sẽ làm cho hai tỉ số bằng nhau.
:::

::: solution exr:smr-divide-board
(a) Đánh dấu 7 bước bằng nhau trên một tia đi ra từ $A$, nối bước thứ bảy với $B$, rồi vẽ đường song song đi qua bước thứ hai. Các phần phải dài $\tfrac{2}{7} \cdot 11 \approx 3.14$ cm và $\tfrac{5}{7} \cdot 11 \approx 7.86$ cm.

(b) Đánh dấu 3 bước bằng nhau, nối bước thứ ba với $B$, rồi vẽ các đường song song đi qua bước thứ nhất và bước thứ hai. Mỗi phần dài $10 / 3 \approx 3.33$ cm. Một cây thước chia milimét không thể đánh dấu đúng độ dài này, nhưng phép dựng hình thì làm được.
:::

::: solution exr:smr-matching
(a) $\angle P = \angle X$, $\angle Q = \angle Y$, $\angle R = \angle Z$.

(b) $XY = 2.5 \cdot PQ = 10$, $YZ = 2.5 \cdot QR = 15$, và $PR = XZ / 2.5 = 8$.
:::

::: solution exr:smr-which-test
(a) Các góc thứ ba là $\angle C = 180^\circ - 35^\circ - 85^\circ = 60^\circ$ và $\angle F = 180^\circ - 60^\circ - 35^\circ = 85^\circ$. Vậy cả hai tam giác đều có các góc $35^\circ$, $60^\circ$ và $85^\circ$, và theo trường hợp g.g, $\triangle ABC \sim \triangle EFD$, với $A \to E$, $B \to F$, $C \to D$.

(b) Theo thứ tự tăng dần, các cạnh là 3; 5; 7 và 4,5; 7,5; 10,5, với các tỉ số đều bằng $1.5$. Vậy hai tam giác đồng dạng theo trường hợp c.c.c. Sự tương ứng đưa $AB = 3$ thành $EF = 4.5$, $BC = 5$ thành $FD = 7.5$ và $CA = 7$ thành $DE = 10.5$. Đỉnh $B$ là đỉnh chung của $AB$ và $BC$, nên nó ứng với đỉnh chung $F$ của $EF$ và $FD$. Tương tự, $A \to E$ và $C \to D$: $\triangle ABC \sim \triangle EFD$.

(c) Các góc bằng nhau nằm ở $A$ và $E$. Các cạnh kề $A$ là 4 và 6, các cạnh kề $E$ là $ED = 8$ và $EF = 12$, theo tỉ số 2. Theo trường hợp c.g.c, $\triangle ABC \sim \triangle EDF$, với $A \to E$, $B \to D$, $C \to F$.
:::

::: solution exr:smr-shadow
Cột cờ và cô bé đều đứng thẳng, và các tia nắng song song, nên hai tam giác đồng dạng theo trường hợp g.g. Chiều cao là $\tfrac{1.5}{1.8} \cdot 9.6 = 8$ m.
:::

::: solution exr:smr-area-numbers
(a) Chu vi là $3 \cdot 14 = 42$ cm, theo @prop:smr-lengths, và diện tích là $9 \cdot 9 = 81\ \text{cm}^2$, theo @thm:smr-area-ratio.

(b) $k^2 = 2$, nên $k = \sqrt{2} \approx 1.41$.
:::

::: solution exr:smr-x-shape
Hai góc $\angle AOB$ và $\angle COD$ là hai góc đối đỉnh, nên chúng bằng nhau (@thm:prf-vertical-angles). Hai góc $\angle OAB$ và $\angle OCD$ là hai góc so le trong tạo bởi hai đường song song $AB$, $CD$ và cát tuyến $AC$, nên chúng bằng nhau (@thm:pll-parallel-alternate). Theo @thm:smr-aa, $\triangle OAB \sim \triangle OCD$ với $O \to O$, $A \to C$, $B \to D$. Các cạnh tương ứng cho $OA / OC = OB / OD = AB / CD$. Với các số đã cho, $AB = 5 \cdot \tfrac{6}{4} = 7.5$.
:::

::: solution exr:smr-altitude-mean
Các góc của tam giác $ABC$ tại $A$ và $B$ có tổng bằng $90^\circ$ (@cor:pll-angle-facts (a)). Trong tam giác vuông $ACH$, góc tại $C$ bằng $90^\circ - \angle A$, nên nó bằng $\angle B$. Hai tam giác $ACH$ và $CBH$ có góc vuông tại $H$, và $\angle ACH = \angle CBH$. Theo trường hợp g.g, $\triangle ACH \sim \triangle CBH$ với $A \to C$, $C \to B$, $H \to H$. Vậy $AH / CH = CH / BH$, tức là $CH^2 = AH \cdot HB$.

Với $AH = 4$ và $HB = 9$: $CH^2 = 36$ và $CH = 6$. Theo @ex:smr-altitude, $AC^2 = AH \cdot AB = 4 \cdot 13 = 52$ và $BC^2 = BH \cdot AB = 9 \cdot 13 = 117$, nên $AC = 2\sqrt{13} \approx 7.21$ và $BC = 3\sqrt{13} \approx 10.82$.
:::

::: solution exr:smr-bisector-numbers
Theo @thm:smr-angle-bisector, $BD / DC = AB / AC = 8/12 = 2/3$, nên $BD = \tfrac{2}{5} \cdot 15 = 6$ và $DC = 9$. Với đường phân giác kẻ từ $B$, $AE / EC = BA / BC = 8/15$, nên $AE = \tfrac{8}{23} \cdot 12 = \tfrac{96}{23} \approx 4.17$ và $EC = \tfrac{15}{23} \cdot 12 = \tfrac{180}{23} \approx 7.83$.
:::

::: solution exr:smr-trapezoid
(a) Như ở @exr:smr-x-shape, $\triangle OAB \sim \triangle OCD$ với tỉ số $AB / CD = 3$ của $OAB$ so với $OCD$, nên $AO : OC = 3 : 1$.

(b) Theo @thm:smr-area-ratio, $\operatorname{area}(AOB) : \operatorname{area}(COD) = 9 : 1$.

(c) Diện tích của $AOB$ là 27. Hai tam giác $AOD$ và $COD$ có các đáy $AO$ và $OC$ nằm trên đường thẳng $AC$ và có chung đỉnh $D$, nên theo @lem:smr-same-height, $\operatorname{area}(AOD) = 3 \cdot \operatorname{area}(COD) = 9$. Tương tự, $\operatorname{area}(BOC) = 9$. Hình thang có diện tích $27 + 9 + 9 + 3 = 48$.
:::

::: solution exr:smr-equivalence
(a) Với sự tương ứng $A \to A$, $B \to B$, $C \to C$, mỗi góc bằng chính nó, và mỗi tỉ số bằng 1.

(b) Các góc bằng nhau vẫn bằng nhau khi ta đọc các đẳng thức từ phải sang trái. Các tỉ số là $AB / DE = 1/k$, $BC / EF = 1/k$ và $CA / FD = 1/k$.

(c) Các góc: $\angle A = \angle D = \angle G$, và tương tự tại các đỉnh khác. Các tỉ số: $GH / AB = (GH / DE) \cdot (DE / AB) = m k$, và tương tự cho hai cặp cạnh còn lại.
:::

::: solution exr:smr-find-error
Góc $A$ nằm giữa hai cạnh $AB$ và $AC$, nhưng các cạnh đã cho của $ABC$ là $AB$ và $BC$. Góc xen giữa $AB$ và $BC$ là góc $B$. Vậy góc bằng nhau không xen giữa hai cạnh tỉ lệ, và đây là c.c.g chứ không phải c.g.c (@pit:smr-ssa). Kết luận sẽ đúng nếu ta thay $\angle A = \angle D$ bằng $\angle B = \angle E$: khi đó trường hợp c.g.c cho $\triangle ABC \sim \triangle DEF$.
:::

::: solution exr:smr-mirror
Gọi $T$ là gốc và $P$ là ngọn cây, $M$ là cái gương, $L$ là điểm trên mặt đất ngay dưới mắt $E$ của Lan. Hai tia $PM$ và $ME$ tạo với mặt đất các góc bằng nhau, nên $\angle PMT = \angle EML$. Cái cây và Lan đều đứng thẳng, nên các góc tại $T$ và $L$ là góc vuông. Theo trường hợp g.g, $\triangle PTM \sim \triangle ELM$, và $PT / EL = TM / LM$. Vậy $PT = 1.5 \cdot \tfrac{12}{1.6} = 11.25$ m.
:::

::: solution exr:smr-half-area
(a) Tam giác $ADE$ đồng dạng với $ABC$ theo tỉ số $k = AD / AB$, và diện tích của nó bằng $k^2$ lần diện tích của $ABC$. Từ $k^2 = \tfrac{1}{4}$ ta được $k = \tfrac{1}{2}$, nên $AD = 6$ cm: $D$ là trung điểm của $AB$.

(b) Bây giờ $k^2 = \tfrac{1}{2}$, nên $k = 1 / \sqrt{2}$ và $AD = 12 / \sqrt{2} = 6\sqrt{2} \approx 8.49$ cm, tức là khoảng 85 mm.
:::

::: solution exr:smr-midsegment
Gọi $D$ và $E$ là trung điểm của $AB$ và $AC$. Khi đó $AD / AB = \tfrac{1}{2} = AE / AC$, nên $DE$ song song với $BC$ theo @thm:smr-intercept-converse. Theo @cor:smr-intercept-third, $DE / BC = AD / AB = \tfrac{1}{2}$, nên $DE = \tfrac{1}{2} BC$.
:::

::: hint exr:smr-medians
Hãy so sánh hai tam giác $ABM$ và $DEN$: bạn biết gì về các góc tại $B$ và $E$, và về các cạnh kề các góc này?
:::

::: solution exr:smr-medians
Các góc tại $B$ và $E$ bằng nhau, $DE = k \cdot AB$, và $EN = \tfrac{1}{2} EF = \tfrac{1}{2} k \cdot BC = k \cdot BM$. Theo trường hợp c.g.c (@thm:smr-sas), $\triangle ABM \sim \triangle DEN$ với tỉ số $k$, nên $DN = k \cdot AM$.

Với các đường phân giác, gọi $P$ là giao điểm của tia phân giác góc $A$ với $BC$, và $Q$ là giao điểm của tia phân giác góc $D$ với $EF$. Khi đó $\angle BAP = \tfrac{1}{2} \angle A = \tfrac{1}{2} \angle D = \angle EDQ$ và $\angle B = \angle E$. Theo trường hợp g.g, $\triangle ABP \sim \triangle DEQ$, với tỉ số $DE / AB = k$, nên $DQ = k \cdot AP$.
:::

::: hint exr:smr-bisector-converse
Gọi $D'$ là giao điểm của tia phân giác góc $A$ với $BC$. Hãy dùng @thm:smr-angle-bisector và @lem:smr-one-point để chỉ ra $D' = D$.
:::

::: solution exr:smr-bisector-converse
Gọi $D'$ là giao điểm của tia phân giác góc $A$ với $BC$. Theo @thm:smr-angle-bisector, $BD' / D'C = AB / AC = BD / DC$. Gọi số này là $r$. Từ $BD' / D'C = r$ ta được $BD' / BC = BD' / (BD' + D'C) = r / (r + 1)$, và tương tự $BD / BC = r / (r + 1)$. Theo @lem:smr-one-point, trên đoạn thẳng $BC$ chỉ có một điểm có tỉ số này, nên $D' = D$, và $AD$ là đường phân giác.
:::

::: hint exr:smr-square-in-triangle
Gọi cạnh của hình vuông là $s$. Cạnh trên của hình vuông cắt ra một tam giác nhỏ ở $A$. Tam giác nhỏ này đồng dạng với $ABC$ theo tỉ số nào, và chiều cao của nó bằng bao nhiêu?
:::

::: solution exr:smr-square-in-triangle
Gọi hình vuông là $PQRS$ với $P$ và $Q$ nằm trên $BC$, $S$ nằm trên $AB$ và $R$ nằm trên $AC$, và gọi $s$ là cạnh của nó. Cạnh $SR$ đối diện với $PQ$ trong hình vuông, nên nó song song với $BC$. Theo @lem:smr-parallel-similar, $\triangle ASR \sim \triangle ABC$ với tỉ số $SR / BC = s / a$. Chiều cao kẻ từ $A$ của $ASR$ bằng chiều cao của $ABC$ trừ đi khoảng cách giữa hai đường song song $SR$ và $BC$, tức là $h - s$. Theo @prop:smr-lengths, $(h - s) / h = s / a$. Khi đó $ah - as = hs$, và $s = ah / (a + h)$. Với $a = h$, cạnh hình vuông là $s = a/2$.
:::

::: hint exr:smr-poles
Gọi $X$ là giao điểm của hai sợi dây, và $Y$ là điểm trên mặt đất ngay dưới $X$. Hãy dùng @cor:smr-intercept-third hai lần, mỗi lần trong một trong hai tam giác có một cạnh là sợi dây và một cạnh nằm trên mặt đất, rồi cộng hai đẳng thức.
:::

::: solution exr:smr-poles
Gọi cây cột thứ nhất là $AB$ với chân $B$, và cây cột thứ hai là $CD$ với chân $D$. Hai sợi dây $AD$ và $CB$ cắt nhau tại $X$, và $Y$ là chân đường vuông góc kẻ từ $X$ xuống mặt đất, với chiều cao $y = XY$. Các đoạn $AB$, $XY$ và $CD$ đều vuông góc với mặt đất, nên chúng song song với nhau (@thm:pll-alternate-parallel). Trong tam giác $DBA$, đường thẳng $XY$ song song với $AB$, nên $y / a = DY / DB$ theo @cor:smr-intercept-third. Trong tam giác $BDC$, đường thẳng $XY$ song song với $CD$, nên $y / b = BY / BD$. Cộng lại: $y / a + y / b = (DY + BY) / BD = 1$. Vậy $y = ab / (a + b)$. Với $a = 3$ m và $b = 6$ m, $y = 18 / 9 = 2$ m.
:::

::: hint exr:smr-external-bisector
Đặt tên tam giác sao cho $AB > AC$. Qua $C$ vẽ đường song song với $AD$; nó cắt $AB$ tại một điểm $E$. Hãy chỉ ra $AE = AC$, rồi áp dụng @thm:smr-intercept trong tam giác $BAD$. Nếu $AB = AC$, hãy so sánh đường phân giác ngoài với đường thẳng $BC$.
:::

::: hint exr:smr-golden
(a) Hãy tìm tất cả các góc: tam giác $BCD$ có các góc $36^\circ$, $72^\circ$ và $72^\circ$. (b) Viết $DC = 1 - x$ và dùng các tỉ số của @def:smr-similar. (c) Trong một ngũ giác đều, một cạnh và hai đường chéo đi ra từ đỉnh đối diện tạo thành một tam giác có các góc $36^\circ$, $72^\circ$ và $72^\circ$.
:::
