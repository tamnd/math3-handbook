---
title: Lời giải
source: content/S24-precalculus/09-secant-slopes/solutions.md
source_hash: "249d374f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sec-average-rate
1. Giữa 1 và 3: $\frac{27 - 1}{2} = 13$. Giữa $-1$ và 1: $\frac{1 - (-1)}{2} = 1$.
2. Các điểm là $(1, 1)$ và $\left(4, \frac14\right)$, nên hệ số góc là $\frac{1/4 - 1}{3} = -\frac14$. Đường thẳng là $y = 1 - \frac14(x - 1)$, tức là $y = \frac{5 - x}{4}$.
3. $\frac{30\,000 - 24\,000}{2020 - 2005} = \frac{6000}{15} = 400$ người mỗi năm.
4. $\frac{(a + h)^2 - a^2}{h} = \frac{2ah + h^2}{h} = 2a + h$.
:::

::: answer chk:sec-shrinking
1. Hệ số góc của cát tuyến là $6 + h$: bảng cho $6.1$, $5.9$, $6.01$ và $5.99$, gợi ý số 6. Với các bước $h_n \to 0$, $6 + h_n \to 6$, nên hệ số góc là $6 = 2 \cdot 3$.
2. $\frac{5(2 + h)^2 - 20}{h} = \frac{20h + 5h^2}{h} = 20 + 5h$, dần tới 20. Hòn đá rơi với vận tốc 20 mét trên giây.
3. Hệ số góc là $-4$, và tiếp tuyến là $y = 4 - 4(x + 2)$, tức là $y = -4x - 4$.
4. Tại $(2, 0)$ hệ số góc các cát tuyến là $\frac{|h|}{h} = \pm 1$, như với $|x|$ tại 0, nên không có hệ số góc. Tại $(5, 3)$, với $|h| < 3$ số $5 + h - 2$ dương và mọi hệ số góc của cát tuyến đều bằng 1. Hệ số góc là 1.
:::

::: answer chk:sec-powers
1. Hệ số góc của $x^5$ là $5a^4$: bằng 5 tại $a = -1$, và bằng 80 tại $a = 2$.
2. Hệ số góc là $3a^2 - 4a$, bằng 4 tại $a = 2$. Điểm là $(2, 4)$, và tiếp tuyến là $y = 4 + 4(x - 2) = 4x - 4$.
3. $-\frac{1}{2^2} = -\frac14$, và $\frac{1}{2\sqrt9} = \frac16$.
4. Hệ số góc là $3a^2 - 12$, bằng 0 khi $a = \pm 2$. Các tiếp tuyến nằm ngang tại $(2, -16)$ và $(-2, 16)$.
:::

::: answer chk:sec-exp-sin
1. $e^2 \approx 7.389$, và $e^{\ln 5} = 5$.
2. $\ln 3 \approx 1.099$. Với cơ số $\frac12$, hệ số góc là $\ln\frac12 = -\ln 2 \approx -0.693$: đồ thị đi xuống.
3. Hệ số góc của $\sin$ tại $\pi$ là $\cos\pi = -1$, nên tiếp tuyến là $y = -(x - \pi) = \pi - x$. Hệ số góc của $\cos$ tại $\frac{\pi}{2}$ là $-\sin\frac{\pi}{2} = -1$, nên tiếp tuyến là $y = \frac{\pi}{2} - x$.
4. Hệ số góc $-\sin a = -1$ khi $\sin a = 1$, tức là chỉ tại $a = \frac{\pi}{2}$, điểm $\left(\frac{\pi}{2}, 0\right)$.
:::

::: answer chk:sec-slope-function
1. $20x^4 - 2x$; $3e^x - \sin x$; $(\ln 10)\, 10^x \approx 2.303 \cdot 10^x$.
2. Hàm hệ số góc dương ở bên trái 2, cắt qua 0 tại $x = 2$, và âm ở bên phải 2.
3. Hàm hệ số góc là $3x^2 - 12 = 3(x - 2)(x + 2)$. Nó dương khi $x < -2$, âm giữa $-2$ và 2, và dương khi $x > 2$. Vậy có một đỉnh tại $(-2, 16)$ và một đáy tại $(2, -16)$.
4. $x^4 \ge 0 = f(0)$ với mọi $x$, nên gốc tọa độ là một đáy.
:::

## Bài tập

::: solution exr:sec-rates
(a) $f(0) = 0$ và $f(2) = -4$ cho $\frac{-4}{2} = -2$. $f(1) = -3$ và $f(4) = 0$ cho $\frac{3}{3} = 1$. (b) $\frac{3 - 1}{8} = \frac14$. (c) $\frac{1 - 0}{\pi/2} = \frac{2}{\pi} \approx 0.637$.
:::

::: solution exr:sec-units
Chặng thứ nhất là 6 km trong $\frac16$ giờ, nên 36 km/h. Chặng thứ hai là 15 km trong $\frac14$ giờ, nên 60 km/h. Chặng thứ ba là 9 km trong $\frac14$ giờ, nên 36 km/h. Cả chuyến đi là 30 km trong $\frac23$ giờ, nên 45 km/h.
:::

::: solution exr:sec-cube-table
$(1 + h)^3 - 1 = 3h + 3h^2 + h^3$, và chia cho $h$ được $3 + 3h + h^2$. Bảng cho $3.31$ và $2.71$ với $h = \pm 0.1$, và $3.0301$ và $2.9701$ với $h = \pm 0.01$. Với các bước $h_n \to 0$, các hệ số góc dần tới 3.
:::

::: solution exr:sec-polys
Hệ số góc là $6a^2 - 5$: bằng $-5$ tại 0, $1$ tại 1, và $19$ tại 2. Vì $f(1) = -2$, tiếp tuyến tại $x = 1$ là $y = -2 + (x - 1) = x - 3$.
:::

::: solution exr:sec-train
60 km đầu mất $\frac{60}{80} = 0.75$ giờ và 60 km tiếp theo mất $0.5$ giờ. Vận tốc trung bình là $\frac{120}{1.25} = 96$ km/h. Đoàn tàu chạy lâu hơn ở vận tốc thấp hơn, nên vận tốc thấp hơn có trọng số lớn hơn, như trong @pit:sec-average-of-rates.
:::

::: solution exr:sec-reciprocal-square
$$ \frac{1}{h}\left(\frac{1}{(a + h)^2} - \frac{1}{a^2}\right) = \frac{a^2 - (a + h)^2}{h\,a^2 (a + h)^2} = -\frac{2a + h}{a^2 (a + h)^2}. $$
Với các bước $h_n \to 0$, tử số dần tới $2a$ và mẫu số dần tới $a^4 \ne 0$, nên hệ số góc là $-\frac{2a}{a^4} = -\frac{2}{a^3}$. Đây là $n a^{n-1}$ với $n = -2$.
:::

::: solution exr:sec-root-tangent
Hệ số góc là $\frac{1}{2\sqrt4} = \frac14$, và tiếp tuyến là $y = 2 + \frac14(x - 4)$. Tại $x = 4.1$ nó cho $2.025$, trong khi $\sqrt{4.1} = 2.024\,85\ldots$ Sai số nhỏ hơn $0.000\,2$.
:::

::: solution exr:sec-e-tangent
Tại $(0, 1)$ hệ số góc là 1, và tiếp tuyến là $y = 1 + x$. Tại $(1, e)$ hệ số góc là $e$, và tiếp tuyến là $y = e + e(x - 1) = ex$, đi qua $(0, 0)$.
:::

::: solution exr:sec-sin-cos
Hàm hệ số góc là $\cos x - \sin x$. Nó bằng 0 khi $\tan x = 1$, tức là tại $x = \frac{\pi}{4}$ và $x = \frac{5\pi}{4}$. Nó dương trên $\left[0, \frac{\pi}{4}\right)$, âm giữa hai không điểm (tại $\pi$ nó bằng $-1$), và dương sau $\frac{5\pi}{4}$. Vậy $f$ có một đỉnh tại $\frac{\pi}{4}$, với $f = \sqrt2$, và một đáy tại $\frac{5\pi}{4}$, với $f = -\sqrt2$.
:::

::: solution exr:sec-sketch
(a) Hàm hệ số góc bằng $-1$ khi $x < 0$ và bằng $1$ khi $x > 0$, hai tia nằm ngang với một chỗ đứt tại 0. (b) Nó là $\frac{1}{2\sqrt x}$: lớn ở gần 0, rồi giảm dần về phía 0, luôn dương. (c) Nó dương và gần như không đổi khi con đường đi lên, giảm về 0 tại $x = 3$, rồi ngày càng âm hơn.
:::

::: solution exr:sec-chord-midpoint
$\frac{b^2 - a^2}{b - a} = a + b$, và hệ số góc tại $\frac{a + b}{2}$ là $2 \cdot \frac{a + b}{2} = a + b$. Với $px^2 + qx + r$, hệ số góc của cát tuyến là $\frac{p(b^2 - a^2) + q(b - a)}{b - a} = p(a + b) + q$, và hệ số góc tại trung điểm là $2p \cdot \frac{a + b}{2} + q$, cùng một số.
:::

::: solution exr:sec-ball
Hàm hệ số góc là $20 - 10t$. Tại $t = 1$ quả bóng đi lên với vận tốc 10 m/s, và tại $t = 3$ nó rơi xuống với vận tốc 10 m/s. Hệ số góc bằng 0 tại $t = 2$, nơi parabol có đỉnh, nên độ cao lớn nhất là $40 - 20 = 20$ mét. Quả bóng chạm đất khi $20t - 5t^2 = 0$, tại $t = 4$, khi đang rơi với vận tốc 20 m/s.
:::

::: solution exr:sec-symmetric
$\frac{f(a + h) - f(a - h)}{2h} = \frac12\left(\frac{f(a + h) - f(a)}{h} + \frac{f(a - h) - f(a)}{-h}\right)$. Với $x^2$ nó bằng $\frac{4ah}{2h} = 2a$, chính xác với mọi $h$. Với $x^3$ nó bằng $\frac{6a^2 h + 2h^3}{2h} = 3a^2 + h^2$. Với $2^x$ tại 0, bảng cho $\frac{0.7177 + 0.6697}{2} = 0.6937$ và $\frac{0.6956 + 0.6908}{2} = 0.6932$. Các giá trị chính xác là $0.693\,70$ và $0.693\,153$, với sai số $0.000\,6$ và $0.000\,006$, nhỏ hơn nhiều so với sai số của các hệ số góc một phía.
:::

::: hint exr:sec-factor
Nhân vế phải ra: mọi số hạng trừ $b^n$ và $-a^n$ triệt tiêu nhau từng cặp. Với $b = a + h$, hệ số góc của cát tuyến là một tổng của $n$ số hạng.
:::

::: solution exr:sec-factor
Khi nhân ra, $b \cdot b^{n-1-j} a^j$ và $a \cdot b^{n-j} a^{j-1}$ triệt tiêu nhau với $j = 1, \dots, n - 1$, và còn lại $b^n - a^n$. Với $b = a + h$, hệ số góc của cát tuyến là $\sum_{j=0}^{n-1} (a + h)^{n-1-j} a^j$. Với các bước $h_k \to 0$, mỗi số hạng trong $n$ số hạng dần tới $a^{n-1}$ theo quy tắc tích, nên tổng dần tới $n a^{n-1}$. Với $0 < a < b$, mỗi số hạng $b^{n-1-j} a^j$ nằm giữa $a^{n-1}$ và $b^{n-1}$, và với $n \ge 2$ số hạng đầu $b^{n-1}$ lớn hơn $a^{n-1}$, còn số hạng cuối $a^{n-1}$ nhỏ hơn $b^{n-1}$. Cộng $n$ số hạng lại được hai bất đẳng thức chặt.
:::

::: hint exr:sec-tan
Viết $\tan(a + h) - \tan a$ thành một phân số, và dùng công thức hiệu cho sin ở tử số.
:::

::: solution exr:sec-tan
$$ \tan(a + h) - \tan a = \frac{\sin(a + h)\cos a - \cos(a + h)\sin a}{\cos(a + h)\cos a} = \frac{\sin h}{\cos(a + h)\cos a}. $$
Vậy hệ số góc của cát tuyến là $\frac{\sin h}{h} \cdot \frac{1}{\cos(a + h)\cos a}$. Với các bước $h_n \to 0$, thừa số thứ nhất dần tới 1 theo @lem:sec-sin-zero, và $\cos(a + h_n) \to \cos a \ne 0$ theo @prop:sql-inside. Hệ số góc là $\frac{1}{\cos^2 a}$, và tại gốc tọa độ nó bằng 1.
:::

::: hint exr:sec-hyperbola-triangle
Tiếp tuyến là $y = \frac1a - \frac{1}{a^2}(x - a)$. Tìm các giao điểm của nó với hai trục.
:::

::: solution exr:sec-hyperbola-triangle
Tiếp tuyến là $y = \frac{2}{a} - \frac{x}{a^2}$. Nó cắt trục $x$ tại $(2a, 0)$ và trục $y$ tại $\left(0, \frac2a\right)$. Tam giác có diện tích $\frac12 \cdot 2a \cdot \frac2a = 2$. Trung điểm của hai điểm này là $\left(a, \frac1a\right)$, chính là tiếp điểm.
:::

::: hint exr:sec-fermat
Thương là $10 - 2x - e$. Với chiếc lon, dùng @thm:sec-power, @prop:sec-reciprocal và @prop:sec-sum-rule.
:::

::: solution exr:sec-fermat
$\frac{(x + e)(10 - x - e) - x(10 - x)}{e} = \frac{10e - 2xe - e^2}{e} = 10 - 2x - e$. Thay $e = 0$ được $10 - 2x = 0$, nên $x = 5$ và tích bằng 25. Với chiếc lon, hàm hệ số góc là $4\pi r - \frac{2000}{r^2}$, bằng 0 khi $r^3 = \frac{500}{\pi}$, tức là $r \approx 5.42$ cm. Khi đó chiều cao là $\frac{1000}{\pi r^2} \approx 10.84$ cm $= 2r$, và $S \approx 553.6$ cm$^2$, như trong @ex:ieq-can.
:::

::: hint exr:sec-cube-root
Đặt $u = \sqrt[3]{a + h}$ và $v = \sqrt[3]{a}$. Khi đó $h = u^3 - v^3 = (u - v)(u^2 + uv + v^2)$, và $u^2 + uv + v^2 = \left(u + \frac{v}{2}\right)^2 + \frac{3v^2}{4} \ge \frac{3v^2}{4}$.
:::

::: solution exr:sec-cube-root
Với gợi ý, hệ số góc của cát tuyến là $\frac{u - v}{h} = \frac{1}{u^2 + uv + v^2}$, và $|u - v| = \frac{|h|}{u^2 + uv + v^2} \le \frac{4|h|}{3v^2}$. Với các bước $h_n \to 0$ và $a \ne 0$, định lý kẹp cho $u_n \to v$. Mẫu số dần tới $3v^2 > 0$, nên hệ số góc là $\frac{1}{3v^2} = \frac{1}{3\sqrt[3]{a^2}}$. Đây là $n a^{n-1}$ với $n = \frac13$. Tại gốc tọa độ, hệ số góc của cát tuyến là $\frac{\sqrt[3]{h}}{h} = \frac{1}{\sqrt[3]{h^2}}$, tăng không giới hạn, nên không có hệ số góc: tiếp tuyến là trục $y$ thẳng đứng.
:::

::: hint exr:sec-product
Cộng và trừ $f(a + h)\,g(a)$ ở tử số của hệ số góc cát tuyến của $fg$. Với khẳng định thứ nhất, viết $f(a + h_n) - f(a)$ thành $h_n$ nhân với một hệ số góc của cát tuyến.
:::

::: solution exr:sec-product
$f(a + h_n) - f(a) = h_n \cdot \frac{f(a + h_n) - f(a)}{h_n} \to 0 \cdot p = 0$. Khi đó
$$ \frac{f(a + h)g(a + h) - f(a)g(a)}{h} = f(a + h)\,\frac{g(a + h) - g(a)}{h} + g(a)\,\frac{f(a + h) - f(a)}{h}, $$
và với các bước $h_n \to 0$, các quy tắc cho $f(a)\,q + g(a)\,p$. Hàm hệ số góc của $x \sin x$ là $\sin x + x\cos x$, và của $x e^x$ là $e^x + x e^x = (1 + x)e^x$. Hàm này chỉ bằng 0 tại $x = -1$, âm ở bên trái và dương ở bên phải, nên $x e^x$ có một đáy tại $\left(-1, -\frac1e\right)$.
:::
