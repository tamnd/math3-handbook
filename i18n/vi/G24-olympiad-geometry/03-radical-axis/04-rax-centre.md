---
title: "Tâm đẳng phương"
source: content/G24-olympiad-geometry/03-radical-axis/04-rax-centre.md
source_hash: "977a09a4"
translator: agent
reviewed_by: ""
---

Trong bài toán mở đầu, mỗi dây cung chung nằm trên một trục đẳng phương theo @thm:rax-radical-axis (b). Một điểm nằm trên hai trong ba đường thẳng này có cùng phương tích đối với cả ba đường tròn, nên nó cũng nằm trên đường thẳng thứ ba.

## Ba đường tròn

::: theorem thm:rax-radical-centre (Tâm đẳng phương) {lean="none: G24 không viết Lean; trục đẳng phương không có trong Mathlib"}
Cho ba đường tròn có ba tâm khác nhau.

(a) Nếu ba tâm không thẳng hàng thì ba trục đẳng phương cắt nhau tại một điểm, và điểm này có cùng phương tích đối với ba đường tròn.

(b) Nếu ba tâm thẳng hàng thì ba trục đẳng phương song song với nhau, hoặc trùng nhau.
:::

::: proof
Viết $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ cho ba đường tròn, $O_1$, $O_2$, $O_3$ cho ba tâm, và $\ell_{ij}$ cho trục đẳng phương của $\Gamma_i$ và $\Gamma_j$. Theo @thm:rax-radical-axis (a), $\ell_{ij}$ là một đường thẳng vuông góc với $O_i O_j$.

(a) Nếu $\ell_{12}$ và $\ell_{13}$ song song hoặc trùng nhau thì cả $O_1 O_2$ và $O_1 O_3$ đều vuông góc với $\ell_{13}$ (@cor:pll-perp-to-parallel). Hai đường thẳng khác nhau đi qua $O_1$ không thể cùng vuông góc với một đường thẳng. Vậy $\ell_{12}$ và $\ell_{13}$ cắt nhau tại một điểm $R$. Khi đó $\operatorname{pow}(R, \Gamma_1) = \operatorname{pow}(R, \Gamma_2)$ và $\operatorname{pow}(R, \Gamma_1) = \operatorname{pow}(R, \Gamma_3)$, nên $R$ cũng nằm trên $\ell_{23}$.

(b) Ba trục cùng vuông góc với một đường thẳng, là đường thẳng chứa ba tâm, nên hai trục bất kỳ song song hoặc trùng nhau. Nếu hai trong ba trục có một điểm chung thì lập luận của (a) cho thấy điểm đó nằm trên trục thứ ba. Khi đó cả ba trục là đường thẳng đi qua điểm này và vuông góc với đường thẳng chứa ba tâm.
:::

::: definition def:rax-radical-centre (Tâm đẳng phương) {lean="none: G24 không viết Lean"}
Điểm chung của ba trục đẳng phương trong @thm:rax-radical-centre (a) là **tâm đẳng phương** của ba đường tròn.
:::

Điều này trả lời bài toán mở đầu. Ba đường thẳng chứa ba dây cung chung cùng đi qua tâm đẳng phương $R$, hoặc song song với nhau, hoặc trùng nhau. Nếu $R$ nằm bên ngoài các đường tròn thì các đoạn tiếp tuyến kẻ từ $R$ có cùng độ dài $\sqrt{\operatorname{pow}(R, \Gamma_i)}$, như trong @fig:rax-opening.

## Trực tâm là một tâm đẳng phương

::: example ex:rax-orthocentre (Các đường cao và ba đường tròn)
Cho $ABC$ là một tam giác với $D$, $E$, $F$ là chân các đường cao kẻ từ $A$, $B$, $C$. Dùng trục đẳng phương, chứng minh rằng các đường cao cắt nhau tại một điểm $H$, và
$$ \overline{HA} \cdot \overline{HD} = \overline{HB} \cdot \overline{HE} = \overline{HC} \cdot \overline{HF} . $$
:::

*Từ hình vẽ đến ý tưởng.* Hãy vẽ các đường tròn đường kính $BC$ và $CA$ (@fig:rax-orthocentre). Cả hai đi qua $C$, và cả hai đi qua $F$, vì $\angle BFC$ và $\angle AFC$ là góc vuông. Vậy dây cung chung của chúng là đường cao $CF$, và các đường cao là các trục đẳng phương.

::: figure fig:rax-orthocentre {fig=g24-rax-orthocentre width=0.55}
Các đường tròn đường kính $BC$, $CA$, $AB$. Cứ hai đường tròn thì cắt nhau tại một đỉnh và tại chân của một đường cao. Vậy các đường cao là các trục đẳng phương của chúng, và trực tâm $H$ là tâm đẳng phương của chúng.
:::

::: proof
Gọi $\omega_a$, $\omega_b$, $\omega_c$ là các đường tròn đường kính $BC$, $CA$, $AB$, có tâm $M_a$, $M_b$, $M_c$ là trung điểm của các cạnh. Theo @thm:pgm-midpoint, $M_a M_b \parallel AB$, $M_b M_c \parallel BC$ và $M_c M_a \parallel CA$, nên ba tâm không thẳng hàng.

Điểm $C$ có phương tích $0$ đối với $\omega_a$ và $\omega_b$, nên nó nằm trên trục đẳng phương của hai đường tròn này. Trục đó vuông góc với $M_a M_b$ (@thm:rax-radical-axis (a)), nên vuông góc với $AB$. Vậy trục đó là đường cao kẻ từ $C$, và theo cùng cách đó, hai trục còn lại là các đường cao kẻ từ $A$ và $B$. Theo @thm:rax-radical-centre (a), ba đường cao cắt nhau tại một điểm $H$, là tâm đẳng phương.

Chân đường cao $D$ nằm trên $\omega_b$ theo @cor:cir-semicircle (b), hoặc vì $D = C$. Vì $D$ nằm trên đường thẳng $BC$ còn $A$ thì không, ta có $D \ne A$, và đường thẳng $AD$ cắt $\omega_b$ tại $A$ và $D$. Vậy @prop:rax-power cho $\overline{HA} \cdot \overline{HD} = \operatorname{pow}(H, \omega_b)$. Theo cùng cách đó, $\overline{HB} \cdot \overline{HE} = \operatorname{pow}(H, \omega_c)$ và $\overline{HC} \cdot \overline{HF} = \operatorname{pow}(H, \omega_a)$. Ba phương tích này bằng nhau.
:::

Đây là một chứng minh thứ hai của @thm:ctr-orthocentre.

## Các đường tròn cắt nhau vuông góc

::: definition def:rax-orthogonal (Hai đường tròn trực giao) {lean="none: G24 không viết Lean"}
Hai đường tròn có tâm $O_1$ và $O_2$ được gọi là *trực giao* nếu chúng có một điểm chung $X$ với $O_1 X \perp O_2 X$.
:::

::: proposition prop:rax-orthogonal (Tiêu chuẩn để hai đường tròn trực giao) {lean="none: G24 không viết Lean"}
Cho $\Gamma_1$ và $\Gamma_2$ là hai đường tròn có tâm $O_1$, $O_2$ và bán kính $\rho_1$, $\rho_2$. Chúng trực giao khi và chỉ khi
$$ \lvert O_1 O_2 \rvert^2 = \rho_1^2 + \rho_2^2 , \quad \text{tức là} \quad \operatorname{pow}(O_1, \Gamma_2) = \rho_1^2 . $$
Khi đó hai bán kính vuông góc với nhau tại mọi điểm chung, và tiếp tuyến của $\Gamma_1$ tại một điểm chung đi qua $O_2$.
:::

::: proof
Nếu $X$ là một điểm chung với $O_1 X \perp O_2 X$ thì @thm:pyt-similar trong tam giác $O_1 X O_2$ cho đẳng thức. Ngược lại, đặt $d = \lvert O_1 O_2 \rvert$ với $d^2 = \rho_1^2 + \rho_2^2$. Vì $2\rho_1\rho_2 > 0$, ta được $(\rho_1 - \rho_2)^2 < d^2 < (\rho_1 + \rho_2)^2$. Theo @prop:cns-two-circles (a), hai đường tròn có hai điểm chung. Tại mỗi điểm chung, chẳng hạn $X$, ta có $\lvert O_1 X \rvert^2 + \lvert O_2 X \rvert^2 = d^2$, và @thm:pyt-converse cho một góc vuông tại $X$. Vậy $XO_2$ vuông góc với bán kính $O_1 X$ tại $X$, và nó là tiếp tuyến tại $X$ theo @thm:cir-tangent-radius (a).
:::

::: corollary cor:rax-orthogonal-three (Đường tròn trực giao với ba đường tròn) {lean="none: G24 không viết Lean"}
Cho ba đường tròn có tâm không thẳng hàng, và gọi $R$ là tâm đẳng phương của chúng, với phương tích chung $p$. Một đường tròn trực giao với cả ba đường tròn tồn tại khi và chỉ khi $p > 0$, tức là khi $R$ nằm bên ngoài ba đường tròn. Khi đó đường tròn này là duy nhất: nó có tâm $R$ và bán kính $\sqrt{p}$.
:::

::: proof
Theo @prop:rax-orthogonal, với đường tròn mới là đường tròn thứ nhất, một đường tròn có tâm $Q$ và bán kính $\sigma$ trực giao với $\Gamma_i$ khi và chỉ khi $\operatorname{pow}(Q, \Gamma_i) = \sigma^2$. Nếu điều này đúng với $i = 1, 2, 3$ thì $Q$ có phương tích bằng nhau đối với ba đường tròn, nên $Q = R$, và $\sigma^2 = p$, điều này cần $p > 0$. Ngược lại, nếu $p > 0$ thì đường tròn có tâm $R$ và bán kính $\sqrt{p}$ thỏa mãn ba đẳng thức.
:::

@fig:rax-orthogonal cho thấy đường tròn này.

::: figure fig:rax-orthogonal {fig=g24-rax-orthogonal width=0.55}
Ba đường tròn, với tâm đẳng phương $R$ nằm bên ngoài chúng. Đường tròn nét đứt tâm $R$ đi qua các tiếp điểm của sáu tiếp tuyến kẻ từ $R$, và nó cắt vuông góc mỗi đường tròn.
:::

::: check chk:rax-centre
1. Trong tam giác có $B = (0, 0)$, $C = (14, 0)$, $A = (5, 12)$, trực tâm là $H = (5, 15/4)$. Tính $\overline{HA} \cdot \overline{HD}$, rồi từ đó tính $\overline{HB} \cdot \overline{HE}$ mà không tìm $E$.
2. Ba đường tròn có tâm nằm trên một đường thẳng. Khi nào chúng có tâm đẳng phương?
3. Hai đường tròn $x^2 + y^2 = 9$ và $(x - 5)^2 + y^2 = 16$ có trực giao không? Những đường thẳng nào đi qua $(5, 0)$ là tiếp tuyến của đường tròn thứ nhất?
:::
