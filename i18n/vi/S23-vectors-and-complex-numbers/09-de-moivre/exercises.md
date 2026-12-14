---
title: Bài tập
source: content/S23-vectors-and-complex-numbers/09-de-moivre/exercises.md
source_hash: "01cfcbd1"
translator: agent
reviewed_by: ""
---

::: exercise exr:moivre-powers-basic {level=1}
Tính bằng @thm:moivre-formula, và viết kết quả ở dạng $a + bi$.

(a) $\left(\cos\frac{\pi}{8} + i\sin\frac{\pi}{8}\right)^4$ (b) $(1 + \sqrt{3}\,i)^6$ (c) $(-2 + 2i)^4$
:::

::: exercise exr:moivre-negative-powers {level=1}
Tính và viết ở dạng $a + bi$.

(a) $(1 + i)^{-6}$ (b) $\left(\cos\frac{\pi}{9} + i\sin\frac{\pi}{9}\right)^{-3}$
:::

::: exercise exr:moivre-exp-convert {level=1}
Viết các số (a) đến (d) ở dạng mũ với acgumen chính, và viết các số (e) và (f) ở dạng $a + bi$.

(a) $5$ (b) $-4$ (c) $3i$ (d) $\sqrt{3} - i$ (e) $2e^{-i\pi/3}$ (f) $\sqrt{2}\,e^{3\pi i/4}$
:::

::: exercise exr:moivre-exp-compute {level=1}
Tính ở dạng mũ, rồi viết kết quả ở dạng $a + bi$.

(a) $3e^{i\pi/4} \cdot 2e^{i\pi/12}$ (b) $\dfrac{8e^{i\pi/2}}{2e^{i\pi/6}}$ (c) $\left(2e^{i\pi/6}\right)^3$
:::

::: exercise exr:moivre-sin3-check {level=1}
Kiểm tra @eq:moivre-cos3 và @eq:moivre-sin3 với $\theta = \pi/3$ và với $\theta = \pi/2$.
:::

::: exercise exr:moivre-real-power {level=2}
(a) Với những số nguyên dương $n$ nào thì $(1 + \sqrt{3}\,i)^n$ là số thực? Với những số nào thì nó là số thực dương?

(b) Với những số nguyên dương $n$ nào thì $(1 + i)^n$ là một số thuần ảo $bi$ với $b \ne 0$?
:::

::: exercise exr:moivre-cos5 {level=2}
Dùng phương pháp của @prop:moivre-triple để chứng minh $\cos 5\theta = 16\cos^5\theta - 20\cos^3\theta + 5\cos\theta$.
:::

::: exercise exr:moivre-tan3 {level=2}
Đặt $t = \tan\theta$, với $\cos\theta \ne 0$ và $\cos 3\theta \ne 0$. Chứng minh
$$ \tan 3\theta = \frac{3t - t^3}{1 - 3t^2}. $$
Dùng công thức này để tìm $\tan 3\theta$ khi $\tan\theta = \frac{1}{2}$.
:::

::: exercise exr:moivre-sin-power {level=2}
Dùng phương pháp của @ex:moivre-cos-cubed để chứng minh

(a) $\sin^4\theta = \frac{1}{8}(\cos 4\theta - 4\cos 2\theta + 3)$;

(b) $\cos^5\theta = \frac{1}{16}(\cos 5\theta + 5\cos 3\theta + 10\cos\theta)$.
:::

::: exercise exr:moivre-sum-check {level=2}
(a) Tính $\sin 0 + \sin\frac{\pi}{4} + \sin\frac{\pi}{2} + \sin\frac{3\pi}{4}$ trực tiếp, rồi tính bằng @thm:moivre-cos-sum.

(b) Tính $\sum_{k = 0}^{11} \cos\frac{k\pi}{6}$.
:::

::: exercise exr:moivre-cos-pi5 {level=2}
Dùng @cor:moivre-full-turn với $n = 5$ và quy tắc $\cos(\pi - x) = -\cos x$ để chứng minh
$$ \cos\frac{\pi}{5} - \cos\frac{2\pi}{5} = \frac{1}{2}. $$
:::

::: exercise exr:moivre-exp-equal {level=2}
(a) Tìm mọi $\theta$ thuộc $(-\pi, \pi]$ thỏa mãn $e^{2i\theta} = e^{i\pi/3}$.

(b) Tìm mọi $\theta$ thuộc $[0, 2\pi)$ thỏa mãn $e^{4i\theta} = -1$.
:::

::: exercise exr:moivre-odd-cos-sum {level=3}
Chứng minh rằng
$$ \cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7} = \frac{1}{2}. $$
:::

::: exercise exr:moivre-cos36 {level=3}
Đặt $c = \cos\frac{\pi}{5}$. Dùng @exr:moivre-cos-pi5 và $\cos 2x = 2\cos^2 x - 1$ để tìm một phương trình bậc hai đối với $c$, rồi chứng minh $\cos 36^\circ = \frac{1 + \sqrt{5}}{4}$.
:::

::: exercise exr:moivre-binomial-sum {level=3}
Cho $n$ là một số nguyên dương và $\theta$ là một số thực. Chứng minh
$$ \sum_{k = 0}^{n} \binom{n}{k} \cos k\theta = \left(2\cos\frac{\theta}{2}\right)^n \cos\frac{n\theta}{2}. $$
:::

::: exercise exr:moivre-chebyshev {level=3}
(a) Dùng @prop:moivre-z-plus-inverse để chứng minh $\cos(n + 1)\theta + \cos(n - 1)\theta = 2\cos\theta\cos n\theta$.

(b) Cho $T_0(x) = 1$, $T_1(x) = x$ và $T_{n + 1}(x) = 2xT_n(x) - T_{n - 1}(x)$. Chứng minh $\cos n\theta = T_n(\cos\theta)$ với mọi $n \ge 0$.

(c) Tính $T_4$ và so sánh với @ex:moivre-cos4. Hệ số cao nhất của $T_n$ với $n \ge 1$ là bao nhiêu?
:::

::: exercise exr:moivre-cos-squares {level=3}
Cho $n \ge 3$. Chứng minh
$$ \sum_{k = 0}^{n - 1} \cos^2\frac{2\pi k}{n} = \frac{n}{2}. $$
Với $n = 2$, tổng này bằng bao nhiêu, và vì sao chứng minh không còn đúng trong trường hợp đó?
:::

::: exercise exr:moivre-viete {level=4 source=oconnor2000a}
(a) Chứng minh $\sin 5\theta = 16\sin^5\theta - 20\sin^3\theta + 5\sin\theta$.

(b) Cho $n$ lẻ. Chứng minh rằng $\sin n\theta = P(\sin\theta)$ với một đa thức $P$ bậc $n$ nào đó.

(c) Viète đã giải một phương trình bậc $45$ xuất phát từ $\sin 45\theta$. Dùng $45 = 3 \cdot 3 \cdot 5$ để giải thích vì sao có thể giải một phương trình như vậy bằng các phương trình bậc $3$, $3$ và $5$.
:::

## Cùng thảo luận

1. Một bạn nói rằng $(-8)^{1/3} = -2$. Một bạn khác dùng công thức De Moivre với $-8 = 8(\cos\pi + i\sin\pi)$ và được $1 + \sqrt{3}\,i$. Hãy thảo luận xem ai đúng, và @pit:moivre-integer-only nói gì về điều này.
2. Ta đã định nghĩa $e^{i\theta}$ chứ không chứng minh nó. Hãy thảo luận sự khác nhau giữa một định nghĩa và một định lý trong trường hợp này, và những lý do nào khiến định nghĩa này là một định nghĩa tốt.
3. Chứng minh $\cos 3\theta = 4\cos^3\theta - 3\cos\theta$ bằng công thức cộng cho $\cos(2\theta + \theta)$. So sánh khối lượng công việc với chứng minh của @prop:moivre-triple.
4. $e^{i\theta}$ có còn là một ký hiệu tốt khi $\theta$ được đo bằng độ không? Dùng @rem:moivre-derivative trong câu trả lời của bạn.
