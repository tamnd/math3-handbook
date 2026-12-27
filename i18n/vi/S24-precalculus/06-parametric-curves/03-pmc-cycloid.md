---
title: "Đường xicloit"
source: content/S24-precalculus/06-parametric-curves/03-pmc-cycloid.md
source_hash: "a9074c6d"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể trả lời câu hỏi đầu tiên của chương. Một bánh xe lăn dọc theo một đường thẳng, và ta theo dõi một điểm trên vành của nó.

::: definition def:pmc-cycloid (Đường xicloit)
Một bánh xe bán kính $r$ lăn không trượt dọc theo một đường thẳng. **Đường xicloit** là đường cong được vạch ra bởi một điểm trên vành bánh xe.
:::

“Không trượt” nghĩa là bánh xe không bị trượt đi trên mặt đất: độ dài phần mặt đất mà bánh xe đã lăn qua bằng độ dài phần vành đã chạm vào nó. Chỉ một điều kiện này xác định toàn bộ đường cong.

## Các phương trình

Đặt đường thẳng trên trục $x$ và cho bánh xe lăn sang phải, với điểm $P$ ở gốc tọa độ $O$ lúc bắt đầu. Gọi $t$ là góc, tính bằng radian, mà bánh xe đã quay được. @fig:pmc-cycloid-derive vẽ bánh xe tại góc $t = 2.2$.

::: theorem thm:pmc-cycloid (Các phương trình của đường xicloit)
Sau khi bánh xe đã quay được góc $t$, điểm ở vị trí
$$ x = r(t - \sin t), \qquad y = r(1 - \cos t). $$
:::

::: proof
Gọi $T$ là điểm bánh xe chạm mặt đất, và $C$ là tâm của nó. Theo @prop:rad-arc-sector, cung $TP$ của vành có độ dài $rt$. Vì bánh xe không trượt, $OT$ cũng có độ dài $rt$, nên $T = (rt, 0)$ và $C = (rt, r)$.

Lúc bắt đầu, bán kính $CP$ hướng thẳng xuống, theo hướng $(0, -1)$. Khi lăn sang phải, bánh xe quay cùng chiều kim đồng hồ, nên sau góc $t$ bán kính $CP$ hướng theo hướng của $(0, -1)$ quay cùng chiều kim đồng hồ một góc $t$. Hướng đó là $(-\sin t, -\cos t)$. Do đó
$$ P = C + r(-\sin t, -\cos t) = (rt - r\sin t,\ r - r\cos t). $$
:::

::: figure fig:pmc-cycloid-derive {fig=s24-pmc-cycloid-derive width=0.85}
Thiết lập đường xicloit với $r = 1$ và $t = 2.2$. Mặt đất $OT$ và cung $TP$ của vành (cả hai đều nét đậm) có cùng độ dài $rt$. Điểm $P$ nằm ở góc $t$ tính từ bán kính hướng xuống $CT$. Nó cách $C$ một khoảng nằm ngang $r\sin t$ về bên trái và thấp hơn nó một độ cao $r\cos t$ (ở đây $\cos t < 0$, nên $P$ ở phía trên $C$).
:::

Có thể kiểm tra hướng tại một vài góc. Tại $t = \frac{\pi}{2}$ bánh xe đã quay một phần tư vòng, và $P$ ở độ cao $r$ bên trái tâm: công thức cho $\left(r\left(\frac{\pi}{2} - 1\right), r\right)$, cách $C = \left(\frac{\pi r}{2}, r\right)$ một khoảng $r$ về bên trái. Tại $t = \pi$ công thức cho $(\pi r, 2r)$, đỉnh của bánh xe.

## Hình dạng của một vòm

Khi $t$ chạy từ 0 đến $2\pi$, điểm nhô lên khỏi mặt đất, lên tới đỉnh tại $t = \pi$, và lại hạ xuống tại $t = 2\pi$. Vậy một vòm của đường xicloit có bề rộng $2\pi r$, bằng chu vi của bánh xe, và chiều cao $2r$, bằng đường kính. Các vòm lặp lại: $x(t + 2\pi) = x(t) + 2\pi r$ và $y(t + 2\pi) = y(t)$. Giữa các vòm, đường cong gặp mặt đất tại những điểm nhọn, gọi là điểm lùi, tại $x = 0, \pm 2\pi r, \pm 4\pi r, \dots$.

::: example ex:pmc-reflector (Miếng phản quang)
Với bánh xe đạp ở phần mở đầu, $r = 0.35$ mét. Mỗi vòm rộng $2\pi \cdot 0.35 \approx 2.20$ mét và cao $0.70$ mét. Một phần tư vòng sau khi miếng phản quang chạm mặt đường, nó ở vị trí
$$ \left(0.35\left(\frac{\pi}{2} - 1\right),\ 0.35\right) \approx (0.20,\ 0.35), $$
mới chỉ tiến lên 20 xentimét nhưng đã lên cao 35 xentimét. Vòm dốc ở gần mặt đường và thoải ở gần đỉnh.
:::

Đường xicloit có hai số đo nổi tiếng. Diện tích dưới một vòm là $3\pi r^2$, gấp ba lần diện tích bánh xe, và độ dài của một vòm là $8r$, gấp bốn lần đường kính. Chúng được tìm ra vào thế kỷ 17; cuốn N2 *Giải tích nhiều biến* tìm cả hai bằng tích phân, độ dài trong Chương 3 và diện tích trong một bài tập của Chương 13. Phần ghi chú kể lại câu chuyện đó.

::: pitfall pit:pmc-radians (Góc $t$ tính bằng radian, và nó không nằm trên hình vẽ)
Điều kiện lăn $OT = rt$ chỉ đúng khi $t$ tính bằng radian. Hơn nữa, $t$ là góc mà bánh xe đã quay được, tức là góc tại $C$ trong @fig:pmc-cycloid-derive. Nó không phải là góc của tia từ $O$ tới $P$, và cũng không phải là một góc mà bạn đọc được trên quỹ đạo.
:::

## Các điểm bên trong và bên ngoài vành

Một miếng phản quang gắn trên một nan hoa, cách tâm một khoảng $d$, chuyển động theo cùng cách đó, với $d$ thay cho $r$ trong phần quay. Tâm vẫn ở $(rt, r)$, nên điểm ở vị trí
$$ x = rt - d\sin t, \qquad y = r - d\cos t. $$
Một đường cong như vậy được gọi là đường trôcôit. @fig:pmc-trochoids vẽ hai loại.

Nếu $d < r$, điểm nằm bên trong vành. Độ cao $r - d\cos t$ của nó luôn nằm giữa $r - d > 0$ và $r + d$, nên nó không bao giờ chạm mặt đất, và quỹ đạo là một làn sóng trơn. Nếu $d > r$, điểm nằm bên ngoài vành, như gờ của bánh xe lửa, phần thò xuống thấp hơn mặt trên của đường ray để giữ đoàn tàu trên đường. Ở đáy của mỗi vòng quay, điểm nằm dưới mặt đất, và quỹ đạo có các vòng xoắn.

::: figure fig:pmc-trochoids {fig=s24-pmc-trochoids width=0.95}
Hai đường trôcôit với $r = 1$, ứng với hai vòng quay của bánh xe. (a) $d = \frac{1}{2}$: một điểm trên nan hoa vẽ một làn sóng không bao giờ chạm mặt đất. (b) $d = \frac{3}{2}$: một điểm trên gờ của bánh xe lửa vẽ các vòng xoắn, và tụt xuống dưới đường ray ở đáy của mỗi vòng quay.
:::

Trên mỗi vòng xoắn, điểm chuyển động lùi lại, ngược với chuyển động của đoàn tàu. Để thấy điều này ở gần $t = 0$, hãy nhớ lại từ @thm:nfo-sinc rằng $\sin t \approx t$ khi $t$ nhỏ. Khi đó $x \approx rt - dt = (r - d)t$, là số âm với $t > 0$ nhỏ khi $d > r$. Vậy trong khi đoàn tàu tiến lên, phần thấp nhất của gờ bánh xe lại lùi về sau. @sec:pmc-speed làm cho cụm từ “lùi về sau” trở nên chính xác, bằng một vận tốc.

::: check chk:pmc-cycloid
1. Một bánh xe bán kính 2 đã quay được $\frac{\pi}{2}$. Điểm của đường xicloit ở đâu?
2. Vào những thời điểm nào thì điểm của đường xicloit nằm trên mặt đất, và ở đâu?
3. Một bánh xe bán kính 0.3 mét lăn cho đến khi miếng phản quang, vốn bắt đầu ở đáy, lần đầu lên tới đỉnh. Bánh xe đã đi được bao xa?
4. Với $t$ nào thì điểm của đường xicloit ở độ cao $r$, độ cao của tâm?
:::
