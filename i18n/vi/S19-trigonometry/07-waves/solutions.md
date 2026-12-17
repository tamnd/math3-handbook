---
title: "Lời giải"
source: content/S19-trigonometry/07-waves/solutions.md
source_hash: "55898a12"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wav-graphs
1. $\sin x = 0$ với $x = 0, \pi, 2\pi, 3\pi, 4\pi$. $\cos x = -1$ với $x = -\pi$ và $x = \pi$.
2. Trên $[0, 2\pi]$, côsin tăng trên $[\pi, 2\pi]$. Nó dương với $0 \le x < \frac{\pi}{2}$ và với $\frac{3\pi}{2} < x \le 2\pi$.
3. Không. Với $x = \frac{\pi}{2}$, $\sin\left(\frac{\pi}{2} + \frac{\pi}{2}\right) = \sin\pi = 0$, nhưng $\sin\frac{\pi}{2} = 1$.
:::

::: answer chk:wav-stretch
1. $y = 5\sin 4x$ có biên độ 5 và chu kỳ $\frac{\pi}{2}$. $y = -\frac12\cos\frac{x}{3}$ có biên độ $\frac12$ và chu kỳ $6\pi$. $y = 2\sin\pi x$ có biên độ 2 và chu kỳ 2.
2. $\frac{2\pi}{B} = 10$ cho $B = \frac{\pi}{5}$.
3. $\frac{7 - (-3)}{2} = 5$.
:::

::: answer chk:wav-shift
1. $2\sin\left(3x + \frac{\pi}{2}\right) - 4 = 2\sin\left(3\left(x + \frac{\pi}{6}\right)\right) - 4$. Biên độ bằng 2, chu kỳ là $\frac{2\pi}{3}$, đường trung bình là $y = -4$ và một độ lệch pha là $-\frac{\pi}{6}$.
2. Côsin đi từ $-1$ đến 1, nên $5 - 3\cos 2x$ đi từ 2 đến 8. Giá trị lớn nhất là 8 và giá trị nhỏ nhất là 2.
3. $A = \frac{9 - 1}{2} = 4$, $D = 5$, và nửa chu kỳ là 5, nên $T = 10$ và $B = \frac{\pi}{5}$. Làn sóng thấp nhất tại 0, nên $y = 5 - 4\cos\frac{\pi x}{5}$.
:::

::: answer chk:wav-tangent
1. $\tan x = 0$ với $x = k\pi$. Trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, $\tan x = -\sqrt3$ chỉ với $x = -\frac{\pi}{3}$, nên mọi nghiệm là $x = -\frac{\pi}{3} + k\pi$.
2. Chu kỳ là $\frac{\pi}{3}$. Các tiệm cận nằm ở chỗ $3x = \frac{\pi}{2} + k\pi$, tức là $x = \frac{\pi}{6} + \frac{k\pi}{3}$.
3. $\tan 1.5 > 0 > \tan(-1.5)$, vì tang là hàm số lẻ và dương trên $\left(0, \frac{\pi}{2}\right)$. Số 1,6 lớn hơn $\frac{\pi}{2} \approx 1.571$, nên nó nằm trên nhánh tiếp theo, nơi tang bắt đầu từ những giá trị âm lớn. Vậy $\tan 1.5 \approx 14.1$ lớn hơn $\tan 1.6 \approx -34.2$.
:::

::: answer chk:wav-models
1. Sau 15 giờ 24 nửa chu kỳ, tại $15.4 + 6.2 = 21.6$ giờ, tức là lúc 21 giờ 36. Khi đó độ sâu là 0,8 m.
2. $A = 15$, $D = 35$, $T = \frac13$ s và $B = 6\pi$. Vật nặng bắt đầu ở điểm cao nhất, nên $y = 35 + 15\cos 6\pi t$.
3. $L(355) = 12 + 1.3\sin\frac{2\pi \cdot 275}{365} \approx 12 - 1.3 = 10.7$ giờ.
:::

## Bài tập

::: solution exr:wav-read
(a) $-\frac{3\pi}{2}$ và $\frac{\pi}{2}$. (b) $-\frac{3\pi}{2}$, $-\frac{\pi}{2}$, $\frac{\pi}{2}$ và $\frac{3\pi}{2}$. (c) $-\frac{\pi}{2}$ và $\frac{3\pi}{2}$. (d) $-2\pi$, 0 và $2\pi$. (e) Không có. Điểm $(\cos x, \sin x)$ nằm trên đường tròn đơn vị, nên nó không bao giờ là $(0, 0)$.
:::

::: solution exr:wav-amp-period
(a) 4 và $2\pi$. (b) 1 và $\frac{2\pi}{5}$. (c) 3 và $8\pi$. (d) $\frac12$ và 3. (e) 7 và $4\pi$. (f) $-\sin(-2x) = \sin 2x$, nên 1 và $\pi$.
:::

::: solution exr:wav-parts
(a) Biên độ 2, chu kỳ $2\pi$, đường trung bình $y = 3$, độ lệch pha $\frac{\pi}{4}$, giá trị lớn nhất 5, giá trị nhỏ nhất 1.

(b) $5\sin(4x + \pi) - 1 = 5\sin\left(4\left(x + \frac{\pi}{4}\right)\right) - 1$. Biên độ 5, chu kỳ $\frac{\pi}{2}$, đường trung bình $y = -1$, độ lệch pha $-\frac{\pi}{4}$, giá trị lớn nhất 4, giá trị nhỏ nhất $-6$.

(c) Theo các quy tắc (a) và (d) của @prop:rad-symmetry, $\sin\left(u - \frac{\pi}{2}\right) = -\sin\left(\frac{\pi}{2} - u\right) = -\cos u$. Với $u = \frac12\left(x - \frac{\pi}{3}\right)$, điều này cho $\sin\left(\frac12\left(x - \frac{4\pi}{3}\right)\right)$. Biên độ 1, chu kỳ $4\pi$, đường trung bình $y = 0$, độ lệch pha $\frac{4\pi}{3}$, giá trị lớn nhất 1, giá trị nhỏ nhất $-1$.

(d) Biên độ 6, chu kỳ 24, đường trung bình $y = 10$, độ lệch pha 2, giá trị lớn nhất 16, giá trị nhỏ nhất 4.
:::

::: solution exr:wav-five
(a) Chu kỳ là $\frac{2\pi}{3}$. Các điểm là $(0, 0)$, $\left(\frac{\pi}{6}, 2\right)$, $\left(\frac{\pi}{3}, 0\right)$, $\left(\frac{\pi}{2}, -2\right)$ và $\left(\frac{2\pi}{3}, 0\right)$.

(b) Chu kỳ là $4\pi$. Các điểm là $(0, -1)$, $(\pi, 0)$, $(2\pi, 1)$, $(3\pi, 0)$ và $(4\pi, -1)$.

(c) Chu kỳ là $2\pi$, bắt đầu tại $\frac{\pi}{4}$. Các điểm là $\left(\frac{\pi}{4}, 1\right)$, $\left(\frac{3\pi}{4}, 2\right)$, $\left(\frac{5\pi}{4}, 1\right)$, $\left(\frac{7\pi}{4}, 0\right)$ và $\left(\frac{9\pi}{4}, 1\right)$.
:::

::: solution exr:wav-compare
(a) $\sin 0.5 < \sin 1.2$, vì sin tăng trên $\left[0, \frac{\pi}{2}\right]$.

(b) $\sin 2 > \sin 2.5$, vì cả hai đều nằm trong $\left[\frac{\pi}{2}, \pi\right]$, nơi sin giảm.

(c) $\cos 1 > \cos 1.2$, vì côsin giảm trên $[0, \pi]$.

(d) $\tan 1.2 < \tan 1.4$, vì cả hai đều nằm trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, nơi tang tăng.

(e) $\cos(-0.3) = \cos 0.3 > \cos 0.5$, vì côsin là hàm số chẵn và giảm trên $[0, \pi]$.
:::

::: solution exr:wav-tan-basic
(a) Chu kỳ $\frac{\pi}{2}$, các tiệm cận $x = \frac{\pi}{4} + \frac{k\pi}{2}$. (b) Chu kỳ $2\pi$, các tiệm cận $x = \pi + 2k\pi$. (c) Chu kỳ $\pi$, các tiệm cận $x = \frac{3\pi}{4} + k\pi$.
:::

::: solution exr:wav-match
(a) Có, theo quy tắc (e). (b) Không: theo các quy tắc (a) và (d), $\sin\left(x - \frac{\pi}{2}\right) = -\sin\left(\frac{\pi}{2} - x\right) = -\cos x$. (c) Có, theo (b). (d) Có, côsin là hàm số chẵn. (e) Không: theo quy tắc (c), $\cos(x + \pi) = -\cos x$. (f) Có, theo @prop:rad-repeat với $k = -1$.
:::

::: solution exr:wav-from-graph
$A = \frac{7 - 1}{2} = 3$ và $D = \frac{7 + 1}{2} = 4$. Nửa chu kỳ là $5 - 2 = 3$, nên $T = 6$ và $B = \frac{\pi}{3}$. Làn sóng cắt đường trung bình theo hướng đi lên trước đỉnh một phần tư chu kỳ, tại $2 - 1.5 = 0.5$. Vậy
$$ y = 3\sin\left(\frac{\pi}{3}\left(x - \frac12\right)\right) + 4 \quad\text{và}\quad y = 3\cos\left(\frac{\pi}{3}(x - 2)\right) + 4 . $$
Tại $x = 5$, biểu thức trong ngoặc thứ nhất bằng $\frac{\pi}{3} \cdot \frac92 = \frac{3\pi}{2}$ và biểu thức thứ hai bằng $\pi$. Cả hai đều cho $y = -3 + 4 = 1$.
:::

::: solution exr:wav-cos-decreasing
Cho $0 \le a < b \le \pi$. Khi đó $-\frac{\pi}{2} \le \frac{\pi}{2} - b < \frac{\pi}{2} - a \le \frac{\pi}{2}$. Theo @prop:wav-increasing, $\sin\left(\frac{\pi}{2} - b\right) < \sin\left(\frac{\pi}{2} - a\right)$. Theo quy tắc (d) của @prop:rad-symmetry, điều này nói rằng $\cos b < \cos a$.
:::

::: solution exr:wav-count
(a) 4: trong mỗi chu kỳ của hai chu kỳ, đường thẳng $y = 0.3$ cắt làn sóng một lần khi nó đi lên và một lần khi nó đi xuống. (b) 2: $\frac{3\pi}{2}$ và $\frac{7\pi}{2}$. (c) Không có, vì $\sin x \le 1$. (d) 8: bốn số với $\sin x = \frac12$ và bốn số với $\sin x = -\frac12$.
:::

::: solution exr:wav-big-wheel
(a) $A = 60$, $D = 67$ và $B = \frac{2\pi}{30} = \frac{\pi}{15}$. Hành khách xuất phát ở điểm thấp nhất, nên $h(t) = 67 - 60\cos\frac{\pi t}{15}$.

(b) $h(5) = 67 - 60\cos\frac{\pi}{3} = 37$ m và $h(25) = 67 - 60\cos\frac{5\pi}{3} = 37$ m.

(c) $h(t) > 97$ đúng khi $\cos\frac{\pi t}{15} < -\frac12$. Trong một vòng, điều này đúng với $\frac{2\pi}{3} < \frac{\pi t}{15} < \frac{4\pi}{3}$, tức là $10 < t < 20$. Vậy hành khách ở cao hơn 97 m trong 10 phút của mỗi vòng.
:::

::: solution exr:wav-temperature
$A = \frac{29 - 17}{2} = 6$, $D = 23$, $T = 12$ tháng và $B = \frac{\pi}{6}$. Giá trị lớn nhất tại $n = 7$, nên
$$ C(n) = 23 + 6\cos\frac{\pi(n - 7)}{6} . $$
Với tháng 4, $n = 4$ và $\cos\left(-\frac{\pi}{2}\right) = 0$, nên ước lượng là $23^\circ$C. Với tháng 10, $n = 10$ và ước lượng cũng là $23^\circ$C.
:::

::: solution exr:wav-spring
Các độ cao đi từ 20 đến 50, nên $A = 15$ và $D = 35$. Làn sóng trở lại 35 theo hướng đi lên sau 0,4 s, nên $T = 0.4$ và $B = 5\pi$. Tại $t = 0$, nó nằm trên đường trung bình và đang đi lên, nên $y = 35 + 15\sin 5\pi t$. Tại $t = 1.25$, $5\pi t = 6\pi + \frac{\pi}{4}$, nên $y = 35 + 15 \cdot \frac{\sqrt2}{2} \approx 45.6$ cm.
:::

::: hint exr:wav-squares
(a) $|\sin(x + \pi)| = |-\sin x| = |\sin x|$. Nếu $0 < p < \pi$ là một chu kỳ thì $|\sin p| = |\sin 0| = 0$, nên $p$ sẽ là một bội của $\pi$. (b) Tương tự với bình phương. (c) Không. Một chu kỳ $p$ sẽ cho $\sin(x + p) = \sin x$ với mọi $x \ge 0$, và chứng minh của @thm:wav-period cho $p = 2k\pi$ với $k \ge 1$. Nhưng tại $x = -\frac{\pi}{2}$, hàm số bằng 1, còn tại $-\frac{\pi}{2} + 2k\pi$, nó bằng $-1$.
:::

::: hint exr:wav-sum
(a) $\sin(2x + 4\pi) = \sin 2x$ và $\sin(3x + 6\pi) = \sin 3x$. (b) $f(x + \pi) = \sin 2x - \sin 3x$. Tại $x = \frac{\pi}{6}$, $f(x) = \frac{\sqrt3}{2} + 1$ nhưng $f(x + \pi) = \frac{\sqrt3}{2} - 1$. (c) $2\pi$ là một chu kỳ, như ở (a).
:::

::: hint exr:wav-not-periodic
Nếu $p > 0$ là một chu kỳ của $f$ thì $f(p) = f(0) = 0$, nên $\sin p = -p$. Nhưng theo @cor:rad-sin-bound, $|\sin p| < p$. Với $g$: trên $[0, p]$, $|g(x)| \le |x| \le p$. Mọi $x$ đều bằng $x_0 + np$ với $0 \le x_0 < p$ và $n$ là một số nguyên, nên $|g(x)| \le p$ với mọi $x$. Nhưng $g\left(\frac{\pi}{2} + 2k\pi\right) = \frac{\pi}{2} + 2k\pi$ lớn hơn $p$ khi $k$ lớn.
:::

::: hint exr:wav-line
Vì $|\sin x| \le 1$, một nghiệm thỏa mãn $\left|\frac{x}{10}\right| \le 1$. Cả hai vế đều là hàm số lẻ, nên hãy đếm các nghiệm dương rồi nhân đôi. Trên $(0, \pi]$, đường thẳng và làn sóng cắt nhau một lần, giữa $\frac{\pi}{2}$ và $\pi$. Trên $(\pi, 2\pi)$, sin âm còn đường thẳng dương. Trên $(2\pi, 3\pi)$, làn sóng tăng lên 1 tại $\frac{5\pi}{2} \approx 7.85$, phía trên đường thẳng, nên chúng cắt nhau hai lần. Trên $(3\pi, 10]$, sin âm. Cùng với $x = 0$, ta được $2 \cdot 3 + 1 = 7$ nghiệm.
:::

::: hint exr:wav-cot
Cho $0 < |x - \pi| < \frac{\pi}{3}$. Khi đó theo quy tắc (c) của @prop:rad-symmetry, $\cos x = -\cos(x - \pi)$, và $\cos(x - \pi) > \frac12$, vì côsin là hàm số chẵn và giảm trên $\left[0, \frac{\pi}{3}\right]$. Ngoài ra $|\sin x| = |\sin(x - \pi)| \le |x - \pi|$. Vậy $|f(x)| > \frac{1}{2|x - \pi|}$, và $\delta = \min\left(\frac{\pi}{3}, \frac{1}{2M}\right)$ thỏa mãn.
:::

::: hint exr:wav-multiples
(a) Nếu $x$ thuộc tập xác định thì $x - q$ và $x - q + p$ cũng vậy, và $f(x + p - q) = f(x - q) = f(x)$. Làm tương tự với $x - (p - q)$. (b) Cho $p$ là một chu kỳ, và $n$ là số tự nhiên với $nT \le p < (n + 1)T$. Dùng (a) $n$ lần, $p - nT$ là một chu kỳ nếu nó dương. Nó nhỏ hơn $T$, nên nó không dương, và $p = nT$. (c) Các chu kỳ của sin là $2k\pi$ với $k = 1, 2, 3, \ldots$
:::

::: hint exr:wav-sin-square
Các nghiệm dương $\sqrt{k\pi}$ có các khoảng cách $\sqrt{(k + 1)\pi} - \sqrt{k\pi} = \frac{\pi}{\sqrt{(k + 1)\pi} + \sqrt{k\pi}}$, và chúng trở nên nhỏ tùy ý. Nếu $p$ là một chu kỳ thì $z$ là một nghiệm đúng khi $z - p$ là một nghiệm. Hãy dời hai nghiệm có khoảng cách nhỏ xuống một bội của $p$ để chúng nằm trong $[0, p + 1]$. Chỉ có hữu hạn nghiệm trong $[0, p + 1]$, nên các khoảng cách của chúng có một giá trị nhỏ nhất $\varepsilon > 0$. Chọn $k$ có khoảng cách nhỏ hơn $\varepsilon$ và nhỏ hơn 1. Điều này cho hai nghiệm trong $[0, p + 1]$ gần nhau hơn $\varepsilon$.
:::
