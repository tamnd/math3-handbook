---
title: "Điểm, hệ số góc và phép quay một phần tư vòng"
source: content/S19-trigonometry/05-any-angle/04-uci-coordinates.md
source_hash: "b08998dd"
translator: agent
reviewed_by: ""
---

Đường tròn đơn vị có bán kính 1, nhưng ghế của vòng quay chuyển động trên một đường tròn bán kính 10. Một con tàu nhìn từ ngọn hải đăng ở một khoảng cách nào đó và theo một hướng nào đó. Trong mục này, ta mô tả mọi điểm của mặt phẳng bằng khoảng cách từ nó tới $O$ và một góc, và ta dùng cùng ý tưởng đó cho hệ số góc của một đường thẳng.

## Một điểm từ khoảng cách và góc

::: proposition prop:uci-point (Tọa độ từ khoảng cách và góc)
Cho $Q$ là một điểm cách $O$ một khoảng $r > 0$, nằm trên cạnh cuối của góc $\theta$. Khi đó
$$ Q = (r\cos\theta, r\sin\theta). $$
Ngược lại, nếu $Q = (x, y) \ne O$ và $\theta$ là một góc có cạnh cuối là tia $OQ$, thì $r = \sqrt{x^2 + y^2}$ và
$$ \cos\theta = \frac{x}{r}, \qquad \sin\theta = \frac{y}{r}, \qquad \tan\theta = \frac{y}{x} \quad \text{khi } x \ne 0. $$
:::

::: proof
Đặt $Q = (x, y)$, và đặt $P = \left(\frac{x}{r}, \frac{y}{r}\right)$. Điểm $P$ nằm trên tia $OQ$, vì tọa độ của nó là tọa độ của $Q$ nhân với số dương $\frac1r$. Theo công thức khoảng cách @eq:pyt-distance, khoảng cách từ nó tới $O$ là $\frac1r\sqrt{x^2 + y^2} = \frac{r}{r} = 1$. Vậy $P$ là điểm mà tia $OQ$ cắt đường tròn đơn vị, tức là $P = P(\theta)$. Từ đó $\cos\theta = \frac{x}{r}$ và $\sin\theta = \frac{y}{r}$, nên $x = r\cos\theta$ và $y = r\sin\theta$. Với tang, $\frac{y/r}{x/r} = \frac{y}{x}$.
:::

Trong chứng minh, các tam giác mà $P$ và $Q$ tạo với trục $x$ đồng dạng với tỉ số $r$. Đây là sự đồng dạng của Chương 1 ở một chỗ mới. @fig:uci-point minh họa điều này với $Q = (-3, 4)$.

::: figure fig:uci-point {fig=s19-uci-point width=0.55}
Điểm $Q(-3, 4)$ cách $O$ một khoảng $r = 5$. Tia $OQ$ cắt đường tròn đơn vị tại $P\left(-\frac35, \frac45\right)$, nên $\cos\theta = -\frac35$ và $\sin\theta = \frac45$.
:::

::: example ex:uci-point (Hai hướng)
(a) Một chiếc thuyền cách bến cảng $O$ 8 km, theo hướng $135^\circ$ tính từ hướng đông, đo ngược chiều kim đồng hồ. Lấy hướng đông làm tia dương của trục $x$, thuyền ở điểm $(8\cos 135^\circ, 8\sin 135^\circ) = \left(-4\sqrt2, 4\sqrt2\right) \approx (-5.66, 5.66)$, tức là khoảng 5,66 km về phía tây và 5,66 km về phía bắc của bến cảng.

(b) Với $Q = (-3, 4)$, ta được $r = 5$, $\cos\theta = -\frac35$, $\sin\theta = \frac45$ và $\tan\theta = -\frac43$. Góc nằm trong góc phần tư thứ hai. Góc nhọn có $\tan\theta' = \frac43$ xấp xỉ $53.13^\circ$, nên $\theta \approx 180^\circ - 53.13^\circ = 126.87^\circ$.
:::

Bây giờ ta có thể trả lời câu hỏi của chương. Ghế ở @fig:uci-opening cách tâm một khoảng 10, nằm trên cạnh cuối của $\theta$. Vậy ghế cao hơn tâm $10\sin\theta$, và cao hơn mặt đất $12 + 10\sin\theta$, với mọi góc $\theta$. Sau khi quay $150^\circ$, độ cao là $12 + 10 \cdot \frac12 = 17$ m, và sau khi quay $270^\circ$, độ cao là $12 - 10 = 2$ m, điểm thấp nhất.

## Hệ số góc của một đường thẳng

Một đường thẳng không nằm ngang thì cắt trục $x$. Tại đó, nó tạo một góc với chiều dương của trục $x$.

::: definition def:uci-inclination (Góc nghiêng)
**Góc nghiêng** của một đường thẳng là góc $\alpha$ với $0^\circ \le \alpha < 180^\circ$ mà chiều dương của trục $x$ phải quay ngược chiều kim đồng hồ một góc bằng nó để song song với đường thẳng. Một đường thẳng nằm ngang có góc nghiêng $0^\circ$.
:::

::: proposition prop:uci-slope (Hệ số góc và góc nghiêng)
Một đường thẳng không thẳng đứng, có góc nghiêng $\alpha$, có hệ số góc $m = \tan\alpha$. Một đường thẳng thẳng đứng có $\alpha = 90^\circ$ và không có hệ số góc.
:::

::: proof
Đường thẳng song song đi qua $O$ có cùng hệ số góc và cùng góc nghiêng. Cạnh cuối của nó ứng với góc $\alpha$ chứa điểm $P(\alpha) = (\cos\alpha, \sin\alpha)$, và đường thẳng đó cũng chứa $O(0, 0)$. Hệ số góc qua hai điểm này là $\frac{\sin\alpha - 0}{\cos\alpha - 0} = \tan\alpha$, với điều kiện $\cos\alpha \ne 0$. Với $0^\circ \le \alpha < 180^\circ$, côsin chỉ bằng 0 tại $\alpha = 90^\circ$, và khi đó đường thẳng là trục $y$, một đường thẳng đứng.
:::

@fig:uci-incline vẽ hai đường thẳng. Đường thẳng $y = \frac{x}{2} + 1$ có hệ số góc $\frac12$, nên $\tan\alpha = \frac12$ và $\alpha \approx 26.57^\circ$. Đường thẳng $y = -x + 3$ có hệ số góc $-1$. Góc trong $[0^\circ, 180^\circ)$ có tang bằng $-1$ là $135^\circ$. Một đường thẳng đi xuống có góc nghiêng tù.

::: figure fig:uci-incline {fig=s19-uci-incline width=0.75}
Góc nghiêng của $y = \frac{x}{2} + 1$ là $\alpha \approx 26.57^\circ$, và góc nghiêng của $y = -x + 3$ là $135^\circ$.
:::

::: example ex:uci-road (Biển báo đường dốc)
Một biển báo cho biết con đường lên dốc $8\%$: nó cao thêm 8 m với mỗi 100 m theo phương ngang. Hệ số góc của nó là $0.08$, nên góc nghiêng của nó là góc nhọn có $\tan\alpha = 0.08$, khoảng $4.57^\circ$. Một con đường nghiêng $45^\circ$ sẽ có độ dốc $100\%$.
:::

## Phép quay một phần tư vòng

::: proposition prop:uci-quarter (Quay thêm một phần tư vòng)
Với mọi góc $\theta$, $\cos(\theta + 90^\circ) = -\sin\theta$ và $\sin(\theta + 90^\circ) = \cos\theta$.
:::

::: proof
Phép quay một phần tư vòng quanh $O$, ngược chiều kim đồng hồ, biến cạnh cuối của $\theta$ thành cạnh cuối của $\theta + 90^\circ$. Vậy nó biến $P(\theta) = (\cos\theta, \sin\theta)$ thành $P(\theta + 90^\circ)$. Theo @prop:mov-quarter-turn, nó biến $(x, y)$ thành $(-y, x)$, nên $P(\theta + 90^\circ) = (-\sin\theta, \cos\theta)$.
:::

Mệnh đề này cho một chứng minh thứ hai của một sự kiện ở S14, Chương 5: hai đường thẳng vuông góc có tích hai hệ số góc bằng $-1$. Nếu một đường thẳng có góc nghiêng $\alpha$ với $0^\circ < \alpha < 90^\circ$, thì đường thẳng vuông góc với nó có góc $\alpha + 90^\circ$. Hệ số góc của nó là $\frac{\sin(\alpha + 90^\circ)}{\cos(\alpha + 90^\circ)} = \frac{\cos\alpha}{-\sin\alpha} = -\frac{1}{\tan\alpha}$.

::: pitfall pit:uci-arctan-quadrant (Máy tính chỉ cho một góc)
Với $Q = (-3, -4)$, ta có $\tan\theta = \frac{-4}{-3} = \frac43$, và nút tang ngược của máy tính cho khoảng $53.13^\circ$. Nhưng $Q$ nằm trong góc phần tư thứ ba, nên $\theta \approx 180^\circ + 53.13^\circ = 233.13^\circ$. Giá trị của tang không phân biệt được hai góc phần tư này, vì $\tan(180^\circ + \theta) = \tan\theta$. Hãy xem dấu của $x$ và $y$ trước.
:::

::: check chk:uci-coordinates
1. Một điểm cách $O$ một khoảng 6, nằm trên cạnh cuối của $240^\circ$. Tìm tọa độ của nó.
2. Với $Q = (5, -12)$, tìm $r$, $\sin\theta$, $\cos\theta$ và $\tan\theta$.
3. Tìm góc nghiêng của đường thẳng $y = -\sqrt3\,x + 2$.
:::
