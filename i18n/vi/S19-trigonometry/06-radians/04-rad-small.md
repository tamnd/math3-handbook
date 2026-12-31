---
title: "Góc nhỏ"
source: content/S19-trigonometry/06-radians/04-rad-small.md
source_hash: "d6d19d5e"
translator: agent
reviewed_by: ""
---

Với con lắc ở @fig:rad-opening, góc $\frac{\pi}{9} \approx 0.349$ và sin của nó $\sin\frac{\pi}{9} \approx 0.342$ gần bằng nhau. Với các góc nhỏ hơn, chúng còn gần nhau hơn nữa. Trong mục này, ta chứng minh rằng sin của một góc dương nhỏ hơn số đo radian của góc đó, và ta xem phép xấp xỉ $\sin x \approx x$ tốt đến mức nào.

## Ba diện tích

::: theorem thm:rad-squeeze (Sin, góc và tang)
Với mọi số thực $x$ thỏa mãn $0 < x < \frac{\pi}{2}$,
$$ \sin x < x < \tan x . $$
:::

::: proof
Đặt $A = (1, 0)$ và $P = P(x) = (\cos x, \sin x)$, điểm này nằm trong góc phần tư thứ nhất. Tia $OP$ cắt đường thẳng $x = 1$ tại điểm $T$. Nhân tọa độ của $P$ với $\frac{1}{\cos x}$, ta được $T = (1, \tan x)$. Hãy xem ba hình ở @fig:rad-squeeze.

Tam giác $OAP$ có đáy $OA = 1$ và chiều cao $\sin x$, nên diện tích của nó là $\frac12\sin x$. Theo @prop:rad-arc-sector, hình quạt $OAP$ của đường tròn đơn vị có diện tích $\frac12 \cdot 1^2 \cdot x = \frac12 x$. Tam giác $OAT$ có đáy 1 và chiều cao $\tan x$, nên diện tích của nó là $\frac12\tan x$.

Tam giác $OAP$ nằm bên trong hình quạt, và hình quạt nằm bên trong tam giác $OAT$. Mỗi hình nhỏ hơn hình kế tiếp một mảnh có diện tích dương. Vậy $\frac12\sin x < \frac12 x < \frac12\tan x$. Nhân với 2.
:::

::: figure fig:rad-squeeze {fig=s19-rad-squeeze width=1}
(a) Tam giác $OAP$ có diện tích $\frac12\sin x$. (b) Hình quạt $OAP$ có diện tích $\frac12 x$. (c) Tam giác $OAT$ có diện tích $\frac12\tan x$. Mỗi hình nằm bên trong hình kế tiếp.
:::

Chứng minh cần góc tính bằng radian, vì nó dùng diện tích $\frac12 x$ của hình quạt. Với đơn vị độ, phát biểu này sai: $\tan 30^\circ \approx 0.577$, không lớn hơn 30.

::: corollary cor:rad-sin-bound (Sin không vượt quá góc)
Với mọi số thực $x$, $|\sin x| \le |x|$, dấu bằng chỉ xảy ra khi $x = 0$.
:::

::: proof
Với $x = 0$, cả hai vế đều bằng 0. Với $0 < x < \frac{\pi}{2}$, hãy dùng @thm:rad-squeeze. Với $x \ge \frac{\pi}{2}$, ta có $|\sin x| \le 1 < \frac{\pi}{2} \le x$. Với $x < 0$, theo @prop:rad-symmetry, $|\sin x| = |\sin(-x)|$, và $-x > 0$.
:::

Côsin có một cận cùng loại. Cho $0 < x < \pi$. Dây cung $AP$ của đường tròn đơn vị là đáy của tam giác cân $OAP$, với góc $x$ tại $O$. Đường phân giác của góc này vuông góc với $AP$ và chia nó làm đôi. Mỗi nửa là cạnh đối của góc $\frac{x}{2}$ trong một tam giác vuông có cạnh huyền 1. Vậy $AP = 2\sin\frac{x}{2}$, và theo @thm:rad-squeeze, số này nhỏ hơn $x$. Công thức khoảng cách @eq:pyt-distance cho $AP^2 = (\cos x - 1)^2 + \sin^2 x = 2 - 2\cos x$, vì $\cos^2 x + \sin^2 x = 1$ với điểm $P$ của đường tròn đơn vị. Vậy $2 - 2\cos x < x^2$.

::: proposition prop:rad-cos-bound (Một cận cho côsin)
Với mọi số thực $x \ne 0$,
$$ 1 - \frac{x^2}{2} < \cos x \le 1 . $$
:::

::: proof
Bất đẳng thức bên phải đúng vì $\cos x$ là một tọa độ của một điểm trên đường tròn đơn vị. Với $0 < x < \pi$, bất đẳng thức bên trái là kết quả $2 - 2\cos x < x^2$ ở trên. Với $x \ge \pi$, $1 - \frac{x^2}{2} \le 1 - \frac{\pi^2}{2} < -1 \le \cos x$. Với $x < 0$, hãy dùng $\cos(-x) = \cos x$.
:::

## Xấp xỉ góc nhỏ

@thm:rad-squeeze đặt $x$ giữa $\sin x$ và $\tan x$, và @fig:rad-small vẽ ba đồ thị gần 0. Bảng sau cho thấy chúng gần nhau đến mức nào.

| $x$ | $\sin x$ | $\tan x$ | $\cos x$ | $1 - \frac{x^2}{2}$ |
| --- | --- | --- | --- | --- |
| 0,5 | 0,479426 | 0,546302 | 0,877583 | 0,875000 |
| 0,2 | 0,198669 | 0,202710 | 0,980067 | 0,980000 |
| 0,1 | 0,099833 | 0,100335 | 0,995004 | 0,995000 |
| 0,05 | 0,049979 | 0,050042 | 0,998750 | 0,998750 |
| 0,01 | 0,010000 | 0,010000 | 0,999950 | 0,999950 |

::: figure fig:rad-small {fig=s19-rad-small width=0.45}
Đồ thị của $\sin x$, $x$ và $\tan x$ với $0 \le x \le 1.2$. Đường thẳng $y = x$ nằm giữa hai đường cong, và gần 0, ba đồ thị gần như trùng nhau.
:::

Với một góc nhỏ $x$ tính bằng radian, ta có thể dùng **xấp xỉ góc nhỏ**
$$ \sin x \approx x, \qquad \tan x \approx x, \qquad \cos x \approx 1 - \frac{x^2}{2} . $$
Với $x = 0.1$, sai số của $\sin x \approx x$ nhỏ hơn 0,2 % của $x$, và với $x = 0.01$, sai số nhỏ hơn 0,002 %. Bảng gợi ý rằng sai số $x - \sin x$ gần bằng $\frac{x^3}{6}$. Điều này đúng, và N1 sẽ chứng minh nó.

::: example ex:rad-moon (Kích thước của Mặt Trăng)
Mặt Trăng có đường kính 3474 km, và khoảng cách từ nó tới Trái Đất khoảng 384 400 km. Nhìn từ Trái Đất, đường kính đó gần như là một cung của đường tròn bán kính 384 400 km. Vậy Mặt Trăng chiếm một góc $\theta \approx \frac{3474}{384\,400} \approx 0.00904$, khoảng $0.52^\circ$. Mặt Trời chiếm một góc gần như bằng thế. Đó là lý do Mặt Trăng có thể che khuất Mặt Trời trong nhật thực.
:::

::: example ex:rad-thumb (Bề rộng của ngón tay cái)
Một ngón tay cái rộng khoảng 2 cm. Ở khoảng cách một cánh tay, khoảng 60 cm tính từ mắt, nó chiếm góc $\frac{2}{60} = \frac{1}{30}$, khoảng $1.9^\circ$. Giả sử một tòa nhà cách xa 2 km chiếm cùng góc đó. Bề rộng $w$ của nó thỏa mãn $\frac{w}{2000} \approx \frac{1}{30}$, nên $w \approx 67$ m.
:::

Các ví dụ này cho thấy vì sao radian là đơn vị tự nhiên. Theo radian, $\frac{\sin x}{x}$ gần bằng 1 khi $x$ nhỏ. Theo độ, $\sin 1^\circ \approx 0.017452$, gần với $\frac{\pi}{180} \approx 0.017453$ nhưng không gần với 1. Ở N1, sự kiện này trở thành phát biểu rằng đồ thị của $y = \sin x$ có hệ số góc 1 tại gốc tọa độ, nhưng chỉ khi $x$ tính bằng radian.

::: pitfall pit:rad-small-large (Xấp xỉ cho các góc lớn)
Quy tắc $\sin x \approx x$ chỉ đúng với các góc nhỏ tính bằng radian. Với $x = 1$, nó cho 1, nhưng $\sin 1 \approx 0.841$, sai số khoảng 16 %. Với $x = 3$, nó cho 3, một giá trị mà sin không bao giờ đạt tới.
:::

::: check chk:rad-small
1. Dùng xấp xỉ góc nhỏ để ước lượng $\sin 0.02$, $\tan 0.03$ và $\cos 0.1$. Kiểm tra bằng máy tính.
2. Một ngọn tháp cách xa 1 km, và đỉnh của nó được nhìn thấy ở $2^\circ$ phía trên phương nằm ngang. Hãy ước lượng chiều cao của tháp bằng $\tan x \approx x$.
3. Dùng @cor:rad-sin-bound, chứng minh rằng $\sin x < x$ với $x = 1$, $x = 2$ và $x = 10$, và kiểm tra bằng máy tính.
:::
