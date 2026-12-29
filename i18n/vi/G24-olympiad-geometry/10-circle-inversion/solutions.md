---
title: "Lời giải"
source: content/G24-olympiad-geometry/10-circle-inversion/solutions.md
source_hash: "2d3a18e4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ivc-map
1. $\lvert OP' \rvert = 36/4 = 9$. Vì $9 > 6$ nên điểm $P'$ nằm bên ngoài $\Gamma$.
2. Điểm $(3, 4)$ có $\lvert P \rvert = 5 = k$, nên nó là ảnh của chính nó. Với $(1, 2)$, ta có $\lvert P \rvert^2 = 5$, và ảnh là $\tfrac{25}{5}(1, 2) = (5, 10)$.
3. Điểm $A'$ nằm trên tia $OA$ với $\lvert OA' \rvert = 16/2 = 8$, và $B'$ nằm trên tia $OB$ với $\lvert OB' \rvert = 16/8 = 2$. Góc $A'OB'$ vuông, nên $\lvert A'B' \rvert = \sqrt{64 + 4} = 2\sqrt{17}$. Theo công thức, ta được $16 \lvert AB \rvert / (2 \cdot 8) = \lvert AB \rvert = \sqrt{4 + 64}$, đúng bằng kết quả trên.
4. Giả sử tiếp tuyến cắt đường thẳng $OP$ tại $X$. Tam giác $OTX$ có góc vuông tại $T$, nên góc tại $O$ của nó nhọn. Nếu $X$ nằm trên tia đối thì góc này là $180^\circ - \angle POT$, một góc tù, và ta có mâu thuẫn.
:::

::: answer chk:ivc-circles
1. Chân đường vuông góc kẻ từ $O$ là $A = (2, 0)$, và $A' = (2, 0)$ vì $\lvert OA \rvert = k$. Ảnh là đường tròn đường kính $OA'$, có tâm $(1, 0)$ và bán kính $1$. Đường tròn này thiếu điểm $O$.
2. Ở đây $\operatorname{pow}(P, \omega) = -1$, $p = 24$ và $\lvert OP \rvert = 5$, nên vế phải là $256 \cdot (-1)/(24 \cdot 25) = -\tfrac{32}{75}$. Phương tích của ảnh $P' = (\tfrac{16}{5}, 0)$ đối với $\omega'$ là $(\tfrac{16}{5} - \tfrac{10}{3})^2 - \tfrac49 = \tfrac{4}{225} - \tfrac{100}{225} = -\tfrac{32}{75}$.
3. Theo @thm:ivc-line-circle (d) với $P = O$, ảnh là đường tròn có tâm $O$ và bán kính $36/3 = 12$.
4. Không. Theo @thm:ivc-line-circle (d), ảnh là đường tròn $h(\omega)$.
:::

::: answer chk:ivc-angles
1. Đường thẳng đi qua $O$, nên ảnh của nó là chính nó, theo @thm:ivc-line-circle (a). Đường tròn biến thành một đường thẳng song song với tiếp tuyến của nó tại $O$, theo (c). Theo @prop:ivc-tangent (b), hai ảnh là hai đường thẳng khác nhau và song song với nhau.
2. Theo @thm:ivc-orthogonal (a), một đường tròn như thế trực giao với $\Gamma$. Theo @prop:rax-orthogonal, bán kính $\rho$ của nó thỏa mãn $25 = 9 + \rho^2$, nên $\rho = 4$. Có đúng một đường tròn như thế.
3. Với $\omega_1$: $\lvert (5, 0) - (0, 0) \rvert^2 = 25 = 3^2 + 4^2$. Với $\omega_2$: $(5 - \tfrac74)^2 = \tfrac{169}{16} = 9 + \tfrac{25}{16}$. Vậy theo @prop:rax-orthogonal, ta được cả hai điều cần kiểm tra.
4. Có. Phép đối xứng qua đường nối tâm biến mỗi đường tròn thành chính nó và đổi chỗ hai điểm chung. Nó bảo toàn góc vuông, nên nó biến hai tiếp tuyến vuông góc với nhau tại $X$ thành hai tiếp tuyến vuông góc với nhau tại điểm thứ hai.
:::

::: answer chk:ivc-uses
1. Cả hai vế bằng $2$: $\lvert AC \rvert \lvert BD \rvert = \sqrt2 \cdot \sqrt2$ và $\lvert AB \rvert \lvert CD \rvert + \lvert AD \rvert \lvert BC \rvert = 1 + 1$. Các ảnh là $A' = (1, 0)$, $B' = (\tfrac12, \tfrac12)$ và $C' = (0, 1)$, và $B'$ là trung điểm của $A'C'$.
2. Điểm $D$ là tâm nghịch đảo, và nó không có ảnh. Ngoài ra, chứng minh có phép chia cho $\lvert DA \rvert$, $\lvert DB \rvert$ và $\lvert DC \rvert$.
3. $\rho = (3 - 1)/2 = 1$, $d = (3 + 1)/2 = 2$, và $\sin \alpha = \tfrac12$, nên $\alpha = 30^\circ$.
4. Ta cần $2n \cdot 72^\circ = 360^\circ m$, tức là $2n = 5m$. Các đường tròn của một chuỗi đôi một khác nhau, nên $n$ là nghiệm nhỏ nhất, $n = 5$ với $m = 2$: năm đường tròn, đi hai vòng quanh $O$.
:::

::: answer chk:ivc-vertex
1. Ở đây $s = \tfrac{15}{2}$ và $bc = 30$. Vậy $\lvert AK \rvert = 30/\tfrac{15}{2} = 4$ và $\lvert AK^* \rvert = 30/\tfrac72 = \tfrac{60}{7}$.
2. Điểm $N$ nằm trên $\Gamma$ và trên đường phân giác. Phép biến hình $\Phi$ biến đường phân giác thành chính nó và biến $\Gamma$ bỏ đi điểm $A$ thành đường thẳng $BC$. Vậy $\Phi(N) = D$, và $\lvert AD \rvert \lvert AN \rvert = bc$.
3. Phép nghịch đảo biến $B$ thành điểm của tia $AB$ cách $A$ một khoảng $bc/c = b$. Điểm này không phải là $C$, vì $C$ không nằm trên tia $AB$. Sau đó phép đối xứng biến nó thành điểm của tia $AC$ cách $A$ một khoảng $b$, tức là $C$.
4. Đường tròn bàng tiếp góc $B$ tiếp xúc với đường thẳng $AB$ tại một điểm nằm trên tia đối của tia $AB$, cách $A$ một khoảng $s - c$. Còn đường tròn ảnh tiếp xúc với chính tia $AB$.
:::

::: answer chk:ivc-olympiad
1. Nếu $P$ nằm bên ngoài tam giác thì $P$ có thể nằm ở phía kia của $AB$ hoặc $AC$. Khi đó các bộ ba đổi chiều, và hai hiệu của các góc định hướng không nhất thiết bằng nhau. Ngoài ra, $P$ có thể nằm trên $\Gamma$, và khi đó $P'$, $B'$, $C'$ thẳng hàng.
2. Điểm $H$ nằm giữa $A$ và $F$, nên $F$ nằm trên tia đối của tia $HA$. Phép nghịch đảo biến $A$ thành điểm của tia $HA$ cách $H$ một khoảng $k^2/\lvert HA \rvert = \lvert HF \rvert$. Phép quay nửa vòng biến điểm này thành $F$.
3. Gọi $B_1$ và $C_1$ là chân các đường cao kẻ từ $B$ và $C$. Tam giác này nhọn, nên $H$ nằm giữa $B$ và $B_1$, và nằm giữa $C$ và $C_1$. Theo @ex:rax-orthocentre, trong đó chân đường cao kẻ từ $A$ được gọi là $D$, các tích $\lvert HB \rvert \lvert HB_1 \rvert$, $\lvert HC \rvert \lvert HC_1 \rvert$ và $\lvert HA \rvert \lvert HF \rvert$ bằng nhau. Vậy $\Phi(B) = B_1$ và $\Phi(C) = C_1$, như trong câu 2.
:::

## Lời giải các bài tập

::: solution exr:ivc-ratio
Áp dụng @eq:ivc-distance cho $X$ và $A$. Vì $X' = X$ và $\lvert OX \rvert = k$ nên $\lvert XA' \rvert = k^2 \lvert XA \rvert / (k \lvert OA \rvert) = k \lvert XA \rvert / \lvert OA \rvert$. Ở đây $\lvert XA \rvert \ne 0$, vì $A$ không nằm trên $\Gamma$. Chia hai vế, ta được $\lvert XA \rvert / \lvert XA' \rvert = \lvert OA \rvert / k$. Với $k = 3$ và $\lvert OA \rvert = 1$, khoảng cách từ mỗi điểm của $\Gamma$ đến $A'$ gấp ba lần khoảng cách từ điểm đó đến $A$.
:::

::: solution exr:ivc-coordinates
Điểm $Q = k^2 P / \lvert P \rvert^2$ là $tP$ với $t = k^2/\lvert P \rvert^2 > 0$, nên nó nằm trên tia $OP$. Ngoài ra $\lvert OQ \rvert = t \lvert P \rvert = k^2 / \lvert OP \rvert$. Vậy $Q$ thỏa mãn @eq:ivc-product, và $Q = P'$ theo @def:ivc-inversion.
:::

::: solution exr:ivc-images
Ở đây $k^2 = 4$. Chân đường vuông góc kẻ từ $O$ đến đường thẳng $y = 1$ là $(0, 1)$, có ảnh là $(0, 4)$. Theo @thm:ivc-line-circle (b), ảnh của đường thẳng $y = 1$ là đường tròn có tâm $(0, 2)$ và bán kính $2$, bỏ đi điểm $O$. Đường thẳng $y = x$ đi qua $O$, nên ảnh của nó là chính đường thẳng đó bỏ đi điểm $O$, theo (a).

Đường tròn có tâm $(1, 0)$ đi qua $O$, và $OB$ với $B = (2, 0)$ là một đường kính. Vì $B' = B$ nên ảnh của nó là đường thẳng $x = 2$, theo (c). Đường tròn có tâm $(3, 0)$ có $p = 9 - 1 = 8$ và $\lambda = \tfrac12$. Theo (d), ảnh của nó có tâm $(\tfrac32, 0)$ và bán kính $\tfrac48 = \tfrac12$. Để thử lại, ta thấy $(2, 0)$ đứng yên và $(4, 0)$ biến thành $(1, 0)$.
:::

::: solution exr:ivc-compass
Lấy $O$ làm gốc tọa độ và $P = (d, 0)$ với $d > k/2$. Một điểm chung $(x, y)$ của hai đường tròn thỏa mãn $x^2 + y^2 = k^2$ và $(x - d)^2 + y^2 = d^2$. Trừ hai phương trình cho nhau, ta được $x = k^2/(2d)$. Số này nhỏ hơn $k$, nên có hai điểm $X$ và $Y$ với hoành độ $x$ này và $y = \pm\sqrt{k^2 - x^2} \ne 0$.

Phép đối xứng qua đường thẳng $XY$ nối hai tâm biến mỗi đường tròn trong hai đường tròn đi qua $O$ có tâm lần lượt là $X$ và $Y$ thành chính nó. Vậy nó biến điểm chung $O$ của chúng thành một điểm chung thứ hai, là ảnh đối xứng của $O$ qua $XY$. Điểm đó là $(2x, 0) = (k^2/d, 0)$, tức là $P'$ theo @exr:ivc-coordinates.
:::

::: solution exr:ivc-similar-triangles
Theo @eq:ivc-distance,
$$ \frac{\lvert B'C' \rvert}{\lvert BC \rvert} = \frac{k^2}{\lvert OB \rvert \lvert OC \rvert}, \qquad \frac{\lvert C'A' \rvert}{\lvert CA \rvert} = \frac{k^2}{\lvert OC \rvert \lvert OA \rvert}, \qquad \frac{\lvert A'B' \rvert}{\lvert AB \rvert} = \frac{k^2}{\lvert OA \rvert \lvert OB \rvert} . $$
Nếu hai tam giác đồng dạng theo thứ tự này thì ba tỉ số bằng nhau. Từ hai tỉ số đầu, ta được $\lvert OB \rvert = \lvert OA \rvert$, và từ hai tỉ số cuối, ta được $\lvert OC \rvert = \lvert OB \rvert$. Vậy $O$ là tâm đường tròn ngoại tiếp. Ngược lại, nếu $\lvert OA \rvert = \lvert OB \rvert = \lvert OC \rvert = R$ thì cả ba tỉ số bằng $k^2/R^2$. Khi đó $A'B'C'$ là một tam giác có các cạnh tỉ lệ với các cạnh của $ABC$, và hai tam giác đồng dạng theo @thm:smr-sss.
:::

::: solution exr:ivc-through-point
Cho $\sigma$ là một đường tròn đi qua $A$, và xét phép nghịch đảo có đường tròn nghịch đảo $\omega$. Nếu $\sigma$ trực giao với $\omega$ thì $\sigma$ là ảnh của chính nó theo @thm:ivc-orthogonal (a), nên $\sigma$ chứa $A'$. Ngược lại, giả sử $\sigma$ đi qua $A'$. Vì $A$ không nằm trên $\omega$ nên $A' \ne A$, và theo @thm:ivc-orthogonal (b), $\sigma$ trực giao với $\omega$.
:::

::: solution exr:ivc-chain-ratio
Trong chứng minh của @thm:ivc-steiner, $\sin\alpha = (R - r)/(R + r)$ với $0^\circ < \alpha < 90^\circ$. Một chuỗi gồm $n$ đường tròn khép kín sau đúng $m$ vòng có $2n\alpha = 360^\circ m$, nên $\alpha = 180^\circ m/n$ và $\sin\alpha = s$. Giải phương trình $(R - r)/(R + r) = s$ theo $R/r$, ta được $R/r = (1 + s)/(1 - s)$.

Ngược lại, cho $R/r = (1 + s)/(1 - s)$. Khi đó $\sin\alpha = s$. Vì $n \ge 2m + 1$ nên góc $180^\circ m/n$ nằm giữa $0^\circ$ và $90^\circ$, do đó $\alpha = 180^\circ m/n$. Với $0 < j < n$, góc $2j\alpha = 360^\circ jm/n$ không phải là bội của $360^\circ$, vì $n$ không chia hết $jm$. Vậy theo chứng minh của @thm:ivc-steiner, ta có $n$ đường tròn đôi một khác nhau, và chuỗi khép kín vì $2n\alpha = 360^\circ m$. Với $n = 6$ và $m = 1$, ta có $s = \tfrac12$ và $R/r = 3$.
:::

::: solution exr:ivc-incircle-image
Đường tròn nội tiếp tiếp xúc với $AB$ và $AC$ tại $F$ và $E$, với $\lvert AE \rvert = \lvert AF \rvert = s - a$ theo @prop:tcc-tangent-lengths. Vậy $\operatorname{pow}(A, \text{đường tròn nội tiếp}) = (s - a)^2$ theo @prop:rax-power, và $A$ nằm bên ngoài đường tròn nội tiếp. Theo @prop:ivc-power-circle, phép nghịch đảo có bán kính $s - a$ biến đường tròn nội tiếp thành chính nó.

Đường thẳng $BC$ không đi qua $A$, nên ảnh của nó là một đường tròn đi qua $A$, bỏ đi điểm $A$, theo @thm:ivc-line-circle (b). Đường thẳng $BC$ tiếp xúc với đường tròn nội tiếp tại $D \ne A$. Theo @prop:ivc-tangent (a), đường tròn ảnh tiếp xúc với đường tròn nội tiếp tại $D'$.
:::

::: solution exr:ivc-circumcentre-image
Gọi $\iota$ là phép nghịch đảo có tâm $A$ và $k^2 = bc$, và $\sigma$ là phép đối xứng qua đường phân giác, khi đó $\Phi = \sigma \circ \iota$. Gọi $A_1$ là điểm của $\Gamma$ sao cho $AA_1$ là một đường kính. Theo @thm:ivc-line-circle (c), $\iota$ biến $\Gamma$ thành đường thẳng $\ell_0$ đi qua $\iota(A_1)$ và vuông góc với $AO$. Ở đây $\lvert A\iota(A_1) \rvert = bc/(2R)$ và $\lvert A\iota(O) \rvert = bc/R$, và hai điểm này nằm trên cùng một tia gốc $A$. Vậy $\iota(A_1)$ là trung điểm của $A\iota(O)$, và $\iota(O)$ là ảnh đối xứng của $A$ qua $\ell_0$.

Theo @prop:ivc-root-bc (b), $\Phi$ biến $\Gamma$ bỏ đi điểm $A$ thành đường thẳng $BC$, nên $\sigma(\ell_0) = BC$. Phép đối xứng $\sigma$ giữ nguyên điểm $A$, và biến hai điểm đối xứng với nhau qua $\ell_0$ thành hai điểm đối xứng với nhau qua $\sigma(\ell_0)$. Vậy $\Phi(O) = \sigma(\iota(O))$ là ảnh đối xứng của $A$ qua $BC$. Do đó đường thẳng $\sigma(AO)$ đi qua $A$ và qua $\Phi(O) \ne A$, và nó là đường cao kẻ từ $A$.
:::

::: solution exr:ivc-pedal
Điểm $P$ không nằm trên $\Gamma$, nên nó khác $A$, $B$ và $C$. Theo @eq:ivc-distance và @prop:tcc-pedal-sides,
$$ \lvert B'C' \rvert = \frac{k^2 a}{\lvert PB \rvert \lvert PC \rvert} = \frac{2R k^2}{\lvert PA \rvert \lvert PB \rvert \lvert PC \rvert} \cdot \frac{a \lvert PA \rvert}{2R} = \frac{2R k^2}{\lvert PA \rvert \lvert PB \rvert \lvert PC \rvert} \, \lvert P_b P_c \rvert , $$
và tương tự với hai cạnh kia. Các điểm $A'$, $B'$, $C'$ không thẳng hàng. Thật vậy, nếu chúng thẳng hàng thì theo @thm:ivc-line-circle, $A$, $B$, $C$, $P$ nằm trên một đường tròn hoặc một đường thẳng, điều này sai. Vậy $A'B'C'$ là một tam giác có các cạnh tỉ lệ với $\lvert P_b P_c \rvert$, $\lvert P_c P_a \rvert$, $\lvert P_a P_b \rvert$. Khi đó các độ dài này cũng thỏa mãn bất đẳng thức tam giác ngặt, và theo @thm:smr-sss, hai tam giác đồng dạng, trong đó $A'$ ứng với $P_a$.
:::

::: solution exr:ivc-right-angle
Gọi $\omega_1$ và $\omega_2$ là hai đường tròn và $\ell$ là đường thẳng. Nếu $T$ nằm trên $\ell$ thì $\ell$ cắt $\omega_1$ tại $A$ và $T$, nên $T = A$, và tương tự $T = B$, điều này sai. Vậy $T$ không nằm trên $\ell$. Xét phép nghịch đảo có tâm $T$ và bán kính tùy ý. Theo @prop:ivc-tangent (b), $\omega_1'$ và $\omega_2'$ là hai đường thẳng khác nhau và song song với nhau. Ảnh $\ell'$ là một đường tròn đi qua $T$, theo @thm:ivc-line-circle (b). Theo @prop:ivc-tangent (a), $\ell'$ tiếp xúc với $\omega_1'$ tại $A'$ và với $\omega_2'$ tại $B'$.

Theo @thm:cir-tangent-radius, các bán kính của $\ell'$ đến $A'$ và đến $B'$ vuông góc với hai đường thẳng song song. Vậy chúng nằm trên một đường thẳng đi qua tâm của $\ell'$, và $A'B'$ là một đường kính của $\ell'$. Điểm $T$ nằm trên $\ell'$ và khác $A'$ và $B'$, nên $\angle A'TB' = 90^\circ$ theo @cor:cir-semicircle. Các tia $TA'$ và $TB'$ là các tia $TA$ và $TB$, nên $\angle ATB = 90^\circ$.
:::

::: solution exr:ivc-euler
Đường tròn nội tiếp có các tiếp điểm $D$, $E$, $F$ trên $BC$, $CA$, $AB$, và nó là đường tròn nghịch đảo. Vì $\lvert AE \rvert = \lvert AF \rvert$ và $\lvert IE \rvert = \lvert IF \rvert$ nên đường thẳng $AI$ là đường trung trực của $EF$. Gọi $X$ là giao điểm của nó với $EF$, tức là trung điểm của $EF$. Tam giác $IEA$ có góc vuông tại $E$ (@thm:cir-tangent-radius), và $EX$ là đường cao của nó. Từ hai tam giác đồng dạng $IXE$ và $IEA$, ta được $\lvert IX \rvert \lvert IA \rvert = \lvert IE \rvert^2 = r^2$, với $X$ nằm trên tia $IA$. Vậy $A' = X$.

Tương tự, $B'$ và $C'$ là trung điểm của $FD$ và $DE$. Điểm $I$ nằm bên trong tam giác, nên nằm bên trong $\Gamma$ như trong @ex:ivc-imo1996, và $\Gamma$ không đi qua $I$. Vậy $\Gamma'$ là đường tròn đi qua trung điểm của ba cạnh của $DEF$. Tam giác trung bình của $DEF$ có các cạnh bằng một nửa các cạnh tương ứng của $DEF$, nên đường tròn này có bán kính $r/2$. Theo @thm:ivc-line-circle (d), bán kính này cũng bằng $r^2 R / \lvert p \rvert$ với $p = \operatorname{pow}(I, \Gamma) = \lvert OI \rvert^2 - R^2 < 0$. Vậy $R^2 - \lvert OI \rvert^2 = 2Rr$.
:::

::: solution exr:ivc-chain-touch-points
Nếu hai đường tròn đã cho có cùng tâm $Z$ thì không cần phép nghịch đảo, và ta áp dụng các dòng sau cho chính chuỗi đã cho. Nếu hai tâm khác nhau, xét phép nghịch đảo có tâm là điểm giới hạn $L$ như trong chứng minh của @thm:ivc-steiner. Chuỗi biến thành một chuỗi đối với hai đường tròn có cùng tâm $Z$ và bán kính $R > r$, và sự tiếp xúc tại các điểm khác $L$ được bảo toàn. Ở đó các đường tròn của chuỗi có bán kính $\rho = (R - r)/2$, và tâm của chúng cách $Z$ một khoảng $d = (R + r)/2$. Hai đường tròn cạnh nhau có bán kính bằng nhau, nên chúng tiếp xúc với nhau tại trung điểm $T$ của đoạn nối hai tâm. Áp dụng @thm:pyt-similar cho tam giác $Z T P_1$, ta được $\lvert ZT \rvert^2 = d^2 - \rho^2 = Rr$.

Vậy mọi tiếp điểm nằm trên đường tròn có tâm $Z$ và bán kính $\sqrt{Rr}$. Khi thực hiện phép nghịch đảo hai lần, mọi điểm trở về chỗ cũ, nên các tiếp điểm của chuỗi đã cho là ảnh của các điểm này. Điểm $L$ nằm bên ngoài đường tròn có tâm $Z$ và bán kính $R$, và $\sqrt{Rr} < R$, nên $L$ không nằm trên đường tròn chứa các tiếp điểm. Theo @thm:ivc-line-circle (d), ảnh của đường tròn này là một đường tròn.
:::

::: hint exr:ivc-arbelos
Gọi $\alpha$ và $\beta$ là các đường tròn đường kính $AC$ và $AB$. Chúng tiếp xúc với nhau tại $A$, và tiếp tuyến tại $A$ vuông góc với $AC$.

Trước hết, xét phép nghịch đảo có tâm $A$ và bán kính tùy ý. Khi đó $\alpha'$ và $\beta'$ là hai đường thẳng song song nằm cùng một phía đối với $A$ (@prop:ivc-tangent (b)), và $\gamma_0'$ là một đường tròn nằm giữa hai đường thẳng này và tiếp xúc với cả hai. Giả sử $\gamma_{j-1}'$ là một đường tròn tiếp xúc với cả hai đường thẳng. Nếu $\gamma_j$ đi qua $A$ thì nó tiếp xúc với $\alpha$ và $\beta$ tại $A$. Khi đó $\gamma_j'$ là một đường thẳng song song với $\alpha'$ và tiếp xúc với $\gamma_{j-1}'$, nên nó là $\alpha'$ hoặc $\beta'$, điều này sai. Vậy mỗi $\gamma_j'$ là một đường tròn nằm giữa hai đường thẳng, và $A$ nằm bên ngoài nó. Khi đó, như trong chứng minh của @thm:ivc-steiner, $A$ nằm bên ngoài $\gamma_n$.

Bây giờ xét phép nghịch đảo có tâm $A$ và $k^2 = \operatorname{pow}(A, \gamma_n)$. Khi đó $\gamma_n$ biến thành chính nó (@prop:ivc-power-circle), và $\alpha'$ và $\beta'$ là hai đường thẳng song song và vuông góc với $AC$ (@prop:ivc-tangent (b), @thm:ivc-line-circle (c)). Mỗi $\gamma_j'$ tiếp xúc với cả hai đường thẳng, nên tất cả có cùng bán kính $w$, bằng một nửa khoảng cách giữa hai đường thẳng, và $w = r_n$.

Đường tròn $\gamma_0$ đối xứng qua đường thẳng $AC$, và ta có thể đổi thứ tự của phép đối xứng qua $AC$ và phép nghịch đảo có tâm $A$ mà kết quả không đổi. Vậy tâm của $\gamma_0'$ nằm trên $AC$. Tâm của các đường tròn $\gamma_j'$ nằm trên đường thẳng song song và cách đều $\alpha'$ và $\beta'$, và hai đường tròn cạnh nhau có hai tâm cách nhau $2w$. Hai đường tròn $\gamma_{j-1}'$ và $\gamma_{j+1}'$ khác nhau, nên các tâm đi theo một chiều. Vậy tâm của $\gamma_n' = \gamma_n$ cách $AC$ một khoảng $2nw = 2nr_n$.
:::

::: solution exr:ivc-imo1985
Đề thi chính thức in $EBN$ thay cho $KBN$ [@imo1985]. Gọi $\omega$ là đường tròn có tâm $O$ và $\rho$ là bán kính của nó. Điểm $K$ nằm giữa $A$ và $B$, nên $B$ nằm bên ngoài $\omega$ theo @lem:cir-inside, và $p = \operatorname{pow}(B, \omega) = \lvert BK \rvert \lvert BA \rvert = \lvert BN \rvert \lvert BC \rvert > 0$. Xét phép nghịch đảo có tâm $B$ và $k^2 = p$. Theo @prop:ivc-power-circle, phép này đổi chỗ $K$ và $A$, và đổi chỗ $N$ và $C$.

Đường tròn $ABC$ biến thành đường thẳng $KN$, và đường tròn $KBN$ biến thành đường thẳng $AC$. Hai đường thẳng này khác nhau, vì $K$ không nằm trên $AC$. Vậy $M' = P$ là giao điểm của $KN$ và $AC$, và $M$ và $P$ nằm trên cùng một tia gốc $B$, với $\overline{BM} \cdot \overline{BP} = p$. Đường thẳng $AC$ cắt $\omega$ và đường tròn $ABC$ tại $A$ và $C$, còn đường thẳng $PB$ cắt đường tròn $ABC$ tại $B$ và $M$. Áp dụng @prop:rax-power cho cả hai đường tròn, ta được
$$ \operatorname{pow}(P, \omega) = \overline{PA} \cdot \overline{PC} = \overline{PM} \cdot \overline{PB} . $$

Đặt một cái thước trên đường thẳng $BP$ với $B$ ở số $0$, $M$ ở số $m$ và $P$ ở số $t \ne 0$. Khi đó $\operatorname{pow}(B, \omega) = mt$, nên $\operatorname{pow}(P, \omega) - \operatorname{pow}(B, \omega) = (m - t)(-t) - mt = t^2 - 2mt$. Gọi $f$ là số ứng với chân đường vuông góc kẻ từ $O$ đến $BP$. Theo định lý Pythagoras, $\lvert OP \rvert^2 - \lvert OB \rvert^2 = (t - f)^2 - f^2 = t^2 - 2ft$. Hai vế trái bằng nhau, vì $\operatorname{pow}(X, \omega) = \lvert OX \rvert^2 - \rho^2$. Vậy $f = m$, và chân đường vuông góc đó là $M$.

Ta còn phải chỉ ra rằng $O \ne M$. Hai điểm $K$ và $N$ nằm cùng phía đối với $AC$, nên $P$ không nằm giữa chúng, và $P$ nằm bên ngoài $\omega$ theo @lem:cir-inside. Vậy $t(t - m) = \operatorname{pow}(P, \omega) > 0$, và ta cũng có $mt = p > 0$. Nếu $O = M$ thì $\rho^2 = \lvert OB \rvert^2 - p = m(m - t) > 0$. Nhưng $m$ và $t$ cùng dấu, nên $t(t - m)$ và $m(m - t)$ không thể cùng dương. Vậy $O \ne M$, và $\angle OMB = 90^\circ$.
:::

::: solution exr:ivc-imo1993
Xét phép nghịch đảo có tâm $C$ và $k = 1$. Theo @eq:ivc-distance, $\lvert A'D' \rvert = \lvert AD \rvert / (\lvert CA \rvert \lvert CD \rvert)$ và $\lvert B'D' \rvert = \lvert BD \rvert / (\lvert CB \rvert \lvert CD \rvert)$. Từ giả thiết $\lvert AC \rvert \lvert BD \rvert = \lvert AD \rvert \lvert BC \rvert$, ta được $\lvert A'D' \rvert = \lvert B'D' \rvert$.

Điểm $D$ không nằm trên các đường thẳng $CA$ và $CB$. Theo @lem:ivc-similar (b) và @prop:dan-laws, $\measuredangle A'D'C \equiv \measuredangle CAD$ và $\measuredangle CD'B' \equiv \measuredangle DBC$. Vậy $\measuredangle A'D'B' \equiv \measuredangle CAD + \measuredangle DBC$. Áp dụng @prop:dan-triangle-sum cho hai tam giác $CAD$ và $DBC$, ta thấy tổng này là $\measuredangle CDA + \measuredangle ACD + \measuredangle DCB + \measuredangle BDC \equiv \measuredangle BDA + \measuredangle ACB$.

Giả sử $A$, $B$, $C$ chạy theo chiều kim đồng hồ. Điểm $D$ nằm ở phía chứa $C$ của $AB$, nên $B, D, A$ chạy theo chiều kim đồng hồ và $A, C, B$ chạy ngược chiều kim đồng hồ (@lem:dan-orientation). Theo @prop:dan-signed, $\measuredangle A'D'B' \equiv \angle ADB - \angle ACB = 90^\circ$. Với chiều còn lại, ta được $-90^\circ \equiv 90^\circ$.

Vậy $A'D'B'$ là một tam giác vuông cân, và $\lvert A'B' \rvert = \sqrt2 \, \lvert A'D' \rvert$. Theo @eq:ivc-distance, đẳng thức này có nghĩa là $\lvert AB \rvert \lvert CD \rvert = \sqrt2 \, \lvert AD \rvert \lvert BC \rvert = \sqrt2 \, \lvert AC \rvert \lvert BD \rvert$. Tỉ số cần tìm là $\sqrt2$.

Hai đường tròn $ACD$ và $BCD$ đi qua $C$. Theo @thm:ivc-line-circle (c), ảnh của chúng là các đường thẳng $A'D'$ và $B'D'$, lần lượt song song với tiếp tuyến của chúng tại $C$. Hai đường thẳng này vuông góc với nhau, nên hai tiếp tuyến cũng vuông góc với nhau.
:::
