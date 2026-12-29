---
title: "Lời giải"
source: content/G24-olympiad-geometry/03-radical-axis/solutions.md
source_hash: "8ed5e868"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rax-directed-lengths
1. $\overline{AC} = 3 - (-2) = 5$ và $\overline{CA} = -5$. Theo @lem:rax-directed-rules (b), $\overline{BD} + \overline{DA} = \overline{BA} = -3$. Ngoài ra, $r(C) = 5/(1 - 3) = -5/2$.
2. Với $P$ ở số $p$, $r(P) = p/(6 - p)$. Đẳng thức $p/(6 - p) = 2$ cho $p = 4$, giá trị $-3$ cho $p = 9$, và giá trị $-\tfrac12$ cho $p = -6$.
3. Một cái thước thứ hai cho $\varepsilon \overline{AB}$ với $\varepsilon = \pm 1$, nên dấu của $\overline{AB}$ phụ thuộc vào cái thước. Theo @lem:rax-directed-rules (c), tích của hai độ dài đại số được nhân với thừa số $\varepsilon^2 = 1$.
:::

::: answer chk:rax-power
1. $\overline{PA} \cdot \overline{PB} = \operatorname{pow}(P, \Gamma) = 9 - 25 = -16$. Vậy $\lvert PA \rvert \lvert PB \rvert = 16$ và $\lvert PB \rvert = 8$.
2. $\overline{PA} \cdot \overline{PB} = 12$ và $\overline{PC} \cdot \overline{PD} = 12$, nên bốn điểm cùng nằm trên một đường tròn theo @thm:rax-power-converse. Với $\overline{PD} = 4$, tích thứ hai là $-12 \ne 12$, nên chúng không cùng nằm trên một đường tròn.
3. Không. Điểm $P$ nằm trên trục đẳng phương, nên hai phương tích của nó đối với $\Gamma_1$ và $\Gamma_2$ bằng nhau và có cùng dấu.
:::

::: answer chk:rax-axis
1. Hai phương tích là $x^2 + y^2 - 9$ và $x^2 - 10x + 25 + y^2 - 1$. Chúng bằng nhau khi $10x = 33$, nên trục đẳng phương là đường thẳng $x = 3.3$. Hai đường tròn không cắt nhau, vì $5 > 3 + 1$ (@prop:cns-two-circles (b)).
2. $\overline{O_1 K} = (64 + 25 - 9)/16 = 5$, nên $K$ nằm trên $\Gamma_1$. Vì $8 = 5 + 3$, hai đường tròn tiếp xúc với nhau, và theo @thm:rax-radical-axis (c), điểm $K$ là tiếp điểm $T$.
3. Không. Theo @thm:rax-radical-axis (d), mọi điểm của trục đều nằm bên ngoài cả hai đường tròn. Nếu hai tâm trùng nhau thì không có điểm nào có phương tích bằng nhau.
:::

::: answer chk:rax-centre
1. $D = (5, 0)$, nên $\overline{HA} \cdot \overline{HD} = (12 - \tfrac{15}{4})(0 - \tfrac{15}{4}) = -\tfrac{495}{16}$ trên đường thẳng $x = 5$, với chiều dương hướng lên trên. Theo @ex:rax-orthocentre, cũng có $\overline{HB} \cdot \overline{HE} = -\tfrac{495}{16}$.
2. Không bao giờ có một điểm duy nhất như thế. Theo @thm:rax-radical-centre (b), ba trục song song với nhau hoặc trùng nhau. Trong trường hợp thứ hai, mọi điểm của đường thẳng này có phương tích bằng nhau đối với ba đường tròn.
3. Có, vì $5^2 = 3^2 + 4^2$ (@prop:rax-orthogonal). Các điểm chung là $(1.8, \pm 2.4)$, và các tiếp tuyến của đường tròn thứ nhất tại đó đi qua $(5, 0)$. Đó là các đường thẳng $3x + 4y = 15$ và $3x - 4y = 15$.
:::

::: answer chk:rax-coaxal
1. $\rho^2 = 25 - 4 = 21$, nên $\rho = \sqrt{21}$. Các điểm giới hạn là $(\pm 2, 0)$. Phương tích của $(2, 0)$ là $9 - 21 = -12 < 0$, nên $(2, 0)$ nằm bên trong, còn phương tích của $(-2, 0)$ là $49 - 21 = 28$.
2. Trục $\ell$ là trục $y$, $m$ là trục $x$ và $K$ là gốc tọa độ. Đường tròn có tâm $(q, 0)$ có $\rho^2 = q^2 + 9$, nên $c = q^2 - \rho^2 = -9$.
3. Điểm $K$ có phương tích $9$ đối với các đường tròn của $\mathcal{F}'$, nên $16 - \sigma^2 = 9$. Đó là đường tròn $x^2 + (y - 4)^2 = 7$.
:::

::: answer chk:rax-olympiad
1. Vì $P$ nằm giữa $A$ và $C$, $\lvert OP \rvert^2 - R^2 = \operatorname{pow}(P, \Omega) = -\lvert AP \rvert \lvert PC \rvert$ theo @prop:rax-power, và với $Q$ cũng vậy. Vậy $\lvert OP \rvert^2 = \lvert OQ \rvert^2$ khi và chỉ khi hai tích bằng nhau.
2. Chính điểm $X$, vì $M = N = X$.
3. Điểm $P$ nằm trên trục đẳng phương $XY$, nên $\overline{PC} \cdot \overline{PM} = \overline{PB} \cdot \overline{PN}$, và ta áp dụng được @thm:rax-power-converse.
:::

## Lời giải các bài tập

::: solution exr:rax-euler-four
Lấy một cái thước trên đường thẳng, với các số $a$, $b$, $c$, $d$. Tổng là $(b - a)(d - c) + (c - a)(b - d) + (d - a)(c - b)$. Khi khai triển, mỗi tích trong sáu tích $ab$, $ac$, $ad$, $bc$, $bd$, $cd$ xuất hiện một lần với mỗi dấu, nên tổng bằng $0$.
:::

::: solution exr:rax-power-numbers
Phương tích của $P$ là $13^2 - 5^2 = 144$, nên đoạn tiếp tuyến có độ dài $12$ theo @prop:rax-power. Phương tích dương, nên $P$ không nằm giữa $A$ và $B$, và $\lvert PA \rvert \lvert PB \rvert = 144$. Do đó $\lvert PB \rvert = 16$.
:::

::: solution exr:rax-incircle-power
Hai đường thẳng $AE$ và $AF$ tiếp xúc với đường tròn nội tiếp, nên $\lvert AE \rvert^2 = \operatorname{pow}(A) = \lvert AF \rvert^2$ theo @prop:rax-power. Đặt $x = \lvert AE \rvert = \lvert AF \rvert$, $y = \lvert BF \rvert = \lvert BD \rvert$ và $z = \lvert CD \rvert = \lvert CE \rvert$. Các tiếp điểm nằm trên các cạnh, nên $x + y = c$, $y + z = a$ và $z + x = b$. Cộng lại, ta được $x + y + z = s$, nên $x = s - a$, $y = s - b$, $z = s - c$. Với $a = 14$, $b = 15$, $c = 13$, ta có $s = 21$, và phương tích của $A$, $B$, $C$ là $7^2 = 49$, $6^2 = 36$ và $8^2 = 64$.
:::

::: solution exr:rax-axis-equation
Hiệu của hai phương tích là $(x^2 + y^2 - 9) - (x^2 - 12x + 36 + y^2 - 4) = 12x - 41$, nên trục đẳng phương là đường thẳng $x = 41/12$. Hai đường tròn không cắt nhau, vì $6 > 3 + 2$ (@prop:cns-two-circles (b)). Điểm $K = (41/12, 0)$ có phương tích $1681/144 - 9 = 385/144$, là số dương, đúng như @thm:rax-radical-axis (d) đã nói.
:::

::: solution exr:rax-tangent-midpoints
Hai đường tròn không đồng tâm: nếu chúng đồng tâm thì khoảng cách từ tâm đến tiếp tuyến chung vừa bằng $\rho_1$ vừa bằng $\rho_2$, và hai đường tròn trùng nhau. Gọi $M$ là trung điểm của $ST$. Đường thẳng $MS$ tiếp xúc với $\Gamma_1$ tại $S$, nên @prop:rax-power cho $\operatorname{pow}(M, \Gamma_1) = \lvert MS \rvert^2$. Theo cùng cách đó, $\operatorname{pow}(M, \Gamma_2) = \lvert MT \rvert^2 = \lvert MS \rvert^2$. Vậy $M$ nằm trên trục đẳng phương, và mọi trung điểm như thế nằm trên cùng đường thẳng này.
:::

::: solution exr:rax-cevian-circles
Gọi $A'$ và $B'$ là chân các đường cao kẻ từ $A$ và $B$, và gọi $\omega$ và $\omega'$ là các đường tròn đường kính $AD$ và $BE$. Chân đường cao $A'$ nằm trên $BC$, nên $A' \ne A$. Điểm $A'$ nằm trên $\omega$: khi $A' \ne D$ thì theo @cor:cir-semicircle (b), còn khi $A' = D$ thì vì $D$ nằm trên $\omega$. Vậy đường thẳng $AA'$ cắt $\omega$ tại $A$ và $A'$, và $\operatorname{pow}(H, \omega) = \overline{HA} \cdot \overline{HA'}$ theo @prop:rax-power. Theo cùng cách đó, $\operatorname{pow}(H, \omega') = \overline{HB} \cdot \overline{HB'}$. Hai tích này bằng nhau theo @ex:rax-orthocentre. Hai tâm khác nhau: nếu trung điểm của $AD$ và của $BE$ trùng nhau thì $ABDE$ là một hình bình hành, và $AE \parallel BD$, nhưng hai đường thẳng này cắt nhau tại $C$. Vậy $H$ nằm trên trục đẳng phương.
:::

::: solution exr:rax-two-points-line
Hai điểm $A$ và $B$ nằm cùng phía đối với $t$, nên $P$ không nằm giữa chúng, và $\overline{PA} \cdot \overline{PB} = \lvert PA \rvert \lvert PB \rvert > 0$ (@lem:rax-directed-rules (d)). Nếu một đường tròn đi qua $A$ và $B$ tiếp xúc với $t$ tại $T$ thì @prop:rax-power, áp dụng cho hai đường thẳng $AB$ và $t$, cho $\lvert PT \rvert^2 = \lvert PA \rvert \lvert PB \rvert$. Vậy $T$ là một trong hai điểm $T_1$, $T_2$ của $t$ cách $P$ một khoảng $\sqrt{\lvert PA \rvert \lvert PB \rvert}$. Ngược lại, $T_i \ne P$ không nằm trên $AB$, nên có một đường tròn đi qua $A$, $B$, $T_i$ (@prop:cir-three-points), và nó tiếp xúc với $t$ tại $T_i$ theo @prop:rax-tangent-converse (a). Hai đường tròn tiếp xúc với $t$ tại hai điểm khác nhau, nên chúng khác nhau.
:::

::: solution exr:rax-power-difference
Theo @lem:rax-difference, điều kiện là $\delta(P) = h/(2d)$, tức là chân $F$ của đường vuông góc kẻ từ $P$ đến $O_1 O_2$ là điểm có $\overline{KF} = h/(2d)$. Các điểm $P$ như thế tạo thành đường thẳng vuông góc với $O_1 O_2$ tại điểm $F$ này, và đường thẳng đó song song hoặc trùng với trục đẳng phương. Với $P = O_2$, hiệu là $(d^2 - \rho_1^2) - (0 - \rho_2^2) = d^2 - \rho_1^2 + \rho_2^2$.
:::

::: solution exr:rax-construct-axis
*Cách dựng.* Chọn $A_1$ trên $\Gamma_1$ và $A_2$ trên $\Gamma_2$, cả hai nằm cùng phía đối với đường thẳng $O_1 O_2$, và vẽ đường trung trực $b$ của $A_1 A_2$. Chọn $S$ trên $b$, không nằm trên các đường thẳng $O_1 O_2$, $O_1 A_1$, $O_2 A_2$. Vẽ đường tròn $\Sigma$ tâm $S$ đi qua $A_1$ và $A_2$. Vẽ đường thẳng $g_1$ đi qua hai điểm chung của $\Sigma$ và $\Gamma_1$, và đường thẳng $g_2$ cho $\Sigma$ và $\Gamma_2$. Gọi $R$ là điểm chung của $g_1$ và $g_2$. Trục đẳng phương là đường thẳng đi qua $R$ và vuông góc với $O_1 O_2$.

*Chứng minh.* Luôn chọn được $S$: $b$ không phải là $O_1 O_2$, vì $A_2$ không phải là ảnh đối xứng của $A_1$ qua đường thẳng này. Đường thẳng $b$ cũng không phải là $O_1 A_1$ hay $O_2 A_2$, vì $A_1, A_2 \notin b$. Vậy $b$ gặp mỗi đường trong ba đường thẳng đó tại nhiều nhất một điểm. Hai đường tròn $\Sigma$ và $\Gamma_1$ có điểm chung $A_1$. Điểm $S$ không nằm trên $O_1 A_1$, nên $S O_1 A_1$ là một tam giác, và các bất đẳng thức tam giác của nó (@thm:iso-triangle-inequality) không xảy ra dấu bằng. Vậy theo @prop:cns-two-circles (a), hai đường tròn có hai điểm chung, và $g_1$ là trục đẳng phương của chúng theo @thm:rax-radical-axis (b). Với $g_2$ cũng vậy. Các tâm $O_1$, $O_2$, $S$ không thẳng hàng. Vậy theo @thm:rax-radical-centre (a), hai đường thẳng $g_1$, $g_2$ cắt nhau tại tâm đẳng phương $R$, và $R$ có phương tích bằng nhau đối với $\Gamma_1$ và $\Gamma_2$. Theo @thm:rax-radical-axis (a), trục đẳng phương là đường thẳng đi qua $R$ và vuông góc với $O_1 O_2$.
:::

::: solution exr:rax-equal-powers-three
Cho đường tròn nội tiếp tiếp xúc với $CA$ tại $E$ và với $AB$ tại $F$. Theo @exr:rax-incircle-power, $\lvert AE \rvert = \lvert AF \rvert = s - a$, nên đường tròn $\omega_A$ có tâm $A$ và bán kính $s - a$ đi qua $E$ và $F$. Bán kính $IE$ vuông góc với $CA$ theo @thm:cir-tangent-radius (b), nên @thm:pyt-similar cho $\lvert IA \rvert^2 = (s - a)^2 + r^2$. Do đó $\operatorname{pow}(I, \omega_A) = r^2$, và theo cùng cách đó với $\omega_B$ và $\omega_C$. Đẳng thức $\lvert IA \rvert^2 = (s - a)^2 + r^2$ nói rằng đường tròn nội tiếp và $\omega_A$ trực giao (@prop:rax-orthogonal). Theo @cor:rax-orthogonal-three, đường tròn nội tiếp là đường tròn duy nhất trực giao với cả ba đường tròn. Với tam giác có các cạnh $13$, $14$, $15$, phương tích chung là $r^2 = 16$.
:::

::: solution exr:rax-limit-points
Hiệu của hai phương tích là $(x^2 + y^2 - 1) - (x^2 - 8x + 16 + y^2 - 4) = 8x - 13$, nên $\ell$ là đường thẳng $x = 13/8$, và $K = (13/8, 0)$. Khi đó $c = \operatorname{pow}(K, \Gamma_1) = 169/64 - 1 = 105/64 > 0$. Các điểm giới hạn là $(13/8 \pm \sqrt{105}/8, 0)$, xấp xỉ $(0.344, 0)$ và $(2.906, 0)$. Điểm thứ nhất nằm bên trong $\Gamma_1$, vì $0.344 < 1$, và nằm bên ngoài $\Gamma_2$. Điểm thứ hai nằm bên trong $\Gamma_2$, vì $\lvert 4 - 2.906 \rvert < 2$, và nằm bên ngoài $\Gamma_1$.
:::

::: solution exr:rax-apollonius
Với $P = (x, y)$, điều kiện $\lvert PA \rvert^2 = k^2 \lvert PB \rvert^2$ là $(x + 1)^2 + y^2 = k^2 ((x - 1)^2 + y^2)$, tức là
$$ x^2 + y^2 + 2ux + 1 = 0 , \qquad u = \frac{1 + k^2}{1 - k^2} . $$
Vì $\lvert u \rvert > 1$, đây là đường tròn có tâm $(-u, 0)$ và $\rho^2 = u^2 - 1 > 0$. Phương tích của gốc tọa độ $K$ đối với đường tròn này là $u^2 - \rho^2 = 1$. Theo @prop:rax-limit-points (a), nó thuộc họ đường tròn đồng trục có trục $\ell$ (trục $y$), đường thẳng $m$ (trục $x$) và $c = 1$, với các điểm giới hạn là $(\pm 1, 0)$. Một đường tròn đi qua $A$ và $B$ có tâm nằm trên đường trung trực $\ell$ của $AB$, và phương tích của $K$ đối với nó là $\overline{KA} \cdot \overline{KB} = -1$. Vậy đường tròn này thuộc $\mathcal{F}'$, và @prop:rax-orthogonal-family (b) kết thúc chứng minh.
:::

::: hint exr:rax-cyclic-axes
Lấy đường tròn $\Omega$ đi qua $A$, $B$, $C$, $D$ và hai đường tròn $PAB$ và $PCD$. Các trục đẳng phương của chúng là $AB$, $CD$ và $PQ$. Vì $AB$ và $CD$ là hai đường thẳng khác nhau có một điểm chung, @thm:rax-radical-centre (b) cho thấy ba tâm không thẳng hàng. Khi đó $E$ là tâm đẳng phương.
:::

::: hint exr:rax-gauss-bodenmiller
Lấy một tam giác tạo bởi ba trong bốn đường thẳng. Mỗi đường chéo nối một đỉnh của tam giác này với một điểm của đường thẳng chứa cạnh đối diện. Như trong @exr:rax-cevian-circles và @ex:rax-orthocentre, trực tâm có cùng phương tích đối với ba đường tròn. Làm điều này cho hai tam giác có chung một đỉnh, là giao điểm của hai đường thẳng không vuông góc với nhau, và chỉ ra rằng hai trực tâm của chúng khác nhau. Khi đó có hai điểm có phương tích bằng nhau đối với hai đường tròn bất kỳ trong ba đường tròn. Chứng minh của @exr:rax-cevian-circles dùng được cho mọi tam giác và cho các điểm trên các đường thẳng chứa cạnh. Các tâm khác nhau: hai đường chéo có chung trung điểm sẽ là hai đường chéo của một hình bình hành, nhưng không có hai đường nào trong bốn đường thẳng song song.
:::

::: hint exr:rax-imo2008
Hai đường tròn đi qua $H$ có tâm là trung điểm của $BC$ và của $CA$ có điểm chung $H$, và đường nối tâm của chúng song song với $AB$. Vậy trục đẳng phương của chúng là đường cao kẻ từ $C$, và $C$ có phương tích bằng nhau đối với hai đường tròn. Theo @thm:rax-power-converse, $A_1$, $A_2$, $B_1$, $B_2$ cùng nằm trên một đường tròn. Tâm của đường tròn này nằm trên các đường trung trực của $A_1 A_2$ và $B_1 B_2$, nên đó là tâm đường tròn ngoại tiếp $O$. Làm như vậy với các cặp còn lại.
:::

::: hint exr:rax-imo2000
Gọi $K$ là giao điểm của $MN$ và $AB$. Phương tích cho $\lvert KA \rvert^2 = \lvert KB \rvert^2$, nên $K$ là trung điểm của $AB$. Hai điểm $P$ và $Q$ nằm trên đường thẳng $CD$, song song với $AB$, nên $M$ là trung điểm của $PQ$. Dùng tiếp tuyến tại $A$ và $AB \parallel CD$ để chỉ ra rằng $AB$ chia đôi góc $EAM$, và theo cùng cách đó tại $B$. Khi đó $E$ là ảnh đối xứng của $M$ qua $AB$, và $EM$ là đường trung trực của $PQ$.
:::
