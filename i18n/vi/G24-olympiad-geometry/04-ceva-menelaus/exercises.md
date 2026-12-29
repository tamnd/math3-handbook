---
title: "Bài tập"
source: content/G24-olympiad-geometry/04-ceva-menelaus/exercises.md
source_hash: "4d8a32bf"
translator: agent
reviewed_by: ""
---

::: exercise exr:cev-coordinates {level=1}
Cho $A = (0, 0)$, $B = (4, 0)$, $C = (1, 3)$ và $P = (2, 1)$. Tìm $[ABC]$, $[ACB]$, $[PBC]$, $[PCA]$ và $[PAB]$, và kiểm tra (d) của @lem:cev-signed-rules. Sau đó tìm $\overline{BD}/\overline{DC}$ và giao điểm $D$ của đường thẳng $AP$ với $BC$.
:::

::: exercise exr:cev-third-point {level=1}
Cho điểm $D$ của đường thẳng $BC$ với $\overline{BD}/\overline{DC} = 2$, và điểm $E$ của đường thẳng $CA$ với $\overline{CE}/\overline{EA} = 1/3$. Tìm điểm $F$ của đường thẳng $AB$ sao cho $AD$, $BE$, $CF$ cùng đi qua một điểm, và điểm $F'$ sao cho $D$, $E$, $F'$ thẳng hàng. Các điểm này nằm ở đâu?
:::

::: exercise exr:cev-menelaus-numbers {level=1}
Một đường thẳng đi qua trung điểm $F$ của $AB$ và qua điểm $E$ của cạnh $CA$ với $\lvert AE \rvert = 2 \lvert EC \rvert$. Đường thẳng này cắt đường thẳng $BC$ ở đâu?
:::

::: exercise exr:cev-parallel-side {level=2}
Cho hai điểm $E$ và $F$ lần lượt nằm trên các đường thẳng $CA$ và $AB$, không điểm nào là đỉnh, sao cho $EF \parallel BC$. Gọi $D$ là trung điểm của $BC$. Chứng minh rằng các đường thẳng $AD$, $BE$, $CF$ cùng đi qua một điểm hoặc song song với nhau. Khi nào chúng song song?
:::

::: exercise exr:cev-masses {level=2}
Cho điểm $D$ của cạnh $BC$ với $\lvert BD \rvert = 2 \lvert DC \rvert$, và điểm $E$ của cạnh $CA$ với $\lvert CE \rvert = 3 \lvert EA \rvert$. Hai đoạn thẳng $AD$ và $BE$ cắt nhau tại $P$. Tìm $\lvert AP \rvert / \lvert PD \rvert$ và $\lvert BP \rvert / \lvert PE \rvert$ theo hai cách: bằng diện tích, và bằng định lý Menelaus.
:::

::: exercise exr:cev-van-aubel {level=2}
Cho $P$ là một điểm nằm bên trong tam giác $ABC$. Các đường thẳng $AP$, $BP$, $CP$ cắt các cạnh đối diện tại $D$, $E$, $F$. Chứng minh hệ thức van Aubel
$$ \frac{\lvert AP \rvert}{\lvert PD \rvert} = \frac{\lvert AF \rvert}{\lvert FB \rvert} + \frac{\lvert AE \rvert}{\lvert EC \rvert} . $$
:::

::: exercise exr:cev-isotomic {level=2}
Cho ba đường cevian $AD$, $BE$, $CF$ cùng đi qua một điểm. Gọi $D'$, $E'$, $F'$ lần lượt là ảnh đối xứng của $D$, $E$, $F$ qua trung điểm của $BC$, $CA$, $AB$. Chứng minh rằng $AD'$, $BE'$, $CF'$ cùng đi qua một điểm hoặc song song với nhau.
:::

::: exercise exr:cev-ceva-from-menelaus {level=2}
Chỉ dùng định lý Menelaus, hãy chứng minh chiều thuận của @thm:cev-ceva cho một điểm $P$ nằm ngoài các đường thẳng chứa cạnh. Hãy dùng các tam giác $ABD$ và $ADC$.
:::

::: exercise exr:cev-menelaus-parallels {level=3}
Chứng minh chiều thuận của @thm:cev-menelaus (a) mà không dùng diện tích. Gọi $G$ là giao điểm của đường thẳng $DE$ với đường thẳng đi qua $C$ và song song với $AB$. Viết $B - D = \lambda(C - D)$ và $A - E = \mu(C - E)$, rồi so sánh $F - B$ và $F - A$ với $G - C$.
:::

::: exercise exr:cev-outer-bisectors {level=3}
Cho $ABC$ là một tam giác với $a = \lvert BC \rvert$, $b = \lvert CA \rvert$, $c = \lvert AB \rvert$ và $b \ne c$.

(a) Chứng minh rằng đường phân giác ngoài tại $A$ cắt $BC$ tại một điểm $D$ với $\overline{BD}/\overline{DC} = -c/b$.

(b) Chứng minh rằng nếu không có hai cạnh nào bằng nhau thì chân của ba đường phân giác ngoài cùng nằm trên một đường thẳng.

(c) Chứng minh rằng $D$ và chân của các đường phân giác trong tại $B$ và $C$ cùng nằm trên một đường thẳng.
:::

::: exercise exr:cev-cevian-triangle {level=3}
Cho các điểm $D$, $E$, $F$ lần lượt nằm bên trong các cạnh $BC$, $CA$, $AB$, với $\overline{BD}/\overline{DC} = x$, $\overline{CE}/\overline{EA} = y$, $\overline{AF}/\overline{FB} = z$. Chứng minh rằng
$$ \frac{[DEF]}{[ABC]} = \frac{1 + xyz}{(1 + x)(1 + y)(1 + z)} . $$
Với $x = y = z$, khi nào tỉ số này bằng $1/3$, và khi nào nó bằng $1/4$?
:::

::: exercise exr:cev-tangents {level=3}
Cho tam giác $ABC$ với $b \ne c$. Chứng minh rằng tiếp tuyến tại $A$ của đường tròn ngoại tiếp cắt $BC$ tại một điểm $X$ với $\overline{BX}/\overline{XC} = -(c/b)^2$. Chứng minh rằng nếu không có hai cạnh nào bằng nhau thì ba tiếp tuyến tại các đỉnh cắt các đường thẳng chứa cạnh đối diện tại ba điểm thẳng hàng.
:::

::: exercise exr:cev-quad-menelaus {level=3}
Cho $ABCD$ là một tứ giác. Một đường thẳng cắt mỗi đường thẳng $AB$, $BC$, $CD$, $DA$ tại đúng một điểm, lần lượt là $P$, $Q$, $R$, $S$, và không điểm nào trong số này là đỉnh. Chứng minh rằng
$$ \frac{\overline{AP}}{\overline{PB}} \cdot \frac{\overline{BQ}}{\overline{QC}} \cdot \frac{\overline{CR}}{\overline{RD}} \cdot \frac{\overline{DS}}{\overline{SA}} = 1 . $$
:::

::: exercise exr:cev-routh {level=4}
Với $D$, $E$, $F$ và $x$, $y$, $z$ như trong @exr:cev-cevian-triangle, các đường cevian $AD$, $BE$, $CF$ tạo thành một tam giác (hoặc cắt nhau tại một điểm). Chứng minh định lý Routh: tỉ số giữa diện tích của tam giác này và diện tích của $ABC$ là
$$ \frac{(xyz - 1)^2}{(xy + x + 1)(yz + y + 1)(zx + z + 1)} . $$
Tính tỉ số này với $x = y = z = 2$.
:::

::: exercise exr:cev-imo1961 {level=4 source=imo1961}
Cho điểm $P$ nằm bên trong tam giác $ABC$. Các đường thẳng $AP$, $BP$, $CP$ cắt các cạnh đối diện tại $D$, $E$, $F$. Chứng minh rằng trong các số $\lvert AP \rvert / \lvert PD \rvert$, $\lvert BP \rvert / \lvert PE \rvert$, $\lvert CP \rvert / \lvert PF \rvert$ có ít nhất một số không lớn hơn $2$ và có ít nhất một số không nhỏ hơn $2$. (IMO 1961, Bài 4 [@imo1961].)
:::

::: exercise exr:cev-desargues-converse {level=4}
Cho hai tam giác $ABC$ và $A'B'C'$ phối cảnh từ một đường thẳng, và giả sử không có đỉnh nào của tam giác này nằm trên một đường thẳng chứa cạnh của tam giác kia. Chứng minh rằng các đường thẳng $AA'$, $BB'$, $CC'$ cùng đi qua một điểm hoặc song song với nhau.
:::

## Cùng trao đổi

- Tích của Ceva bằng $1$ còn tích của Menelaus bằng $-1$. Hãy giải thích hai dấu này bằng vị trí của các điểm, và cho biết lỗi nêu ở @pit:cev-sign sẽ làm hỏng điều gì trong một chứng minh của bạn.
- Các trường hợp song song chiếm nhiều dòng trong @thm:cev-ceva và @thm:cev-desargues. Hãy bàn xem một điểm ở vô cực sẽ giúp bớt được điều gì, và sẽ che mất điều gì.
