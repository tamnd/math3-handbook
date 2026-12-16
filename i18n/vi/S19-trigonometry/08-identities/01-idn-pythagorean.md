---
title: "Hằng đẳng thức Pythagore"
source: content/S19-trigonometry/08-identities/01-idn-pythagorean.md
source_hash: "d62ab0a1"
translator: agent
reviewed_by: ""
---

Sin và côsin của cùng một số không độc lập với nhau. Nếu bạn biết một trong hai, bạn biết giá trị kia, chỉ trừ dấu của nó. Trong mục này, ta chứng minh đẳng thức liên kết chúng, và hai đẳng thức suy ra từ nó.

## Sin và côsin cùng nhau

::: theorem thm:idn-pythagorean (Hằng đẳng thức Pythagore)
Với mọi số thực $t$,
$$ \sin^2 t + \cos^2 t = 1 . $$ {#eq:idn-pythagorean}
:::

::: proof
Theo @def:rad-trig, điểm $P(t) = (\cos t, \sin t)$ nằm trên đường tròn đơn vị. Vậy khoảng cách từ nó đến $O = (0, 0)$ bằng 1. Theo công thức khoảng cách @eq:pyt-distance,
$$ 1 = OP(t) = \sqrt{(\cos t - 0)^2 + (\sin t - 0)^2} = \sqrt{\cos^2 t + \sin^2 t} . $$
Bình phương hai vế.
:::

Đẳng thức @eq:idn-pythagorean là **hằng đẳng thức Pythagore**. Tên của nó xuất phát từ chứng minh. Công thức khoảng cách là định lý Pythagore cho tam giác vuông ở @fig:idn-opening, có các cạnh góc vuông $|\cos t|$ và $|\sin t|$ và cạnh huyền 1. Với $0 < t < \frac{\pi}{2}$, nó là phần (c) của @prop:rtt-basic. Bây giờ nó đúng với mọi số thực. Theo độ, nó được viết là $\sin^2\theta + \cos^2\theta = 1$ với mọi góc $\theta$.

::: example ex:idn-check (Kiểm tra bằng giá trị chính xác)
Với $t = \frac{5\pi}{6}$, $\sin t = \frac12$ và $\cos t = -\frac{\sqrt3}{2}$. Khi đó $\sin^2 t + \cos^2 t = \frac14 + \frac34 = 1$. Dấu trừ của côsin không ảnh hưởng, vì bình phương của một số âm là số dương.
:::

Ba dạng sau của hằng đẳng thức rất hữu ích:
$$ \sin^2 t = 1 - \cos^2 t, \qquad \cos^2 t = 1 - \sin^2 t, \qquad (1 - \cos t)(1 + \cos t) = \sin^2 t . $$
Dạng thứ ba dùng hiệu hai bình phương @thm:sp-difference-squares: $(1 - \cos t)(1 + \cos t) = 1 - \cos^2 t$.

## Tang

Chia hằng đẳng thức cho $\cos^2 t$. Điều này được phép tại những chỗ $\cos t \ne 0$, tức là tại những chỗ $\tan t$ xác định.

::: corollary cor:idn-tangent (Tang và côsin)
Với mọi số thực $t$ thỏa mãn $\cos t \ne 0$,
$$ 1 + \tan^2 t = \frac{1}{\cos^2 t} . $$ {#eq:idn-tangent}
:::

::: proof
Chia hai vế của @eq:idn-pythagorean cho $\cos^2 t$:
$$ \frac{\sin^2 t}{\cos^2 t} + 1 = \frac{1}{\cos^2 t} . $$
Số hạng thứ nhất là $\left(\frac{\sin t}{\cos t}\right)^2 = \tan^2 t$.
:::

Vậy tang lớn đi đôi với côsin nhỏ. Chẳng hạn, $\tan t = 3$ cho $\cos^2 t = \frac{1}{10}$, và $|\cos t| = \frac{1}{\sqrt{10}} \approx 0.316$. Tương tự, chia cho $\sin^2 t$ tại những chỗ $\sin t \ne 0$ cho
$$ \frac{1}{\tan^2 t} + 1 = \frac{1}{\sin^2 t} \quad \text{khi } \sin t \ne 0 \text{ và } \cos t \ne 0 . $$

## Mọi điểm của đường tròn

Hằng đẳng thức Pythagore nói rằng điểm $(\cos t, \sin t)$ nằm trên đường tròn đơn vị. Điều ngược lại cũng đúng: mọi điểm của đường tròn đơn vị đều có dạng này.

::: proposition prop:idn-converse (Hai số có tổng bình phương bằng 1)
Cho $a$ và $b$ là các số thỏa mãn $a^2 + b^2 = 1$. Khi đó có một số $t$ với $\cos t = a$ và $\sin t = b$. Có đúng một số $t$ như vậy với $0 \le t < 2\pi$.
:::

::: proof
Điểm $Q = (a, b)$ cách $O$ một khoảng $\sqrt{a^2 + b^2} = 1$, nên nó nằm trên đường tròn đơn vị. Gọi $t$ là độ dài của cung đi từ $(1, 0)$ đến $Q$, ngược chiều kim đồng hồ. Khi đó $0 \le t < 2\pi$ và $P(t) = Q$, nên $\cos t = a$ và $\sin t = b$. Hai số khác nhau trong $[0, 2\pi)$ cho hai điểm khác nhau trên đường tròn, vì chúng không phải là góc cùng cạnh cuối. Vậy $t$ là duy nhất trong khoảng này.
:::

Chẳng hạn, $\left(\frac35\right)^2 + \left(\frac45\right)^2 = 1$. Vậy có một số $t$ với $\cos t = \frac35$ và $\sin t = \frac45$. Nó nằm giữa 0 và $\frac{\pi}{2}$, và máy tính cho $t \approx 0.927$. Mỗi bộ ba Pythagore $a^2 + b^2 = c^2$ cho một điểm như vậy, $\left(\frac{a}{c}, \frac{b}{c}\right)$.

::: example ex:idn-sum-abs (Một chặn dưới)
Chứng minh rằng $|\sin t| + |\cos t| \ge 1$ với mọi $t$.

Cả hai vế đều dương hoặc bằng 0, nên chỉ cần so sánh bình phương của chúng. Theo @eq:idn-pythagorean,
$$ \big(|\sin t| + |\cos t|\big)^2 = \sin^2 t + 2|\sin t \cos t| + \cos^2 t = 1 + 2|\sin t\cos t| \ge 1 . $$
Dấu bằng xảy ra đúng khi $\sin t = 0$ hoặc $\cos t = 0$, tức là tại các bội của $\frac{\pi}{2}$.
:::

::: check chk:idn-pythagorean
1. Kiểm tra hằng đẳng thức Pythagore với $t = \frac{4\pi}{3}$ bằng giá trị chính xác.
2. Tìm $\cos^2 t$ khi $\tan t = \frac12$.
3. Có số $t$ nào với $\sin t = 0.6$ và $\cos t = 0.7$ không? Hãy nêu lý do.
:::
