---
title: "Các bài toán Olympic"
source: content/G24-olympiad-geometry/06-homothety-spiral/06-hmt-olympiad.md
source_hash: "6cc0d5b8"
translator: agent
reviewed_by: ""
---

Ba bài toán Olympic khép lại chương này. Bài thứ nhất dùng hai đường tròn tiếp xúc nhau của @sec:hmt-two-circles. Bài thứ hai dùng hai tam giác có các cạnh song song của @sec:hmt-homothety. Bài thứ ba dùng một phép quay và các đường tròn của @sec:hmt-spiral. @fig:hmt-opening cho thấy sự tiếp xúc trong bài thứ nhất, và @fig:hmt-olympiad cho thấy hình vẽ của hai bài sau.

::: figure fig:hmt-olympiad {fig=g24-hmt-olympiad width=0.95}
(a) @ex:hmt-imo1982: hai tam giác $M_1M_2M_3$ và $S_1S_2S_3$ có các cạnh song song, và các đường thẳng $M_iS_i$ cắt nhau tại tâm $Z$ của một phép vị tự. (b) @ex:hmt-imo2005: các đường tròn $PQR$ đi qua tâm $O$ của phép quay biến $B$ thành $D$ và $C$ thành $A$.
:::

## Bài 4 năm 1978

::: example ex:hmt-imo1978 (IMO 1978, Bài 4)
Cho tam giác $ABC$ có $\lvert AB \rvert = \lvert AC \rvert$. Một đường tròn tiếp xúc trong với đường tròn ngoại tiếp của $ABC$, và tiếp xúc với hai cạnh $AB$ và $AC$ lần lượt tại $P$ và $Q$. Chứng minh rằng trung điểm của đoạn thẳng $PQ$ là tâm đường tròn nội tiếp của $ABC$.
:::

Đây là bài thứ tư của kỳ thi Olympic tổ chức tại Bucharest [@imo1978, Bài 4]. Trong một tam giác cân, các đường tròn này có tâm nằm trên cùng một đường thẳng, và tiếp điểm cũng nằm trên đường thẳng này. Vì vậy ta có thể tính dọc theo đường thẳng đó xem tâm đường tròn nội tiếp và trung điểm của $PQ$ cách $A$ bao xa.

::: proof
Gọi $\Gamma$ là đường tròn ngoại tiếp, có tâm $O$ và bán kính $R$, và gọi $K$ và $\rho < R$ là tâm và bán kính của đường tròn đã cho $\omega$. Đặt $\alpha = \tfrac12 \angle A$, và gọi $\ell$ là đường phân giác của góc tại $A$. Theo @prop:iso-apex-line, $\ell$ là đường trung trực của $BC$, nên $O$ nằm trên $\ell$.

*Tâm $K$ nằm trên $\ell$.* Chọn hệ trục tọa độ có gốc $A$ và nhận $\ell$ làm trục $x$, sao cho $u = (\cos\alpha, \sin\alpha)$ và $v = (\cos\alpha, -\sin\alpha)$ lần lượt cùng hướng với các tia $AB$ và $AC$. Đặt $K = (x, y)$. Hai chân đường vuông góc $P = (K \cdot u)u$ và $Q = (K \cdot v)v$ nằm trên hai cạnh, nên $K \cdot u \ge 0$ và $K \cdot v \ge 0$. Khoảng cách từ $K$ đến hai đường thẳng là $\lvert x\sin\alpha - y\cos\alpha \rvert$ và $\lvert x\sin\alpha + y\cos\alpha \rvert$, và cả hai đều bằng $\rho$, nên $xy = 0$. Nếu $x = 0$ thì $K \cdot u = -K \cdot v$, nên cả hai số này bằng $0$. Khi đó $K = A$ và $\rho = 0$, điều này sai. Vậy $y = 0$ và $x > 0$. Khi đó $\rho = x\sin\alpha$, và trung điểm $M$ của $PQ$ là $(x\cos^2\alpha, 0)$.

*Tiếp điểm.* Ta cũng có $K \ne O$, vì hai đường tròn đồng tâm có bán kính khác nhau không có điểm chung. Gọi $T$ là tiếp điểm của $\omega$ và $\Gamma$. Theo @prop:hmt-tangent-circles, $\lvert OK \rvert = R - \rho$ và $T$ là tâm vị tự ngoài. Theo @prop:hmt-two-circles (b), $T - O = \tfrac{R}{R - \rho}(K - O)$, nên $T$ nằm trên $\ell$, và $K$ nằm giữa $O$ và $T$ với $\lvert KT \rvert = \rho$. Ở đây $T \ne A$: nếu $T = A$ thì đường thẳng $AB$ đi qua điểm $A$ của $\omega$, và nó không phải là tiếp tuyến chung tại $A$, vì tiếp tuyến này vuông góc với $\ell$. Khi đó $AB$ cắt $\omega$ tại hai điểm, trong khi nó tiếp xúc với $\omega$. Vậy $T$ là giao điểm thứ hai của $\ell$ với $\Gamma$, và $AT$ là một đường kính. Vì $K$ nằm giữa $A$ và $T$ nên $x = \lvert AK \rvert = 2R - \rho$. Vậy $x(1 + \sin\alpha) = 2R$, và
$$ \lvert AM \rvert = x\cos^2\alpha = \frac{2R (1 - \sin\alpha)(1 + \sin\alpha)}{1 + \sin\alpha} = 2R(1 - \sin\alpha) . $$

*Tâm đường tròn nội tiếp.* Theo @thm:cyq-arc-midpoint, đường thẳng $AI = \ell$ cắt lại $\Gamma$ tại điểm $L$ của định lý đó, nên $L = T$, và $\lvert TI \rvert = \lvert TB \rvert$. Góc $ABT$ là góc vuông (@cor:cir-semicircle), nên $\lvert TB \rvert = 2R \sin\alpha$. Điểm $I$ nằm bên trong tam giác, còn $T$ nằm ở phía bên kia của $BC$, nên $\lvert AI \rvert = 2R - 2R\sin\alpha = \lvert AM \rvert$. Hai điểm $I$ và $M$ nằm trên tia gốc $A$ đi qua $T$, nên $M = I$.
:::

## Bài 2 năm 1982

::: example ex:hmt-imo1982 (IMO 1982, Bài 2)
Cho tam giác $A_1A_2A_3$ có độ dài ba cạnh đôi một khác nhau, và gọi $a_i$ là cạnh đối diện với $A_i$. Với $i = 1, 2, 3$, gọi $M_i$ là trung điểm của $a_i$, và gọi $T_i$ là tiếp điểm của đường tròn nội tiếp với $a_i$. Gọi $S_i$ là ảnh đối xứng của $T_i$ qua đường phân giác của góc tại $A_i$. Chứng minh rằng các đường thẳng $M_1S_1$, $M_2S_2$ và $M_3S_3$ cùng đi qua một điểm.
:::

Đây là bài thứ hai của kỳ thi Olympic tổ chức tại Budapest [@imo1982, Bài 2]. Ba đường thẳng nối các đỉnh tương ứng của hai tam giác cắt nhau tại một điểm khi có một phép vị tự biến tam giác này thành tam giác kia. Vì vậy ta chỉ ra rằng $M_1M_2M_3$ và $S_1S_2S_3$ có các cạnh song song.

::: proof
Đặt tâm đường tròn nội tiếp $I$ tại $0$ và lấy bán kính đường tròn nội tiếp $r$ làm đơn vị độ dài. Khi đó $T_i$ ứng với một số $\tau_i$ có $\lvert \tau_i \rvert = 1$. Tiếp tuyến vuông góc với bán kính tại tiếp điểm (@thm:cir-tangent-radius), và không có hai đường thẳng chứa cạnh nào song song, nên $\tau_j \ne -\tau_k$ với $j \ne k$.

*Các điểm $S_i$.* Theo @prop:tcc-tangent-lengths, $A_1$ cách đều $T_2$ và $T_3$, và $I$ cũng vậy. Do đó đường phân giác $A_1I$ là đường trung trực của $T_2T_3$, và phép đối xứng $\sigma$ qua đường thẳng này đổi chỗ $T_2$ và $T_3$. Đường thẳng $A_1I$ đi qua $I = 0$, nên nó chứa một số $p$ có $\lvert p \rvert = 1$. Phép quay $z \mapsto z/p$ (@prop:polar-rotate-about) biến đường thẳng này thành trục thực, và phép đối xứng qua trục thực là $z \mapsto \bar z$. Vậy $\sigma(z) = p\,\overline{(z/p)} = p^2 \bar z$, vì $\bar p = 1/p$. Từ $\sigma(\tau_2) = \tau_3$, ta được $p^2 = \tau_2\tau_3$, nên $S_1$ ứng với số $s_1 = \tau_2\tau_3\bar\tau_1 = \tau_2\tau_3/\tau_1$. Theo cùng cách đó, $s_2 = \tau_1\tau_3/\tau_2$ và $s_3 = \tau_1\tau_2/\tau_3$. Các điểm này nằm trên đường tròn nội tiếp.

*Các cạnh song song.* Đặt $v = \tau_3/\tau_2$; khi đó $\lvert v \rvert = 1$ và $v \ne \pm 1$. Ta có
$$ \frac{s_2 - s_3}{\tau_1} = \frac{\tau_3}{\tau_2} - \frac{\tau_2}{\tau_3} = v - \bar v , $$
đó là số $2i \operatorname{Im} v \ne 0$ trên trục ảo. Vậy $S_2 \ne S_3$ và $S_2S_3 \perp IT_1$ theo @eq:hmt-arg, nên $S_2S_3$ song song với đường thẳng chứa cạnh $a_1$. Theo @prop:hmt-euler-nine (a), $M_2M_3$ cũng song song với $a_1$. Với các cạnh khác cũng vậy.

*Phép vị tự.* Ba điểm $S_i$ là ba điểm khác nhau của một đường tròn, nên chúng tạo thành một tam giác. Theo @thm:hmt-parallel-triangles, có một phép vị tự hoặc phép tịnh tiến $f$ biến $M_i$ thành $S_i$ với mọi $i$. Nó biến đường tròn chín điểm, có bán kính $\tfrac12 R$ (@thm:tcc-nine-point), thành đường tròn nội tiếp. Nếu $f$ là một phép tịnh tiến thì $r = \tfrac12 R$, và tam giác đều theo @thm:tcc-euler-relation (c), trái với giả thiết. Vậy $f$ là một phép vị tự; gọi $Z$ là tâm của nó. Nếu $M_1 = S_1$ thì $S_1$ là một điểm của đường tròn nội tiếp nằm trên $a_1$, nên $S_1 = T_1 = M_1$. Khi đó $\lvert A_2T_1 \rvert = \lvert A_3T_1 \rvert$, và $a_3 = a_2$ theo @prop:tcc-tangent-lengths, điều này sai. Vậy $M_i \ne S_i$ với mọi $i$, và ba đường thẳng $M_iS_i$ đi qua $Z$ theo @thm:hmt-parallel-triangles (b).
:::

## Bài 5 năm 2005

::: example ex:hmt-imo2005 (IMO 2005, Bài 5)
Cho $ABCD$ là một tứ giác lồi cố định có $\lvert BC \rvert = \lvert DA \rvert$, và $BC$ không song song với $DA$. Hai điểm $E$ và $F$ thay đổi, lần lượt nằm trên hai cạnh $BC$ và $DA$, sao cho $\lvert BE \rvert = \lvert DF \rvert$. Hai đường thẳng $AC$ và $BD$ cắt nhau tại $P$, hai đường thẳng $BD$ và $EF$ cắt nhau tại $Q$, và hai đường thẳng $EF$ và $AC$ cắt nhau tại $R$. Chứng minh rằng khi $E$ và $F$ thay đổi, các đường tròn ngoại tiếp của các tam giác $PQR$ có một điểm chung khác $P$.
:::

Đây là bài thứ năm của kỳ thi Olympic tổ chức tại Mérida [@imo2005, Bài 5]. Tam giác $PQR$ phải tồn tại, nên $E \ne B, C$. Chứng minh cho thấy điều kiện này là đủ. Hai cạnh bằng nhau $BC$ và $DA$ gợi ra phép quay biến $B$ thành $D$ và $C$ thành $A$. Phép quay này biến $E$ thành $F$ với mọi vị trí của $E$, và tâm của nó không di chuyển, nên ta dự đoán điểm chung chính là tâm này.

::: proof
*Phép quay.* Đặt $w = (a - d)/(c - b)$. Khi đó $\lvert w \rvert = 1$, và $w$ không phải là số thực, vì hai đường thẳng $BC$ và $DA$ không song song và không trùng nhau. Theo @thm:hmt-spiral-centre (a), phép quay $f(z) = o + w(z - o)$ biến $B$ thành $D$ và $C$ thành $A$. Tâm $O$ của nó chỉ phụ thuộc vào $ABCD$. Viết $e = b + t(c - b)$ với $0 < t < 1$. Khi đó $f(e) = d + t(a - d)$ là điểm của cạnh $DA$ cách $D$ một khoảng $t\lvert BC \rvert = \lvert BE \rvert$, nên $f(E) = F$.

*Tam giác tồn tại.* Nếu $E = B$ thì $F = D$ và $EF$ là đường thẳng $BD$. Nếu $E = C$ thì $EF$ là đường thẳng $AC$. Vậy ta cần $0 < t < 1$. Ta cũng viết $f$ cho số phức ứng với $F$. Khi đó $f - e = (1 - t)(d - b) + t(a - c)$, và hai đường chéo không song song, nên $EF$ không song song với đường chéo nào. Đặt $P$ tại $0$; khi đó $d = -mb$ và $c = -na$ với $m, n > 0$. Hai số $a$ và $b$ không phải là hai vectơ song song, nên $e = (1 - t)b - tna$ và $f = ta - (1 - t)mb$ song song khi và chỉ khi $t(1 - t)(1 - mn) = 0$. Nếu $mn = 1$ thì $d - a = m(c - b)$, và $DA \parallel BC$, điều này sai. Vậy $EF$ không đi qua $P$.

*Các đường thẳng không chứa $O$.* Nếu $O$ nằm trên $BD$ thì từ $\lvert OB \rvert = \lvert OD \rvert$ suy ra $O$ là trung điểm của $BD$, và $w = -1$. Vậy $O$ không nằm trên $BD$, và theo cùng cách đó, $O$ không nằm trên $AC$ và không nằm trên $EF$. Nói riêng, $O \ne P, Q, R$, và $O$ khác $B$, $C$ và $E$.

*Ba đường tròn.* Phép quay $f$ biến $B$, $E$ lần lượt thành $D$, $F$, và hai đường thẳng $BD$ và $EF$ chỉ cắt nhau tại $Q$. Vậy $O$ không nằm trên $BC$, theo @prop:hmt-second-spiral (b). Hai đường thẳng $BD$ và $EF$ cắt $BC$ lần lượt tại $B$ và $E$, và cắt $DA$ lần lượt tại $D$ và $F$. Vì $B \ne E$ và $D \ne F$ nên điểm $Q$ khác $B$, $E$, $D$ và $F$. Vậy $O$ nằm trên đường tròn $QBE$ theo @prop:hmt-second-spiral (b). Tương tự, $f$ biến $B$, $C$ lần lượt thành $D$, $A$, nên $O$ nằm trên đường tròn $PBC$. Nó biến $E$, $C$ lần lượt thành $F$, $A$, nên $O$ nằm trên đường tròn $REC$.

*Biến đổi góc.* Áp dụng @thm:dan-concyclic cho ba đường tròn này, ta có
$$ \measuredangle(OQ, BD) \equiv \measuredangle(OE, BC), \qquad \measuredangle(OP, BD) \equiv \measuredangle(OC, BC), \qquad \measuredangle EOC \equiv \measuredangle(EF, AC) . $$
Do đó $\measuredangle QOP \equiv \measuredangle(OE, BC) + \measuredangle(BC, OC) \equiv \measuredangle(EF, AC) = \measuredangle QRP$. Điểm $O$ không nằm trên $BC$, $BD$, $AC$ hay $EF$, và $P$, $Q$, $R$ không thẳng hàng, nên các điều kiện của @thm:dan-concyclic đều được thỏa mãn trong mỗi lần áp dụng. Vậy $O$ nằm trên đường tròn $PQR$, và mọi đường tròn như thế đều đi qua $O \ne P$.
:::
