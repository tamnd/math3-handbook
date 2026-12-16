---
title: "Một giá trị cho các giá trị còn lại"
source: content/S19-trigonometry/08-identities/02-idn-one-value.md
source_hash: "f6e447c6"
translator: agent
reviewed_by: ""
---

Giả sử ta biết $\sin t = \frac35$. Hằng đẳng thức Pythagore cho $\cos^2 t = 1 - \frac{9}{25} = \frac{16}{25}$, nên $\cos t$ bằng $\frac45$ hoặc $-\frac45$. Một giá trị không xác định được giá trị kia, như @fig:idn-quadrants (a) cho thấy: có hai điểm của đường tròn đơn vị có độ cao $\frac35$. Góc phần tư của $t$ quyết định điểm nào là $P(t)$.

::: figure fig:idn-quadrants {fig=s19-idn-quadrants width=0.95}
(a) Hai điểm của đường tròn đơn vị có sin bằng $\frac35$. (b) Hai điểm mà tại đó đường thẳng $y = 2x$ cắt đường tròn đơn vị; cả hai đều cho tang bằng 2.
:::

## Từ sin hoặc côsin

::: proposition prop:idn-from-sine (Côsin từ sin)
Với mọi số thực $t$,
$$ \cos t = \sqrt{1 - \sin^2 t} \quad \text{nếu } \cos t \ge 0, \qquad \cos t = -\sqrt{1 - \sin^2 t} \quad \text{nếu } \cos t < 0 . $$
Tương tự, $\sin t = \pm\sqrt{1 - \cos^2 t}$, với dấu của $\sin t$.
:::

::: proof
Theo @eq:idn-pythagorean, $\cos^2 t = 1 - \sin^2 t$. Với một số $c$, $\sqrt{c^2} = |c|$. Vậy $|\cos t| = \sqrt{1 - \sin^2 t}$, và $\cos t$ là căn này với dấu của $\cos t$.
:::

Dấu của $\cos t$ đến từ góc phần tư: côsin dương ở góc phần tư thứ nhất và thứ tư, và âm ở góc phần tư thứ hai và thứ ba. Sin dương ở góc phần tư thứ nhất và thứ hai.

::: example ex:idn-from-sine (Từ sin)
Cho $\sin t = \frac35$ với $\frac{\pi}{2} < t < \pi$. Tìm $\cos t$ và $\tan t$.

Điểm $P(t)$ nằm trong góc phần tư thứ hai, nên $\cos t < 0$. Do đó $\cos t = -\sqrt{1 - \frac{9}{25}} = -\frac45$, và $\tan t = \frac{3/5}{-4/5} = -\frac34$.
:::

::: example ex:idn-from-cosine (Từ côsin)
Cho $\cos t = -\frac{5}{13}$ với $\pi < t < \frac{3\pi}{2}$. Tìm $\sin t$ và $\tan t$.

Trong góc phần tư thứ ba, sin âm. Vậy $\sin t = -\sqrt{1 - \frac{25}{169}} = -\sqrt{\frac{144}{169}} = -\frac{12}{13}$, và $\tan t = \frac{-12/13}{-5/13} = \frac{12}{5}$. Tang dương trong góc phần tư thứ ba, đúng như mong đợi.
:::

Cũng có một cách nhanh dùng tam giác. Vẽ một tam giác vuông có góc nhọn $\alpha$ với $\cos\alpha = \frac{5}{13}$: cạnh kề bằng 5, cạnh huyền bằng 13, và cạnh đối bằng $\sqrt{169 - 25} = 12$. Khi đó theo @def:rtt-trig, $\sin\alpha = \frac{12}{13}$ và $\tan\alpha = \frac{12}{5}$. Góc $\alpha$ là góc tham chiếu của $t$, và các dấu đến từ góc phần tư.

## Từ tang

::: proposition prop:idn-from-tan (Sin và côsin từ tang)
Cho $t$ là một số thực với $\cos t \ne 0$, và đặt $m = \tan t$. Khi đó
$$ \cos^2 t = \frac{1}{1 + m^2}, \qquad \sin^2 t = \frac{m^2}{1 + m^2}, \qquad \sin t = m\cos t . $$
:::

::: proof
Đẳng thức thứ nhất là @eq:idn-tangent. Đẳng thức thứ ba là định nghĩa $\tan t = \frac{\sin t}{\cos t}$. Bình phương nó và dùng đẳng thức thứ nhất: $\sin^2 t = m^2\cos^2 t = \frac{m^2}{1 + m^2}$.
:::

Tang lặp lại với chu kỳ $\pi$, và $P(t)$ và $P(t + \pi)$ là hai điểm đối diện nhau trên đường tròn. Vậy tang chỉ xác định $P(t)$ sai khác lựa chọn này, như ở @fig:idn-quadrants (b). Một lần nữa, góc phần tư quyết định.

::: example ex:idn-from-tan (Từ tang)
Cho $\tan t = 2$ với $\pi < t < \frac{3\pi}{2}$. Tìm $\sin t$ và $\cos t$.

Theo @prop:idn-from-tan, $\cos^2 t = \frac{1}{5}$. Trong góc phần tư thứ ba, $\cos t < 0$, nên $\cos t = -\frac{1}{\sqrt5} = -\frac{\sqrt5}{5}$. Khi đó $\sin t = 2\cos t = -\frac{2\sqrt5}{5}$. Kiểm tra: $\frac15 + \frac45 = 1$.
:::

::: example ex:idn-letters (Mọi giá trị theo sin)
Cho $0 < t < \frac{\pi}{2}$ và $s = \sin t$. Viết $\cos t$ và $\tan t$ theo $s$.

Trong góc phần tư thứ nhất, mọi giá trị đều dương, nên $\cos t = \sqrt{1 - s^2}$ và $\tan t = \frac{s}{\sqrt{1 - s^2}}$. Với $s = \frac12$, điều này cho $\cos t = \frac{\sqrt3}{2}$ và $\tan t = \frac{1}{\sqrt3}$, các giá trị của $\frac{\pi}{6}$.
:::

::: pitfall pit:idn-root (Căn của một bình phương)
$\sqrt{\cos^2 t}$ bằng $|\cos t|$, chứ không phải $\cos t$. Với $t = \pi$, $\sqrt{\cos^2\pi} = \sqrt{1} = 1$, nhưng $\cos\pi = -1$. Mỗi khi bạn lấy căn bậc hai, hãy xác định dấu riêng, từ góc phần tư.
:::

::: check chk:idn-one-value
1. Cho $\cos t = \frac{8}{17}$ với $\frac{3\pi}{2} < t < 2\pi$. Tìm $\sin t$ và $\tan t$.
2. Cho $\tan t = -\frac34$ với $\frac{\pi}{2} < t < \pi$. Tìm $\sin t$ và $\cos t$.
3. Cho $\sin t = -1$. $\cos t$ bằng bao nhiêu? $\tan t$ có xác định không?
:::
