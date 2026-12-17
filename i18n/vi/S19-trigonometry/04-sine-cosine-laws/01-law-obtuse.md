---
title: "Sin và côsin của góc tù"
source: content/S19-trigonometry/04-sine-cosine-laws/01-law-obtuse.md
source_hash: "8f4ba616"
translator: agent
reviewed_by: ""
---

Ở Chương 1, sin của một góc là tỉ số giữa hai cạnh của một tam giác vuông. Một tam giác vuông không có góc tù, nên định nghĩa này dừng lại ở $90^\circ$. Nhưng một tam giác có thể có một góc tù, và các định lý của chương này cần sin và côsin của nó. Trong mục này, ta mô tả các tỉ số bằng tọa độ, và khi đó cùng mô tả ấy dùng được tới $180^\circ$.

## Một điểm trên cạnh thứ hai

Đặt một góc $\theta$ với đỉnh tại gốc tọa độ $O$, và với một cạnh nằm dọc theo chiều dương của trục $x$. Quay cạnh kia ngược chiều kim đồng hồ, sao cho nó nằm phía trên trục $x$. Cho $P = (x, y)$ là một điểm trên cạnh thứ hai này, cách $O$ một khoảng $r = OP > 0$.

::: definition def:law-obtuse (Sin, côsin và tang tới $180^\circ$)
Cho $0^\circ < \theta < 180^\circ$, và cho $P = (x, y)$ là một điểm trên cạnh thứ hai của $\theta$, như trên, với $r = OP$. Khi đó
$$ \sin \theta = \frac{y}{r}, \qquad \cos \theta = \frac{x}{r}, \qquad \tan \theta = \frac{y}{x} \quad \text{khi } x \ne 0 . $$
:::

Các giá trị này không phụ thuộc vào cách chọn $P$. Một điểm khác của cùng cạnh đó là $P' = (kx, ky)$ với $k > 0$, ở khoảng cách $kr$, và thừa số $k$ bị triệt tiêu trong mỗi tỉ số.

Với một góc nhọn, định nghĩa này cho các tỉ số của Chương 1. Cho $Q = (x, 0)$. Tam giác $OQP$ có góc vuông tại $Q$ và góc $\theta$ tại $O$. Cạnh đối của $\theta$ là $y$, cạnh kề của $\theta$ là $x$, và cạnh huyền là $r$. Vậy $\frac{y}{r}$, $\frac{x}{r}$ và $\frac{y}{x}$ là sin, côsin và tang của @def:rtt-trig.

Với $\theta = 90^\circ$, cạnh thứ hai là chiều dương của trục $y$, và ta có thể lấy $P = (0, 1)$. Vậy $\sin 90^\circ = 1$ và $\cos 90^\circ = 0$, và tang của $90^\circ$ không xác định.

Với một góc tù, $P$ nằm bên trái trục $y$, nên $x < 0$ (@fig:law-obtuse). Điểm đó vẫn nằm phía trên trục $x$, nên $y > 0$.

::: figure fig:law-obtuse {fig=s19-law-obtuse width=0.6}
Một góc tù $\theta$ và một điểm $P(x, y)$ trên cạnh thứ hai của nó, với $x < 0$. Ảnh đối xứng $P'(-x, y)$ qua trục $y$ nằm trên cạnh thứ hai của góc nhọn $180^\circ - \theta$.
:::

Vậy với mọi góc nằm giữa $0^\circ$ và $180^\circ$:

1. $\sin \theta > 0$;
2. $\cos \theta > 0$ với góc nhọn, $\cos 90^\circ = 0$, và $\cos \theta < 0$ với góc tù;
3. $\sin^2 \theta + \cos^2 \theta = 1$, vì $x^2 + y^2 = r^2$ theo công thức khoảng cách (@cor:pyt-distance).

## Góc bù nhau

Ảnh đối xứng trong @fig:law-obtuse cho các giá trị của một góc tù từ các giá trị của một góc nhọn.

::: proposition prop:law-supplement (Góc bù nhau)
Với $0^\circ < \theta < 180^\circ$,
$$ \sin(180^\circ - \theta) = \sin \theta, \qquad \cos(180^\circ - \theta) = -\cos \theta , $$
và $\tan(180^\circ - \theta) = -\tan \theta$ khi $\theta \ne 90^\circ$.
:::

::: proof
Cho $P = (x, y)$ là một điểm trên cạnh thứ hai của $\theta$, và cho $P' = (-x, y)$ là ảnh đối xứng của nó qua trục $y$. Phép đối xứng giữ nguyên độ dài, nên $OP' = OP = r$. Nó cũng giữ nguyên góc, và nó đổi chỗ hai nửa của trục $x$. Vậy góc giữa $OP'$ và chiều dương của trục $x$ bằng góc giữa $OP$ và chiều âm của trục $x$. Góc $\theta$ và góc này cùng nhau tạo thành góc bẹt trên trục $x$, nên góc này bằng $180^\circ - \theta$. Do đó $P'$ nằm trên cạnh thứ hai của $180^\circ - \theta$, và
$$ \sin(180^\circ - \theta) = \frac{y}{r} = \sin \theta, \qquad \cos(180^\circ - \theta) = \frac{-x}{r} = -\cos \theta . $$
Tang là thương của hai giá trị này.
:::

::: example ex:law-exact (Giá trị chính xác của các góc tù)
Theo @prop:law-supplement và các giá trị của Chương 2:

| $\theta$ | $120^\circ$ | $135^\circ$ | $150^\circ$ |
| --- | --- | --- | --- |
| $\sin \theta$ | $\frac{\sqrt3}{2}$ | $\frac{\sqrt2}{2}$ | $\frac12$ |
| $\cos \theta$ | $-\frac12$ | $-\frac{\sqrt2}{2}$ | $-\frac{\sqrt3}{2}$ |
| $\tan \theta$ | $-\sqrt3$ | $-1$ | $-\frac{\sqrt3}{3}$ |

Chẳng hạn, $\sin 120^\circ = \sin 60^\circ$ và $\cos 120^\circ = -\cos 60^\circ$. Máy tính cầm tay ở chế độ độ cho cùng các giá trị: $\cos 120^\circ = -0.5$.
:::

## Một giá trị sin, hai góc

Theo @prop:law-supplement, các góc $30^\circ$ và $150^\circ$ có cùng sin bằng $\frac12$. Tổng quát, mỗi giá trị $s$ với $0 < s < 1$ là sin của hai góc nằm giữa $0^\circ$ và $180^\circ$: một góc nhọn $\theta$ và góc tù $180^\circ - \theta$. Máy tính cầm tay chỉ cho góc nhọn.

::: pitfall pit:law-one-sine (Sin không xác định góc)
Nếu $\sin B = 0.8$ trong một tam giác, thì $B \approx 53.13^\circ$ hoặc $B \approx 126.87^\circ$. Cả hai đều có thể xảy ra, cho tới khi bạn kiểm tra các yếu tố khác của tam giác. Mục 4 cho thấy khi nào góc thứ hai cho một tam giác thứ hai.
:::

Côsin không gặp vấn đề này.

::: proposition prop:law-cosine-fixes (Côsin xác định góc)
Nếu $0^\circ < \alpha < \beta < 180^\circ$ thì $\cos \alpha > \cos \beta$. Vậy hai góc khác nhau nằm giữa $0^\circ$ và $180^\circ$ có côsin khác nhau.
:::

::: proof
Nếu cả hai góc đều nhọn thì $90^\circ - \alpha > 90^\circ - \beta$, nên $\cos \alpha = \sin(90^\circ - \alpha) > \sin(90^\circ - \beta) = \cos \beta$ theo @prop:rtt-complement và @prop:rtt-increasing. Nếu $\alpha$ nhọn và $\beta \ge 90^\circ$ thì $\cos \alpha > 0 \ge \cos \beta$. Nếu $\alpha \ge 90^\circ$, đặt $\alpha' = 180^\circ - \beta$ và $\beta' = 180^\circ - \alpha$. Khi đó $0^\circ < \alpha' < \beta' \le 90^\circ$, và hai trường hợp đầu cho $\cos \alpha' > \cos \beta'$. Theo @prop:law-supplement, điều này nghĩa là $-\cos \beta > -\cos \alpha$, và $\cos \alpha > \cos \beta$.
:::

Vì vậy khi ta biết côsin của một góc của tam giác, ta biết góc đó. Côsin âm có nghĩa là góc tù.

::: check chk:law-obtuse
1. Tìm chính xác $\sin 135^\circ$ và $\cos 150^\circ$.
2. Biết $\sin 25^\circ \approx 0.4226$ và $\cos 25^\circ \approx 0.9063$, hãy cho $\sin 155^\circ$ và $\cos 155^\circ$.
3. Tìm mọi góc nằm giữa $0^\circ$ và $180^\circ$ có $\sin \theta = \frac{\sqrt2}{2}$, và mọi góc có $\cos \theta = -\frac12$.
:::
