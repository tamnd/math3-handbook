---
title: "Tam giác tạo bởi các tâm đường tròn bàng tiếp"
source: content/G24-olympiad-geometry/05-triangle-circles/03-tcc-excentral.md
source_hash: "b9eaa0cb"
translator: agent
reviewed_by: ""
---

Bốn tâm $I$, $I_a$, $I_b$, $I_c$ nằm trên sáu đường phân giác: ba đường phân giác trong và ba đường phân giác ngoài. Tại mỗi đỉnh, hai đường phân giác vuông góc với nhau. Vì vậy bốn tâm tạo thành một hình có rất nhiều góc vuông, và ta áp dụng được các kết quả của @sec:tcc-nine-point cho hình đó. Đặc biệt, điểm $L$ của @thm:cyq-arc-midpoint có thêm một ý nghĩa thứ hai.

## Tam giác tâm bàng tiếp

::: theorem thm:tcc-excentral (Tam giác tâm bàng tiếp) {lean="none: G24 không viết Lean; chứng minh dùng các đường phân giác vuông góc với nhau và góc định hướng"}
Gọi $I_a$, $I_b$, $I_c$ là các tâm đường tròn bàng tiếp của tam giác $ABC$.

(a) Ba điểm $I_a$, $I_b$, $I_c$ không thẳng hàng. Đường thẳng $I_b I_c$ là đường phân giác ngoài tại $A$. Theo cùng cách đó, $I_c I_a$ là đường phân giác ngoài tại $B$ và $I_a I_b$ là đường phân giác ngoài tại $C$.

(b) Các đường thẳng $I_a A$, $I_b B$, $I_c C$ là các đường cao của tam giác $I_a I_b I_c$. Chúng cắt nhau tại $I$, nên $I$ là trực tâm của tam giác này, còn $A$, $B$, $C$ là chân các đường cao của nó.

(c) Các góc của $I_a I_b I_c$ tại $I_a$, $I_b$, $I_c$ lần lượt là $90^\circ - \tfrac12 A$, $90^\circ - \tfrac12 B$, $90^\circ - \tfrac12 C$. Vì vậy đây là một tam giác nhọn, và $ABC$ là tam giác trực tâm của nó.
:::

Ta gọi $I_a I_b I_c$ là *tam giác tâm bàng tiếp* của $ABC$ (@fig:tcc-excentral).

::: figure fig:tcc-excentral {fig=g24-tcc-excentral width=0.6}
Tam giác tâm bàng tiếp $I_a I_b I_c$. Các đường cao của nó đi qua $A$, $B$, $C$ và cắt nhau tại $I$. Đường tròn ngoại tiếp của $ABC$ đi qua trung điểm $L$ của $II_a$.
:::

::: proof
(a) Một đường tròn bàng tiếp tiếp xúc với cả ba đường thẳng chứa cạnh, và bán kính của nó là số dương. Vì vậy không tâm đường tròn bàng tiếp nào nằm trên một đường thẳng chứa cạnh. Theo @def:tcc-excircle, cả $I_b$ và $I_c$ đều nằm trên đường phân giác của một góc ngoài tại $A$, và hai góc ngoài tại $A$ có chung một đường phân giác (@sec:tcc-excircles). Hai điểm này khác nhau: $I_b$ nằm trên đường phân giác của góc $B$, còn $I_c$ nằm trên đường phân giác ngoài tại $B$. Hai đường thẳng đó vuông góc và chỉ cắt nhau tại $B$, mà $B$ không phải là tâm đường tròn bàng tiếp. Do đó đường thẳng $I_b I_c$ là đường phân giác ngoài tại $A$. Điểm $I_a$ nằm trên đường phân giác của góc $A$, và đường này chỉ cắt đường phân giác ngoài tại $A$. Vì $I_a \ne A$, điểm $I_a$ không nằm trên đường thẳng $I_b I_c$.

(b) Đường thẳng $I_a A$ là đường phân giác của góc $A$, nên nó vuông góc với đường phân giác ngoài $I_b I_c$ tại điểm $A$ của đường này. Vậy $I_a A$ là đường cao kẻ từ $I_a$, và $A$ là chân của nó. Điều này cũng đúng tại $B$ và $C$. Ba đường phân giác của các góc cắt nhau tại $I$ theo @thm:ctr-incentre.

(c) Đường thẳng $I_a B$ là đường phân giác ngoài tại $B$, nên nó vuông góc với $IB$. Theo cùng cách đó, $I_a C \perp IC$. Theo @prop:dan-laws (ii) và (iv), ta có
$$ \measuredangle(I_a B, I_a C) \equiv \measuredangle(I_a B, IB) + \measuredangle(IB, IC) + \measuredangle(IC, I_a C) \equiv 90^\circ + \measuredangle BIC + 90^\circ \equiv \measuredangle BIC . $$
Các đường thẳng $I_a B$ và $I_a C$ chính là các đường thẳng $I_a I_c$ và $I_a I_b$. Gọi $\theta_a$ là góc thông thường tại $I_a$ của tam giác tâm bàng tiếp. Theo @prop:dan-signed, $\theta_a \equiv \pm \measuredangle(I_a I_c, I_a I_b)$ và $\measuredangle BIC \equiv \pm \angle BIC$. Theo @ex:ctr-angle-bic, $\angle BIC = 90^\circ + \tfrac12 A$. Do đó $\theta_a \equiv \pm (90^\circ + \tfrac12 A)$, và vì $0^\circ < \theta_a < 180^\circ$ nên chỉ còn $\theta_a = 90^\circ + \tfrac12 A$ hoặc $\theta_a = 90^\circ - \tfrac12 A$. Điều này cũng đúng tại $I_b$ và $I_c$. Ba góc có tổng bằng $180^\circ$. Riêng ba giá trị nhỏ hơn đã có tổng $270^\circ - \tfrac12 (A + B + C) = 180^\circ$. Vậy mỗi góc nhận giá trị nhỏ hơn trong hai giá trị có thể của nó. Cả ba góc đều nhỏ hơn $90^\circ$, và theo (b) và @def:cyq-orthic, $ABC$ là tam giác trực tâm của $I_a I_b I_c$.
:::

Bây giờ @thm:cyq-orthic-incentre (a), áp dụng cho tam giác nhọn $I_a I_b I_c$, nói rằng trực tâm $I$ của tam giác này là tâm đường tròn nội tiếp của tam giác trực tâm $ABC$ của nó. Điều này phù hợp với cách chọn $I$ lúc đầu.

## Đường tròn ngoại tiếp là một đường tròn chín điểm

::: corollary cor:tcc-incentre-excentre (Đường tròn ngoại tiếp và các tâm đường tròn bàng tiếp) {lean="none: G24 không viết Lean; hệ quả áp dụng đường tròn chín điểm cho tam giác tâm bàng tiếp"}
Gọi $\Gamma$ là đường tròn ngoại tiếp của $ABC$, có tâm $O$ và bán kính $R$, và gọi $L$ là điểm trong @thm:cyq-arc-midpoint.

(a) $\Gamma$ là đường tròn chín điểm của tam giác tâm bàng tiếp.

(b) $L$ là trung điểm của $II_a$, và $\lvert LB \rvert = \lvert LC \rvert = \lvert LI \rvert = \lvert LI_a \rvert$. Vì vậy $B$, $C$, $I$, $I_a$ cùng nằm trên đường tròn có tâm $L$.

(c) Trung điểm $L'$ của $I_b I_c$ là điểm xuyên tâm đối của $L$ trên $\Gamma$. Nếu $b = c$ thì $L' = A$.

(d) Tâm đường tròn ngoại tiếp của $I_a I_b I_c$ là điểm $2O - I$, tức là ảnh đối xứng của $I$ qua $O$, và bán kính đường tròn ngoại tiếp của tam giác này là $2R$.
:::

::: proof
(a) Theo @thm:tcc-nine-point, đường tròn chín điểm của $I_a I_b I_c$ đi qua $A$, $B$, $C$, là chân các đường cao của tam giác này. Chỉ có một đường tròn đi qua ba điểm không thẳng hàng, nên đó là $\Gamma$.

(b) Trung điểm của $II_a$ là trung điểm của một đoạn thẳng nối trực tâm với một đỉnh, nên nó nằm trên $\Gamma$ theo (a). Theo @prop:tcc-exradius (a), các điểm $A$, $I$, $I_a$ nằm theo thứ tự đó trên đường phân giác tại $A$, nên trung điểm này không phải là $A$. Theo @thm:cyq-arc-midpoint, đường thẳng $AI$ chỉ cắt $\Gamma$ tại $A$ và $L$. Vậy $L$ là trung điểm của $II_a$, $\lvert LI \rvert = \lvert LI_a \rvert$, và @thm:cyq-arc-midpoint cho phần còn lại.

(c) Ta áp dụng @thm:tcc-nine-point cho tam giác tâm bàng tiếp. Khi đó trung điểm $L'$ của cạnh $I_b I_c$ và trung điểm $L$ của $II_a$ là hai đầu của một đường kính của $\Gamma$. Đường thẳng $LL'$ đi qua $O$, và $L$ nằm trên đường trung trực của $BC$, đường này cũng đi qua $O$. Vậy $L'$ là giao điểm thứ hai của $\Gamma$ với đường trung trực đó. Nếu $b = c$ thì $A$ nằm trên đường trung trực của $BC$ theo @thm:iso-perp-bisector, và $A \ne L$, nên $L' = A$.

(d) Theo @thm:tcc-nine-point, tâm $O$ của đường tròn chín điểm là trung điểm của đoạn thẳng nối trực tâm $I$ với tâm đường tròn ngoại tiếp $O_e$ của tam giác tâm bàng tiếp. Do đó $O_e = 2O - I$. Bán kính của đường tròn chín điểm bằng một nửa bán kính đường tròn ngoại tiếp, nên bán kính đường tròn ngoại tiếp đó là $2R$.
:::

::: example ex:tcc-ii-a (Độ dài của $II_a$)
Chứng minh rằng $\lvert II_a \rvert = 4R \sin \tfrac{A}{2}$ và $\lvert LB \rvert = 2R \sin \tfrac{A}{2}$.
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:tcc-excentral, đoạn thẳng $II_a$ là đường kính của một đường tròn đi qua $B$ và $C$. Tâm $L$ của đường tròn này nằm trên $\Gamma$. Vì vậy $\lvert II_a \rvert = 2 \lvert LB \rvert$, và $LB$ là một dây cung của $\Gamma$. Định lý sin đổi một dây cung thành một góc.

::: proof
Theo @thm:cyq-arc-midpoint, $L$ và $A$ nằm khác phía đối với $BC$, và $L$ nằm trên đường phân giác tại $A$. Tia phân giác gốc $A$ cắt đoạn thẳng $BC$, còn tia đối của nó nằm hoàn toàn về phía của $A$ đối với $BC$. Vì vậy $L$ nằm trên tia phân giác, và $\angle BAL = \tfrac12 A$. Tam giác $ABL$ có đường tròn ngoại tiếp là $\Gamma$, nên @thm:law-sines-circle cho $\lvert LB \rvert = 2R \sin \angle BAL = 2R \sin \tfrac{A}{2}$. Theo @cor:tcc-incentre-excentre (b), $\lvert II_a \rvert = 2 \lvert LB \rvert = 4R \sin \tfrac{A}{2}$.
:::

## Điểm Nagel

Các tiếp điểm của đường tròn nội tiếp cho điểm Gergonne của @def:cev-gergonne. Các tiếp điểm $D'$, $E'$, $F'$ của các đường tròn bàng tiếp với các cạnh cho một điểm khác (@fig:tcc-nagel). Áp dụng @prop:tcc-tangent-lengths cho từng đường tròn bàng tiếp, ta được
$$ \lvert BD' \rvert = \lvert AE' \rvert = s - c , \qquad \lvert CD' \rvert = \lvert AF' \rvert = s - b , \qquad \lvert CE' \rvert = \lvert BF' \rvert = s - a . $$

::: figure fig:tcc-nagel {fig=g24-tcc-nagel width=0.56}
Các cung của ba đường tròn bàng tiếp tiếp xúc với các cạnh tại $D'$, $E'$, $F'$. Các vạch giống nhau đánh dấu các đoạn tiếp tuyến dài bằng nhau. Các đường thẳng $AD'$, $BE'$, $CF'$ cắt nhau tại một điểm.
:::

::: proposition prop:tcc-nagel-concurrent (Các đường thẳng đến tiếp điểm của các đường tròn bàng tiếp) {lean="none: G24 không viết Lean; chứng minh là định lý Ceva"}
Các đường thẳng $AD'$, $BE'$, $CF'$ cùng đi qua một điểm.
:::

::: proof
Theo @prop:tcc-excentres (b), mỗi điểm $D'$, $E'$, $F'$ nằm bên trong cạnh chứa nó, nên không điểm nào là đỉnh. Vì các điểm nằm bên trong các cạnh, cả ba tỉ số đại số của @thm:cev-ceva đều dương:
$$ \frac{\overline{BD'}}{\overline{D'C}} \cdot \frac{\overline{CE'}}{\overline{E'A}} \cdot \frac{\overline{AF'}}{\overline{F'B}} = \frac{s - c}{s - b} \cdot \frac{s - a}{s - c} \cdot \frac{s - b}{s - a} = 1 . $$
Vậy ba đường thẳng cùng đi qua một điểm hoặc song song với nhau. Theo @lem:ctr-cevians-cross, hai đoạn thẳng $BE'$ và $CF'$ cắt nhau, vì $E'$ nằm giữa $A$ và $C$ còn $F'$ nằm giữa $A$ và $B$. Do đó các đường thẳng không song song, và chúng cùng đi qua một điểm.
:::

::: definition def:tcc-nagel (Điểm Nagel) {lean="none: G24 không viết Lean; điểm này được định nghĩa nhờ mệnh đề ngay trước"}
Điểm chung của các đường thẳng $AD'$, $BE'$, $CF'$ được gọi là **điểm Nagel** của $ABC$.
:::

Theo @prop:tcc-touch-points, $D'$ là ảnh đối xứng của $D$ qua trung điểm của $BC$. Trong một tam giác đều, $D' = D$, và điểm Nagel, điểm Gergonne và $I$ đều là tâm của tam giác.

::: check chk:tcc-excentral
1. Cho một tam giác có các góc tại $A$, $B$, $C$ lần lượt là $40^\circ$, $60^\circ$, $80^\circ$. Tìm các góc của tam giác tâm bàng tiếp của nó.
2. Cho một tam giác có $R = 5$ và góc tại $A$ bằng $60^\circ$. Tìm $\lvert II_a \rvert$ và bán kính đường tròn ngoại tiếp của tam giác tâm bàng tiếp.
3. Vì sao chứng minh của @prop:tcc-nagel-concurrent cần @lem:ctr-cevians-cross?
:::
