---
title: "Điểm chuyển động nhanh đến đâu?"
source: content/S24-precalculus/06-parametric-curves/05-pmc-speed.md
source_hash: "3718228e"
translator: agent
reviewed_by: ""
---

Một đường cong tham số biết thời gian, nên ta có thể hỏi điểm chuyển động nhanh đến đâu và theo hướng nào. Trong S9, vận tốc trung bình là quãng đường chia cho thời gian. Với một điểm trong mặt phẳng, ta giữ lại cả hướng, và chia độ thay đổi vị trí cho thời gian.

## Vận tốc trung bình

Trong khoảng thời gian từ $t$ đến $t + h$, điểm chuyển động từ $P(t)$ đến $P(t + h)$. Vận tốc trung bình của nó là vectơ
$$ \frac{P(t + h) - P(t)}{h} = \left(\frac{x(t + h) - x(t)}{h},\ \frac{y(t + h) - y(t)}{h}\right). $$
Vectơ này hướng dọc theo dây cung từ $P(t)$ đến $P(t + h)$, và độ dài của nó là độ dài dây cung chia cho thời gian.

::: definition def:pmc-velocity (Vận tốc và tốc độ)
Giả sử rằng khi $h$ tiến gần tới 0, hai tọa độ của vận tốc trung bình tiến gần tới các số $u$ và $v$. Khi đó vectơ $(u, v)$ là vận tốc của điểm tại thời điểm $t$, và độ dài $\sqrt{u^2 + v^2}$ của nó là tốc độ.
:::

Cụm từ “tiến gần tới” được dùng ở đây như trong @sec:new-from-old, nơi $\frac{\sin x}{x}$ tiến gần tới 1. Cuốn N1 *Giải tích* làm cho nó trở nên chính xác. Hiện giờ ta chỉ tính toán: thu nhỏ $h$, rút gọn, và xem những số nào còn lại.

## Chuyển động trên một đường tròn

@fig:pmc-secant vẽ các vận tốc trung bình của điểm $x = \cos t$, $y = \sin t$ ứng với ba bước thời gian. Khi $h$ thu nhỏ, dây cung xoay dần về phía đường thẳng tiếp xúc với đường tròn, và mũi tên ổn định dần.

::: figure fig:pmc-secant {fig=s24-pmc-secant width=0.6}
Các vận tốc trung bình trên đường tròn đơn vị tại $t = 0.6$, với $h = 1.2$, $0.6$ và $0.3$: mỗi mũi tên là dây cung từ $P(t)$ đến $P(t + h)$ chia cho $h$. Khi $h$ thu nhỏ, chúng xoay dần về phía vận tốc $(-\sin t, \cos t)$ (nét đậm), vectơ này tiếp xúc với đường tròn.
:::

::: proposition prop:pmc-circle (Vận tốc trên một đường tròn)
Điểm $x = r\cos\omega t$, $y = r\sin\omega t$, với $r > 0$ và $\omega > 0$, có vận tốc
$$ (-r\omega\sin\omega t,\ r\omega\cos\omega t) $$
tại thời điểm $t$. Vận tốc vuông góc với bán kính, và tốc độ bằng $r\omega$.
:::

::: proof
Trước hết cho $r = \omega = 1$. Theo công thức cộng,
$$ \frac{\cos(t + h) - \cos t}{h} = -\sin t \cdot \frac{\sin h}{h} - \cos t \cdot \frac{1 - \cos h}{h}. $$
Khi $h$ tiến gần tới 0, $\frac{\sin h}{h}$ tiến gần tới 1 theo @thm:nfo-sinc. Ngoài ra $1 - \cos h = 2\sin^2\frac{h}{2}$, nên
$$ \frac{1 - \cos h}{h} = \sin\frac{h}{2} \cdot \frac{\sin(h/2)}{h/2}, $$
biểu thức này tiến gần tới $0 \cdot 1 = 0$. Vậy tọa độ thứ nhất tiến gần tới $-\sin t$. Tương tự,
$$ \frac{\sin(t + h) - \sin t}{h} = \cos t \cdot \frac{\sin h}{h} - \sin t \cdot \frac{1 - \cos h}{h} $$
tiến gần tới $\cos t$.

Trong trường hợp tổng quát, đặt $s = \omega t$ và $k = \omega h$. Khi đó
$$ \frac{r\cos(\omega(t + h)) - r\cos\omega t}{h} = r\omega \cdot \frac{\cos(s + k) - \cos s}{k}, $$
và $k$ tiến gần tới 0 cùng với $h$, nên biểu thức này tiến gần tới $-r\omega\sin s$. Tọa độ thứ hai cũng vậy. Tích vô hướng của vận tốc với bán kính $(r\cos s, r\sin s)$ là $-r^2\omega\cos s\sin s + r^2\omega\sin s\cos s = 0$, và độ dài của vận tốc là $r\omega\sqrt{\sin^2 s + \cos^2 s} = r\omega$.
:::

Tốc độ $r\omega$ khớp với @prop:rad-speed, mệnh đề đã tìm ra nó từ độ dài của một cung. Bây giờ ta còn biết cả hướng: dọc theo đường thẳng tiếp xúc với đường tròn, vuông góc với bán kính. Một viên đá được thả ra khỏi dây ná sẽ bay đi dọc theo đường thẳng này.

## Một quả bóng được ném

Một quả bóng được ném từ mặt đất với tốc độ $v$ theo góc $\alpha$ so với phương nằm ngang. Vận tốc của nó lúc bắt đầu là $(v\cos\alpha, v\sin\alpha)$. Nếu bỏ qua không khí, chuyển động theo phương ngang giữ nguyên tốc độ, còn trọng lực kéo độ cao xuống một lượng $\frac{1}{2}gt^2$ trong thời gian $t$, với $g \approx 9.8$ mét trên giây bình phương. Vậy
$$ x = vt\cos\alpha, \qquad y = vt\sin\alpha - \tfrac{1}{2}gt^2. $$
Đây là các phương trình mà Galileo đã tìm ra. @fig:pmc-projectile vẽ chúng ứng với bốn góc.

::: proposition prop:pmc-projectile (Quỹ đạo của một quả bóng được ném)
Cho $0 < \alpha < 90^\circ$. Quả bóng chuyển động trên parabol
$$ y = x\tan\alpha - \frac{g}{2v^2\cos^2\alpha}\,x^2, $$
với vận tốc $(v\cos\alpha,\ v\sin\alpha - gt)$ tại thời điểm $t$. Nó rơi xuống ở khoảng cách $R = \frac{v^2\sin 2\alpha}{g}$, lớn nhất khi $\alpha = 45^\circ$, và lên tới độ cao $H = \frac{v^2\sin^2\alpha}{2g}$.
:::

::: proof
Khử $t$: từ phương trình thứ nhất $t = \frac{x}{v\cos\alpha}$, và thế vào phương trình thứ hai ta được parabol. Về vận tốc, tọa độ thứ nhất của vận tốc trung bình bằng $v\cos\alpha$ với mọi $h$. Tọa độ thứ hai là
$$ \frac{v(t + h)\sin\alpha - \frac{1}{2}g(t + h)^2 - vt\sin\alpha + \frac{1}{2}gt^2}{h} = v\sin\alpha - gt - \tfrac{1}{2}gh, $$
biểu thức này tiến gần tới $v\sin\alpha - gt$. Quả bóng rơi xuống khi $y = t\left(v\sin\alpha - \frac{1}{2}gt\right) = 0$ với $t > 0$, tức là tại $t = \frac{2v\sin\alpha}{g}$. Khi đó $x = \frac{2v^2\sin\alpha\cos\alpha}{g} = \frac{v^2\sin 2\alpha}{g}$, theo công thức nhân đôi. Giá trị này lớn nhất khi $\sin 2\alpha = 1$, tức là $\alpha = 45^\circ$. Quả bóng lên cao nhất khi thành phần thẳng đứng của vận tốc bằng 0, tại $t = \frac{v\sin\alpha}{g}$, nửa đường đến thời điểm rơi xuống, và tại đó $y = \frac{v^2\sin^2\alpha}{g} - \frac{v^2\sin^2\alpha}{2g} = \frac{v^2\sin^2\alpha}{2g}$.
:::

::: figure fig:pmc-projectile {fig=s24-pmc-projectile width=0.85}
Một quả bóng được ném với tốc độ 20 mét mỗi giây theo các góc $30^\circ$, $45^\circ$, $60^\circ$ và $75^\circ$. Góc $45^\circ$ bay xa nhất, 40.8 mét. Các góc $30^\circ$ và $60^\circ$ rơi xuống cùng một điểm, cách 35.3 mét, vì $\sin 60^\circ = \sin 120^\circ$.
:::

## Bánh xe lăn

Bây giờ đến câu hỏi cuối cùng của phần mở đầu. Cho một bánh xe bán kính $r$ quay được góc $t$ trong thời gian $t$, để tâm $(rt, r)$ của nó chuyển động sang phải với tốc độ $r$. Một điểm của vành chuyển động trên đường xicloit của @thm:pmc-cycloid.

::: theorem thm:pmc-wheel (Vận tốc của một điểm trên bánh xe lăn)
Điểm $x = r(t - \sin t)$, $y = r(1 - \cos t)$ có vận tốc
$$ \big(r(1 - \cos t),\ r\sin t\big) $$
và tốc độ $2r\left|\sin\frac{t}{2}\right|$. Vận tốc vuông góc với đường thẳng nối điểm đó với tiếp điểm $T = (rt, 0)$, và tốc độ bằng khoảng cách từ điểm đó đến $T$.
:::

::: proof
Vận tốc trung bình là
$$ \left(r - r\cdot\frac{\sin(t + h) - \sin t}{h},\ -r\cdot\frac{\cos(t + h) - \cos t}{h}\right). $$
Theo chứng minh của @prop:pmc-circle, hai thương tiến gần tới $\cos t$ và $-\sin t$. Vậy vận tốc là $(r - r\cos t, r\sin t)$. Bình phương độ dài của nó là
$$ r^2\left(1 - 2\cos t + \cos^2 t + \sin^2 t\right) = 2r^2(1 - \cos t) = 4r^2\sin^2\frac{t}{2}. $$
Vectơ từ $T$ đến điểm đó là $(-r\sin t, r - r\cos t)$. Tích vô hướng của nó với vận tốc là $-r^2\sin t(1 - \cos t) + r^2\sin t(1 - \cos t) = 0$, và bình phương độ dài của nó là $r^2\sin^2 t + r^2(1 - \cos t)^2 = 2r^2(1 - \cos t)$, bằng với bình phương độ dài của vận tốc.
:::

Vận tốc của điểm bằng vận tốc $(r, 0)$ của tâm cộng với vận tốc $(-r\cos t, r\sin t)$ của chuyển động quay quanh tâm. Ở đỉnh, $t = \pi$, hai vận tốc bằng nhau và cộng dồn lại: tốc độ là $2r$, gấp đôi tốc độ của xe đạp. Ở đáy, $t = 0$, chúng triệt tiêu nhau: điểm chạm mặt đường đứng yên tại thời điểm đó. Định lý còn nói nhiều hơn thế. Tại mỗi thời điểm, bánh xe quay quanh tiếp điểm của nó, như thể nó bị ghim tại đó. Mọi điểm đều chuyển động vuông góc với đường thẳng nối nó với $T$, với tốc độ tỉ lệ với khoảng cách từ nó đến $T$. @fig:pmc-wheel-velocity cho thấy điều này.

::: figure fig:pmc-wheel-velocity {fig=s24-pmc-wheel-velocity width=0.75}
Vận tốc của bảy điểm trên một bánh xe lăn, vẽ theo tỉ lệ một nửa, và vận tốc của tâm. Mỗi mũi tên vuông góc với đường nét đứt nối từ tiếp điểm $T$, và độ dài của nó tỉ lệ với khoảng cách tới $T$. Đỉnh chuyển động nhanh gấp đôi tâm, còn $T$ đứng yên.
:::

Vậy câu trả lời cho các câu hỏi ở phần mở đầu như sau. Miếng phản quang vẽ các vòm rộng 2.2 mét và cao 0.7 mét. Tốc độ của nó thay đổi liên tục: bằng 0 khi miếng phản quang chạm mặt đường và gấp đôi tốc độ của xe đạp ở đỉnh. Trong một bức ảnh chụp chiếc xe đạp đang chạy, các nan hoa ở phần trên của bánh xe bị nhòe, còn các nan hoa gần mặt đường thì sắc nét.

::: pitfall pit:pmc-average (Vận tốc trung bình có thể che giấu chuyển động)
Sau một vòng trọn quanh đường tròn, điểm quay về chỗ nó bắt đầu, nên vận tốc trung bình của nó là vectơ không, mặc dù nó chuyển động suốt thời gian đó. Vận tốc trung bình trong một khoảng thời gian dài cho biết rất ít về chuyển động tại một thời điểm. Đó là lý do ta cho $h$ tiến gần tới 0.
:::

::: check chk:pmc-speed
1. Tìm vận tốc trung bình của $x = 2t$, $y = t^2$ từ $t = 1$ đến $t = 3$.
2. Tìm vận tốc của $x = 2t$, $y = t^2$ tại thời điểm $t$, và tốc độ tại $t = 1$.
3. Một quả bóng được ném với tốc độ 30 mét mỗi giây theo góc $30^\circ$. Với $g = 9.8$, nó rơi xuống cách bao xa?
4. Một chiếc xe đạp chạy với tốc độ 5 mét mỗi giây. Miếng phản quang chuyển động nhanh đến đâu khi nó ngang tầm với tâm bánh xe?
:::
