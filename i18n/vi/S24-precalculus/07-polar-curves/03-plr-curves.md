---
title: "Đường tròn, đường xoắn ốc và hình trái tim"
source: content/S24-precalculus/07-polar-curves/03-plr-curves.md
source_hash: "44efbba4"
translator: agent
reviewed_by: ""
---

Một đồ thị $y = f(x)$ cho một độ cao ứng với mỗi $x$. Một phương trình cực $r = f(\theta)$ cho một khoảng cách ứng với mỗi hướng, và nó vẽ nên những đường cong khó mô tả bằng $x$ và $y$.

## Đường cong trong tọa độ cực

::: definition def:plr-curve (Đường cong trong tọa độ cực)
Cho $f$ là một hàm số xác định trên một tập $D$ các số thực. **Đường cong trong tọa độ cực** $r = f(\theta)$ là tập các điểm có tên $\big(f(\theta), \theta\big)$ với $\theta$ thuộc $D$.
:::

Vậy một điểm nằm trên đường cong khi một trong các tên của nó thỏa mãn phương trình, như trong @sec:plr-negative-radius. Theo @prop:plr-convert, điểm có tên $\big(f(\theta), \theta\big)$ là
$$ x = f(\theta)\cos\theta, \qquad y = f(\theta)\sin\theta. $$
Vậy một đường cong trong tọa độ cực cũng là một đường cong tham số theo nghĩa của @def:pmc-curve, với góc $\theta$ làm tham số, và nó có một chiều: chiều mà $\theta$ tăng.

Để vẽ một đường cong trong tọa độ cực, hãy lập một bảng $\theta$ và $r$, rồi biểu diễn mỗi điểm dọc theo tia của nó. Các hàng có $r$ âm được đặt trên tia đối.

::: example ex:plr-limacon (Một đường cong có vòng trong)
Vẽ $r = 1 + 2\cos\theta$ với $0 \le \theta \le 2\pi$. Bảng giá trị là
$$ \begin{array}{c|cccccccccc} \theta & 0 & \frac{\pi}{3} & \frac{\pi}{2} & \frac{2\pi}{3} & \frac{5\pi}{6} & \pi & \frac{7\pi}{6} & \frac{4\pi}{3} & \frac{3\pi}{2} & \frac{5\pi}{3} \\ \hline r & 3 & 2 & 1 & 0 & -0.73 & -1 & -0.73 & 0 & 1 & 2 \end{array} $$
Với $\frac{2\pi}{3} < \theta < \frac{4\pi}{3}$, bán kính âm, nên các điểm này nằm trên các tia đối, hướng về bên phải. Tại $\theta = \pi$, tên $(-1, \pi)$ cho điểm Descartes $(1, 0)$. Vậy trong khi $\theta$ chạy qua nửa bên trái của các hướng, điểm vẽ nên một vòng nhỏ ở bên phải, nằm trong vòng lớn. @fig:plr-limacon vẽ đường cong này, gọi là đường ốc sên (limaçon), từ tiếng Pháp chỉ con ốc sên.
:::

::: figure fig:plr-limacon {fig=s24-plr-limacon width=0.45}
Đường ốc sên $r = 1 + 2\cos\theta$. Vòng ngoài sinh ra từ $r \ge 0$. Vòng trong (đậm hơn) sinh ra từ $\frac{2\pi}{3} < \theta < \frac{4\pi}{3}$, nơi $r < 0$: điểm $(-1, \pi)$ của bảng nằm tại $(1, 0)$, bên phải cực.
:::

::: pitfall pit:plr-skip-negative (Đừng bỏ các hàng mang giá trị âm)
Một lỗi hay gặp là biểu diễn hàng $(-1, \pi)$ ở khoảng cách 1 trên tia ứng với $\pi$, hoặc bỏ qua nó. Dù theo cách nào, vòng trong của @fig:plr-limacon cũng bị mất hoặc bị vẽ sai phía. Một $r$ âm luôn đưa điểm đi qua cực sang tia đối.
:::

## Đường tròn và đường thẳng

Các đường cong trong tọa độ cực đơn giản nhất là những đường có một hằng số. Đường cong $r = a$ là đường tròn bán kính $|a|$ tâm $O$, và đường cong $\theta = \alpha$ là đường thẳng đi qua $O$ tạo góc $\alpha$, như trong @sec:plr-negative-radius. Theo @prop:plr-circle-pole, $r = 2a\cos\theta$ và $r = 2b\sin\theta$ là các đường tròn đi qua cực. Một đường thẳng không đi qua cực cũng có một phương trình.

::: proposition prop:plr-line (Đường thẳng dưới dạng cực)
Cho $\ell$ là một đường thẳng không đi qua $O$, và cho $N$ là chân đường vuông góc hạ từ $O$ xuống $\ell$, với tọa độ cực $(d, \alpha)$, $d > 0$. Khi đó $\ell$ là đường cong
$$ r\cos(\theta - \alpha) = d. $$
:::

::: proof
Đặt $\mathbf{u} = (\cos\alpha, \sin\alpha)$, sao cho $N = d\,\mathbf{u}$. Một điểm $P$ nằm trên $\ell$ đúng khi $P = N$ hoặc vectơ $\overrightarrow{NP}$ vuông góc với $\overrightarrow{ON}$. Theo @cor:dot-perpendicular, điều này có nghĩa là $(P - N) \cdot \mathbf{u} = 0$, tức là $P \cdot \mathbf{u} = N \cdot \mathbf{u} = d$. Với $P = (x, y)$, điều này trở thành $x\cos\alpha + y\sin\alpha = d$. Với một tên bất kỳ $(r, \theta)$ của $P$,
$$ x\cos\alpha + y\sin\alpha = r(\cos\theta\cos\alpha + \sin\theta\sin\alpha) = r\cos(\theta - \alpha), $$
theo công thức cộng. Vậy $P$ nằm trên $\ell$ đúng khi các tên của nó thỏa mãn $r\cos(\theta - \alpha) = d$.
:::

Với $\alpha = 0$, đường thẳng là $x = d$, và phương trình của nó là $r\cos\theta = d$, hay $r = \frac{d}{\cos\theta}$. Khi $\theta$ tiến gần $\frac{\pi}{2}$, điểm chạy ra xa dọc theo đường thẳng, và $r$ lớn lên không bị chặn. @fig:plr-circles-lines vẽ các đường tròn và một đường thẳng.

::: figure fig:plr-circles-lines {fig=s24-plr-circles-lines width=0.8}
(a) Đường tròn $r = 2$ tâm tại cực và các đường tròn $r = 2\cos\theta$ và $r = 2\sin\theta$ đi qua cực. (b) Đường thẳng $r\cos\left(\theta - \frac{\pi}{3}\right) = 2$. Chân $N$ của đường vuông góc hạ từ $O$ có tọa độ cực $\left(2, \frac{\pi}{3}\right)$, và mọi điểm $P$ của đường thẳng có $r\cos\left(\theta - \frac{\pi}{3}\right) = ON = 2$.
:::

## Quay một đường cong

Thay $\theta$ bởi $\theta - \beta$ trong một phương trình sẽ quay đường cong của nó.

::: proposition prop:plr-turn (Quay một đường cong trong tọa độ cực)
Đường cong $r = f(\theta - \beta)$ là đường cong $r = f(\theta)$ quay quanh cực một góc $\beta$.
:::

::: proof
Phép quay quanh $O$ một góc $\beta$ giữ nguyên khoảng cách đến $O$ và cộng thêm $\beta$ vào các hướng, nên nó biến điểm có tên $(s, \varphi)$ thành điểm có tên $(s, \varphi + \beta)$. Điều này cũng đúng với $s < 0$, theo @def:plr-negative. Đường cong $r = f(\theta)$ gồm các điểm có tên $\big(f(\varphi), \varphi\big)$. Ảnh của chúng là các điểm có tên $\big(f(\varphi), \varphi + \beta\big)$. Viết $\theta = \varphi + \beta$: đây là các điểm có tên $\big(f(\theta - \beta), \theta\big)$, tạo thành đường cong $r = f(\theta - \beta)$.
:::

Chẳng hạn, $\sin\theta = \cos\left(\theta - \frac{\pi}{2}\right)$, nên đường tròn $r = 2\sin\theta$ là đường tròn $r = 2\cos\theta$ quay một phần tư vòng, như trong @fig:plr-circles-lines.

## Đường xoắn ốc Archimedes

::: definition def:plr-spiral (Đường xoắn ốc Archimedes)
Cho $a > 0$. **Đường xoắn ốc Archimedes** là đường cong trong tọa độ cực $r = a\theta$ với $\theta \ge 0$.
:::

Khi $\theta$ tăng, điểm quay quanh cực với tốc độ đều và rời xa cực với tốc độ đều. Archimedes định nghĩa đường cong này bằng chính chuyển động đó. Các vòng của nó cách đều nhau, như @fig:plr-spiral cho thấy.

::: proposition prop:plr-spiral-gaps (Các khoảng cách bằng nhau)
Trên mỗi tia xuất phát từ cực, các điểm của đường xoắn ốc Archimedes $r = a\theta$ nối tiếp nhau cách nhau một khoảng $2\pi a$.
:::

::: proof
Lấy tia ứng với góc $\alpha$ với $0 \le \alpha < 2\pi$, và một điểm $P \neq O$ trên tia đó. Các tên của $P$ có bán kính dương là $(OP, \alpha + 2\pi k)$. Một điểm có tên $(a\theta, \theta)$ với $\theta > 0$ có bán kính dương $a\theta$, nên nó nằm trên tia chỉ khi $\theta = \alpha + 2\pi k$ với một số nguyên $k \ge 0$ nào đó. Do đó các điểm của đường xoắn ốc trên tia nằm ở các khoảng cách
$$ a\alpha, \quad a\alpha + 2\pi a, \quad a\alpha + 4\pi a, \quad \dots $$
tính từ $O$, và hai điểm kề nhau cách nhau $2\pi a$.
:::

::: figure fig:plr-spiral {fig=s24-plr-spiral width=0.45}
Đường xoắn ốc Archimedes $r = \frac{\theta}{2\pi}$ với $0 \le \theta \le 6\pi$. Trên tia ứng với $\frac{\pi}{4}$, các điểm của nó nằm ở các khoảng cách $\frac{1}{8}$, $1\frac{1}{8}$ và $2\frac{1}{8}$, cách nhau 1.
:::

::: example ex:plr-record (Rãnh của đĩa than)
Bây giờ ta có thể trả lời câu hỏi ở đầu chương. Nhìn từ trên xuống với cực đặt tại tâm, rãnh đĩa là một phần của một đường xoắn ốc Archimedes, sai khác một phép đối xứng gương. Đĩa quay $33\frac{1}{3}$ vòng mỗi phút, nên trong 20 phút nó quay khoảng $666.7$ vòng. Trong thời gian đó rãnh đi vào trong từ 146 mm đến 60 mm, nên theo @prop:plr-spiral-gaps, khoảng cách giữa các vòng của nó là
$$ 2\pi a = \frac{146 - 60}{666.7} \approx 0.129 \text{ mm}. $$
Vậy $a \approx 0.0205$ mm mỗi radian. Mỗi vòng gần như một đường tròn, và bán kính của các vòng chạy đều từ 60 đến 146 mm, với giá trị trung bình 103 mm. Vậy rãnh dài khoảng $666.7 \cdot 2\pi \cdot 103 \approx 431\,000$ mm, khoảng 431 mét. N1 tính chính xác những độ dài như vậy.
:::

## Đường hình tim

::: definition def:plr-cardioid (Đường hình tim)
Cho $a > 0$. **Đường hình tim** là đường cong trong tọa độ cực $r = a(1 + \cos\theta)$.
:::

Bán kính không bao giờ âm: nó giảm từ $2a$ tại $\theta = 0$ xuống $a$ tại $\theta = \frac{\pi}{2}$ và xuống 0 tại $\theta = \pi$, rồi lại tăng. Vì $\cos(-\theta) = \cos\theta$ nên điểm có tên $(r, -\theta)$, ảnh đối xứng của $(r, \theta)$ qua trục $x$, nằm trên đường cong mỗi khi $(r, \theta)$ nằm trên đó. Vậy đường cong đối xứng qua trục $x$. Nó có một mũi nhọn tại cực và có hình một trái tim, tiếng Hy Lạp là *kardia*, như @fig:plr-cardioid cho thấy.

Bạn đã gặp đường cong này trong @exr:pmc-cardioid. Một bánh xe bán kính 1 lăn quanh một bánh xe cố định bán kính 1, và một điểm $P$ trên vành của nó bắt đầu tại $Q = (1, 0)$. Ở đó bạn đã chứng minh rằng sau khi quay một góc $t$, điểm $P$ cách $Q$ một khoảng $2(1 - \cos t)$, theo hướng $t$. Vậy, khi dời cực đến $Q$, quỹ đạo của $P$ là đường cong trong tọa độ cực $r = 2(1 - \cos\theta)$. Vì $1 - \cos\theta = 1 + \cos(\theta - \pi)$, @prop:plr-turn cho thấy đây là đường hình tim $r = 2(1 + \cos\theta)$ quay nửa vòng.

::: figure fig:plr-cardioid {fig=s24-plr-cardioid width=0.85}
(a) Đường hình tim $r = 1 + \cos\theta$ với các điểm của bảng ứng với $\theta = 0, \frac{\pi}{4}, \frac{\pi}{2}, \dots$. (b) Bánh xe bán kính 1 lăn quanh bánh xe cố định vẽ nên đường hình tim $r = 2(1 - \cos\theta)$ quanh cực $Q = (1, 0)$. Điểm $P$ cách $Q$ một khoảng $2(1 - \cos t)$, theo hướng $t$.
:::

::: check chk:plr-curves
1. Viết $r = 4\cos\theta$ dưới dạng tọa độ Descartes, và tìm tâm và bán kính của đường tròn.
2. Với đường xoắn ốc $r = 3\theta$, $\theta \ge 0$, tìm khoảng cách giữa các vòng và điểm đầu tiên mà nó cắt nửa dương của trục $y$.
3. Tìm tọa độ Descartes của các điểm của $r = 2(1 + \cos\theta)$ tại $\theta = \frac{\pi}{3}$ và $\theta = \frac{2\pi}{3}$.
4. Điểm nào của đường thẳng $r\cos\left(\theta - \frac{\pi}{4}\right) = 2$ gần cực nhất? Viết phương trình đường thẳng dưới dạng tọa độ Descartes.
:::
