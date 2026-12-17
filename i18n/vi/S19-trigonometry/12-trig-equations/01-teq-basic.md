---
title: "Các phương trình cơ bản"
source: content/S19-trigonometry/12-trig-equations/01-teq-basic.md
source_hash: "04a7f8f7"
translator: agent
reviewed_by: ""
---

Một **phương trình lượng giác** là một phương trình trong đó ẩn nằm bên trong sin, côsin hoặc tang, như $\sin x = 0.3$ hay $\cos 2x = \sin x$. Trong mục này ta giải ba phương trình cơ bản
$$ \sin x = a , \qquad \cos x = a , \qquad \tan x = a . $$
Trong chương này, $x$ tính bằng radian, và $k$ luôn chỉ một số nguyên: $k = 0, \pm1, \pm2, \ldots$

## Sin

Trên đường tròn đơn vị, các góc có sin bằng $a$ là các góc có điểm nằm trên đường thẳng $y = a$. Với $-1 < a < 1$, đường thẳng này cắt đường tròn tại hai điểm, đối xứng với nhau qua trục $y$. Một trong hai điểm là điểm của $\alpha = \arcsin a$, và điểm kia là điểm của $\pi - \alpha$. @fig:teq-circle (a) cho thấy hai điểm này.

::: figure fig:teq-circle {fig=s19-teq-circle width=0.9}
(a) Đường thẳng $y = a$ cắt đường tròn đơn vị tại các điểm của $\alpha$ và $\pi - \alpha$. (b) Đường thẳng $x = a$ cắt nó tại các điểm của $\beta$ và $-\beta$.
:::

::: theorem thm:teq-sine (Mọi nghiệm của $\sin x = a$)
Cho $-1 \le a \le 1$, và đặt $\alpha = \arcsin a$. Khi đó $\sin x = a$ khi và chỉ khi
$$ x = \alpha + 2k\pi \qquad \text{hoặc} \qquad x = \pi - \alpha + 2k\pi $$ {#eq:teq-sine}
với một số nguyên $k$. Nếu $a > 1$ hoặc $a < -1$, phương trình vô nghiệm.
:::

::: proof
Các số trong @eq:teq-sine là nghiệm, vì $\sin(\pi - \alpha) = \sin\alpha = a$ và sin có chu kỳ $2\pi$.

Bây giờ cho $x$ là một nghiệm bất kỳ. Có một số nguyên $k$ sao cho $y = x - 2k\pi$ nằm trong khoảng $\left[-\frac{\pi}{2}, \frac{3\pi}{2}\right)$, và $\sin y = a$. Nếu $y \le \frac{\pi}{2}$ thì $y = \alpha$ theo định nghĩa của hàm arcsin. Nếu $y > \frac{\pi}{2}$ thì $\pi - y$ nằm trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ và $\sin(\pi - y) = \sin y = a$. Vậy $\pi - y = \alpha$, và $y = \pi - \alpha$. Trong cả hai trường hợp, $x = y + 2k\pi$ có dạng như trong @eq:teq-sine.
:::

Hai họ nghiệm này là **nghiệm tổng quát** của phương trình: một công thức, với một số nguyên $k$, cho mọi nghiệm và không cho gì khác.

::: example ex:teq-half (Phương trình $\sin x = \frac12$)
Ở đây $\alpha = \arcsin\frac12 = \frac{\pi}{6}$. Vậy nghiệm tổng quát là
$$ x = \frac{\pi}{6} + 2k\pi \qquad \text{hoặc} \qquad x = \frac{5\pi}{6} + 2k\pi . $$
Với $k = 0$ ta được hai nghiệm $\frac{\pi}{6}$ và $\frac{5\pi}{6}$ trong $[0, 2\pi)$. Với $k = -1$ ta được $-\frac{11\pi}{6}$ và $-\frac{7\pi}{6}$.
:::

::: example ex:teq-calculator (Một giá trị từ máy tính)
Giải $\sin x = 0.3$. Máy tính cho $\alpha = \arcsin 0.3 \approx 0.3047$. Vậy $x \approx 0.3047 + 2k\pi$ hoặc $x \approx 2.8369 + 2k\pi$. Tính bằng độ, $x \approx 17.46^\circ + 360^\circ k$ hoặc $x \approx 162.54^\circ + 360^\circ k$.
:::

::: pitfall pit:teq-one-family (Họ nghiệm thứ hai)
Máy tính chỉ cho $\alpha$. Các nghiệm $\pi - \alpha + 2k\pi$ sẽ bị mất nếu bạn dừng ở đó. Một hình phác của sin và đường thẳng $y = a$ cho thấy hai nghiệm trong mỗi chu kỳ, trừ khi $a = \pm1$.
:::

Với $a = 1$, $a = 0$ và $a = -1$, hai họ nghiệm có thể viết gộp thành một:
$$ \sin x = 1 \iff x = \frac{\pi}{2} + 2k\pi , \qquad \sin x = 0 \iff x = k\pi , \qquad \sin x = -1 \iff x = -\frac{\pi}{2} + 2k\pi . $$

## Côsin

Các góc có côsin bằng $a$ có điểm nằm trên đường thẳng $x = a$. Đường thẳng này thẳng đứng, và hai điểm của nó trên đường tròn đối xứng với nhau qua trục $x$, như trong @fig:teq-circle (b). Vậy nghiệm thứ hai là $-\beta$ thay vì $\pi - \beta$.

::: theorem thm:teq-cosine (Mọi nghiệm của $\cos x = a$)
Cho $-1 \le a \le 1$, và đặt $\beta = \arccos a$. Khi đó $\cos x = a$ khi và chỉ khi
$$ x = \beta + 2k\pi \qquad \text{hoặc} \qquad x = -\beta + 2k\pi , $$ {#eq:teq-cosine}
mà ta viết gọn là $x = \pm\beta + 2k\pi$. Nếu $a > 1$ hoặc $a < -1$, phương trình vô nghiệm.
:::

::: proof
Côsin là hàm số chẵn, nên $\cos(-\beta) = \cos\beta = a$, và chu kỳ của nó là $2\pi$. Vậy các số trong @eq:teq-cosine là nghiệm. Cho $x$ là một nghiệm bất kỳ, và chọn $k$ sao cho $y = x - 2k\pi$ nằm trong $(-\pi, \pi]$. Nếu $y \ge 0$ thì $y = \beta$ theo định nghĩa của hàm arccos. Nếu $y < 0$ thì $-y$ nằm trong $(0, \pi)$ và $\cos(-y) = a$, nên $-y = \beta$.
:::

::: example ex:teq-cos (Phương trình $\cos x = -\frac12$)
Ở đây $\beta = \arccos\left(-\frac12\right) = \frac{2\pi}{3}$, và $x = \pm\frac{2\pi}{3} + 2k\pi$. Trong $[0, 2\pi)$, các nghiệm là $\frac{2\pi}{3}$ và $-\frac{2\pi}{3} + 2\pi = \frac{4\pi}{3}$.
:::

## Tang

Tang có chu kỳ $\pi$, và trên $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ nó nhận mỗi giá trị đúng một lần (@thm:wav-tangent). Vậy một họ nghiệm là đủ.

::: theorem thm:teq-tangent (Mọi nghiệm của $\tan x = a$)
Với mọi số thực $a$, $\tan x = a$ khi và chỉ khi $x = \arctan a + k\pi$ với một số nguyên $k$.
:::

::: proof
Các số này là nghiệm, vì tang có chu kỳ $\pi$. Nếu $\tan x = a$, chọn $k$ sao cho $y = x - k\pi$ nằm trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right]$. Giá trị $y = \frac{\pi}{2}$ không thể xảy ra, vì $\tan x$ tồn tại. Vậy $y$ nằm trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ và $\tan y = a$, do đó $y = \arctan a$.
:::

::: example ex:teq-tan (Phương trình $\tan x = -1$)
Nghiệm tổng quát là $x = -\frac{\pi}{4} + k\pi$. Trong $[0, 2\pi)$, các nghiệm là $\frac{3\pi}{4}$ và $\frac{7\pi}{4}$, ứng với $k = 1$ và $k = 2$.
:::

::: check chk:teq-basic
1. Tìm nghiệm tổng quát của $\cos x = \frac{\sqrt2}{2}$ và của $\tan x = \sqrt3$.
2. Tìm nghiệm tổng quát của $\sin x = -\frac{\sqrt3}{2}$, và các nghiệm trong $[0, 2\pi)$.
3. Vì sao $\cos x = 1.5$ vô nghiệm? Một hình phác cho thấy điều này như thế nào?
:::
