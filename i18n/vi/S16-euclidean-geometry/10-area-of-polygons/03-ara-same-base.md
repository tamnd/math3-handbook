---
title: "Các tam giác có cùng đáy"
source: content/S16-euclidean-geometry/10-area-of-polygons/03-ara-same-base.md
source_hash: "7af8ef8d"
translator: agent
reviewed_by: ""
---

Đẩy đỉnh trên của một tam giác dọc theo một đường thẳng song song với đáy của nó. Hình dạng thay đổi, và tam giác có thể nghiêng rất nhiều, nhưng diện tích của nó vẫn giữ nguyên. Euclid đã chứng minh điều này ở Mệnh đề 37 của Quyển I, và mệnh đề đảo của nó ở Mệnh đề 39 [@joyce1996c]. Cả hai đều suy ra nhanh chóng từ @thm:ara-triangle.

::: theorem thm:ara-same-base (Các tam giác có cùng đáy nằm giữa hai đường thẳng song song)
Cho $AB$ là một đoạn thẳng và $m$ là một đường thẳng song song với đường thẳng $AB$. Mọi tam giác $ABP$ với $P$ nằm trên $m$ đều có cùng diện tích.
:::

::: proof
Theo @cor:pgm-parallel-segments, mọi điểm của $m$ đều có cùng khoảng cách $h$ đến đường thẳng $AB$. Vậy mỗi tam giác $ABP$ với $P$ nằm trên $m$ có đáy $AB$ và chiều cao $h$, và có diện tích $\tfrac12 \cdot AB \cdot h$ theo @thm:ara-triangle (@fig:ara-same-base (a)).
:::

::: figure fig:ara-same-base {fig=s16-ara-same-base width=0.9}
(a) Các tam giác $ABP$, $ABQ$ và $ABR$ có đỉnh trên nằm trên một đường thẳng $m$ song song với $AB$, nên chúng có cùng diện tích. (b) Đường thẳng đi qua $C$ song song với $BD$ cắt đường thẳng $AB$ tại $E$. Tam giác $AED$ có cùng diện tích với tứ giác $ABCD$.
:::

Chứng minh này cũng dùng được cho các tam giác có các đáy bằng nhau nằm trên một đường thẳng, vì chỉ có độ dài của đáy xuất hiện trong công thức. Với hình bình hành, @thm:ara-parallelogram cho Mệnh đề 35 của Euclid: các hình bình hành có cùng đáy và nằm giữa hai đường thẳng song song thì có diện tích bằng nhau.

::: theorem thm:ara-same-base-converse (Diện tích bằng nhau trên cùng một đáy)
Cho hai điểm $P$ và $Q$ nằm cùng phía đối với đường thẳng $AB$. Nếu $\operatorname{area}(ABP) = \operatorname{area}(ABQ)$ thì $PQ \parallel AB$ hoặc $P = Q$.
:::

::: proof
Gọi $h$ và $k$ là chiều cao của hai tam giác ứng với đáy $AB$. Diện tích bằng nhau cho $\tfrac12 \cdot AB \cdot h = \tfrac12 \cdot AB \cdot k$, nên $h = k$. Gọi $m$ là đường thẳng đi qua $P$ song song với $AB$ (@cor:pll-parallel-exists). Gọi $F$ là chân đường vuông góc kẻ từ $Q$ đến đường thẳng $AB$. Đường thẳng $QF$ vuông góc với $AB$, nên nó không song song với $m$, và nó cắt $m$ tại một điểm $Q'$. Điểm $Q'$ có khoảng cách $h$ đến $AB$, và nó nằm cùng phía với $P$ đối với $AB$, vì $m$ không cắt đường thẳng $AB$. Bây giờ $Q$ và $Q'$ đều nằm trên tia đi từ $F$ về phía đó, và đều cách $F$ một khoảng $h$. Theo Tiên đề 2, chúng là cùng một điểm. Vậy $Q$ nằm trên $m$, và $PQ \parallel AB$ trừ khi $P = Q$.
:::

Hai điểm phải nằm cùng phía đối với đường thẳng $AB$. Nếu $P$ và $Q$ nằm khác phía và cùng khoảng cách đến $AB$ thì hai tam giác vẫn có diện tích bằng nhau, nhưng $PQ$ cắt đường thẳng $AB$. @exr:ara-opposite-sides chỉ ra rằng khi đó đường thẳng $AB$ chia đôi đoạn $PQ$.

::: example ex:ara-quad-to-triangle (Biến một tứ giác thành một tam giác)
Cho $ABCD$ là một tứ giác lồi, như ở @fig:ara-same-base (b). Vẽ đường thẳng đi qua $C$ song song với đường chéo $BD$, và gọi $E$ là giao điểm của nó với đường thẳng $AB$. Hai tam giác $BCD$ và $BED$ có cùng đáy $BD$, và các đỉnh trên $C$ và $E$ của chúng nằm trên một đường thẳng song song với $BD$. Theo @thm:ara-same-base, chúng có cùng diện tích. Bây giờ $ABCD$ gồm hai tam giác $ABD$ và $BCD$, và tam giác $AED$ gồm hai tam giác $ABD$ và $BED$. Vậy
$$ \operatorname{area}(AED) = \operatorname{area}(ABD) + \operatorname{area}(BED) = \operatorname{area}(ABD) + \operatorname{area}(BCD) = \operatorname{area}(ABCD) . $$
Cùng bước này biến một đa giác $n$ cạnh thành một đa giác $n - 1$ cạnh có cùng diện tích. Lặp lại bước đó, và mọi đa giác lồi trở thành một tam giác có cùng diện tích, chỉ với thước thẳng và ê ke (@exr:ara-pentagon).
:::

::: check chk:ara-same-base
1. Trong hình bình hành $ABCD$, cho $P$ là một điểm bất kỳ của cạnh $DC$. Vì sao diện tích tam giác $ABP$ bằng một nửa diện tích hình bình hành?
2. Hai tam giác $ABP$ và $ABQ$ đều có diện tích 12 cm², và $P$ và $Q$ nằm cùng phía đối với $AB$. Bạn có thể nói gì về đường thẳng $PQ$?
3. Trong @ex:ara-quad-to-triangle, phần nào của Tiên đề 7 cho đẳng thức $\operatorname{area}(ABCD) = \operatorname{area}(ABD) + \operatorname{area}(BCD)$?
:::
