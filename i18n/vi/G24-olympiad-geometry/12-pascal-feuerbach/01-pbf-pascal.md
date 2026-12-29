---
title: "Định lý Pascal"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/01-pbf-pascal.md
source_hash: "2ed38390"
translator: agent
reviewed_by: ""
---

Định lý Pascal nói về sáu điểm của một đường tròn và ba giao điểm của các cặp cạnh đối nhau. Ta chứng minh định lý này bằng tỉ số kép của Chương 11. Chứng minh ấy vẫn dùng được khi hai trong sáu điểm trùng nhau, và khi đường tròn được thay bằng hai đường thẳng.

## Sáu điểm của một đường tròn

Cho $A$, $B$, $C$, $D$, $E$, $F$ là sáu điểm khác nhau của một đường tròn $\Gamma$, theo thứ tự bất kỳ. Sáu đường thẳng $AB$, $BC$, $CD$, $DE$, $EF$, $FA$ là các *cạnh* của lục giác $ABCDEF$, và lục giác này có thể tự cắt. Các cặp *cạnh đối nhau* là $AB$ và $DE$, $BC$ và $EF$, $CD$ và $FA$. Chứng minh dưới đây dùng hai sự kiện.

(P1) Mỗi cạnh chỉ cắt $\Gamma$ tại hai đầu mút của nó. Vậy hai cạnh có chung một đầu mút là hai đường thẳng khác nhau, và chúng chỉ cắt nhau tại đầu mút này.

(P2) Bốn đường thẳng $DA$, $DB$, $DC$, $DE$ khác nhau, bốn đường thẳng $FA$, $FB$, $FC$, $FE$ khác nhau, và $D(A, B; C, E) = F(A, B; C, E)$.

Sự kiện (P1) đúng vì một đường thẳng cắt một đường tròn tại nhiều nhất hai điểm. Sự kiện (P2) là @prop:plh-circle (a), vì $D$ và $F$ không trùng với điểm nào trong các điểm $A$, $B$, $C$, $E$.

::: theorem thm:pbf-pascal (Định lý Pascal) {lean="none: G24 không viết Lean; Mathlib không có định lý Pascal"}
Cho $ABCDEF$ là một lục giác có các đỉnh là sáu điểm khác nhau của một đường tròn $\Gamma$. Gọi $X$, $Y$, $Z$ lần lượt là giao điểm của các cặp cạnh đối nhau $AB$ và $DE$, $BC$ và $EF$, $CD$ và $FA$, khi các giao điểm này tồn tại.

(a) Nếu không có hai cạnh đối nhau nào song song thì $X$, $Y$, $Z$ là ba điểm khác nhau của một đường thẳng.

(b) Nếu có đúng một cặp cạnh đối nhau song song thì hai giao điểm còn lại khác nhau, và đường thẳng đi qua chúng song song với cặp cạnh này.

(c) Nếu có hai cặp cạnh đối nhau song song thì cặp thứ ba cũng song song.
:::

Đường thẳng trong (a) được gọi là *đường thẳng Pascal* của lục giác. Lục giác đều thuộc trường hợp (c). Trong chứng minh, hai đường thẳng cắt bốn đường thẳng đi qua $Z$, như trong @fig:pbf-pascal.

::: figure fig:pbf-pascal {fig=g24-pbf-pascal width=0.62}
Chứng minh định lý Pascal. Các đường thẳng đi qua $D$ cắt $AB$ tại $A$, $B$, $U$, $X$. Các đường thẳng đi qua $Z$ cắt $AB$ tại chính các điểm này, và cắt $BC$ tại $V$, $B$, $C$, $Y$.
:::

::: proof
*Các điểm khác nhau.* Điểm $X$ không nằm trên $\Gamma$. Nếu không, theo (P1), nó vừa là một đầu mút của $AB$ vừa là một đầu mút của $DE$, nhưng hai cạnh này không có đầu mút chung. Tương tự, $Y$ và $Z$ không nằm trên $\Gamma$. Nếu $X = Y$ thì điểm này nằm trên $AB$ và trên $BC$, nên theo (P1) nó là $B$. Vậy $X \ne Y$. Tương tự, $Y \ne Z$, với đầu mút $C$, và $Z \ne X$, với đầu mút $A$.

*Bước chính.* Giả sử $CD$ và $FA$ cắt nhau tại $Z$. Gọi $U$ là giao điểm của $AB$ và $CD$, và gọi $V$ là giao điểm của $BC$ và $FA$. Mỗi điểm trong bốn điểm $U$, $V$, $X$, $Y$ là $\infty$ khi hai đường thẳng tương ứng song song. Đặt $k = D(A, B; C, E)$. Theo (P1), điểm $D$ không nằm trên $AB$, và các đường thẳng $DA$, $DB$, $DC$, $DE$ cắt $AB$ tại $A$, $B$, $U$, $X$. Điểm $F$ không nằm trên $BC$, và các đường thẳng $FA$, $FB$, $FC$, $FE$ cắt $BC$ tại $V$, $B$, $C$, $Y$. Vậy theo @thm:plh-perspectivity và (P2),
$$ (A, B; U, X) = k , \qquad (V, B; C, Y) = k . $$

Bây giờ lấy bốn đường thẳng đi qua $Z$: $z_1 = FA$, $z_2 = ZB$, $z_3 = CD$, và $z_4 = ZX$, hoặc đường thẳng đi qua $Z$ và song song với $AB$ nếu $X = \infty$. Điểm $Z$ không nằm trên $AB$, vì $AB$ chỉ cắt $FA$ tại $A$, và $Z \ne A$. Các đường thẳng $z_1$, $z_2$, $z_3$, $z_4$ cắt $AB$ tại $A$, $B$, $U$, $X$. Đây là bốn phần tử khác nhau, mỗi phần tử là một điểm hoặc $\infty$. Thật vậy, theo (P1), $U$ và $X$ khác $A$ và khác $B$. Nếu $U = X$ là một điểm thì điểm này nằm trên $CD$ và $DE$, nên nó là $D$, mà $D$ không nằm trên $AB$. Còn nếu $U = X = \infty$ thì $CD$ và $DE$ song song, và điều này cũng không thể xảy ra. Vậy bốn đường thẳng khác nhau, và theo @thm:plh-perspectivity, $(z_1, z_2; z_3, z_4) = k$.

Điểm $Z$ không nằm trên $BC$, vì $BC$ chỉ cắt $CD$ tại $C$. Các đường thẳng $z_1$, $z_2$, $z_3$ cắt $BC$ tại $V$, $B$, $C$. Gọi $X^*$ là giao điểm của $z_4$ và $BC$, với $X^* = \infty$ nếu $z_4 \parallel BC$. Lại theo @thm:plh-perspectivity, $(V, B; C, X^*) = k = (V, B; C, Y)$. Nếu $V$ là một điểm thì theo @lem:plh-fourth-point (a), $X^* = Y$. Kết luận này bao gồm cả trường hợp $X^* = Y = \infty$, vì không có điểm $W$ nào thỏa mãn $(V, B; C, W) = (V, B; C, \infty)$. Nếu $V = \infty$ thì $FA \parallel BC$, nên $z_4$ và $EF$ đều không song song với $BC$. Cả $X^*$ và $Y$ đều là điểm, và từ giá trị $\overline{BX^*}/\overline{BC} = \overline{BY}/\overline{BC}$ ta được $X^* = Y$.

Vậy $z_4$ cắt $BC$ tại $Y$, hoặc $z_4 \parallel BC$ khi $Y = \infty$. Từ đây ta có ba kết luận.

(i) Nếu $X$ và $Y$ là hai điểm thì $Y$ nằm trên đường thẳng $ZX$.

(ii) Nếu $X$ là một điểm và $BC \parallel EF$ thì $ZX \parallel BC$.

(iii) Nếu $AB \parallel DE$ thì $z_4 \parallel AB$, nên $z_4$ cắt $BC$. Do đó $Y$ là một điểm, và $ZY \parallel AB$.

*Ba trường hợp.* Lục giác $BCDEFA$ có cùng các cạnh và cùng các cặp cạnh đối nhau với $ABCDEF$. Cặp “$CD$ và $FA$” của nó là cặp $DE$ và $AB$. Vậy bằng cách đổi tên các điểm, ta đưa được một cặp cạnh đối nhau tùy chọn vào vị trí của $CD$ và $FA$.

(a) Ở đây $Z$ tồn tại, và theo (i), ba điểm nằm trên một đường thẳng. Theo bước đầu tiên, ba điểm này khác nhau.

(b) Đưa một cặp cạnh không song song vào vị trí của $CD$ và $FA$. Nếu cặp cạnh song song là $AB$ và $DE$ thì theo (iii), $ZY \parallel AB$. Nếu cặp đó là $BC$ và $EF$ thì theo (ii), $ZX \parallel BC$.

(c) Giả sử cặp thứ ba không song song, và đưa cặp này vào vị trí của $CD$ và $FA$. Khi đó $AB \parallel DE$ và $BC \parallel EF$. Theo (iii), $Y$ là một điểm, nhưng $BC \parallel EF$ có nghĩa là $Y = \infty$. Mâu thuẫn này chứng tỏ cặp thứ ba song song.
:::

Chứng minh chỉ dùng $\Gamma$ qua (P1) và (P2). Nhờ nhận xét này, ta có hai kết quả tiếp theo.

## Khi hai điểm trùng nhau

Cho $D$ chạy trên $\Gamma$ và tiến dần đến $C$. Cạnh $CD$ trở thành tiếp tuyến tại $C$. Các sự kiện (P1) và (P2) vẫn đúng với tiếp tuyến này, và chứng minh cũng vậy.

::: corollary cor:pbf-pascal-tangent (Định lý Pascal với các tiếp tuyến) {lean="none: G24 không viết Lean; Mathlib không có định lý Pascal"}
Cho $A$, $B$, $C$, $D$, $E$, $F$ là các điểm của một đường tròn $\Gamma$. Giả sử trong các cặp kề nhau $A, B$; $B, C$; $\ldots$; $F, A$ có một hoặc hai cặp gồm hai điểm trùng nhau, còn hai chữ cái bất kỳ không tạo thành một cặp như thế là tên của hai điểm khác nhau. Trong mỗi cặp kề nhau mà hai điểm trùng nhau, ta hiểu cạnh nối chúng là tiếp tuyến của $\Gamma$ tại điểm này. Khi đó (a) của @thm:pbf-pascal đúng. Nếu chỉ có một cạnh là tiếp tuyến thì (b) và (c) cũng đúng.
:::

::: proof
Hai cạnh tiếp tuyến không có đầu mút chung. Chẳng hạn, nếu $A = B$ và $B = C$ thì $A = C$, nhưng $A$ và $C$ không kề nhau. Bằng cách đổi tên các điểm như trong chứng minh của @thm:pbf-pascal, ta đưa các cạnh tiếp tuyến vào trong số các cạnh $CD$, $DE$, $EF$, $FA$. Một cạnh tiếp tuyến có thể được đưa vào vị trí bất kỳ. Hai cạnh tiếp tuyến đối nhau được đưa vào vị trí của $CD$ và $FA$, và hai cạnh tiếp tuyến có một cạnh ở giữa được đưa vào vị trí của $CD$ và $EF$. Khi đó các chữ cái trùng nhau chỉ có thể là $D = C$ hoặc $D = E$, và $F = A$ hoặc $F = E$. Các điểm $A$, $B$, $C$, $E$ khác nhau.

(P1) đúng: một tiếp tuyến chỉ có tiếp điểm chung với $\Gamma$, và một cạnh khác đi qua tiếp điểm này là một đường thẳng khác. (P2) đúng theo @prop:plh-circle (a), vì ở đó đường thẳng $p_X$ kẻ từ $P = X$ là tiếp tuyến tại $X$. Với $D = C$, đường thẳng $DC$ là tiếp tuyến tại $C$, và chùm đường thẳng tại $D$ là $p_A$, $p_B$, $p_C$, $p_E$ tại $C$. Các trường hợp khác cũng tương tự. Vậy bước đầu tiên và bước chính trong chứng minh của @thm:pbf-pascal vẫn dùng được nguyên văn, và (a) cũng đúng.

Với (b) và (c) khi có một cạnh tiếp tuyến, chứng minh còn đổi tên thêm một lần. Một cặp cạnh đối nhau tùy chọn phải được đưa đến vị trí của $CD$ và $FA$. Trong các phép quay vòng tên đi $0, 1, \ldots, 5$ vị trí, có bốn phép liên tiếp đưa cạnh tiếp tuyến vào trong số các cạnh $CD$, $DE$, $EF$, $FA$. Mỗi cặp cạnh trở lại vị trí của nó sau ba lần quay một vị trí, nên trong bốn phép liên tiếp, mỗi cặp đến vị trí của $CD$ và $FA$ ít nhất một lần.
:::

Với ba cạnh tiếp tuyến, như trong lục giác $AABBCC$, hệ quả không nói gì. @exr:pbf-three-tangents xét trường hợp này bằng định lý Menelaus.

::: example ex:pbf-tangents (Hai tiếp tuyến và một tứ giác)
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau của một đường tròn $\Gamma$. Giả sử $AB \nparallel CD$, $BC \nparallel DA$, và các tiếp tuyến $t_A$ và $t_C$ tại $A$ và $C$ không song song. Chỉ ra rằng $t_A$ và $t_C$ cắt nhau trên đường thẳng đi qua hai điểm $AB \cap CD$ và $BC \cap DA$.
:::

::: proof
Lấy lục giác $AABCCD$. Các cạnh của nó là $t_A$, $AB$, $BC$, $t_C$, $CD$, $DA$, với hai cạnh tiếp tuyến đối nhau. Các cặp cạnh đối nhau là $t_A$ và $t_C$, $AB$ và $CD$, $BC$ và $DA$, và không có cặp nào song song. Theo @cor:pbf-pascal-tangent (a), ba giao điểm khác nhau và nằm trên một đường thẳng.
:::

## Hai đường thẳng thay cho đường tròn

::: theorem thm:pbf-pappus (Định lý Pappus) {lean="none: G24 không viết Lean; Mathlib không có định lý Pappus"}
Cho $\ell_0$ và $m_0$ là hai đường thẳng khác nhau, cắt nhau tại một điểm $O$ hoặc song song với nhau. Cho $A$, $C$, $E$ là ba điểm khác nhau của $\ell_0$ và $B$, $D$, $F$ là ba điểm khác nhau của $m_0$, trong đó không có điểm nào là $O$. Khi đó (a), (b) và (c) của @thm:pbf-pascal đúng với lục giác $ABCDEF$.
:::

::: proof
Ta kiểm tra (P1) và (P2) với cặp đường thẳng $\ell_0$, $m_0$ thay cho $\Gamma$. Mỗi cạnh nối một điểm của $\ell_0$ với một điểm của $m_0$. Chẳng hạn, $AB$ khác $\ell_0$, vì $B$ không nằm trên $\ell_0$. Vậy $AB$ chỉ cắt $\ell_0$ tại $A$ và chỉ cắt $m_0$ tại $B$. Đây là (P1), và với các cạnh khác cũng vậy.

Với (P2), đường thẳng $DB$ là $m_0$, và $D$ không nằm trên $\ell_0$. Các đường thẳng $DA$, $DB$, $DC$, $DE$ cắt $\ell_0$ tại $A$, $O$, $C$, $E$, với $O = \infty$ khi $\ell_0 \parallel m_0$. Bốn phần tử này khác nhau, nên bốn đường thẳng khác nhau, và theo @thm:plh-perspectivity, $D(A, B; C, E) = (A, O; C, E)$. Điều tương tự đúng tại $F$, nên $D(A, B; C, E) = F(A, B; C, E)$. Bây giờ chứng minh của @thm:pbf-pascal dùng được nguyên văn.
:::

@exr:pbf-pappus-ratios chứng minh lại (c) bằng tỉ số độ dài, với hai đường thẳng cắt nhau.

::: check chk:pbf-pascal
1. Sáu điểm của một đường tròn được nối theo hai thứ tự khác nhau. Hai đường thẳng Pascal có nhất thiết trùng nhau không?
2. Chứng minh của @thm:pbf-pascal dùng điều kiện $D$ không nằm trên đường thẳng $AB$ ở chỗ nào?
3. Lục giác nào cho kết quả của @ex:pbf-tangents với các tiếp tuyến tại $B$ và $D$?
4. Trong chứng minh của @thm:pbf-pappus, điểm nào của $\ell_0$ ứng với đường thẳng $DB$?
:::
