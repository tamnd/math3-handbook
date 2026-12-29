---
title: "Điểm liên hợp đẳng giác và đường đối trung"
source: content/G24-olympiad-geometry/07-lengths-sines/03-lgt-isogonal.md
source_hash: "9056d78d"
translator: agent
reviewed_by: ""
---

Trong định lý Ceva dạng sin, hãy đổi chỗ hai góc tại mỗi đỉnh. Tích trong @eq:lgt-sine-ceva trở thành nghịch đảo của nó, nên vẫn bằng $1$. Vậy nếu ba đường cevian đi qua một điểm nằm bên trong tam giác thì các ảnh đối xứng của chúng qua các đường phân giác cũng cùng đi qua một điểm. Mục này dùng góc định hướng để chứng minh điều đó cho mọi điểm không nằm trên đường thẳng chứa cạnh nào và không nằm trên đường tròn ngoại tiếp. Với một điểm của đường tròn ngoại tiếp, ba đường thẳng mới song song với nhau.

## Đường đẳng giác

::: definition def:lgt-isogonal (Đường đẳng giác) {lean="none: G24 không viết Lean; đường đẳng giác là ảnh của một đường thẳng qua một phép đối xứng"}
Cho $\ell$ là một đường thẳng đi qua đỉnh $A$ của tam giác $ABC$. Ảnh đối xứng $\ell'$ của $\ell$ qua đường phân giác của góc $BAC$ được gọi là *đường đẳng giác* của $\ell$ tại $A$.
:::

Gọi $\beta$, $\gamma$, $t$ lần lượt là góc nghiêng của các đường thẳng $AB$, $AC$, $\ell$, và gọi $\lambda$ là góc nghiêng của đường phân giác. Phép đối xứng qua đường phân giác biến đường thẳng $AB$ thành đường thẳng $AC$, nên $2\lambda - \beta \equiv \gamma$ theo @prop:dan-reflection (a). Khi đó $\ell'$ có góc nghiêng $2\lambda - t \equiv \beta + \gamma - t$. Đường phân giác ngoài có góc nghiêng $\lambda + 90^\circ$ và cho cùng một đường thẳng $\ell'$. Viết bằng góc định hướng, $\ell'$ là đường thẳng duy nhất đi qua $A$ với
$$ \measuredangle(AB, \ell') \equiv \measuredangle(\ell, AC) . $$ {#eq:lgt-isogonal}
Đường đẳng giác của $\ell'$ là $\ell$, đường đẳng giác của $AB$ là $AC$, còn đường phân giác là đường đẳng giác của chính nó.

::: theorem thm:lgt-isogonal (Điểm liên hợp đẳng giác) {lean="none: G24 không viết Lean; chứng minh dùng các ảnh đối xứng của điểm qua các đường thẳng chứa cạnh"}
Cho tam giác $ABC$ có đường tròn ngoại tiếp $\Gamma$, và cho $P$ là một điểm không nằm trên đường thẳng chứa cạnh nào. Gọi $\ell_A$, $\ell_B$, $\ell_C$ lần lượt là các đường đẳng giác của $AP$, $BP$, $CP$ tại $A$, $B$, $C$.

(a) Nếu $P$ không nằm trên $\Gamma$ thì $\ell_A$, $\ell_B$, $\ell_C$ cùng đi qua một điểm $P^*$. Điểm này không nằm trên đường thẳng chứa cạnh nào và không nằm trên $\Gamma$, và $(P^*)^* = P$.

(b) Nếu $P$ nằm trên $\Gamma$ thì $\ell_A$, $\ell_B$, $\ell_C$ song song với nhau.
:::

Điểm $P^*$ được gọi là **điểm liên hợp đẳng giác** của $P$. @fig:lgt-isogonal (a) cho thấy một điểm và điểm liên hợp đẳng giác của nó.

::: figure fig:lgt-isogonal {fig=g24-lgt-isogonal width=1.0}
(a) Một điểm $P$ và điểm liên hợp đẳng giác $P^*$ của nó. Tại mỗi đỉnh, góc giữa đường thẳng đến $P$ và một cạnh bằng góc giữa đường thẳng đến $P^*$ và cạnh kia. (b) Trực tâm $H$ và tâm đường tròn ngoại tiếp $O$: đường cao kẻ từ $A$ và đường thẳng $AO$ lần lượt tạo với $AB$ và $AC$ hai góc bằng nhau.
:::

::: proof
Gọi $P_a'$, $P_b'$, $P_c'$ lần lượt là ảnh đối xứng của $P$ qua các đường thẳng $BC$, $CA$, $AB$, và gọi $P_a$, $P_b$, $P_c$ là chân các đường vuông góc tương ứng. Khi đó $P_a' = 2P_a - P$, và với hai điểm kia cũng vậy.

*Ba ảnh đối xứng đôi một khác nhau.* Nếu $P_b' = P_c'$ thì $P_b = P_c$. Điểm này nằm trên $CA$ và $AB$, nên nó là $A$, và $PA$ vuông góc với cả $CA$ và $AB$. Điều này không thể xảy ra. Với các cặp khác cũng vậy.

*Đường thẳng $\ell_A$ là đường trung trực của $P_b' P_c'$.* Viết $\mathbf{e}(\theta) = (\cos \theta, \sin \theta)$, tức là vectơ mà @lem:dan-direction ký hiệu là $P(\theta)$, và viết $P = A + r\,\mathbf{e}(t)$ với $r = \lvert AP \rvert$. Theo chứng minh của @prop:dan-reflection (a), phép đối xứng qua một đường thẳng đi qua $A$ có góc nghiêng $\mu$ biến $A + r\,\mathbf{e}(\theta)$ thành $A + r\,\mathbf{e}(2\mu - \theta)$. Với $\beta$ và $\gamma$ như trên, ta có $P_c' = A + r\,\mathbf{e}(2\beta - t)$ và $P_b' = A + r\,\mathbf{e}(2\gamma - t)$. Phép đối xứng qua $\ell_A$, với $\mu = \beta + \gamma - t$, biến $P_c'$ thành $P_b'$. Mọi điểm của trục đối xứng đều cách đều $P_c'$ và $P_b'$, nên trục này là đường trung trực của $P_b' P_c'$. Tại $B$ và $C$ cũng vậy.

*Thẳng hàng hay không.* Các vectơ $P_b' - P_a'$ và $P_c' - P_a'$ lần lượt bằng hai lần $P_b - P_a$ và $P_c - P_a$. Vậy ba ảnh đối xứng thẳng hàng khi và chỉ khi ba chân thẳng hàng, tức là khi và chỉ khi $P$ nằm trên $\Gamma$ (@thm:tcc-simson).

(a) Nếu $P$ không nằm trên $\Gamma$ thì các đường trung trực của tam giác $P_a' P_b' P_c'$ cắt nhau tại tâm đường tròn ngoại tiếp $P^*$ của tam giác này (@thm:ctr-circumcentre). Giả sử $P^*$ nằm trên đường thẳng $AB$. Nếu $P^* \ne A$ thì $\ell_A = AB$, nên $AP$ là đường đẳng giác $AC$ của $AB$, và $P$ nằm trên $AC$. Nếu $P^* = A$ thì $\ell_B = BA$, và theo cùng cách đó $P$ nằm trên $BC$. Cả hai điều đều sai, và với các đường thẳng chứa cạnh khác cũng vậy. Các đường đẳng giác của $AP^*$, $BP^*$, $CP^*$ là $AP$, $BP$, $CP$, và chúng cắt nhau tại $P$. Theo (b) áp dụng cho $P^*$, điểm này không nằm trên $\Gamma$. Vậy $(P^*)^* = P$.

(b) Nếu $P$ nằm trên $\Gamma$ thì ba ảnh đối xứng là ba điểm khác nhau của một đường thẳng $n$. Các đường trung trực của chúng vuông góc với $n$. Vì ba điểm khác nhau, các đường trung trực này đi qua ba trung điểm khác nhau trên $n$. Vậy chúng song song với nhau.
:::

Bây giờ cho $P$ nằm bên trong tam giác. Phép đối xứng qua đường phân giác biến tia $AP$ thành một tia nằm bên trong góc $BAC$, nên $\ell_A$ cắt cạnh $BC$ tại một điểm nằm bên trong cạnh này. Đoạn mở đầu của mục này và @thm:lgt-sine-ceva cho thấy $\ell_A$, $\ell_B$, $\ell_C$ cắt nhau tại một điểm nằm bên trong tam giác. Vậy $P$ không nằm trên $\Gamma$ theo (b), và $P^*$ nằm bên trong tam giác. Với tâm đường tròn nội tiếp $I$, các đường thẳng $AI$, $BI$, $CI$ là các đường phân giác, nên $I^* = I$. @exr:lgt-isogonal-parallel chứng minh lại (b) bằng góc định hướng.

::: example ex:lgt-o-h (Trực tâm và tâm đường tròn ngoại tiếp)
Gọi $O$ là tâm đường tròn ngoại tiếp của $ABC$. Chứng minh rằng đường cao kẻ từ $A$ và đường thẳng $AO$ là hai đường đẳng giác tại $A$. Từ đó suy ra rằng $H^* = O$ khi $ABC$ không có góc vuông.
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:lgt-isogonal (b), góc giữa $AB$ và đường cao bằng $90^\circ - \angle B$, và góc giữa $AO$ và $AC$ trông có vẻ cũng bằng như vậy. Chương 2 đã chứng minh điều này bằng góc định hướng.

::: proof
Gọi $h$ là đường cao kẻ từ $A$. Theo @prop:cyq-circumradius-altitude (a), phép đối xứng qua đường phân giác của góc tại $A$ biến đường thẳng $AO$ thành $h$. Vậy $AO$ là đường đẳng giác của $h$.

Bây giờ giả sử tam giác không có góc vuông. Khi đó $O$ không nằm trên đường thẳng chứa cạnh nào (@cor:cir-semicircle), nên hai đường thẳng $AO$ và $BO$ chỉ cắt nhau tại $O$. Điểm $H$ không nằm trên đường thẳng chứa cạnh nào: nếu $H$ nằm trên $BC$ thì $H$ là chân $D$ của $h$. Nếu $D = B$ thì góc tại $B$ vuông (@lem:dan-foot). Nếu $D \ne B$ thì $BC = BH \perp CA$, và góc tại $C$ vuông. Các đường đẳng giác của $AH$, $BH$, $CH$ là $AO$, $BO$, $CO$, và chúng không song song. Theo @thm:lgt-isogonal, $H$ không nằm trên $\Gamma$ và $H^* = O$.
:::

Trong một tam giác vuông tại $A$, ta có $H = A$, là một đỉnh, còn $O$ là trung điểm của $BC$. Mệnh đề về các đường thẳng vẫn đúng: đường cao kẻ từ $A$ và đường trung tuyến $AO$ là hai đường đẳng giác tại $A$.

## Đường đối trung

::: definition def:lgt-symmedian (Đường đối trung) {lean="none: G24 không viết Lean; đường đối trung là một đường đẳng giác"}
Đường đẳng giác của đường trung tuyến kẻ từ $A$ được gọi là **đường đối trung** kẻ từ $A$ của tam giác $ABC$.
:::

Trọng tâm $G$ nằm bên trong tam giác, nên ba đường đối trung cắt nhau tại điểm $G^*$ nằm bên trong tam giác. Điểm này được gọi là *điểm Lemoine* của tam giác.

::: proposition prop:lgt-symmedian-ratio (Tỉ số của đường đối trung) {lean="none: G24 không viết Lean; chứng minh dùng bổ đề tỉ số hai lần"}
Đường đối trung kẻ từ $A$ cắt cạnh $BC$ tại một điểm $S$ nằm giữa $B$ và $C$, và $\lvert BS \rvert / \lvert SC \rvert = c^2 / b^2$.
:::

::: proof
Gọi $M$ là trung điểm của $BC$. Phép đối xứng qua đường phân giác biến tia $AB$ thành tia $AC$, nên nó biến tia $AM$ nằm bên trong góc $BAC$ thành một tia cũng nằm bên trong góc này. Tia đó cắt cạnh $BC$ tại một điểm $S$, với $\angle BAS = \angle MAC$ và $\angle SAC = \angle BAM$. Theo @lem:lgt-ratio và @ex:lgt-median-angles, ta có
$$ \frac{\lvert BS \rvert}{\lvert SC \rvert} = \frac{c \sin \angle MAC}{b \sin \angle BAM} = \frac{c}{b} \cdot \frac{c}{b} . $$
:::

::: proposition prop:lgt-symmedian-tangents (Đường đối trung và hai tiếp tuyến) {lean="none: G24 không viết Lean; chứng minh là một phép tính với tọa độ"}
Cho $\angle A \ne 90^\circ$. Hai tiếp tuyến của $\Gamma$ tại $B$ và $C$ cắt nhau tại một điểm $T$, và $T$ nằm trên đường đối trung kẻ từ $A$. Nếu $\angle A < 90^\circ$ thì $T$ và $A$ nằm khác phía đối với $BC$. Nếu $\angle A > 90^\circ$ thì chúng nằm cùng phía. Còn nếu $\angle A = 90^\circ$ thì hai tiếp tuyến song song với đường đối trung.
:::

@fig:lgt-symmedian cho thấy cả hai trường hợp.

::: figure fig:lgt-symmedian {fig=g24-lgt-symmedian width=1.0}
Đường trung tuyến $AM$, đường đối trung $AS$ và hai tiếp tuyến tại $B$ và $C$, cắt nhau tại điểm $T$ nằm trên đường đối trung. (a) Góc tại $A$ nhọn, và $T$ nằm phía dưới $BC$. (b) Góc tại $A$ tù, và $T$ nằm cùng phía với $A$.
:::

::: proof
Lấy hệ tọa độ có gốc tại trung điểm $M$ của $BC$, sao cho $B = (-m, 0)$ và $C = (m, 0)$, và $A = (p, q)$ với $q > 0$. Tâm $O$ nằm trên đường trung trực của $BC$, nên $O = (0, k)$. Ở đây $k \ne 0$: nếu $O$ nằm trên $BC$ thì $BC$ là một đường kính, và $\angle A = 90^\circ$ (@cor:cir-semicircle). Từ $\lvert OA \rvert^2 = \lvert OB \rvert^2$, ta được $p^2 + q^2 - 2qk = m^2$.

Các tiếp tuyến tại $B$ và $C$ lần lượt vuông góc với $OB$ và $OC$ (@thm:cir-tangent-radius). Điểm $T = (0, -m^2/k)$ nằm trên cả hai tiếp tuyến, vì $(T - B) \cdot (O - B) = m^2 - m^2 = 0$, và tại $C$ cũng vậy. Hai đường thẳng $OB$ và $OC$ không song song, nên $T$ là điểm chung duy nhất. Đường thẳng $AT$ cắt trục $x$ tại $D = (d, 0)$ với
$$ d = \frac{p m^2}{qk + m^2} , \qquad qk + m^2 = \tfrac12 (p^2 + q^2 + m^2) > 0 . $$
Khi đó $c^2 = (p + m)^2 + q^2 = 2(m^2 + qk + pm)$ và $b^2 = 2(m^2 + qk - pm)$, và ta có
$$ \frac{d + m}{m - d} = \frac{m^2 + qk + pm}{m^2 + qk - pm} = \frac{c^2}{b^2} > 0 . $$
Vậy $D$ nằm giữa $B$ và $C$ và chia $BC$ theo tỉ số $c^2 : b^2$. Theo @prop:lgt-symmedian-ratio và @prop:rax-signed-ratio, $D = S$, nên $T$ nằm trên đường thẳng $AS$.

Điểm $O$ nằm cùng phía với $A$ đối với $BC$ khi và chỉ khi $\angle A < 90^\circ$ (@thm:cir-inscribed). Vậy $k > 0$ khi $\angle A < 90^\circ$, và $k < 0$ khi $\angle A > 90^\circ$. Điểm $T$ có tung độ $-m^2/k$, trái dấu với $k$. Nếu $\angle A = 90^\circ$ thì các tiếp tuyến tại $B$ và $C$ vuông góc với đường kính $BC$. Khi đó đường trung tuyến là $AO$, nên theo @ex:lgt-o-h, đường đối trung là đường cao, cũng vuông góc với $BC$.
:::

::: check chk:lgt-isogonal
1. Cho $P$ là một điểm của đường phân giác của góc $A$, không nằm trên đường thẳng chứa cạnh nào và không nằm trên $\Gamma$. Chứng minh rằng $P^*$ cũng nằm trên đường phân giác đó.
2. Trong tam giác có các cạnh $a = 14$, $b = 15$, $c = 13$, tìm $\lvert BS \rvert$ và $\lvert SC \rvert$ với đường đối trung kẻ từ $A$.
3. Trong @prop:lgt-symmedian-tangents, vì sao $T$ khác $A$?
:::
