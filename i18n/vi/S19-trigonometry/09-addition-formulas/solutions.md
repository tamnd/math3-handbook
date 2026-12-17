---
title: "Lời giải"
source: content/S19-trigonometry/09-addition-formulas/solutions.md
source_hash: "e7432df1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:afm-difference
1. $\cos 15^\circ = \cos 60^\circ \cos 45^\circ + \sin 60^\circ \sin 45^\circ = \frac12 \cdot \frac{\sqrt2}{2} + \frac{\sqrt3}{2} \cdot \frac{\sqrt2}{2} = \frac{\sqrt2 + \sqrt6}{4}$, cùng giá trị như trước.
2. $\cos(x - \pi) = \cos x \cos\pi + \sin x \sin\pi = -\cos x$, vì $\cos\pi = -1$ và $\sin\pi = 0$.
3. Vế trái là $\cos 60^\circ = 0.5$. Vế phải xấp xỉ $(-0.1736)(0.7660) + (0.9848)(0.6428) \approx -0.1330 + 0.6330 = 0.5000$.
:::

::: answer chk:afm-sum
1. $\cos 75^\circ = \cos 45^\circ \cos 30^\circ - \sin 45^\circ \sin 30^\circ = \frac{\sqrt6 - \sqrt2}{4}$, và $\sin 15^\circ = \sin 45^\circ \cos 30^\circ - \cos 45^\circ \sin 30^\circ = \frac{\sqrt6 - \sqrt2}{4}$.
2. Biểu thức thứ nhất là $\sin 60^\circ = \frac{\sqrt3}{2}$, và biểu thức thứ hai là $\cos 60^\circ = \frac12$.
3. $\sin\left(x + \frac{\pi}{2}\right) = \sin x \cdot 0 + \cos x \cdot 1 = \cos x$, và $\cos(x + \pi) = \cos x \cdot (-1) - \sin x \cdot 0 = -\cos x$.
:::

::: answer chk:afm-tangent
1. $\tan 75^\circ = \frac{1 + \frac{1}{\sqrt3}}{1 - \frac{1}{\sqrt3}} = \frac{\sqrt3 + 1}{\sqrt3 - 1} = \frac{(\sqrt3 + 1)^2}{2} = 2 + \sqrt3$.
2. $\tan(a + b) = \frac{2 + 3}{1 - 6} = -1$. Với $a$ và $b$ nhọn, $0^\circ < a + b < 180^\circ$, và góc duy nhất như vậy có tang bằng $-1$ là $135^\circ$.
3. Các hệ số góc là 2 và $-3$, nên $\tan\varphi = \left| \frac{2 + 3}{1 - 6} \right| = 1$ và $\varphi = 45^\circ$.
:::

::: answer chk:afm-one-wave
1. $R = \sqrt2$, $\cos\varphi = \frac{1}{\sqrt2}$ và $\sin\varphi = -\frac{1}{\sqrt2}$, nên $\varphi = -\frac{\pi}{4}$ và $\sin x - \cos x = \sqrt2 \sin\left(x - \frac{\pi}{4}\right)$.
2. $R = \sqrt{25 + 144} = 13$. Giá trị lớn nhất là 13 và giá trị nhỏ nhất là $-13$.
3. $a = -\sqrt3$, $b = 1$ và $R = 2$. Khi đó $\cos\varphi = -\frac{\sqrt3}{2}$ và $\sin\varphi = \frac12$, nên $\varphi = \frac{5\pi}{6}$ và $\cos x - \sqrt3 \sin x = 2\sin\left(x + \frac{5\pi}{6}\right)$.
:::

## Bài tập

::: solution exr:afm-exact
(a) $\sin 105^\circ = \sin 60^\circ \cos 45^\circ + \cos 60^\circ \sin 45^\circ = \frac{\sqrt6 + \sqrt2}{4}$.

(b) $\cos 105^\circ = \cos 60^\circ \cos 45^\circ - \sin 60^\circ \sin 45^\circ = \frac{\sqrt2 - \sqrt6}{4}$.

(c) $\tan 105^\circ = \frac{\sqrt6 + \sqrt2}{\sqrt2 - \sqrt6} = -\frac{(\sqrt6 + \sqrt2)^2}{6 - 2} = -\frac{8 + 4\sqrt3}{4} = -2 - \sqrt3$.

(d) $\sin 165^\circ = \sin 135^\circ \cos 30^\circ + \cos 135^\circ \sin 30^\circ = \frac{\sqrt2}{2} \cdot \frac{\sqrt3}{2} - \frac{\sqrt2}{2} \cdot \frac12 = \frac{\sqrt6 - \sqrt2}{4}$.
:::

::: solution exr:afm-one-term
(a) $\sin(3x + x) = \sin 4x$. (b) $\cos(5x - 2x) = \cos 3x$. (c) $\sin(70^\circ - 25^\circ) = \sin 45^\circ = \frac{\sqrt2}{2}$. (d) $\cos\left(x + \frac{\pi}{3}\right)$.
:::

::: solution exr:afm-reduce
(a) $\sin\pi \cos x - \cos\pi \sin x = 0 + \sin x$. (b) $\cos\pi \cos x + \sin\pi \sin x = -\cos x$. (c) $\sin\frac{3\pi}{2} \cos x + \cos\frac{3\pi}{2} \sin x = -\cos x$, vì góc $\frac{3\pi}{2}$ ứng với điểm $(0, -1)$. (d) Theo các công thức cho $\sin(x + \pi)$ và $\cos(x + \pi)$, $\tan(\pi + x) = \frac{-\sin x}{-\cos x} = \tan x$.
:::

::: solution exr:afm-quadrants
Trong góc phần tư thứ hai côsin âm, nên $\cos a = -\frac35$. Trong góc phần tư thứ ba sin âm, nên $\sin b = -\frac{12}{13}$. Khi đó
$$ \sin(a + b) = \frac45 \cdot \left(-\frac{5}{13}\right) + \left(-\frac35\right)\left(-\frac{12}{13}\right) = \frac{16}{65} , \qquad \cos(a - b) = \left(-\frac35\right)\left(-\frac{5}{13}\right) + \frac45 \cdot \left(-\frac{12}{13}\right) = -\frac{33}{65} . $$
:::

::: solution exr:afm-half-third
$\tan(a + b) = \frac{\frac12 + \frac13}{1 - \frac16} = 1$. Vì $0^\circ < a + b < 180^\circ$, và $45^\circ$ là góc duy nhất trong khoảng này có tang bằng 1, nên $a + b = 45^\circ$.
:::

::: solution exr:afm-harmonic-basic
(a) $R = 2$, $\cos\varphi = \frac12$ và $\sin\varphi = \frac{\sqrt3}{2}$, nên $\sin x + \sqrt3 \cos x = 2\sin\left(x + \frac{\pi}{3}\right)$.

(b) $R = 2\sqrt2$, $\cos\varphi = \frac{1}{\sqrt2}$ và $\sin\varphi = -\frac{1}{\sqrt2}$, nên $2\sin x - 2\cos x = 2\sqrt2 \sin\left(x - \frac{\pi}{4}\right)$.

(c) $R = 10$, $\cos\varphi = 0.6$ và $\sin\varphi = 0.8$. Góc trong góc phần tư thứ nhất có $\cos\varphi = 0.6$ là $\varphi \approx 0.93$, nên $6\sin x + 8\cos x \approx 10\sin(x + 0.93)$.
:::

::: solution exr:afm-prove
(a) Cộng các công thức cho $\sin(a + b)$ và $\sin(a - b)$. Các số hạng $\pm\cos a \sin b$ triệt tiêu nhau.

(b) Tích là $(\cos a \cos b)^2 - (\sin a \sin b)^2 = \cos^2 a\left(1 - \sin^2 b\right) - \left(1 - \cos^2 a\right)\sin^2 b = \cos^2 a - \sin^2 b$.

(c) Tích là $(\sin a \cos b)^2 - (\cos a \sin b)^2 = \sin^2 a\left(1 - \sin^2 b\right) - \left(1 - \sin^2 a\right)\sin^2 b = \sin^2 a - \sin^2 b$.
:::

::: solution exr:afm-products
(a) $\cos(a - b) + \cos(a + b) = 2\cos a \cos b$ và $\cos(a - b) - \cos(a + b) = 2\sin a \sin b$. Chia cho 2.

(b) $\cos 75^\circ \cos 15^\circ = \frac12(\cos 60^\circ + \cos 90^\circ) = \frac14$, và $\sin 75^\circ \sin 15^\circ = \frac12(\cos 60^\circ - \cos 90^\circ) = \frac14$.
:::

::: solution exr:afm-line-angles
(a) Các hệ số góc là 2 và $-\frac13$. Khi đó $\tan\varphi = \left| \frac{2 + \frac13}{1 - \frac23} \right| = 7$, nên $\varphi \approx 81.9^\circ$.

(b) Một hệ số góc $m$ thỏa mãn khi $\left| \frac{m - 2}{1 + 2m} \right| = 1$. Từ $m - 2 = 1 + 2m$ ta được $m = -3$, và từ $m - 2 = -(1 + 2m)$ ta được $m = \frac13$. Hai đường thẳng là $y = -3x$ và $y = \frac13 x$.
:::

::: solution exr:afm-range
(a) $R = \sqrt{4 + 1} = \sqrt5$. Giá trị lớn nhất là $\sqrt5$ và giá trị nhỏ nhất là $-\sqrt5$.

(b) $\cos\left(x + \frac{\pi}{3}\right) = \frac12 \cos x - \frac{\sqrt3}{2} \sin x$, nên biểu thức bằng $\left(1 - \frac{\sqrt3}{2}\right)\sin x + \frac12 \cos x$. Khi đó $R^2 = 1 - \sqrt3 + \frac34 + \frac14 = 2 - \sqrt3$. Các giá trị chạy từ $-\sqrt{2 - \sqrt3}$ đến $\sqrt{2 - \sqrt3} \approx 0.518$.
:::

::: solution exr:afm-triangle
(a) $C = 180^\circ - (A + B)$, nên theo @exr:afm-reduce (a), $\sin C = \sin(A + B) = \sin A \cos B + \cos A \sin B$.

(b) $C = 75^\circ$. Theo (a), $\sin C = \frac{\sqrt2}{2} \cdot \frac12 + \frac{\sqrt2}{2} \cdot \frac{\sqrt3}{2} = \frac{\sqrt2 + \sqrt6}{4}$. Tương tự, $\cos C = -\cos(A + B) = -\frac{\sqrt2}{4} + \frac{\sqrt6}{4} = \frac{\sqrt6 - \sqrt2}{4}$.
:::

::: solution exr:afm-cos-picture
$OQ = 1$ tạo với trục $x$ góc $a + b$, nên khoảng cách theo phương nằm ngang từ $O$ đến $Q$ là $\cos(a + b)$. Mặt khác, $R$ cách $O$ một khoảng $OP\cos a = \cos a \cos b$. Đoạn thẳng $PQ = \sin b$ đi lên và sang trái, tạo với phương thẳng đứng góc $a$, nên $Q$ nằm bên trái $P$ một khoảng $\sin b \sin a$. Vậy $\cos(a + b) = \cos a \cos b - \sin a \sin b$.
:::

::: solution exr:afm-equal-waves
$\sin\left(t + \frac{2\pi}{3}\right) = -\frac12 \sin t + \frac{\sqrt3}{2}\cos t$. Tổng là $\frac12 \sin t + \frac{\sqrt3}{2}\cos t = \sin t \cos\frac{\pi}{3} + \cos t \sin\frac{\pi}{3} = \sin\left(t + \frac{\pi}{3}\right)$. Biên độ của nó là 1, còn biên độ của $2\sin t$ là 2. Tổng của hai sóng bằng nhau phụ thuộc vào độ dời giữa chúng.
:::

::: solution exr:afm-two-forms
Cách thứ nhất: vế trái là $\left(\frac{\sqrt3}{2}\sin x + \frac12 \cos x\right) + \left(\frac12 \cos x + \frac{\sqrt3}{2}\sin x\right) = \sqrt3 \sin x + \cos x$, và theo @thm:afm-harmonic, biểu thức này bằng $2\sin\left(x + \frac{\pi}{6}\right)$.

Cách thứ hai: côsin là hàm số chẵn, nên $\cos\left(x - \frac{\pi}{3}\right) = \cos\left(\frac{\pi}{3} - x\right) = \cos\left(\frac{\pi}{2} - \left(x + \frac{\pi}{6}\right)\right) = \sin\left(x + \frac{\pi}{6}\right)$. Vậy hai số hạng ở vế trái bằng nhau.
:::

::: solution exr:afm-solve-sum
Vế trái là $\sin\left(x + \frac{\pi}{5}\right)$. Với $0 \le x \le \frac{\pi}{2}$, góc $x + \frac{\pi}{5}$ nằm giữa $\frac{\pi}{5}$ và $\frac{7\pi}{10}$, và trong khoảng đó sin bằng 1 chỉ tại $\frac{\pi}{2}$. Vậy $x = \frac{\pi}{2} - \frac{\pi}{5} = \frac{3\pi}{10}$.
:::

::: hint exr:afm-tan-triangle
Viết $c = \pi - (a + b)$, khi đó $\tan c = -\tan(a + b)$.
:::

::: solution exr:afm-tan-triangle
Vì $c \ne \frac{\pi}{2}$, $\cos(a + b) = -\cos c \ne 0$, nên $\tan(a + b)$ tồn tại, và $\tan c = \tan(\pi - (a + b)) = -\tan(a + b)$. Theo @thm:afm-tangent,
$$ \tan c = -\frac{\tan a + \tan b}{1 - \tan a \tan b} , $$
và mẫu số khác 0. Nhân hai vế với mẫu số: $\tan c - \tan a \tan b \tan c = -\tan a - \tan b$. Đây chính là quy tắc cần chứng minh. Với tam giác đều, cả hai vế đều bằng $3\sqrt3$.
:::

::: hint exr:afm-three-squares
Cho các hình vuông có cạnh bằng 1. Tìm $\tan a$, $\tan b$ và $\tan c$, rồi dùng @exr:afm-half-third.
:::

::: solution exr:afm-three-squares
Các góc trên bên phải là $(1, 1)$, $(2, 1)$ và $(3, 1)$, nên $\tan a = 1$, $\tan b = \frac12$ và $\tan c = \frac13$. Do đó $a = 45^\circ$, và theo @exr:afm-half-third, $b + c = 45^\circ$. Vậy $a + b + c = 90^\circ$.
:::

::: hint exr:afm-turn-formula
Phép quay giữ nguyên khoảng cách $r$ và cộng thêm $\varphi$ vào góc $\theta$.
:::

::: solution exr:afm-turn-formula
(a) Phép quay biến $(r\cos\theta, r\sin\theta)$ thành $(r\cos(\theta + \varphi), r\sin(\theta + \varphi))$. Theo @thm:afm-addition, $r\cos(\theta + \varphi) = r\cos\theta \cos\varphi - r\sin\theta \sin\varphi = x\cos\varphi - y\sin\varphi$, và $r\sin(\theta + \varphi) = r\sin\theta \cos\varphi + r\cos\theta \sin\varphi = y\cos\varphi + x\sin\varphi$.

(b) $\left(2 \cdot \frac12 - 1 \cdot \frac{\sqrt3}{2}, \; 2 \cdot \frac{\sqrt3}{2} + 1 \cdot \frac12\right) = \left(1 - \frac{\sqrt3}{2}, \; \sqrt3 + \frac12\right) \approx (0.134, 2.232)$. Kiểm tra: khoảng cách từ điểm này đến gốc tọa độ là $\sqrt5$, giống như với $(2, 1)$.

(c) Với $\varphi = 90^\circ$, $\cos\varphi = 0$ và $\sin\varphi = 1$, nên $(x, y)$ biến thành $(-y, x)$.
:::

::: hint exr:afm-three-phase
Khai triển số hạng thứ hai và thứ ba bằng các công thức cộng, rồi nhóm các số hạng chứa $\sin x$ và các số hạng chứa $\cos x$.
:::

::: solution exr:afm-three-phase
Vế trái bằng
$$ \sin x\left(1 + \cos\tfrac{2\pi}{3} + \cos\tfrac{4\pi}{3}\right) + \cos x\left(\sin\tfrac{2\pi}{3} + \sin\tfrac{4\pi}{3}\right) . $$
Ở đây $\cos\frac{2\pi}{3} = \cos\frac{4\pi}{3} = -\frac12$, $\sin\frac{2\pi}{3} = \frac{\sqrt3}{2}$ và $\sin\frac{4\pi}{3} = -\frac{\sqrt3}{2}$. Cả hai biểu thức trong ngoặc đều bằng 0.
:::

::: hint exr:afm-regiomontanus
Người xem nhìn mép trên dưới góc $\beta$ với $\tan\beta = \frac{3}{d}$, và nhìn mép dưới dưới góc $\alpha$ với $\tan\alpha = \frac{2}{d}$. Khi đó $\varphi = \beta - \alpha$.
:::

::: solution exr:afm-regiomontanus
(a) Theo gợi ý và @eq:afm-tan-difference,
$$ \tan\varphi = \frac{\frac3d - \frac2d}{1 + \frac{6}{d^2}} = \frac{\frac1d}{\frac{d^2 + 6}{d^2}} = \frac{d}{d^2 + 6} . $$
(b) $\left(d - \sqrt6\right)^2 \ge 0$ cho $d^2 + 6 \ge 2\sqrt6\, d$, và dấu bằng chỉ xảy ra khi $d = \sqrt6$. Chia cho $2\sqrt6\left(d^2 + 6\right) > 0$.

(c) Góc $\varphi$ nằm giữa $0^\circ$ và $90^\circ$, và trong khoảng đó tang tăng (Chương 7). Vậy $\tan\varphi$ lớn nhất cho $\varphi$ lớn nhất. Khoảng cách tốt nhất là $d = \sqrt6 \approx 2.45$ m, khi đó $\tan\varphi = \frac{1}{2\sqrt6} \approx 0.204$ và $\varphi \approx 11.5^\circ$.
:::
