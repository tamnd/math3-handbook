---
title: "Đường tròn đơn vị"
source: content/S19-trigonometry/05-any-angle/02-uci-unit-circle.md
source_hash: "4d404601"
translator: agent
reviewed_by: ""
---

Ở Chương 1, sin của một góc nhọn đến từ một tam giác vuông, và tỉ số không phụ thuộc vào kích thước của tam giác. Vậy ta có thể lấy tam giác có cạnh huyền bằng 1. Khi đó sin là cạnh đối và côsin là cạnh kề. Nếu cạnh huyền là một bán kính của một đường tròn tâm $O$, hai cạnh này là tọa độ của đầu mút bán kính. Ý tưởng này dùng được cho mọi góc.

## Định nghĩa

::: definition def:uci-unit-circle (Đường tròn đơn vị)
**Đường tròn đơn vị** là đường tròn có tâm $O(0, 0)$ và bán kính 1. Theo công thức khoảng cách @eq:pyt-distance, đó là tập hợp các điểm $(x, y)$ với $x^2 + y^2 = 1$.
:::

Cạnh cuối của một góc $\theta$ ở vị trí chuẩn là một tia gốc $O$. Nó cắt đường tròn đơn vị tại đúng một điểm, ta gọi điểm đó là $P(\theta)$.

::: definition def:uci-sin-cos (Sin, côsin và tang của một góc bất kỳ)
Cho $P(\theta) = (x, y)$ là điểm mà cạnh cuối của góc $\theta$ cắt đường tròn đơn vị. Khi đó
$$ \cos\theta = x, \qquad \sin\theta = y, \qquad \tan\theta = \frac{y}{x} \quad \text{khi } x \ne 0. $$
Vậy $P(\theta) = (\cos\theta, \sin\theta)$. Khi $x = 0$, tang của $\theta$ không xác định.
:::

**Côsin** của $\theta$ là tọa độ thứ nhất của $P(\theta)$, và **sin** là tọa độ thứ hai. **Tang** là thương của chúng, $\tan\theta = \frac{\sin\theta}{\cos\theta}$. @fig:uci-unit-circle vẽ điểm ứng với $\theta = 140^\circ$. Tọa độ thứ nhất của nó âm, nên $\cos 140^\circ < 0$, và tọa độ thứ hai dương, nên $\sin 140^\circ > 0$.

::: figure fig:uci-unit-circle {fig=s19-uci-unit-circle width=0.55}
Điểm $P(\theta)$ trên đường tròn đơn vị với $\theta = 140^\circ$. Tọa độ của nó là $\cos\theta$ và $\sin\theta$.
:::

## Định nghĩa cũ và định nghĩa mới

Một định nghĩa mới phải trùng với định nghĩa cũ ở những chỗ cả hai cùng áp dụng được. Với một góc nhọn, điều đó đúng.

::: proposition prop:uci-agree (Trùng với tam giác vuông)
Cho $0^\circ < \theta < 90^\circ$. Khi đó $\sin\theta$, $\cos\theta$ và $\tan\theta$ của @def:uci-sin-cos là các tỉ số của @def:rtt-trig cho góc nhọn $\theta$.
:::

::: proof
Điểm $P(\theta) = (x, y)$ nằm trong góc phần tư thứ nhất, nên $x > 0$ và $y > 0$. Đặt $Q = (x, 0)$. Tam giác $OQP$ vuông tại $Q$, có cạnh huyền $OP = 1$ và góc $\theta$ tại $O$. Cạnh đối của $\theta$ là $QP = y$, và cạnh kề của $\theta$ là $OQ = x$. Theo Chương 1, sin của $\theta$ là $\frac{y}{1} = y$, côsin là $\frac{x}{1} = x$, và tang là $\frac{y}{x}$. Đây chính là các giá trị của @def:uci-sin-cos.
:::

Với các góc nằm giữa $0^\circ$ và $180^\circ$, định nghĩa này cũng trùng với định nghĩa của Chương 4, vốn dùng tọa độ của một điểm trên cạnh cuối theo cùng cách. Vậy từ nay chỉ có một sin, một côsin và một tang, được định nghĩa cho mọi góc. Máy tính tính được các giá trị này cho mọi góc: hãy thử $\sin 140^\circ \approx 0.643$ và $\cos 140^\circ \approx -0.766$.

## Giá trị trên các trục và giữa các trục

Bốn góc nằm trên trục cho các điểm nằm trên các trục, và ta có thể đọc giá trị của chúng từ hình vẽ:

| $\theta$ | $0^\circ$ | $90^\circ$ | $180^\circ$ | $270^\circ$ |
|---|---|---|---|---|
| $P(\theta)$ | $(1, 0)$ | $(0, 1)$ | $(-1, 0)$ | $(0, -1)$ |
| $\cos\theta$ | 1 | 0 | $-1$ | 0 |
| $\sin\theta$ | 0 | 1 | 0 | $-1$ |
| $\tan\theta$ | 0 | không xác định | 0 | không xác định |

::: proposition prop:uci-bounds (Giới hạn và chu kỳ)
Với mọi góc $\theta$:

(a) $-1 \le \sin\theta \le 1$ và $-1 \le \cos\theta \le 1$;

(b) $\sin(\theta + k \cdot 360^\circ) = \sin\theta$ và $\cos(\theta + k \cdot 360^\circ) = \cos\theta$ với mọi số nguyên $k$, và điều tương tự đúng với tang ở những chỗ tang xác định.
:::

::: proof
(a) Điểm $(\cos\theta, \sin\theta)$ nằm trên đường tròn đơn vị, nên $\cos^2\theta + \sin^2\theta = 1$. Một bình phương không bao giờ âm, nên $\sin^2\theta \le 1$, và $-1 \le \sin\theta \le 1$. Lập luận tương tự áp dụng cho côsin.

(b) Theo @prop:uci-coterminal, các góc $\theta$ và $\theta + k \cdot 360^\circ$ là hai góc cùng cạnh cuối. Chúng có cùng cạnh cuối, nên cho cùng một điểm $P$ và cùng tọa độ.
:::

Đẳng thức $\cos^2\theta + \sin^2\theta = 1$ trong chứng minh trên đúng với mọi góc. Chương 8 bắt đầu từ đẳng thức này.

## Dấu trong bốn góc phần tư

Dấu của $\cos\theta$ là dấu của tọa độ thứ nhất của $P(\theta)$, và dấu của $\sin\theta$ là dấu của tọa độ thứ hai. Tang dương khi hai tọa độ cùng dấu. @fig:uci-signs tổng hợp các dấu.

::: figure fig:uci-signs {fig=s19-uci-signs width=0.5}
Dấu của sin, côsin và tang trong bốn góc phần tư. Trong góc phần tư thứ nhất, cả ba đều dương. Trong mỗi góc phần tư còn lại, có đúng một giá trị dương.
:::

::: example ex:uci-signs (Đọc dấu)
(a) $250^\circ$ nằm trong góc phần tư thứ ba, nên $\sin 250^\circ < 0$, $\cos 250^\circ < 0$ và $\tan 250^\circ > 0$.

(b) Nếu $\sin\theta > 0$ và $\tan\theta < 0$ thì $\theta$ nằm trong góc phần tư thứ hai: sin dương trong hai góc phần tư đầu tiên, và trong hai góc phần tư đó, tang chỉ âm ở góc phần tư thứ hai.
:::

::: example ex:uci-wheel (Độ cao của ghế)
Đặt tâm $C$ của vòng quay ở @fig:uci-opening tại gốc tọa độ, với ghế $A$ trên tia dương của trục $x$. Vòng quay có bán kính 10, nên ghế chuyển động trên đường tròn bán kính 10. Sau khi quay một góc $\theta$, ghế nằm trên cạnh cuối của $\theta$, cách $C$ một khoảng 10. Ở Mục 4, ta chứng minh rằng ghế ở điểm $(10\cos\theta, 10\sin\theta)$. Vậy độ cao của ghế so với mặt đất là $12 + 10\sin\theta$. Với $\theta = 210^\circ$, máy tính cho $\sin 210^\circ = -0.5$ và độ cao $12 - 5 = 7$ m.
:::

::: pitfall pit:uci-tan-ninety (Tang của 90 độ)
$P(90^\circ) = (0, 1)$, và thương $\frac{1}{0}$ không có giá trị. Vậy $\tan 90^\circ$ không tồn tại, $\tan 270^\circ$ cũng không, và tang của mọi góc cùng cạnh cuối với chúng cũng vậy. Máy tính báo lỗi khi tính $\tan 90$. Điều đó không có nghĩa là tang “bằng vô cùng”: tang không có giá trị tại đó.
:::

::: check chk:uci-unit-circle
1. Tìm $\sin\theta$, $\cos\theta$ và $\tan\theta$ với $\theta = 180^\circ$, $-90^\circ$ và $450^\circ$.
2. Góc phần tư nào: $\cos\theta < 0$ và $\tan\theta > 0$?
3. Điểm $\left(-\frac{5}{13}, -\frac{12}{13}\right)$ là $P(\theta)$. Hãy kiểm tra rằng nó nằm trên đường tròn đơn vị, và tìm $\sin\theta$, $\cos\theta$ và $\tan\theta$.
:::
