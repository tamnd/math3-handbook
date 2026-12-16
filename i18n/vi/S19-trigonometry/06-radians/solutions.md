---
title: Lời giải
source: content/S19-trigonometry/06-radians/solutions.md
source_hash: "cadb36d4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rad-radian
1. $40^\circ = \frac{2\pi}{9}$, $225^\circ = \frac{5\pi}{4}$, $-120^\circ = -\frac{2\pi}{3}$ và $720^\circ = 4\pi$.
2. $\frac{3\pi}{4} = 135^\circ$, $\frac{7\pi}{6} = 210^\circ$, $-\frac{\pi}{12} = -15^\circ$ và $3 \approx 171.89^\circ$.
3. $\frac{3\pi}{2} \approx 4.71 < 5 < 2\pi \approx 6.28$, nên góc 5 nằm trong góc phần tư thứ tư. Góc $-2$ quay theo chiều kim đồng hồ, vượt qua $-\frac{\pi}{2} \approx -1.57$ nhưng không vượt qua $-\pi$, nên nó nằm trong góc phần tư thứ ba.
:::

::: answer chk:rad-arcs
1. Cung là $6 \cdot \frac{2\pi}{3} = 4\pi \approx 12.57$ cm, và diện tích là $\frac12 \cdot 36 \cdot \frac{2\pi}{3} = 12\pi \approx 37.70\ \text{cm}^2$.
2. $\theta = \frac{10}{4} = 2.5$, khoảng $143.24^\circ$.
3. $\omega = \frac{900 \cdot 2\pi}{60} = 30\pi \approx 94.25$ radian trên giây. Đầu cánh quạt chuyển động với tốc độ $0.2 \cdot 30\pi = 6\pi \approx 18.85$ m mỗi giây.
:::

::: answer chk:rad-real
1. $\sin\frac{4\pi}{3} = -\frac{\sqrt3}{2}$, $\cos\frac{7\pi}{4} = \frac{\sqrt2}{2}$, $\tan\left(-\frac{\pi}{6}\right) = -\frac{\sqrt3}{3}$ và $\cos 5\pi = -1$.
2. $\pi \approx 3.14 < 4 < \frac{3\pi}{2} \approx 4.71$, nên $P(4)$ nằm trong góc phần tư thứ ba. Ở đó $\sin 4 < 0$, $\cos 4 < 0$ và $\tan 4 > 0$.
3. $\sin t - \sin t = 0$ và $-\cos t + \cos t = 0$.
:::

::: answer chk:rad-small
1. $\sin 0.02 \approx 0.02$, $\tan 0.03 \approx 0.03$ và $\cos 0.1 \approx 1 - 0.005 = 0.995$. Máy tính cho 0,019999; 0,030009 và 0,995004.
2. $2^\circ = \frac{\pi}{90} \approx 0.0349$, nên chiều cao khoảng $1000 \cdot 0.0349 = 34.9$ m. Giá trị đúng $1000\tan 2^\circ$ khoảng 34,92 m.
3. Theo @cor:rad-sin-bound, $|\sin x| < |x|$ với mọi $x \ne 0$. Máy tính cho $\sin 1 \approx 0.841$, $\sin 2 \approx 0.909$ và $\sin 10 \approx -0.544$.
:::

## Bài tập

::: solution exr:rad-to-radians
(a) $\frac{\pi}{12}$ (b) $\frac{2\pi}{5}$ (c) $\frac{4\pi}{3}$ (d) $-\frac{5\pi}{6}$ (e) $\frac{11\pi}{6}$ (f) $6\pi$
:::

::: solution exr:rad-to-degrees
(a) $20^\circ$ (b) $225^\circ$ (c) $-120^\circ$ (d) $330^\circ$ (e) khoảng $28.65^\circ$ (f) khoảng $229.18^\circ$
:::

::: solution exr:rad-exact
(a) $\frac{\sqrt3}{2}$ (b) $-\frac{\sqrt2}{2}$ (c) $-\sqrt3$ (d) $-1$ (e) $\frac{\sqrt3}{2}$ (f) $-1$ (g) $\frac{13\pi}{6} = \frac{\pi}{6} + 2\pi$, nên giá trị là $\frac12$. (h) $-3\pi = \pi - 4\pi$, nên giá trị là $\cos\pi = -1$.
:::

::: solution exr:rad-quadrant
(a) Thứ nhất, vì $1.5 < \frac{\pi}{2} \approx 1.57$. (b) Thứ hai. (c) Thứ ba, vì $3.14 < 4.5 < 4.71$. (d) Thứ tư, vì $4.71 < 6 < 6.28$. (e) Thứ ba: $-3 + 2\pi \approx 3.28$, nằm giữa $\pi$ và $\frac{3\pi}{2}$. (f) Thứ nhất: $20 - 3 \cdot 2\pi \approx 1.15$.
:::

::: solution exr:rad-arc-basic
(a) Cung là $5 \cdot 1.2 = 6$ cm, và diện tích là $\frac12 \cdot 25 \cdot 1.2 = 15\ \text{cm}^2$. (b) $\theta = \frac{12}{8} = 1.5$. (c) $\frac12 \cdot 36 \cdot \theta = 30$, nên $\theta = \frac{5}{3} \approx 1.67$.
:::

::: solution exr:rad-clock
(a) Trong 20 phút, kim quay một phần ba vòng quay trọn, theo chiều kim đồng hồ. Góc là $-\frac{2\pi}{3}$.

(b) Đầu kim đi được $12 \cdot \frac{2\pi}{3} = 8\pi \approx 25.13$ cm.

(c) Kim phút quay được $2\pi$ trong 60 phút, nên tốc độ góc của nó là $\frac{\pi}{30} \approx 0.105$ radian trên phút. Kim giờ quay được $2\pi$ trong 720 phút, nên tốc độ góc của nó là $\frac{\pi}{360} \approx 0.0087$ radian trên phút. Cả hai kim đều quay theo chiều kim đồng hồ.
:::

::: solution exr:rad-latitude
Góc tại tâm Trái Đất là $21.0^\circ - 10.8^\circ = 10.2^\circ = \frac{10.2\pi}{180}$. Khoảng cách xấp xỉ $6371 \cdot \frac{10.2\pi}{180} \approx 1134$ km.
:::

::: solution exr:rad-eratosthenes
Cây gậy thẳng đứng ở Alexandria và đường thẳng đứng ở Syene cắt nhau tại tâm Trái Đất. Một tia nắng Mặt Trời song song với đường thẳng ở Syene, nên góc tại tâm bằng góc tại cây gậy, vì là hai góc so le trong. Góc này bằng $\frac{1}{50}$ vòng quay trọn, tức là $7.2^\circ$ hay $\frac{2\pi}{50} = \frac{\pi}{25} \approx 0.126$. Cung 5000 stadia bằng $\frac{1}{50}$ chu vi, nên chu vi là $50 \cdot 5000 = 250\,000$ stadia.
:::

::: solution exr:rad-chain
(a) Đĩa trước quay với tốc độ góc $2\pi$ radian trên giây. Xích chuyển động với tốc độ $0.1 \cdot 2\pi = 0.2\pi \approx 0.628$ m mỗi giây.

(b) Líp sau có $0.04\,\omega = 0.2\pi$, nên $\omega = 5\pi \approx 15.71$ radian trên giây. Bánh sau quay cùng với nó.

(c) $v = 0.35 \cdot 5\pi \approx 5.50$ m mỗi giây, khoảng 19,8 km mỗi giờ.
:::

::: solution exr:rad-calculator
(a) $\frac{3\pi}{2} \approx 4.71 < 5 < 2\pi$, nên góc nằm trong góc phần tư thứ tư. Sin và tang âm, còn côsin dương: $\sin 5 \approx -0.959$, $\cos 5 \approx 0.284$ và $\tan 5 \approx -3.381$. (b) $\cos(-2.5) = \cos 2.5$, và 2,5 nằm trong góc phần tư thứ hai, nên giá trị âm: khoảng $-0.801$.
:::

::: solution exr:rad-simplify
(a) $-\sin t - \sin t = -2\sin t$. (b) $\sin t - \sin t = 0$. (c) $\cos(t - \pi) = \cos(t + \pi - 2\pi) = \cos(t + \pi)$, nên tổng là $-2\cos t$. (d) $\tan t \cos t = \sin t$. (e) $\sin\left(t - \frac{\pi}{2}\right) = -\sin\left(\frac{\pi}{2} - t\right) = -\cos t$, nên tổng là $\cos t - \cos t = 0$.
:::

::: solution exr:rad-solve
(a) $\sin t = -\frac{\sqrt3}{2}$ với $t = \frac{4\pi}{3}$ và $\frac{5\pi}{3}$. $\cos t = 0$ với $t = \frac{\pi}{2}$ và $\frac{3\pi}{2}$. $\tan t = \sqrt3$ với $t = \frac{\pi}{3}$ và $\frac{4\pi}{3}$.

(b) $\cos t = 1$ khi và chỉ khi $P(t) = (1, 0)$, tức là với $t = 2k\pi$, $k$ là một số nguyên.
:::

::: solution exr:rad-track
Trên một khúc cua, vận động viên ở làn 1 chạy $\pi r$ và vận động viên ở làn 2 chạy $\pi(r + 1.22)$. Hiệu số là $1.22\pi \approx 3.83$ m trên mỗi khúc cua. Nó không phụ thuộc vào bán kính.
:::

::: solution exr:rad-estimate
(a) $\sin 0.03 \approx 0.03$, $\cos 0.2 \approx 1 - 0.02 = 0.98$ và $\tan 0.05 \approx 0.05$. (b) $2^\circ = \frac{\pi}{90} \approx 0.0349$, nên $\sin 2^\circ \approx 0.0349$. Máy tính cho 0,034899.
:::

::: solution exr:rad-satellite
Tốc độ góc là $\frac{2\pi}{24}$ radian trên giờ. Tốc độ là $42\,164 \cdot \frac{2\pi}{24} \approx 11\,039$ km mỗi giờ, khoảng 3,07 km mỗi giây.
:::

::: hint exr:rad-best-sector
(a) Cung là $s = 20 - 2r$, nên $A = \frac12 rs = \frac12 r(20 - 2r) = 10r - r^2$. (b) $10r - r^2 = 25 - (r - 5)^2$, biểu thức này lớn nhất khi $r = 5$, với $A = 25\ \text{cm}^2$. Khi đó $s = 10$ cm và $\theta = \frac{s}{r} = 2$.
:::

::: hint exr:rad-polygons
(a) Mỗi cạnh là đáy của một tam giác cân có hai cạnh bên bằng 1 và góc $\frac{2\pi}{n}$ tại $O$. Đường phân giác của góc này chia cạnh đó thành hai nửa, mỗi nửa dài $\sin\frac{\pi}{n}$. (b) $\sin\frac{\pi}{n} < \frac{\pi}{n}$, nên $2n\sin\frac{\pi}{n} < 2\pi$. (c) Chia (b) cho 2, và dùng $\frac{\pi}{n} < \tan\frac{\pi}{n}$ từ @thm:rad-squeeze với $n \ge 3$. Các chặn là 3 và 3,4641 với $n = 6$; 3,1058 và 3,2154 với $n = 12$; và 3,1410 và 3,1427 với $n = 96$.
:::

::: hint exr:rad-sin-lower
(a) $\sin x = \tan x \cos x > x\left(1 - \frac{x^2}{2}\right) = x - \frac{x^3}{2}$, vì $\tan x > x$ và $\cos x > 1 - \frac{x^2}{2} > 0$ với $0 < x < \frac{\pi}{2}$. (b) $0.1 - 0.0005 = 0.0995 < \sin 0.1 < 0.1$.
:::

::: hint exr:rad-segment
(a) Hình viên phân là hình quạt trừ đi tam giác có các đỉnh là $O$ và hai đầu mút của dây cung. Hình quạt có diện tích $\frac12 r^2\theta$. Tam giác có đáy $r$ và chiều cao $r\sin\theta$, nên diện tích của nó là $\frac12 r^2\sin\theta$. (b) $50\left(\frac{\pi}{3} - \frac{\sqrt3}{2}\right) \approx 9.06$. (c) Với $0 < \theta < \frac{\pi}{2}$, theo @thm:rad-squeeze, $\sin\theta < \theta$. Với $\frac{\pi}{2} \le \theta < \pi$, $\sin\theta \le 1 < \theta$.
:::

::: hint exr:rad-lipschitz
(a) Bình phương khoảng cách là $(\cos x - 1)^2 + \sin^2 x = 2 - 2\cos x$, và theo @prop:rad-cos-bound, $2 - 2\cos x < x^2$. (b) Theo @prop:rad-turn, phép quay góc $-a$ biến $P(a)$ thành $P(0)$ và $P(b)$ thành $P(b - a)$, và một phép quay bảo toàn khoảng cách. Dùng (a) với $x = b - a$. (c) Hiệu các tọa độ thứ hai của hai điểm không vượt quá khoảng cách giữa chúng, và hiệu các tọa độ thứ nhất cũng vậy. Một thay đổi nhỏ của góc làm sin và côsin thay đổi không quá lượng đó.
:::
