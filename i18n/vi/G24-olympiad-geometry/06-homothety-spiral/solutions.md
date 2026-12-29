---
title: "Lời giải"
source: content/G24-olympiad-geometry/06-homothety-spiral/solutions.md
source_hash: "d3057a0c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hmt-homothety
1. Đó là điểm $(1, 0) - 2\,(1, 3) = (-1, -6)$.
2. Ở đây $k_1 = -1$ và $k_2 = 2$, nên $k_1 k_2 = -2 \ne 1$. Theo @prop:hmt-composition (a), kết quả là phép vị tự có tỉ số $-2$ và tâm $(4 O_1 - O_2)/3$.
3. $C' - B' = \tfrac12 (B - C) = -\tfrac12 (C - B)$, nên $k = -\tfrac12$. Tâm là $(A' + \tfrac12 A)/\tfrac32 = (2A' + A)/3 = \tfrac13 (A + B + C)$, tức là trọng tâm $G$.
:::

::: answer chk:hmt-two-circles
1. $I = (2 \cdot 0 + 1 \cdot 6)/3 = 2$ và $E = (1 \cdot 6 - 2 \cdot 0)/(1 - 2) = -6$. Vậy $I = (2, 0)$ và $E = (-6, 0)$.
2. $\lvert O_1 I \rvert = 4 \cdot 5/6 = 10/3 < 4$, nên $I$ nằm bên trong $\omega_1$, và không có đường thẳng nào đi qua $I$ tiếp xúc với $\omega_1$. Vậy không có tiếp tuyến chung nào đi qua $I$. Điểm $E = 2O_2 - O_1$ cách $O_1$ một khoảng $10 > 4$, nên có hai đường thẳng đi qua $E$ tiếp xúc với $\omega_1$. Theo @prop:hmt-common-tangents (c), cả hai đều tiếp xúc với $\omega_2$.
3. Ở đây $d = r_1 + r_2$, nên tiếp điểm $T$ là $I$ theo @prop:hmt-tangent-circles. Tiếp tuyến chung tại $T$ đi qua $T = I$.
:::

::: answer chk:hmt-triangle
1. Góc tại $A$ là góc vuông, nên $O = (3, 4)$ là trung điểm của $BC$, và $H = A = (0, 0)$. Ta có $G = (2, \tfrac83)$. Ảnh của $O$ là $G - \tfrac12 (O - G) = (\tfrac32, 2)$, và đây là trung điểm của $OH$.
2. $s = 21$ và $s - a = 7$, nên tỉ số là $3$. Chiều cao kẻ từ $A$ là $12$, vì $13^2 - 5^2 = 15^2 - 9^2 = 144$ và $5 + 9 = 14$. Do đó diện tích là $\tfrac12 \cdot 14 \cdot 12 = 84$, nên $r = 84/21 = 4$ và $r_a = 84/7 = 12 = 3r$.
3. Chứng minh của @prop:hmt-diameter cho thấy khoảng cách đại số từ $D^*$ đến $BC$ là $2r > 0$.
:::

::: answer chk:hmt-spiral
1. $w = (d - c)/(b - a) = 4i/2 = 2i$, và $o = (c - wa)/(1 - w) = (4 + 2i)/(1 - 2i) = 2i$.
2. Đường thẳng $AB$ là trục thực và $CD$ là đường thẳng $\operatorname{Re} z = 4$, nên $X = 4$. Đường tròn $XAC$ có tâm $2 + i$ và $r^2 = 5$, và $\lvert 2i - (2 + i) \rvert^2 = 5$. Đường tròn $XBD$ có tâm $3 + 3i$ và $r^2 = 10$, và $\lvert 2i - (3 + 3i) \rvert^2 = 10$.
3. Phép biến hình phải có $w = (d - c)/(b - a)$ và $v = c - wa$, và $w$ là số thực theo @eq:hmt-arg. Nó là một phép đồng dạng xoắn khi và chỉ khi $w \ne 1$; khi đó nó là một phép vị tự có tỉ số $w$. Với $w = 1$, nó là phép tịnh tiến theo vectơ $c - a$.
:::

::: answer chk:hmt-same-sense
1. $A' = 4$, $B' = 4 + 2i$, $C' = 2$. Các trung điểm là $2$, $\tfrac52 + i$ và $1 + \tfrac12 i$. Khi đó $(1 + \tfrac12 i - 2)/(\tfrac52 + i - 2) = (-1 + \tfrac12 i)/(\tfrac12 + i) = i$, và $(c - a)/(b - a) = i/1 = i$.
2. Ở đây $w = 3$, nên $t(w - 1) = -1$ cho $t = -\tfrac12$. Các điểm trùng nhau tại $o = 2/(1 - 3) = -1$.
3. Với một phép tịnh tiến, $w = 1$, nên $t(w - 1) = 0 \ne -1$ với mọi $t$.
:::

## Lời giải các bài tập

::: solution exr:hmt-coordinates
Ta có $h(X) = (2, 1) + 3(X - (2, 1))$, nên $h(4, -1) = (2, 1) + 3(2, -2) = (8, -5)$. Ảnh của đường thẳng $y = x$ là một đường thẳng song song với nó (@prop:hmt-image (b)). Ảnh này chứa $h(0, 0) = (-4, -2)$, nên nó là đường thẳng $y = x + 2$. Ảnh của đường tròn là đường tròn có tâm $h(3, 1) = (5, 1)$ và bán kính $3$ (@prop:hmt-image (c)).
:::

::: solution exr:hmt-two-homotheties
Ta có $h_1(z) = 2z$ và $h_2(z) = 3 - \tfrac12 (z - 3) = \tfrac92 - \tfrac12 z$. Vậy $h_2(h_1(z)) = \tfrac92 - z$ là phép quay nửa vòng quanh $\tfrac94$, và $h_1(h_2(z)) = 9 - z$ là phép quay nửa vòng quanh $\tfrac92$. Hai tâm khác nhau, nên thứ tự của hai phép vị tự là quan trọng. Với tỉ số $\tfrac12$, $h_2(z) = \tfrac32 + \tfrac12 z$. Khi đó $h_2(h_1(z)) = z + \tfrac32$ và $h_1(h_2(z)) = z + 3$. Đây là các phép tịnh tiến, đúng như @prop:hmt-composition (b) khẳng định cho trường hợp $k_1 k_2 = 1$.
:::

::: solution exr:hmt-centres-numbers
Theo @prop:hmt-two-circles, $I = (2 \cdot 0 + 3 \cdot 10)/5 = 6$ và $E = (3 \cdot 10 - 2 \cdot 0)/(3 - 2) = 30$. Vậy $I = (6, 0)$ và $E = (30, 0)$. Theo @thm:cir-tangent-radius và định lý Pythagore, đoạn tiếp tuyến kẻ từ $E$ đến $\omega_1$ có độ dài $\sqrt{30^2 - 3^2} = 9\sqrt{11}$, và đoạn tiếp tuyến kẻ từ $I$ có độ dài $\sqrt{6^2 - 3^2} = 3\sqrt3$.
:::

::: solution exr:hmt-spiral-numbers
Ta có $w = (d - c)/(b - a) = (1 + i)/2$, nên tỉ số đồng dạng là $\lvert w \rvert = 1/\sqrt2$ và góc là $45^\circ$. Tâm là $o = (c - wa)/(1 - w) = \bigl(i - \tfrac12 (1 + i)\bigr) \big/ \tfrac12 (1 - i) = -1$. Đường thẳng $AB$ là trục thực, còn đường thẳng $CD$ gồm các điểm $i + t(1 + i)$ và cắt trục thực ứng với $t = -1$. Vậy $X = -1 = O$. Điểm $X$ khác cả bốn điểm đã cho, nên hai đường tròn là $XAC$ và $XBD$. Đường tròn thứ nhất có tâm $0$ và bán kính $1$, đường tròn thứ hai có tâm $1$ và bán kính $2$. Khoảng cách giữa hai tâm là $1 = 2 - 1$, nên hai đường tròn tiếp xúc với nhau tại $X$. Vậy đây là trường hợp tiếp xúc trong @thm:hmt-spiral-centre (b), với $O = X$.
:::

::: solution exr:hmt-square
Lấy một điểm $S$ trên $AB$ gần $B$, gọi $P$ là chân đường vuông góc kẻ từ $S$ đến $BC$, và vẽ hình vuông $SPQT$ với $Q$ nằm trên tia $PC$ và $T$ nằm phía trên $BC$. Khi đó $T$ nằm cùng phía với $C$ đối với $AB$, nên tia $BT$ nằm bên trong góc tại $B$ và cắt $AC$ tại một điểm $T'$. Phép vị tự có tâm $B$ và tỉ số $\lvert BT' \rvert / \lvert BT \rvert$ biến hình vuông này thành một hình vuông $S'P'Q'T'$ (@prop:hmt-image). Ở đây $S'$ nằm trên tia $BA$, $P'$ và $Q'$ nằm trên tia $BC$, và $T'$ nằm trên $AC$. Cạnh trên của hình vuông mới nằm ở độ cao $x < h$, nên $S'$ nằm trên cạnh $AB$. Các góc tại $B$ và $C$ là góc nhọn, nên chân đường vuông góc kẻ từ mọi điểm của $AB$ và $AC$ đến đường thẳng $BC$ đều nằm trên cạnh $BC$. Vậy $P'$ và $Q'$ nằm trên cạnh $BC$.

Đường thẳng song song với $BC$ ở độ cao $x$ cắt $AB$ và $AC$ tại ảnh của $B$ và $C$ qua phép vị tự có tâm $A$ và tỉ số $(h - x)/h$. Vậy $x = \lvert S'T' \rvert = a(h - x)/h$, và $x = ah/(a + h)$.
:::

::: solution exr:hmt-follower
Đặt $M = \tfrac12 (A + B)$. Khi đó $G = \tfrac23 M + \tfrac13 P = M + \tfrac13 (P - M)$, nên $G$ là ảnh của $P$ qua phép vị tự có tâm $M$ và tỉ số $\tfrac13$. Theo @prop:hmt-image (c), $G$ di chuyển trên toàn bộ đường tròn có tâm $M + \tfrac13 (K - M)$ và bán kính $\rho/3$.
:::

::: solution exr:hmt-touch-two-sides
Đặt $V = 0$ và cho tia phân giác của góc là nửa dương của trục thực. Khi đó hai cạnh là các tia đi qua $e^{i\varphi}$ và $e^{-i\varphi}$ với $0 < \varphi < 90^\circ$. Nếu một đường tròn tiếp xúc với một đường thẳng thì khoảng cách từ tâm $K$ của nó đến đường thẳng ấy bằng bán kính. Vậy tâm của một đường tròn tiếp xúc với cả hai cạnh nằm trên một đường phân giác của hai đường thẳng chứa hai cạnh. Các tiếp điểm của đường tròn này là chân các đường vuông góc kẻ từ $K$ đến hai đường thẳng, và chúng chỉ nằm trên hai tia khi $K = u > 0$ nằm trên nửa dương của trục thực. Khi đó bán kính là $u \sin\varphi$. Vậy các đường tròn này là ảnh của đường tròn $\omega_0$ có tâm $1$ và bán kính $\sin\varphi$ qua các phép vị tự có tâm $V$ và tỉ số $u > 0$.

Một đường tròn như thế đi qua $P$ khi và chỉ khi $P/u$ nằm trên $\omega_0$. Giả sử tia $VP$ tạo với tia phân giác một góc $\psi$, với $\lvert \psi \rvert < \varphi$. Đường thẳng $VP$ cách tâm $1$ một khoảng $\sin\lvert\psi\rvert < \sin\varphi$, nên nó cắt $\omega_0$ tại hai điểm $s_1 e^{i\psi}$ và $s_2 e^{i\psi}$. Các số $s_j$ là nghiệm của phương trình $s^2 - 2s\cos\psi + \cos^2\varphi = 0$, nên $s_1 s_2 > 0$ và $s_1 + s_2 > 0$, và cả hai điểm đều nằm trên tia $VP$. Mỗi điểm cho một tỉ số $u_j = \lvert VP \rvert / s_j$, nên có đúng hai đường tròn. Để dựng chúng, ta vẽ một đường tròn tiếp xúc với cả hai cạnh, đánh dấu hai điểm của nó trên tia $VP$, rồi áp dụng hai phép vị tự có tâm $V$ lần lượt biến hai điểm này thành $P$.
:::

::: solution exr:hmt-excircle
Gọi $h$ là phép vị tự có tâm $A$ và tỉ số $\lambda = (s - a)/s$, với $0 < \lambda < 1$. Theo @prop:hmt-diameter (a), $h$ biến đường tròn bàng tiếp góc $A$ thành đường tròn nội tiếp. Đường thẳng $BC$ tiếp xúc với đường tròn bàng tiếp, nên $h(BC)$ là một đường thẳng song song với $BC$ và tiếp xúc với đường tròn nội tiếp (@prop:hmt-image). Nó khác $BC$, vì khoảng cách đại số từ nó đến $BC$ bằng $(1 - \lambda)$ lần khoảng cách đại số từ $A$ đến $BC$. Vậy $h(BC)$ là đường thẳng $B'C'$, và $h(B)$, điểm nằm trên $AB$ và trên đường thẳng này, là $B'$. Theo cùng cách đó, $h(C) = C'$. Vậy $\lvert B'C' \rvert = \lambda a = a(s - a)/s$.

Phép vị tự này biến $ABC$ thành $AB'C'$. Nó có tỉ số dương, nên nó giữ nguyên thứ tự của các điểm trên mỗi tia gốc $A$. Do đó nó biến đường tròn tiếp xúc với $BC$ và với hai đường thẳng $AB$ và $AC$ ở phần kéo dài qua $B$ và $C$ thành đường tròn có cùng tính chất đối với $AB'C'$. Điều này có nghĩa là đường tròn nội tiếp của $ABC$ là đường tròn bàng tiếp góc $A$ của $AB'C'$.
:::

::: solution exr:hmt-johnson
Gọi $O_1$, $O_2$, $O_3$ là ba tâm; chúng khác nhau vì ba đường tròn khác nhau. Điểm $P_{ij} = O_i + O_j - P$ có $\lvert P_{ij} - O_i \rvert = \lvert O_j - P \rvert = \rho$ và $\lvert P_{ij} - O_j \rvert = \rho$, nên nó nằm trên cả hai đường tròn. Nó khác $P$, vì nếu $P_{ij} = P$ thì $P$ là trung điểm của $O_i O_j$, và khi đó hai đường tròn tiếp xúc với nhau tại $P$. Hai đường tròn khác nhau cắt nhau tại nhiều nhất hai điểm, nên $P_{ij}$ là điểm chung thứ hai.

Đặt $S = O_1 + O_2 + O_3$. Khi đó $P_{ij} = (S - P) - O_k$, trong đó $k$ là chỉ số thứ ba. Đường tròn có tâm $P$ và bán kính $\rho$ chứa $O_1$, $O_2$, $O_3$. Phép quay nửa vòng $Z \mapsto (S - P) - Z$ biến nó thành đường tròn có tâm $S - 2P$ và bán kính $\rho$. Đường tròn này chứa cả ba điểm $P_{ij}$.
:::

::: solution exr:hmt-two-squares
Đặt $A = 0$. Các đỉnh của hai hình vuông chạy ngược chiều kim đồng hồ, nên $d = ib$ và $d' = ib'$. Khi đó $d' - d = i(b' - b)$, và $b' \ne b$ vì $B'$ không nằm trên $AB$. Vậy $\lvert DD' \rvert = \lvert BB' \rvert$, và hai đường thẳng vuông góc với nhau theo @eq:hmt-arg. Nói riêng, chúng cắt nhau tại một điểm $Y$.

Phép biến hình $z \mapsto iz$ là một phép đồng dạng xoắn có tâm $A$, biến $B$ thành $D$ và $B'$ thành $D'$. Áp dụng @thm:hmt-spiral-centre cho hai đoạn thẳng $BB'$ và $DD'$; ở đây $B \ne D$ và $B' \ne D'$. Theo phần (b), tâm $A$ nằm trên đường tròn $\Gamma_B$. Nếu $Y$ khác $B$ và $D$ thì $\Gamma_B$ là đường tròn $YBD$. Nó chứa $A$, $B$, $D$, nên nó là đường tròn ngoại tiếp của $ABCD$, và $Y$ nằm trên đường tròn này. Nếu $Y$ là $B$ hoặc $D$ thì $Y$ là một đỉnh của hình vuông và cũng nằm trên đường tròn ngoại tiếp. Lập luận tương tự với $\Gamma_{B'}$ cho thấy $Y$ nằm trên đường tròn ngoại tiếp của $AB'C'D'$.
:::

::: solution exr:hmt-monge-again
(a) Theo @prop:hmt-two-circles, phép vị tự $h_{12}$ có tâm $E_{12}$ và tỉ số $r_2/r_1$ biến $\omega_1$ thành $\omega_2$. Theo cùng cách đó, phép vị tự $h_{23}$ có tâm $E_{23}$ và tỉ số $r_3/r_2$ biến $\omega_2$ thành $\omega_3$. Khi đó $f = h_{23} \circ h_{12}$ biến $\omega_1$ thành $\omega_3$, và theo @prop:hmt-composition (a), nó là một phép vị tự có tỉ số $k = r_3/r_1 \ne 1$. Tâm của nó nằm trên đường thẳng $E_{12} E_{23}$, hoặc là $E_{12}$ khi $E_{12} = E_{23}$. Từ $f(O_1) = O_3$ suy ra tâm là $(O_3 - kO_1)/(1 - k) = (r_1 O_3 - r_3 O_1)/(r_1 - r_3)$, tức là $E_{31}$. Vậy ba điểm nằm trên một đường thẳng.

(b) Dùng các phép vị tự có tâm $I_{12}$ và $I_{23}$ và tỉ số lần lượt là $-r_2/r_1$ và $-r_3/r_2$. Tích của hai tỉ số này vẫn là $r_3/r_1 \ne 1$, và lập luận như trên cho thấy $E_{31}$ nằm trên đường thẳng $I_{12} I_{23}$.
:::

::: solution exr:hmt-chord
Đặt $B = 0$. Một điểm $z \ne 0$ nằm trên $\omega_1$ khi và chỉ khi $\lvert z - o_1 \rvert^2 = \lvert o_1 \rvert^2$, tức là $\lvert z \rvert^2 = 2\operatorname{Re}(\bar o_1 z)$. Chia cho $\lvert z \rvert^2$, ta thấy điều này có nghĩa là $\operatorname{Re}(o_1/z) = \tfrac12$. Vậy các điểm của $\omega_1$ khác $B$ là $z = 2o_1/(1 + i\tau)$, mỗi số thực $\tau$ ứng với một điểm, và các điểm của $\omega_2$ khác $B$ là $2o_2/(1 + i\tau)$. Phép đồng dạng xoắn đã cho là $f(z) = wz$ với $w = o_2/o_1 \ne 1$. Nó biến điểm của $\omega_1$ ứng với số $\tau$ thành điểm của $\omega_2$ ứng với cùng số đó.

Giả sử $A$ ứng với số $\alpha$ trên $\omega_1$ và số $\beta$ trên $\omega_2$, nên $2o_1/(1 + i\alpha) = a = 2o_2/(1 + i\beta)$. Giả sử $P$ ứng với số $\tau$ và $Q$ ứng với số $\sigma$. Vì $P \ne A$ và $Q \ne A$ (đường thẳng đã cho không phải là tiếp tuyến) nên $\tau \ne \alpha$ và $\sigma \ne \beta$. Khi đó
$$ p - a = \frac{2o_1\,i(\alpha - \tau)}{(1 + i\tau)(1 + i\alpha)} , \qquad q - a = \frac{2o_2\,i(\beta - \sigma)}{(1 + i\sigma)(1 + i\beta)} , $$
và dùng $o_2 (1 + i\alpha) = o_1 (1 + i\beta)$, ta được
$$ \frac{q - a}{p - a} = \frac{\beta - \sigma}{\alpha - \tau} \cdot \frac{1 + i\tau}{1 + i\sigma} . $$
Đây là một số thực vì $A$, $P$, $Q$ nằm trên một đường thẳng. Ta có $(1 + i\tau)(1 - i\sigma) = 1 + \tau\sigma + i(\tau - \sigma)$, nên thương này chỉ là số thực khi $\sigma = \tau$. Vậy $Q = f(P)$.

Khi đó $q - p = (w - 1)p$, nên $\lvert PQ \rvert = \lvert o_2 - o_1 \rvert \, \lvert PB \rvert / \lvert o_1 \rvert = (d/r_1)\lvert PB \rvert$, với $d = \lvert O_1 O_2 \rvert$. Dây cung $PB$ không dài hơn đường kính $2r_1$, nên $\lvert PQ \rvert \le 2d$.
:::

::: solution exr:hmt-triangle-squares
Phép đối xứng qua một đường thẳng giữ nguyên độ dài, biến hình vuông thành hình vuông và đường tròn thành đường tròn, nên ta có thể giả sử $A$, $B$, $C$ chạy ngược chiều kim đồng hồ. Đặt $A = 0$. Khi đó $C$ nằm bên trái của hướng từ $A$ đến $B$, còn hình vuông $ABDE$ nằm bên phải, nên $e = -ib$. Theo cùng cách đó, $B$ nằm bên phải của hướng từ $A$ đến $C$, và $g = ic$.

Phép quay một phần tư vòng $f(z) = iz$ biến $E$ thành $B$ và $C$ thành $G$. Vậy $g - b = i(c - e)$. Ở đây $c \ne e$, vì $C$ không nằm bên phải của $AB$. Vậy $\lvert BG \rvert = \lvert CE \rvert$, và $BG \perp CE$ theo @eq:hmt-arg. Nói riêng, hai đường thẳng này cắt nhau tại một điểm $Y$.

Áp dụng @thm:hmt-spiral-centre cho $f$ và hai đoạn thẳng $EC$ và $BG$; ở đây $E \ne B$ và $C \ne G$. Theo phần (b), tâm $A$ nằm trên đường tròn $\Gamma_E$. Nếu $Y$ khác $E$ và $B$ thì $\Gamma_E$ là đường tròn $YEB$. Nó chứa $A$, $B$, $E$, nên nó là đường tròn ngoại tiếp của $ABDE$, và $Y$ nằm trên đường tròn này. Nếu $Y$ là $E$ hoặc $B$ thì $Y$ là một đỉnh của hình vuông. Theo cùng cách đó, đường tròn $\Gamma_C$ cho thấy $Y$ nằm trên đường tròn ngoại tiếp của $ACFG$.

Nếu góc tại $A$ là góc vuông thì $c = itb$ với $t > 0$. Vậy $g = -tb$ nằm trên đường thẳng $AB$, và $e = -ib$ nằm trên đường thẳng $AC$. Khi đó hai đường thẳng $BG$ và $CE$ lần lượt là $AB$ và $AC$, và $Y = A$. Hai đường tròn tiếp xúc với nhau tại $A$; đây là trường hợp $O = X$ của @thm:hmt-spiral-centre (b).
:::

::: hint exr:hmt-cyclic-miquel
Điểm Miquel $M$ nằm trên các đường tròn $XAD$, $XBC$, $YAB$ và $YCD$. Nó không phải là giao điểm của hai trong bốn đường thẳng, nên $M$ khác $X$, $Y$ và $B$ (@thm:cyq-miquel). Áp dụng @thm:dan-concyclic cho các đường tròn $XBC$, $ABCD$ và $YAB$, ta có $\measuredangle(MB, MX) \equiv \measuredangle(CB, CD) \equiv \measuredangle(AB, AD) \equiv \measuredangle(MB, MY)$. Vậy $M$ nằm trên đường thẳng $XY$ (@cor:dan-collinear). Đường thẳng $XY$ cắt đường tròn $YAB$ tại $Y$ và $M$, còn $AB$ cắt đường tròn này tại $A$ và $B$. Vậy @prop:rax-power cho $\overline{XM} \cdot \overline{XY} = \overline{XA} \cdot \overline{XB} = \lvert XO \rvert^2 - R^2$. Theo cùng cách đó, đường tròn $XBC$ cho $\overline{YM} \cdot \overline{YX} = \lvert YO \rvert^2 - R^2$. Trừ hai đẳng thức cho nhau và suy ra rằng $\lvert XO \rvert^2 - \lvert XM \rvert^2 = \lvert YO \rvert^2 - \lvert YM \rvert^2$. Khi đó $(X - Y) \cdot (M - O) = 0$. Đây là tính chất số 8 (Fact 8) trong [@zhao2009cq].
:::

::: hint exr:hmt-imo1981
Các tâm $O_A$, $O_B$, $O_C$ của ba đường tròn lần lượt nằm trên các đường phân giác $IA$, $IB$, $IC$, và mỗi tâm cách hai cạnh một khoảng $\rho$. Vậy cạnh $O_B O_C$ song song với $BC$, và tam giác $O_A O_B O_C$ là ảnh của $ABC$ qua phép vị tự có tâm $I$ và tỉ số $(r - \rho)/r$. Tỉ số này khác $0$, vì ba đường tròn khác nhau. Điểm $O$ cách ba tâm một khoảng $\rho$, nên nó là tâm đường tròn ngoại tiếp của $O_A O_B O_C$. Phép vị tự này biến tâm đường tròn ngoại tiếp của $ABC$ thành $O$.
:::

::: hint exr:hmt-imo1983
Hai đường tròn cắt nhau tại hai điểm và có bán kính khác nhau, nên cả hai tiếp tuyến chung đều đi qua $E$ (@prop:hmt-common-tangents (b)). Phép vị tự $h$ có tâm $E$ và tỉ số $r_2/r_1$ biến $P_1$, $Q_1$, $M_1$, $O_1$ lần lượt thành $P_2$, $Q_2$, $M_2$, $O_2$. Nó biến $A$ thành một điểm $A'$ của $C_2$ nằm trên tia $EA$. Phương tích của $E$ đối với $C_2$, cùng với tam giác vuông $EP_2O_2$ có đường cao $P_2M_2$, cho $\lvert EA \rvert \lvert EA' \rvert = \lvert EP_2 \rvert^2 = \lvert EM_2 \rvert \lvert EO_2 \rvert$. Vậy $A$, $A'$, $M_2$, $O_2$ cùng nằm trên một đường tròn, với $A$ và $A'$ nằm cùng phía đối với $EO_2$. Từ đó suy ra rằng góc quay từ $AO_1$ đến $AM_1$ bằng góc quay từ $AO_2$ đến $AM_2$ và có cùng chiều với nó, rồi cộng thêm góc quay từ $AM_1$ đến $AO_2$.
:::
