---
title: "Các phép dựng hình cơ bản, có chứng minh"
source: content/S16-euclidean-geometry/11-constructions/02-cns-basic.md
source_hash: "1e078aae"
translator: agent
reviewed_by: ""
---

Mỗi phép dựng hình trong mục này đã là một hình vẽ ở S12. Ở đây mỗi phép dựng là một mệnh đề: các bước, rồi khẳng định, rồi chứng minh. Chứng minh gồm hai phần. Thứ nhất, mỗi điểm mà các bước dùng đến phải tồn tại, và để làm điều này ta dùng Tiên đề 8 hoặc @prop:cir-line-distance. Thứ hai, kết quả phải có tính chất cần có, và để làm điều này ta dùng các định lý của Chương 2 đến Chương 4.

Để sao chép một đoạn thẳng $AB$ lên một tia có gốc $E$, vẽ đường tròn tâm $E$ bán kính $AB$. Theo tiên đề thước thẳng, tia đó có đúng một điểm $X$ với $EX = AB$, và điểm này nằm trên đường tròn. Vậy đường tròn cắt tia tại đúng một điểm, và $EX = AB$.

## Sao chép một góc

::: proposition prop:cns-copy-angle (Sao chép một góc)
Cho $\angle ABC$ là một góc và $ED$ là một tia. Chọn một bán kính $r > 0$. Đường tròn tâm $B$ bán kính $r$ cắt các tia $BA$ và $BC$ tại $P$ và $Q$. Đường tròn tâm $E$ bán kính $r$ cắt tia $ED$ tại $X$. Đường tròn tâm $X$ bán kính $PQ$ cắt đường tròn tâm $E$ tại một điểm $Y$ ở mỗi phía của đường thẳng $ED$, và
$$ \angle XEY = \angle ABC . $$
Các bước được thể hiện ở @fig:cns-copy-angle.
:::

::: figure fig:cns-copy-angle {fig=s16-cns-copy-angle width=0.85}
(a) Cung tròn tâm $B$ cắt hai cạnh của góc tại $P$ và $Q$. (b) Cùng cung tròn đó với tâm $E$ cắt tia $ED$ tại $X$, và cung tròn tâm $X$ bán kính $PQ$ cắt nó tại $Y$. Hai tam giác $BPQ$ và $EXY$ bằng nhau.
:::

::: proof
Các điểm $P$, $Q$ và $X$ tồn tại theo tiên đề thước thẳng, như với một đoạn thẳng được sao chép. Tiếp theo, ta kiểm tra điều kiện của Tiên đề 8 cho đường tròn tâm $E$ bán kính $r$ và đường tròn tâm $X$ bán kính $PQ$. Khoảng cách giữa hai tâm là $EX = r$. Các điểm $P$, $B$, $Q$ không thẳng hàng, nên theo bất đẳng thức tam giác trong tam giác $BPQ$,
$$ PQ < BP + BQ = 2r . $$
Vậy $PQ - r < r$, và cũng có $r - PQ < r$ và $r < r + PQ$, vì $PQ > 0$. Đây là điều kiện $|r - PQ| < r < r + PQ$, và Tiên đề 8 cho điểm $Y$ ở mỗi phía của $ED$.

Hai tam giác $BPQ$ và $EXY$ có $BP = EX = r$, $BQ = EY = r$ và $PQ = XY$. Theo trường hợp c.c.c (@thm:cgr-sss), $\triangle BPQ \cong \triangle EXY$, với $B \to E$, $P \to X$, $Q \to Y$. Vậy $\angle XEY = \angle PBQ$. Vì $P$ nằm trên tia $BA$ và $Q$ nằm trên tia $BC$ nên $\angle PBQ = \angle ABC$.
:::

## Chia đôi một đoạn thẳng và một góc

::: proposition prop:cns-perp-bisector (Đường trung trực)
Cho $AB$ là một đoạn thẳng. Các đường tròn tâm $A$ và $B$ bán kính $AB$ cắt nhau tại hai điểm $P$ và $Q$, nằm khác phía đối với đường thẳng $AB$. Đường thẳng $PQ$ là đường trung trực của $AB$. Nó cắt $AB$ tại trung điểm $M$ của $AB$ (@fig:cns-bisect (a)).
:::

::: figure fig:cns-bisect {fig=s16-cns-bisect width=0.85}
(a) Các đường tròn bán kính $AB$ tâm $A$ và $B$ cắt nhau tại $P$ và $Q$, và $PQ$ là đường trung trực của $AB$. (b) Một cung tròn tâm $A$ cho $AB = AC$. Các cung tròn bán kính $BC$ tâm $B$ và $C$ cắt nhau tại $D$ ở phía bên kia của $BC$, và tia $AD$ chia đôi góc.
:::

::: proof
Với $d = AB$ và cả hai bán kính bằng $d$, điều kiện $0 < d < 2d$ của Tiên đề 8 được thỏa mãn. Vậy theo @prop:cns-two-circles, có đúng hai điểm chung $P$ và $Q$, mỗi điểm ở một phía của $AB$. Mỗi điểm cách đều $A$ và $B$: $PA = AB = PB$ và $QA = QB$. Theo @thm:iso-perp-bisector, cả hai đều nằm trên đường trung trực của $AB$. Chúng là hai điểm khác nhau, nên đường thẳng $PQ$ là đường trung trực này (@cor:iso-two-points). Theo định nghĩa, nó đi qua trung điểm $M$ của $AB$.
:::

Mọi bán kính lớn hơn $\frac12 AB$ đều dùng được theo cùng cách, vì khi đó $0 < AB < 2r$. Đừng lấy bán kính nhỏ hơn hoặc bằng $\frac12 AB$: khi đó các đường tròn không cắt nhau, hoặc chỉ tiếp xúc nhau tại $M$.

::: proposition prop:cns-angle-bisector (Đường phân giác của một góc)
Cho $\angle BAC$ là một góc với $AB = AC$. Để có được điều này, vẽ một đường tròn tâm là đỉnh $A$, và gọi $B$ và $C$ là các điểm của nó trên hai cạnh của góc. Các đường tròn tâm $B$ và $C$ bán kính $BC$ có một điểm chung $D$ ở phía của đường thẳng $BC$ không chứa $A$. Tia $AD$ chia đôi $\angle BAC$.
:::

::: proof
Điểm $D$ tồn tại theo Tiên đề 8, với các bán kính bằng $BC$, như ở @prop:cns-perp-bisector. Khi đó $DB = DC = BC$ và $AB = AC$. Các điểm $A$ và $D$ nằm khác phía đối với $BC$, nên $A \ne D$, và theo @cor:iso-two-points đường thẳng $AD$ là đường trung trực của $BC$. Vậy đường thẳng $AD$ cắt đường thẳng $BC$ tại trung điểm $M$ của $BC$, và chỉ tại đó (@thm:prf-lines-meet-once).

Đoạn $AD$ cắt đường thẳng $BC$, theo Tiên đề 3, vì $A$ và $D$ nằm khác phía. Điểm chung này nằm trên cả hai đường thẳng, nên nó là $M$. Vậy $M$ nằm giữa $A$ và $D$, và tia $AD$ là tia $AM$. Theo @cor:cgr-isosceles-half, $AM$ chia đôi $\angle BAC$ trong tam giác cân $ABC$.
:::

Chứng minh này cũng giải quyết @exr:cgr-bisect-construction của Chương 2, bài tập phải giả sử rằng hai đường tròn cắt nhau. Lấy $D$ ở phía bên kia của $BC$ là một lựa chọn làm cho chứng minh ngắn gọn. Điểm $D$ ở cùng phía với $A$ cũng dùng được, nếu nó khác $A$ (@exr:cns-same-side).

## Đường vuông góc và đường song song

::: proposition prop:cns-perpendiculars (Đường vuông góc)
Cho $\ell$ là một đường thẳng và $P$ là một điểm.

(a) Nếu $P$ nằm trên $\ell$, chọn một điểm $A \ne P$ của $\ell$. Đường tròn tâm $P$ đi qua $A$ cắt $\ell$ tại một điểm thứ hai $B$. Đường trung trực của $AB$ là đường vuông góc với $\ell$ tại $P$.

(b) Nếu $P$ không nằm trên $\ell$, chọn một điểm $X$ của $\ell$ và một bán kính $r > PX$. Đường tròn tâm $P$ bán kính $r$ cắt $\ell$ tại hai điểm $A$ và $B$. Đường trung trực của $AB$ là đường vuông góc kẻ từ $P$ đến $\ell$ (@fig:cns-perp-parallel (a)).
:::

::: figure fig:cns-perp-parallel {fig=s16-cns-perp-parallel width=0.85}
(a) Đường tròn tâm $P$ cắt $\ell$ tại $A$ và $B$, và đường trung trực $PQ$ của $AB$ là đường vuông góc kẻ từ $P$ đến $\ell$. (b) Đường thẳng $m$ vuông góc với $\ell$, và $n$ vuông góc với $m$ tại $P$. Khi đó $n$ song song với $\ell$.
:::

::: proof
(a) Theo tiên đề thước thẳng, tia đối của tia $PA$ có một điểm $B$ với $PB = PA$. Vậy $P$ là trung điểm của $AB$. Đường trung trực của $AB$ đi qua $P$ và vuông góc với $AB$, tức là vuông góc với $\ell$. Theo @thm:prf-perpendicular-unique, nó là đường vuông góc với $\ell$ tại $P$.

(b) Điểm $X$ của $\ell$ nằm trong đường tròn, vì $PX < r$. Vậy theo @prop:cir-line-distance, đường thẳng $\ell$ cắt đường tròn tại hai điểm $A$ và $B$ (@fig:cns-perp-parallel (a)). Khi đó $PA = PB = r$, nên $P$ nằm trên đường trung trực của $AB$ (@thm:iso-perp-bisector). Đường thẳng này đi qua $P$ và vuông góc với $\ell$. Theo @thm:pll-perpendicular-exists, nó là đường vuông góc kẻ từ $P$ đến $\ell$.
:::

Trong (b), ta dựng đường trung trực của $AB$ bằng @prop:cns-perp-bisector. Một trong hai điểm $P$ và $Q$ của nó có thể trùng với điểm $P$ đã cho; đường thẳng vẫn là một.

::: proposition prop:cns-parallel (Một đường song song đi qua một điểm)
Cho $\ell$ là một đường thẳng và $P$ là một điểm không nằm trên $\ell$. Dựng đường vuông góc $m$ kẻ từ $P$ đến $\ell$ bằng @prop:cns-perpendiculars (b), rồi dựng đường vuông góc $n$ với $m$ tại $P$ bằng @prop:cns-perpendiculars (a). Khi đó $n$ là đường thẳng song song với $\ell$ đi qua $P$.
:::

::: proof
Đường thẳng $m$ là một cát tuyến của $\ell$ và $n$, và nó tạo các góc vuông với cả hai (@fig:cns-perp-parallel (b)). Vậy các góc so le trong tại $m$ đều bằng $90^\circ$, và chúng bằng nhau. Theo @thm:pll-alternate-parallel, $n$ song song với $\ell$. Theo tiên đề song song, nó là đường thẳng duy nhất song song với $\ell$ đi qua $P$.
:::

S12 vẽ đường song song theo một cách khác: sao chép góc mà một đường thẳng đi qua $P$ tạo với $\ell$, sao cho hai đường thẳng tạo thành các góc đồng vị bằng nhau. Chứng minh của cách này dùng cùng dấu hiệu nhận biết hai đường thẳng song song (@cor:pll-corresponding-parallel), với @prop:cns-copy-angle thay cho các đường vuông góc.

::: check chk:cns-basic
1. Trong @prop:cns-copy-angle, định lý nào cho thấy góc được sao chép có cùng số đo?
2. Để chia đôi một đoạn thẳng 6 cm, bạn có thể dùng các đường tròn bán kính 3 cm không? Bán kính 4 cm thì sao?
3. Vì sao đường thẳng $n$ của @prop:cns-parallel song song với $\ell$, và vì sao không có đường song song nào khác đi qua $P$?
:::
