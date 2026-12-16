---
title: Lời giải
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/solutions.md
source_hash: "5cb1806c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pll-exterior
1. Theo @thm:pll-exterior-inequality, mỗi góc trong không kề nhỏ hơn $70^\circ$. Góc trong tại cùng đỉnh đó kề bù với góc ngoài, nên nó bằng $180^\circ - 70^\circ = 110^\circ$.
2. Không. Hai góc này có tổng bằng $185^\circ$, mà theo @cor:pll-two-angles hai góc bất kỳ của một tam giác có tổng nhỏ hơn $180^\circ$.
3. Tam giác $CEM$, với phép tương ứng $A \leftrightarrow C$, $B \leftrightarrow E$, $M \leftrightarrow M$.
:::

::: answer chk:pll-alternate
1. Có. Theo @cor:pll-corresponding-parallel, các góc đồng vị bằng nhau cho hai đường thẳng song song.
2. Góc so le trong với $\angle QPR$ tại $Q$ nằm ở phía của $t$ không chứa $R$. Để gọi tên nó như một góc, ta cần một điểm của $m$ ở phía đó, và $S$ là một điểm như vậy. Với $Q$ nằm giữa $R$ và $S$, tia $QS$ kéo dài cạnh $RQ$, nên $\angle SQP$ là một góc ngoài của tam giác $PQR$.
3. Theo cách dựng, điểm $Q$ nằm khác phía với $P$ đối với $\ell$. Theo @def:prf-axiom-plane, đoạn thẳng nối hai điểm nằm khác phía đối với một đường thẳng thì cắt đường thẳng đó.
:::

::: answer chk:pll-postulate
1. Qua một điểm không nằm trên một đường thẳng có nhiều nhất một đường thẳng song song với đường thẳng đã cho. @cor:pll-parallel-exists nói rằng có ít nhất một, và nó chỉ cần Tiên đề 1 đến 5. Vậy có đúng một.
2. Nếu góc $73^\circ$ nằm giữa $\ell$ và $m$ thì theo @thm:pll-parallel-alternate, góc trong cùng phía với nó tại $m$ bằng $180^\circ - 73^\circ = 107^\circ$.
3. Chúng cắt nhau, vì $85^\circ + 92^\circ = 177^\circ < 180^\circ$. Theo @thm:pll-euclid-fifth, chúng cắt nhau ở phía của cát tuyến có hai góc này.
:::

::: answer chk:pll-angle-sum
1. Góc thứ ba bằng $180^\circ - 38^\circ - 57^\circ = 85^\circ$. Các góc ngoài bằng $180^\circ$ trừ mỗi góc: $142^\circ$, $123^\circ$ và $95^\circ$.
2. $90^\circ - 24^\circ = 66^\circ$, theo @cor:pll-angle-facts (a).
3. Bước 2 và bước 3, là các bước dùng @thm:pll-parallel-alternate. Bước 1 dùng @cor:pll-parallel-exists, và bước 4 dùng tiên đề thước đo góc, nên chúng không cần Tiên đề 6.
4. Không. Lý do thứ nhất: hai góc ở đáy bằng nhau, nên cả hai sẽ bằng $90^\circ$, và @cor:pll-one-obtuse không cho phép hai góc như vậy. Lý do thứ hai: theo tổng các góc, góc thứ ba sẽ bằng $180^\circ - 90^\circ - 90^\circ = 0^\circ$, mà một góc của tam giác thì lớn hơn $0^\circ$. Lý do thứ nhất không cần Tiên đề 6.
:::

::: answer chk:pll-polygons
1. Tổng các góc bằng $6 \cdot 180^\circ = 1080^\circ$, và mỗi góc của một bát giác đều bằng $1080^\circ / 8 = 135^\circ$.
2. Mỗi góc ngoài của một đa giác đều có $n$ cạnh bằng $360^\circ / n$. Với $25^\circ$, ta cần $n = 360/25 = 14.4$, không phải là một số tự nhiên, nên không. Với $24^\circ$, $n = 15$, nên có.
3. Ta dùng nó để biết rằng mỗi đường chéo $A_1 A_k$ nằm trong góc của đa giác tại $A_1$ và trong góc tại $A_k$. Khi đó, theo phép cộng góc, các góc của các tam giác có tổng đúng bằng các góc của đa giác.
:::

::: answer chk:pll-aas
1. Có, theo g.g.c. Cạnh $AB$ đối diện với góc $C$, và $DE$ đối diện với góc tương ứng $F$. Phép tương ứng là $A \leftrightarrow D$, $B \leftrightarrow E$, $C \leftrightarrow F$.
2. Không. Khoảng cách từ $B$ đến đường thẳng $AC$ bằng $3.5$, bằng một nửa $AB$, vì góc tại $A$ bằng $30^\circ$. Bán kính 5 lớn hơn $3.5$ và nhỏ hơn $AB = 7$. Vậy đường tròn tâm $B$ bán kính 5 cắt tia gốc $A$ tại hai điểm, như trong @fig:pll-ssa. Có hai tam giác, với $AC \approx 9.6$ và $AC \approx 2.5$.
3. Một phép phóng to giữ nguyên mọi góc và thay đổi các độ dài. Chẳng hạn, các tam giác đều có cạnh 1 và cạnh 2 có cùng ba góc, mỗi góc $60^\circ$, nhưng chúng không bằng nhau.
:::

## Bài tập

::: solution exr:pll-eight-angles
Tại giao điểm có góc $72^\circ$, góc đối đỉnh với nó bằng $72^\circ$ (@thm:prf-vertical-angles), và hai góc còn lại bằng $180^\circ - 72^\circ = 108^\circ$ (hai góc kề bù, @eq:pll-linear-pair). Hai đường thẳng song song, nên theo @thm:pll-parallel-alternate, mỗi góc tại giao điểm kia bằng góc đồng vị với nó tại giao điểm thứ nhất. Vậy bảy góc gồm ba góc $72^\circ$ và bốn góc $108^\circ$.
:::

::: solution exr:pll-exterior-numbers
Theo @cor:pll-exterior-angle, góc trong không kề còn lại bằng $125^\circ - 50^\circ = 75^\circ$. Góc tại đỉnh của góc ngoài bằng $180^\circ - 125^\circ = 55^\circ$. Kiểm tra: $50^\circ + 75^\circ + 55^\circ = 180^\circ$.
:::

::: solution exr:pll-ratio-angles
Gọi các góc là $x$, $2x$ và $3x$. Khi đó $6x = 180^\circ$, nên $x = 30^\circ$, và các góc là $30^\circ$, $60^\circ$ và $90^\circ$. Đó là một tam giác vuông.
:::

::: solution exr:pll-polygon-numbers
(a) $(10 - 2) \cdot 180^\circ = 1440^\circ$.

(b) $1440^\circ / 10 = 144^\circ$.

(c) Theo @cor:pll-exterior-sum, các góc ngoài có tổng bằng $360^\circ$, nên đa giác có $360 / 24 = 15$ cạnh.
:::

::: solution exr:pll-which-parallel
(a) Có, vì $100^\circ + 80^\circ = 180^\circ$, theo @cor:pll-corresponding-parallel.

(b) Không, chúng không song song. Nếu chúng song song thì theo @thm:pll-parallel-alternate các góc so le trong sẽ bằng nhau.

(c) Có, các góc đồng vị bằng nhau cho hai đường thẳng song song, theo @cor:pll-corresponding-parallel.
:::

::: solution exr:pll-isosceles-apex
Theo @thm:cgr-base-angles, cả hai góc ở đáy đều bằng $34^\circ$. Góc xen giữa hai cạnh bằng nhau bằng $180^\circ - 2 \cdot 34^\circ = 112^\circ$. Góc ngoài tại đỉnh đó bằng $180^\circ - 112^\circ = 68^\circ$, cũng bằng $34^\circ + 34^\circ$, đúng như @cor:pll-exterior-angle nói.
:::

::: solution exr:pll-zigzag
Cho $k$ là đường thẳng đi qua $X$ song song với đường thẳng đi qua $U$ (@cor:pll-parallel-exists). Theo @cor:pll-transitive, $k$ cũng song song với đường thẳng đi qua $V$. Cho $Y$ là một điểm của $k$ ở phía của $U$ và $V$, như trong hình. Đường thẳng $k$ nằm giữa hai đường thẳng song song, nên $U$ và $V$ nằm khác phía đối với $k$, và tia $XY$ nằm trong góc $\angle UXV$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle UXY = a$ | hai góc so le trong của cát tuyến $UX$ với hai đường thẳng song song, @thm:pll-parallel-alternate |
| 2. $\angle YXV = b$ | hai góc so le trong của cát tuyến $VX$, @thm:pll-parallel-alternate |
| 3. $x = \angle UXY + \angle YXV$ | $Y$ nằm trong $\angle UXV$; phép cộng góc |
| 4. $x = a + b$ | 1, 2 và 3 |
:::

::: solution exr:pll-co-interior-columns
Cho cát tuyến $t$ cắt hai đường thẳng song song $\ell$ tại $P$ và $m$ tại $Q$. Cho $\alpha$ là một góc tại $P$ nằm giữa hai đường thẳng, và $\beta$ là góc trong cùng phía với nó tại $Q$. Cho $\gamma$ là góc còn lại tại $Q$ nằm giữa hai đường thẳng.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\ell$ và $m$ song song | giả thiết |
| 2. $\gamma = \alpha$ | $\alpha$ và $\gamma$ là hai góc so le trong; 1 và @thm:pll-parallel-alternate |
| 3. $\beta + \gamma = 180^\circ$ | $\beta$ và $\gamma$ kề bù, @eq:pll-linear-pair |
| 4. $\alpha + \beta = 180^\circ$ | 2 và 3 |
:::

::: solution exr:pll-isosceles-parallel
Cho $F$ là một điểm trên tia đối của tia $AB$, sao cho $\angle CAF$ là góc ngoài tại $A$. Cho $E$ là điểm của $\ell$ nằm khác phía với $B$ đối với đường thẳng $AC$. Khi đó tia $AE$ nằm trong $\angle CAF$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle EAC = \angle ACB$ | hai góc so le trong của cát tuyến $AC$, @thm:pll-parallel-alternate |
| 2. $\angle FAE = \angle ABC$ | hai góc đồng vị của cát tuyến $BF$, @thm:pll-parallel-alternate |
| 3. $\angle ABC = \angle ACB$ | $AB = AC$ và @thm:cgr-base-angles |
| 4. $\angle FAE = \angle EAC$ | 1, 2 và 3 |

Vậy $\ell$ là tia phân giác của góc ngoài tại $A$.
:::

::: solution exr:pll-median-right
| Khẳng định | Lý do |
| --- | --- |
| 1. $MA = MB = MC$ | giả thiết, và $M$ là trung điểm của $BC$ |
| 2. $\angle MAB = \angle B$ | 1, tam giác $MAB$ và @thm:cgr-base-angles |
| 3. $\angle MAC = \angle C$ | 1, tam giác $MAC$ và @thm:cgr-base-angles |
| 4. $\angle BAC = \angle MAB + \angle MAC$ | $M$ nằm giữa $B$ và $C$, nên nó nằm trong $\angle BAC$; phép cộng góc |
| 5. $\angle BAC = \angle B + \angle C$ | 2, 3 và 4 |
| 6. $\angle B + \angle C + \angle BAC = 180^\circ$ | @thm:pll-angle-sum |
| 7. $2\angle BAC = 180^\circ$, nên $\angle BAC = 90^\circ$ | 5 và 6 |
:::

::: solution exr:pll-quadrilateral-sum
| Khẳng định | Lý do |
| --- | --- |
| 1. $C$ nằm trong $\angle DAB$, và $A$ nằm trong $\angle BCD$ | $ABCD$ là tứ giác lồi; sự kiện sau @def:pll-convex |
| 2. $\angle DAB = \angle DAC + \angle CAB$ | 1 và phép cộng góc |
| 3. $\angle BCD = \angle BCA + \angle ACD$ | 1 và phép cộng góc |
| 4. $\angle CAB + \angle B + \angle BCA = 180^\circ$ | tam giác $ABC$, @thm:pll-angle-sum |
| 5. $\angle DAC + \angle ACD + \angle D = 180^\circ$ | tam giác $ACD$, @thm:pll-angle-sum |
| 6. $\angle DAB + \angle B + \angle BCD + \angle D = 360^\circ$ | cộng 4 và 5, rồi dùng 2 và 3 |

Tính lồi được dùng ở bước 1. Không có nó, đường chéo $AC$ có thể nằm ngoài tứ giác, như @exr:pll-dart cho thấy.
:::

::: solution exr:pll-find-error
Chứng minh dùng @thm:pll-polygon-sum, mà chứng minh của định lý đó lại dùng @thm:pll-angle-sum. Vậy “chứng minh” này giả sử điều nó phải chứng minh. Nó là lập luận vòng quanh, như trong @pit:pll-circular. Còn một lỗ hổng nhỏ hơn: nó không chỉ ra rằng $ABDC$ là tứ giác lồi, điều mà @thm:pll-polygon-sum cần.
:::

::: solution exr:pll-aas-use
Hãy so sánh hai tam giác $ABD$ và $ACD$. Chúng có $\angle ABD = \angle ACD$ (giả thiết), $\angle ADB = \angle ADC = 90^\circ$, và cạnh chung $AD$. Trong cả hai tam giác, cạnh $AD$ đối diện với góc tại $B$ hoặc $C$. Theo g.g.c, @thm:pll-aas, với phép tương ứng $B \leftrightarrow C$, $D \leftrightarrow D$, $A \leftrightarrow A$, hai tam giác bằng nhau, nên $BD = CD$. Không dùng trực tiếp được g.c.g, vì cạnh đã biết $AD$ không nằm giữa hai góc đã biết.
:::

::: solution exr:pll-ssa-numbers
Đường tròn tâm $B$ bán kính 4 cm cắt cạnh thứ hai của góc tại $A$ tại hai điểm. Hai tam giác có $AC \approx 6.2$ cm và $AC \approx 1.4$ cm. Khi $BC = 6$ cm, điểm $A$ nằm trong đường tròn tâm $B$ bán kính 6 cm, vì $AB = 5 < 6$. Giả sử hai điểm $C$ và $C'$ của tia gốc $A$ có $BC = BC' = 6$, với $C$ nằm giữa $A$ và $C'$. Tam giác $BCC'$ cân, nên theo @cor:pll-one-obtuse, $\angle BCC'$ là góc nhọn. Khi đó $\angle BCA$, góc kề bù với nó, là góc tù. Chương 4 chứng minh rằng trong một tam giác, cạnh đối diện với góc lớn hơn là cạnh dài hơn, nên trong tam giác $ABC$ ta có $AB > BC$, tức là $5 > 6$. Điều này sai, nên chỉ có một tam giác.
:::

::: solution exr:pll-star
Gọi tên các giao điểm mà ta cần. Cho $P$ là giao điểm của $AC$ và $BE$, và $Q$ là giao điểm của $AD$ và $BE$. Khi đó $P$ nằm giữa $A$ và $C$, $Q$ nằm giữa $A$ và $D$, và $P$, $Q$ đều nằm giữa $B$ và $E$, với $P$ gần $B$ hơn.

Trong tam giác $PCE$, góc tại $C$ là góc ở đầu nhọn $\angle ACE$, và góc tại $E$ là góc ở đầu nhọn $\angle CEB$. Góc $\angle APE$ là một góc ngoài của tam giác này tại $P$, nên theo @cor:pll-exterior-angle, $\angle APQ = \angle APE = \angle C + \angle E$. Tương tự, trong tam giác $QDB$, các góc tại $D$ và $B$ là các góc ở đầu nhọn tại đó, và $\angle AQP = \angle AQB = \angle D + \angle B$. Bây giờ tam giác $APQ$ có tổng các góc bằng $180^\circ$:
$$ \angle A + (\angle C + \angle E) + (\angle D + \angle B) = 180^\circ. $$
:::

::: hint exr:pll-bisectors-angle
Trong tam giác $BIC$, các góc tại $B$ và $C$ bằng $\tfrac12 \angle B$ và $\tfrac12 \angle C$. Hãy dùng tổng các góc hai lần, một lần cho $BIC$ và một lần cho $ABC$.
:::

::: hint exr:pll-exterior-bisectors
Các góc ngoài tại $B$ và $C$ bằng $180^\circ - \angle B$ và $180^\circ - \angle C$. Trong tam giác $BJC$, các góc tại $B$ và $C$ bằng một nửa các góc này. Khi đó $\angle BJC = 180^\circ - \tfrac12 (360^\circ - \angle B - \angle C) = \tfrac12(\angle B + \angle C)$.
:::

::: hint exr:pll-proclus
Với phần thứ nhất, giả sử một đường thẳng $n$ cắt $\ell$ tại $P$ và không cắt $m$. Khi đó $\ell$ và $n$ là hai đường thẳng đi qua $P$ cùng song song với $m$. Với phần thứ hai, giả sử $\ell$ và $\ell'$ là hai đường thẳng đi qua $P$ cùng song song với $m$. Khi đó $\ell'$ cắt $\ell$ và không trùng với $\ell$, nên S nói rằng $\ell'$ cắt $m$.
:::

::: hint exr:pll-dart
Kéo dài $BD$ qua $D$ đến một điểm $E$. Theo @cor:pll-exterior-angle trong các tam giác $ABD$ và $CBD$, $\angle ADE = \angle DAB + \angle ABD$ và $\angle EDC = \angle DCB + \angle DBC$. Hãy cộng lại, và chỉ ra rằng $\angle ADC = \angle DAB + \angle ABC + \angle BCD$. Sau đó cộng thêm góc phản $360^\circ - \angle ADC$.
:::

::: hint exr:pll-aas-neutral
Cho $G$ là điểm của tia $BA$ với $BG = ED$. Chỉ ra rằng $\triangle GBC \cong \triangle DEF$ theo c.g.c, nên $\angle BGC = \angle D = \angle A$. Nếu $G$ nằm giữa $B$ và $A$ thì $\angle BGC$ là một góc ngoài của tam giác $AGC$, và $\angle A$ là một góc trong không kề của nó. Nếu $A$ nằm giữa $B$ và $G$ thì đổi vai trò cho nhau. Mỗi trường hợp đều trái với @thm:pll-exterior-inequality.
:::

::: hint exr:pll-saccheri
(a) Chỉ ra rằng $\triangle DAB \cong \triangle CBA$ theo c.g.c, nên $BD = AC$. Sau đó chỉ ra rằng $\triangle ADC \cong \triangle BCD$ theo c.c.c. (b) Hai đường thẳng $AD$ và $BC$ cùng vuông góc với $AB$, nên theo @cor:pll-corresponding-parallel chúng song song. Với cát tuyến $DC$, các góc tại $D$ và $C$ là hai góc trong cùng phía, nên theo @thm:pll-parallel-alternate chúng có tổng bằng $180^\circ$. Theo (a), chúng bằng nhau.
:::

::: hint exr:pll-legendre
Cho $M$ là trung điểm của $BC$, và $E$ là điểm trên tia $AM$, ngoài đoạn $AM$ về phía $M$, với $ME = AM$. Khi đó $\triangle AMB \cong \triangle EMC$ theo c.g.c. Hãy chỉ ra rằng tam giác $AEC$ có cùng tổng các góc với $ABC$, và các góc của nó tại $A$ và $E$ có tổng bằng $\angle A$, nên một trong hai góc đó nhiều nhất là $\tfrac12 \angle A$. Lặp lại $n$ lần để được một góc nhiều nhất là $\angle A / 2^n$. Nếu tổng các góc bằng $180^\circ + \varepsilon$, hãy chọn $n$ với $\angle A / 2^n < \varepsilon$. Khi đó hai góc còn lại sẽ có tổng lớn hơn $180^\circ$, trái với @cor:pll-two-angles.
:::
