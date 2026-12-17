---
title: "Đồ thị của sin và côsin"
source: content/S19-trigonometry/07-waves/01-wav-graphs.md
source_hash: "c9d6fe0e"
translator: agent
reviewed_by: ""
---

Trong mục này, ta vẽ đồ thị của sin và côsin và chứng minh những gì chúng cho thấy: các làn sóng lặp lại, và chúng nhận mọi giá trị từ $-1$ đến 1.

## Từ đường tròn đến đồ thị

Số $t$ cho điểm $P(t) = (\cos t, \sin t)$ trên đường tròn đơn vị. Khi $t$ tăng từ 0 đến $2\pi$, điểm đó đi một vòng quanh đường tròn, ngược chiều kim đồng hồ từ $(1, 0)$. Độ cao $\sin t$ của nó tăng từ 0 lên 1 tại $t = \frac{\pi}{2}$, giảm qua 0 tại $t = \pi$ xuống $-1$ tại $t = \frac{3\pi}{2}$, và trở về 0 tại $t = 2\pi$. Để vẽ đồ thị của $y = \sin x$, ta trải đường tròn ra: ta đặt cung $t$ lên trục $x$ và giữ nguyên độ cao, như ở @fig:wav-unwrap.

::: figure fig:wav-unwrap {fig=s19-wav-unwrap width=0.95}
Điểm $P(t)$ trên đường tròn đơn vị và điểm $(t, \sin t)$ của đồ thị có cùng độ cao.
:::

Các giá trị chính xác của Chương 2 cho các điểm của đồ thị. Theo radian:

| $x$ | 0 | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\frac{2\pi}{3}$ | $\frac{3\pi}{4}$ | $\frac{5\pi}{6}$ | $\pi$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\sin x$ | 0 | 0,5 | 0,71 | 0,87 | 1 | 0,87 | 0,71 | 0,5 | 0 |
| $\cos x$ | 1 | 0,87 | 0,71 | 0,5 | 0 | $-0.5$ | $-0.71$ | $-0.87$ | $-1$ |

Với $\pi < x < 2\pi$, quy tắc $\sin(\pi + t) = -\sin t$ của @prop:rad-symmetry cho cùng các giá trị với dấu ngược lại. Theo @prop:rad-repeat, các giá trị lặp lại sau $2\pi$, về bên phải và về bên trái. @fig:wav-sine vẽ đồ thị với $-2\pi \le x \le 2\pi$.

::: figure fig:wav-sine {fig=s19-wav-sine width=0.95}
Đồ thị của $y = \sin x$. Nó lặp lại sau mỗi khoảng có độ dài $2\pi$.
:::

## Hàm số tuần hoàn

::: definition def:wav-periodic (Hàm số tuần hoàn)
Cho $f$ là một hàm số và $p > 0$ là một số. Giả sử với mọi $x$ thuộc tập xác định của $f$, các số $x + p$ và $x - p$ cũng thuộc tập xác định và $f(x + p) = f(x)$. Khi đó $f$ là một **hàm số tuần hoàn**, và $p$ là một chu kỳ của $f$. Nếu $f$ có một chu kỳ dương nhỏ nhất, ta gọi nó là **chu kỳ** của $f$.
:::

Nếu $p$ là một chu kỳ của $f$, thì $f(x + 2p) = f(x + p) = f(x)$. Vậy $2p$, $3p$ và mọi bội nguyên dương của $p$ cũng là chu kỳ. Như vậy một hàm số tuần hoàn có nhiều chu kỳ, và “chu kỳ” (không kèm theo từ “một”) nghĩa là chu kỳ nhỏ nhất. Một hàm hằng là hàm số tuần hoàn, và mọi $p > 0$ đều là chu kỳ của nó. Nó không có chu kỳ nhỏ nhất, nên nó không có chu kỳ theo nghĩa của ta.

::: theorem thm:wav-period (Chu kỳ của sin và côsin)
Sin và côsin là các hàm số tuần hoàn, và $2\pi$ là chu kỳ của mỗi hàm số.
:::

::: proof
Theo @prop:rad-repeat, $2\pi$ là một chu kỳ của cả hai hàm số. Cho $p > 0$ là một chu kỳ của sin. Khi đó $\sin\left(\frac{\pi}{2} + p\right) = \sin\frac{\pi}{2} = 1$. Điểm duy nhất của đường tròn đơn vị có độ cao 1 là $(0, 1)$. Vậy $P\left(\frac{\pi}{2} + p\right) = P\left(\frac{\pi}{2}\right)$, và hai góc có cùng cạnh cuối. Theo @prop:uci-coterminal viết theo radian, $p = 2k\pi$ với một số nguyên $k$. Vì $p > 0$ nên $k \ge 1$ và $p \ge 2\pi$.

Với côsin, cho $p > 0$ là một chu kỳ. Khi đó $\cos p = \cos 0 = 1$. Điểm duy nhất của đường tròn đơn vị có $x = 1$ là $(1, 0)$, nên $P(p) = P(0)$ và một lần nữa $p = 2k\pi$ với $k \ge 1$.
:::

## Giá trị, nghiệm và giá trị lớn nhất

::: proposition prop:wav-range (Sin và côsin nhận mọi giá trị từ $-1$ đến 1)
Với mọi số $c$ thỏa mãn $-1 \le c \le 1$, có một số $t$ với $-\frac{\pi}{2} \le t \le \frac{\pi}{2}$ và $\sin t = c$, và một số $s$ với $0 \le s \le \pi$ và $\cos s = c$.
:::

::: proof
Đặt $Q = \left(\sqrt{1 - c^2}, c\right)$. Theo công thức khoảng cách, $OQ = \sqrt{1 - c^2 + c^2} = 1$, nên $Q$ nằm trên đường tròn đơn vị. Tọa độ thứ nhất của nó không âm, nên $Q$ nằm trên nửa bên phải của đường tròn, từ $(0, -1)$ đến $(0, 1)$. Cung từ $(1, 0)$ đến $Q$ có độ dài không quá $\frac{\pi}{2}$. Đi ngược chiều kim đồng hồ khi $c \ge 0$ và theo chiều kim đồng hồ khi $c < 0$. Điều này cho một số $t$ với $|t| \le \frac{\pi}{2}$ và $P(t) = Q$, nên $\sin t = c$. Với côsin, hãy dùng điểm $\left(c, \sqrt{1 - c^2}\right)$ trên nửa trên của đường tròn, đó là $P(s)$ với một số $s$ nào đó thỏa mãn $0 \le s \le \pi$.
:::

Theo @prop:uci-bounds, các giá trị không bao giờ ra khỏi $[-1, 1]$. Vậy tập giá trị của sin là đoạn $[-1, 1]$, và tập giá trị của côsin cũng vậy.

::: proposition prop:wav-zeros (Nghiệm và giá trị cực trị)
Cho $k$ là một số nguyên bất kỳ.

(a) $\sin x = 0$ khi và chỉ khi $x = k\pi$, và $\cos x = 0$ khi và chỉ khi $x = \frac{\pi}{2} + k\pi$.

(b) $\sin x = 1$ khi và chỉ khi $x = \frac{\pi}{2} + 2k\pi$, và $\sin x = -1$ khi và chỉ khi $x = -\frac{\pi}{2} + 2k\pi$.

(c) $\cos x = 1$ khi và chỉ khi $x = 2k\pi$, và $\cos x = -1$ khi và chỉ khi $x = \pi + 2k\pi$.
:::

::: proof
(a) $\sin x = 0$ khi và chỉ khi $P(x)$ nằm trên trục $x$, tức là $P(x) = (1, 0)$ hoặc $P(x) = (-1, 0)$. Đây là các điểm của các góc $2k\pi$ và $\pi + 2k\pi$, gộp lại là các bội của $\pi$. Côsin bằng 0 tại các điểm $(0, \pm 1)$ của các góc $\frac{\pi}{2} + 2k\pi$ và $-\frac{\pi}{2} + 2k\pi$, gộp lại là $\frac{\pi}{2} + k\pi$. Các phần (b) và (c) ứng với bốn điểm $(0, 1)$, $(0, -1)$, $(1, 0)$ và $(-1, 0)$, mỗi điểm cùng với các góc cùng cạnh cuối của nó.
:::

## Nơi sin tăng

::: proposition prop:wav-increasing (Sin tăng từ $-\frac{\pi}{2}$ đến $\frac{\pi}{2}$)
Nếu $-\frac{\pi}{2} \le a < b \le \frac{\pi}{2}$ thì $\sin a < \sin b$.
:::

::: proof
Trước hết cho $0 \le a < b \le \frac{\pi}{2}$. Nếu $0 < a$ và $b < \frac{\pi}{2}$ thì cả hai đều là góc nhọn, và @prop:rtt-increasing cho $\sin a < \sin b$. Nếu $a = 0$ thì $\sin a = 0 < \sin b$, vì $P(b)$ nằm phía trên trục $x$. Nếu $b = \frac{\pi}{2}$ thì $\sin b = 1$ và theo @prop:wav-zeros, $\sin a < 1$. Vậy sin tăng trên $\left[0, \frac{\pi}{2}\right]$.

Bây giờ cho $-\frac{\pi}{2} \le a < b \le 0$. Khi đó $0 \le -b < -a \le \frac{\pi}{2}$, nên $\sin(-b) < \sin(-a)$. Theo @prop:rad-symmetry, sin là hàm số lẻ, nên $-\sin b < -\sin a$ và $\sin a < \sin b$. Cuối cùng, nếu $a < 0 < b$ thì $\sin a < 0 < \sin b$.
:::

Theo quy tắc $\sin(\pi - x) = \sin x$, đồ thị trên $\left[\frac{\pi}{2}, \frac{3\pi}{2}\right]$ là ảnh đối xứng của đồ thị trên $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ qua đường thẳng $x = \frac{\pi}{2}$. Vậy ở đó sin giảm từ 1 xuống $-1$. Trong một chu kỳ, sin tăng trong nửa chu kỳ và giảm trong nửa chu kỳ.

## Đồ thị của côsin

Theo quy tắc (e) của @prop:rad-symmetry, $\cos x = \sin\left(x + \frac{\pi}{2}\right)$ với mọi $x$. Đây là $\sin(x - h)$ với $h = -\frac{\pi}{2}$. Theo @thm:tr-horizontal, đồ thị của côsin là đồ thị của sin dời sang trái $\frac{\pi}{2}$, như ở @fig:wav-cosine. Vậy hai đồ thị có cùng hình dạng. Mọi điều ta đã chứng minh cho sin đều chuyển sang côsin: côsin giảm từ 1 xuống $-1$ trên $[0, \pi]$ và tăng trên $[\pi, 2\pi]$.

::: figure fig:wav-cosine {fig=s19-wav-cosine width=0.95}
Đồ thị của $y = \cos x$ (nét liền) là đồ thị của $y = \sin x$ (nét đứt) dời sang trái $\frac{\pi}{2}$.
:::

Sin là hàm số lẻ và côsin là hàm số chẵn. Vậy theo @thm:eo-odd-graph, đồ thị của sin đối xứng qua gốc tọa độ, và theo @thm:eo-even-graph, đồ thị của côsin đối xứng qua trục $y$.

::: example ex:wav-compare (So sánh mà không dùng máy tính)
Số nào lớn hơn, $\sin 1$ hay $\sin 1.5$? Số nào lớn hơn, $\cos 2$ hay $\cos 3$?

Cả 1 và 1,5 đều nằm trong $\left[0, \frac{\pi}{2}\right]$, nơi sin tăng. Vậy $\sin 1 < \sin 1.5$. Cả 2 và 3 đều nằm trong $[0, \pi]$, nơi côsin giảm. Vậy $\cos 2 > \cos 3$. Máy tính cho $0.841 < 0.997$ và $-0.416 > -0.990$.
:::

::: pitfall pit:wav-degrees (Đơn vị độ trên trục)
Bạn có thể vẽ $y = \sin x$ với $x$ tính bằng độ, và làn sóng có chu kỳ $360$. Nhưng khi đó một đơn vị trên trục $x$ là $\frac{1}{360}$ vòng, và làn sóng dẹt và dài. Với radian, hệ số góc của đồ thị tại gốc tọa độ bằng 1, như @thm:rad-squeeze gợi ý. Trong sách này, trục $x$ của một đồ thị lượng giác tính bằng radian, trừ khi nó có ký hiệu $^\circ$.
:::

::: check chk:wav-graphs
1. Tìm mọi $x$ với $\sin x = 0$ và $0 \le x \le 4\pi$, và mọi $x$ với $\cos x = -1$ và $-2\pi \le x \le 2\pi$.
2. Côsin tăng trên những khoảng nào của $[0, 2\pi]$? Nó dương ở đâu?
3. $\frac{\pi}{2}$ có phải là một chu kỳ của sin không? Hãy nêu lý do bằng một giá trị của $x$.
:::
