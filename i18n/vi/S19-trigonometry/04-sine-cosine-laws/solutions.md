---
title: Lời giải
source: content/S19-trigonometry/04-sine-cosine-laws/solutions.md
source_hash: "996d36a7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:law-obtuse
1. $\sin 135^\circ = \sin 45^\circ = \frac{\sqrt2}{2}$ và $\cos 150^\circ = -\cos 30^\circ = -\frac{\sqrt3}{2}$.
2. $\sin 155^\circ = \sin 25^\circ \approx 0.4226$ và $\cos 155^\circ = -\cos 25^\circ \approx -0.9063$.
3. $\sin \theta = \frac{\sqrt2}{2}$ với $\theta = 45^\circ$ và $\theta = 135^\circ$. $\cos \theta = -\frac12$ chỉ với $\theta = 120^\circ$.
:::

::: answer chk:law-sines
1. Diện tích là $\frac12 \cdot 6 \cdot 9 \sin 150^\circ = 27 \cdot \frac12 = 13.5$.
2. $B = 180^\circ - 35^\circ - 100^\circ = 45^\circ$, nên $b = \frac{10 \sin 45^\circ}{\sin 35^\circ} \approx 12.33$.
3. Theo @thm:law-sines-circle, các cạnh là $2R \sin 30^\circ = 5$, $2R \sin 60^\circ = 5\sqrt3$ và $2R \sin 90^\circ = 10$.
:::

::: answer chk:law-cosines
1. $a^2 = 25 + 64 - 80 \cos 60^\circ = 49$, nên $a = 7$.
2. Góc lớn nhất đối diện với cạnh 13: $\cos C = \frac{49 + 64 - 169}{112} = -\frac12$, nên $C = 120^\circ$.
3. $11^2 = 121 > 6^2 + 9^2 = 117$, nên góc đối diện với cạnh 11 có côsin âm, và tam giác là tam giác tù.
:::

::: answer chk:law-solving
1. $h = 10 \sin 50^\circ \approx 7.66$. Với $a = 8$, $h < a < b$, nên có hai tam giác. Với $a = 7$, $a < h$, nên không có tam giác nào.
2. $\cos A = \frac{64 + 81 - 49}{144} = \frac23$, nên $A \approx 48.19^\circ$. $\cos B = \frac{81 + 49 - 64}{126} = \frac{11}{21}$, nên $B \approx 58.41^\circ$. Khi đó $C \approx 73.40^\circ$.
3. Ở đây $A$ tù và $a > b$, nên có một tam giác. $\sin B = \frac{10 \sin 120^\circ}{14} \approx 0.6186$, và $B$ nhọn, nên $B \approx 38.21^\circ$. Khi đó $C \approx 21.79^\circ$ và $c = \frac{14 \sin C}{\sin 120^\circ} \approx 6.00$. Định lý côsin xác nhận $c = 6$: $196 = 100 + 36 + 60$.
:::

## Bài tập

::: solution exr:law-supplement
(a) $\sin 160^\circ = \sin 20^\circ \approx 0.3420$, $\cos 160^\circ = -\cos 20^\circ \approx -0.9397$, và $\tan 160^\circ \approx \frac{0.3420}{-0.9397} \approx -0.3640$.

(b) Sin bằng $\frac{\sqrt3}{2}$ với $60^\circ$ và $120^\circ$. Côsin bằng $-\frac{\sqrt2}{2}$ chỉ với $135^\circ$.
:::

::: solution exr:law-area-one
Diện tích là $\frac12 \cdot 8 \cdot 11 \sin 140^\circ = 44 \sin 40^\circ \approx 28.28$.
:::

::: solution exr:law-aas
$C = 180^\circ - 48^\circ - 75^\circ = 57^\circ$. Khi đó $b = \frac{9 \sin 75^\circ}{\sin 48^\circ} \approx 11.70$ và $c = \frac{9 \sin 57^\circ}{\sin 48^\circ} \approx 10.16$.
:::

::: solution exr:law-sas-exact
$a^2 = 9 + 64 - 48 \cos 60^\circ = 73 - 24 = 49$, nên $a = 7$. Tam giác có các cạnh 5, 7 và 8 của @chk:law-cosines cũng có góc $60^\circ$ đối diện với cạnh 7.
:::

::: solution exr:law-sss-exact
Góc lớn nhất đối diện với cạnh 7: $\cos C = \frac{9 + 25 - 49}{30} = -\frac12$, nên $C = 120^\circ$.
:::

::: solution exr:law-type
So sánh bình phương của cạnh dài nhất với tổng bình phương của hai cạnh kia. (a) $81 < 36 + 49 = 85$: tam giác nhọn. (b) $169 = 25 + 144$: tam giác vuông. (c) $64 > 16 + 36 = 52$: tam giác tù.
:::

::: solution exr:law-tree
Góc tại $T$ là $180^\circ - 62^\circ - 48^\circ = 70^\circ$. Cạnh $AT$ đối diện với $B$, nên $AT = \frac{150 \sin 48^\circ}{\sin 70^\circ} \approx 118.63$ m. Chiều rộng là $AT \sin 62^\circ \approx 104.74$ m.
:::

::: solution exr:law-across
$AB^2 = 420^2 + 380^2 - 2 \cdot 420 \cdot 380 \cos 65^\circ \approx 185900$, nên $AB \approx 431.2$ m.
:::

::: solution exr:law-circumradius
Cho $c = 9$. Khi đó $\cos C = \frac{49 + 64 - 81}{112} = \frac27$, và $\sin C = \sqrt{1 - \frac{4}{49}} = \frac{3\sqrt5}{7}$. Theo @thm:law-sines-circle,
$$ R = \frac{c}{2 \sin C} = \frac{9 \cdot 7}{6\sqrt5} = \frac{21}{2\sqrt5} = \frac{21\sqrt5}{10} \approx 4.70 . $$
:::

::: solution exr:law-count
Ở đây $h = 12 \sin 40^\circ \approx 7.71$. (a) $a = 7 < h$: không có tam giác nào. (b) $h < 9 < 12$: hai tam giác. (c) $15 \ge 12$: một tam giác. (d) $A$ tù và $a = 4 \le 5 = b$: không có tam giác nào.
:::

::: solution exr:law-parallelogram
Hai góc của hình bình hành là $60^\circ$ và $120^\circ$. Mỗi đường chéo là cạnh thứ ba của một tam giác có các cạnh 6 và 10. Vậy các đường chéo là $\sqrt{36 + 100 - 120 \cos 60^\circ} = \sqrt{76} \approx 8.72$ và $\sqrt{36 + 100 - 120 \cos 120^\circ} = \sqrt{196} = 14$.
:::

::: solution exr:law-ships
Sau 2 giờ, hai con tàu cách cảng 36 km và 48 km. Góc giữa hai hướng đi của chúng là $155^\circ - 40^\circ = 115^\circ$. Vậy khoảng cách giữa chúng là $\sqrt{36^2 + 48^2 - 2 \cdot 36 \cdot 48 \cos 115^\circ} \approx 71.14$ km.
:::

::: solution exr:law-area-angles
Theo định lý sin, $b = \frac{a \sin B}{\sin A}$. Thay vào diện tích $\frac12 ab \sin C$ của @prop:law-area:
$$ \frac12 a \cdot \frac{a \sin B}{\sin A} \cdot \sin C = \frac{a^2 \sin B \sin C}{2 \sin A} . $$
:::

::: solution exr:law-projection
Theo @cor:law-cos-angle,
$$ b \cos C + c \cos B = \frac{a^2 + b^2 - c^2}{2a} + \frac{c^2 + a^2 - b^2}{2a} = \frac{2a^2}{2a} = a . $$
Khi $B$ và $C$ nhọn, chân $H$ của đường cao kẻ từ $A$ nằm giữa $B$ và $C$. Khi đó $CH = b \cos C$ và $HB = c \cos B$, và tổng của chúng bằng $a$.
:::

::: hint exr:law-heron
Viết $1 - \cos C = \frac{2ab - a^2 - b^2 + c^2}{2ab} = \frac{c^2 - (a - b)^2}{2ab}$, và tìm $1 + \cos C$ theo cùng cách. Sau đó phân tích mỗi hiệu hai bình phương thành nhân tử.
:::

::: solution exr:law-heron
(a) Theo @cor:law-cos-angle,
$$ \begin{gathered} 1 - \cos C = \frac{c^2 - (a - b)^2}{2ab} = \frac{(c - a + b)(c + a - b)}{2ab}, \\ 1 + \cos C = \frac{(a + b)^2 - c^2}{2ab} = \frac{(a + b - c)(a + b + c)}{2ab} . \end{gathered} $$
Diện tích là $\frac12 ab \sin C$, nên $16 \cdot (\text{diện tích})^2 = 4a^2b^2 \sin^2 C = 4a^2b^2 (1 - \cos C)(1 + \cos C)$. Các thừa số $2ab$ bị triệt tiêu, và còn lại tích của bốn biểu thức trong ngoặc.

(b) Chia mỗi biểu thức trong bốn ngoặc cho 2: chúng trở thành $s$, $s - a$, $s - b$ và $s - c$, và $16 \cdot (\text{diện tích})^2 = 16 s(s - a)(s - b)(s - c)$. Với 13, 14 và 15, $s = 21$, và diện tích là $\sqrt{21 \cdot 8 \cdot 7 \cdot 6} = \sqrt{7056} = 84$.
:::

::: hint exr:law-median
Các góc $AMB$ và $AMC$ bù nhau, nên côsin của chúng là hai số đối nhau (@prop:law-supplement). Cộng hai phương trình của định lý côsin.
:::

::: solution exr:law-median
Đặt $\theta = \angle AMB$, nên $\angle AMC = 180^\circ - \theta$, và $BM = MC = \frac{a}{2}$. Theo định lý côsin,
$$ c^2 = m^2 + \frac{a^2}{4} - am \cos \theta, \qquad b^2 = m^2 + \frac{a^2}{4} + am \cos \theta . $$
Cộng lại: $b^2 + c^2 = 2m^2 + \frac{a^2}{2}$. Vậy $m^2 = \frac{2b^2 + 2c^2 - a^2}{4}$.
:::

::: hint exr:law-ssa-solve
Trước hết, so sánh $a$ với $h = b \sin A$ và với $b$, như trong @prop:law-ssa.
:::

::: solution exr:law-ssa-solve
$h = 12 \sin 35^\circ \approx 6.88$, và $h < 8 < 12$, nên có hai tam giác. Định lý sin cho $\sin B = \frac{12 \sin 35^\circ}{8} \approx 0.8604$, nên $B \approx 59.36^\circ$ hoặc $B \approx 120.64^\circ$. Trong tam giác thứ nhất, $C \approx 85.64^\circ$ và $c = \frac{8 \sin C}{\sin 35^\circ} \approx 13.91$. Trong tam giác thứ hai, $C \approx 24.36^\circ$ và $c \approx 5.75$.
:::

::: hint exr:law-two-points
Tìm $AP$ trong tam giác $ABP$ và $AQ$ trong tam giác $ABQ$ bằng định lý sin. Sau đó dùng định lý côsin trong tam giác $APQ$.
:::

::: solution exr:law-two-points
Trong tam giác $ABP$, góc tại $P$ là $180^\circ - 100^\circ - 45^\circ = 35^\circ$, nên $AP = \frac{\sin 45^\circ}{\sin 35^\circ} \approx 1.2328$ km. Trong tam giác $ABQ$, góc tại $Q$ là $30^\circ$, nên $AQ = \frac{\sin 110^\circ}{\sin 30^\circ} \approx 1.8794$ km. Góc $PAQ$ bằng $100^\circ - 40^\circ = 60^\circ$. Vậy
$$ PQ^2 = AP^2 + AQ^2 - 2 \cdot AP \cdot AQ \cos 60^\circ \approx 1.5198 + 3.5321 - 2.3169 = 2.7350 , $$
và $PQ \approx 1.654$ km.
:::

::: hint exr:law-isosceles-right
Thay $\cos A$ và $\cos B$ theo @cor:law-cos-angle, nhân với $2abc$, và phân tích $a^2 - b^2$ thành nhân tử.
:::

::: solution exr:law-isosceles-right
Theo @cor:law-cos-angle, phương trình là $a \cdot \frac{b^2 + c^2 - a^2}{2bc} = b \cdot \frac{c^2 + a^2 - b^2}{2ca}$. Nhân với $2abc$:
$$ a^2(b^2 + c^2 - a^2) = b^2(c^2 + a^2 - b^2) . $$
Các số hạng $a^2b^2$ bị triệt tiêu, và $a^2c^2 - a^4 = b^2c^2 - b^4$. Vậy $c^2(a^2 - b^2) = a^4 - b^4 = (a^2 - b^2)(a^2 + b^2)$, và $(a^2 - b^2)(c^2 - a^2 - b^2) = 0$. Hoặc $a = b$, và tam giác cân, hoặc $c^2 = a^2 + b^2$, và $C = 90^\circ$ theo @thm:pyt-converse.
:::

::: hint exr:law-double
(a) Góc $BCD$ bằng $A$. Ngoài ra tam giác $ADC$ có hai góc bằng $A$. (b) Tam giác $ACE$ cân. Hãy chứng minh rằng $\frac{BA}{BC} = \frac{BE}{BA}$.
:::

::: solution exr:law-double
(a) Tia phân giác cho $\angle BCD = \angle DCA = \frac{C}{2} = A$. Các tam giác $CBD$ và $ABC$ có góc chung $B$ và các góc bằng nhau $\angle BCD = \angle BAC$. Vậy chúng đồng dạng, với $C \to A$, $B \to B$, $D \to C$. Do đó $\frac{BD}{BC} = \frac{BC}{BA}$ và $\frac{CD}{AC} = \frac{BC}{BA}$, nên $BD = \frac{a^2}{c}$ và $CD = \frac{ab}{c}$. Tam giác $ADC$ có các góc tại $A$ và tại $C$ bằng nhau, nên $AD = CD = \frac{ab}{c}$ (@thm:iso-converse). Vì $AD + DB = c$, ta được $\frac{ab + a^2}{c} = c$, tức là $c^2 = a(a + b)$.

(b) $6^2 = 36 = 4 \cdot 9$. Bây giờ cho $c^2 = a(a + b)$, và cho $E$ nằm trên phần kéo dài của $BC$ về phía $C$ với $CE = b$. Khi đó $BE = a + b$, và $\frac{BA}{BC} = \frac{c}{a} = \frac{a + b}{c} = \frac{BE}{BA}$. Các tam giác $ABC$ và $EBA$ có góc chung $B$, nên chúng đồng dạng theo trường hợp c.g.c (@thm:smr-sas), với $A \to E$, $B \to B$, $C \to A$. Vậy $\angle BEA = \angle BAC = A$. Tam giác $ACE$ cân với $CA = CE$, nên $\angle CAE = \angle CEA = A$. Góc $ACB$ là một góc ngoài của tam giác $ACE$, nên $C = \angle CAE + \angle CEA = 2A$ (@cor:pll-exterior-angle).
:::
