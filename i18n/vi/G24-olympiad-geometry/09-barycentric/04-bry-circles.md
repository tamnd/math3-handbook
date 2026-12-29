---
title: "Đường tròn trong tọa độ trọng tâm"
source: content/G24-olympiad-geometry/09-barycentric/04-bry-circles.md
source_hash: "ccb95af3"
translator: agent
reviewed_by: ""
---

Đường thẳng có phương trình bậc $1$. Đường tròn cần phương trình bậc $2$, và ta tìm được phương trình đó từ công thức khoảng cách. Ý tưởng mới là ba số trong phương trình chính là phương tích của ba đỉnh, và ta thường biết các phương tích này từ hình vẽ.

## Phương trình của đường tròn

::: theorem thm:bry-circle (Phương trình của đường tròn) {lean="none: G24 không viết Lean; Mathlib có eq:bry-leibniz với tên EuclideanGeometry.dist_affineCombination_const_sq, nhưng không có phương trình này"}
(a) Cho đường tròn $\Gamma$, và gọi $u$, $v$, $w$ lần lượt là phương tích của $A$, $B$, $C$ đối với $\Gamma$. Với mỗi điểm $P = (x, y, z)$ viết bằng tọa độ chuẩn hóa, ta có
$$ \operatorname{pow}(P, \Gamma) = ux + vy + wz - (a^2 yz + b^2 zx + c^2 xy) . $$
Vậy một điểm $(x : y : z)$ nằm trên $\Gamma$ khi và chỉ khi
$$ -a^2 yz - b^2 zx - c^2 xy + (ux + vy + wz)(x + y + z) = 0 . $$ {#eq:bry-circle}
Ngoài bộ ba này, không có bộ ba $(u, v, w)$ nào khác để phương trình ở dạng trên là phương trình của $\Gamma$.

(b) Với mọi số $u$, $v$, $w$, các điểm thỏa mãn @eq:bry-circle tạo thành một đường tròn, hoặc chỉ là một điểm, hoặc không có điểm nào.

(c) Cho $P_1$, $P_2$, $P_3$ là ba điểm không thẳng hàng. Ba phương trình nhận được khi lần lượt thay $P_1$, $P_2$, $P_3$ vào @eq:bry-circle có đúng một nghiệm $(u, v, w)$. Nghiệm này ứng với đường tròn đi qua ba điểm.
:::

::: proof
Trước hết ta chứng minh một đồng nhất thức. Cho $P = (x, y, z)$ viết bằng tọa độ chuẩn hóa, và cho $Q$ là một điểm. Đặt $\boldsymbol\alpha = A - Q$, $\boldsymbol\beta = B - Q$, $\boldsymbol\gamma = C - Q$, khi đó $P - Q = x\boldsymbol\alpha + y\boldsymbol\beta + z\boldsymbol\gamma$. Từ $c^2 = \lvert \boldsymbol\alpha - \boldsymbol\beta \rvert^2$ ta được $2\boldsymbol\alpha \cdot \boldsymbol\beta = \lvert \boldsymbol\alpha \rvert^2 + \lvert \boldsymbol\beta \rvert^2 - c^2$, và tương tự với hai cặp còn lại. Khai triển $\lvert P - Q \rvert^2$ bằng @prop:dot-rules. Các số hạng chứa $\lvert \boldsymbol\alpha \rvert^2$ có tổng là $(x^2 + xy + xz)\lvert \boldsymbol\alpha \rvert^2 = x \lvert \boldsymbol\alpha \rvert^2$. Vậy
$$ \lvert P - Q \rvert^2 = x \lvert AQ \rvert^2 + y \lvert BQ \rvert^2 + z \lvert CQ \rvert^2 - (a^2 yz + b^2 zx + c^2 xy) . $$ {#eq:bry-leibniz}

(a) Gọi $Q$ là tâm và $\rho$ là bán kính của $\Gamma$. Trừ cả hai vế của @eq:bry-leibniz cho $\rho^2 = x\rho^2 + y\rho^2 + z\rho^2$. Theo @def:cir-power, kết quả là công thức của $\operatorname{pow}(P, \Gamma)$. Với một bộ ba có tổng $t \ne 0$, vế trái của @eq:bry-circle là $t^2 \operatorname{pow}(P, \Gamma)$, và phương tích bằng $0$ khi và chỉ khi điểm nằm trên $\Gamma$.

Đường tròn có ba điểm không thẳng hàng: hai đầu mút $X$, $Y$ của một đường kính và một điểm thứ ba $Z$, vì $\angle XZY = 90^\circ$ theo @cor:cir-semicircle. Ta chỉ ra rằng nếu $px + qy + rz = 0$ tại ba điểm không thẳng hàng thì $p = q = r = 0$. Nếu $p$, $q$, $r$ không đồng thời bằng nhau thì các điểm thỏa mãn phương trình tạo thành một đường thẳng (@prop:bry-line (a)), mà một đường thẳng không thể chứa cả ba điểm đó. Nếu $p = q = r$ thì $p = p(x + y + z) = 0$. Bây giờ giả sử $(u', v', w')$ cũng ứng với $\Gamma$. Trên $\Gamma$, cả hai phương trình đều đúng, nên hiệu của chúng, $(u - u')x + (v - v')y + (w - w')z$, bằng $0$ tại $X$, $Y$, $Z$. Do đó $(u', v', w') = (u, v, w)$.

(b) Gọi $O$ là tâm đường tròn ngoại tiếp và $R$ là bán kính đường tròn ngoại tiếp. Theo @eq:bry-leibniz với $Q = O$, ta có $a^2 yz + b^2 zx + c^2 xy = R^2 - \lvert P - O \rvert^2$. Vậy với tọa độ chuẩn hóa của $P$, vế trái của @eq:bry-circle là $F(P) = \lvert P - O \rvert^2 - R^2 + L(P)$, trong đó $L(P) = ux + vy + wz$. Như trong chứng minh của @prop:bry-line (a), $L(P) = \mathbf{n} \cdot (P - O) + k$ với một vectơ $\mathbf{n}$ và một số $k$ nào đó. Với $Q = O - \tfrac12 \mathbf{n}$, từ @prop:dot-rules ta được $F(P) = \lvert P - Q \rvert^2 - m$, trong đó $m = R^2 + \tfrac14 \lvert \mathbf{n} \rvert^2 - k$ là một số. Nếu $m > 0$ thì các điểm tạo thành đường tròn có tâm $Q$ và bán kính $\sqrt m$. Nếu $m = 0$ thì chỉ có điểm $Q$, và nếu $m < 0$ thì không có điểm nào.

(c) Theo @prop:cir-three-points, có đúng một đường tròn đi qua $P_1$, $P_2$, $P_3$. Theo (a), các phương tích của $A$, $B$, $C$ đối với đường tròn này là một nghiệm. Nếu có hai nghiệm, gọi $(p, q, r)$ là hiệu của chúng. Khi đó $px + qy + rz = 0$ tại ba điểm, và theo lập luận trong (a), hiệu này là $(0, 0, 0)$.
:::

Nếu các điểm thỏa mãn @eq:bry-circle tạo thành một đường tròn thì theo (a), $u$, $v$, $w$ là phương tích của ba đỉnh.

## Ba đường tròn đặc biệt của tam giác

::: corollary cor:bry-circles-named (Ba đường tròn của tam giác) {lean="none: G24 không viết Lean; hệ quả tính ba bộ ba phương tích"}
Trong @eq:bry-circle, ba đường tròn sau đây ứng với các bộ ba $(u, v, w)$ được ghi bên cạnh.

(a) Đường tròn ngoại tiếp: $(0, 0, 0)$. Vậy đường tròn ngoại tiếp có phương trình $a^2 yz + b^2 zx + c^2 xy = 0$.

(b) Đường tròn nội tiếp: $\bigl( (s - a)^2, (s - b)^2, (s - c)^2 \bigr)$.

(c) Đường tròn chín điểm: $\bigl( \tfrac12 S_A, \tfrac12 S_B, \tfrac12 S_C \bigr)$, tức là $\tfrac14 (b^2 + c^2 - a^2)$ và hai số tương tự.
:::

::: proof
(a) Các đỉnh nằm trên đường tròn ngoại tiếp, nên phương tích của chúng bằng $0$.

(b) Gọi $E$ là tiếp điểm của đường tròn nội tiếp trên $CA$. Theo @thm:cir-tangent-radius, $IE \perp CA$. Áp dụng định lý Pythagoras (@thm:pyth-theorem) trong tam giác $AEI$ và @prop:tcc-tangent-lengths, ta được $\lvert AI \rvert^2 - r^2 = \lvert AE \rvert^2 = (s - a)^2$. Điều tương tự đúng với $B$ và $C$.

(c) Lấy $O$ làm gốc tọa độ, khi đó $\lvert A \rvert = \lvert B \rvert = \lvert C \rvert = R$. Từ $c^2 = \lvert A - B \rvert^2$ ta được $2 A \cdot B = 2R^2 - c^2$, và tương tự với hai cặp còn lại. Theo @prop:tcc-ah-om, $H = A + B + C$, và theo @thm:tcc-nine-point, đường tròn chín điểm có tâm $N = \tfrac12 (A + B + C)$ và bán kính $\tfrac12 R$. Khi đó
$$ \begin{aligned} 4 \lvert A - N \rvert^2 &= \lvert A - B - C \rvert^2 = 3R^2 - 2A \cdot B - 2A \cdot C + 2B \cdot C \\ &= R^2 + b^2 + c^2 - a^2 . \end{aligned} $$
Vậy phương tích của $A$ là $\tfrac14 (R^2 + b^2 + c^2 - a^2) - \tfrac14 R^2 = \tfrac12 S_A$.
:::

Ta không cần xét riêng tam giác vuông hoặc tam giác tù. Nếu $\angle A = 90^\circ$ thì $A$ có phương tích bằng $0$, và $A$ nằm trên đường tròn chín điểm: $A$ là chân của hai đường cao. Nếu $\angle A > 90^\circ$ thì phương tích của $A$ âm, và $A$ nằm bên trong đường tròn chín điểm.

@fig:bry-circles cho thấy ba đường tròn này.

::: figure fig:bry-circles {fig=g24-bry-circles width=0.6}
Đường tròn ngoại tiếp, đường tròn nội tiếp và đường tròn chín điểm của một tam giác. Đoạn tiếp tuyến $AE$ của đường tròn nội tiếp có độ dài $s - a$, nên phương tích của $A$ là $(s - a)^2$. Đường tròn chín điểm có màu xanh lá cây và đi qua trung điểm của các cạnh.
:::

## Trục đẳng phương

::: corollary cor:bry-radical-axis (Trục đẳng phương) {lean="none: G24 không viết Lean; trục đẳng phương không có trong Mathlib"}
Cho hai đường tròn có tâm khác nhau. Gọi phương tích của các đỉnh $A$, $B$, $C$ là $(u, v, w)$ đối với đường tròn thứ nhất, và $(u', v', w')$ đối với đường tròn thứ hai. Khi đó trục đẳng phương của hai đường tròn có phương trình
$$ (u - u')x + (v - v')y + (w - w')z = 0 , $$
và ba hệ số không đồng thời bằng nhau.
:::

::: proof
Theo @thm:bry-circle (a), hiệu hai phương tích của một điểm viết bằng tọa độ chuẩn hóa là $(u - u')x + (v - v')y + (w - w')z$. Trục đẳng phương (@def:rax-radical-axis) là tập hợp các điểm mà tại đó hiệu này bằng $0$. Nếu cả ba hệ số cùng bằng $k$ thì tập hợp này là tập rỗng hoặc là cả mặt phẳng. Nhưng theo @thm:rax-radical-axis, tập hợp này là một đường thẳng, nên trường hợp đó không xảy ra.
:::

::: example ex:bry-feet-circle (Đường tròn có đường kính là một cạnh)
Chỉ ra rằng đường tròn đường kính $BC$ ứng với $(u, v, w) = (S_A, 0, 0)$, và đường tròn này đi qua chân các đường cao kẻ từ $B$ và $C$.
:::

*Từ hình vẽ đến ý tưởng.* $B$ và $C$ nằm trên đường tròn, nên hai phương tích bằng $0$. Để tính phương tích của $A$, ta cần khoảng cách từ $A$ đến tâm $M_a$, tức là độ dài một đường trung tuyến.

::: proof
Đường tròn có tâm $M_a = (0, \tfrac12, \tfrac12)$ và bán kính $\tfrac12 a$. Theo @thm:bry-distance với vectơ dịch chuyển $(-1, \tfrac12, \tfrac12)$, $\lvert AM_a \rvert^2 = \tfrac12 b^2 + \tfrac12 c^2 - \tfrac14 a^2$. Vậy phương tích của $A$ là $\tfrac12 (b^2 + c^2 - a^2) = S_A$. Trong @sec:bry-distance, chân đường cao kẻ từ $A$ là $(0 : S_C : S_B)$, nên chân đường cao kẻ từ $B$ là $E_1 = (S_C : 0 : S_A)$, với tổng bằng $b^2$. Tại $E_1$, vế trái của @eq:bry-circle là $-b^2 S_A S_C + S_A S_C \cdot b^2 = 0$. Với chân đường cao kẻ từ $C$, ta đổi vai trò của $B$ và $C$.
:::

Kết quả này phù hợp với @cor:cir-semicircle (b), vì góc tại chân đường cao là góc vuông.

::: check chk:bry-circles
1. Tìm phương tích của trọng tâm $G$ đối với đường tròn ngoại tiếp.
2. Viết phương trình trục đẳng phương của đường tròn ngoại tiếp và đường tròn chín điểm của một tam giác không đều. Trục này có phương nào khi $b = c$?
:::
