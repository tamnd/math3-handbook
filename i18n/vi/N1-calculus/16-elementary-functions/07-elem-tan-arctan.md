---
title: Hàm tang và hàm arctang
source: content/N1-calculus/16-elementary-functions/07-elem-tan-arctan.md
source_hash: "644c1197"
translator: agent
reviewed_by: ""
---

Tang là hệ số góc của đường thẳng đi qua gốc tọa độ và điểm $(\cos t, \sin t)$ của đường tròn. Nó xác định tại những điểm mà côsin khác 0.

::: definition def:tan (Hàm tang)
**Hàm tang** là hàm $\tan x = \dfrac{\sin x}{\cos x}$, xác định với mọi số thực $x$ có $\cos x \ne 0$, tức là $x \ne \pi/2 + k\pi$.
:::

::: lean def:tan
:::

Theo @eq:elem-periodic, $\tan(x + \pi) = (-\sin x)/(-\cos x) = \tan x$, nên hàm tang có chu kỳ $\pi$. Ta khảo sát nó trên một chu kỳ, $(-\pi/2, \pi/2)$. Theo quy tắc thương và @prop:sin-sq-add-cos-sq,
$$ \tan' x = \frac{\cos x \cos x - \sin x \cdot (-\sin x)}{\cos^2 x} = \frac{1}{\cos^2 x} = 1 + \tan^2 x . $$ {#eq:elem-tan-derivative}
Vậy $\tan' > 0$, và hàm tang tăng ngặt trên $(-\pi/2, \pi/2)$. Khi $x \to \pi/2$ từ bên trái, $\sin x \to 1$ và $\cos x \to 0$ qua các giá trị dương, nên $\tan x \to \infty$; tương tự, $\tan x \to -\infty$ khi $x \to -\pi/2$ từ bên phải. Theo @thm:intermediate-value, ảnh của $(-\pi/2, \pi/2)$ là toàn bộ $\mathbb{R}$.

Tại $\pi/4$, sin và côsin bằng nhau: theo @eq:elem-quarter-turn, $\sin(\pi/4) = \cos(\pi/4 - \pi/2) = \cos(-\pi/4) = \cos(\pi/4)$. Vậy $\tan(\pi/4) = 1$, và cùng với @prop:sin-sq-add-cos-sq, $\sin(\pi/4) = \cos(\pi/4) = 1/\sqrt 2$.

::: definition def:arctan (Hàm arctang)
**Hàm arctang** $\arctan : \mathbb{R} \to (-\pi/2, \pi/2)$ là hàm ngược của hàm tang trên $(-\pi/2, \pi/2)$: $\arctan y$ là số $x \in (-\pi/2, \pi/2)$ duy nhất sao cho $\tan x = y$.
:::

::: lean def:arctan
:::

Theo @thm:continuous-inverse, hàm arctang liên tục và tăng ngặt, và theo @thm:inverse-derivative và @eq:elem-tan-derivative,
$$ \arctan' y = \frac{1}{\tan'(\arctan y)} = \frac{1}{1 + y^2} . $$ {#eq:elem-arctan-derivative}
Hàm arctang được xây dựng từ chuỗi của $\sin$ và $\cos$, qua một thương và một hàm ngược, vậy mà đạo hàm của nó lại là một hàm hữu tỉ đơn giản. Vì $\arctan 0 = 0$, @thm:ftc-second cho
$$ \arctan x = \int_0^x \frac{dt}{1 + t^2} . $$ {#eq:elem-arctan-integral}
Nói riêng, $\arctan 1 = \pi/4$, nên $\pi = 4 \int_0^1 dt/(1 + t^2)$. @fig:elem-tan-arctan cho thấy hai hàm. Hàm arctang dần tới $\pm \pi/2$ tại $\pm\infty$, vì hàm tang dần tới $\pm\infty$ tại $\pm \pi/2$.

::: figure fig:elem-tan-arctan {fig=n1-tan-arctan width=1}
(a) Hàm tang trên $(-\pi/2, \pi/2)$, với các tiệm cận đứng $x = \pm\pi/2$ vẽ nét đứt. (b) Hàm ngược của nó, hàm arctang, trên $[-6, 6]$, với các tiệm cận ngang $y = \pm\pi/2$ vẽ nét đứt. Hai đồ thị đối xứng với nhau qua đường thẳng $y = x$.
:::

## Một chuỗi cho pi

Tích phân @eq:elem-arctan-integral cho một chuỗi của $\pi$. Tổng hình học hữu hạn $1 - q + q^2 - \dots + (-q)^{n-1} = (1 - (-q)^n)/(1 + q)$, với $q = t^2$, cho
$$ \frac{1}{1 + t^2} = \sum_{k=0}^{n-1} (-1)^k t^{2k} + \frac{(-1)^n t^{2n}}{1 + t^2} . $$ {#eq:elem-geometric-remainder}
Đẳng thức này đúng chính xác, với mỗi $n$ và mỗi $t$; không có chuỗi vô hạn nào ở đây.

::: proposition prop:leibniz-pi (Chuỗi Leibniz)
$$ \frac{\pi}{4} = 1 - \frac13 + \frac15 - \frac17 + \cdots = \sum_{k=0}^\infty \frac{(-1)^k}{2k + 1} . $$
Chính xác hơn, tổng riêng $S_n = \sum_{k=0}^{n-1} (-1)^k/(2k + 1)$ thỏa mãn $|\pi/4 - S_n| \le 1/(2n + 1)$.
:::

::: proof
Lấy tích phân @eq:elem-geometric-remainder từ 0 đến 1. Theo @eq:elem-arctan-integral và $\int_0^1 t^{2k}\,dt = 1/(2k + 1)$,
$$ \frac\pi4 = S_n + (-1)^n \int_0^1 \frac{t^{2n}}{1 + t^2}\,dt . $$
Trên $[0, 1]$, hàm dưới dấu tích phân nằm giữa 0 và $t^{2n}$, nên theo @thm:integral-properties, tích phân nằm giữa 0 và $\int_0^1 t^{2n}\,dt = 1/(2n + 1)$. Số này dần tới 0 khi $n \to \infty$.
:::

::: lean prop:leibniz-pi
:::

Chuỗi này ít có ích cho việc tính toán. Sai số của nó sau $n$ số hạng vào khoảng $1/(4n)$ đối với $\pi/4$, tức là khoảng $1/n$ đối với $\pi$, và mỗi chữ số mới của $\pi$ tốn số số hạng gấp mười lần. @fig:elem-leibniz-partial-sums cho thấy đường zíc zắc chậm chạp. Các số $4 S_n$ là:

| $n$ | 1 | 2 | 3 | 4 | 10 | 100 | 1000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $4 S_n$ | 4 | 2.66667 | 3.46667 | 2.89524 | 3.04184 | 3.13159 | 3.14059 |
| $\pi - 4 S_n$ | $-0.858$ | $0.475$ | $-0.325$ | $0.246$ | $0.0998$ | $0.0100$ | $0.00100$ |

::: figure fig:elem-leibniz-partial-sums {fig=n1-leibniz-partial-sums width=0.8}
Các số $4 S_n$ với $n = 1, \dots, 30$ (các điểm). Chúng lần lượt nằm trên và dưới $\pi$ (nét đứt), bên trong các đường cong $\pi \pm 4/(2n + 1)$ của @prop:leibniz-pi, và khoảng cách thu hẹp như $1/n$.
:::

Cùng tích phân đó với $x$ thay cho 1 cho $\arctan x = x - x^3/3 + x^5/5 - \cdots$ với $|x| \le 1$, và với $x$ nhỏ chuỗi này hội tụ nhanh. Vì hàm tang có một công thức cộng, $\pi/4$ là tổng của các arctang của những số nhỏ. Chẳng hạn $\arctan \tfrac12 + \arctan \tfrac13 = \pi/4$, theo @exr:elem-tan-addition. Công thức Machin $\pi/4 = 4 \arctan \tfrac15 - \arctan \tfrac1{239}$ của @alg:machin cho thêm hơn một chữ số với mỗi số hạng.

::: check chk:elem-tan
1. Tìm đạo hàm của $\arctan(1/x)$ với $x > 0$, và giải thích kết quả bằng $\arctan(1/x) = \pi/2 - \arctan x$.
2. Cần bao nhiêu số hạng của chuỗi Leibniz, theo @prop:leibniz-pi, để sai số đối với $\pi/4$ nhỏ hơn $10^{-4}$?
3. Tính $\arctan \tfrac12 \approx \tfrac12 - \tfrac1{24} + \tfrac1{160}$, và chặn sai số.
:::
