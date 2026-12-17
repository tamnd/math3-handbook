---
title: Lời giải
source: content/S24-precalculus/07-polar-curves/solutions.md
source_hash: "a8eaaf12"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plr-coordinates
1. $\left(2\cos\frac{\pi}{6}, 2\sin\frac{\pi}{6}\right) = (\sqrt{3}, 1)$, tiếp theo là $(-3, 0)$, và $\left(\sqrt{2} \cdot \left(-\frac{\sqrt{2}}{2}\right), \sqrt{2} \cdot \left(-\frac{\sqrt{2}}{2}\right)\right) = (-1, -1)$.
2. $\left(\sqrt{2}, -\frac{\pi}{4}\right)$; tiếp theo $r = 2$ trong góc phần tư thứ hai với $\tan\theta = -\frac{1}{\sqrt{3}}$, nên $\left(2, \frac{5\pi}{6}\right)$; và $\left(5, \frac{\pi}{2}\right)$.
3. $d^2 = 4 + 4 - 8\cos\left(-\frac{2\pi}{3}\right) = 8 + 4 = 12$, nên $d = 2\sqrt{3}$.
:::

::: answer chk:plr-names
1. Chẳng hạn $\left(3, \frac{9\pi}{4}\right)$ và $\left(-3, \frac{5\pi}{4}\right)$.
2. $\left(-4\cos\frac{\pi}{2}, -4\sin\frac{\pi}{2}\right) = (0, -4)$.
3. $r^2 = 6r\sin\theta$, nên $r = 6\sin\theta$. Đó là đường tròn tâm $(0, 3)$ bán kính 3.
4. $P$ là điểm Descartes $(-2, 0)$. Tên $(2, \pi)$ của nó thỏa mãn $r = 2$, nên $P$ nằm trên đường tròn. Tên $(-2, 0)$ của nó thỏa mãn $\theta = 0$, nên $P$ cũng nằm trên đường cong đó, vốn là cả trục $x$.
:::

::: answer chk:plr-curves
1. $r^2 = 4r\cos\theta$ cho $x^2 + y^2 = 4x$, hay $(x - 2)^2 + y^2 = 4$: tâm $(2, 0)$ và bán kính 2.
2. Khoảng cách giữa các vòng là $2\pi \cdot 3 = 6\pi$. Lần đầu tiên cắt nửa dương của trục $y$ là tại $\theta = \frac{\pi}{2}$, tại điểm $\left(0, \frac{3\pi}{2}\right)$.
3. $r = 3$ cho $\left(\frac{3}{2}, \frac{3\sqrt{3}}{2}\right)$, và $r = 1$ cho $\left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$.
4. Chân đường vuông góc, $\left(2, \frac{\pi}{4}\right)$, tức là $(\sqrt{2}, \sqrt{2})$. Đường thẳng là $x\cos\frac{\pi}{4} + y\sin\frac{\pi}{4} = 2$, hay $x + y = 2\sqrt{2}$.
:::

::: answer chk:plr-roses
1. 12, 7 và 4.
2. Chỉ phép thử thứ hai: $f(\pi - \theta) = 1 + \sin\theta = f(\theta)$, trong khi $f(-\theta) = f(\theta + \pi) = 1 - \sin\theta$.
3. $\frac{\pi}{4 \cdot 3} = \frac{\pi}{12}$. Đường hoa hồng $r = 2\cos 2\theta$ là $r = \cos 2\theta$ phóng to gấp 2, nên một cánh có diện tích $4 \cdot \frac{\pi}{8} = \frac{\pi}{2}$.
4. $\sin 3\theta = \cos 3\left(\theta - \frac{\pi}{6}\right)$, nên quay một góc $\frac{\pi}{6}$.
:::

::: answer chk:plr-conics
1. $r = \frac{3}{1 - \frac{1}{2}\cos\theta}$, nên $e = \frac{1}{2}$ và $ep = 3$, $p = 6$. Đó là một đường elip.
2. Tại $\theta = \pi$, $r = \frac{4}{4} = 1$, điểm $(-1, 0)$. Tại $\theta = 0$, $r = \frac{4}{-2} = -2$, và tên $(-2, 0)$ cho điểm $(-2, 0)$. Đỉnh thứ hai có $r$ âm.
3. $a(1 - e^2) = 227.9 \times 0.9914 \approx 225.9$, nên $r = \frac{225.9}{1 - 0.093\cos\theta}$ triệu km.
:::

## Bài tập

::: solution exr:plr-convert
(a) $(-3\sqrt{3}, 3)$, $(\sqrt{2}, -\sqrt{2})$ và $(5, 0)$. (b) $\left(2\sqrt{2}, -\frac{3\pi}{4}\right)$; tiếp theo $r = \sqrt{9 + 27} = 6$ trong góc phần tư thứ tư, nên $\left(6, -\frac{\pi}{3}\right)$; và $(4, \pi)$.
:::

::: solution exr:plr-names
Điểm đó là $\left(3, \frac{\pi}{2}\right)$, nên theo @prop:plr-names các tên của nó là $\left(3, \frac{\pi}{2}\right)$, $\left(3, -\frac{3\pi}{2}\right)$, $\left(-3, \frac{3\pi}{2}\right)$ và $\left(-3, -\frac{\pi}{2}\right)$. Điểm có tên $\left(-1, \frac{\pi}{6}\right)$ là $\left(-\frac{\sqrt{3}}{2}, -\frac{1}{2}\right)$, và điểm có tên $\left(-3, -\frac{\pi}{2}\right)$ là $(0, 3)$.
:::

::: solution exr:plr-equations
(a) $x^2 + y^2 = 25$, một đường tròn. (b) $y = \sqrt{3}\,x$, cả đường thẳng, vì $r$ có thể âm. (c) $x^2 + (y - 3)^2 = 9$, một đường tròn. (d) $y = 2$, một đường thẳng. (e) $r = 4\cos\theta$. (f) $r\cos\theta = 3$. (g) $\theta = -\frac{\pi}{4}$.
:::

::: solution exr:plr-table
Các giá trị của $r$ là $2$, $2 + \sqrt{2} \approx 3.41$, $4$, $3.41$, $2$, $2 - \sqrt{2} \approx 0.59$, $0$ và $0.59$. Vì $\sin\theta = \cos\left(\theta - \frac{\pi}{2}\right)$ nên đây là đường hình tim $r = 2(1 + \cos\theta)$ quay một góc $\frac{\pi}{2}$, theo @prop:plr-turn.
:::

::: solution exr:plr-petals
5, 8 và 20. Chẳng hạn $r = \cos 4\theta$ có 8 cánh và $r = \cos 9\theta$ có 9 cánh.
:::

::: solution exr:plr-triangle
Lấy $OP_1 = r_1$ làm đáy. Chiều cao là khoảng cách từ $P_2$ đến đường thẳng $OP_1$, bằng $r_2|\sin(\theta_2 - \theta_1)|$. Để thấy điều này, hãy quay hình một góc $-\theta_1$. Khi đó $P_1$ nằm trên nửa dương của trục $x$, và $P_2$ có tên $(r_2, \theta_2 - \theta_1)$, nên @prop:plr-convert cho độ cao của nó. Với các số đã cho, hai cạnh là 4 và 6, và theo @prop:plr-distance, cạnh thứ ba có bình phương $16 + 36 - 48\cos\frac{\pi}{3} = 28$, nên nó bằng $2\sqrt{7}$. Diện tích là $\frac{1}{2} \cdot 4 \cdot 6 \cdot \sin\frac{\pi}{3} = 6\sqrt{3}$.
:::

::: solution exr:plr-circle-general
Nhân với $r$: $r^2 = 2ar\cos\theta + 2br\sin\theta$, tức là $x^2 + y^2 = 2ax + 2by$, hay $(x - a)^2 + (y - b)^2 = a^2 + b^2$. Đây là đường tròn tâm $(a, b)$ bán kính $\sqrt{a^2 + b^2}$, đi qua $O$. Vậy mọi điểm có tên là một nghiệm đều nằm trên đường tròn. Ngược lại, cho $P \neq O$ nằm trên đường tròn, và lấy tên $(s, \varphi)$ của nó với $s = OP > 0$. Khi đó $s^2 = 2as\cos\varphi + 2bs\sin\varphi$, và chia cho $s$ cho thấy tên này thỏa mãn phương trình. Cực thỏa mãn phương trình với góc $\theta$ sao cho $(\cos\theta, \sin\theta)$ vuông góc với $(a, b)$.
:::

::: solution exr:plr-directrix-right
Với đường chuẩn $x = p$, khoảng cách từ $P = (x, y)$ là $|p - x|$, và một tên $(s, \varphi)$ thỏa mãn $r = \frac{ep}{1 + e\cos\theta}$ đúng khi $s = e(p - s\cos\varphi) = e(p - x)$. Phần còn lại của chứng minh @thm:plr-conic không đổi, với $p - x$ thay cho $x + p$. Với đường chuẩn $y = -p$, dùng $|y + p|$ và $s = e(s\sin\varphi + p) = e(y + p)$.
:::

::: solution exr:plr-identify
(a) $r = \frac{2}{1 + \frac{3}{4}\cos\theta}$: $e = \frac{3}{4}$, $p = \frac{8}{3}$, một đường elip với đường chuẩn $x = \frac{8}{3}$. Các đỉnh ứng với $\theta = 0$, $r = \frac{8}{7}$, và $\theta = \pi$, $r = 8$: các điểm $\left(\frac{8}{7}, 0\right)$ và $(-8, 0)$.

(b) $r = \frac{5/2}{1 - \cos\theta}$: $e = 1$, $p = \frac{5}{2}$, một đường parabol với đường chuẩn $x = -\frac{5}{2}$ và đỉnh $\left(-\frac{5}{4}, 0\right)$.

(c) $e = 2$ và $ep = 3$, nên $p = \frac{3}{2}$: một đường hypebol với đường chuẩn $x = \frac{3}{2}$. Tại $\theta = 0$, $r = 1$, điểm $(1, 0)$; tại $\theta = \pi$, $r = -3$, và $(-3, \pi)$ là điểm $(3, 0)$. Đó là hai đỉnh, ở hai phía của đường chuẩn.
:::

::: solution exr:plr-cardioid-chord
Cho đường thẳng đi qua $O$ có các hướng $\theta$ và $\theta + \pi$. Vì $r \ge 0$ trên đường hình tim, điểm duy nhất khác $O$ của nó trên tia ứng với $\theta$ cách $O$ một khoảng $a(1 + \cos\theta)$, và trên tia đối thì khoảng cách đó là $a(1 + \cos(\theta + \pi)) = a(1 - \cos\theta)$. Hai điểm nằm ở hai phía của $O$, nên dây cung có độ dài $a(1 + \cos\theta) + a(1 - \cos\theta) = 2a$. Với $\theta = 0$, một đầu mút chính là cực, và độ dài vẫn là $2a$.
:::

::: solution exr:plr-mercury
$a(1 - e^2) = 57.9 \times 0.9576 \approx 55.4$, nên $r = \frac{55.4}{1 - 0.206\cos\theta}$ triệu km. Khoảng cách gần nhất là $a(1 - e) \approx 46.0$ và xa nhất là $a(1 + e) \approx 69.8$ triệu km. Như trong @sec:plr-conics, Sao Thủy quay nhanh hơn tại điểm gần nhất theo hệ số $\left(\frac{1.206}{0.794}\right)^2 \approx 2.31$.
:::

::: hint exr:plr-lemniscate
Trong tọa độ cực, $F_2 = (a, 0)$ và $F_1 = (a, \pi)$. Dùng @prop:plr-distance cho $PF_1^2$ và $PF_2^2$, rồi nhân lại.
:::

::: solution exr:plr-lemniscate
Với $P$ có tên $(r, \theta)$, @prop:plr-distance cho $PF_2^2 = r^2 + a^2 - 2ar\cos\theta$ và $PF_1^2 = r^2 + a^2 + 2ar\cos\theta$. Vì cả hai vế đều không âm, $PF_1 \cdot PF_2 = a^2$ tương đương với
$$ (r^2 + a^2)^2 - 4a^2r^2\cos^2\theta = a^4, \quad\text{hay}\quad r^2\left(r^2 + 2a^2 - 4a^2\cos^2\theta\right) = 0. $$
Vì $4\cos^2\theta - 2 = 2\cos 2\theta$, điều này nói rằng $r = 0$ hoặc $r^2 = 2a^2\cos 2\theta$. Với $P \neq O$, mọi tên đều có $r \neq 0$, và cực thỏa mãn $r^2 = 2a^2\cos 2\theta$ với $\theta = \frac{\pi}{4}$. Vậy tập đó là đường cong $r^2 = 2a^2\cos 2\theta$. Vì $\cos 2\theta$ không đổi khi thay $\theta$ bởi $-\theta$, $\pi - \theta$ hoặc $\theta + \pi$, chứng minh của @prop:plr-symmetry cho cả ba tính đối xứng.
:::

::: hint exr:plr-cardioid-area
Viết $(1 + \cos\theta)^2 = \frac{3}{2} + 2\cos\theta + \frac{1}{2}\cos 2\theta$, và dùng @thm:moivre-cos-sum hai lần.
:::

::: solution exr:plr-cardioid-area
Theo gợi ý,
$$ S_N = \frac{\pi}{N}\sum_{i = 0}^{N - 1}\left(\frac{3}{2} + 2\cos\theta_i + \frac{1}{2}\cos 2\theta_i\right) = \frac{\pi}{N}\left(\frac{3N}{2} + 2\sum_{i = 0}^{N - 1}\cos\frac{2\pi i}{N} + \frac{1}{2}\sum_{i = 0}^{N - 1}\cos\frac{4\pi i}{N}\right). $$
Tổng thứ nhất bằng 0 theo @cor:moivre-full-turn. Tổng thứ hai bằng 0 theo @thm:moivre-cos-sum với góc $\frac{4\pi}{N}$, góc này không phải là bội của $2\pi$ khi $N \ge 3$, trong khi $\sin\frac{N}{2} \cdot \frac{4\pi}{N} = \sin 2\pi = 0$. Vậy $S_N = \frac{3\pi}{2}$. Đường hình tim được vẽ một lần trong một vòng trọn, nên diện tích của nó là $\frac{3\pi}{2}$, và phép phóng to nó theo hệ số $a$ có diện tích $\frac{3}{2}\pi a^2$.
:::

::: hint exr:plr-rose-cartesian
Với mọi tên, $r^2\cos 2\theta = x^2 - y^2$. Với chiều ngược lại, đặt $\rho = OP$, và xét riêng hai trường hợp $x^2 - y^2 \ge 0$ và $x^2 - y^2 < 0$.
:::

::: solution exr:plr-rose-cartesian
Với mọi tên $(r, \theta)$ của $P = (x, y)$, $r^2\cos 2\theta = r^2\cos^2\theta - r^2\sin^2\theta = x^2 - y^2$. Nếu một tên thỏa mãn $r = \cos 2\theta$ thì $r^3 = r^2\cos 2\theta = x^2 - y^2$, và bình phương lên ta được $(x^2 + y^2)^3 = r^6 = (x^2 - y^2)^2$.

Ngược lại, cho $(x^2 + y^2)^3 = (x^2 - y^2)^2$, và $\rho = OP$, sao cho $\rho^3 = |x^2 - y^2|$. Cực nằm trên đường hoa hồng, tại $\theta = \frac{\pi}{4}$. Với $P \neq O$, lấy một tên $(\rho, \theta)$, sao cho $x^2 - y^2 = \rho^2\cos 2\theta$. Nếu $x^2 - y^2 \ge 0$ thì $\rho^3 = \rho^2\cos 2\theta$ và $\rho = \cos 2\theta$. Nếu $x^2 - y^2 < 0$ thì $-\rho = \cos 2\theta = \cos 2(\theta + \pi)$, nên tên $(-\rho, \theta + \pi)$ thỏa mãn $r = \cos 2\theta$.
:::

::: hint exr:plr-asymptotes
Với một điểm ở xa $(x, y)$ của đường hypebol $\frac{(x - x_0)^2}{a^2} - \frac{y^2}{b^2} = 1$, hãy so sánh $\frac{y}{x}$ với $\frac{y}{x - x_0}$.
:::

::: solution exr:plr-asymptotes
Từ $\cos\alpha = \frac{1}{e}$ ta có $\sin\alpha = \sqrt{1 - \frac{1}{e^2}} = \frac{\sqrt{e^2 - 1}}{e}$, nên $\tan\alpha = \sqrt{e^2 - 1}$. Theo @thm:fdx-eccentricity, $a = \frac{ep}{e^2 - 1}$ và $b = \frac{ep}{\sqrt{e^2 - 1}}$, nên $\frac{b}{a} = \sqrt{e^2 - 1} = \tan\alpha$.

Bán kính $|r|$ lớn đúng khi $\theta$ gần $\pm\alpha$, nên từ $O$ ta thấy các điểm ở xa của đường hypebol theo các hướng gần $\pm\alpha$ hoặc các hướng ngược lại. Với một điểm ở xa, $\frac{y^2}{(x - x_0)^2} = \frac{b^2}{a^2}\left(1 - \frac{a^2}{(x - x_0)^2}\right)$ gần bằng $\frac{b^2}{a^2}$, và $\frac{x}{x - x_0}$ gần bằng 1. Vậy hệ số góc của $OP$ gần bằng $\pm\frac{b}{a} = \pm\tan\alpha$, hệ số góc của các đường tiệm cận. N1 làm cho điều này chính xác bằng giới hạn.
:::

::: hint exr:plr-doubling-spiral
Ở đây $r > 0$ với mọi $\theta$. Với (b), dùng @prop:plr-turn, và lưu ý rằng phép phóng to theo hệ số $c > 0$ từ cực biến điểm có tên $(s, \varphi)$ thành điểm có tên $(cs, \varphi)$.
:::

::: solution exr:plr-doubling-spiral
(a) Vì $r > 0$ nên các điểm của đường xoắn ốc trên tia ứng với góc $\alpha$ có tên $(2^{\theta/(2\pi)}, \theta)$ với $\theta = \alpha + 2\pi k$ với mọi số nguyên $k$. Khoảng cách của chúng đến cực là $2^{\alpha/(2\pi)} \cdot 2^k$, tăng gấp đôi từ điểm này sang điểm kế tiếp, và tiến gần 0 khi $k$ chạy qua $-1, -2, -3, \dots$.

(b) Theo @prop:plr-turn, đường xoắn ốc sau khi quay là $r = 2^{(\theta - \beta)/(2\pi)} = c \cdot 2^{\theta/(2\pi)}$ với $c = 2^{-\beta/(2\pi)}$. Đây là tập các điểm có tên $(cs, \theta)$ với $s = 2^{\theta/(2\pi)}$, tức là ảnh của đường xoắn ốc qua phép phóng to theo hệ số $c$.
:::
