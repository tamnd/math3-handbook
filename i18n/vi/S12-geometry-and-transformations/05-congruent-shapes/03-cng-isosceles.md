---
title: Tam giác cân và đường trung trực
source: content/S12-geometry-and-transformations/05-congruent-shapes/03-cng-isosceles.md
source_hash: "79793bd5"
translator: agent
reviewed_by: ""
---

Một [[isosceles-triangle|tam giác cân]] có hai cạnh bằng nhau. Gấp nó theo trục đối xứng, thì hai góc ở đáy rơi lên nhau. Trường hợp c.g.c biến phép gấp này thành một chứng minh.

## Hai góc ở đáy

::: theorem thm:cng-base-angles (Hai góc ở đáy của một tam giác cân)
Trong một tam giác $ABC$ với $AB = AC$, các góc tại $B$ và tại $C$ bằng nhau.
:::

Chứng minh so sánh tam giác với chính nó, được đọc theo một thứ tự khác. @fig:cng-isosceles cho thấy cùng một tam giác hai lần: một lần là $ABC$ và một lần là $ACB$.

::: figure fig:cng-isosceles {fig=s12-cng-isosceles width=0.55}
(a) Tam giác $ABC$ với $AB = AC$. (b) Cùng tam giác đó, đọc là $ACB$. Hai cách đọc có hai cạnh và góc xen giữa bằng nhau.
:::

::: proof
So sánh tam giác $ABC$ với tam giác $ACB$. Đây là cùng ba điểm, nhưng $B$ và $C$ đổi chỗ cho nhau. Ta có
$$
AB = AC, \qquad AC = AB, \qquad \angle BAC = \angle CAB.
$$
Vậy hai cách đọc có hai cạnh và góc xen giữa bằng nhau. Theo @thm:cng-sas, $ABC \cong ACB$. Theo @prop:cng-parts, các góc tương ứng bằng nhau. Góc tại $B$ trong cách đọc thứ nhất tương ứng với góc tại $C$ trong cách đọc thứ hai. Vậy $\angle B = \angle C$.
:::

Chứng minh này ngắn, nhưng lần đầu nó có thể làm người đọc ngạc nhiên. Không có tam giác thứ hai nào được vẽ. Phép biến đổi trong chứng minh là phép lật qua trục đối xứng, biến $B$ thành $C$ và $C$ thành $B$.

Mệnh đề đảo cũng đúng. Ở đây trường hợp g.c.g làm việc đó.

::: theorem thm:cng-base-angles-converse (Hai góc ở đáy bằng nhau cho hai cạnh bằng nhau)
Trong một tam giác $ABC$ với $\angle B = \angle C$, các cạnh $AB$ và $AC$ bằng nhau.
:::

::: proof
Lại so sánh $ABC$ với $ACB$. Ta có
$$
\angle B = \angle C, \qquad BC = CB, \qquad \angle C = \angle B.
$$
Vậy hai cách đọc có một cạnh và hai góc ở hai đầu của nó bằng nhau. Theo @thm:cng-asa, $ABC \cong ACB$. Cạnh $AB$ của cách đọc thứ nhất tương ứng với cạnh $AC$ của cách đọc thứ hai, nên $AB = AC$.
:::

Một tam giác có ba cạnh bằng nhau là tam giác cân theo ba cách. Vì vậy theo @thm:cng-base-angles, ba góc của nó bằng nhau. Theo @thm:cng-base-angles-converse, một tam giác có ba góc bằng nhau thì có ba cạnh bằng nhau.

::: pitfall pit:cng-base-angles (Góc nào là góc ở đáy?)
Các góc ở đáy nằm ở hai đầu của cạnh thứ ba, tức là cạnh đáy. Chúng không nằm ở đỉnh nơi hai cạnh bằng nhau gặp nhau. Trong một tam giác $PQR$ với $PQ = QR$, hai cạnh bằng nhau gặp nhau tại $Q$, nên cạnh đáy là $PR$ và các góc bằng nhau nằm tại $P$ và $R$. Hãy tìm đỉnh nơi hai cạnh bằng nhau gặp nhau, rồi lấy hai đỉnh còn lại.
:::

## Đường trung trực

Trong Chương 3, ta đã dùng @prop:ruc-equidistant mà không chứng minh. Nó nói rằng một điểm $P$ nằm trên đường trung trực của $AB$ khi và chỉ khi $PA = PB$. Bây giờ ta chứng minh cả hai chiều. @fig:cng-equidistant cho thấy các tam giác của chứng minh.

::: figure fig:cng-equidistant {fig=s12-cng-equidistant width=0.5}
Điểm $P$ nằm trên đường trung trực của $AB$, và $M$ là trung điểm của $AB$. Các tam giác $PMA$ và $PMB$ bằng nhau, nên $PA = PB$.
:::

::: theorem thm:cng-equidistant (Các điểm cách đều)
Cho $AB$ là một đoạn thẳng có trung điểm $M$.

1. Nếu $P$ nằm trên đường trung trực của $AB$, thì $PA = PB$.
2. Nếu $PA = PB$, thì $P$ nằm trên đường trung trực của $AB$.
:::

::: proof
Phần 1. Nếu $P = M$, thì $PA = MA = MB = PB$. Nếu $P \ne M$, hãy so sánh các tam giác $PMA$ và $PMB$. Chúng có chung cạnh $PM$, và $MA = MB$. Các góc tại $M$ đều là góc vuông, vì đường thẳng $PM$ vuông góc với $AB$. Theo @thm:cng-sas, $PMA \cong PMB$, nên $PA = PB$.

Phần 2. Cho $PA = PB$. Nếu $P = M$, thì $P$ nằm trên đường trung trực. Điểm $P$ không thể nằm trên đường thẳng $AB$ ở một chỗ khác. Một điểm của đường thẳng nằm ngoài đoạn thẳng thì gần một đầu hơn đầu kia, và một điểm của đoạn thẳng khác $M$ cũng vậy.

Vậy cho $P$ nằm ngoài đường thẳng $AB$. Tam giác $PAB$ cân với $PA = PB$, nên $\angle A = \angle B$ theo @thm:cng-base-angles. Khi đó các tam giác $PMA$ và $PMB$ có $PA = PB$, $\angle A = \angle B$ và $MA = MB$. Theo @thm:cng-sas, $PMA \cong PMB$. Vậy các góc $PMA$ và $PMB$ bằng nhau. Chúng cũng là hai góc kề nhau trên đường thẳng $AB$, nên cộng lại bằng $180^\circ$. Vậy mỗi góc bằng $90^\circ$, và đường thẳng $PM$ vuông góc với $AB$ tại $M$. Theo @prop:apl-one-perpendicular, chỉ có một đường thẳng như vậy, là đường trung trực. Vậy $P$ nằm trên nó.
:::

Với @thm:cng-equidistant, phép dựng đường trung trực trong Chương 3 bây giờ đã được chứng minh. @prop:mov-find-centre cũng vậy, mệnh đề tìm tâm của một phép quay từ hai điểm và ảnh của chúng.

::: example ex:cng-isosceles-angle (Một góc trong tam giác cân)
Trong tam giác $ABC$, $AB = AC$ và $\angle A = 40^\circ$. Tìm $\angle B$.

Bước 1. Theo @thm:cng-base-angles, $\angle B = \angle C$.

Bước 2. Các góc của một tam giác có tổng bằng $180^\circ$, theo @thm:asum-triangle-sum. Vậy $2\,\angle B = 180^\circ - 40^\circ = 140^\circ$.

Bước 3. Vậy $\angle B = 70^\circ$.
:::

::: check chk:cng-isosceles
1. Trong tam giác $KLM$, $\angle L = \angle M = 55^\circ$ và $KL = 6$. $KM$ dài bao nhiêu?
2. Điểm $P$ có $PA = PB = 5$, và $M$ là trung điểm của $AB$. Góc $PMA$ bằng bao nhiêu?
3. Trong chứng minh của @thm:cng-base-angles, phép biến đổi nào đưa cách đọc thứ nhất chồng khít lên cách đọc thứ hai?
:::
