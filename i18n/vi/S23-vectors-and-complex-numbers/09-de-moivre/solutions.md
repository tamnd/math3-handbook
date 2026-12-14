---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/09-de-moivre/solutions.md
source_hash: "9dc1c06d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:moivre-powers
1. $\cos\frac{6\pi}{12} + i\sin\frac{6\pi}{12} = \cos\frac{\pi}{2} + i\sin\frac{\pi}{2} = i$.
2. $1 - i = \sqrt{2}\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$, nên $(1 - i)^8 = 16(\cos(-2\pi) + i\sin(-2\pi)) = 16$.
3. $2^{-5}(\cos(-\pi) + i\sin(-\pi)) = -\frac{1}{32}$.
4. Không. $-1 + i = \sqrt{2}\left(\cos\frac{3\pi}{4} + i\sin\frac{3\pi}{4}\right)$, nên lũy thừa có môđun $32$ và acgumen $\frac{30\pi}{4} = \frac{15\pi}{2}$, chỉ cùng hướng với $-\frac{\pi}{2}$. Vậy $(-1 + i)^{10} = -32i$.
:::

::: answer chk:moivre-multiple
1. $\cos 3\theta = 4 \cdot \frac{1}{27} - 3 \cdot \frac{1}{3} = -\frac{23}{27}$.
2. $3 \cdot \frac{1}{2} - 4 \cdot \frac{1}{8} = 1$, và $\sin\frac{\pi}{2} = 1$.
3. $(z - z^{-1})^3 = (z^3 - z^{-3}) - 3(z - z^{-1})$. Theo @prop:moivre-z-plus-inverse, vế trái bằng $(2i\sin\theta)^3 = -8i\sin^3\theta$, và vế phải bằng $2i\sin 3\theta - 6i\sin\theta$. Chia cho $-8i$.
:::

::: answer chk:moivre-sums
1. Tổng bằng $\frac{i^8 - 1}{i - 1} = 0$. Cũng có thể thấy: $1 + i + i^2 + i^3 = 0$, và bốn số hạng tiếp theo lặp lại bốn số này.
2. Với $n = 5$, $1 + \cos 72^\circ + \cos 144^\circ + \cos 216^\circ + \cos 288^\circ = 0$. Vì $\cos 216^\circ = \cos 144^\circ$ và $\cos 288^\circ = \cos 72^\circ$, đẳng thức này là $1 + 2(\cos 72^\circ + \cos 144^\circ) = 0$.
3. Với $\theta = 2\pi$ ta có $z = 1$ và $\sin(\theta/2) = 0$, nên công thức chia cho $0$. Mọi số hạng $\cos 2\pi k$ đều bằng $1$ và mọi $\sin 2\pi k$ đều bằng $0$, nên hai tổng bằng $n$ và $0$.
:::

::: answer chk:moivre-exp
1. $-3i = 3e^{-i\pi/2}$ và $1 - \sqrt{3}\,i = 2e^{-i\pi/3}$.
2. $e^{8i\pi/12} = e^{2\pi i/3} = -\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$.
3. $i = e^{i\pi/2}$, nên theo quy tắc 4 của @prop:moivre-exp-rules, $3\theta = \frac{\pi}{2} + 2\pi k$. Vậy $\theta = \frac{\pi}{6} + \frac{2\pi k}{3}$ với $k$ nguyên.
:::

## Bài tập

::: solution exr:moivre-powers-basic
(a) $\cos\frac{\pi}{2} + i\sin\frac{\pi}{2} = i$. (b) $1 + \sqrt{3}\,i = 2\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)$, nên lũy thừa bằng $64(\cos 2\pi + i\sin 2\pi) = 64$. (c) $-2 + 2i = 2\sqrt{2}\left(\cos\frac{3\pi}{4} + i\sin\frac{3\pi}{4}\right)$, nên lũy thừa bằng $64(\cos 3\pi + i\sin 3\pi) = -64$.
:::

::: solution exr:moivre-negative-powers
(a) $1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$, nên $(1 + i)^{-6} = \frac{1}{8}\left(\cos\left(-\frac{3\pi}{2}\right) + i\sin\left(-\frac{3\pi}{2}\right)\right) = \frac{1}{8}\,i$. Thử lại: $(1 + i)^6 = (2i)^3 = -8i$, và $\frac{1}{-8i} = \frac{i}{8}$. (b) $\cos\left(-\frac{\pi}{3}\right) + i\sin\left(-\frac{\pi}{3}\right) = \frac{1}{2} - \frac{\sqrt{3}}{2}\,i$.
:::

::: solution exr:moivre-exp-convert
(a) $5e^{0i}$. (b) $4e^{i\pi}$. (c) $3e^{i\pi/2}$. (d) $2e^{-i\pi/6}$. (e) $2\left(\frac{1}{2} - \frac{\sqrt{3}}{2}\,i\right) = 1 - \sqrt{3}\,i$. (f) $\sqrt{2}\left(-\frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2}\,i\right) = -1 + i$.
:::

::: solution exr:moivre-exp-compute
(a) $6e^{i\pi/3} = 3 + 3\sqrt{3}\,i$. (b) $4e^{i\pi/3} = 2 + 2\sqrt{3}\,i$. (c) $8e^{i\pi/2} = 8i$.
:::

::: solution exr:moivre-sin3-check
Với $\theta = \pi/3$: $\cos\pi = -1$ và $4 \cdot \frac{1}{8} - 3 \cdot \frac{1}{2} = -1$; $\sin\pi = 0$ và $3 \cdot \frac{\sqrt{3}}{2} - 4 \cdot \frac{3\sqrt{3}}{8} = 0$. Với $\theta = \pi/2$: $\cos\frac{3\pi}{2} = 0 = 4 \cdot 0 - 3 \cdot 0$, và $\sin\frac{3\pi}{2} = -1 = 3 - 4$.
:::

::: solution exr:moivre-real-power
(a) $(1 + \sqrt{3}\,i)^n = 2^n\left(\cos\frac{n\pi}{3} + i\sin\frac{n\pi}{3}\right)$. Số này là số thực khi $\sin\frac{n\pi}{3} = 0$, tức là khi $n$ là bội của $3$. Nó là số dương khi thêm điều kiện $\cos\frac{n\pi}{3} = 1$, tức là khi $n$ là bội của $6$. (b) $(1 + i)^n = 2^{n/2}\left(\cos\frac{n\pi}{4} + i\sin\frac{n\pi}{4}\right)$. Ta cần $\cos\frac{n\pi}{4} = 0$, nên $\frac{n\pi}{4} = \frac{\pi}{2} + m\pi$ và $n = 2 + 4m$. Vậy $n = 2, 6, 10, \dots$
:::

::: solution exr:moivre-cos5
Phần thực của $(c + is)^5$ là $c^5 - 10c^3 s^2 + 5cs^4$. Với $s^2 = 1 - c^2$, biểu thức này bằng $c^5 - 10c^3(1 - c^2) + 5c(1 - c^2)^2 = 16c^5 - 20c^3 + 5c$.
:::

::: solution exr:moivre-tan3
Từ chứng minh của @prop:moivre-triple, $\cos 3\theta = c^3 - 3cs^2$ và $\sin 3\theta = 3c^2 s - s^3$. Chia cả tử và mẫu của $\sin 3\theta/\cos 3\theta$ cho $c^3$:
$$ \tan 3\theta = \frac{3t - t^3}{1 - 3t^2}. $$
Với $t = \frac{1}{2}$: $\tan 3\theta = \frac{3/2 - 1/8}{1 - 3/4} = \frac{11}{2}$.
:::

::: solution exr:moivre-sin-power
Đặt $z = \cos\theta + i\sin\theta$. (a) $(z - z^{-1})^4 = (z^4 + z^{-4}) - 4(z^2 + z^{-2}) + 6$. Vế trái bằng $(2i\sin\theta)^4 = 16\sin^4\theta$, và vế phải bằng $2\cos 4\theta - 8\cos 2\theta + 6$. Chia cho $16$. (b) $(z + z^{-1})^5 = (z^5 + z^{-5}) + 5(z^3 + z^{-3}) + 10(z + z^{-1})$, nên $32\cos^5\theta = 2\cos 5\theta + 10\cos 3\theta + 20\cos\theta$. Chia cho $32$.
:::

::: solution exr:moivre-sum-check
(a) Tính trực tiếp: $0 + \frac{\sqrt{2}}{2} + 1 + \frac{\sqrt{2}}{2} = 1 + \sqrt{2}$. Với $n = 4$ và $\theta = \pi/4$, định lý cho $\frac{\sin(\pi/2)}{\sin(\pi/8)}\sin\frac{3\pi}{8} = \frac{\cos(\pi/8)}{\sin(\pi/8)}$. Số này là $\cot\frac{\pi}{8} = 1 + \sqrt{2}$, vì $\tan\frac{\pi}{8} = \sqrt{2} - 1$. (b) Ở đây $\frac{\pi}{6} = \frac{2\pi}{12}$, nên theo @cor:moivre-full-turn với $n = 12$, tổng bằng $0$.
:::

::: solution exr:moivre-cos-pi5
Theo @cor:moivre-full-turn, $1 + \cos\frac{2\pi}{5} + \cos\frac{4\pi}{5} + \cos\frac{6\pi}{5} + \cos\frac{8\pi}{5} = 0$. Hai số hạng cuối bằng hai số hạng ở giữa, nên $1 + 2\cos\frac{2\pi}{5} + 2\cos\frac{4\pi}{5} = 0$. Vì $\cos\frac{4\pi}{5} = -\cos\frac{\pi}{5}$, ta được $\cos\frac{\pi}{5} - \cos\frac{2\pi}{5} = \frac{1}{2}$.
:::

::: solution exr:moivre-exp-equal
(a) $2\theta = \frac{\pi}{3} + 2\pi k$, nên $\theta = \frac{\pi}{6} + \pi k$. Trong $(-\pi, \pi]$: $\theta = \frac{\pi}{6}$ và $\theta = -\frac{5\pi}{6}$. (b) $-1 = e^{i\pi}$, nên $4\theta = \pi + 2\pi k$ và $\theta = \frac{\pi}{4} + \frac{\pi k}{2}$. Trong $[0, 2\pi)$: $\frac{\pi}{4}$, $\frac{3\pi}{4}$, $\frac{5\pi}{4}$ và $\frac{7\pi}{4}$.
:::

::: hint exr:moivre-odd-cos-sum
Dùng @cor:moivre-full-turn với $n = 7$, và $\cos(\pi - x) = -\cos x$.
:::

::: solution exr:moivre-odd-cos-sum
Theo @cor:moivre-full-turn với $n = 7$, $\sum_{k = 0}^{6} \cos\frac{2\pi k}{7} = 0$. Vì $\cos\frac{2\pi(7 - k)}{7} = \cos\frac{2\pi k}{7}$, đẳng thức này cho $1 + 2\left(\cos\frac{2\pi}{7} + \cos\frac{4\pi}{7} + \cos\frac{6\pi}{7}\right) = 0$. Theo $\cos(\pi - x) = -\cos x$, ba côsin này là $-\cos\frac{5\pi}{7}$, $-\cos\frac{3\pi}{7}$ và $-\cos\frac{\pi}{7}$. Vậy $\cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7} = \frac{1}{2}$.
:::

::: hint exr:moivre-cos36
Viết $\cos\frac{2\pi}{5} = 2c^2 - 1$.
:::

::: solution exr:moivre-cos36
Theo @exr:moivre-cos-pi5, $c - (2c^2 - 1) = \frac{1}{2}$, nên $4c^2 - 2c - 1 = 0$. Các nghiệm là $c = \frac{1 \pm \sqrt{5}}{4}$. Vì $\frac{\pi}{5}$ nằm giữa $0$ và $\frac{\pi}{2}$ nên $c > 0$, do đó $c = \frac{1 + \sqrt{5}}{4}$.
:::

::: hint exr:moivre-binomial-sum
Đặt $z = e^{i\theta}$ và khai triển $(1 + z)^n$. Viết $1 + z = e^{i\theta/2}\left(e^{-i\theta/2} + e^{i\theta/2}\right)$.
:::

::: solution exr:moivre-binomial-sum
Đặt $z = e^{i\theta}$. Theo công thức nhị thức Newton và @thm:moivre-formula, phần thực của $(1 + z)^n = \sum_{k = 0}^{n} \binom{n}{k} z^k$ là vế trái. Theo @eq:moivre-cos-sin-exp, $1 + z = e^{i\theta/2}\left(e^{-i\theta/2} + e^{i\theta/2}\right) = 2\cos\frac{\theta}{2}\, e^{i\theta/2}$. Vậy $(1 + z)^n = \left(2\cos\frac{\theta}{2}\right)^n e^{in\theta/2}$, và phần thực của nó là vế phải.
:::

::: hint exr:moivre-chebyshev
Với (a), nhân $z + z^{-1}$ với $z^n + z^{-n}$. Với (b), dùng quy nạp, trong bước quy nạp dùng cả hai trường hợp $n$ và $n - 1$.
:::

::: solution exr:moivre-chebyshev
(a) Đặt $z = \cos\theta + i\sin\theta$. Khi đó $(z + z^{-1})(z^n + z^{-n}) = (z^{n + 1} + z^{-(n + 1)}) + (z^{n - 1} + z^{-(n - 1)})$. Theo @prop:moivre-z-plus-inverse, đẳng thức này nói rằng $2\cos\theta \cdot 2\cos n\theta = 2\cos(n + 1)\theta + 2\cos(n - 1)\theta$.

(b) Khẳng định đúng với $n = 0$ và $n = 1$. Giả sử nó đúng với $n - 1$ và $n$, và đặt $x = \cos\theta$. Theo (a), $\cos(n + 1)\theta = 2x\cos n\theta - \cos(n - 1)\theta = 2xT_n(x) - T_{n - 1}(x) = T_{n + 1}(x)$.

(c) $T_2 = 2x^2 - 1$, $T_3 = 4x^3 - 3x$ và $T_4 = 2x(4x^3 - 3x) - (2x^2 - 1) = 8x^4 - 8x^2 + 1$, như trong @ex:moivre-cos4. Số hạng $2xT_n$ làm hệ số cao nhất tăng gấp đôi, còn $T_{n - 1}$ có bậc thấp hơn. Vậy hệ số cao nhất của $T_n$ là $2^{n - 1}$. Đây là các đa thức Chebyshev.
:::

::: hint exr:moivre-cos-squares
Dùng $\cos^2 x = \frac{1}{2}(1 + \cos 2x)$, rồi dùng @thm:moivre-cos-sum với $\theta = 4\pi/n$.
:::

::: solution exr:moivre-cos-squares
Theo $\cos^2 x = \frac{1}{2}(1 + \cos 2x)$, tổng bằng $\frac{n}{2} + \frac{1}{2}\sum_{k = 0}^{n - 1} \cos\frac{4\pi k}{n}$. Đặt $\theta = \frac{4\pi}{n}$. Với $n \ge 3$ thì $0 < \theta < 2\pi$, nên $\theta$ không phải là bội của $2\pi$. Ngoài ra $\sin\frac{n\theta}{2} = \sin 2\pi = 0$. Vậy theo @thm:moivre-cos-sum, tổng sau cùng bằng $0$, và toàn bộ tổng bằng $\frac{n}{2}$. Với $n = 2$, tổng là $\cos^2 0 + \cos^2\pi = 2$, không phải $1$. Khi đó $\theta = 2\pi$, và không áp dụng được định lý.
:::

::: hint exr:moivre-viete
(a) Lấy phần ảo của $(c + is)^5$ và dùng $c^2 = 1 - s^2$. (b) Trong phần ảo của $(c + is)^n$, mỗi số hạng chứa một lũy thừa lẻ của $s$, nên lũy thừa của $c$ là chẵn. Tìm hệ số của $s^n$ bằng $\sum_{k \text{ lẻ}} \binom{n}{k} = 2^{n - 1}$. (c) Viết $\sin 45\theta$ thành một đa thức theo $\sin 9\theta$, $\sin 9\theta$ thành một đa thức theo $\sin 3\theta$, và $\sin 3\theta$ thành một đa thức theo $\sin\theta$.
:::
