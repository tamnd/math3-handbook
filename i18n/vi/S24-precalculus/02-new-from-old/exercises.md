---
title: Bài tập
source: content/S24-precalculus/02-new-from-old/exercises.md
source_hash: "93c0d444"
translator: agent
reviewed_by: ""
---

::: exercise exr:nfo-domain-sum {level=1}
Tìm tập xác định của (a) $\sqrt{x - 1} + \ln (5 - x)$, (b) $\frac{1}{x} \cdot \sqrt{x + 4}$, (c) $e^x \ln x$.
:::

::: exercise exr:nfo-parity {level=1}
Mỗi hàm số sau là chẵn, lẻ hay không chẵn không lẻ? (a) $x^2 \sin x$, (b) $x + x^3$, (c) $e^x + e^{-x}$, (d) $x \cos x + 1$, (e) $\frac{\sin x}{x}$.
:::

::: exercise exr:nfo-cancel {level=1}
Rút gọn $\frac{x^2 + x - 6}{x - 2}$, và phác họa đồ thị của nó. Điểm bị khuyết ở đâu?
:::

::: exercise exr:nfo-chains {level=1}
Viết mỗi hàm số sau thành một chuỗi các hàm số đơn giản: (a) $(3x + 1)^5$, (b) $e^{\cos x}$, (c) $\ln (1 + x^2)$, (d) $\frac{1}{\sqrt{x - 2}}$.
:::

::: exercise exr:nfo-compose-pair {level=1}
Cho $f(x) = x + 3$ và $g(x) = \sqrt{x}$. Tìm $f(g(x))$ và $g(f(x))$ cùng với tập xác định của chúng.
:::

::: exercise exr:nfo-shift-read {level=1}
Mô tả cách đồ thị của $y = -2(x - 1)^3 + 4$ nhận được từ đồ thị của $y = x^3$. Điểm $(0, 0)$ đi đến đâu? Còn điểm $(1, 1)$?
:::

::: exercise exr:nfo-damped-cos {level=2}
Phác họa $y = e^{-x} \cos 2x$ với $0 \le x \le 2\pi$ bên trong đường bao của nó. Nó chạm đường bao trên ở đâu, và chạm đường bao dưới ở đâu?
:::

::: exercise exr:nfo-sign-chart {level=2}
Tìm những chỗ $\frac{x^2 - 1}{x^2 - 4x}$ dương, âm và bằng không, và cho biết các tiệm cận đứng của nó.
:::

::: exercise exr:nfo-hole-asymptote {level=2}
Tìm các điểm bị khuyết và các tiệm cận đứng của $\frac{x^2 - 3x + 2}{x^2 - 1}$.
:::

::: exercise exr:nfo-tan-ratio {level=2}
Dùng @thm:nfo-sinc để chứng minh rằng $\frac{\tan x}{x} > 1$ với $0 < |x| < \frac{\pi}{2}$. Lập bảng với $x = 0.5$, $0.1$ và $0.01$. $\frac{\tan x}{x}$ tiến gần giá trị nào ở gần 0?
:::

::: exercise exr:nfo-domain-hard {level=2}
Tìm tập xác định của (a) $\frac{\sqrt{4 - x^2}}{\ln (x + 1)}$, (b) $\ln (e^x - 2)$, (c) $\sqrt{x - \lfloor x \rfloor}$.
:::

::: exercise exr:nfo-riders {level=2}
Một trò chơi mới có $N(t) = \dfrac{500}{1 + e^{-0.3(t - 20)}}$ nghìn người chơi sau $t$ ngày kể từ khi phát hành. Tìm mức trần, ngày mà trò chơi có một nửa mức trần, và số người chơi vào ngày phát hành.
:::

::: exercise exr:nfo-abs-sin {level=2}
Phác họa $|\sin x|$ và $\sin |x|$ với $-2\pi \le x \le 2\pi$. Hàm nào tuần hoàn, và với chu kỳ bao nhiêu?
:::

::: exercise exr:nfo-compose-parity {level=2}
Chứng minh: nếu $g$ chẵn thì $f \circ g$ chẵn với mọi $f$. Nếu $f$ và $g$ đều lẻ thì $f \circ g$ lẻ. Dùng điều này để xác định tính chẵn lẻ của $e^{-x^2}$ và $\sin (x^3)$.
:::

::: exercise exr:nfo-wave-fit {level=3}
Tìm các số $a > 0$, $b > 0$, $c$ và $d$ sao cho $y = a \sin (b(x - c)) + d$ có giá trị lớn nhất 5, giá trị nhỏ nhất 1, chu kỳ 4, và đạt giá trị lớn nhất tại $x = 1$.
:::

::: exercise exr:nfo-cos-ratio {level=3}
Dùng $1 - \cos x = 2 \sin^2 \frac{x}{2}$ và @thm:nfo-sinc để giải thích vì sao $\frac{1 - \cos x}{x^2}$ tiến gần $\frac{1}{2}$ khi $x$ tiến gần 0.
:::

::: exercise exr:nfo-two-roots {level=3}
Tìm tập xác định của $\sqrt{\sin x} + \sqrt{-\sin x}$. Đồ thị của hàm số này trông như thế nào?
:::

::: exercise exr:nfo-x-plus-sin {level=4}
Chứng minh rằng $x + \sin x$ đồng biến trên cả trục số. Dùng $\sin a - \sin b = 2 \cos \frac{a + b}{2} \sin \frac{a - b}{2}$ và @thm:nfo-sinc.
:::

## Cùng thảo luận

1. Một người bạn nói: “Đồ thị của $f + g$ là hai đồ thị vẽ chung với nhau.” Câu này sai ở đâu, và bạn sẽ giải thích tổng của hai hàm số bằng một hình vẽ như thế nào?
2. Bảng giá trị của $\frac{\sin x}{x}$ ở gần 0 gợi ý giá trị 1, và @thm:nfo-sinc chứng minh điều đó. Một bảng giá trị có bao giờ đánh lừa ta không? Hãy thử $\sin \left(\frac{\pi}{x}\right)$ tại $x = 0.1$, $0.01$ và $0.001$.
3. Từ đồ thị của $f$ và $g$, cái nào dễ phác họa hơn: tổng, tích, thương hay hàm hợp? Giải thích bằng một ví dụ.

Dự án: Chọn một đại lượng tăng lên rồi chững lại, chẳng hạn chiều cao của một cây hướng dương trong một mùa hè, hay số người đã nghe một tin tức. Thu thập hoặc tìm khoảng mười giá trị. Biểu diễn chúng lên đồ thị, rồi chọn $a$, $b$ và $c$ trong $\frac{a}{1 + e^{-b(t - c)}}$ sao cho đường cong đi qua gần các điểm của bạn. Giải thích bạn đã chọn mỗi số như thế nào.
