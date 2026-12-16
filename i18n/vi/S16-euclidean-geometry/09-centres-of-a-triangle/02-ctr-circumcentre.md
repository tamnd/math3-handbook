---
title: "Tâm đường tròn ngoại tiếp"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/02-ctr-circumcentre.md
source_hash: "86ccb5eb"
translator: agent
reviewed_by: ""
---

Ba ngôi làng muốn đào chung một cái giếng cách đều cả ba làng. Họ nên đào ở đâu? Một điểm cách đều hai làng $A$ và $B$ nằm trên đường trung trực của $AB$, theo @thm:iso-perp-bisector. Vậy cái giếng phải nằm trên đường trung trực của cả ba cạnh của tam giác $ABC$. Chương 8 đã tìm giao điểm của hai trong ba đường này, là tâm của đường tròn đi qua $A$, $B$ và $C$ (@prop:cir-three-points). Định lý sau thêm đường thứ ba: ba đường trung trực luôn có một điểm chung.

::: theorem thm:ctr-circumcentre (Ba đường trung trực đồng quy)
Ba đường trung trực của ba cạnh của tam giác $ABC$ cùng đi qua một điểm $O$, và $OA = OB = OC$. Đó là điểm duy nhất cách đều $A$, $B$ và $C$.
:::

::: proof
Gọi $m$ là đường trung trực của $AB$, và $n$ là đường trung trực của $BC$. Ba điểm $A$, $B$, $C$ không thẳng hàng, nên theo @prop:cir-three-points hai đường thẳng $m$ và $n$ cắt nhau tại một điểm $O$.

Vì $O$ nằm trên $m$ nên $OA = OB$, và vì $O$ nằm trên $n$ nên $OB = OC$ (@thm:iso-perp-bisector). Vậy $OA = OC$, và theo cùng định lý đó, $O$ nằm trên đường trung trực của $CA$. Vậy ba đường trung trực cùng đi qua $O$.

Nếu một điểm $P$ có $PA = PB = PC$ thì $P$ nằm trên $m$ và trên $n$. Hai đường thẳng phân biệt cắt nhau tại nhiều nhất một điểm (@thm:prf-lines-meet-once), nên $P = O$.
:::

Đường tròn tâm $O$ bán kính $OA$ đi qua $A$, $B$ và $C$.

::: definition def:ctr-circumcentre (Tâm đường tròn ngoại tiếp và đường tròn ngoại tiếp)
Điểm $O$ của @thm:ctr-circumcentre là **tâm đường tròn ngoại tiếp** của tam giác $ABC$. Đường tròn tâm $O$ đi qua ba đỉnh là **đường tròn ngoại tiếp** của tam giác, và bán kính $R = OA$ của nó là bán kính đường tròn ngoại tiếp.
:::

Từ tiếng Anh *circumcircle* bắt nguồn từ tiếng Latinh *circum*, nghĩa là “bao quanh”: đường tròn ngoại tiếp bao quanh tam giác. Theo @prop:cir-three-points, đó là đường tròn duy nhất đi qua ba đỉnh.

Ba điểm thẳng hàng không nằm trên đường tròn nào cả, vì một đường thẳng cắt một đường tròn tại nhiều nhất hai điểm (@cor:cir-line-twice; @exr:ctr-collinear cho một chứng minh thứ hai). Hình vẽ một đường tròn đi qua ba điểm gần như thẳng hàng có bán kính rất lớn.

::: example ex:ctr-well (Ba ngôi làng)
Ba ngôi làng $A$, $B$ và $C$ nằm ở ba đỉnh của một tam giác với $AB = 10$ km, $BC = 8$ km và $CA = 6$ km. Vì $6^2 + 8^2 = 10^2$, góc tại $C$ là góc vuông (định lý Pythagore đảo, ở S12). Cái giếng cách đều ba làng là tâm đường tròn ngoại tiếp. Theo @prop:ctr-right-triangle dưới đây, đó là trung điểm của $AB$, và mỗi làng cách giếng 5 km.
:::

## Tâm đường tròn ngoại tiếp nằm ở đâu?

@fig:ctr-circumcentre cho thấy tâm đường tròn ngoại tiếp của ba tam giác. Với tam giác nhọn, nó nằm bên trong; với tam giác vuông, nó nằm trên cạnh dài nhất; và với tam giác tù, nó nằm bên ngoài.

::: figure fig:ctr-circumcentre {fig=s16-ctr-circumcentre width=0.98}
Các đường trung trực của các cạnh, vẽ nét đứt, cùng đi qua tâm đường tròn ngoại tiếp $O$. (a) Một tam giác nhọn: $O$ nằm bên trong. (b) Một tam giác vuông tại $C$: $O$ là trung điểm của $AB$. (c) Một tam giác tù có góc tù tại $C$: $O$ nằm bên ngoài, khác phía với $C$ đối với $AB$.
:::

Ta chứng minh trường hợp tam giác vuông bằng định lý đường trung bình.

::: proposition prop:ctr-right-triangle (Tâm đường tròn ngoại tiếp của tam giác vuông)
Cho tam giác $ABC$ vuông tại $C$, và $M$ là trung điểm của cạnh huyền $AB$. Khi đó $M$ là tâm đường tròn ngoại tiếp: $MA = MB = MC$.
:::

::: proof
Đường tròn đường kính $AB$ có tâm $M$, và theo @cor:cir-semicircle (b) nó đi qua $C$. Vậy $MA = MB = MC$.

Đây là một chứng minh thứ hai, bằng định lý đường trung bình. Gọi $N$ là trung điểm của $BC$. Theo định lý đường trung bình (@thm:pgm-midpoint) trong tam giác $BAC$, đường thẳng $MN$ song song với $AC$. Đường thẳng $BC$ vuông góc với $AC$, nên nó cũng vuông góc với $MN$ (@cor:pll-perp-to-parallel). Vậy $MN$ là đường thẳng đi qua trung điểm $N$ của $BC$ và vuông góc với $BC$, tức là đường trung trực của $BC$, và $MB = MC$ (@thm:iso-perp-bisector). Ngoài ra $MA = MB$, vì $M$ là trung điểm của $AB$.
:::

Vậy trong một tam giác vuông, đường trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền. Điều ngược lại cũng đúng. Nếu tâm đường tròn ngoại tiếp của một tam giác nằm trên cạnh $AB$ thì $AB$ là một đường kính của đường tròn ngoại tiếp, và theo @cor:cir-semicircle (a), góc tại $C$ là góc vuông. @exr:ctr-right-converse chứng minh lại điều này mà không dùng đường tròn. Với định lý góc nội tiếp (@thm:cir-inscribed), ta cũng có thể chứng minh các trường hợp (a) và (c) của @fig:ctr-circumcentre (@exr:ctr-circumcentre-position).

::: check chk:ctr-circumcentre
1. Một tam giác vuông có hai cạnh góc vuông 5 cm và 12 cm. Tính bán kính đường tròn ngoại tiếp của nó.
2. Chứng minh của @thm:ctr-circumcentre dùng kết quả nào của Chương 8, và cho bước nào?
3. Vì sao ta không cần chỉ ra rằng đường trung trực thứ ba cắt $m$ và $n$?
4. Các điểm $A$, $B$, $C$ nằm trên một đường tròn tâm $P$. Giải thích vì sao $P$ nằm trên đường trung trực của $AC$.
:::
