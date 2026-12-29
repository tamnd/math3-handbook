---
title: "Một bài toán Olympic"
source: content/G24-olympiad-geometry/02-angle-chasing/06-cyq-olympiad.md
source_hash: "3accd459"
translator: agent
reviewed_by: ""
---

Bài toán cuối của chương cần hai thói quen đầu của @sec:cyq-method.

## Bài 4 năm 2022

::: example ex:cyq-imo2022 (IMO 2022, Bài 4)
Cho $ABCDE$ là một hình ngũ giác lồi với $\lvert BC \rvert = \lvert DE \rvert$. Một điểm $T$ nằm bên trong ngũ giác thỏa mãn $\lvert TB \rvert = \lvert TD \rvert$, $\lvert TC \rvert = \lvert TE \rvert$ và $\angle ABT = \angle TEA$. Đường thẳng $AB$ cắt các đường thẳng $CD$ và $CT$ tại $P$ và $Q$, và các điểm $P$, $B$, $A$, $Q$ nằm trên đường thẳng đó theo thứ tự này. Đường thẳng $AE$ cắt các đường thẳng $CD$ và $DT$ tại $R$ và $S$, và các điểm $R$, $E$, $A$, $S$ nằm trên đường thẳng đó theo thứ tự này. Chứng minh rằng $P$, $S$, $Q$, $R$ cùng nằm trên một đường tròn.
:::

@fig:cyq-imo2022 cho thấy một ngũ giác như thế với các điểm theo đúng thứ tự đã cho.

::: figure fig:cyq-imo2022 {fig=g24-cyq-imo2022 width=0.6}
Hình vẽ của @ex:cyq-imo2022. Đường tròn đi qua $P$, $S$, $Q$, $R$ là điều phải chứng minh. Đường tròn nét đứt đi qua $C$, $D$, $Q$, $S$ là cầu nối.
:::

Đây là bài thứ tư của kỳ thi Olympic tổ chức tại Oslo [@imo2022, Problem 4]. Ba cặp độ dài bằng nhau làm cho hai tam giác $TBC$ và $TDE$ bằng nhau, nên các góc tại $T$ bằng nhau. Điều phải chứng minh cần $\measuredangle QPR \equiv \measuredangle QSR$. Góc tại $P$ là góc giữa hai đường thẳng $AB$ và $CD$, nhưng đường thẳng $CD$ không đi gần $S$. Trong @fig:cyq-imo2022, các điểm $C$, $D$, $Q$, $S$ có vẻ cùng nằm trên một đường tròn. Đường tròn này liên hệ các góc tại $Q$ và $S$ với các góc có một cạnh nằm trên đường thẳng $CD$, nên ta chứng minh nó trước.

::: proof
*Vị trí của $T$.* Ngũ giác lồi, nên nó nằm về một phía của đường thẳng $AB$, còn $C$ và $T$ nằm hẳn về phía đó và không nằm trên đường thẳng này. Vậy đoạn thẳng $CT$ không cắt đường thẳng $AB$, và $Q$ không nằm trên đoạn thẳng đó. Điểm $Q$ nằm trên tia $BA$, nên nó nằm cùng phía với $A$ và $T$ đối với $BC$, và $C$ không nằm giữa $T$ và $Q$. Do đó $T$ nằm giữa $C$ và $Q$. Theo cùng cách đó, $T$ nằm giữa $D$ và $S$. Điểm $T$ không nằm trên đường thẳng chứa cạnh nào của ngũ giác, nên các tam giác dưới đây không suy biến.

*Hai tam giác đồng dạng.* Theo @thm:cgr-sss, hai tam giác $TBC$ và $TDE$ bằng nhau, nên $\angle BTC = \angle DTE$. Vì $T$ nằm giữa $C$ và $Q$, ta được $\angle BTQ = 180^\circ - \angle BTC$, và cũng có $\angle ETS = 180^\circ - \angle DTE$. Vậy $\angle BTQ = \angle ETS$. Điểm $Q$ nằm trên tia $BA$ và $S$ nằm trên tia $EA$, nên $\angle TBQ = \angle ABT = \angle TEA = \angle TES$. Theo @thm:smr-aa, hai tam giác $TBQ$ và $TES$ đồng dạng. Do đó $\angle BQT = \angle EST$, và
$$ \frac{\lvert TQ \rvert}{\lvert TS \rvert} = \frac{\lvert TB \rvert}{\lvert TE \rvert} = \frac{\lvert TD \rvert}{\lvert TC \rvert} . $$

*Đường tròn cầu nối.* Đẳng thức cuối cho $\lvert TQ \rvert / \lvert TD \rvert = \lvert TS \rvert / \lvert TC \rvert$. Các góc $\angle QTS$ và $\angle DTC$ là hai góc đối đỉnh, nên chúng bằng nhau. Theo @thm:smr-sas, hai tam giác $TQS$ và $TDC$ đồng dạng, và $\angle TQS = \angle TDC$.

*Các chiều.* Ta dùng @lem:dan-orientation. Các điểm $C$ và $Q$ nằm khác phía đối với đường thẳng $TB$, nên $T$, $B$, $Q$ và $T$, $B$, $C$ chạy ngược chiều nhau. Theo cùng cách đó, $T$, $E$, $S$ và $T$, $E$, $D$ chạy ngược chiều nhau. Đối với mỗi đường thẳng chứa một cạnh, điểm $T$ và các đỉnh còn lại nằm về cùng một phía. Vậy $B$, $C$, $T$ chạy cùng chiều với $B$, $C$, $D$, bộ này chạy cùng chiều với $C$, $D$, $E$, và bộ này chạy cùng chiều với $D$, $E$, $T$. Do đó $T$, $B$, $C$ chạy cùng chiều với $T$, $D$, $E$, và ngược chiều với $T$, $E$, $D$. Gộp lại, $T$, $B$, $Q$ và $T$, $E$, $S$ chạy ngược chiều nhau. Ngoài ra, $T$, $Q$, $S$ chạy ngược chiều với $T$, $C$, $S$, và bộ này chạy ngược chiều với $T$, $C$, $D$. Vậy $T$, $Q$, $S$ chạy cùng chiều với $T$, $C$, $D$, và ngược chiều với $T$, $D$, $C$.

*Chuỗi biến đổi góc.* Theo @lem:cyq-sense, các góc thông thường bằng nhau cho
$$ \begin{aligned} \measuredangle(AB, CT) &= \measuredangle BQT \equiv -\measuredangle EST = \measuredangle(DT, AE) , \\ \measuredangle(CT, QS) &= \measuredangle TQS \equiv -\measuredangle TDC = \measuredangle(CD, DT) . \end{aligned} $$
(Theo @thm:dan-concyclic, đẳng thức thứ hai nói rằng $C$, $D$, $Q$, $S$ cùng nằm trên một đường tròn.) Điểm $Q$ nằm trên đường thẳng $AB$ và $R$ nằm trên đường thẳng $CD$. Quy tắc cộng góc tách góc tại $P$ thành bốn số hạng, và ta thay hai số hạng đầu bằng vế phải của hai đẳng thức trên. Khi đó hai số hạng $\measuredangle(CD, DT)$ và $\measuredangle(DT, CD)$ triệt tiêu nhau, và quy tắc cộng góc ghép hai số hạng còn lại:
$$ \begin{aligned} \measuredangle QPR = \measuredangle(AB, CD) &\equiv \measuredangle(AB, CT) + \measuredangle(CT, QS) + \measuredangle(QS, DT) + \measuredangle(DT, CD) \\ &\equiv \measuredangle(DT, AE) + \measuredangle(CD, DT) + \measuredangle(QS, DT) + \measuredangle(DT, CD) \\ &\equiv \measuredangle(QS, AE) = \measuredangle QSR . \end{aligned} $$
Các điểm $P$ và $S$ không nằm trên đường thẳng $QR$. Thật vậy, nếu đường thẳng này chứa $P$ thì nó là đường thẳng $AB$, và $R = A$, điều mà thứ tự đã cho của các điểm loại trừ. Nếu nó chứa $S$ thì nó là đường thẳng $AE$, và $Q = A$, điều mà thứ tự đã cho của các điểm loại trừ. Theo @thm:dan-concyclic, $P$, $S$, $Q$, $R$ cùng nằm trên một đường tròn.
:::

::: check chk:cyq-olympiad
1. Chứng minh đã dùng điều kiện ngũ giác lồi ở chỗ nào?
2. Chứng minh rằng $\lvert TQ \rvert \cdot \lvert TC \rvert = \lvert TS \rvert \cdot \lvert TD \rvert$.
3. Tìm tâm của phép quay biến $B$ thành $D$ và biến $C$ thành $E$.
:::
