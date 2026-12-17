---
title: "Tốc độ trung bình và cát tuyến"
source: content/S24-precalculus/09-secant-slopes/01-sec-average-rate.md
source_hash: "ce435931"
translator: agent
reviewed_by: ""
---

Một hòn đá rơi từ một cây cầu cao. Sau $t$ giây nó đã rơi được khoảng $d(t) = 5t^2$ mét, chừng nào nó chưa chạm mặt nước. Bảng cho quãng đường tại một vài thời điểm.

| $t$ (s) | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $d(t)$ (m) | 0 | 5 | 20 | 45 | 80 |

Từ $t = 1$ đến $t = 3$ hòn đá rơi $45 - 5 = 40$ mét trong 2 giây, nên vận tốc trung bình của nó là $\frac{40}{2} = 20$ mét trên giây. Từ $t = 1$ đến $t = 2$ nó rơi 15 mét trong 1 giây, và từ $t = 2$ đến $t = 3$ nó rơi 25 mét. Hòn đá rơi nhanh dần, và mỗi vận tốc trung bình thuộc về một khoảng thời gian, không thuộc về một thời điểm.

## Tốc độ thay đổi trung bình

Vận tốc trung bình là độ thay đổi của quãng đường chia cho độ thay đổi của thời gian. Cùng thương ấy có nghĩa với mọi hàm số.

::: definition def:sec-average (Tốc độ thay đổi trung bình)
Cho $f$ là một hàm số xác định trên một đoạn chứa $a$ và $a + h$, với $h \ne 0$. **Tốc độ thay đổi trung bình** của $f$ giữa $a$ và $a + h$ là
$$ \frac{f(a + h) - f(a)}{h}. $$
:::

Số $h$ là bước. Nó có thể âm: khi đó $a + h$ nằm bên trái $a$, và đoạn là $[a + h, a]$. Nếu ta viết $b = a + h$, thương là $\frac{f(b) - f(a)}{b - a}$. Đổi chỗ $a$ và $b$ làm đổi dấu cả tử lẫn mẫu, nên thương không đổi. Tốc độ thay đổi trung bình thuộc về đoạn chứ không thuộc về thứ tự hai đầu mút của nó.

Đơn vị của một tốc độ trung bình là đơn vị của $f$ chia cho đơn vị của $x$. Với hòn đá rơi, đó là mét trên giây. Với thể tích nước trong bồn tắm theo thời gian, đó là lít trên phút. Với giá một chuyến taxi theo quãng đường, đó là euro trên kilômét.

## Cát tuyến

Vẽ đồ thị của $f$, và đánh dấu các điểm $P = (a, f(a))$ và $Q = (a + h, f(a + h))$. Trong S16, một cát tuyến của đường tròn là một đường thẳng cắt đường tròn tại hai điểm. Tương tự, ta gọi đường thẳng $PQ$ là một cát tuyến của đồ thị.

::: proposition prop:sec-secant (Cát tuyến)
Cát tuyến đi qua $P = (a, f(a))$ và $Q = (a + h, f(a + h))$ có hệ số góc
$$ m = \frac{f(a + h) - f(a)}{h}, $$
tức là tốc độ thay đổi trung bình của $f$ giữa $a$ và $a + h$. Phương trình của nó là $y = f(a) + m(x - a)$.
:::

::: proof
Các điểm $P$ và $Q$ có tọa độ $x$ khác nhau, vì $h \ne 0$. Theo S14, hệ số góc của đường thẳng đi qua chúng là độ dời dọc chia cho độ dời ngang, $\frac{f(a + h) - f(a)}{(a + h) - a}$, và mẫu số là $h$. Đường thẳng qua $P$ với hệ số góc $m$ có [[point-slope-form|dạng điểm và hệ số góc]] $y - f(a) = m(x - a)$.
:::

Vậy tốc độ thay đổi trung bình và **hệ số góc của cát tuyến** là cùng một số, được đọc theo hai cách: như một tốc độ trong bảng, và như một độ dốc trên hình vẽ (@fig:sec-secant).

::: figure fig:sec-secant {fig=s24-sec-secant width=0.7}
Đồ thị của $y = x^2$ và cát tuyến đi qua $P = (1, 1)$ và $Q = (2, 4)$. Độ dời ngang là $h = 1$ và độ dời dọc là $f(2) - f(1) = 3$, nên cát tuyến có hệ số góc 3.
:::

::: example ex:sec-square (Hệ số góc các cát tuyến của hàm bình phương)
Cho $f(x) = x^2$ và $a = 1$. Với $h \ne 0$,
$$ \frac{(1 + h)^2 - 1}{h} = \frac{2h + h^2}{h} = 2 + h. $$
Cát tuyến từ $(1, 1)$ đến $(2, 4)$ có $h = 1$ và hệ số góc 3. Cát tuyến đến $(1.5, 2.25)$ có hệ số góc $2.5$, và cát tuyến đến $(0, 0)$ có $h = -1$ và hệ số góc 1. Công thức $2 + h$ cho tất cả chúng cùng một lúc.
:::

Phép chia cho $h$ được phép vì $h \ne 0$. Sau phép chia, công thức $2 + h$ cũng có nghĩa khi $h = 0$. Ta dùng điều này trong @sec:sec-shrinking.

Với một đường thẳng, mọi cát tuyến đều là chính đường thẳng đó, nên mọi tốc độ thay đổi trung bình đều bằng nhau. Điều ngược lại cũng đúng.

::: proposition prop:sec-linear (Tốc độ trung bình không đổi nghĩa là một đường thẳng)
Một hàm số $f$ xác định trên toàn bộ tập số thực có cùng một tốc độ thay đổi trung bình $m$ trên mọi đoạn khi và chỉ khi $f(x) = mx + c$ với một số $c$ nào đó.
:::

::: proof
Nếu $f(x) = mx + c$ thì $\frac{f(a + h) - f(a)}{h} = \frac{m(a + h) + c - ma - c}{h} = \frac{mh}{h} = m$. Ngược lại, giả sử mọi tốc độ trung bình đều bằng $m$. Lấy $a = 0$ và một $x \ne 0$ bất kỳ làm bước. Khi đó $\frac{f(x) - f(0)}{x} = m$, nên $f(x) = mx + f(0)$. Đẳng thức này cũng đúng khi $x = 0$, nên $f(x) = mx + c$ với $c = f(0)$.
:::

## Tốc độ trong thực tế

Với hòn đá rơi, vận tốc trung bình giữa $1$ và $1 + h$ giây là
$$ \frac{5(1 + h)^2 - 5}{h} = 5(2 + h) = 10 + 5h $$
mét trên giây, theo @ex:sec-square. Với $h = 2$ nó bằng 20, với $h = 1$ nó bằng 15, và với $h = 0.5$ nó bằng $12.5$. @fig:sec-speed vẽ hai cát tuyến như vậy trên đồ thị quãng đường theo thời gian. Cát tuyến càng dốc thì hòn đá rơi càng nhanh trên đoạn đó.

::: figure fig:sec-speed {fig=s24-sec-speed width=0.75}
Quãng đường $d = 5t^2$ mà một hòn đá rơi được, theo thời gian $t$. Cát tuyến từ $t = 1$ đến $t = 3$ có hệ số góc 20, và cát tuyến từ $t = 1$ đến $t = 2$ có hệ số góc 15: đó là các vận tốc trung bình tính bằng mét trên giây.
:::

::: example ex:sec-population (Một quần thể đang tăng)
Một mẻ cấy vi khuẩn lúc đầu có 1000 tế bào và tăng gấp đôi sau mỗi giờ, nên sau $t$ giờ nó có $P(t) = 1000 \cdot 2^t$ tế bào. Trong giờ đầu tiên, tốc độ thay đổi trung bình là $\frac{2000 - 1000}{1} = 1000$ tế bào mỗi giờ. Trong giờ thứ hai nó là 2000 tế bào mỗi giờ, và trong giờ thứ ba là 4000. Trong cả ba giờ đầu, nó là $\frac{8000 - 1000}{3} \approx 2333$ tế bào mỗi giờ. Chính tốc độ cũng tăng gấp đôi sau mỗi giờ, giống như quần thể. @sec:sec-slope-function giải thích điều này.
:::

::: pitfall pit:sec-average-of-rates (Tốc độ trung bình không phải là trung bình của các tốc độ)
Một người đi xe đạp đi 30 km đến một thị trấn với vận tốc 15 km/h và quay về với vận tốc 10 km/h. Vận tốc trung bình không phải là $\frac{15 + 10}{2} = 12.5$ km/h. Chiều đi mất 2 giờ và chiều về mất 3 giờ, nên vận tốc trung bình là $\frac{60}{5} = 12$ km/h. Hãy chia tổng độ thay đổi cho tổng thời gian. Quy tắc “lấy trung bình các tốc độ” chỉ đúng khi các khoảng thời gian dài bằng nhau.
:::

::: check chk:sec-average-rate
1. Tìm tốc độ thay đổi trung bình của $f(x) = x^3$ giữa 1 và 3, và giữa $-1$ và 1.
2. Tìm phương trình cát tuyến của $y = \frac{1}{x}$ đi qua các điểm có $x = 1$ và $x = 4$.
3. Một thị trấn có 24 000 người năm 2005 và 30 000 người năm 2020. Tìm tốc độ thay đổi trung bình của dân số thị trấn, kèm đơn vị.
4. Chỉ ra rằng tốc độ thay đổi trung bình của $f(x) = x^2$ giữa $a$ và $a + h$ là $2a + h$.
:::
