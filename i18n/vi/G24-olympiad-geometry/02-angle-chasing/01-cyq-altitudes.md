---
title: "Góc vuông tạo ra đường tròn"
source: content/G24-olympiad-geometry/02-angle-chasing/01-cyq-altitudes.md
source_hash: "208be1a1"
translator: agent
reviewed_by: ""
---

Phần mở đầu hỏi những bộ bốn điểm nào trong bảy điểm $A$, $B$, $C$, $D$, $E$, $F$, $H$ cùng nằm trên một đường tròn. Trước hết ta tìm sáu bộ; @exr:cyq-no-other-circle chỉ ra rằng không còn bộ nào khác. Sau đó sáu đường tròn này cho ta biết các ảnh đối xứng của $H$ nằm trên đường tròn ngoại tiếp.

Trong cả chương, $ABC$ là một tam giác với đường tròn ngoại tiếp $\Gamma$, tâm đường tròn ngoại tiếp $O$ và bán kính đường tròn ngoại tiếp $R$. Chân các đường cao kẻ từ $A$, $B$, $C$ là $D$, $E$, $F$, nằm trên các đường thẳng $BC$, $CA$, $AB$, và các đường cao cắt nhau tại [[orthocentre|trực tâm]] $H$ (@thm:ctr-orthocentre). Góc $\angle A$ của tam giác có nghĩa là $\angle BAC$, và cứ thế với các góc khác.

## Sáu đường tròn

Nếu tam giác có góc vuông tại $A$ thì các đường cao kẻ từ $B$ và $C$ là các đường thẳng $BA$ và $CA$. Vậy $E = F = H = A$, và $D$ là chân đường cao duy nhất khác $A$. Khi đó một số trong bảy điểm trùng nhau, và đường tròn đường kính $AH$ không có nghĩa. Vì lý do này, ta loại trừ góc vuông.

::: proposition prop:cyq-six-circles (Sáu đường tròn của các đường cao) {lean="none: Mathlib có các đường cao nhưng không có các tứ giác nội tiếp tạo bởi các chân đường cao"}
Cho $ABC$ là một tam giác không có góc vuông. Khi đó bảy điểm $A$, $B$, $C$, $D$, $E$, $F$, $H$ đôi một khác nhau, và mỗi bộ bốn điểm sau đây nằm trên một đường tròn:

- $B$, $C$, $E$, $F$ nằm trên đường tròn đường kính $BC$; $C$, $A$, $F$, $D$ nằm trên đường tròn đường kính $CA$; $A$, $B$, $D$, $E$ nằm trên đường tròn đường kính $AB$;
- $A$, $H$, $E$, $F$ nằm trên đường tròn đường kính $AH$; $B$, $H$, $F$, $D$ nằm trên đường tròn đường kính $BH$; $C$, $H$, $D$, $E$ nằm trên đường tròn đường kính $CH$.
:::

::: proof
Trước hết ta chỉ ra rằng các điểm đôi một khác nhau. Một chân đường cao không bao giờ là đỉnh đối diện: $D$ nằm trên đường thẳng $BC$, còn $A$ thì không. Nếu $D = B$ thì $AB \perp BC$ và góc tại $B$ là góc vuông. Vậy $D \ne B$, và cũng có $D \ne C$, nên mỗi chân đường cao khác hai đỉnh của cạnh chứa nó. Nếu $E = F$ thì điểm này nằm trên cả hai đường thẳng $CA$ và $AB$, nên nó là $A$, và khi đó $BA \perp AC$, tức là có góc vuông tại $A$. Vậy ba chân đường cao đôi một khác nhau.

Tiếp theo, $H$ không phải là một đỉnh. Nếu $H = A$ thì $A$ nằm trên đường cao kẻ từ $B$, khi đó đường cao này là đường thẳng $BA$, và $BA \perp CA$. Cuối cùng, $H$ không phải là một chân đường cao. Nếu $H = D$ thì $H$ nằm trên đường thẳng $BC$ và trên đường cao kẻ từ $B$. Đường cao này vuông góc với $CA$, còn $BC$ thì không, vì không có góc vuông tại $C$. Vậy hai đường thẳng chỉ cắt nhau tại $B$, và $H = B$, điều mà ta đã loại trừ. Lập luận tương tự dùng được cho $E$ và $F$.

Bây giờ ta xét góc vuông tại $D$. Đường thẳng $AD$ vuông góc với $BC$, $D \ne B$ và $D \ne A$, nên $\angle ADB = 90^\circ$, và theo @cor:cir-semicircle (b), điểm $D$ nằm trên đường tròn đường kính $AB$. Cũng vậy, $\angle AEB = 90^\circ$ cho thấy $E$ nằm trên đường tròn này. Ta được đường tròn đi qua $A$, $B$, $D$, $E$, và các đường tròn đường kính $BC$ và $CA$ có được theo cùng cách đó.

Với đường tròn đường kính $AH$, điểm $E$ nằm trên đường thẳng $CA$ và trên đường cao $BH$, vuông góc với $CA$. Vì $E \ne A$ và $E \ne H$, ta được $\angle AEH = 90^\circ$, và $E$ nằm trên đường tròn đường kính $AH$. Với $F$ cũng vậy. Các đường tròn đường kính $BH$ và $CH$ có được theo cùng cách đó.
:::

Chứng minh chỉ dùng các góc vuông, nên nó cũng đúng khi góc tại $A$ tù, như trong @fig:cyq-orthic (b).

Các đường tròn cho những góc định hướng bằng nhau. Đây là đẳng thức mà ta dùng nhiều nhất. Các điểm $B$, $C$, $E$, $F$ nằm trên một đường tròn. Điểm $F$ không nằm trên đường thẳng $BE$: đường thẳng này chỉ cắt đường thẳng $AB$ tại $B$, và $F \ne B$. Điểm $C$ cũng không nằm trên đường thẳng $BE$, vì $E \ne C$. Vậy @thm:dan-concyclic cho $\measuredangle EFB \equiv \measuredangle ECB$. Đường thẳng $FB$ là đường thẳng $AB$ và đường thẳng $CE$ là đường thẳng $CA$, nên
$$ \measuredangle(EF, AB) \equiv \measuredangle(CA, BC) . \qquad (1) $$
Điều này đúng cho mọi tam giác không có góc vuông, dù các chân đường cao ở vị trí nào.

## Các điểm đối xứng với trực tâm

::: theorem thm:cyq-reflect-orthocentre (Các điểm đối xứng với trực tâm) {lean="none: các điểm đối xứng với trực tâm không có trong Mathlib"}
Cho $ABC$ là một tam giác với đường tròn ngoại tiếp $\Gamma$ và trực tâm $H$.

(a) Các ảnh đối xứng $H_a$, $H_b$, $H_c$ của $H$ qua các đường thẳng $BC$, $CA$, $AB$ nằm trên $\Gamma$.

(b) Gọi $M$ là trung điểm của $BC$. Ảnh đối xứng $H'$ của $H$ qua điểm $M$ nằm trên $\Gamma$, và $AH'$ là một đường kính của $\Gamma$. Điều tương tự đúng với các trung điểm của $CA$ và $AB$.
:::

@fig:cyq-reflect cho thấy các điểm $H_a$, $H_b$, $H_c$ và $H'$ trên đường tròn ngoại tiếp.

::: figure fig:cyq-reflect {fig=g24-cyq-reflect width=0.55}
Các ảnh đối xứng $H_a$, $H_b$, $H_c$ của $H$ qua các đường thẳng chứa cạnh, và ảnh đối xứng $H'$ của $H$ qua trung điểm $M$ của $BC$, nằm trên đường tròn ngoại tiếp. Điểm $H'$ là điểm xuyên tâm đối của $A$. Đường tròn nét đứt $BHC$ có bán kính $R$ (@exr:dan-altitudes).
:::

::: proof
*Tam giác vuông.* Giả sử góc tại $A$ là góc vuông, khi đó $H = A$. Ảnh đối xứng của $A$ qua các đường thẳng $AB$ và $CA$ là chính $A$. Ảnh đối xứng $A_1$ của $A$ qua đường thẳng $BC$ có $\lvert BA_1 \rvert = \lvert BA \rvert$ và $\lvert CA_1 \rvert = \lvert CA \rvert$, nên hai tam giác $BA_1C$ và $BAC$ bằng nhau theo trường hợp c.c.c (@thm:cgr-sss), và $\angle BA_1C = 90^\circ$. Theo @cor:cir-semicircle (b), $A_1$ nằm trên đường tròn đường kính $BC$, tức là $\Gamma$. Ảnh đối xứng của $A$ qua trung điểm của $AB$ là $B$, và qua trung điểm của $CA$ là $C$. Trung điểm $M$ của cạnh huyền là tâm của $\Gamma$, nên ảnh đối xứng của $A$ qua $M$ là điểm xuyên tâm đối của $A$ trên $\Gamma$. Góc vuông tại $B$ hoặc tại $C$ được xét như vậy với các tên khác. Từ đây tam giác không có góc vuông, và ta dùng được @prop:cyq-six-circles.

*Phần (a).* Các ảnh đối xứng được vẽ trong @fig:cyq-reflect. Với $H_a$, khẳng định này là @ex:dan-reflected-orthocentre. Chứng minh ở đó dùng @ex:dan-orthocentre, $\measuredangle BHC \equiv \measuredangle CAB$, và sự đổi dấu qua một phép đối xứng trục (@prop:dan-reflection). Với các ảnh qua $CA$ và $AB$ ta làm theo cùng cách đó. Ta lưu ý rằng $H$ không nằm trên đường thẳng $BC$: nếu không thì $H$ nằm trên đường thẳng $BC$ và trên đường cao kẻ từ $A$, nên $H = D$, điều mà @prop:cyq-six-circles loại trừ.

*Phần (b).* Các điểm $B$, $H$, $C$ không thẳng hàng, như ta đã thấy. Điểm $H'$ không nằm trên đường thẳng $BH$. Nếu không, trung điểm $M$ của $HH'$ sẽ nằm trên đường thẳng $BH$, và đường thẳng này sẽ là $BC$. Vậy $B$, $H$, $C$, $H'$ tạo thành một tứ giác có hai đường chéo $BC$ và $HH'$ cắt nhau tại trung điểm $M$ của mỗi đường. Theo @thm:pgm-tests (c), đó là một hình bình hành, nên $BH' \parallel HC$. Vì $HC \perp AB$, ta cũng có $BH' \perp AB$ (@prop:dan-laws). Ở đây $H' \ne B$, vì nếu không thì $H = C$. Cũng có $H' \ne A$, vì đường thẳng $BH'$ vuông góc với $AB$ nên nó không phải là đường thẳng $BA$. Vậy $\angle ABH' = 90^\circ$, và cũng có $\angle ACH' = 90^\circ$. Theo @cor:cir-semicircle (b), $B$ và $C$ nằm trên đường tròn đường kính $AH'$. Đường tròn này đi qua $A$, $B$ và $C$, nên nó là $\Gamma$ theo @prop:cir-three-points. Do đó $H'$ nằm trên $\Gamma$ và $AH'$ là một đường kính.
:::

## Tam giác trực tâm

Các chân đường cao $D$, $E$, $F$ là ba đỉnh của một tam giác, nhưng điều này cần chứng minh: ba điểm nằm trên ba đường thẳng chứa cạnh có thể thẳng hàng. Ta tính góc định hướng tại $D$. Giả sử tam giác không có góc vuông. Các điểm $C$, $D$, $H$, $E$ nằm trên một đường tròn. Đường thẳng $EH$ là đường thẳng $BE$, và nó chỉ cắt đường thẳng $BC$ tại $B$, nên cả $D$ lẫn $C$ đều không nằm trên nó. Vậy @thm:dan-concyclic cho
$$ \measuredangle EDH \equiv \measuredangle ECH = \measuredangle(CA, CF) \equiv \measuredangle(CA, AB) + \measuredangle(AB, CF) \equiv \measuredangle CAB + 90^\circ . $$
Theo cùng cách đó, đường tròn đi qua $B$, $D$, $H$, $F$, với dây cung $HF$ nằm trên đường thẳng $CF$, cho $\measuredangle HDF \equiv \measuredangle HBF = \measuredangle(BE, AB) \equiv 90^\circ + \measuredangle CAB$. Do đó
$$ \measuredangle EDH \equiv \measuredangle HDF \qquad (2) $$
và $\measuredangle EDF \equiv \measuredangle EDH + \measuredangle HDF \equiv 2 \measuredangle CAB$. Nếu $D$, $E$, $F$ thẳng hàng thì $2\measuredangle CAB \equiv 0$ (@cor:dan-collinear). Theo @prop:dan-signed, góc định hướng $\measuredangle CAB$ bằng $\angle A$ hoặc $-\angle A$, sai khác một bội của $180^\circ$, nên $2\angle A$ sẽ là một bội của $180^\circ$, và $\angle A = 90^\circ$. Trường hợp này đã bị loại trừ.

::: definition def:cyq-orthic (Tam giác trực tâm) {lean="none: Mathlib có chân các đường cao nhưng không có tên cho tam giác của chúng"}
Cho $ABC$ là một tam giác không có góc vuông, và gọi $D$, $E$, $F$ là chân các đường cao kẻ từ $A$, $B$, $C$. Tam giác $DEF$, tạo bởi ba chân đường cao, là **tam giác trực tâm** của $ABC$.
:::

Đẳng thức (2) nói rằng đường thẳng $AD$ tạo với $DE$ và với $DF$ những góc định hướng bằng nhau. Để chuyển sang các góc thông thường, ta cần một tính chất của hai đường thẳng vuông góc.

::: lemma lem:cyq-bisector (Đường nào trong hai đường phân giác) {lean="none: một tính chất về vị trí của hai đường thẳng, chứng minh bằng tọa độ"}
Cho $\ell$ và $\ell'$ là hai đường thẳng vuông góc với nhau, cắt nhau tại $D$. Cho $E$ và $F$ là hai điểm không nằm trên đường nào trong hai đường thẳng đó, với $\measuredangle(DE, \ell) \equiv \measuredangle(\ell, DF)$. Khi đó có đúng một trong hai đường thẳng sao cho $E$ và $F$ nằm khác phía đối với nó. Đường thẳng ấy chứa tia phân giác của góc $\angle EDF$, còn đường thẳng kia vuông góc với tia phân giác này.
:::

::: proof
Lấy hệ tọa độ có gốc tại $D$, với $\ell$ là trục $y$ và $\ell'$ là trục $x$. Đặt $E = (x, y)$, với $x \ne 0$ và $y \ne 0$. Theo @def:dan-directed-angle, góc định hướng của hai đường thẳng là hiệu các góc nghiêng của chúng. Đường thẳng $\ell$ có góc nghiêng $90^\circ$, nên giả thiết nói rằng góc nghiêng $\alpha$ của $DE$ và góc nghiêng $\beta$ của $DF$ thỏa mãn $\beta \equiv 180^\circ - \alpha$. Đường thẳng đi qua gốc tọa độ với góc nghiêng $180^\circ - \alpha$ là ảnh đối xứng của $DE$ qua trục $y$, và nó đi qua $(-x, y)$. Vậy $F = t(-x, y)$ với một số $t \ne 0$.

Nếu $t > 0$ thì $E$ và $F$ nằm cùng phía đối với trục $x$ và khác phía đối với trục $y$. Các vectơ đơn vị dọc theo $DE$ và $DF$ là $(x, y)/s$ và $(-x, y)/s$ với $s = \sqrt{x^2 + y^2}$. Tổng $(0, 2y)/s$ của chúng có hướng dọc theo $\ell$. Tổng của hai vectơ đơn vị không đối nhau chia đôi góc giữa chúng. Vậy $\ell$ chứa tia phân giác của $\angle EDF$, và $\ell'$ vuông góc với tia này. Nếu $t < 0$ thì hai trục đổi vai trò cho nhau. Khi đó $E$ và $F$ nằm khác phía đối với trục $x$ và cùng phía đối với trục $y$. Tổng của các vectơ đơn vị là $(2x, 0)/s$, và $\ell'$ chứa tia phân giác.
:::

Đường thẳng vuông góc với tia phân giác của một góc tại đỉnh của góc đó là đường phân giác ngoài của góc. Bây giờ ta nói được các đường cao đóng vai trò gì trong tam giác trực tâm.

::: theorem thm:cyq-orthic-incentre (Tâm đường tròn nội tiếp của tam giác trực tâm) {lean="none: Mathlib có tâm đường tròn nội tiếp nhưng không có tam giác trực tâm"}
Cho $ABC$ là một tam giác với trực tâm $H$ và tam giác trực tâm $DEF$.

(a) Nếu ba góc của $ABC$ đều nhọn thì $H$ là tâm đường tròn nội tiếp của $DEF$.

(b) Nếu góc tại $A$ tù thì $A$ là tâm đường tròn nội tiếp của $DEF$. Điểm $H$ là điểm chung của tia phân giác của $\angle EDF$ và các đường phân giác ngoài tại $E$ và $F$ của tam giác $DEF$.
:::

::: figure fig:cyq-orthic {fig=g24-cyq-orthic width=0.95}
Tam giác trực tâm $DEF$. (a) Trong tam giác nhọn, các đường cao chia đôi các góc của $DEF$. (b) Khi góc tại $A$ tù, các đường thẳng $AD$, $AE$, $AF$ chia đôi các góc đó, và $H$ nằm bên ngoài $DEF$.
:::

::: proof
Tam giác không có góc vuông, nên tam giác trực tâm tồn tại. Đẳng thức (2) có nghĩa là $\measuredangle(DE, AD) \equiv \measuredangle(AD, DF)$, vì đường thẳng $DH$ là đường thẳng $AD$. Các đường thẳng $AD$ và $BC$ vuông góc với nhau tại $D$, và $E$, $F$ không nằm trên đường nào trong hai đường đó. Chẳng hạn, nếu $E$ nằm trên $BC$ thì $E = C$, còn nếu $E$ nằm trên $AD$ thì $E = A$. Vậy @lem:cyq-bisector áp dụng được tại $D$. Bổ đề cũng áp dụng được tại $E$ với các đường thẳng $BE$ và $CA$, và tại $F$ với các đường thẳng $CF$ và $AB$.

*Vị trí.* Theo @lem:dan-foot (a), nếu các góc tại $B$ và $C$ nhọn thì $D$ nằm giữa $B$ và $C$. Theo @lem:dan-foot (b) cho chân đường cao $E$ trên đường thẳng $CA$, nếu góc tại $A$ tù thì $A$ nằm giữa $C$ và $E$.

*(a)* Cả ba chân đường cao đều nằm bên trong các cạnh. Vậy $E$ và $F$ nằm cùng phía với $A$ đối với $BC$, vì các đoạn thẳng $AE$ và $AF$ không cắt đường thẳng $BC$. Theo @lem:cyq-bisector, đường thẳng $AD$ chứa tia phân giác của $\angle EDF$. Theo cùng cách đó, $BE$ chứa tia phân giác của $\angle FED$ và $CF$ chứa tia phân giác của $\angle DFE$. Các tia phân giác của $DEF$ cắt nhau tại tâm đường tròn nội tiếp của nó (@thm:ctr-incentre), nên tâm này nằm trên các đường thẳng $AD$ và $BE$. Hai đường thẳng này chỉ cắt nhau tại $H$, nên $H$ là tâm đường tròn nội tiếp.

*(b)* Bây giờ $D$ nằm giữa $B$ và $C$, $A$ nằm giữa $C$ và $E$, và cũng theo bổ đề ấy $A$ nằm giữa $B$ và $F$. Tại $D$: các điểm $E$ và $F$ nằm trên các tia $CA$ và $BA$, ở phía bên kia $A$, nên chúng nằm cùng phía với $A$ đối với $BC$. Vậy $AD$ chứa tia phân giác của $\angle EDF$, và $H$ nằm trên $AD$. Tại $E$: điểm $F$ nằm khác phía với $B$ đối với đường thẳng $CA$, vì đoạn thẳng $BF$ chứa điểm $A$ của đường thẳng đó. Điểm $D$ nằm cùng phía với $B$, vì đoạn thẳng $BD$ là một phần của $BC$ và không chứa $C$. Vậy $D$ và $F$ nằm khác phía đối với $CA$, nên $CA$ chứa tia phân giác của $\angle FED$, còn $BE$ là đường phân giác ngoài. Theo cùng cách đó, tại $F$ đường thẳng $AB$ chứa tia phân giác và $CF$ là đường phân giác ngoài. Các đường phân giác $AD$, $CA$, $AB$ của $DEF$ cắt nhau tại $A$, nên $A$ là tâm đường tròn nội tiếp. Điểm $H$ nằm trên $AD$, $BE$ và $CF$, và điều này chứng minh khẳng định cuối.
:::

Góc tù tại $B$ hoặc tại $C$ được xét như vậy với các tên khác: đỉnh của góc tù là tâm đường tròn nội tiếp của $DEF$.

::: check chk:cyq-altitudes
1. Những đường tròn nào trong sáu đường tròn của @prop:cyq-six-circles đi qua chân đường cao $E$?
2. Tam giác $ABC$ nhọn và $\angle A = 50^\circ$. Tìm $\angle BHC$ và $\angle BH_aC$.
3. Trong chứng minh của @ex:dan-reflected-orthocentre, chỗ nào dùng điều kiện $H$ không nằm trên đường thẳng $BC$?
4. Trong tam giác nhọn có $\angle A = 50^\circ$, $\angle B = 60^\circ$, $\angle C = 70^\circ$, hãy dùng (1) để tìm góc $\angle AFE$. Bạn cần tính chất nào về vị trí?
:::
