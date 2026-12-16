---
title: Lời giải
source: content/S19-trigonometry/01-right-triangles/solutions.md
source_hash: "ee3f4bec"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rtt-sides
1. Cạnh huyền là $PR$, đối diện với góc vuông. Cạnh đối của $P$ là $QR$. Cạnh kề của $R$ là cạnh góc vuông $QR$, vì $RP$ là cạnh huyền.
2. Tỉ số giữa chiều cao và bóng là $\frac{2}{3}$ với cả hai, nên tòa nhà cao $\frac23 \cdot 27 = 18$ m.
3. Theo @thm:rtt-ratios, tỉ số giữa cạnh đối và cạnh huyền là $\frac34$ trong cả hai tam giác. Vậy cạnh đó bằng $\frac34 \cdot 10 = 7.5$.
:::

::: answer chk:rtt-ratios
1. Cạnh huyền là $\sqrt{64 + 225} = 17$. Vậy $\sin A = \frac{8}{17}$, $\cos A = \frac{15}{17}$ và $\tan A = \frac{8}{15}$.
2. $\sin^2 A = 1 - 0.36 = 0.64$ và $\sin A > 0$, nên $\sin A = 0.8$. Khi đó $\tan A = \frac{0.8}{0.6} = \frac43$.
3. Có: tam giác vuông có hai cạnh góc vuông 3 và 1 có $\tan A = 3$ với góc đối diện cạnh góc vuông 3. Không: theo @prop:rtt-basic, $\sin A < 1$ với mọi góc nhọn.
:::

::: answer chk:rtt-complement
1. $\cos 72^\circ = \sin 18^\circ$, và $\tan 25^\circ = \frac{1}{\tan 65^\circ}$.
2. $\cos 20^\circ = \sin 70^\circ$, nên theo @prop:rtt-increasing, thứ tự là $\sin 20^\circ < \sin 50^\circ < \cos 20^\circ$.
3. Theo @prop:rtt-complement, $\tan A \cdot \tan(90^\circ - A) = \tan A \cdot \frac{1}{\tan A} = 1$.
:::

::: answer chk:rtt-solve
1. Các cạnh góc vuông là $20 \sin 35^\circ \approx 11.47$ và $20 \cos 35^\circ \approx 16.38$.
2. Góc đối diện cạnh góc vuông 7 có $\tan A = \frac79$, nên $A \approx 37.87^\circ$. Góc còn lại là $90^\circ - A \approx 52.13^\circ$.
3. Con diều cao hơn bàn tay $60 \sin 50^\circ \approx 45.96$ m, nên cách mặt đất khoảng 47,46 m.
:::

## Bài tập

::: solution exr:rtt-name
Cạnh huyền là $XZ = y$. Cạnh đối của $X$ là $YZ = x$. Các cạnh tại $Z$ là $ZY$ và cạnh huyền, nên cạnh kề của $Z$ là $YZ = x$. Vậy $\sin X = \frac{x}{y}$, $\cos X = \frac{z}{y}$, $\tan X = \frac{x}{z}$, $\sin Z = \frac{z}{y}$ và $\tan Z = \frac{z}{x}$.
:::

::: solution exr:rtt-compute
Cạnh huyền là $\sqrt{25 + 144} = 13$. Với góc đối diện cạnh 5: $\sin = \frac{5}{13}$, $\cos = \frac{12}{13}$, $\tan = \frac{5}{12}$. Với góc đối diện cạnh 12: $\sin = \frac{12}{13}$, $\cos = \frac{5}{13}$, $\tan = \frac{12}{5}$.
:::

::: solution exr:rtt-hyp-leg
Cạnh góc vuông còn lại là $\sqrt{625 - 49} = \sqrt{576} = 24$. Vậy $\sin A = \frac{7}{25}$, $\cos A = \frac{24}{25}$ và $\tan A = \frac{7}{24}$.
:::

::: solution exr:rtt-calc
(a) $\sin 25^\circ \approx 0.4226$, $\cos 63^\circ \approx 0.4540$ và $\tan 78^\circ \approx 4.7046$.

(b) $A \approx 23.58^\circ$, $B \approx 31.79^\circ$ và $C \approx 63.43^\circ$.
:::

::: solution exr:rtt-sides-from
(a) Các cạnh góc vuông là $12 \sin 28^\circ \approx 5.63$ và $12 \cos 28^\circ \approx 10.60$.

(b) Cạnh đối là $8 \tan 40^\circ \approx 6.71$. Từ $8 = c \cos 40^\circ$, cạnh huyền là $c = \frac{8}{\cos 40^\circ} \approx 10.44$.
:::

::: solution exr:rtt-one-ratio
Lấy hai cạnh góc vuông 7 và 24. Cạnh huyền là $\sqrt{49 + 576} = 25$. Vậy $\sin A = \frac{7}{25}$ và $\cos A = \frac{24}{25}$.
:::

::: solution exr:rtt-shadow-angle
Góc $\alpha$ của mặt trời có $\tan \alpha = \frac{1.8}{2.5} = 0.72$, nên $\alpha \approx 35.75^\circ$. Cột cờ có cùng tỉ số giữa chiều cao và bóng, nên nó cao $0.72 \cdot 15 = 10.8$ m. Câu hỏi thứ hai không cần góc, chỉ cần tỉ số, như trong @ex:rtt-shadow.
:::

::: solution exr:rtt-ladder-rule
Chân thang đặt cách tường $6 \cos 75^\circ \approx 1.55$ m, và đầu thang ở độ cao $6 \sin 75^\circ \approx 5.80$ m.
:::

::: solution exr:rtt-rhombus
Các đường chéo chia hình thoi thành bốn tam giác vuông có hai cạnh góc vuông 5 và 12. Vậy cạnh là $\sqrt{25 + 144} = 13$. Trong một tam giác như vậy, góc ở đầu mút của đường chéo dài có $\tan = \frac{5}{12}$, nên nó bằng khoảng $22.62^\circ$, và góc của hình thoi ở đó bằng khoảng $45.24^\circ$. Góc còn lại của hình thoi là $180^\circ - 45.24^\circ \approx 134.76^\circ$.
:::

::: solution exr:rtt-hill
(a) Con đường là cạnh huyền, nên độ cao tăng thêm là $2000 \sin 6^\circ \approx 209$ m.

(b) $\tan A = \frac{10}{100} = 0.1$, nên $A \approx 5.71^\circ$. Độ dốc 10% thoải hơn một góc $10^\circ$.
:::

::: solution exr:rtt-order
(a) Theo @prop:rtt-basic, $\tan A = \frac{\sin A}{\cos A}$ với $0 < \cos A < 1$ và $\sin A > 0$. Chia một số dương cho một số nằm giữa 0 và 1 thì được số lớn hơn, nên $\tan A > \sin A$.

(b) Theo @prop:rtt-complement, $\cos 80^\circ = \sin 10^\circ$ và $\cos 25^\circ = \sin 65^\circ$. Theo @prop:rtt-increasing, $\sin 10^\circ < \sin 25^\circ < \sin 65^\circ < \sin 70^\circ$. Vậy $\cos 80^\circ < \sin 25^\circ < \cos 25^\circ < \sin 70^\circ$.
:::

::: solution exr:rtt-iso-area
Đường cao kẻ từ đỉnh trên chia tam giác thành hai tam giác vuông có cạnh huyền 8 và góc $20^\circ$ ở đỉnh. Nửa cạnh đáy là $8 \sin 20^\circ \approx 2.74$, nên cạnh đáy khoảng 5,47. Chiều cao là $8 \cos 20^\circ \approx 7.52$. Diện tích là $\frac12 \cdot 5.47 \cdot 7.52 \approx 20.57$.
:::

::: solution exr:rtt-pentagon
Năm tam giác ở tâm là các tam giác cân có góc $\frac{360^\circ}{5} = 72^\circ$ ở tâm. Đường cao của một tam giác như vậy chia nó thành hai tam giác vuông có góc $36^\circ$ ở tâm và cạnh đối bằng 5. Vậy khoảng cách tới một cạnh là $\frac{5}{\tan 36^\circ} \approx 6.88$. Diện tích là $5 \cdot \frac12 \cdot 10 \cdot 6.88 \approx 172.0$.
:::

::: solution exr:rtt-square-sum
$(\sin A + \cos A)^2 = \sin^2 A + 2 \sin A \cos A + \cos^2 A = 1 + 2 \sin A \cos A$ theo @prop:rtt-basic. Đẳng thức thứ hai cũng vậy với dấu trừ. Với $A = 30^\circ$: $(0.5 + 0.8660)^2 \approx 1.8660$ và $1 + 2 \cdot 0.5 \cdot 0.8660 = 1.8660$; $(0.5 - 0.8660)^2 \approx 0.1340$ và $1 - 0.8660 = 0.1340$.
:::

::: hint exr:rtt-altitude
Dùng tổng các góc trong tam giác $BCH$. Sau đó xét các tam giác vuông $ACH$ và $BCH$, với các cạnh huyền $AC = \cos A$ và $BC = \sin A$.
:::

::: solution exr:rtt-altitude
(a) Tam giác $BCH$ vuông tại $H$ và có góc $B = 90^\circ - A$. Góc thứ ba của nó là $180^\circ - 90^\circ - (90^\circ - A) = A$.

(b) $AC = 1 \cdot \cos A$ và $BC = \sin A$. Tam giác $ACH$ vuông tại $H$, có góc $A$ và cạnh huyền $AC$, nên $AH = AC \cos A = \cos^2 A$ và $CH = AC \sin A = \sin A \cos A$. Tam giác $BCH$ vuông tại $H$, có góc $A$ tại $C$ và cạnh huyền $BC$. Cạnh $HB$ đối diện với góc này, nên $HB = BC \sin A = \sin^2 A$.

(c) Chân đường cao $H$ nằm giữa $A$ và $B$ theo @lem:pyt-foot-between. Vậy $AH + HB = AB$, tức là $\cos^2 A + \sin^2 A = 1$. Đây là ý tưởng của chứng minh thứ nhất cho định lý Pythagore trong S16.
:::

::: hint exr:rtt-perimeter
Viết cả hai cạnh góc vuông theo $c$ và $A$. Với (b), tìm $\sin A$ và $\cos A$ từ một tam giác có hai cạnh góc vuông 5 và 12.
:::

::: solution exr:rtt-perimeter
(a) Các cạnh góc vuông là $c \sin A$ và $c \cos A$, nên chu vi là $c + c \sin A + c \cos A$.

(b) Từ $\tan A = \frac{5}{12}$ ta có $\sin A = \frac{5}{13}$ và $\cos A = \frac{12}{13}$. Vậy $c \left(1 + \frac{17}{13}\right) = \frac{30c}{13} = 30$, và $c = 13$. Các cạnh góc vuông là $13 \cdot \frac{5}{13} = 5$ và 12.
:::

::: hint exr:rtt-bounds
Bình phương tổng. Với cận trên, hãy dùng $(\sin A - \cos A)^2 \ge 0$.
:::

::: solution exr:rtt-bounds
Đặt $s = \sin A$ và $c = \cos A$, cả hai đều dương. Theo @exr:rtt-square-sum, $(s + c)^2 = 1 + 2sc > 1$, và $s + c > 0$, nên $s + c > 1$.

Ngoài ra $(s - c)^2 = 1 - 2sc \ge 0$, nên $2sc \le 1$ và $(s + c)^2 = 1 + 2sc \le 2$. Vậy $s + c \le \sqrt2$. Đẳng thức cần $s = c$, tức là $\sin A = \cos A = \sin(90^\circ - A)$. Theo @cor:rtt-one-angle, $A = 90^\circ - A$, nên $A = 45^\circ$. Khi đó $s + c = 2 \cdot \frac{\sqrt2}{2} = \sqrt2$ theo @ex:rtt-forty-five.
:::

::: hint exr:rtt-chord
Tam giác $OPQ$ cân. Đường cao kẻ từ $O$ của nó chia đôi dây cung và chia đôi góc tại $O$.
:::

::: solution exr:rtt-chord
Tam giác $OPQ$ có $OP = OQ = r$. Gọi $M$ là trung điểm của $PQ$. Trong một tam giác cân, đường trung tuyến $OM$ cũng là đường cao và đường phân giác của góc tại $O$. Vậy tam giác $OMP$ vuông tại $M$, có góc $A$ tại $O$ và cạnh huyền $r$. Khi đó $PM = r \sin A$ và $PQ = 2r \sin A$.

Với $r = 1$ và $2A = 60^\circ$, dây cung là $2 \sin 30^\circ = 1$. Thật vậy, tam giác $OPQ$ cân và có góc $60^\circ$ tại $O$, nên các góc còn lại của nó cũng bằng $60^\circ$, và nó là tam giác đều: $PQ = OP = 1$.
:::

::: hint exr:rtt-cube
Đường chéo của hình lập phương, một đường chéo của mặt đáy và một cạnh thẳng đứng tạo thành một tam giác vuông.
:::

::: solution exr:rtt-cube
Cho đường chéo đi từ một đỉnh đáy $P$ tới đỉnh trên $R$ nằm phía trên đỉnh đáy đối diện $Q$. Tam giác $PQR$ vuông tại $Q$, với $PQ = \sqrt2$ (một đường chéo của mặt đáy) và $QR = 1$ (một cạnh). Góc tại $P$ có $\tan = \frac{1}{\sqrt2} \approx 0.7071$, nên nó bằng khoảng $35.26^\circ$.
:::

::: hint exr:rtt-half-tangent
Ở (b), tìm $CD$ từ (a) và $CD + DB = a$. Sau đó dùng tam giác vuông $ACD$, có góc tại $A$ bằng $\frac{A}{2}$.
:::

::: solution exr:rtt-half-tangent
(a) Theo định lý đường phân giác, $\frac{CD}{DB} = \frac{AC}{AB} = \frac{b}{c} = \cos A$.

(b) Từ $\frac{CD}{DB} = \frac{b}{c}$ và $CD + DB = a$ ta có $CD = \frac{ab}{b + c}$. Tam giác $ACD$ vuông tại $C$, có góc $\frac{A}{2}$ tại $A$. Vậy
$$ \tan \frac{A}{2} = \frac{CD}{AC} = \frac{a}{b + c} = \frac{a/c}{b/c + 1} = \frac{\sin A}{1 + \cos A} . $$

(c) $\tan 15^\circ = \dfrac{\frac12}{1 + \frac{\sqrt3}{2}} = \dfrac{1}{2 + \sqrt3} = \dfrac{2 - \sqrt3}{(2 + \sqrt3)(2 - \sqrt3)} = 2 - \sqrt3$. Máy tính cầm tay cho $\tan 15^\circ \approx 0.2679$ và $2 - \sqrt 3 \approx 0.2679$.
:::
