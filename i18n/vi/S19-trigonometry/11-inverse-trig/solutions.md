---
title: "Lời giải"
source: content/S19-trigonometry/11-inverse-trig/solutions.md
source_hash: "2f8d6a66"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:atr-arcsine
1. $\arcsin\frac{\sqrt3}{2} = \frac{\pi}{3}$, $\arcsin\left(-\frac12\right) = -\frac{\pi}{6}$ và $\arcsin(-1) = -\frac{\pi}{2}$.
2. $\sin(\arcsin 0.3) = 0.3$. Tiếp theo, $\sin\frac{2\pi}{3} = \frac{\sqrt3}{2}$, nên $\arcsin\left(\sin\frac{2\pi}{3}\right) = \frac{\pi}{3}$.
3. $\arcsin 0.25 \approx 14.48^\circ \approx 0.2527$.
:::

::: answer chk:atr-arccos-arctan
1. $\arccos\left(-\frac12\right) = \frac{2\pi}{3}$, $\arccos\frac{\sqrt2}{2} = \frac{\pi}{4}$ và $\arctan(-1) = -\frac{\pi}{4}$.
2. Arccos không bao giờ âm. Vì $\cos\left(-\frac{\pi}{3}\right) = \frac12$ nên giá trị là $\arccos\frac12 = \frac{\pi}{3}$.
3. Góc lớn nhất $C$ đối diện cạnh 7. Khi đó $\cos C = \frac{16 + 25 - 49}{2 \cdot 4 \cdot 5} = -0.2$, và $C = \arccos(-0.2) \approx 101.54^\circ$.
:::

::: answer chk:atr-rules
1. $\frac{\pi}{2}$, theo @thm:atr-complement.
2. Đặt $a = \arccos\frac{5}{13}$. Khi đó $\sin a = \frac{12}{13}$ và $\tan a = \frac{12}{5}$. Tiếp theo, $\cos\left(\arctan\frac34\right) = \frac{1}{\sqrt{1 + 9/16}} = \frac45$.
3. Đặt $a = \arctan x$. Khi đó $\cos 2a = 2\cos^2 a - 1 = \frac{2}{1 + x^2} - 1 = \frac{1 - x^2}{1 + x^2}$.
:::

::: answer chk:atr-sums
1. $\frac14 \cdot \frac35 = \frac{3}{20} < 1$, và $\frac{1/4 + 3/5}{1 - 3/20} = \frac{17/20}{17/20} = 1$. Vậy tổng bằng $\arctan 1 = \frac{\pi}{4}$.
2. $\frac{1/2 + 1/4}{1 - 1/8} = \frac{3/4}{7/8} = \frac67$, nên tổng bằng $\arctan\frac67$.
3. Không, vì $(-2)(-3) = 6 > 1$. Hàm arctan là hàm số lẻ, nên tổng bằng $-(\arctan 2 + \arctan 3) = -\frac{3\pi}{4}$.
:::

## Bài tập

::: solution exr:atr-values
(a) $\frac{\pi}{4}$ (b) $\frac{3\pi}{4}$ (c) $\frac{\pi}{6}$ (d) $-\frac{\pi}{3}$ (e) $\pi$ (f) $0$
:::

::: solution exr:atr-calculator
(a) $\arcsin 0.3 \approx 0.3047 \approx 17.46^\circ$, $\arccos(-0.8) \approx 2.4981 \approx 143.13^\circ$ và $\arctan 4 \approx 1.3258 \approx 75.96^\circ$.

(b) $x \approx 17.46^\circ$ và $x \approx 180^\circ - 17.46^\circ = 162.54^\circ$. Máy tính chỉ cho góc thứ nhất.
:::

::: solution exr:atr-domain
(a) Không, vì $1.2 > 1$. (b) Không, vì $\sqrt2 > 1$. (c) Có, vì $\frac{\pi}{4} \approx 0.785$ nằm trong $[-1, 1]$. (d) Có, hàm arctan xác định với mọi số thực.
:::

::: solution exr:atr-cancel
(a) $0.4$ (b) $\frac{\pi}{7}$ (c) $\frac{\pi}{7}$, vì $\sin\frac{6\pi}{7} = \sin\frac{\pi}{7}$ (d) $\frac{\pi}{3}$ (e) $-\frac{\pi}{4}$, vì $\tan\frac{3\pi}{4} = -1$
:::

::: solution exr:atr-compose
(a) $\frac{12}{13}$ (b) $\cos\left(\arcsin\frac35\right) = \frac45$, nên tang bằng $\frac34$. (c) $\frac{1}{\sqrt5}$ (d) $\frac{-3/4}{\sqrt{1 + 9/16}} = -\frac35$
:::

::: solution exr:atr-ramp
(a) $\arctan\frac{1}{12} \approx 4.76^\circ$. (b) $\arctan 0.08 \approx 4.57^\circ$. (c) Côsin của góc là $\frac{1.5}{4} = 0.375$, nên góc là $\arccos 0.375 \approx 67.98^\circ$.
:::

::: solution exr:atr-reciprocal-pair
Cho $x > 0$ và $a = \arctan x$, nên $0 < a < \frac{\pi}{2}$. Khi đó $0 < \frac{\pi}{2} - a < \frac{\pi}{2}$ và
$$ \tan\left(\frac{\pi}{2} - a\right) = \frac{\cos a}{\sin a} = \frac{1}{\tan a} = \frac1x . $$
Vậy $\frac{\pi}{2} - a = \arctan\frac1x$. Với $x < 0$, áp dụng điều này cho $-x > 0$ và dùng tính lẻ của hàm arctan: $\arctan x + \arctan\frac1x = -\left(\arctan(-x) + \arctan\frac{1}{-x}\right) = -\frac{\pi}{2}$.
:::

::: solution exr:atr-double
(a) Đặt $a = \arcsin x$. Khi đó $\cos 2a = 1 - 2\sin^2 a = 1 - 2x^2$.

(b) Đặt $a = \arctan x$. Theo @prop:atr-compositions, $\sin 2a = 2\sin a\cos a = 2 \cdot \frac{x}{\sqrt{1 + x^2}} \cdot \frac{1}{\sqrt{1 + x^2}} = \frac{2x}{1 + x^2}$.

(c) Theo @eq:dha-tan-double, $\tan 2a = \frac{2/3}{1 - 1/9} = \frac34$.
:::

::: solution exr:atr-two-sums
Vì $\frac12 \cdot \frac15 < 1$ nên $\arctan\frac12 + \arctan\frac15 = \arctan\frac{7/10}{9/10} = \arctan\frac79$. Khi đó $\frac79 \cdot \frac18 < 1$ và $\arctan\frac79 + \arctan\frac18 = \arctan\frac{65/72}{65/72} = \arctan 1 = \frac{\pi}{4}$.
:::

::: solution exr:atr-graph-sketch
(a) Đồ thị của hàm arcsin được giãn theo hệ số 2 dọc theo trục $x$. Tập xác định $[-2, 2]$, tập giá trị $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$.

(b) Tập xác định $[-1, 1]$, tập giá trị $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. Theo @thm:atr-complement, $\arccos x - \frac{\pi}{2} = -\arcsin x$, nên đồ thị là ảnh đối xứng của đồ thị hàm arcsin qua trục $x$.

(c) Đồ thị của hàm arctan được giãn theo hệ số 2 dọc theo trục $y$. Tập xác định $\mathbb{R}$, tập giá trị $(-\pi, \pi)$, với các tiệm cận $y = \pm\pi$.
:::

::: solution exr:atr-solve
(a) $x = \sin\frac{\pi}{3} = \frac{\sqrt3}{2}$. (b) $2x - 1 = \cos\frac{\pi}{3} = \frac12$, nên $x = \frac34$. (c) $x = \tan 1.5 \approx 14.10$; điều này hợp lệ vì $1.5 < \frac{\pi}{2}$. (d) Vô nghiệm, vì $2 > \frac{\pi}{2}$ và hàm arctan chỉ nhận các giá trị nhỏ hơn $\frac{\pi}{2}$. (e) Vô nghiệm, vì cùng lý do.
:::

::: solution exr:atr-sin-sin
(a) Với $\frac{\pi}{2} \le x \le \frac{3\pi}{2}$, ta có $-\frac{\pi}{2} \le \pi - x \le \frac{\pi}{2}$, và $\sin(\pi - x) = \sin x$. Vậy $\pi - x$ là arcsin của $\sin x$.

(b) Đồ thị đi lên dọc theo $y = x$ từ $\left(-\frac{\pi}{2}, -\frac{\pi}{2}\right)$ tới $\left(\frac{\pi}{2}, \frac{\pi}{2}\right)$, đi xuống dọc theo $y = \pi - x$ tới $\left(\frac{3\pi}{2}, -\frac{\pi}{2}\right)$, rồi lại đi lên dọc theo $y = x - 2\pi$. Nó là một đường gấp khúc răng cưa gồm các đoạn thẳng, với chu kỳ $2\pi$.

(c) Đồ thị là đoạn thẳng của $y = x$ với $-1 \le x \le 1$. Nó không xác định bên ngoài $[-1, 1]$.
:::

::: solution exr:atr-arccos-arctan
Cho $0 < x \le 1$ và $a = \arccos x$, nên $0 \le a < \frac{\pi}{2}$. Theo @prop:atr-compositions, $\tan a = \frac{\sqrt{1 - x^2}}{x}$, và $a$ nằm trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, nên $a$ là arctan của số này.

Với $-1 \le x < 0$, góc $a$ nằm trong $\left(\frac{\pi}{2}, \pi\right]$. Khi đó $a - \pi$ nằm trong $\left(-\frac{\pi}{2}, 0\right]$ và có cùng tang. Vậy $\arccos x = \pi + \arctan\frac{\sqrt{1 - x^2}}{x}$.
:::

::: solution exr:atr-inclination
Hệ số góc 1: $\frac{\pi}{4} = 45^\circ$. Hệ số góc $-1$: $\pi - \frac{\pi}{4} = \frac{3\pi}{4} = 135^\circ$. Hệ số góc $\sqrt3$: $\frac{\pi}{3} = 60^\circ$. Hệ số góc $-2$: $\pi + \arctan(-2) \approx 2.0344 \approx 116.57^\circ$.
:::

::: hint exr:atr-three-squares-again
Ở câu (a), hãy cộng $\arctan\frac12$ và $\arctan\frac13$ trước. Ở câu (b), hãy viết $\arctan 2 = \frac{\pi}{2} - \arctan\frac12$.
:::

::: solution exr:atr-three-squares-again
(a) Theo @ex:atr-grid, $\arctan\frac12 + \arctan\frac13 = \frac{\pi}{4} = \arctan 1$. Vậy tổng của cả ba bằng $\frac{\pi}{2}$.

(b) Theo @eq:atr-reciprocal, $\arctan 1 = \frac{\pi}{2} - \arctan 1$, $\arctan 2 = \frac{\pi}{2} - \arctan\frac12$ và $\arctan 3 = \frac{\pi}{2} - \arctan\frac13$. Cộng ba đẳng thức này và dùng (a): tổng bằng $\frac{3\pi}{2} - \frac{\pi}{2} = \pi$.
:::

::: hint exr:atr-half-seventh
Trước hết hãy viết $2\arctan\frac12 = \arctan\frac12 + \arctan\frac12$ thành một arctan.
:::

::: solution exr:atr-half-seventh
Vì $\frac12 \cdot \frac12 < 1$ nên $2\arctan\frac12 = \arctan\frac{1}{1 - 1/4} = \arctan\frac43$. Tiếp theo, $\frac43 \cdot \left(-\frac17\right) < 1$, và hàm arctan là hàm số lẻ, nên
$$ \arctan\frac43 - \arctan\frac17 = \arctan\frac{4/3 - 1/7}{1 + 4/21} = \arctan\frac{25/21}{25/21} = \arctan 1 = \frac{\pi}{4} . $$
:::

::: hint exr:atr-one-seventh
Theo @exr:atr-double, $2\arctan\frac13 = \arctan\frac34$.
:::

::: solution exr:atr-one-seventh
Theo @thm:atr-arctan-sum với $\frac13 \cdot \frac13 < 1$, $2\arctan\frac13 = \arctan\frac{2/3}{8/9} = \arctan\frac34$. Khi đó $\frac34 \cdot \frac17 < 1$ và
$$ \arctan\frac34 + \arctan\frac17 = \arctan\frac{3/4 + 1/7}{1 - 3/28} = \arctan\frac{25/28}{25/28} = \frac{\pi}{4} . $$
:::

::: hint exr:atr-arcsin-sum
Đặt $a = \arcsin\frac35$ và $b = \arcsin\frac{5}{13}$. Tìm $\sin(a + b)$ và $\cos(a + b)$.
:::

::: solution exr:atr-arcsin-sum
Cả hai góc đều nhọn, với $\cos a = \frac45$ và $\cos b = \frac{12}{13}$. Theo công thức cộng,
$$ \sin(a + b) = \frac35 \cdot \frac{12}{13} + \frac45 \cdot \frac{5}{13} = \frac{56}{65} , \qquad \cos(a + b) = \frac45 \cdot \frac{12}{13} - \frac35 \cdot \frac{5}{13} = \frac{33}{65} . $$
Góc $a + b$ nằm trong $(0, \pi)$ và côsin của nó dương, nên nó nằm trong $\left(0, \frac{\pi}{2}\right)$. Như vậy $a + b$ là arcsin của $\frac{56}{65}$.
:::

::: hint exr:atr-arctan-sum-cases
Làm theo chứng minh của @thm:atr-arctan-sum. Tìm dấu của $\cos(a + b)$.
:::

::: solution exr:atr-arctan-sum-cases
Đặt $a = \arctan x$ và $b = \arctan y$. Cả hai đều nằm trong $\left(0, \frac{\pi}{2}\right)$, nên $0 < a + b < \pi$. Như trong chứng minh của định lý, $\cos(a + b) = \cos a \cos b\,(1 - xy)$.

(a) Nếu $xy = 1$ thì $\cos(a + b) = 0$, nên $a + b = \frac{\pi}{2}$.

(b) Nếu $xy > 1$ thì $\cos(a + b) < 0$, nên $\frac{\pi}{2} < a + b < \pi$. Góc $a + b - \pi$ nằm trong $\left(-\frac{\pi}{2}, 0\right)$ và có cùng tang $\frac{x + y}{1 - xy}$. Vậy $a + b - \pi = \arctan\frac{x + y}{1 - xy}$.

(c) $\arctan 2 + \arctan 3 = \pi + \arctan(-1) = \frac{3\pi}{4}$.
:::

::: hint exr:atr-telescoping
Ở câu (a), hãy dùng @thm:atr-arctan-sum với $x = \frac1n$ và $y = -\frac{1}{n + 1}$. Ở câu (b), hãy viết mỗi số hạng thành một hiệu.
:::

::: solution exr:atr-telescoping
(a) Ở đây $xy = -\frac{1}{n(n + 1)} < 1$, và
$$ \frac{\frac1n - \frac{1}{n + 1}}{1 + \frac{1}{n(n + 1)}} = \frac{\frac{1}{n(n + 1)}}{\frac{n(n + 1) + 1}{n(n + 1)}} = \frac{1}{n^2 + n + 1} . $$
(b) Các số hạng là các giá trị với $n = 1, 2, \ldots, N$. Theo (a), tổng bằng
$$ \left(\arctan 1 - \arctan\frac12\right) + \left(\arctan\frac12 - \arctan\frac13\right) + \cdots + \left(\arctan\frac1N - \arctan\frac{1}{N + 1}\right) . $$
Mọi số hạng ở giữa triệt tiêu nhau, và tổng bằng $\frac{\pi}{4} - \arctan\frac{1}{N + 1}$.

(c) Khi $N$ trở nên lớn, $\frac{1}{N + 1}$ tiến gần tới 0, và arctan của nó cũng vậy. Tổng tiến gần tới $\frac{\pi}{4}$.
:::
