---
title: "Lời giải"
source: content/S16-euclidean-geometry/11-constructions/solutions.md
source_hash: "6833f4a3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cns-rules
1. Ở đây $|r - s| = 3$ và $r + s = 11$. Với $d = 2$ thì không có điểm chung nào, vì $2 < 3$: đường tròn nhỏ nằm trong đường tròn lớn. Với $d = 12$ cũng không có, vì $12 > 11$. Với $d = 5$ thì có hai điểm chung, theo @prop:cns-two-circles.
2. Hai điểm chung $P$ và $Q$ ở cùng một phía cho hai tam giác bằng nhau $ABP$ và $ABQ$ theo trường hợp c.c.c. Khi đó $\angle BAP = \angle BAQ$ ở cùng một phía, nên các tia $AP$ và $AQ$ trùng nhau, và $AP = AQ$ cho $P = Q$.
3. Không: $3 + 4 = 7 < 8$. Có: $5 + 5 = 10 > 9$, và 9 là cạnh dài nhất.
:::

::: answer chk:cns-basic
1. Trường hợp c.c.c (@thm:cgr-sss), cho hai tam giác $BPQ$ và $EXY$.
2. Không dùng được bán kính 3 cm: khi đó $d = 6 = r + s$, và hai đường tròn chỉ tiếp xúc nhau tại trung điểm, nên chúng không cho một đường thẳng nào. Với 4 cm thì được: $0 < 6 < 8$.
3. Cát tuyến $m$ tạo các góc vuông với cả hai đường thẳng, nên các góc so le trong bằng nhau, và @thm:pll-alternate-parallel cho $n \parallel \ell$. Tiên đề song song chỉ cho phép có một đường song song đi qua $P$.
:::

::: answer chk:cns-triangles-tangents
1. Tổng hai góc là $185^\circ \ge 180^\circ$. Hai tia không cắt nhau ở phía mà chúng được vẽ, và không có tam giác nào, theo định lý tổng các góc.
2. Một. Đường tròn tâm $B$ bán kính 10 cắt đường thẳng $AF$ tại chính $A$ và tại điểm $C$ với $AC = 2 \cdot 5\sqrt3 = 10\sqrt3$. Chỉ có $C$ cho một tam giác, và đó là tam giác cân.
3. $\sqrt{13^2 - 5^2} = 12$ cm.
:::

::: answer chk:cns-lengths
1. Chia đơn vị thành ba phần bằng nhau bằng @prop:cns-divide và lấy hai phần. Hoặc dùng @prop:cns-fourth với $a = 3$, $b = 2$ và $c = 1$.
2. $HC = \sqrt{9 \cdot 1} = 3$.
3. Có: $2 = 1 + 1$, rồi $\sqrt2$, rồi $1 + \sqrt2$, rồi căn bậc hai của nó, theo @thm:cns-field. Không: nếu $\sqrt\pi$ nhận được theo cách này thì $\pi = \sqrt\pi \cdot \sqrt\pi$ cũng vậy, và khi đó $\pi$ là nghiệm của một đa thức với hệ số nguyên, trái với @thm:cns-lindemann.
:::

::: answer chk:cns-impossible
1. Cạnh $3\sqrt[3]{2}$, vì $(3\sqrt[3]{2})^3 = 2 \cdot 27$.
2. Có. Một phần ba của nó là $15^\circ$, bằng một nửa của $30^\circ$, và $30^\circ$ bằng một nửa góc của tam giác đều.
3. Đa giác đều 12 cạnh ($12 = 4 \cdot 3$), 20 cạnh ($20 = 4 \cdot 5$) và 51 cạnh ($51 = 3 \cdot 17$) dựng được. Đa giác đều 14 cạnh thì không: $14 = 2 \cdot 7$, và 7 không có dạng $2^{2^k} + 1$.
:::

## Bài tập

::: solution exr:cns-which-meet
Theo @prop:cns-two-circles và @exr:cns-touching. (a) $2 < 7 < 8$: hai điểm. (b) $9 > 8$: không có điểm nào. (c) $1 < 2$: không có điểm nào, đường tròn nhỏ nằm trong đường tròn lớn. (d) $d = 2 = |r - s|$: một điểm, tại đó hai đường tròn tiếp xúc nhau. (e) $0 < 0.5 < 8$: hai điểm.
:::

::: solution exr:cns-words
(a) Sai. Hai đường tròn bán kính $r$ có tâm cách nhau $d$ chỉ cắt nhau khi $d \le 2r$.

(b) Đúng. Với bán kính $r > \frac12 AB$, điều kiện $0 < AB < 2r$ của Tiên đề 8 được thỏa mãn, và chứng minh của @prop:cns-perp-bisector vẫn đúng.

(c) Đúng, theo @prop:cns-angle-bisector.

(d) Sai. Một số góc chia ba được, chẳng hạn góc $90^\circ$. Không có phép dựng nào dùng được cho mọi góc.

(e) Đúng. Một phân số $\frac{m}{n}$ là thương của hai tổng các đơn vị, nên nó dựng được theo @thm:cns-field.

(f) Sai. Thước thẳng và compa không dựng được chính xác $\sqrt[3]{2}$. Các dụng cụ khác thì làm được: một thước có vạch, hoặc các đường cong của Menaechmus. Hơn nữa, làm một hình lập phương có thể tích gần gấp đôi thì rất dễ.
:::

::: solution exr:cns-steps
(a) Tam giác vuông có hai cạnh góc vuông 1 và 2 (đường vuông góc tại đầu mút của một đoạn thẳng dài 2) có cạnh huyền $\sqrt5$. Hoặc dùng @prop:cns-root với $a = 5$.

(b) @prop:cns-root với $a = 6$.

(c) Chia đơn vị thành bốn phần bằng nhau (@prop:cns-divide, hoặc chia đôi hai lần) và lấy ba phần.

(d) Đường chéo của hình vuông đơn vị là $\sqrt2$; sao chép đơn vị lên phần kéo dài của nó.

(e) @prop:cns-root với $a = 3$ cho $\sqrt3$; dùng @prop:cns-root lần nữa, với $a = \sqrt3$, cho $\sqrt{\sqrt3} = \sqrt[4]{3}$.
:::

::: solution exr:cns-angles
(a) Một góc của tam giác đều ở @prop:cns-equilateral. (b) Chia đôi góc $60^\circ$ (@prop:cns-angle-bisector). (c) Chia đôi góc $30^\circ$. (d) Dựng một đường vuông góc (@prop:cns-perpendiculars) và chia đôi góc vuông. (e) Đặt góc $45^\circ$ và góc $30^\circ$ cạnh nhau bằng @prop:cns-copy-angle, hoặc lấy góc giữa một đường vuông góc và một tia tạo với nó góc $15^\circ$. (f) Chia đôi góc $45^\circ$.
:::

::: solution exr:cns-touching
Cho $d = r + s$, và gọi $X$ là một điểm chung. Nếu $X$ không nằm trên đường thẳng $AB$ thì bất đẳng thức tam giác trong tam giác $ABX$ cho $d < r + s$. Vậy $X$ nằm trên đường thẳng đó. Đặt thước lên đường thẳng với $A$ ở vạch 0 và $B$ ở vạch $d$, và gọi $x$ là số ứng với $X$. Khi đó $|x| = r$ và $|x - d| = s$. Nếu $x = -r$ thì $s = r + d > d$, trái với $d = r + s$. Vậy $x = r$, và thật vậy $|r - d| = d - r = s$. Vậy có đúng một điểm chung, là điểm ứng với số $r$, và nó nằm giữa $A$ và $B$ vì $0 < r < d$.

Nếu $d = |r - s|$, giả sử $r > s$, thì lập luận tương tự cho đúng một điểm chung, là điểm ứng với số $r$. Lúc này $r > d$, nên điểm này nằm trên tia $AB$, ở phía bên kia của $B$. Đường tròn nhỏ nằm trong đường tròn lớn và tiếp xúc với nó tại điểm đó.
:::

::: solution exr:cns-same-side
Ta có $D'B = D'C$ và $AB = AC$. Nếu $D' \ne A$ thì theo @cor:iso-two-points, đường thẳng $AD'$ là đường trung trực của $BC$. Nó đi qua trung điểm $M$ của $BC$, và tia $AM$ chia đôi góc (@cor:cgr-isosceles-half). Vậy đường thẳng $AD'$ chứa tia phân giác. $D' = A$ xảy ra khi $AB = BC$, tức là khi $ABC$ là tam giác đều và góc bằng $60^\circ$.
:::

::: solution exr:cns-square
Dựng các đường vuông góc với $AB$ tại $A$ và tại $B$ (@prop:cns-perpendiculars (a)). Trên cùng một nửa mặt phẳng bờ $AB$, lấy $D$ trên đường thứ nhất và $C$ trên đường thứ hai với $AD = BC = AB$. Các đường thẳng $AD$ và $BC$ đều vuông góc với $AB$, nên chúng song song (@cor:pll-corresponding-parallel). Vậy các cạnh $AD$ và $BC$ song song và bằng nhau, và $C$, $D$ nằm cùng phía đối với $AB$, nên $ABCD$ là hình bình hành (@thm:pgm-tests). Các cạnh đối của nó bằng nhau, nên cả bốn cạnh đều bằng $AB$. Các góc của nó tại $A$ và $B$ là góc vuông, và các góc đối bằng nhau (@thm:pgm-properties), nên cả bốn góc đều là góc vuông. Vậy $ABCD$ là hình vuông.
:::

::: solution exr:cns-hexagon
Đường tròn tâm $A_k$ bán kính $r$ cắt đường tròn thứ nhất tại hai điểm (Tiên đề 8 với $0 < r < 2r$), và ta lấy điểm không phải là $A_{k-1}$. Mỗi tam giác $O A_k A_{k+1}$ có ba cạnh bằng $r$, nên nó là tam giác đều, và $\angle A_k O A_{k+1} = 60^\circ$. Sáu góc tại $O$ nối tiếp nhau quanh $O$, theo cùng một chiều, và $6 \cdot 60^\circ = 360^\circ$. Vậy tia $O A_7$ là tia $O A_1$, và $A_7 = A_1$. Cả sáu cạnh đều bằng $r$, và mỗi góc của lục giác bằng $60^\circ + 60^\circ = 120^\circ$, là tổng của hai góc của các tam giác đều. Vậy lục giác là lục giác đều.
:::

::: solution exr:cns-perp-end
Điểm $E$ nằm trên tia $DC$, ở phía bên kia của $C$, với $CE = CD$. Điểm $A$ nằm trên đường tròn đường kính $DE$, và $A \ne D$. Ngoài ra $A \ne E$: nếu không thì $AD$ là một đường kính, và trung điểm $C$ của nó nằm trên đường thẳng $AB$. Theo @cor:cir-semicircle (a), $\angle DAE = 90^\circ$, nên $AE$ vuông góc với đường thẳng $AD$, chính là đường thẳng $AB$.

Nếu đường tròn chỉ cắt đường thẳng $AB$ tại $A$ thì đường thẳng này là tiếp tuyến tại $A$. Khi đó $CA \perp AB$ theo @thm:cir-tangent-radius (b), và đường thẳng $AC$ đã là đường vuông góc cần dựng.
:::

::: solution exr:cns-ssa-count
Gọi $F$ là chân đường vuông góc kẻ từ $B$ đến cạnh kia của góc. Tam giác $ABF$ có các góc $45^\circ$, $45^\circ$, $90^\circ$ và cạnh huyền bằng 8, nên $BF = AF = \frac{8}{\sqrt2} = 4\sqrt2 \approx 5.66$ (@prop:pyt-special). Đường tròn tâm $B$ bán kính $a$ cắt đường thẳng $AF$ tại các điểm cách $F$ một khoảng $\sqrt{a^2 - 32}$.

- $a < 4\sqrt2$: không có tam giác nào.
- $a = 4\sqrt2$: một tam giác, vuông tại $C = F$.
- $4\sqrt2 < a < 8$: hai tam giác, vì $AF - \sqrt{a^2 - 32} > 0$ khi và chỉ khi $a^2 - 32 < 32$.
- $a = 8$: một tam giác; điểm thứ hai chính là $A$.
- $a > 8$: một tam giác; điểm thứ hai nằm trên tia đối của cạnh góc.
:::

::: solution exr:cns-mean
(a) Như ở @prop:cns-root, nhưng với $AH = a$ và $HB = b$. Theo @thm:pyt-altitude, $HC^2 = AH \cdot HB = ab$.

(b) Gọi $M$ là tâm, khi đó $MC = \frac{a + b}{2}$. Nếu $a \ne b$ thì $H \ne M$, và tam giác $MHC$ vuông tại $H$. Cạnh huyền $MC$ là cạnh dài nhất của nó, nên $\sqrt{ab} = HC < MC = \frac{a + b}{2}$. Nếu $a = b$ thì $H = M$ và hai số bằng nhau.
:::

::: solution exr:cns-ratio
(a) Chia $AB$ thành năm phần bằng nhau bằng @prop:cns-divide, và lấy $P = B_2$. Khi đó $AP = \frac25 AB$ và $PB = \frac35 AB$.

(b) Chia một đoạn thẳng dài 5 thành bảy phần bằng nhau, hoặc dùng @prop:cns-fourth với $a = 7$, $b = 5$, $c = 1$.

(c) @prop:cns-fourth với các độ dài $b$, $a$, $a$ cho $\frac{a \cdot a}{b}$.
:::

::: solution exr:cns-tangent-numbers
Tam giác $O T_1 P$ vuông tại $T_1$, nên $PT_1 = \sqrt{100 - 36} = 8$ cm. Theo @thm:cir-equal-tangents (c), đường thẳng $OP$ là đường trung trực của $T_1 T_2$; gọi $H$ là giao điểm của nó với dây cung. Khi đó $T_1 H$ là đường cao của tam giác vuông $O T_1 P$, và theo @thm:pyt-altitude, $O T_1^2 = OH \cdot OP$, nên $OH = \frac{36}{10} = 3.6$ cm. Ngoài ra $T_1 H^2 = OH \cdot HP = 3.6 \cdot 6.4 = 23.04$, nên $T_1 H = 4.8$ cm, và dây cung dài $9.6$ cm.
:::

::: solution exr:cns-no-fraction
(a) Nhân với $n^3$ ta được $m^3 - 3mn^2 - n^3 = 0$. Vậy $m^3 = n^2(3m + n)$, và $n$ là ước của $m^3$. Ngoài ra $n^3 = m(m^2 - 3n^2)$, và $m$ là ước của $n^3$. Một số nguyên tố là ước của $n$ thì là ước của $m^3$, nên là ước của $m$; điều này không thể xảy ra với phân số tối giản. Vậy $n = 1$, và tương tự $m$ không có ước nguyên tố nào, nên $m = \pm 1$. Nhưng $1 - 3 - 1 = -3$ và $-1 + 3 - 1 = 1$, nên cả $1$ và $-1$ đều không phải là nghiệm.

(b) Từ $m^3 = 2n^3$, $n$ là ước của $m^3$, nên $n = 1$ như ở (a). Khi đó $m^3 = 2$, và không có số nguyên nào có lập phương bằng 2.
:::

::: hint exr:cns-common-tangents
Điểm $O_2$ nằm ngoài đường tròn tâm $O_1$ bán kính $r_1 - r_2$, vì $O_1 O_2 > r_1 + r_2$. Cho một tiếp tuyến kẻ từ $O_2$ tiếp xúc với đường tròn này tại $T'$ (@thm:cns-tangents). Tia $O_1 T'$ cắt đường tròn thứ nhất tại $T_1$, với $T' T_1 = r_2$. Gọi $T_2$ là điểm sao cho $O_2 T_2$ song song, bằng và cùng hướng với $T' T_1$. Khi đó $T' T_1 T_2 O_2$ là hình chữ nhật, nên đường thẳng $T_1 T_2$ vuông góc với $O_1 T_1$ và với $O_2 T_2$, và theo @thm:cir-tangent-radius (a), nó tiếp xúc với cả hai đường tròn. Tiếp tuyến thứ hai kẻ từ $O_2$ cho một đường thẳng thứ hai loại này.
:::

::: solution exr:cns-wrong-trisection
Các tam giác $ABD$ và $ACE$ có $AB = AC$, $\angle B = \angle C$ (@thm:cgr-base-angles) và $BD = CE$, nên chúng bằng nhau theo trường hợp c.g.c, và $\angle BAD = \angle EAC$.

Gọi $F$ là điểm trên tia $AD$, ở phía bên kia của $D$, với $DF = AD$. Các tam giác $ADB$ và $FDE$ có $AD = FD$, $DB = DE$, và hai góc đối đỉnh bằng nhau tại $D$. Theo trường hợp c.g.c, chúng bằng nhau, nên $EF = AB$ và $\angle DFE = \angle DAB$.

Điểm $E$ nằm giữa $B$ và $C$, và $B$, $C$ nằm trên đường tròn tâm $A$ bán kính $AB$, nên $AE < AB$ theo @lem:cir-inside. Vậy trong tam giác $AEF$, cạnh $EF = AB$ dài hơn cạnh $AE$. Theo @thm:iso-larger-side, góc đối diện với $EF$ lớn hơn góc đối diện với $AE$: $\angle EAF > \angle AFE$. Ở đây $\angle EAF = \angle DAE$, và $\angle AFE = \angle DFE = \angle BAD$. Vậy $\angle DAE > \angle BAD$.
:::

::: solution exr:cns-neusis-proof
Đặt $x = \angle ODC$. Tam giác $DCO$ có $CD = CO$, nên hai góc ở đáy bằng nhau: $\angle COD = x$. Góc $\angle OCB$ là một góc ngoài của tam giác $DCO$, vì $C$ nằm giữa $D$ và $B$. Theo @cor:pll-exterior-angle, $\angle OCB = x + x = 2x$. Tam giác $OCB$ có $OC = OB$, nên $\angle OBC = \angle OCB = 2x$. Cuối cùng, $\angle AOB$ là một góc ngoài của tam giác $DOB$, vì $O$ nằm giữa $D$ và $A$. Vậy $\angle AOB = \angle ODB + \angle OBD = x + 2x = 3x$.
:::

::: hint exr:cns-pentagon
(a) Mỗi góc của ngũ giác bằng $108^\circ$ (@cor:pll-regular). Tam giác $ABC$ cân với góc ở đỉnh $108^\circ$, nên $\angle BCA = 36^\circ$, và $\angle ACD = 108^\circ - 36^\circ = 72^\circ$. Tương tự $\angle ADC = 72^\circ$, và khi đó $\angle CAD = 36^\circ$.

(b) Tam giác $CDY$ có góc $36^\circ$ tại $C$ và $72^\circ$ tại $D$, nên có góc $72^\circ$ tại $Y$, và $CY = CD = 1$ theo @thm:iso-converse. Tam giác $ACY$ có góc $36^\circ$ tại $A$ và tại $C$, nên $AY = CY = 1$. Các tam giác $ACD$ và $CDY$ có các góc bằng nhau, nên chúng đồng dạng theo trường hợp g.g, và $\frac{CD}{AC} = \frac{DY}{CD}$, tức là $\frac1d = \frac{d - 1}{1}$.

(c) Dựng $d$ như ở @ex:cns-golden. Dựng tam giác $ACD$ với các cạnh $d$, $d$, 1 (@prop:cns-sss-exists). Sau đó dựng $B$ với $BA = BC = 1$ ở phía của $AC$ không chứa $D$, và $E$ với $EA = ED = 1$ ở phía của $AD$ không chứa $C$.
:::

::: solution exr:cns-quadrature
(a) Hình vuông có cạnh $\sqrt{ab}$ có diện tích $ab$, và $\sqrt{ab}$ được dựng ở @exr:cns-mean.

(b) Một tam giác có đáy $b$ và chiều cao $h$ có diện tích $\frac12 bh$, bằng diện tích của hình chữ nhật có các cạnh $b$ và $\frac12 h$. Dựng chiều cao bằng một đường vuông góc, chia đôi nó, rồi dùng (a).

(c) Cạnh của hình vuông được tạo từ các độ dài đã cho bằng phép nhân và phép khai căn bậc hai. Với hình tròn bán kính 1, cạnh đó sẽ là $\sqrt\pi$, và $\pi$ không được tạo từ 1 theo cách này.
:::

::: solution exr:cns-compass-double
Vẽ đường tròn tâm $B$ đi qua $A$. Đường tròn tâm $A$ bán kính $AB$ cắt nó tại một điểm $P_1$. Đường tròn tâm $P_1$ bán kính $AB$ cắt nó thêm tại $P_2 \ne A$, và đường tròn tâm $P_2$ bán kính $AB$ cắt nó thêm tại $P_3 \ne P_1$. Như ở @exr:cns-hexagon, các tam giác $B A P_1$, $B P_1 P_2$ và $B P_2 P_3$ là tam giác đều, và ba góc $60^\circ$ tại $B$ có tổng bằng $180^\circ$. Vậy $P_3$ nằm trên tia đối của tia $BA$, với $B P_3 = BA$. Vậy $C = P_3$ nằm trên đường thẳng $AB$, ở phía bên kia của $B$, và $AC = 2AB$.
:::

::: hint exr:cns-two-lines
Tâm của một đường tròn như vậy cách cả hai đường thẳng một khoảng $r$ (@prop:cir-line-distance). Các điểm cách một đường thẳng một khoảng $r$ tạo thành hai đường thẳng song song với nó, mỗi đường ở một phía, cách nó một khoảng $r$; hãy dựng chúng bằng một đường vuông góc và @prop:cns-parallel. Hai đường song song với đường thẳng này cắt hai đường song song với đường thẳng kia tại bốn điểm. Mỗi điểm là tâm của một đường tròn bán kính $r$ tiếp xúc với cả hai đường thẳng, theo @prop:cir-line-distance (b). Vậy có bốn đường tròn, và tâm của chúng nằm trên hai đường phân giác của các góc tại $O$.
:::

::: solution exr:cns-prove-axiom
(a) Bất đẳng thức $|x| < r$ nghĩa là $-2dr < d^2 + r^2 - s^2 < 2dr$. Nửa bên phải là $(d - r)^2 < s^2$, tức là $|d - r| < s$. Nửa bên trái là $s^2 < (d + r)^2$, tức là $s < d + r$. Cả hai suy ra từ $|r - s| < d < r + s$: điều này cho $r < s + d$, $d < r + s$ và $s < r + d$, và hai bất đẳng thức đầu gộp lại chính là $|d - r| < s$.

(b) Số $h$ dương theo (a). Nếu $H \ne A$, tam giác $AHP$ vuông tại $H$, với $AH = |x|$ và $HP = h$, nên $PA^2 = x^2 + h^2 = r^2$ theo định lý Pythagore. Nếu $H = A$ thì $x = 0$ và $PA = h = r$. Tương tự, với $HB = |d - x|$,
$$ PB^2 = (d - x)^2 + h^2 = d^2 - 2dx + r^2 = d^2 - (d^2 + r^2 - s^2) + r^2 = s^2 , $$
và điều này cũng đúng khi $H = B$. Vậy $P$ nằm trên cả hai đường tròn. Đường vuông góc tại $H$ có một điểm $P$ cách $AB$ một khoảng $h$ ở mỗi phía của $AB$, nên ở mỗi phía có một điểm chung.
:::

::: solution exr:cns-degree
(a) Nếu $x = \sqrt2 + \sqrt3$ thì $x^2 = 5 + 2\sqrt6$, nên $(x^2 - 5)^2 = 24$, và $x^4 - 10x^2 + 1 = 0$.

(b) Nếu $x = \sqrt{1 + \sqrt[4]{2}}$ thì $x^2 - 1 = \sqrt[4]{2}$, nên $(x^2 - 1)^4 = 2$. Khai triển ra, đây là một phương trình bậc 8.

(c) Các bậc 4 và 8 là lũy thừa của 2, đúng như định lý nói. Số $\sqrt[3]{2}$ có phương trình bậc nhỏ nhất là $x^3 - 2 = 0$, bậc 3, không phải là lũy thừa của 2, nên nó không dựng được.
:::
