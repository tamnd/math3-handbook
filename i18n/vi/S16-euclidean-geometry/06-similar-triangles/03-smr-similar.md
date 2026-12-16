---
title: "Tam giác đồng dạng và trường hợp g.g"
source: content/S16-euclidean-geometry/06-similar-triangles/03-smr-similar.md
source_hash: "4c480fb4"
translator: agent
reviewed_by: ""
---

Ở S12, Chương 6, một phép vị tự tạo ra một hình có cùng hình dạng nhưng khác kích thước, và hai hình như vậy được gọi là đồng dạng. Chương 2 của cuốn sách này đã định nghĩa hai tam giác bằng nhau bằng một sự tương ứng giữa các đỉnh, không dùng các phép dời hình của mặt phẳng. Ta làm tương tự với tam giác đồng dạng.

::: definition def:smr-similar (Tam giác đồng dạng)
Hai tam giác $ABC$ và $DEF$ đồng dạng, với sự tương ứng $A \to D$, $B \to E$, $C \to F$, nếu các góc tương ứng bằng nhau,
$$ \angle A = \angle D, \quad \angle B = \angle E, \quad \angle C = \angle F , $$
và các cạnh tương ứng có cùng một tỉ số:
$$ \frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA} = k . $$
Số $k$ là **tỉ số đồng dạng** của $DEF$ so với $ABC$. Ta viết $\triangle ABC \sim \triangle DEF$, với các chữ cái theo thứ tự của sự tương ứng.
:::

Ở @fig:smr-similar, tỉ số đồng dạng của $DEF$ so với $ABC$ là $\tfrac{2}{3}$, và tỉ số đồng dạng của $ABC$ so với $DEF$ là $\tfrac{3}{2}$. Tỉ số đồng dạng $k = 1$ có nghĩa là các cạnh tương ứng bằng nhau, nên hai tam giác đồng dạng với $k = 1$ thì bằng nhau. Các tỉ số cũng có thể viết thành một dãy, $AB : BC : CA = DE : EF : FD$: các cạnh của hai tam giác tỉ lệ với nhau.

::: figure fig:smr-similar {fig=s16-smr-similar width=0.75}
Hai tam giác $ABC$ và $DEF$ đồng dạng với sự tương ứng $A \to D$, $B \to E$, $C \to F$. Các dấu giống nhau chỉ các góc tương ứng, và mỗi cạnh của $DEF$ bằng $\tfrac{2}{3}$ cạnh tương ứng của $ABC$.
:::

Cũng như với hai tam giác bằng nhau, thứ tự các chữ cái mang theo sự tương ứng. $\triangle ABC \sim \triangle DEF$ và $\triangle ABC \sim \triangle EDF$ nói những điều khác nhau.

::: pitfall pit:smr-matching (Sự tương ứng phải có trước)
Hai tam giác có các cạnh 4, 6, 8 và 9, 12, 6. Các tỉ số của chúng không phải là $9/4$, $12/6$ và $6/8$, theo thứ tự của các danh sách. Hãy sắp xếp mỗi danh sách: 4, 6, 8 và 6, 9, 12. Các tỉ số $6/4$, $9/6$ và $12/8$ đều bằng $1.5$, nên cạnh ngắn nhất tương ứng với cạnh ngắn nhất, và cứ thế. Trong một hình vẽ, trước hết hãy ghép các đỉnh tương ứng theo các góc bằng nhau, rồi mới viết các tỉ số. Cạnh đối diện với một góc tương ứng với cạnh đối diện với góc bằng nó.
:::

## Đường song song cắt tam giác

Mục 1 đã cho ta một cặp tam giác đồng dạng.

::: lemma lem:smr-parallel-similar (Một đường song song cắt ra một tam giác đồng dạng)
Cho tam giác $ABC$, với $D$ trên cạnh $AB$ và $E$ trên cạnh $AC$. Nếu $DE$ song song với $BC$ thì $\triangle ADE \sim \triangle ABC$, với tỉ số đồng dạng của $ADE$ so với $ABC$ là $AD / AB$.
:::

::: proof
Góc tại $A$ là góc chung của hai tam giác. Các góc $\angle ADE$ và $\angle ABC$ là hai góc đồng vị tạo bởi hai đường song song $DE$ và $BC$ với đường thẳng $AB$, nên chúng bằng nhau theo @thm:pll-parallel-alternate và tính chất hai góc đối đỉnh (@thm:prf-vertical-angles). Tương tự, $\angle AED = \angle ACB$. Các cạnh có cùng một tỉ số: $AE / AC = AD / AB$ theo @thm:smr-intercept, và $DE / BC = AD / AB$ theo @cor:smr-intercept-third.
:::

## Trường hợp g.g

Để chứng minh hai tam giác đồng dạng theo định nghĩa, ta phải kiểm tra ba góc và ba tỉ số. Cũng như với hai tam giác bằng nhau, ít điều kiện hơn là đủ. Trường hợp thứ nhất cần hai góc và không cần cạnh nào.

::: theorem thm:smr-aa (Trường hợp g.g)
Nếu hai góc của một tam giác bằng hai góc của một tam giác khác, $\angle A = \angle D$ và $\angle B = \angle E$, thì $\triangle ABC \sim \triangle DEF$.
:::

::: proof
Các góc thứ ba cũng bằng nhau, $\angle C = \angle F$, theo @cor:pll-angle-facts (c). Vậy ta chỉ cần các tỉ số của các cạnh.

Nếu $DE = AB$ thì hai tam giác bằng nhau theo trường hợp g.c.g (@thm:cgr-asa), và chúng đồng dạng với $k = 1$. Nếu không, một trong hai đoạn $DE$ và $AB$ ngắn hơn, và ta có thể đặt tên các tam giác sao cho $DE < AB$. Điều này được phép vì định nghĩa đúng với tỉ số $k$ theo một chiều khi và chỉ khi nó đúng với $1/k$ theo chiều kia.

Theo tiên đề thước thẳng, có một điểm $B'$ trên cạnh $AB$ với $AB' = DE$ (@fig:smr-aa). Như trong chứng minh của @thm:smr-intercept-converse, đường thẳng qua $B'$ song song với $BC$ cắt cạnh $AC$ tại một điểm $C'$. Các góc $\angle AB'C'$ và $\angle ABC$ là hai góc đồng vị tạo bởi các đường song song này, nên $\angle AB'C' = \angle B = \angle E$. Bây giờ hai tam giác $AB'C'$ và $DEF$ có $AB' = DE$, góc tại $A$ bằng góc tại $D$, và góc tại $B'$ bằng góc tại $E$. Theo trường hợp g.c.g, $\triangle AB'C' \cong \triangle DEF$, nên $AC' = DF$ và $B'C' = EF$.

Theo @lem:smr-parallel-similar, $\triangle AB'C' \sim \triangle ABC$ với tỉ số $k = AB'/AB$, tức là
$$ \frac{AB'}{AB} = \frac{B'C'}{BC} = \frac{AC'}{AC} . $$
Thay $AB'$, $B'C'$ và $AC'$ bởi các độ dài bằng chúng là $DE$, $EF$ và $DF$. Ta được $DE / AB = EF / BC = DF / AC$, và cùng với các góc bằng nhau, $\triangle ABC \sim \triangle DEF$.
:::

::: figure fig:smr-aa {fig=s16-smr-aa width=0.75}
Chứng minh trường hợp g.g. Điểm $B'$ trên $AB$ có $AB' = DE$, và $B'C'$ song song với $BC$. Tam giác $AB'C'$ là một bản sao của $DEF$ nằm bên trong $ABC$.
:::

Ý tưởng của chứng minh là đặt một bản sao của tam giác nhỏ vào bên trong tam giác lớn, tại đỉnh chung, với một cạnh nằm dọc theo cạnh tương ứng. Sau đó đường song song làm nốt phần việc. Mục 4 chứng minh các trường hợp c.g.c và c.c.c bằng cùng ý tưởng này.

::: example ex:smr-aa-lengths
Trong hai tam giác $ABC$ và $DEF$, các góc tại $A$ và $D$ bằng nhau, các góc tại $B$ và $E$ cũng bằng nhau. Các cạnh là $AB = 6$, $BC = 5$, $DE = 9$ và $DF = 10.5$, tính bằng xentimét. Theo @thm:smr-aa, $\triangle ABC \sim \triangle DEF$ với tỉ số của $DEF$ so với $ABC$ là $k = DE / AB = 9/6 = 1.5$. Vậy $EF = 1.5 \cdot 5 = 7.5$ cm và $AC = DF / 1.5 = 7$ cm. Ta không bao giờ cần số đo của các góc, chỉ cần biết chúng bằng nhau.
:::

::: example ex:smr-altitude
Cho tam giác $ABC$ vuông tại $C$, và cho $CH$ là đường cao kẻ từ $C$ đến $AB$. Hai tam giác $ACH$ và $ABC$ đều có một góc vuông, tại $H$ và tại $C$, và chúng có chung góc tại $A$. Theo @thm:smr-aa, $\triangle ACH \sim \triangle ABC$ với sự tương ứng $A \to A$, $C \to B$, $H \to C$. Vậy $AC / AB = AH / AC$, tức là
$$ AC^2 = AH \cdot AB . $$
Tương tự, $\triangle BCH \sim \triangle BAC$ và $BC^2 = BH \cdot AB$. Nếu $AB = 10$ và $AH = 3.6$ thì $AC^2 = 36$ và $AC = 6$. Chương 7 cộng hai đẳng thức này và được định lý Pythagore.
:::

::: check chk:smr-similar
1. $\triangle PQR \sim \triangle XYZ$ với tỉ số của $XYZ$ so với $PQR$ là 3. Góc nào bằng $\angle Q$? Nếu $QR = 5$ thì $YZ$ bằng bao nhiêu?
2. Một tam giác có hai góc $40^\circ$ và $75^\circ$. Một tam giác khác có hai góc $75^\circ$ và $65^\circ$. Chúng có đồng dạng không? Nếu có, hãy ghép các đỉnh tương ứng.
3. Hai tam giác đều có luôn đồng dạng không? Hai tam giác cân có luôn đồng dạng không?
4. Trong chứng minh của @thm:smr-aa, ta dùng trường hợp bằng nhau nào của tam giác, và cho những tam giác nào?
:::
