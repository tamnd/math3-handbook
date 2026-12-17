---
title: Lời giải
source: content/G2-classical-geometry/08-projective-plane/solutions.md
source_hash: "45cf08b6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rpp-perspective
1. Đường thẳng là $y = 3x - 7$, nên điểm ở vô cực của nó là lớp có hệ số góc $3$. Mọi đường thẳng $y = 3x + b$ đều đi qua nó.
2. Đường thẳng sinh bởi $(2, -1, 1)$. Mặt phẳng $x + y - z = 0$.
3. Điểm ở vô cực của các đường thẳng đứng, tức là đường thẳng qua $O$ theo phương $(0, 1, 0)$.
:::

::: answer chk:rpp-homogeneous
1. $(1, 2, 3) \times (1, 1, 1) = (-1, 2, -1)$, nên đường thẳng là $[1 : -2 : 1]$, tức là $x - 2y + z = 0$.
2. Có. Định thức là $1 \cdot (1 - 3) + 1 \cdot (2 - 0) = 0$. Thật vậy, $(2, 1, 3) = 2(1, 0, 1) + (0, 1, 1)$.
3. $[b : -a : 0] = [-3 : -2 : 0] = [3 : 2 : 0]$.
:::

::: answer chk:rpp-axioms
1. Mỗi đường thẳng có $6$ điểm, và mặt phẳng có $25 + 5 + 1 = 31$ điểm.
2. Đường thẳng qua $100$ và $011$ còn chứa tổng của chúng là $111$. Đó là đường trung tuyến từ góc $100$.
3. Mặt phẳng afin có cấp $5$, nên mặt phẳng mở rộng của nó có $31$ điểm và $31$ đường thẳng.
:::

::: answer chk:rpp-duality
1. Hai đường thẳng phân biệt bất kỳ gặp nhau tại đúng một điểm. Đây là P2.
2. Đối ngẫu là một tứ đỉnh toàn phần: $4$ điểm và $6$ đường thẳng, với $3$ đường thẳng qua mỗi điểm và $2$ điểm trên mỗi đường thẳng.
3. Các điểm $x$ với $x_1 + x_3 = 0$: $010$, $101$ và $111$.
:::

::: answer chk:rpp-desargues-pappus
1. Mười điểm, gồm $O$, sáu đỉnh, $P$, $Q$, $R$, và mười đường thẳng: $AA'$, $BB'$, $CC'$, sáu cạnh và đường thẳng $PQR$.
2. $P = [a - b] = [1 : -1 : 0]$.
3. Ở đây $ij = k$ và $k^{-1} = -k$, nên $-(ij)^{-1} = k$. Ngoài ra $ji = -k$ và $(-k)^{-1} = k$, nên $-(ji)^{-1} = -k$. Các hệ số góc $k$ và $-k$ khác nhau, như chứng minh đã nói.
:::

::: answer chk:rpp-topology
1. Điểm đối diện $(-\frac{3}{5}, -\frac{4}{5})$.
2. Có: phần bù của $z = 0$ là bản đồ $\mathbb{R}^2$, và $y = 0$ cắt nó thành $y > 0$ và $y < 0$. Không: trong $\mathbb{RP}^2$, một đường đi từ phía này sang phía kia có thể đi qua đường thẳng $z = 0$, theo @prop:rpp-line-not-separating.
3. $[3 : 4 : 1]$ nằm ngoài, vì $9 + 16 > 1$. Điểm $[1 : 0 : 0]$ cũng nằm ngoài, vì $1 > 0$. Nó nằm trên đường thẳng ở vô cực, đường thẳng này nằm ngoài đường cônic.
:::

::: answer chk:rpp-compute
1. Nghịch đảo của $3$ modulo $5$ là $2$, nên vectơ là $(4, 8, 6) = (4, 3, 1)$.
2. $(1, 2, 1) \times (3, 0, 1) = (2, 2, -6) = (2, 2, 4)$. Nghịch đảo của $4$ là $4$, nên đường thẳng là $(3, 3, 1)$, tức là $3x + 3y + z = 0$.
3. Mỗi đường thẳng có $5$ điểm khác điểm chung, và có $5 \cdot 4 \cdot 3 = 60$ bộ ba có thứ tự trên mỗi đường thẳng, nên có $60^2 = 3600$ cấu hình.
:::

## Bài tập

::: solution exr:rpp-join-example
$(1, 2, 1) \times (0, 1, 3) = (5, -3, 1)$, nên đường thẳng là $5x - 3y + z = 0$. Nó gặp $z = 0$ tại $(5, -3, 1) \times (0, 0, 1) = (-3, -5, 0)$, tức là điểm $[3 : 5 : 0]$.
:::

::: solution exr:rpp-infinity-example
Đường thẳng là $2x - y + 1 = 0$, nên điểm ở vô cực của nó là $[-1 : -2 : 0] = [1 : 2 : 0]$. Các đường thẳng khác qua nó là các đường thẳng $y = 2x + b$ với $b \ne 1$.
:::

::: solution exr:rpp-f5-count
Có $31$ điểm và $31$ đường thẳng. Mỗi đường thẳng có $6$ điểm, và $6$ điểm nằm trên $z = 0$: các điểm $[x : 1 : 0]$ với năm giá trị của $x$, và $[1 : 0 : 0]$.
:::

::: solution exr:rpp-dual-pappus
Cho $L \ne M$ là hai điểm, và cho $o$ là đường thẳng $LM$. Cho $a_1$, $a_2$, $a_3$ là các đường thẳng phân biệt qua $L$, và $b_1$, $b_2$, $b_3$ là các đường thẳng phân biệt qua $M$, tất cả đều khác $o$. Với $i \ne j$, cho $c_{ij}$ là đường thẳng qua các điểm $a_i \cap b_j$ và $a_j \cap b_i$. Khi đó các đường thẳng $c_{12}$, $c_{13}$, $c_{23}$ đi qua một điểm. Điều này đúng trong $\mathbf{P}^2(F)$ vì đối ngẫu của $\mathbf{P}^2(F)$ là $\mathbf{P}^2(F)$.
:::

::: solution exr:rpp-order-two
Cho $\Pi$ có cấp $2$, và bỏ đi một đường thẳng $\ell$. Theo @thm:rpp-affine-completion, phần còn lại là một mặt phẳng afin có $4$ điểm, trong đó mỗi đường thẳng có $2$ điểm. $6$ đường thẳng của nó là mọi cặp điểm, nên nó là mô hình bốn điểm của Chương 1, sai khác tên gọi các điểm. Theo phần 2 của định lý, $\Pi$ đẳng cấu với mặt phẳng mở rộng của mô hình bốn điểm. Điều này cũng đúng với mặt phẳng Fano, nên $\Pi$ đẳng cấu với mặt phẳng Fano.
:::

::: solution exr:rpp-affine-minus-line
Gọi cấu trúc này là $A$. Mỗi đường thẳng $m \ne \ell$ gặp $\ell$ tại một điểm, nên $m$ giữ lại ít nhất hai điểm, và hai đường thẳng có chung hai điểm thì bằng nhau. Vậy I1 và I2 suy ra từ P1. Với I3, nhiều nhất hai trong bốn điểm của P3 nằm trên $\ell$. Nếu nhiều nhất một điểm nằm trên đó, còn lại ba điểm. Nếu $\ell = CD$, lấy $A$, $B$ và điểm $X = AC \cap BD$, điểm này không nằm trên $AB$ cũng không nằm trên $CD$, như trong chứng minh của @thm:rpp-counts.

Hai đường thẳng $m, m' \ne \ell$ song song trong $A$ khi điểm chung của chúng trong $\Pi$ nằm trên $\ell$. Cho $P$ là một điểm của $A$ không nằm trên $m$, và $X = m \cap \ell$. Một đường thẳng qua $P$ song song với $m$ khi và chỉ khi nó đi qua $X$, nên $PX$ là đường song song duy nhất. Với đẳng cấu, gửi lớp của $m$ tới điểm $m \cap \ell$. Đây là một song ánh từ các lớp lên các điểm của $\ell$, vì mỗi điểm của $\ell$ nằm trên một đường thẳng khác $\ell$. Nó gửi đường thẳng ở vô cực tới $\ell$ và mỗi $\bar{m}$ tới $m$.
:::

::: solution exr:rpp-desargues-special
$A' = 2A$, $B' = 3B$ và $C' = 2C$, nên $A'$, $B'$, $C'$ nằm trên các đường thẳng $OA$, $OB$, $OC$. Các đường thẳng $AB$ và $A'B'$ là $x + y = 1$ và $3x + 2y = 6$, gặp nhau tại $P = (4, -3)$. Các đường thẳng $AC$ và $A'C'$ là $x = 1$ và $x = 2$, gặp nhau tại điểm ở vô cực $Q = [0 : 1 : 0]$. Các đường thẳng $BC$ và $B'C'$ là $y = 1$ và $x + 2y = 6$, gặp nhau tại $R = (4, 1)$. Cả ba điểm nằm trên đường thẳng $x = 4$, tức là $[1 : 0 : -4]$.
:::

::: hint exr:rpp-f7-pappus
Dùng Lines và LineOf. Mỗi đường thẳng có $8$ điểm, $7$ điểm trong số đó khác điểm chung của hai đường thẳng, nên một cặp đường thẳng cho $(7 \cdot 6 \cdot 5)^2 = 44100$ cấu hình có thứ tự. Có $\binom{57}{2} = 1596$ cặp đường thẳng, nên tổng cộng có $70383600$ cấu hình. Mỗi cấu hình mất vài micro giây.
:::

::: hint exr:rpp-desargues-lift
Các điểm $S$, $O$, $B$, $B'$ và $B''$ nằm trong một mặt phẳng, là mặt phẳng qua $S$ và đường thẳng $OB$. Vậy các đường thẳng $OB''$ và $SB'$ gặp nhau. Các tam giác $AB''C$ và $A'B'''C'$ phối cảnh từ $O$, và các mặt phẳng của chúng khác nhau và khác mặt phẳng $w = 0$. Phép chiếu từ $S$ biến $B''$ thành $B$, $B'''$ thành $B'$, và giữ cố định các điểm của $w = 0$. Nó biến đường thẳng thành đường thẳng, nên nó biến ba điểm thẳng hàng của mệnh đề thành $P$, $Q$ và $R$.
:::

::: solution exr:rpp-moulton-fails
Các đường thẳng $OA$, $OB$, $OC$ là $x = -2$, $y = 2x + 5$ và $y = \frac{2}{3}x + \frac{7}{3}$. Chúng không có hệ số góc âm, nên chúng là các đường thẳng thông thường, và chúng chứa $A'$, $B'$, $C'$. Các đường thẳng $AB$, $A'B'$, $AC$, $A'C'$ có hệ số góc $\frac{3}{2}$, $\frac{5}{4}$, $\frac{1}{3}$, $0$, nên chúng cũng là đường thẳng thông thường, và $P = (6, 14)$ và $Q = (4, 4)$ như trong $\mathbb{R}^2$.

Đường thẳng $BC$ có hệ số góc $-2$ phía trên trục và cắt trục tại $x = \frac{5}{2}$. Đường thẳng $B'C'$ có hệ số góc $-10$ và cắt trục tại $x = \frac{29}{10}$. Phía trên trục chúng không gặp nhau, vì các đường thẳng thông thường gặp nhau tại $(3, -1)$. Phía dưới trục chúng là $y = -(x - \frac{5}{2})$ và $y = -5(x - \frac{29}{10})$, gặp nhau tại $R = (3, -\frac{1}{2})$. Đường thẳng Moulton qua $P$ và $Q$ có hệ số góc $5$, nên nó là đường thẳng thông thường $y = 5x - 16$. Tại $x = 3$ nó có $y = -1$, nên nó không đi qua $R$.
:::

::: solution exr:rpp-counting-axioms
Cho $\ell$ là một đường thẳng. Hai đường thẳng phân biệt có chung nhiều nhất một điểm, vì hai điểm chỉ nằm trên một đường thẳng. Mỗi điểm trong $n + 1$ điểm của $\ell$ nằm trên $n$ đường thẳng khác $\ell$. Vậy có $(n + 1)n$ đường thẳng khác $\ell$ gặp $\ell$, và mỗi đường được đếm một lần. Đếm các cặp gồm một điểm và một đường thẳng qua nó, ta được $b(n + 1) = (n^2 + n + 1)(n + 1)$, trong đó $b$ là số đường thẳng. Vậy có $n^2 + n$ đường thẳng khác $\ell$, và mỗi đường đều gặp $\ell$.
:::

::: solution exr:rpp-fano-axiom
Viết $e_1$, $e_2$, $e_3$, $d$ cho bốn đỉnh. Cạnh $e_1 e_2$ là $z = 0$ và cạnh $e_3 d$ là $x = y$, nên chúng gặp nhau tại $[1 : 1 : 0]$. Tương tự, các điểm chéo còn lại là $[1 : 0 : 1]$ và $[0 : 1 : 1]$. Định thức của ba hàng này là $-2$. Nó bằng $0$ khi và chỉ khi $1 + 1 = 0$. Trong @fig:rpp-fano, các điểm $110$, $101$, $011$ nằm trên đường tròn.
:::

::: hint exr:rpp-desargues-space-converse
Các đường thẳng $AB$ và $A'B'$ gặp nhau, nên $A$, $B$, $A'$, $B'$ nằm trong một mặt phẳng, và các đường thẳng $AA'$ và $BB'$ gặp nhau. Vậy ba đường thẳng gặp nhau từng đôi một. Chúng không nằm trong một mặt phẳng, vì mặt phẳng đó sẽ chứa $A$, $B$, $C$ và $A'$, $B'$, $C'$. Bây giờ cho $Z = BB' \cap CC'$. Nếu $Z$ không nằm trên $AA'$, thì mặt phẳng qua $AA'$ và $Z$ chứa $BB'$ và $CC'$, vì mỗi đường đều gặp $AA'$ và đi qua $Z$.
:::

::: hint exr:rpp-moulton-affine
Cho $(x_1, y_1)$ và $(x_2, y_2)$ với $x_1 < x_2$. Nếu hệ số góc thông thường ít nhất là $0$, dùng đường thẳng thông thường. Nếu cả hai điểm nằm trên hoặc phía trên trục, dùng đường thẳng bị bẻ gãy có hệ số góc phía trên là $(y_2 - y_1)/(x_2 - x_1)$. Nếu cả hai nằm trên hoặc phía dưới trục, dùng hai lần hệ số góc này. Nếu $y_1 > 0 > y_2$, hệ số góc phía trên phải là $m = (2y_2 - y_1)/(x_2 - x_1)$, là một số âm. Với các đường song song, hai đường thẳng bị bẻ gãy có cùng hệ số góc phía trên là ảnh của nhau qua một phép tịnh tiến ngang. Hai đường thẳng có hệ số góc khác nhau gặp nhau ít nhất một lần theo định lý giá trị trung gian, và nhiều nhất một lần theo phần đầu.
:::

::: solution exr:rpp-bruck-ryser
Các số đến $30$ không phải là lũy thừa của số nguyên tố là $6$, $10$, $12$, $14$, $15$, $18$, $20$, $21$, $22$, $24$, $26$, $28$, $30$. Những số chia cho $4$ dư $1$ hoặc $2$ là $6$, $10$, $14$, $18$, $21$, $22$, $26$, $30$. Trong số đó, $10 = 9 + 1$, $18 = 9 + 9$ và $26 = 25 + 1$ là tổng của hai bình phương, và định lý loại trừ $6$, $14$, $21$, $22$ và $30$. Với $10$ đã bị loại trừ nhờ cuộc tìm kiếm của Lam, các trường hợp còn mở là $12$, $15$, $18$, $20$, $24$, $26$, $28$.
:::

::: solution exr:rpp-incidence-matrix
Phần tử $(i, k)$ của $MM^{T}$ là số đường thẳng chứa cả điểm $i$ và điểm $k$. Với $i = k$, nó bằng $n + 1$, theo @thm:rpp-counts. Với $i \ne k$, nó bằng $1$, theo P1. Vậy $MM^{T} = nI + J$. Vectơ toàn số một là một vectơ riêng của $J$ với giá trị riêng $N$, và các vectơ có tổng các phần tử bằng $0$ là các vectơ riêng với giá trị riêng $0$. Vậy $nI + J$ có giá trị riêng $n + N = (n + 1)^2$ một lần và $n$ với bội $N - 1$. Định thức $(n + 1)^2 n^{N - 1}$ của nó khác $0$, và nó bằng $\det(M)^2$, nên $M$ khả nghịch.
:::
