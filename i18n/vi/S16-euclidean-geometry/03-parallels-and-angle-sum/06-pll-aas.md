---
title: Trường hợp g.g.c, và một trường hợp không đúng
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/06-pll-aas.md
source_hash: "b84d9292"
translator: agent
reviewed_by: ""
---

Chương 2 đã cho ba trường hợp bằng nhau của tam giác: c.g.c (@def:cgr-axiom-sas), g.c.g (@thm:cgr-asa) và c.c.c (@thm:cgr-sss). Trong g.c.g, cạnh đã cho nằm giữa hai góc đã cho. Nếu nó không nằm giữa thì sao?

::: theorem thm:pll-aas (Trường hợp g.g.c)
Cho $ABC$ và $DEF$ là hai tam giác có $\angle A = \angle D$, $\angle B = \angle E$ và $BC = EF$. Khi đó $\triangle ABC \cong \triangle DEF$.
:::

::: proof
| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle A = \angle D$ và $\angle B = \angle E$ | giả thiết |
| 2. $\angle C = \angle F$ | 1 và @cor:pll-angle-facts (c) |
| 3. $BC = EF$ | giả thiết |
| 4. $\triangle ABC \cong \triangle DEF$ | $\angle B = \angle E$, $BC = EF$, $\angle C = \angle F$, và g.c.g, @thm:cgr-asa |
:::

Cạnh $BC$ nằm giữa các góc tại $B$ và $C$, nên khi đã biết các góc thứ ba thì g.c.g áp dụng được. Thứ tự các đỉnh vẫn quan trọng như mọi khi: cạnh bằng nhau $BC$ đối diện với góc $A$, và $EF$ đối diện với góc tương ứng $D$.

Chứng minh này dùng tổng các góc, và do đó dùng Tiên đề 6. g.g.c cũng đúng trong hình học trung lập, nhưng khi đó chứng minh phải tránh tổng các góc. @exr:pll-aas-neutral cho một chứng minh như vậy bằng bất đẳng thức góc ngoài.

::: example ex:pll-equal-altitudes
Trong tam giác cân $ABC$ có $AB = AC$, đường vuông góc kẻ từ $B$ đến đường thẳng $AC$ cắt nó tại $D$, và đường vuông góc kẻ từ $C$ đến đường thẳng $AB$ cắt nó tại $E$. Ta chứng minh rằng $BD = CE$, khi $D$ và $E$ nằm trên các cạnh. Hãy so sánh hai tam giác $BDC$ và $CEB$. Chúng có hai góc vuông $\angle BDC = \angle CEB$. Các góc $\angle DCB$ và $\angle EBC$ của chúng là hai góc ở đáy của tam giác cân, nên bằng nhau theo @thm:cgr-base-angles. Cạnh $BC$ là cạnh chung, và trong cả hai tam giác nó đối diện với góc vuông. Theo g.g.c với phép tương ứng $B \leftrightarrow C$, $D \leftrightarrow E$, $C \leftrightarrow B$, ta có $\triangle BDC \cong \triangle CEB$, nên $BD = CE$.
:::

::: example ex:pll-aas-bridge
Hai đường thẳng song song $\ell$ và $m$ bị cắt bởi hai đoạn thẳng $AC$ và $BD$, với $A$, $B$ nằm trên $\ell$ và $C$, $D$ nằm trên $m$. Hai đoạn thẳng cắt nhau tại $M$, và $AB = CD$. Ta chứng minh rằng $M$ là trung điểm của cả hai đoạn thẳng. Theo @thm:pll-parallel-alternate, $\angle BAM = \angle DCM$, hai góc so le trong của cát tuyến $AC$. Theo @thm:prf-vertical-angles, $\angle AMB = \angle CMD$. Các cạnh đã cho $AB$ và $CD$ đối diện với hai góc đối đỉnh này. Theo g.g.c, $\triangle AMB \cong \triangle CMD$, nên $AM = CM$ và $BM = DM$.
:::

Bây giờ là trường hợp không đúng. Hai cạnh và một góc không xen giữa chúng không xác định một tam giác.

::: pitfall pit:pll-ssa (c.c.g không phải là một trường hợp bằng nhau)
Cho hai tam giác có hai cạnh bằng nhau và một góc bằng nhau, trong đó góc không nằm giữa hai cạnh. Chúng không nhất thiết bằng nhau. Trong @fig:pll-ssa, hai tam giác $ABC$ và $ABC'$ có cạnh chung $AB$, góc chung tại $A$, và $BC = BC'$. Nhưng $AC \ne AC'$, nên chúng không bằng nhau. Đường tròn tâm $B$ cắt tia gốc $A$ tại hai điểm, và mỗi điểm cho một tam giác. Một chứng minh ghi “c.c.g” làm lý do là sai. Chương 4 chỉ ra rằng trường hợp này đúng khi góc đã cho là một góc vuông.
:::

::: figure fig:pll-ssa {fig=s16-pll-ssa width=0.57}
Hai tam giác $ABC$ và $ABC'$ có cùng cạnh $AB$, cùng góc tại $A$ và $BC = BC'$, nhưng chúng không bằng nhau.
:::

Cũng không có trường hợp g.g.g. Hai tam giác có cùng ba góc có thể có kích thước khác nhau, như một phép phóng to của S12 cho thấy. Các tam giác như vậy đồng dạng, và Chương 6 chứng minh các trường hợp đồng dạng của tam giác.

Đây là các trường hợp bằng nhau của tam giác cho đến lúc này.

| Trường hợp | Điều đã cho | Vị trí |
| --- | --- | --- |
| c.g.c | hai cạnh và góc xen giữa | Tiên đề 5 |
| g.c.g | hai góc và cạnh xen giữa | @thm:cgr-asa |
| c.c.c | ba cạnh | @thm:cgr-sss |
| g.g.c | hai góc và một cạnh không xen giữa | @thm:pll-aas |
| c.c.g | hai cạnh và một góc không xen giữa | không phải trường hợp bằng nhau |
| g.g.g | ba góc | không phải trường hợp bằng nhau |

::: check chk:pll-aas
1. Hai tam giác có $\angle A = \angle D = 40^\circ$, $\angle C = \angle F = 75^\circ$ và $AB = DE$. Chúng có bằng nhau không? Theo trường hợp nào?
2. Một tam giác có $AB = 7$, $BC = 5$ và $\angle A = 30^\circ$. Các dữ kiện này có xác định tam giác không? Hãy dùng @fig:pll-ssa.
3. Vì sao g.g.g không phải là một trường hợp bằng nhau của tam giác?
:::
