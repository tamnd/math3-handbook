---
title: "Lời giải"
source: content/S19-trigonometry/08-identities/solutions.md
source_hash: "83eef3a6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:idn-pythagorean
1. $\sin\frac{4\pi}{3} = -\frac{\sqrt3}{2}$ và $\cos\frac{4\pi}{3} = -\frac12$. Các bình phương là $\frac34$ và $\frac14$, và tổng của chúng bằng 1.
2. $\cos^2 t = \frac{1}{1 + \tan^2 t} = \frac{1}{1 + \frac14} = \frac45$.
3. Không. $0.6^2 + 0.7^2 = 0.85 \ne 1$, nên điểm $(0.7, 0.6)$ không nằm trên đường tròn đơn vị.
:::

::: answer chk:idn-one-value
1. Trong góc phần tư thứ tư, $\sin t < 0$, nên $\sin t = -\sqrt{1 - \frac{64}{289}} = -\frac{15}{17}$ và $\tan t = -\frac{15}{8}$.
2. $\cos^2 t = \frac{1}{1 + \frac{9}{16}} = \frac{16}{25}$. Trong góc phần tư thứ hai, $\cos t = -\frac45$, và $\sin t = \tan t\cos t = \frac35$.
3. $\cos^2 t = 1 - 1 = 0$, nên $\cos t = 0$, và $\tan t$ không xác định.
:::

::: answer chk:idn-proving
1. Nó không phải là hằng đẳng thức. Tại $x = 0$, vế trái là $\cos\pi = -1$ và vế phải là 2.
2. $\cos^2 x - \sin^2 x = (1 - \sin^2 x) - \sin^2 x = 1 - 2\sin^2 x$.
3. Vế trái cần $\tan x$ xác định và khác 0, tức là $\cos x \ne 0$ và $\sin x \ne 0$. Tập xác định là mọi $x$ không phải là bội của $\frac{\pi}{2}$.
:::

::: answer chk:idn-simplify
1. $\dfrac{\sin^2 x}{1 - \cos x} = \dfrac{(1 - \cos x)(1 + \cos x)}{1 - \cos x} = 1 + \cos x$.
2. $\sin x \cdot \sin x - (-\cos x)\cos x = \sin^2 x + \cos^2 x = 1$.
3. $x = \cos t$ và $\frac{y}{5} = \sin t$, nên $x^2 + \frac{y^2}{25} = 1$.
:::

## Bài tập

::: solution exr:idn-from-sine
(a) $\cos t = -\frac{12}{13}$ và $\tan t = -\frac{5}{12}$. (b) $\sin t = -0.8$ và $\tan t = -\frac43$. (c) $\cos t = -\frac12$ và $\tan t = \sqrt3$. (d) $\sin t = \frac{24}{25}$ và $\tan t = -\frac{24}{7}$.
:::

::: solution exr:idn-from-tan
(a) $\cos^2 t = \frac{16}{25}$. Trong góc phần tư thứ ba, $\cos t = -\frac45$ và $\sin t = -\frac35$. (b) $\cos^2 t = \frac15$. Trong góc phần tư thứ hai, $\cos t = -\frac{\sqrt5}{5}$ và $\sin t = -2\cos t = \frac{2\sqrt5}{5}$. (c) $\cos t = \frac12$ và $\sin t = \frac{\sqrt3}{2}$.
:::

::: solution exr:idn-possible
(a) Có: $0.64 + 0.36 = 1$, nên @prop:idn-converse cho một số $t$ như vậy, trong góc phần tư thứ hai. (b) Không: $0.25 + 0.25 \ne 1$. (c) Có, $t = \frac{\pi}{2}$. (d) Không: theo @eq:idn-tangent, $1 + 25 = 26$ sẽ phải bằng $\frac{1}{0.04} = 25$.
:::

::: solution exr:idn-counter
(a) Tại $x = 0$: $1 \ne 2$. (b) Tại $x = \frac{\pi}{4}$: $\sqrt2 \ne 1$. (c) Tại $x = -\frac{\pi}{2}$: $1 \ne -1$. (d) Tại $x = \frac{\pi}{4}$: $\tan\frac{5\pi}{4} = 1$, nhưng $-\tan\frac{\pi}{4} = -1$.
:::

::: solution exr:idn-simplify
(a) $\cos^2 x\,(1 + \tan^2 x) = 1$, với $\cos x \ne 0$. (b) $\frac{-\sin^2 x}{\sin x} = -\sin x$, với $\sin x \ne 0$. (c) $1 - \cos^2 x + \cos^2 x = 1$. (d) $-\sin x \cdot \sin x + \sin^2 x = 0$. (e) $\sin x$, với $\cos x \ne 0$.
:::

::: solution exr:idn-prove
(a) $\cos^4 x - \sin^4 x = (\cos^2 x - \sin^2 x)(\cos^2 x + \sin^2 x) = \cos^2 x - \sin^2 x = 1 - 2\sin^2 x$.

(b) $(1 - \sin x)(1 + \sin x) = 1 - \sin^2 x = \cos^2 x$.

(c) $\sin^2 x - \sin^2 x\cos^2 x = \sin^2 x\,(1 - \cos^2 x) = \sin^2 x \cdot \sin^2 x = \sin^4 x$.

(d) Theo @ex:idn-square và dạng của nó với dấu trừ, hai bình phương là $1 - 2\sin x\cos x$ và $1 + 2\sin x\cos x$. Tổng của chúng bằng 2.
:::

::: solution exr:idn-prove-fractions
(a) Tập xác định là $\cos x \ne 0$: khi đó $\sin^2 x < 1$, nên $\sin x \ne 1$ và cả hai mẫu số đều khác 0. Với những $x$ như vậy,
$$ \frac{\cos x}{1 - \sin x} = \frac{\cos^2 x}{(1 - \sin x)\cos x} = \frac{(1 - \sin x)(1 + \sin x)}{(1 - \sin x)\cos x} = \frac{1 + \sin x}{\cos x} . $$
(b) Tập xác định là $\cos x \ne 0$. Theo @eq:idn-tangent, vế trái bằng $\tan x\cos^2 x = \frac{\sin x}{\cos x}\cos^2 x = \sin x\cos x$.

(c) Tập xác định là $\sin x \ne \pm 1$, tức là $\cos x \ne 0$. Quy đồng mẫu, vế trái bằng $\frac{(1 + \sin x) + (1 - \sin x)}{1 - \sin^2 x} = \frac{2}{\cos^2 x}$.
:::

::: solution exr:idn-wrong
Từ $\cos^2 x = 1 - \sin^2 x$ chỉ suy ra được $|\cos x| = \sqrt{1 - \sin^2 x}$, vì $\sqrt{c^2} = |c|$. Dấu của $\cos x$ phải đến từ góc phần tư. Tại $x = \pi$, điểm là $(-1, 0)$, và $\cos\pi = -1$.
:::

::: solution exr:idn-sum-given
(a) Bình phương: $1 + 2\sin t\cos t = \frac{1}{25}$, nên $\sin t\cos t = -\frac{12}{25}$.

(b) Các số $\sin t$ và $\cos t$ có tổng $\frac15$ và tích $-\frac{12}{25}$. Vậy chúng là nghiệm của $z^2 - \frac{z}{5} - \frac{12}{25} = 0$, tức là của $(5z - 4)(5z + 3) = 0$. Các nghiệm là $\frac45$ và $-\frac35$. Với $0 < t < \pi$, sin dương, nên $\sin t = \frac45$ và $\cos t = -\frac35$.

(c) $\tan t = -\frac43$.
:::

::: solution exr:idn-param
(a) $x^2 + y^2 = 4$: đường tròn tâm $O$ bán kính 2. (b) $(x - 1)^2 + (y + 2)^2 = 1$: đường tròn tâm $(1, -2)$ bán kính 1. (c) $y = 1 - \sin^2 t = 1 - x^2$, với $-1 \le x \le 1$: phần parabol đi từ $(-1, 0)$ qua $(0, 1)$ đến $(1, 0)$. Theo @prop:idn-converse, mọi điểm của các đường cong này đều được điểm chuyển động đi qua.
:::

::: solution exr:idn-equations
(a) $2 - 2\sin^2 x = 1 + \sin x$ cho $(2\sin x - 1)(\sin x + 1) = 0$. Vậy $\sin x = \frac12$, với $x = \frac{\pi}{6}$ hoặc $\frac{5\pi}{6}$, hoặc $\sin x = -1$, với $x = \frac{3\pi}{2}$.

(b) Nếu $\cos x = 0$ thì $\sin^2 x = 1 \ne 0$, nên với một nghiệm thì $\cos x \ne 0$. Chia cho $\cos^2 x$: $\tan^2 x = 3$ và $\tan x = \pm\sqrt3$. Các nghiệm là $\frac{\pi}{3}$, $\frac{2\pi}{3}$, $\frac{4\pi}{3}$ và $\frac{5\pi}{3}$.

(c) $\cos^2 x + \cos x = 1 - \cos^2 x$ cho $(2\cos x - 1)(\cos x + 1) = 0$. Các nghiệm là $\frac{\pi}{3}$, $\pi$ và $\frac{5\pi}{3}$.
:::

::: solution exr:idn-range
(a) $\sin^2 x + 2\cos^2 x = 1 + \cos^2 x$, với giá trị nhỏ nhất 1 tại $x = \frac{\pi}{2}$ và giá trị lớn nhất 2 tại $x = 0$.

(b) Với $c = \cos x$: $1 - c^2 - c = \frac54 - \left(c + \frac12\right)^2$, với $-1 \le c \le 1$. Giá trị lớn nhất là $\frac54$, tại $c = -\frac12$. Giá trị nhỏ nhất đạt tại $c = 1$, nơi giá trị bằng $-1$.

(c) Theo chứng minh của @prop:idn-fourth, $0 \le \sin^2 x\cos^2 x \le \frac14$. Vậy giá trị lớn nhất là 3, tại $x = 0$, và giá trị nhỏ nhất là 2, tại $x = \frac{\pi}{4}$.
:::

::: hint exr:idn-sixth
Đặt $a = \sin^2 x$ và $b = \cos^2 x$, để $a + b = 1$. Khi đó $a^3 + b^3 = (a + b)(a^2 - ab + b^2) = (a + b)^2 - 3ab = 1 - 3ab$. Vì $0 \le ab \le \frac14$, tập giá trị là $\left[\frac14, 1\right]$, với $\frac14$ đạt tại $x = \frac{\pi}{4}$.
:::

::: hint exr:idn-independent
Thay $x = 0$, $x = \pi$ và $x = \frac{\pi}{2}$: $b = c$, $-b = c$ và $a = c$. Vậy $b = c = 0$ và $a = 0$. Với các bình phương, khẳng định này sai: $\sin^2 x + \cos^2 x = 1$. Thay $x = 0$ và $x = \frac{\pi}{2}$ cho thấy $a = b = c$ trong mọi phương trình như vậy.
:::

::: hint exr:idn-tan-bound
Theo @ex:idn-tan-sum, vế trái bằng $\frac{1}{|\sin x\cos x|}$. Theo chứng minh của @prop:idn-fourth, $\sin^2 x\cos^2 x \le \frac14$, nên $|\sin x\cos x| \le \frac12$. Dấu bằng xảy ra khi $\sin^2 x = \frac12$, tức là tại $x = \frac{\pi}{4} + \frac{k\pi}{2}$.
:::

::: hint exr:idn-rational
(a) $(1 - m^2)^2 + 4m^2 = 1 + 2m^2 + m^4 = (1 + m^2)^2$. (b) Dùng @prop:idn-converse. Tổng, tích và thương của các số hữu tỉ là số hữu tỉ. (c) $m = \frac12$ cho $\left(\frac35, \frac45\right)$ và bộ ba 3, 4, 5. $m = \frac23$ cho $\left(\frac{5}{13}, \frac{12}{13}\right)$ và 5, 12, 13. $m = \frac14$ cho $\left(\frac{15}{17}, \frac{8}{17}\right)$ và 8, 15, 17.
:::

::: hint exr:idn-tan-symmetry
Nhân tử số và mẫu số với $\cos^2 x$. Mẫu số trở thành $\cos^2 x + \sin^2 x = 1$.
:::

::: hint exr:idn-all-rational
$m$ là số hữu tỉ. Dùng $x^2 + y^2 = 1$: $1 + m^2 = \frac{(1 + x)^2 + y^2}{(1 + x)^2} = \frac{2 + 2x}{(1 + x)^2} = \frac{2}{1 + x}$. Khi đó $1 - m^2 = 2 - (1 + m^2) = \frac{2x}{1 + x}$. Chia: $\frac{1 - m^2}{1 + m^2} = x$ và $\frac{2m}{1 + m^2} = \frac{2y}{1 + x} \cdot \frac{1 + x}{2} = y$.
:::

::: hint exr:idn-cauchy
(a) Khai triển hai bình phương. Các số hạng $\pm 2ab\sin x\cos x$ triệt tiêu nhau, và phần còn lại là $(a^2 + b^2)(\sin^2 x + \cos^2 x)$. (b) Bình phương thứ hai không âm, nên bình phương thứ nhất không vượt quá $a^2 + b^2$. (c) Đặt $R = \sqrt{a^2 + b^2}$. Vì $\left(\frac{b}{R}\right)^2 + \left(\frac{a}{R}\right)^2 = 1$, có một số $x$ với $\cos x = \frac{b}{R}$ và $\sin x = \frac{a}{R}$. Khi đó $a\sin x + b\cos x = \frac{a^2 + b^2}{R} = R$.
:::
