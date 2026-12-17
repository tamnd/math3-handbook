---
title: "Lời giải"
source: content/S19-trigonometry/10-double-half-angles/solutions.md
source_hash: "f22f98fb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dha-double
1. $\sin a = \frac{12}{13}$, nên $\sin 2a = 2 \cdot \frac{12}{13} \cdot \frac{5}{13} = \frac{120}{169}$ và $\cos 2a = 2 \cdot \frac{25}{169} - 1 = -\frac{119}{169}$.
2. $2\sin 75^\circ \cos 75^\circ = \sin 150^\circ = \frac12$, và $\cos^2 15^\circ - \sin^2 15^\circ = \cos 30^\circ = \frac{\sqrt3}{2}$.
3. Tích bằng $\cos^2 x - \sin^2 x$, chính là $\cos 2x$ theo @eq:dha-double.
:::

::: answer chk:dha-half
1. $\sin^2 3x = \frac{1 - \cos 6x}{2}$ và $\cos^2\frac{x}{2} = \frac{1 + \cos x}{2}$.
2. Cả hai góc đều nhọn, nên $\sin 22.5^\circ = \sqrt{\frac{1 - \frac{\sqrt2}{2}}{2}} = \frac{\sqrt{2 - \sqrt2}}{2}$ và $\cos 22.5^\circ = \frac{\sqrt{2 + \sqrt2}}{2}$.
3. Ở đây $\frac{3\pi}{4} < \frac{x}{2} < \pi$, nên sin dương và côsin âm: $\sin\frac{x}{2} = \sqrt{\frac{1 - \frac19}{2}} = \frac23$ và $\cos\frac{x}{2} = -\sqrt{\frac{1 + \frac19}{2}} = -\frac{\sqrt5}{3}$.
:::

::: answer chk:dha-triple
1. $\sin 3a = 3 \cdot \frac13 - 4 \cdot \frac{1}{27} = \frac{23}{27}$.
2. $\cos 135^\circ = 4\left(\frac{\sqrt2}{2}\right)^3 - 3 \cdot \frac{\sqrt2}{2} = \sqrt2 - \frac{3\sqrt2}{2} = -\frac{\sqrt2}{2}$, kết quả này đúng.
3. $\sin 54^\circ = \cos 36^\circ$, nên hiệu bằng $\frac{\sqrt5 + 1}{4} - \frac{\sqrt5 - 1}{4} = \frac24 = \frac12$.
:::

::: answer chk:dha-tangent-half
1. $\sin x = \frac{2/3}{10/9} = \frac35$, $\cos x = \frac{8/9}{10/9} = \frac45$ và $\tan x = \frac34$.
2. $36 - 1 = 35$, $2 \cdot 6 \cdot 1 = 12$ và $36 + 1 = 37$. Kiểm tra: $1225 + 144 = 1369 = 37^2$.
3. $t = \frac{12/13}{1 + 5/13} = \frac{12}{18} = \frac23$.
:::

## Bài tập

::: solution exr:dha-from-sine
$\cos a = -\frac{12}{13}$, vì $a$ thuộc góc phần tư thứ hai. Khi đó $\sin 2a = 2 \cdot \frac{5}{13} \cdot \left(-\frac{12}{13}\right) = -\frac{120}{169}$, $\cos 2a = 1 - \frac{50}{169} = \frac{119}{169}$ và $\tan 2a = -\frac{120}{119}$.
:::

::: solution exr:dha-one-term
(a) $\sin 30^\circ = \frac12$. (b) $\cos 45^\circ = \frac{\sqrt2}{2}$. (c) $\cos\frac{\pi}{6} = \frac{\sqrt3}{2}$. (d) $\tan 45^\circ = 1$.
:::

::: solution exr:dha-half-values
(a) $\cos 22.5^\circ = \sqrt{\frac{1 + \frac{\sqrt2}{2}}{2}} = \frac{\sqrt{2 + \sqrt2}}{2}$.

(b) $75^\circ$ là một nửa của $150^\circ$ và $\cos 150^\circ = -\frac{\sqrt3}{2}$, nên $\sin 75^\circ = \sqrt{\frac{1 + \frac{\sqrt3}{2}}{2}} = \frac{\sqrt{2 + \sqrt3}}{2}$.

(c) $112.5^\circ$ là một nửa của $225^\circ$, và $\cos 225^\circ = -\frac{\sqrt2}{2}$. Góc $112.5^\circ$ thuộc góc phần tư thứ hai, nên côsin của nó âm: $\cos 112.5^\circ = -\sqrt{\frac{1 - \frac{\sqrt2}{2}}{2}} = -\frac{\sqrt{2 - \sqrt2}}{2}$.

(d) Theo @prop:dha-tan-half với $x = 135^\circ$, $\tan 67.5^\circ = \frac{1 + \frac{\sqrt2}{2}}{\frac{\sqrt2}{2}} = \sqrt2 + 1$.
:::

::: solution exr:dha-squares
(a) $\frac{1 - \cos 6x}{2}$. (b) $2(1 + \cos 2x) - 1 = 1 + 2\cos 2x$. (c) $\sin^2 x \cos^2 x = \frac14 \sin^2 2x = \frac{1 - \cos 4x}{8}$.
:::

::: solution exr:dha-t-values
(a) $1 + t^2 = \frac{10}{9}$, nên $\sin x = \frac{2/3}{10/9} = \frac35$, $\cos x = \frac{8/9}{10/9} = \frac45$ và $\tan x = \frac34$.

(b) $1 + t^2 = 10$, nên $\sin x = -\frac{6}{10} = -\frac35$, $\cos x = \frac{1 - 9}{10} = -\frac45$ và $\tan x = \frac{-6}{1 - 9} = \frac34$.
:::

::: solution exr:dha-triple-check
$\cos a = \sqrt{1 - \frac19} = \frac{2\sqrt2}{3}$. Khi đó $\sin 3a = 1 - \frac{4}{27} = \frac{23}{27}$ và
$$ \cos 3a = 4 \cdot \frac{16\sqrt2}{27} - 3 \cdot \frac{2\sqrt2}{3} = \frac{64\sqrt2 - 54\sqrt2}{27} = \frac{10\sqrt2}{27} . $$
Kiểm tra: $\frac{529}{729} + \frac{200}{729} = 1$.
:::

::: solution exr:dha-identities
(a) $\frac{1 - \cos 2x}{\sin 2x} = \frac{2\sin^2 x}{2\sin x \cos x} = \frac{\sin x}{\cos x} = \tan x$.

(b) $\cos^4 x - \sin^4 x = \left(\cos^2 x - \sin^2 x\right)\left(\cos^2 x + \sin^2 x\right) = \cos 2x \cdot 1$.

(c) $\sin 4x = 2\sin 2x \cos 2x = 2 \cdot 2\sin x \cos x \cdot \cos 2x$.

(d) $1 + \sin 2x = (\cos x + \sin x)^2$ theo @ex:dha-square-sum, và $\cos 2x = (\cos x + \sin x)(\cos x - \sin x)$. Vì $\cos 2x \ne 0$ nên thừa số $\cos x + \sin x$ khác 0, và ta có thể giản ước nó.
:::

::: solution exr:dha-fourth-power
(a) $\cos^4 x = \left(\frac{1 + \cos 2x}{2}\right)^2 = \frac{1 + 2\cos 2x + \cos^2 2x}{4}$, và $\cos^2 2x = \frac{1 + \cos 4x}{2}$. Vậy $\cos^4 x = \frac{2 + 4\cos 2x + 1 + \cos 4x}{8} = \frac{3 + 4\cos 2x + \cos 4x}{8}$.

(b) Theo cùng cách, $\sin^4 x = \frac{3 - 4\cos 2x + \cos 4x}{8}$.

(c) Hiệu của (a) và (b) là $\frac{8\cos 2x}{8} = \cos 2x$, như ở câu (b) của @exr:dha-identities.
:::

::: solution exr:dha-range
(a) $2\sin^2 x = 1 - \cos 2x$ và $2\sin x \cos x = \sin 2x$.

(b) Ở đây các hệ số là $1$ và $-1$, nên $R = \sqrt2$, $\cos\varphi = \frac{1}{\sqrt2}$ và $\sin\varphi = -\frac{1}{\sqrt2}$. Vậy $\varphi = -\frac{\pi}{4}$ và $\sin 2x - \cos 2x = \sqrt2 \sin\left(2x - \frac{\pi}{4}\right)$.

(c) $f(x) = 1 + \sqrt2\sin\left(2x - \frac{\pi}{4}\right)$ chạy từ $1 - \sqrt2$ đến $1 + \sqrt2$. Nó lớn nhất khi $2x - \frac{\pi}{4} = \frac{\pi}{2}$, chẳng hạn tại $x = \frac{3\pi}{8}$.
:::

::: solution exr:dha-rectangle
(a) Hai đỉnh phía trên là $(\pm\cos a, \sin a)$. Đáy là $2\cos a$ và chiều cao là $\sin a$, nên diện tích là $2\sin a \cos a = \sin 2a$. Nó lớn nhất, bằng 1, khi $2a = \frac{\pi}{2}$, tức là $a = \frac{\pi}{4}$. Khi đó đáy $\sqrt2$ gấp đôi chiều cao $\frac{\sqrt2}{2}$.

(b) Chu vi là $2 \cdot 2\cos a + 2\sin a$. Theo @thm:afm-harmonic, $2\sin a + 4\cos a = \sqrt{20}\sin(a + \varphi)$, nên giá trị lớn nhất là $\sqrt{20} = 2\sqrt5 \approx 4.47$. Nó đạt được tại giá trị $a$ có $\sin a = \frac{1}{\sqrt5}$ và $\cos a = \frac{2}{\sqrt5}$, giá trị này nằm trong khoảng cho phép.
:::

::: solution exr:dha-polygon-area
(a) Các bán kính tới các đỉnh cắt đa giác thành $n$ tam giác cân có hai cạnh bằng 1 và góc xen giữa bằng $\frac{2\pi}{n}$. Như ở phần mở đầu, mỗi tam giác có diện tích $\frac12\sin\frac{2\pi}{n}$.

(b) $n = 4$: $2\sin\frac{\pi}{2} = 2$. $n = 6$: $3\sin\frac{\pi}{3} = \frac{3\sqrt3}{2} \approx 2.60$. $n = 8$: $4\sin\frac{\pi}{4} = 2\sqrt2 \approx 2.83$. $n = 12$: $6\sin\frac{\pi}{6} = 3$. Các diện tích tăng dần về phía diện tích $\pi$ của hình tròn.
:::

::: solution exr:dha-double-tan
(a) $\tan 2a = \frac{2/5}{1 - 1/25} = \frac{2/5}{24/25} = \frac{5}{12}$ và $\tan 4a = \frac{10/12}{1 - 25/144} = \frac{5/6}{119/144} = \frac{120}{119}$.

(b) Theo @eq:afm-tan-difference, $\tan\left(4a - \frac{\pi}{4}\right) = \frac{\frac{120}{119} - 1}{1 + \frac{120}{119}} = \frac{1/119}{239/119} = \frac{1}{239}$.
:::

::: solution exr:dha-chord
(a) Bình phương của khoảng cách là $(1 - \cos x)^2 + \sin^2 x = 1 - 2\cos x + \cos^2 x + \sin^2 x = 2 - 2\cos x$. Theo @eq:dha-power, $2 - 2\cos x = 4\sin^2\frac{x}{2}$, và căn bậc hai của nó là $2\left|\sin\frac{x}{2}\right|$.

(b) Hai đỉnh kề nhau tạo một góc $36^\circ$ tại tâm, nên cạnh bằng $2\sin 18^\circ = \frac{\sqrt5 - 1}{2} \approx 0.618$.
:::

::: solution exr:dha-triples
(a) $5, 3$: $16, 30, 34$. $6, 5$: $11, 60, 61$. $7, 4$: $33, 56, 65$.

(b) $t = \frac{15/17}{1 + 8/17} = \frac{15}{25} = \frac35$. Quy tắc với $m = 5$ và $n = 3$ cho $16, 30, 34$, gấp đôi bộ ba 8, 15, 17.
:::

::: hint exr:dha-cos-product
Nhân tích với $\sin 20^\circ$ và dùng $2\sin x \cos x = \sin 2x$ ba lần.
:::

::: solution exr:dha-cos-product
Đặt $p = \cos 20^\circ \cos 40^\circ \cos 80^\circ$. Khi đó
$$ 8p\sin 20^\circ = 4\sin 40^\circ \cos 40^\circ \cos 80^\circ = 2\sin 80^\circ \cos 80^\circ = \sin 160^\circ = \sin 20^\circ . $$
Vì $\sin 20^\circ \ne 0$ nên $8p = 1$ và $p = \frac18$.
:::

::: hint exr:dha-three-sines
Khai triển $\sin\left(60^\circ - a\right)\sin\left(60^\circ + a\right)$ bằng công thức cộng. Nó là một hiệu hai bình phương.
:::

::: solution exr:dha-three-sines
(a) Theo @eq:afm-addition,
$$ \sin\left(60^\circ - a\right)\sin\left(60^\circ + a\right) = \sin^2 60^\circ \cos^2 a - \cos^2 60^\circ \sin^2 a = \frac34\left(1 - \sin^2 a\right) - \frac14 \sin^2 a = \frac34 - \sin^2 a . $$
Nhân với $\sin a$: tích bằng $\frac34\sin a - \sin^3 a = \frac14\left(3\sin a - 4\sin^3 a\right) = \frac14\sin 3a$.

(b) Với $a = 20^\circ$: $\sin 20^\circ \sin 40^\circ \sin 80^\circ = \frac14 \sin 60^\circ = \frac{\sqrt3}{8}$.
:::

::: hint exr:dha-cubic
Với (a), hãy tìm $3 \cdot 140^\circ$ và $3 \cdot 260^\circ$. Với (b), hãy viết $140^\circ = 200^\circ - 60^\circ$ và $260^\circ = 200^\circ + 60^\circ$.
:::

::: solution exr:dha-cubic
(a) $3 \cdot 140^\circ = 420^\circ = 360^\circ + 60^\circ$ và $3 \cdot 260^\circ = 780^\circ = 720^\circ + 60^\circ$. Vậy với mỗi góc $a$ trong ba góc, $\cos 3a = \frac12$, và $c = \cos a$ thỏa mãn $4c^3 - 3c = \frac12$, như ở @ex:dha-cubic.

(b) Theo công thức cộng,
$$ \cos 140^\circ + \cos 260^\circ = 2\cos 200^\circ \cos 60^\circ = \cos 200^\circ = -\cos 20^\circ , $$
vì $\cos(x + 180^\circ) = -\cos x$.
:::

::: hint exr:dha-golden-again
Ở câu (b), tổng của hai phương trình là $c + d = 2c^2 - 2d^2 = 2(c - d)(c + d)$. Cả $c$ và $d$ đều dương.
:::

::: solution exr:dha-golden-again
(a) $\cos 72^\circ = 2\cos^2 36^\circ - 1$ theo @eq:dha-double. Ngoài ra $\cos 144^\circ = 2\cos^2 72^\circ - 1$, và $\cos 144^\circ = \cos\left(180^\circ - 36^\circ\right) = -c$. Vậy $-c = 2d^2 - 1$ và $c = 1 - 2d^2$.

(b) Cộng lại ta được $c + d = 2c^2 - 2d^2 = 2(c - d)(c + d)$. Số $c + d$ dương, nên ta có thể chia cho nó: $1 = 2(c - d)$ và $c - d = \frac12$.

(c) Thay $d = c - \frac12$ vào $d = 2c^2 - 1$: $2c^2 - c - \frac12 = 0$, nên $4c^2 - 2c - 1 = 0$. Nghiệm dương là $c = \frac{1 + \sqrt5}{4}$, và khi đó $d = \frac{\sqrt5 - 1}{4}$.
:::

::: hint exr:dha-nested-roots
Với (a), hãy dùng $2\cos^2\frac{x}{2} = 1 + \cos x$, và dấu của $\cos\frac{x}{2}$ khi $0 \le \frac{x}{2} \le \frac{\pi}{2}$.
:::

::: solution exr:dha-nested-roots
(a) $4\cos^2\frac{x}{2} = 2 + 2\cos x$, và $\cos\frac{x}{2} \ge 0$ vì $0 \le \frac{x}{2} \le \frac{\pi}{2}$.

(b) Với $x = \frac{\pi}{4}$: $2\cos\frac{\pi}{8} = \sqrt{2 + 2\cos\frac{\pi}{4}} = \sqrt{2 + \sqrt2}$. Với $x = \frac{\pi}{8}$: $2\cos\frac{\pi}{16} = \sqrt{2 + 2\cos\frac{\pi}{8}} = \sqrt{2 + \sqrt{2 + \sqrt2}}$.

(c) Với $k = 3$, nửa chu vi là $8\sin\frac{\pi}{8} \approx 3.0615$. Với $k = 4$, nó là $16\sin\frac{\pi}{16} \approx 3.1214$. Cả hai đều nhỏ hơn $\pi \approx 3.1416$, và số thứ hai gần hơn.
:::

::: hint exr:dha-viete
Với (a), hãy dùng quy nạp theo $n$ và $\sin y = 2\sin\frac{y}{2}\cos\frac{y}{2}$ với $y = \frac{x}{2^n}$. Với (b), các côsin là $\cos\frac{\pi}{4}$, $\cos\frac{\pi}{8}$, và cứ thế tiếp tục.
:::

::: solution exr:dha-viete
(a) Với $n = 1$, công thức là $\sin x = 2\sin\frac{x}{2}\cos\frac{x}{2}$. Nếu nó đúng với $n$, hãy viết $\sin\frac{x}{2^n} = 2\sin\frac{x}{2^{n + 1}}\cos\frac{x}{2^{n + 1}}$. Điều này cho công thức với $n + 1$.

(b) Với $x = \frac{\pi}{2}$, vế trái bằng 1, và các côsin là $\cos\frac{\pi}{4}, \ldots, \cos\frac{\pi}{2^{n + 1}}$. Theo câu (b) của @exr:dha-nested-roots, đây là các thừa số của tích. Vậy tích của $n$ thừa số đầu tiên là $\frac{1}{2^n \sin\frac{\pi}{2^{n + 1}}}$. Theo câu (c) của @exr:dha-nested-roots với $k = n + 1$, số $2^{n + 1}\sin\frac{\pi}{2^{n + 1}}$ là nửa chu vi của một đa giác nội tiếp đường tròn đơn vị có $2^{n + 1}$ cạnh. Nó càng ngày càng gần $\pi$. Vậy $2^n\sin\frac{\pi}{2^{n + 1}}$ càng gần $\frac{\pi}{2}$, và tích càng gần $\frac{2}{\pi}$.

(c) Các thừa số xấp xỉ $0.70711$, $0.92388$, $0.98079$ và $0.99518$, và tích của chúng xấp xỉ $0.6376$. So sánh với $\frac{2}{\pi} \approx 0.6366$.
:::
