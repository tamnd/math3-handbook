---
title: Thứ tự
source: content/G2-classical-geometry/01-hilbert-axioms/03-hax-betweenness.md
source_hash: "96dee203"
translator: agent
reviewed_by: ""
---

Nhóm tiên đề thứ hai nói về thêm một khái niệm không định nghĩa: một điểm $B$ nằm giữa các điểm $A$ và $C$. Từ đây trở đi, ta làm việc trong một hình học liên thuộc có một quan hệ như vậy.

::: definition def:hax-betweenness (Các tiên đề thứ tự)
**Các tiên đề thứ tự** là bốn phát biểu sau.

- B1: nếu $B$ nằm giữa $A$ và $C$, thì $A$, $B$, $C$ là ba điểm phân biệt thẳng hàng, và $B$ cũng nằm giữa $C$ và $A$.
- B2: với mỗi hai điểm phân biệt $A$ và $B$, có một điểm $C$ sao cho $B$ nằm giữa $A$ và $C$.
- B3: trong ba điểm phân biệt của một đường thẳng, có đúng một điểm nằm giữa hai điểm kia.
- B4: tiên đề Pasch, @def:hax-pasch ở dưới.
:::

::: lean def:hax-betweenness
:::

B2 nói rằng một đường thẳng tiếp tục đi qua khỏi mỗi điểm của nó, đó là định đề thứ hai của Euclid. B3 loại trừ một đường thẳng khép kín như một đường tròn, trên đó theo một nghĩa nào đó mỗi điểm trong ba điểm đều nằm giữa hai điểm kia.

::: definition def:hax-segment (Đoạn thẳng và tia)
Cho $A \ne B$. [Đoạn thẳng]{.idx} $AB$ là tập chứa $A$, $B$ và mọi điểm nằm giữa $A$ và $B$. [Tia]{.idx} từ $A$ qua $B$ là tập các điểm $P$ của đường thẳng $AB$ sao cho $A$ không nằm giữa $P$ và $B$. Điểm $A$ là gốc của nó.
:::

::: lean def:hax-segment
:::

Vậy tia từ $A$ qua $B$ chứa $A$, các điểm của đoạn thẳng $AB$, và các điểm $P$ sao cho $B$ nằm giữa $A$ và $P$. Cho $A$, $B$, $C$ là ba điểm không thẳng hàng. Tam giác $ABC$ là hợp của các đoạn thẳng $AB$, $BC$ và $CA$, là các cạnh của nó; $A$, $B$ và $C$ là các đỉnh của nó.

::: definition def:hax-pasch (Tiên đề Pasch)
**Tiên đề Pasch** là phát biểu B4: cho $ABC$ là một tam giác và $\ell$ là một đường thẳng không đi qua điểm nào trong $A$, $B$, $C$. Nếu $\ell$ gặp đoạn thẳng $AB$, thì $\ell$ cũng gặp đoạn thẳng $AC$ hoặc đoạn thẳng $BC$.
:::

::: lean def:hax-pasch
:::

@fig:hax-pasch minh họa tiên đề. Một đường thẳng đi vào một tam giác qua một cạnh thì phải đi ra qua một cạnh khác. Moritz Pasch phát biểu tiên đề này năm 1882 [@pasch1882]. Euclid dùng nó nhiều lần mà không nói một lời.

::: figure fig:hax-pasch {fig=g2-hax-pasch width=0.55}
Tiên đề Pasch. Đường thẳng $\ell$ gặp cạnh $AB$ tại $D$ và không đi qua đỉnh nào, nên nó gặp một trong hai cạnh còn lại; ở đây nó gặp $AC$ tại $E$.
:::

::: lemma lem:hax-pasch-two-sides (Một đường thẳng gặp không cạnh nào hoặc hai cạnh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $ABC$ là một tam giác và $\ell$ là một đường thẳng không đi qua đỉnh nào của nó. Khi đó $\ell$ hoặc không gặp cạnh nào trong ba cạnh, hoặc gặp đúng hai cạnh.
:::

::: proof
Theo tiên đề Pasch, nếu $\ell$ gặp một cạnh, thì nó gặp một cạnh thứ hai. Giả sử $\ell$ gặp cả ba cạnh: tại $D$ trên $AB$, tại $E$ trên $BC$ và tại $F$ trên $CA$. Các điểm này phân biệt. Chẳng hạn, $D = E$ sẽ là một điểm chung của các đường thẳng $AB$ và $BC$, vốn chỉ gặp nhau tại $B$, mà $\ell$ không đi qua $B$. Theo B3, một trong $D$, $E$, $F$ nằm giữa hai điểm kia. Đặt lại tên các đỉnh sao cho $E$ nằm giữa $D$ và $F$; các trường hợp khác cũng như vậy.

Các điểm $A$, $D$, $F$ không thẳng hàng, vì các đường thẳng $AB$ và $AC$ chỉ gặp nhau tại $A$. Đường thẳng $BC$ không đi qua điểm nào trong $A$, $D$, $F$, và nó gặp đoạn thẳng $DF$ tại $E$. Theo tiên đề Pasch cho tam giác $ADF$, đường thẳng $BC$ gặp đoạn thẳng $AD$ hoặc đoạn thẳng $AF$. Đường thẳng $BC$ chỉ gặp đường thẳng $AB$ tại $B$, nên trong trường hợp thứ nhất, $B$ nằm giữa $A$ và $D$. Nhưng $D$ nằm giữa $A$ và $B$, và B3 chỉ cho phép một trong hai điều này. Tương tự, trường hợp thứ hai đặt $C$ nằm giữa $A$ và $F$, trong khi $F$ nằm giữa $A$ và $C$. Cả hai trường hợp đều không thể xảy ra.
:::

## Hai phía của một đường thẳng

Cho $\ell$ là một đường thẳng. Hai điểm $A$ và $B$ không nằm trên $\ell$ ở cùng phía đối với $\ell$ khi $A = B$ hoặc đoạn thẳng $AB$ không gặp $\ell$.

::: theorem thm:hax-plane-separation (Sự phân chia mặt phẳng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\ell$ là một đường thẳng. “Ở cùng phía đối với $\ell$” là một quan hệ tương đương trên các điểm không nằm trên $\ell$, và nó có đúng hai lớp.
:::

::: definition def:hax-side (Các phía của một đường thẳng)
Hai lớp của @thm:hax-plane-separation là hai phía của đường thẳng $\ell$; mỗi lớp là một **phía của một đường thẳng**. Hai điểm không nằm trên $\ell$ ở khác phía khi chúng nằm trong hai lớp khác nhau, nghĩa là khi đoạn thẳng nối chúng gặp $\ell$.
:::

::: proof
Viết $A \sim B$ khi $A$ và $B$ ở cùng phía. Quan hệ này phản xạ và đối xứng theo định nghĩa của nó.

Tính bắc cầu. Cho $A \sim B$ và $B \sim C$, với $A$, $B$, $C$ phân biệt; các trường hợp khác là tầm thường. Nếu $A$, $B$, $C$ không thẳng hàng và $\ell$ gặp đoạn thẳng $AC$, thì tiên đề Pasch sẽ khiến $\ell$ gặp $AB$ hoặc $BC$. Vậy $A \sim C$. Bây giờ cho $A$, $B$, $C$ nằm trên một đường thẳng $m$. Đường thẳng $m$ không phải là $\ell$, nên nó gặp $\ell$ tại nhiều nhất một điểm, và theo I2 có một điểm $D$ của $\ell$ không nằm trên $m$. Theo B2, có một điểm $E$ với $A$ nằm giữa $D$ và $E$. Đường thẳng $AE$ chỉ gặp $\ell$ tại $D$, nên $E$ không nằm trên $\ell$. Theo B3, $D$ không thuộc đoạn thẳng $AE$, nên $A \sim E$. Điểm $E$ không nằm trên $m$, vì đường thẳng $AE$ không phải là $m$ và chỉ gặp $m$ tại $A$. Bây giờ $A$, $B$, $E$ không thẳng hàng, nên trường hợp thứ nhất cho $E \sim B$ từ $E \sim A$ và $A \sim B$. Khi đó $B$, $C$, $E$ không thẳng hàng, và trường hợp thứ nhất cho $E \sim C$. Cuối cùng, $A \sim E$ và $E \sim C$ cho $A \sim C$, lại theo trường hợp thứ nhất.

Có ít nhất hai lớp. Theo I3, có một điểm $A$ không nằm trên $\ell$. Cho $D$ là một điểm của $\ell$; theo B2, có một điểm $E$ sao cho $D$ nằm giữa $A$ và $E$. Điểm $E$ không nằm trên $\ell$, vì đường thẳng $AE$ chỉ gặp $\ell$ tại $D$. Đoạn thẳng $AE$ gặp $\ell$ tại $D$, nên $A$ và $E$ nằm trong hai lớp khác nhau.

Có nhiều nhất hai lớp. Cho $A \not\sim B$ và $B \not\sim C$; ta chứng tỏ $A \sim C$. Nếu $A$, $B$, $C$ không thẳng hàng, $\ell$ gặp các cạnh $AB$ và $BC$ của tam giác $ABC$, nên theo @lem:hax-pasch-two-sides nó không gặp $AC$. Trường hợp ba điểm thẳng hàng là @exr:hax-separation-collinear. Vậy một điểm không nằm trên $\ell$ thuộc lớp của $A$ hoặc thuộc lớp của $E$, và đó là các lớp duy nhất.
:::

::: lean def:hax-side
:::

## Góc và định lý thanh ngang

Một [góc]{.idx} là hợp của hai tia có chung gốc mà không nằm trên một đường thẳng. Với ba điểm $A$, $B$, $C$ không thẳng hàng, $\angle BAC$ là hợp của tia từ $A$ qua $B$ và tia từ $A$ qua $C$. Một điểm $D$ nằm trong miền trong của $\angle BAC$ khi hai điều kiện được thỏa mãn, như trong @fig:hax-crossbar. Điểm $D$ ở cùng phía với $C$ đối với đường thẳng $AB$, và ở cùng phía với $B$ đối với đường thẳng $AC$.

::: theorem thm:hax-crossbar (Định lý thanh ngang) {lean="none: chứng minh cần sự phân chia mặt phẳng, mà thư viện này chưa phát biểu"}
Nếu $D$ nằm trong miền trong của $\angle BAC$, thì tia từ $A$ qua $D$ gặp đoạn thẳng $BC$ tại một điểm nằm giữa $B$ và $C$.
:::

::: figure fig:hax-crossbar {fig=g2-hax-crossbar width=0.55}
Định lý thanh ngang. Điểm $D$ nằm trong miền trong được tô đậm của $\angle BAC$, và tia từ $A$ qua $D$ gặp đoạn thẳng $BC$, tức thanh ngang, tại $F$.
:::

Tên **định lý thanh ngang** đến từ hình vẽ, trong đó đoạn thẳng $BC$ là một thanh chắn ngang góc. Hình vẽ khiến định lý trông như một sự kiện không cần chứng minh. Chứng minh của nó dùng tiên đề Pasch cho một tam giác có một đỉnh ở phía bên kia của $A$, và đó là @exr:hax-crossbar-proof. Ta dùng định lý thanh ngang trong @sec:hax-neutral để làm cho một tia gặp một đường thẳng.

::: check chk:hax-betweenness
1. Trong $\mathbb{R}^2$, $B$ nằm giữa $A$ và $C$ khi $B = A + t(C - A)$ với $0 < t < 1$. Những điểm nào trong $(1, 1)$, $(3, 3)$, $(-1, -1)$ nằm trên tia từ $(0, 0)$ qua $(2, 2)$?
2. Hãy tìm một tam giác và một đường thẳng gặp cả ba cạnh của nó. Vì sao điều này không mâu thuẫn với @lem:hax-pasch-two-sides?
3. Các điểm $A$ và $B$ ở khác phía đối với $\ell$, và $B$ và $C$ cũng vậy. Bạn có thể nói gì về $A$ và $C$?
:::
