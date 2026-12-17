---
title: "Lời giải"
source: content/S24-precalculus/06-parametric-curves/solutions.md
source_hash: "8de1d56d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pmc-motion
1. Các điểm là $(-3, 4)$, $(-2, 1)$, $(-1, 0)$, $(0, 1)$ và $(1, 4)$. Vì $t = x + 1$, đường cong là parabol $y = (x + 1)^2$ có đỉnh $(-1, 0)$, chạy từ trái sang phải.
2. Tại $t = 3$ điểm ở $(9, 27 - 9) = (9, 18)$.
3. $t^2 = 4$ cho $t = \pm 2$. Chỉ $t = -2$ cho $y = -8 + 6 = -2$, nên điểm đi qua $(4, -2)$ một lần, tại $t = -2$.
4. $x = 2\cos t$, $y = -2\sin t$ với $0 \le t < 2\pi$.
:::

::: answer chk:pmc-eliminate
1. $t = \frac{x - 1}{2}$, nên $y = 2(x - 1) - 3 = 2x - 5$. Toàn bộ đường thẳng được vạch ra.
2. $t = x^2$ với $x \ge 0$, nên $y = x^2 + 1$ với $x \ge 0$: nửa phải của parabol, có đỉnh $(0, 1)$.
3. $(x - 2)^2 + (y + 1)^2 = 9$: đường tròn có tâm $(2, -1)$ và bán kính 3.
4. $x = 1 + 3t$, $y = 2 + 6t$ với $0 \le t \le 1$. Tại $t = \frac{1}{3}$ điểm là $(2, 4)$.
:::

::: answer chk:pmc-cycloid
1. $\left(2\left(\frac{\pi}{2} - 1\right), 2\right) = (\pi - 2, 2) \approx (1.14, 2)$.
2. $y = r(1 - \cos t) = 0$ khi $\cos t = 1$, tức là $t = 2\pi k$ với $k$ là một số nguyên. Khi đó điểm ở $(2\pi kr, 0)$.
3. Miếng phản quang lên tới đỉnh tại $t = \pi$, lúc bánh xe đã đi được $\pi r = 0.3\pi \approx 0.94$ mét.
4. $r(1 - \cos t) = r$ khi $\cos t = 0$, tức là $t = \frac{\pi}{2} + k\pi$.
:::

::: answer chk:pmc-lissajous
1. $\sin\left(t + \frac{\pi}{2}\right) = \cos t$, nên đó là đường tròn đơn vị.
2. $\frac{a}{b} = \frac{4}{6} = \frac{2}{3}$, nên $p = 2$ và $T = \frac{2\pi \cdot 2}{4} = \pi$.
3. Ở đây $p = 2$ và $q = 5$: chạm cạnh phải 2 lần và cạnh trên 5 lần.
4. $\frac{a}{b} = \frac{4}{3}$, nên $b = 200 \cdot \frac{3}{4} = 150$ héc.
:::

::: answer chk:pmc-speed
1. $\left(\frac{6 - 2}{2}, \frac{9 - 1}{2}\right) = (2, 4)$.
2. Vận tốc trung bình là $\left(2, \frac{(t + h)^2 - t^2}{h}\right) = (2, 2t + h)$, tiến gần tới $(2, 2t)$. Tại $t = 1$ tốc độ là $\sqrt{4 + 4} = 2\sqrt{2} \approx 2.83$.
3. $R = \frac{900\sin 60^\circ}{9.8} \approx 79.5$ mét.
4. Ngang tầm với tâm nghĩa là $t = \frac{\pi}{2}$ hoặc $\frac{3\pi}{2}$. Tốc độ là $2r\left|\sin\frac{t}{2}\right| = \sqrt{2}\,r$, gấp $\sqrt{2}$ lần tốc độ $r$ của tâm: $5\sqrt{2} \approx 7.07$ mét mỗi giây.
:::

## Bài tập

::: solution exr:pmc-table
Các điểm là $(-1, 3)$, $(0, 0)$, $(1, -1)$, $(2, 0)$ và $(3, 3)$, chạy từ trái sang phải. Vì $t = x - 1$, đường cong là parabol $y = (x - 1)^2 - 1$ có đỉnh $(1, -1)$.
:::

::: solution exr:pmc-eliminate
(a) $t = y - 4$, nên $x = 3(y - 4) - 2$, hay $x - 3y + 14 = 0$: toàn bộ đường thẳng. (b) $t = \frac{1}{x}$, nên $y = \frac{1}{x^2}$, chỉ với $x > 0$. (c) $x^2 + y^2 = 16$: toàn bộ đường tròn bán kính 4.
:::

::: solution exr:pmc-write
(a) $x = -1 + 4t$, $y = 2 - 2t$ với $0 \le t \le 1$. (b) $x = 2 + 5\cos t$, $y = -3 + 5\sin t$ với $0 \le t < 2\pi$. (c) $x = 4\cos t$, $y = -3\sin t$ với $0 \le t < 2\pi$.
:::

::: solution exr:pmc-cycloid-points
Tại $t = \frac{\pi}{3}$: $\left(0.5\left(\frac{\pi}{3} - \frac{\sqrt{3}}{2}\right), 0.5 \cdot \frac{1}{2}\right) \approx (0.09, 0.25)$. Tại $t = \pi$: $\left(\frac{\pi}{2}, 1\right) \approx (1.57, 1.00)$. Tại $t = \frac{3\pi}{2}$: $\left(0.5\left(\frac{3\pi}{2} + 1\right), 0.5\right) \approx (2.86, 0.50)$.
:::

::: solution exr:pmc-lissajous-count
$\frac{a}{b} = \frac{2}{3}$, nên $p = 2$, $q = 3$ và $T = \frac{2\pi \cdot 2}{2} = 2\pi$. Trong một chu kỳ, đường cong chạm cạnh trái và cạnh phải mỗi cạnh 2 lần, và chạm cạnh trên và cạnh dưới mỗi cạnh 3 lần.
:::

::: solution exr:pmc-range
Ta cần $\frac{225\sin 2\alpha}{9.8} = 20$, nên $\sin 2\alpha = \frac{196}{225} \approx 0.871$. Khi đó $2\alpha \approx 60.6^\circ$ hoặc $2\alpha \approx 180^\circ - 60.6^\circ = 119.4^\circ$, nên $\alpha \approx 30.3^\circ$ hoặc $\alpha \approx 59.7^\circ$.
:::

::: solution exr:pmc-same-path
Cả ba đều có quỹ đạo là đường tròn đơn vị. (a) bắt đầu ở $(1, 0)$ và chạy ngược chiều kim đồng hồ với tốc độ 1. (b) bắt đầu ở $(0, 1)$ và chạy cùng chiều kim đồng hồ với tốc độ 1, vì lúc đầu $x = \sin t$ tăng còn $y = \cos t$ giảm. (c) bắt đầu ở $(1, 0)$ và chạy ngược chiều kim đồng hồ, ở góc $t^2$. Trong khoảng thời gian từ $t$ đến $t + h$, góc tăng thêm $2th + h^2$, nên tốc độ tiến gần tới $2t$: điểm bắt đầu từ trạng thái đứng yên và chạy ngày càng nhanh.
:::

::: solution exr:pmc-ranges
(a) $y = (2^t)^2 = x^2$, nhưng $x = 2^t > 0$: nửa phải của parabol, không kể gốc tọa độ. (b) $y = 1 - 2\sin^2 t = 1 - 2x^2$, với $-1 \le x \le 1$: một cung của parabol, được vạch tới lui. (c) $y = x^2$ với $-1 \le x \le 1$, được vạch tới lui.
:::

::: solution exr:pmc-line-circle
$(1 + t)^2 + 4t^2 = 1$ cho $5t^2 + 2t = 0$, nên $t = 0$ hoặc $t = -\frac{2}{5}$. Các giao điểm là $(1, 0)$ và $\left(\frac{3}{5}, -\frac{4}{5}\right)$.
:::

::: solution exr:pmc-cusp
Vận tốc trung bình là $\left(3t^2 + 3th + h^2,\ 2t + h\right)$, tiến gần tới $(3t^2, 2t)$. Tại $t = 0$ vận tốc là $(0, 0)$: điểm dừng lại trong một khoảnh khắc. Khử $t$ ta được $y^3 = x^2$, hay $y = |x|^{2/3}$. Gần gốc tọa độ, cả hai nửa đều đổ dốc xuống một điểm nhọn, một điểm lùi, giống như các điểm lùi của đường xicloit.
:::

::: solution exr:pmc-ellipse-speed
Theo chứng minh của @prop:pmc-circle, vận tốc là $(-3\sin t, 2\cos t)$. Tốc độ là $\sqrt{9\sin^2 t + 4\cos^2 t} = \sqrt{4 + 5\sin^2 t}$. Nó lớn nhất, bằng 3, tại $t = \frac{\pi}{2}$ và $\frac{3\pi}{2}$, ở hai đầu $(0, \pm 2)$ của trục nhỏ. Nó nhỏ nhất, bằng 2, tại các đỉnh $(\pm 3, 0)$.
:::

::: hint exr:pmc-backward
Làm theo chứng minh của @thm:pmc-wheel với $d$ thay cho $r$ trong phần quay. Điểm chuyển động lùi lại khi tọa độ thứ nhất của vận tốc âm.
:::

::: solution exr:pmc-backward
Như trong @thm:pmc-wheel, vận tốc là $(r - d\cos t, d\sin t)$. Điểm chuyển động lùi lại khi $r - d\cos t < 0$, tức là $\cos t > \frac{r}{d} = 0.9$. Trong một vòng quay, $-\pi < t \le \pi$, điều này đúng khi $|t| < \arccos 0.9 \approx 0.451$. Tỉ lệ đó là $\frac{2 \cdot 0.451}{2\pi} \approx 0.14$: khoảng một phần bảy của mỗi vòng quay.
:::

::: hint exr:pmc-arch-symmetric
Dùng $\sin(2\pi - t) = -\sin t$ và $\cos(2\pi - t) = \cos t$. Ảnh gương của $(x, y)$ qua đường thẳng $x = \pi r$ là $(2\pi r - x, y)$.
:::

::: solution exr:pmc-arch-symmetric
Tại $2\pi - t$ điểm ở $\big(r(2\pi - t + \sin t), r(1 - \cos t)\big) = \big(2\pi r - r(t - \sin t), r(1 - \cos t)\big)$. Đây là $(2\pi r - x(t), y(t))$, ảnh gương của $P(t)$ qua đường thẳng $x = \pi r$.
:::

::: hint exr:pmc-eight
$\sin 2t = 2\sin t\cos t$. Để tìm vận tốc của $y = \sin 2t$, hãy dùng @prop:pmc-circle với $\omega = 2$.
:::

::: solution exr:pmc-eight
$y^2 = 4\sin^2 t\cos^2 t = 4x^2(1 - x^2)$. Điểm ở gốc tọa độ khi $\sin t = 0$, tại $t = 0$ và $t = \pi$ trong một chu kỳ. Vận tốc là $(\cos t, 2\cos 2t)$: nó bằng $(1, 2)$ tại $t = 0$ và $(-1, 2)$ tại $t = \pi$. Góc $\theta$ giữa chúng có $\cos\theta = \frac{-1 + 4}{5} = \frac{3}{5}$, nên $\theta \approx 53.1^\circ$.
:::

::: hint exr:pmc-never-closes
Tại gốc tọa độ, $\sin t = 0$ và $\sin\sqrt{2}\,t = 0$. Điều đó nói gì về $t$ và $\sqrt{2}\,t$?
:::

::: solution exr:pmc-never-closes
Nếu $x = \sin t = 0$ thì $t = m\pi$ với $m$ là một số nguyên. Nếu $y = \sin\sqrt{2}\,t = 0$ thì $\sqrt{2}\,t = n\pi$ với $n$ là một số nguyên. Nếu $t \ne 0$ thì $m \ne 0$, và chia hai đẳng thức cho nhau ta được $\sqrt{2} = \frac{n}{m}$, điều này không thể xảy ra vì $\sqrt{2}$ là số vô tỉ. Vậy $t = 0$. Đường cong rời gốc tọa độ và không bao giờ quay lại đó, nên nó không lặp lại.
:::

::: hint exr:pmc-ladder
Điểm cách đầu trên một khoảng $k$ bằng đầu trên cộng với $k$ lần vectơ đơn vị từ đầu trên đến chân thang, như trong @prop:pmc-standard.
:::

::: solution exr:pmc-ladder
Vectơ từ đầu trên đến chân thang là $(\cos t, -\sin t)$, có độ dài 1. Vậy điểm cách đầu trên một khoảng $k$ là $(0, \sin t) + k(\cos t, -\sin t) = \big(k\cos t, (1 - k)\sin t\big)$. Theo @prop:pmc-standard, nó chuyển động trên đường elip $\frac{x^2}{k^2} + \frac{y^2}{(1 - k)^2} = 1$ có các bán trục $k$ và $1 - k$. Với trung điểm, $k = \frac{1}{2}$, và đây là đường tròn bán kính $\frac{1}{2}$ tâm gốc tọa độ.
:::

::: hint exr:pmc-tangent-top
Hai vectơ $(a, b)$ và $(c, d)$ song song khi $ad - bc = 0$. Hãy so sánh vận tốc với vectơ từ $P(t)$ đến đỉnh.
:::

::: solution exr:pmc-tangent-top
Vectơ từ $P(t)$ đến đỉnh $(rt, 2r)$ là $\big(r\sin t, r(1 + \cos t)\big)$, và vận tốc là $\big(r(1 - \cos t), r\sin t\big)$. Khi đó
$$ r\sin t \cdot r\sin t - r(1 + \cos t) \cdot r(1 - \cos t) = r^2\left(\sin^2 t - 1 + \cos^2 t\right) = 0, $$
nên hai vectơ song song, và đường thẳng theo hướng vận tốc đi qua đỉnh. Điều này cũng suy ra từ @thm:pmc-wheel: đỉnh và $T$ là hai đầu của một đường kính, nên góc tại $P$ trong tam giác có các đỉnh này là góc vuông, theo định lý Thales.
:::

::: hint exr:pmc-cardioid
Bánh xe lăn có tâm tại $C = (2\cos t, 2\sin t)$. Các cung đã tiếp xúc nhau trên hai bánh xe có độ dài bằng nhau. Bán kính $CP$ bắt đầu theo hướng $(-1, 0)$.
:::

::: solution exr:pmc-cardioid
Tiếp điểm bây giờ là $Q = (\cos t, \sin t)$. Cung từ $Q$ đến $P$ trên bánh xe lăn có độ dài $t$, bằng cung từ $(1, 0)$ đến $Q$ trên bánh xe cố định, vì bánh xe không trượt. Bán kính $CQ$ có hướng $(-\cos t, -\sin t)$, ở góc $t + \pi$, và bán kính $CP$ ở xa hơn một cung $t$, ở góc $2t + \pi$. Lúc bắt đầu bán kính $CP$ ở góc $\pi$, nên bánh xe lăn đã quay được $2t$. Do đó $P = C + (\cos(2t + \pi), \sin(2t + \pi)) = (2\cos t - \cos 2t, 2\sin t - \sin 2t)$.

Với $\cos 2t = 2\cos^2 t - 1$ và $\sin 2t = 2\sin t\cos t$,
$$ x - 1 = 2\cos t - 2\cos^2 t = 2(1 - \cos t)\cos t, \qquad y = 2\sin t - 2\sin t\cos t = 2(1 - \cos t)\sin t. $$
Vậy $P - (1, 0) = 2(1 - \cos t)(\cos t, \sin t)$. Vì $2(1 - \cos t) \ge 0$, khoảng cách từ $(1, 0)$ đến $P$ là $2(1 - \cos t)$, và với $t \ne 2\pi k$, tia từ $(1, 0)$ đến $P$ có hướng $(\cos t, \sin t)$, tạo với trục $x$ góc $t$. Đường cong này là một đường hình tim, và Chương 7 sẽ gặp lại nó.
:::
