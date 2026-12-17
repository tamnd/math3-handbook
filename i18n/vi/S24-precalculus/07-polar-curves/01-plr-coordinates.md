---
title: "Khoảng cách và hướng"
source: content/S24-precalculus/07-polar-curves/01-plr-coordinates.md
source_hash: "06e8127c"
translator: agent
reviewed_by: ""
---

Màn hình radar ở một bến cảng cho thấy một con tàu cách 5 km, theo hướng lệch $20^\circ$ về phía bắc so với hướng đông. Màn hình không cho hai tọa độ Descartes của con tàu. Nó cho một khoảng cách và một hướng, vì đó là những gì một chùm tia radar quay đo được. S19 đã tìm tọa độ Descartes của một điểm như vậy trong @prop:uci-point, và S23 đã mô tả một số phức bằng môđun và acgumen của nó. Mục này biến khoảng cách và hướng thành một hệ tọa độ riêng.

## Tọa độ cực

::: definition def:plr-coordinates (Tọa độ cực)
Cố định gốc tọa độ $O$, gọi là cực, và nửa dương của trục $x$, gọi là trục cực. Một điểm $P \neq O$ có **tọa độ cực** $(r, \theta)$ nếu $r = OP$ và $\theta$ là một góc, đo bằng radian, có cạnh cuối là tia $OP$. Cực có tọa độ cực $(0, \theta)$ với mọi $\theta$.
:::

Góc được đo từ trục cực, ngược chiều kim đồng hồ, như trong S19; một góc âm quay theo chiều kim đồng hồ. Trên giấy, ta vẽ một lưới cực thay cho lưới ô vuông: các đường tròn tâm $O$ cho các giá trị của $r$, và các tia xuất phát từ $O$ cho các giá trị của $\theta$. @fig:plr-grid vẽ một lưới như vậy, với ba điểm.

::: figure fig:plr-grid {fig=s24-plr-grid width=0.45}
Một lưới cực: các đường tròn bán kính từ 1 đến 5 tâm tại cực $O$, và các tia ứng với các bội của $\frac{\pi}{6}$. Điểm $A$ có tọa độ cực $\left(4, \frac{2\pi}{3}\right)$, điểm $B = (-3, 4)$ có $r = 5$ và $\theta \approx 2.21$, và $C = (0, -2)$ có $r = 2$ và $\theta = -\frac{\pi}{2}$.
:::

Hai loại tọa độ được liên hệ với nhau bởi sin và côsin.

::: proposition prop:plr-convert (Từ tọa độ cực sang tọa độ Descartes và ngược lại)
Nếu $P$ có tọa độ cực $(r, \theta)$ thì tọa độ Descartes của nó là
$$ x = r\cos\theta, \qquad y = r\sin\theta. $$
Ngược lại, nếu $P = (x, y) \neq O$ thì $r = \sqrt{x^2 + y^2}$, và $\theta$ là một số bất kỳ sao cho $\cos\theta = \frac{x}{r}$ và $\sin\theta = \frac{y}{r}$. Một số như vậy là acgumen chính của số phức $x + iy$.
:::

::: proof
Với $P \neq O$, khẳng định thứ nhất là @prop:uci-point. Với $P = O$ ta có $r = 0$, và cả hai vế đều bằng 0 với mọi $\theta$. Với chiều ngược lại, @prop:uci-point cho $r = \sqrt{x^2 + y^2}$ và hai điều kiện về $\theta$. Theo @def:polar-argument, các số $\theta$ với $\cos\theta = \frac{x}{r}$ và $\sin\theta = \frac{y}{r}$ chính là các acgumen của $z = x + iy$, vì $|z| = r$. Acgumen chính là một trong số đó.
:::

Vậy tọa độ cực của $P$ là môđun và một acgumen của $x + iy$. Để tìm $\theta$, hãy dùng @prop:polar-arg-formula: tìm góc phần tư trước, rồi đến arctang.

::: example ex:plr-convert (Ba phép chuyển đổi)
(a) Điểm $A$ với $r = 4$ và $\theta = \frac{2\pi}{3}$ có
$$ x = 4\cos\frac{2\pi}{3} = 4 \cdot \left(-\frac{1}{2}\right) = -2, \qquad y = 4\sin\frac{2\pi}{3} = 4 \cdot \frac{\sqrt{3}}{2} = 2\sqrt{3}. $$
(b) Điểm $B = (-3, 4)$ có $r = \sqrt{9 + 16} = 5$. Nó nằm trong góc phần tư thứ hai, nên $\theta = \arctan\left(-\frac{4}{3}\right) + \pi \approx -0.927 + 3.142 = 2.214$, khoảng $126.9^\circ$.

(c) Điểm $C = (0, -2)$ nằm trên nửa âm của trục $y$, nên $r = 2$ và $\theta = -\frac{\pi}{2}$. Góc $\frac{3\pi}{2}$ cũng dùng được.
:::

::: pitfall pit:plr-arctan (Arctang cho nhầm nửa mặt phẳng)
Arctang chỉ cho các góc giữa $-\frac{\pi}{2}$ và $\frac{\pi}{2}$, nên $\theta = \arctan\frac{y}{x}$ chỉ đúng với các điểm nằm bên phải trục $y$. Với $B = (-3, 4)$ nó cho $\theta \approx -0.927$, và điểm có $r = 5$ và $\theta = -0.927$ là $(3, -4)$, điểm đối diện với $B$ qua $O$. Hãy luôn vẽ điểm và tìm góc phần tư của nó trước.
:::

## Khoảng cách

Trung điểm của hai điểm không có công thức đơn giản theo $r$ và $\theta$, nhưng khoảng cách giữa chúng thì có.

::: proposition prop:plr-distance (Khoảng cách trong tọa độ cực)
Các điểm $P_1$ và $P_2$ có tọa độ cực $(r_1, \theta_1)$ và $(r_2, \theta_2)$ cách nhau một khoảng $d$ với
$$ d^2 = r_1^2 + r_2^2 - 2r_1r_2\cos(\theta_1 - \theta_2). $$
:::

::: proof
Theo @prop:plr-convert và công thức khoảng cách,
$$ d^2 = (r_1\cos\theta_1 - r_2\cos\theta_2)^2 + (r_1\sin\theta_1 - r_2\sin\theta_2)^2. $$
Khai triển. Các bình phương cho $r_1^2(\cos^2\theta_1 + \sin^2\theta_1) = r_1^2$, và $r_2^2$ theo cách tương tự. Các số hạng còn lại cho $-2r_1r_2(\cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2)$, và biểu thức trong ngoặc bằng $\cos(\theta_1 - \theta_2)$ theo công thức cộng.
:::

Khi $O$, $P_1$ và $P_2$ tạo thành một tam giác, đây chính là [[law-of-cosines|định lý côsin]] cho tam giác đó.

::: example ex:plr-radar (Hai con tàu trên màn hình radar)
Một radar cho thấy một con tàu ở $r = 5$ km, $\theta = \frac{\pi}{9}$ (tức là $20^\circ$), và một con tàu khác ở $r = 3$ km, $\theta = \frac{4\pi}{9}$. Góc giữa hai hướng là $\frac{3\pi}{9} = \frac{\pi}{3}$, nên
$$ d^2 = 25 + 9 - 2 \cdot 5 \cdot 3 \cdot \cos\frac{\pi}{3} = 34 - 15 = 19, $$
và hai con tàu cách nhau $\sqrt{19} \approx 4.36$ km.
:::

::: check chk:plr-coordinates
1. Tìm tọa độ Descartes của các điểm có tọa độ cực $\left(2, \frac{\pi}{6}\right)$, $(3, \pi)$ và $\left(\sqrt{2}, -\frac{3\pi}{4}\right)$.
2. Tìm tọa độ cực, với $-\pi < \theta \le \pi$, của các điểm $(1, -1)$, $(-\sqrt{3}, 1)$ và $(0, 5)$.
3. Tìm khoảng cách giữa các điểm có tọa độ cực $\left(2, \frac{\pi}{6}\right)$ và $\left(2, \frac{5\pi}{6}\right)$.
:::
