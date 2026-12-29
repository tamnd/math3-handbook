---
title: "Định lý Miquel"
source: content/G24-olympiad-geometry/02-angle-chasing/04-cyq-miquel.md
source_hash: "a62e1c01"
translator: agent
reviewed_by: ""
---

Hãy vẽ bốn đường thẳng, không có hai đường nào song song và không có ba đường nào cùng đi qua một điểm. Ba đường bất kỳ trong chúng tạo thành một tam giác, nên có bốn tam giác với bốn đường tròn ngoại tiếp. Trong mọi hình vẽ, bốn đường tròn đó có vẻ cùng đi qua một điểm. Lý do là một định lý về một tam giác, được minh họa ở hai vị trí trong @fig:cyq-miquel-triangle.

## Ba đường tròn của một tam giác

::: theorem thm:cyq-miquel-triangle (Định lý Miquel cho tam giác) {lean="none: định lý Miquel không có trong Mathlib"}
Cho $ABC$ là một tam giác, và cho $D$, $E$, $F$ là các điểm trên các đường thẳng $BC$, $CA$, $AB$, không điểm nào là đỉnh. Khi đó các đường tròn $AEF$, $BFD$ và $CDE$ có một điểm chung.
:::

::: figure fig:cyq-miquel-triangle {fig=g24-cyq-miquel-triangle width=0.95}
Các đường tròn $AEF$, $BFD$ và $CDE$ cùng đi qua một điểm $M$. Trong (a), các điểm $D$, $E$, $F$ nằm bên trong các cạnh, và các đường thẳng $MD$, $ME$, $MF$ tạo với các cạnh những góc bằng nhau. Trong (b), điểm $D$ nằm ngoài đoạn thẳng $BC$, và $M$ nằm bên ngoài tam giác.
:::

::: proof
*Các đường tròn tồn tại.* Các điểm $A$, $E$, $F$ không thẳng hàng. Nếu không, đường thẳng đi qua $A$ và $E$, tức là $CA$, sẽ chứa $F$, và $F$ sẽ thuộc $CA \cap AB = \{A\}$. Tương tự, $B$, $F$, $D$ không thẳng hàng và $C$, $D$, $E$ không thẳng hàng, nên ba đường tròn $\omega_A = AEF$, $\omega_B = BFD$, $\omega_C = CDE$ tồn tại (@prop:cir-three-points). Ngoài ra $D$, $E$, $F$ là ba điểm khác nhau, vì hai điểm trong chúng chỉ có thể trùng nhau tại một đỉnh. Điểm $C$ không nằm trên đường thẳng $DE$: nếu không thì đường thẳng này là $CD = BC$, và $E$ thuộc $BC \cap CA = \{C\}$.

*Hai điểm chung.* Nếu $\omega_A = \omega_B$ thì đường tròn này chứa ba điểm khác nhau $A$, $F$, $B$ của đường thẳng $AB$, trái với @cor:cir-line-twice. Hai đường tròn khác nhau có nhiều nhất hai điểm chung (@prop:cir-three-points). Vậy hoặc $\omega_A$ và $\omega_B$ chỉ có điểm chung $F$, hoặc chúng có hai điểm chung là $F$ và một điểm $M$.

*Trường hợp một điểm chung.* Gọi $P$ và $Q$ là tâm của $\omega_A$ và $\omega_B$. Hai tâm khác nhau, vì hai đường tròn có cùng tâm và có điểm chung $F$ thì trùng nhau. Nếu $F$ không nằm trên đường thẳng $PQ$ thì ảnh đối xứng $F'$ của nó qua đường thẳng này là một điểm khác $F$ với $\lvert PF' \rvert = \lvert PF \rvert$ và $\lvert QF' \rvert = \lvert QF \rvert$, nên là một điểm chung thứ hai. Vậy $F$ nằm trên đường thẳng $PQ$. Gọi $t$ là đường thẳng đi qua $F$ và vuông góc với $PQ$. Các bán kính $PF$ và $QF$ nằm trên đường thẳng $PQ$, nên theo @thm:cir-tangent-radius (a), $t$ là tiếp tuyến của cả hai đường tròn tại $F$. Theo @prop:dan-tangent trong $\omega_A$ và trong $\omega_B$,
$$ \measuredangle(t, FE) \equiv \measuredangle FAE = \measuredangle(AB, CA), \qquad \measuredangle(t, FD) \equiv \measuredangle FBD = \measuredangle(AB, BC) . $$
Theo các quy tắc trong @prop:dan-laws, $\measuredangle DFE \equiv \measuredangle(FD, t) + \measuredangle(t, FE) \equiv \measuredangle(BC, AB) + \measuredangle(AB, CA) \equiv \measuredangle(BC, CA) = \measuredangle DCE$. Điểm $F$ không nằm trên đường thẳng $DE$, vì nếu không thì $\measuredangle DFE \equiv 0$ và $BC \parallel CA$. Vậy $F$ nằm trên $\omega_C$ theo @thm:dan-concyclic.

*Trường hợp hai điểm chung.* Điểm $M$ không phải là $A$: nếu không thì $\omega_B$ chứa $A$, $F$, $B$. Tương tự $M \ne B$, và $M \ne C$ vì $\omega_A$ không chứa ba điểm $A$, $E$, $C$ của cùng một đường thẳng. Nếu $M = D$ hoặc $M = E$ thì $M$ nằm trên $\omega_C$, và chứng minh xong. Nếu không thì $M$, $A$, $E$, $F$ là bốn điểm khác nhau của $\omega_A$, và không có ba điểm nào trong chúng thẳng hàng (@cor:cir-line-twice). Theo @thm:dan-concyclic trong $\omega_A$ và trong $\omega_B$,
$$ \measuredangle FME \equiv \measuredangle FAE = \measuredangle(AB, CA), \qquad \measuredangle DMF \equiv \measuredangle DBF = \measuredangle(BC, AB) . $$
Theo quy tắc cộng góc, $\measuredangle DME \equiv \measuredangle DMF + \measuredangle FME \equiv \measuredangle(BC, CA) = \measuredangle DCE$. Như ở trên, $M$ không nằm trên đường thẳng $DE$, và theo @thm:dan-concyclic, $M$ nằm trên $\omega_C$.
:::

@exr:cyq-pivot chỉ ra rằng các đường thẳng nối một điểm chung với $D$, $E$, $F$ tạo với các đường thẳng chứa cạnh những góc định hướng bằng nhau. Chương 5 dùng điều này cho chân các đường vuông góc kẻ từ một điểm.

## Bốn đường thẳng

::: definition def:cyq-complete-quadrilateral (Tứ giác toàn phần) {lean="none: Mathlib không có tứ giác toàn phần"}
Một **tứ giác toàn phần** là một tập hợp gồm bốn đường thẳng, trong đó không có hai đường nào song song và không có ba đường nào cùng đi qua một điểm. Sáu giao điểm của các cặp đường thẳng là các *đỉnh* của nó. Ba đường bất kỳ trong bốn đường thẳng tạo thành một *tam giác* của tứ giác toàn phần.
:::

Sáu đỉnh đôi một khác nhau. Nếu hai cặp đường thẳng cắt nhau tại cùng một điểm thì điểm này nằm trên ít nhất ba trong bốn đường thẳng. Vậy mỗi đường thẳng chứa đúng ba đỉnh. Ba đường bất kỳ trong bốn đường thẳng cắt nhau tại ba điểm khác nhau. Ba điểm này không thẳng hàng: nếu không thì đường thẳng đi qua chúng là một trong ba đường thẳng đó, và hai đường còn lại cắt nhau trên nó. Vậy mỗi tam giác của tứ giác toàn phần là một tam giác thực sự.

::: theorem thm:cyq-miquel (Định lý Miquel) {lean="none: định lý Miquel không có trong Mathlib"}
Các đường tròn ngoại tiếp của bốn tam giác của một tứ giác toàn phần cùng đi qua một điểm, và điểm này không phải là đỉnh. Đó là điểm chung duy nhất của bốn đường tròn, và nó được gọi là **điểm Miquel** của tứ giác toàn phần.
:::

@fig:cyq-complete-quadrilateral cho thấy bốn đường tròn và điểm chung $M$ của chúng.

::: figure fig:cyq-complete-quadrilateral {fig=g24-cyq-complete-quadrilateral width=0.6}
Một tứ giác toàn phần với các đường thẳng $a$, $b$, $c$, $d$ và sáu đỉnh $A$, $B$, $C$, $D$, $E$, $F$. Các đường tròn ngoại tiếp của bốn tam giác $ABC$, $AEF$, $BFD$, $CDE$ đi qua điểm Miquel $M$.
:::

::: proof
Gọi các đường thẳng là $a$, $b$, $c$, $d$. Cho $ABC$ là tam giác tạo bởi $a$, $b$, $c$, với $a = BC$, $b = CA$, $c = AB$, và cho $d$ cắt $a$, $b$, $c$ tại $D$, $E$, $F$ (@fig:cyq-complete-quadrilateral). Các tam giác còn lại là $AEF$, $BFD$ và $CDE$. Vì sáu đỉnh đôi một khác nhau, $D$, $E$, $F$ không phải là đỉnh của $ABC$, và @thm:cyq-miquel-triangle cho một điểm chung $M$ của các đường tròn $\omega_A = AEF$, $\omega_B = BFD$, $\omega_C = CDE$.

*Điểm $M$ không phải là đỉnh.* Đường tròn $\omega_A$ chứa $A$, $E$, $F$. Đỉnh $B$ nằm trên đường thẳng $c$ cùng với $A$ và $F$, đỉnh $C$ nằm trên $b$ cùng với $A$ và $E$, còn $D$ nằm trên $d$ cùng với $E$ và $F$. Một đường thẳng cắt một đường tròn tại nhiều nhất hai điểm (@cor:cir-line-twice), nên $B$, $C$, $D$ không nằm trên $\omega_A$. Tương tự, $A$, $C$, $E$ không nằm trên $\omega_B$, và $F$ không nằm trên $\omega_C$, vì nó nằm trên $d$ cùng với $D$ và $E$. Vậy $M$ không phải là đỉnh nào trong sáu đỉnh.

*Điểm $M$ nằm trên đường tròn $ABC$.* Các điểm $M$, $A$, $E$, $F$ là bốn điểm khác nhau của $\omega_A$, và $M$, $B$, $D$, $F$ là bốn điểm khác nhau của $\omega_B$. Theo quy tắc cộng góc và @thm:dan-concyclic,
$$ \measuredangle AMB \equiv \measuredangle AMF + \measuredangle FMB \equiv \measuredangle AEF + \measuredangle FDB = \measuredangle(b, d) + \measuredangle(d, a) \equiv \measuredangle(b, a) = \measuredangle ACB . $$
Điểm $M$ không nằm trên đường thẳng $AB$, vì nếu không thì $\measuredangle AMB \equiv 0$ và $a \parallel b$. Vậy $M$ nằm trên đường tròn $ABC$ theo @thm:dan-concyclic.

*Chỉ có một điểm.* Các đường tròn $\omega_A$ và $\omega_B$ khác nhau và có các điểm chung $F$ và $M$, nên chúng không có điểm chung nào khác. Vì $F$ không nằm trên $\omega_C$, điểm $M$ là điểm chung duy nhất của bốn đường tròn.
:::

## Khi bốn đỉnh cùng nằm trên một đường tròn

Một tứ giác có các cạnh đối không song song cho một tứ giác toàn phần, và điểm Miquel của nó cho biết bốn đỉnh của tứ giác có cùng nằm trên một đường tròn hay không.

::: proposition prop:cyq-miquel-cyclic (Điểm Miquel và tứ giác nội tiếp) {lean="none: định lý Miquel không có trong Mathlib"}
Cho $A$, $B$, $C$, $D$ là bốn điểm, trong đó không có ba điểm nào thẳng hàng. Cho hai đường thẳng $AB$ và $CD$ cắt nhau tại $E$, và cho hai đường thẳng $BC$ và $DA$ cắt nhau tại $F$. Khi đó các đường thẳng $AB$, $BC$, $CD$, $DA$ tạo thành một tứ giác toàn phần với điểm Miquel $M$, và
$$ \measuredangle EMF \equiv \measuredangle(AB, BC) + \measuredangle(CD, DA) . $$
Vậy $A$, $B$, $C$, $D$ cùng nằm trên một đường tròn khi và chỉ khi $M$ nằm trên đường thẳng $EF$.
:::

::: proof
Không có hai đường nào trong bốn đường thẳng song song: hai đường kề nhau có chung một trong bốn điểm $A$, $B$, $C$, $D$, còn các cặp đường đối nhau cắt nhau tại $E$ và $F$. Ba đường bất kỳ trong bốn đường thẳng luôn có hai đường kề nhau. Hai đường này cắt nhau tại một trong bốn điểm đã cho, và nếu đường thứ ba đi qua điểm đó thì ba trong bốn điểm sẽ thẳng hàng. Vậy các đường thẳng tạo thành một tứ giác toàn phần, với các đỉnh $A$, $B$, $C$, $D$, $E$, $F$. Các đường thẳng $AB$, $BC$, $CD$ tạo thành tam giác $BCE$, còn $BC$, $CD$, $DA$ tạo thành tam giác $CDF$. Theo @thm:cyq-miquel, $M$ nằm trên các đường tròn $BCE$ và $CDF$ và không phải là đỉnh. Vậy $M$, $B$, $C$, $E$ là bốn điểm khác nhau của một đường tròn, và $M$, $C$, $D$, $F$ cũng thế. Theo quy tắc cộng góc và @thm:dan-concyclic,
$$ \measuredangle EMF \equiv \measuredangle EMC + \measuredangle CMF \equiv \measuredangle EBC + \measuredangle CDF = \measuredangle(AB, BC) + \measuredangle(CD, DA) . $$
Các đường thẳng $ME$ và $MF$ đi qua $M$, nên chúng trùng nhau khi và chỉ khi $\measuredangle EMF \equiv 0$ (@prop:dan-laws (iii)). Theo công thức trên, điều này xảy ra khi và chỉ khi $\measuredangle(AB, BC) \equiv \measuredangle(DA, CD)$, tức là $\measuredangle ABC \equiv \measuredangle ADC$. Các điểm $B$ và $D$ không nằm trên đường thẳng $AC$, nên theo @thm:dan-concyclic, điều này đúng khi và chỉ khi $A$, $B$, $C$, $D$ cùng nằm trên một đường tròn.
:::

::: check chk:cyq-miquel
1. Một tam giác không có góc vuông, và $D$, $E$, $F$ là chân các đường cao của nó. Các đường tròn $AEF$, $BFD$, $CDE$ có điểm chung là điểm nào?
2. Bây giờ cho $D$, $E$, $F$ là trung điểm của các cạnh. Ba đường tròn có điểm chung là điểm nào?
3. Trong @prop:cyq-miquel-cyclic, vì sao phải có điều kiện không có ba điểm nào trong $A$, $B$, $C$, $D$ thẳng hàng?
:::
