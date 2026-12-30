---
title: "Các bài toán Olympic"
source: content/G24-olympiad-geometry/10-circle-inversion/06-ivc-olympiad.md
source_hash: "84bb1a5a"
translator: agent
reviewed_by: ""
---

Hãy chọn tâm nghịch đảo tại một điểm mà nhiều đường tròn cùng đi qua. Khi đó các đường tròn này trở thành đường thẳng, và câu hỏi thường trở thành một câu hỏi về một tam giác.

## IMO 1996, Bài 2

::: example ex:ivc-imo1996 (IMO 1996, Bài 2)
Cho $P$ là một điểm nằm bên trong tam giác $ABC$ với $\angle APB - \angle ACB = \angle APC - \angle ABC$. Gọi $D$ và $E$ lần lượt là tâm đường tròn nội tiếp của các tam giác $APB$ và $APC$. Chỉ ra rằng $AP$, $BD$ và $CE$ cùng đi qua một điểm [@imo1996].
:::

*Từ hình vẽ đến ý tưởng.* Các góc tại $P$ và tại các đỉnh nằm trong những tam giác có chung đỉnh $A$. Theo @lem:ivc-similar (b), một phép nghịch đảo có tâm $A$ biến mỗi góc trong hai góc $APB$ và $ACB$ thành một góc tại $B'$. Hiệu của chúng trở thành một góc của tam giác $P'B'C'$ (@fig:ivc-imo1996).

::: figure fig:ivc-imo1996 {fig=g24-ivc-imo1996 width=0.97}
(a) Điểm $P$ và ba đường thẳng đi qua $U$. (b) Sau một phép nghịch đảo có tâm $A$, tam giác $P'B'C'$ có hai cạnh bằng nhau.
:::

::: proof
Xét phép nghịch đảo có tâm $A$ và bán kính $k$ tùy ý. Áp dụng @lem:ivc-similar (b) cho các cặp $P, B$ và $C, B$, ta được $\measuredangle P'B'A \equiv \measuredangle APB$ và $\measuredangle AB'C' \equiv -\measuredangle ACB$. Vậy theo các quy tắc của @prop:dan-laws,
$$ \measuredangle P'B'C' \equiv \measuredangle APB - \measuredangle ACB , \qquad \measuredangle B'C'P' \equiv \measuredangle ABC - \measuredangle APC , $$
trong đó hệ thức thứ hai được chứng minh tương tự.

Giả sử $A$, $B$, $C$ chạy theo chiều kim đồng hồ; trong trường hợp còn lại, chỉ cần đổi mọi dấu. Điểm $P$ nằm ở phía chứa $C$ của $AB$, nên $A, B, P$ chạy theo chiều kim đồng hồ theo @lem:dan-orientation (b). Theo phần (a) của bổ đề đó, $A, P, B$ và $A, C, B$ chạy ngược chiều kim đồng hồ. Tương tự, $P$ nằm ở phía chứa $B$ của $AC$, và $A, P, C$ chạy theo chiều kim đồng hồ như $A, B, C$. Vậy theo @prop:dan-signed,
$$ \measuredangle P'B'C' \equiv \angle ACB - \angle APB , \qquad \measuredangle B'C'P' \equiv \angle ABC - \angle APC . $$
Theo giả thiết, hai vế phải bằng nhau.

Ba điểm $P'$, $B'$, $C'$ không thẳng hàng. Thật vậy, giả sử chúng thẳng hàng. Khi đó $P$ nằm trên đường tròn ngoại tiếp $\Gamma$, theo @thm:ivc-line-circle (b). Nhưng tia $AP$ cắt cạnh $BC$ tại một điểm $X$ nằm bên trong cạnh này, với $P$ nằm giữa $A$ và $X$. Đường thẳng $AX$ cắt lại $\Gamma$ tại $Y$, và $X$ nằm giữa $A$ và $Y$ theo @lem:cir-inside, vì $X$ nằm bên trong $\Gamma$. Vậy $P$ nằm giữa $A$ và $Y$, và $P$ không nằm trên $\Gamma$, mâu thuẫn. Bây giờ theo @prop:dan-isosceles, ta có $\lvert P'B' \rvert = \lvert P'C' \rvert$.

Theo @eq:ivc-distance, đẳng thức này có nghĩa là $\lvert PB \rvert / (\lvert AP \rvert \lvert AB \rvert) = \lvert PC \rvert / (\lvert AP \rvert \lvert AC \rvert)$, nên $\lvert AB \rvert / \lvert BP \rvert = \lvert AC \rvert / \lvert CP \rvert$. Đường thẳng $BD$ là đường phân giác của góc $ABP$, và cắt $AP$ tại một điểm $U$ với $\lvert AU \rvert / \lvert UP \rvert = \lvert AB \rvert / \lvert BP \rvert$, theo @thm:smr-angle-bisector. Tương tự, $CE$ cắt $AP$ tại một điểm $V$ với $\lvert AV \rvert / \lvert VP \rvert = \lvert AC \rvert / \lvert CP \rvert$. Hai tỉ số này bằng nhau, nên $U = V$.
:::

Chứng minh dùng vị trí của $P$ hai lần: để xác định chiều của các bộ ba, và để bảo đảm rằng $P$ không nằm trên $\Gamma$.

## IMO 2015, Bài 3

::: example ex:ivc-imo2015 (IMO 2015, Bài 3)
Cho tam giác nhọn $ABC$ với $AB > AC$, có đường tròn ngoại tiếp $\Gamma$, trực tâm $H$, và chân $F$ của đường cao kẻ từ $A$. Gọi $M$ là trung điểm của $BC$. Gọi $Q$ là điểm trên $\Gamma$ với $\angle HQA = 90^\circ$, và $K$ là điểm trên $\Gamma$ với $\angle HKQ = 90^\circ$. Giả sử các điểm $A$, $B$, $C$, $K$, $Q$ đôi một khác nhau và nằm trên $\Gamma$ theo thứ tự này. Chứng minh rằng hai đường tròn $KQH$ và $FKM$ tiếp xúc với nhau [@imo2015].
:::

*Từ hình vẽ đến ý tưởng.* Hai góc vuông tại $Q$ và $K$ cho thấy có hai đường tròn đi qua $H$, với các đường kính $HA$ và $HQ$. Một phép nghịch đảo có tâm $H$ biến chúng thành đường thẳng. Với bán kính thích hợp, và sau đó thêm một phép quay nửa vòng, nó còn biến $A$ thành $F$ và biến $\Gamma$ thành đường tròn chín điểm.

::: proof
*Phép biến hình.* Tam giác này nhọn, nên $H$ nằm bên trong tam giác và nằm giữa $A$ và $F$. Theo @thm:cyq-reflect-orthocentre (a), ảnh đối xứng $H_a$ của $H$ qua $BC$ nằm trên $\Gamma$, và $\lvert HH_a \rvert = 2\lvert HF \rvert$. Vậy theo @prop:rax-power, $\operatorname{pow}(H, \Gamma) = -2\lvert HA \rvert \lvert HF \rvert$. Trong chứng minh này, gọi $\Phi$ là phép biến hình có được khi thực hiện phép nghịch đảo có tâm $H$ và $k^2 = \lvert HA \rvert \lvert HF \rvert$, rồi phép quay nửa vòng quanh $H$. Cũng như trong @prop:ivc-root-bc, thực hiện $\Phi$ hai lần thì mọi điểm trở về chỗ cũ, và $\Phi$ bảo toàn sự tiếp xúc tại các điểm khác $H$. Ngoài ra $\Phi(A) = F$.

Theo @thm:ivc-line-circle (d), phép nghịch đảo biến $\Gamma$ thành ảnh của $\Gamma$ qua phép vị tự có tâm $H$ và tỉ số $-\tfrac12$. Sau phép quay nửa vòng, tỉ số là $\tfrac12$. Vậy $\Phi(\Gamma)$ có tâm là trung điểm $N$ của $OH$, và có bán kính $\tfrac12 R$. Đó là đường tròn chín điểm $\nu$ của @thm:tcc-nine-point.

*Các điểm.* Đường tròn đường kính $HA$ biến thành đường thẳng đi qua $F$ và vuông góc với $HA$, theo @thm:ivc-line-circle (c). Đường thẳng này là $BC$. Vậy $\Phi(Q)$ nằm trên $\nu$ và trên $BC$, và không phải là $F = \Phi(A)$. Đường thẳng $BC$ cắt $\nu$ tại $F$ và $M$, và $F \ne M$ vì $AB \ne AC$. Vậy $\Phi(Q) = M$, và $H$, $Q$, $M$ thẳng hàng. Tương tự, đường tròn đường kính $HQ$ biến thành đường thẳng $\ell$ đi qua $M$ và vuông góc với $HM$. Vậy $K^* = \Phi(K)$ là điểm chung thứ hai của $\ell$ và $\nu$.

*Hai đường tròn.* Đường tròn $KQH$ biến thành đường thẳng đi qua $K^*$ và $M$, tức là $\ell$. Đường tròn $FKM$ biến thành một đường cong đi qua $A$, $K^*$ và $Q$. Cả $AQ$ và $\ell$ vuông góc với $HM$. Đây là hai đường thẳng khác nhau, vì $M$ nằm bên trong $\Gamma$ nên $M \ne Q$. Vậy $A$, $Q$, $K^*$ không thẳng hàng, và đường cong ấy là đường tròn $AQK^*$.

Ta chỉ ra rằng $K^*$ nằm trên đường trung trực của $AQ$. Gọi $X$ là trung điểm của $AH$. Theo @thm:tcc-nine-point, $XM$ là một đường kính của $\nu$. Vậy $XK^* \perp \ell$ theo @cor:cir-semicircle, hoặc $K^* = X$. Do đó $K^*$ nằm trên đường thẳng đi qua $X$ và song song với $HM$. Theo @thm:cyq-reflect-orthocentre (b), $O$ là trung điểm của $AH'$, với $H'$ là ảnh đối xứng của $H$ qua $M$. Vì $AB \ne AC$ nên điểm $M$ không nằm trên đường thẳng $AH$. Vậy $AHH'$ là một tam giác, và từ trung điểm của hai cạnh ta được $XO \parallel HM$. Vậy $K^*$ nằm trên đường thẳng đi qua $O$ và song song với $HM$, tức là đường trung trực của $AQ$.

Do đó tâm của đường tròn $AQK^*$ nằm trên đường thẳng đi qua $K^*$ và vuông góc với $\ell$. Theo @thm:cir-tangent-radius, $\ell$ tiếp xúc với đường tròn này tại $K^*$. Vì $\Phi$ bảo toàn sự tiếp xúc nên hai đường tròn $KQH$ và $FKM$ tiếp xúc với nhau tại $K$.
:::

Chứng minh dùng giả thiết tam giác nhọn và $AB \ne AC$, nhưng không dùng thứ tự của các điểm trên $\Gamma$.

## Khi nào không nên dùng phép nghịch đảo

Phép nghịch đảo có ích khi nhiều đường tròn cùng đi qua một điểm, hoặc khi có tích của các độ dài. Nó không có ích khi hình vẽ không có điểm nào như thế, vì khi đó mỗi đường tròn lại trở thành một đường tròn khác. Mỗi khi dùng một bổ đề, ta còn phải kiểm tra vị trí của các điểm, như ở trên. Nếu có một lời giải ngắn bằng cách biến đổi góc thì hãy dùng lời giải đó.

::: check chk:ivc-olympiad
1. Trong @ex:ivc-imo1996, chứng minh hỏng ở chỗ nào nếu điểm $P$ nằm bên ngoài tam giác?
2. Trong @ex:ivc-imo2015, vì sao $\Phi(A) = F$?
3. Trong @ex:ivc-imo2015, tìm $\Phi(B)$ và $\Phi(C)$.
:::
