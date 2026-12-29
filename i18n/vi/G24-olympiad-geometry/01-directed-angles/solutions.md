---
title: "Lời giải"
source: content/G24-olympiad-geometry/01-directed-angles/solutions.md
source_hash: "0f87a5d4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dan-toolbox
1. @cor:cir-same-arc. Hãy kiểm tra rằng cả bốn điểm nằm trên một đường tròn và hai đỉnh nằm cùng phía đối với dây cung $AB$. Khi hai đỉnh nằm khác phía, @thm:cir-inscribed cho hai góc bù nhau.
2. $\lvert AB \rvert = \sqrt{25 + 144} = 13$, $\lvert AC \rvert = \sqrt{81 + 144} = 15$ và $\lvert BC \rvert = 14$. Tâm $O$ nằm trên đường trung trực $x = 7$ của $BC$, và $\lvert OB \rvert = \lvert OA \rvert$ cho $49 + y^2 = 4 + (12 - y)^2$, nên $O = (7, 33/8)$. Đường cao kẻ từ $A$ là đường thẳng $x = 5$. Đường cao kẻ từ $B$ vuông góc với $AC$, mà $AC$ có vectơ chỉ phương $(9, -12)$, nên nó là đường thẳng $3x - 4y = 0$. Hai đường cao cắt nhau tại $H = (5, 15/4)$.
3. Tam giác có một góc vuông, vì $5^2 + 12^2 = 13^2$. Diện tích của nó là $30$ và chu vi của nó là $30$, nên $r = 2$ theo @prop:ara-inradius. Cạnh huyền là một đường kính của đường tròn ngoại tiếp theo @cor:cir-semicircle (b), nên $R = 13/2$.
:::

::: answer chk:dan-lines
1. $\measuredangle(\ell, m) \equiv 40^\circ - 150^\circ = -110^\circ \equiv 70^\circ$ và $\measuredangle(m, \ell) \equiv 110^\circ$.
2. Theo @prop:dan-signed, $\measuredangle ABC \equiv -35^\circ \equiv 145^\circ$. Bộ ba $C$, $B$, $A$ chạy theo chiều kim đồng hồ, nên $\measuredangle CBA \equiv 35^\circ$.
3. Có. Theo quy tắc (i), $\measuredangle(m, \ell) \equiv -\measuredangle(\ell, m)$, và $-90^\circ \equiv 90^\circ$. Cả hai đều có nghĩa là $\ell \perp m$.
:::

::: answer chk:dan-circle
1. Theo @prop:dan-signed, $\measuredangle AXB \equiv 70^\circ$, và @thm:dan-concyclic cho $\measuredangle AYB \equiv 70^\circ$. Điểm $Y$ nằm ở phía bên kia, nên $A$, $Y$, $B$ chạy ngược chiều kim đồng hồ (@lem:dan-orientation (b)) và $\measuredangle AYB \equiv -\angle AYB$. Do đó $\angle AYB = 110^\circ$.
2. Nó cho biết $\measuredangle(\ell, m) \equiv 0$ hoặc $\measuredangle(\ell, m) \equiv 90^\circ$: hai đường thẳng song song, trùng nhau hoặc vuông góc với nhau.
3. $\lvert AB \rvert = \lvert AC \rvert$. Thật vậy, @prop:dan-tangent cho $\measuredangle(t, AB) \equiv \measuredangle ACB$, và $t \parallel BC$ cho $\measuredangle(t, AB) \equiv \measuredangle(BC, AB) = \measuredangle CBA$. Vậy $\measuredangle CBA \equiv \measuredangle ACB$, tức là $\measuredangle ABC \equiv \measuredangle BCA$ theo quy tắc (i), và @prop:dan-isosceles kết thúc chứng minh.
:::

::: answer chk:dan-one-proof
1. Đường thẳng tiếp xúc với $\Gamma_2$ tại $A$, nên $D = A$. Nó không phải là tiếp tuyến của $\Gamma_1$, nên $C$ là giao điểm thứ hai của nó với $\Gamma_1$.
2. Bước cuối dùng @thm:dan-concyclic, và định lý này cần $D$ và $B$ không nằm trên đường thẳng $FA$. Ngoài ra, ba điểm thẳng hàng không cùng nằm trên một đường tròn, nên khi đó khẳng định sẽ sai.
3. Ở bước cuối. Điểm $\sigma(X)$ nằm trên $FK$ và trên $GL$, và hai đường thẳng khác nhau có nhiều nhất một điểm chung, nên $\sigma(X) = X$. Nếu hai đường thẳng trùng nhau thì bước này không dùng được, và chính đề bài cũng không xác định điểm $X$.
:::

::: answer chk:dan-solution
1. Tiếp tuyến của $\Gamma_1$ tại $A$.
2. Chúng chạy theo chiều kim đồng hồ, nên các góc thông thường tại $C$ và $D$ là $40^\circ$ và $60^\circ$ theo @prop:dan-signed, và góc tại $B$ là $80^\circ$. Chúng không thể chạy ngược chiều kim đồng hồ: khi đó các góc tại $C$ và $D$ sẽ là $140^\circ$ và $120^\circ$, có tổng lớn hơn $180^\circ$.
3. Đường thẳng $AB$ chỉ cắt $\Gamma_1$ tại $A$ và $B$ (@cor:cir-line-twice). Điểm $C$ khác $B$, vì $B$ không nằm trên $a$, và $C \ne A$ theo giả thiết.
:::

## Lời giải các bài tập

::: solution exr:dan-read
$\measuredangle(\ell, m) \equiv 110^\circ - 30^\circ = 80^\circ$, $\measuredangle(m, \ell) \equiv -80^\circ \equiv 100^\circ$, $\measuredangle(m, n) \equiv 160^\circ - 110^\circ = 50^\circ$ và $\measuredangle(n, \ell) \equiv 30^\circ - 160^\circ = -130^\circ \equiv 50^\circ$. Kiểm tra: $\measuredangle(\ell, m) + \measuredangle(m, n) \equiv 130^\circ \equiv 160^\circ - 30^\circ = \measuredangle(\ell, n)$.
:::

::: solution exr:dan-triangle-numbers
Các điểm chạy ngược chiều kim đồng hồ, nên @prop:dan-signed cho $\measuredangle ABC \equiv -60^\circ \equiv 120^\circ$. Hai bộ ba $B, C, A$ và $C, A, B$ cũng chạy theo chiều đó (@lem:dan-orientation (a)), nên $\measuredangle BCA \equiv -70^\circ \equiv 110^\circ$ và $\measuredangle CAB \equiv -50^\circ \equiv 130^\circ$. Tổng là $360^\circ \equiv 0$. Theo quy tắc (i), $\measuredangle ACB \equiv -110^\circ \equiv 70^\circ$.
:::

::: solution exr:dan-true-false
(a) Đúng. $\measuredangle CBA = \measuredangle(BC, BA) \equiv -\measuredangle(BA, BC)$ theo quy tắc (i).

(b) Đúng. Theo @cor:dan-collinear với $P = B$ và $X = C$, các điểm $B$, $A$, $A'$ thẳng hàng, nên $A'$ nằm trên đường thẳng $BA$.

(c) Sai. Lấy $A = (1, 1)$, $B = (0, 0)$ và $C = (1, 0)$. Các đường thẳng $BA$ và $BC$ có góc nghiêng $45^\circ$ và $0^\circ$, nên $\measuredangle ABC \equiv -45^\circ \equiv 135^\circ$, nhưng $\angle ABC = 45^\circ$.
:::

::: solution exr:dan-two-diameters
Nếu $B = C$ hoặc $B = D$ thì hai trong ba điểm trùng nhau, và ba điểm nằm trên một đường thẳng. Nếu không thì $\angle ABC = \angle ABD = 90^\circ$ theo @cor:cir-semicircle (a), và quy tắc (iv) cho $\measuredangle(BC, BA) \equiv 90^\circ \equiv \measuredangle(BD, BA)$. Theo @cor:dan-collinear với $P = B$ và $\ell = BA$, các điểm $B$, $C$, $D$ thẳng hàng.
:::

::: solution exr:dan-quadrilateral-sum
Hai điểm liên tiếp thì khác nhau, nên các đường thẳng $AB$, $BC$, $CD$, $DA$ tồn tại, và $\measuredangle ABC = \measuredangle(AB, BC)$, $\measuredangle BCD = \measuredangle(BC, CD)$, $\measuredangle CDA = \measuredangle(CD, DA)$ và $\measuredangle DAB = \measuredangle(DA, AB)$. Theo quy tắc (ii), tổng là $\measuredangle(AB, AB)$, và góc này $\equiv 0$ theo quy tắc (iii).
:::

::: solution exr:dan-bisector-reflection
Gọi $\beta$, $\gamma$ và $\lambda$ là góc nghiêng của $AB$, $AC$ và $d$. Theo @pit:dan-order, $\lambda - \beta \equiv \gamma - \lambda$ với cả hai đường phân giác, nên $2\lambda - \beta \equiv \gamma$. Theo @prop:dan-reflection (a), đường thẳng $\sigma(AB)$ có góc nghiêng $\equiv \gamma$. Nó đi qua $\sigma(A) = A$, nên nó là đường thẳng $AC$ theo @lem:dan-direction (a). Bây giờ @prop:dan-reflection (b) cho $\measuredangle(AC, \sigma(\ell)) = \measuredangle(\sigma(AB), \sigma(\ell)) \equiv -\measuredangle(AB, \ell)$, và theo quy tắc (i), điều này trở thành $\measuredangle(AB, \ell) \equiv \measuredangle(\sigma(\ell), AC)$.
:::

::: solution exr:dan-halving-mistake
Khẳng định đầu đúng, theo @prop:dan-signed. Chỗ sai là phép chia cho 2 (@pit:dan-halving). Từ @prop:dan-centre, $2\measuredangle ACB \equiv 100^\circ$, nên $\measuredangle ACB \equiv 50^\circ$ hoặc $\measuredangle ACB \equiv 140^\circ$. Để biết giá trị nào đúng, lấy $C$ nằm cùng phía với $O$ đối với $AB$. Khi đó $\angle ACB = 40^\circ$ theo @thm:cir-inscribed (a), và $A$, $C$, $B$ chạy ngược chiều kim đồng hồ như $A$, $O$, $B$ (@lem:dan-orientation (b)), nên $\measuredangle ACB \equiv -40^\circ \equiv 140^\circ$. Theo @thm:dan-concyclic, $\measuredangle ACB \equiv 140^\circ$ với mọi điểm $C$ khác của đường tròn.
:::

::: solution exr:dan-tangent-parallel
Gọi đường thẳng song song đó là $p$. Hai đường thẳng $t$ và $AB$ khác nhau, vì $AB$ cắt đường tròn tại hai điểm, và cả hai đi qua $A$. Vậy $p$ không song song với $AB$, và cũng không song song với $AC$. Do đó các điểm $D$ và $E$ tồn tại, với $D \ne A, B$ và $E \ne A, C$. Đường thẳng $EB$ chỉ cắt $AB$ tại $B$ và chỉ cắt $AC$ tại $E$, nên $D$ và $C$ không nằm trên nó. Bây giờ
$$ \measuredangle EDB = \measuredangle(p, AB) \equiv \measuredangle(t, AB) \equiv \measuredangle ACB = \measuredangle ECB , $$
theo các quy tắc (ii) và (iii), @prop:dan-tangent và $CA = CE$ (cùng một đường thẳng). Cuối cùng, dùng @thm:dan-concyclic với dây cung $EB$.
:::

::: solution exr:dan-altitudes
Như trong lời giải của @ex:dan-reflected-orthocentre, $B$, $H$, $C$ khác nhau và không thẳng hàng. Gọi $K$ và $\rho$ là tâm và bán kính của đường tròn đi qua chúng (@prop:cir-three-points). Gọi $\sigma$ là phép đối xứng qua $BC$, và gọi $\Omega$ là đường tròn ngoại tiếp, có bán kính $R$. Theo @ex:dan-reflected-orthocentre, $H' = \sigma(H)$ nằm trên $\Omega$, và $H' \ne B, C$. Phép đối xứng giữ nguyên khoảng cách (@def:mov-rigid), nên $\sigma(K)$ cách đều $\sigma(B) = B$, $\sigma(C) = C$ và $H'$ một khoảng $\rho$. Đường tròn duy nhất đi qua $B$, $C$, $H'$ là $\Omega$, nên $\sigma(K) = O$ và $\rho = R$. Với hai đường tròn còn lại, chỉ cần đổi tên các đỉnh.
:::

::: solution exr:dan-meet-angle
Hai tâm $O_1 \ne O_2$ nằm trên đường trung trực $s$ của $AB$ (@thm:iso-perp-bisector). Phép đối xứng $\sigma$ qua $s$ biến $A$ thành $B$, giữ nguyên $O_1$ và $O_2$, và giữ nguyên khoảng cách, nên nó biến mỗi đường tròn thành chính nó. Đường thẳng $\sigma(t_1)$ đi qua $B$ và có đúng một điểm chung với $\sigma(\Gamma_1) = \Gamma_1$, nên nó là tiếp tuyến $u_1$ (@def:cir-tangent). Theo cùng cách đó, $\sigma(t_2) = u_2$. Theo @prop:dan-reflection (b), $\measuredangle(u_1, u_2) \equiv -\measuredangle(t_1, t_2)$. Khi $\measuredangle(t_1, t_2) \equiv x$, cả hai cặp đường thẳng đều tạo thành các góc thông thường $x$ và $180^\circ - x$.
:::

::: solution exr:dan-two-tangents
Gọi $t_C$ và $t_D$ là hai tiếp tuyến. Hai điểm $C$ và $D$ khác nhau, vì điểm chung khác $A$ của hai đường tròn là $B$, và $B$ không nằm trên $a$. Đường thẳng $a$ cắt $\Gamma_1$ tại hai điểm, nên $a \ne t_C$, và $t_C$ chỉ cắt $a$ tại $C$. Theo cùng cách đó, $t_D$ chỉ cắt $a$ tại $D$. Do đó $P$ không nằm trên $a$, và $B$ cũng không nằm trên $a$. Các điểm $C$, $A$, $B$ của $\Gamma_1$ khác nhau, và các điểm $D$, $A$, $B$ của $\Gamma_2$ cũng vậy. Theo quy tắc (ii) và @prop:dan-tangent, dùng tại $C$ trên $\Gamma_1$ và tại $D$ trên $\Gamma_2$,
$$ \measuredangle CPD = \measuredangle(t_C, t_D) \equiv \measuredangle(t_C, CA) + \measuredangle(DA, t_D) \equiv \measuredangle CBA - \measuredangle DBA \equiv \measuredangle CBD . $$
Theo @thm:dan-concyclic với dây cung $CD$, các điểm $P$, $C$, $B$, $D$ cùng nằm trên một đường tròn.

Nếu $a$ tiếp xúc với $\Gamma_1$ tại $A$ thì $C = A$ và $t_C = a$, nên bước “$t_C$ chỉ cắt $a$ tại $C$” không còn đúng. Khi đó $P = D$, và bốn điểm chỉ còn là ba điểm $A$, $B$, $D$.
:::

::: solution exr:dan-sketch
Đặt $p = PA$ và $q = PB$, và gọi $t$ là tiếp tuyến của $\Gamma_1$ tại $P$. Các điểm $P$, $A$, $B$ không thẳng hàng, nên $p$ và $q$ chỉ cắt nhau tại $P$, và $P$ không nằm trên $\Gamma_2$. Vậy $C \ne D$, $C \ne B$ và $D \ne A$.

Theo @prop:dan-tangent trên $\Gamma_1$, $\measuredangle(t, p) \equiv \measuredangle PBA = \measuredangle(q, AB)$. Vì vậy chỉ cần chứng minh $\measuredangle(CD, p) \equiv \measuredangle(q, AB)$; khi đó các quy tắc từ (i) đến (iii) cho $CD \parallel t$ hoặc $CD = t$. Mà $CD \ne t$: nếu $P$ nằm trên $CD$ thì đường thẳng này là $PC = p$, và khi đó $D = P$, nhưng $P$ không nằm trên $\Gamma_2$.

*Trường hợp $C \ne A$ và $D \ne B$.* Các điểm $A$, $B$, $C$, $D$ là bốn điểm khác nhau của $\Gamma_2$, và $C$, $B$ không nằm trên đường thẳng $DA$. Theo @thm:dan-concyclic, $\measuredangle(CD, p) = \measuredangle DCA \equiv \measuredangle DBA = \measuredangle(q, AB)$.

*Trường hợp $C = A$ và $D \ne B$.* Đường thẳng $p$ tiếp xúc với $\Gamma_2$ tại $A$, nên $\measuredangle(p, AD) \equiv \measuredangle ABD$ theo @prop:dan-tangent. Khi đó $\measuredangle(CD, p) = \measuredangle(AD, p) \equiv \measuredangle DBA = \measuredangle(q, AB)$.

*Trường hợp $C \ne A$ và $D = B$.* Đường thẳng $q$ tiếp xúc với $\Gamma_2$ tại $B$, nên $\measuredangle(q, BA) \equiv \measuredangle BCA = \measuredangle(CD, p)$.

*Trường hợp $C = A$ và $D = B$.* Lấy một điểm thứ ba $Y$ của $\Gamma_2$. Theo @prop:dan-tangent, $\measuredangle(p, AB) \equiv \measuredangle AYB$ và $\measuredangle(q, BA) \equiv \measuredangle BYA$. Vậy $\measuredangle(CD, p) = \measuredangle(AB, p) \equiv -\measuredangle AYB = \measuredangle BYA \equiv \measuredangle(q, AB)$.
:::

::: hint exr:dan-opening-lines
Viết $\measuredangle(CC', DD') \equiv \measuredangle(CC', CB) + \measuredangle CBD + \measuredangle(DB, DD')$ theo quy tắc (ii). Dùng @thm:dan-concyclic để chuyển số hạng đầu về điểm $A$ của $\Gamma_1$ và chuyển số hạng cuối về điểm $A$ của $\Gamma_2$. Bạn được $\measuredangle(AC', AB)$ và $\measuredangle(AB, AD')$, và $AC' = AD'$.
:::

::: hint exr:dan-locus
Với $\theta \equiv 0$, điều kiện nói rằng $X$ nằm trên đường thẳng $AB$, theo quy tắc (iii). Với $\theta \not\equiv 0$, lấy đường thẳng $t$ đi qua $A$ với $\measuredangle(t, AB) \equiv \theta$, và đường tròn đi qua $A$ và $B$ tiếp xúc với $t$. Tâm của nó nằm trên đường thẳng vuông góc với $t$ tại $A$ và trên đường trung trực của $AB$. Dùng @prop:dan-tangent, rồi dùng @thm:dan-concyclic theo cả hai chiều. Đáp án là đường tròn này bỏ đi $A$ và $B$.
:::

::: hint exr:dan-midpoint-circle
Gọi $K_1$, $K_2$ và $K$ là chân các đường vuông góc kẻ từ $O_1$, $O_2$ và $N$ đến $a$. Theo @thm:cir-chord-perp, $K_1$ và $K_2$ là trung điểm của $AC$ và $AD$. Khi $C = A$, đường thẳng $a$ là tiếp tuyến, và $K_1 = A$ theo @thm:cir-tangent-radius (b); điều tương tự đúng khi $D = A$. Hãy chỉ ra rằng $K$ là trung điểm của $K_1K_2$. Vậy $K$ là trung điểm của $AM$, và $NK \perp a$. Do đó $\lvert NM \rvert = \lvert NA \rvert$, kể cả khi $M = A$. Còn $\lvert NA \rvert = \lvert NB \rvert$, vì $N$ nằm trên đường trung trực của $AB$.
:::

::: hint exr:dan-imo1959
(a) Phép quay tâm $M$ góc $90^\circ$ biến $A$ thành $C$ cũng biến $F$ thành $B$, nên $AF \perp BC$. Vậy từ $N'$ ta nhìn hai đường chéo $AC$ và $FB$ dưới góc vuông. Khi $M$ là trung điểm của $AB$ thì $C = F$, và điểm này là cả $N$ lẫn $N'$. (b) Điểm $N$ nằm trên đường tròn đường kính $AB$, và $\measuredangle ANM \equiv \measuredangle ACM$ trong đường tròn thứ nhất. Điểm $M$ nằm giữa $A$ và $B$, nên đường thẳng $NM$ là đường phân giác trong của góc vuông tại $N$. Nó đi qua điểm chính giữa $S$ của cung $AB$ còn lại của đường tròn đó. (c) Trong hệ tọa độ có $A = (0, 0)$, $B = (1, 0)$ và $M = (m, 0)$, ta có $P = (m/2, m/2)$ và $Q = ((1 + m)/2, (1 - m)/2)$. Các trung điểm tạo thành đoạn thẳng không kể hai đầu mút, nằm trên đường thẳng $y = 1/4$, từ $x = 1/4$ đến $x = 3/4$.
:::
