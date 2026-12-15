---
title: Trường hợp g.c.g
source: content/S16-euclidean-geometry/02-congruent-triangles/04-cgr-asa.md
source_hash: "3b8ff274"
translator: agent
reviewed_by: ""
---

Hai góc của một tam giác có chung một cạnh. Trong tam giác $ABC$, góc tại $A$ và góc tại $B$ đều có cạnh $AB$ là một cạnh của góc. Ta gọi $AB$ là **cạnh xen giữa** hai góc $\angle A$ và $\angle B$.

Giả sử bạn biết một cạnh của một tam giác và hai góc ở hai đầu của nó. Vẽ cạnh đó, rồi vẽ hai góc ở hai đầu của nó, về cùng một phía của cạnh. Hai cạnh còn lại của hai góc cắt nhau tại một điểm, là đỉnh thứ ba. Như vậy, một lần nữa, có vẻ các dữ kiện xác định tam giác. Lần này ta có thể chứng minh điều đó từ c.g.c.

::: theorem thm:cgr-asa (g.c.g)
Cho $ABC$ và $DEF$ là hai tam giác có
$$ \angle A = \angle D, \qquad AB = DE, \qquad \angle B = \angle E. $$
Khi đó $\triangle ABC \cong \triangle DEF$.
:::

Ý tưởng chứng minh ở trong @fig:cgr-asa. Ta không biết $AC = DF$, nên ta dựng một điểm $C'$ có tính chất này, rồi chỉ ra rằng $C'$ chính là điểm $F$.

::: figure fig:cgr-asa {fig=s16-cgr-asa width=0.87}
Chứng minh trường hợp g.c.g. (a) Dữ kiện: cạnh $AB$ và hai góc ở hai đầu của nó. (b) Điểm $C'$ trên tia $DF$ với $DC' = AC$. Chứng minh chỉ ra rằng $C'$ không thể nằm cách xa $F$ như trong hình vẽ: $C' = F$.
:::

::: proof
Hãy xem @fig:cgr-asa.

| Khẳng định | Lý do |
| --- | --- |
| 1. Có một điểm $C'$ trên tia $DF$ với $DC' = AC$ | tiên đề thước thẳng, @def:prf-axiom-ruler |
| 2. $\angle EDC' = \angle EDF = \angle BAC$ | $C'$ nằm trên tia $DF$; giả thiết |
| 3. $DE = AB$ | giả thiết |
| 4. $\triangle ABC \cong \triangle DEC'$ | c.g.c, @def:cgr-axiom-sas, với 1, 2 và 3 |
| 5. $\angle DEC' = \angle ABC = \angle DEF$ | các yếu tố tương ứng của 4; giả thiết |
| 6. $C'$ và $F$ nằm cùng phía đối với đường thẳng $DE$ | chúng nằm trên một tia gốc $D$, @lem:prf-ray-one-side |
| 7. Hai tia $EC'$ và $EF$ trùng nhau | 5 và 6: trên một phía của đường thẳng $DE$, chỉ có một tia gốc $E$ tạo với $ED$ góc này, @def:prf-axiom-protractor |
| 8. $C' = F$ | $C'$ và $F$ nằm trên đường thẳng $DF$ và trên đường thẳng $EF$, mà hai đường này chỉ cắt nhau tại một điểm, @thm:prf-lines-meet-once |
| 9. $\triangle ABC \cong \triangle DEF$ | 4 và 8 |
:::

Ở hàng 8, $DF$ và $EF$ là hai đường thẳng khác nhau, vì $D$, $E$ và $F$ là ba đỉnh của một tam giác.

Như vậy c.g.c, cùng với các tiên đề của Chương 1, chứng minh được g.c.g. Từ nay ta dùng g.c.g thoải mái như c.g.c.

::: example ex:cgr-river
Một người lính đứng tại điểm $S$ trên bờ một con sông, và muốn biết bề rộng $ST$ đến một điểm $T$ ở bờ bên kia. Anh không có dụng cụ nào. Anh đứng thẳng, mắt ở điểm $E$ phía trên $S$, và nghiêng chiếc mũ cho đến khi mép lưỡi trai nằm trên đường ngắm tới $T$. Rồi anh quay người lại, giữ đầu nghiêng như cũ, và ghi nhận điểm $U$ trên bờ bên mình nằm trên đường ngắm sát mép lưỡi trai. Anh đếm bước khoảng cách $SU$. Đó là bề rộng của con sông.

Vì sao cách này đúng? Mặt đất bằng phẳng và người lính đứng thẳng, nên $\angle EST = \angle ESU = 90^\circ$. Độ nghiêng của anh không đổi, nên $\angle SET = \angle SEU$. Cạnh $ES$ là cạnh chung, và nó là cạnh xen giữa hai góc tại $E$ và tại $S$. Theo g.c.g, $\triangle EST \cong \triangle ESU$, với $E \to E$, $S \to S$ và $T \to U$. Vậy $ST = SU$.
:::

Có một trường hợp thứ tư, g.g.c, với hai góc và một cạnh không nằm giữa chúng. Nó cũng đúng, nhưng chứng minh của nó cần tổng các góc của một tam giác, và Chương 3 chứng minh nó. Hiện giờ, một cạnh không xen giữa thì chưa đủ với chúng ta.

::: check chk:cgr-asa
1. Trong tam giác $KLM$, hãy gọi tên cạnh xen giữa hai góc $\angle K$ và $\angle M$.
2. Trong hai tam giác $ABC$ và $PQR$, ta biết $\angle B = \angle Q$, $BC = QR$ và $\angle C = \angle R$. Viết hai tam giác bằng nhau mà g.c.g cho.
3. Trong chứng minh của g.c.g, vì sao ta cần $C'$ nằm trên tia $DF$, mà không phải ở bất kỳ đâu trên đường thẳng $DF$?
:::
