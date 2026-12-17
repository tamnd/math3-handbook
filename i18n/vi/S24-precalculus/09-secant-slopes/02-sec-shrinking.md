---
title: "Thu nhỏ bước"
source: content/S24-precalculus/09-secant-slopes/02-sec-shrinking.md
source_hash: "21d14164"
translator: agent
reviewed_by: ""
---

Một vận tốc trung bình thuộc về một khoảng thời gian. Đồng hồ tốc độ cho một vận tốc tại một thời điểm. Để đi từ cái thứ nhất tới cái thứ hai, ta làm khoảng thời gian ngắn dần, ngắn dần, và quan sát các tốc độ trung bình. Trên hình vẽ, điểm thứ hai của cát tuyến trượt dọc theo đường cong về phía điểm thứ nhất.

## Bảng từ cả hai phía

Lại lấy $f(x) = x^2$ và điểm $(1, 1)$. Theo @ex:sec-square, cát tuyến tới điểm tại $1 + h$ có hệ số góc $2 + h$. Dưới đây là các hệ số góc với các bước sang phải và sang trái.

| $h$ | 1 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|
| hệ số góc với bước $h$ | 3 | 2.1 | 2.01 | 2.001 |
| hệ số góc với bước $-h$ | 1 | 1.9 | 1.99 | 1.999 |

Từ bên phải, các hệ số góc giảm xuống về phía 2, và từ bên trái chúng tăng lên về phía 2. Trong @fig:sec-shrinking các cát tuyến quay quanh điểm $(1, 1)$, và chúng tiến sát về một đường thẳng duy nhất đi qua điểm đó, có hệ số góc 2. Đường thẳng ấy tiếp xúc với parabol tại $(1, 1)$.

::: figure fig:sec-shrinking {fig=s24-sec-shrinking width=0.8}
Các cát tuyến của $y = x^2$ qua $(1, 1)$, tới các điểm tại $x = 2$, $1.5$ và $1.25$ bên phải và tại $x = 0$ và $0.5$ bên trái. Khi điểm thứ hai trượt về phía $(1, 1)$, các cát tuyến quay về phía đường nét đứt có hệ số góc 2, tiếp tuyến tại $(1, 1)$.
:::

Ta không thể lấy $h = 0$. Khi đó cát tuyến có hai điểm trùng nhau, không xác định được một đường thẳng, và thương $\frac{f(1) - f(1)}{0}$ là $\frac{0}{0}$, không có giá trị. Công thức $2 + h$ đến từ thương sau khi ta chia cho $h \ne 0$. Giá trị của nó tại $h = 0$ là số mà các hệ số góc tiến tới, nhưng ta phải nói rõ “tiến tới” nghĩa là gì.

## Hệ số góc tại một điểm

Chương 8 đã cho chữ “tiến tới” một nghĩa đối với dãy số. Vậy ta cho bước chạy qua một dãy. Với $h = \frac1n$, hệ số góc của các cát tuyến là $2 + \frac1n$, và với $h = -\frac1n$ chúng là $2 - \frac1n$. Vì $\frac1n \to 0$, cả hai dãy đều dần tới 2 theo @thm:sql-rules. Điều tương tự đúng với mọi dãy các bước dần tới 0. @fig:sec-table-picture vẽ các hệ số góc theo các bước.

::: figure fig:sec-table-picture {fig=s24-sec-table-picture width=0.8}
Hệ số góc của các cát tuyến $m(h) = 2 + h$ của $y = x^2$ tại $(1, 1)$, vẽ theo bước $h$, với $h = \pm\frac1n$ và $n = 1, 2, \dots, 10$. Các chấm nằm trên đường thẳng $m = 2 + h$ và tiến sát về độ cao 2 từ cả hai phía. Tại $h = 0$ không có cát tuyến nào, nên hình tròn ở đó để rỗng.
:::

::: definition def:sec-slope (Hệ số góc của một đường cong tại một điểm)
Cho $f$ xác định trên một khoảng mở chứa $a$. Giả sử có một số $m$ với tính chất sau: với mọi dãy $h_n$ các số khác 0 sao cho $h_n \to 0$ và $a + h_n$ nằm trong khoảng ấy,
$$ \frac{f(a + h_n) - f(a)}{h_n} \to m. $$
Khi đó đồ thị của $f$ có hệ số góc $m$ tại điểm $(a, f(a))$, và đường thẳng đi qua điểm này với hệ số góc $m$ là tiếp tuyến của đồ thị tại đó.
:::

Số này là **hệ số góc của đường cong** tại một điểm. Nói bằng lời: khi bước $h$ tiến gần tới 0, từ phía nào cũng vậy, hệ số góc của các cát tuyến tiến gần tới $m$. Theo @prop:sql-unique, một dãy có nhiều nhất một giới hạn, nên một đường cong có nhiều nhất một hệ số góc tại một điểm. Cuốn N1 *Giải tích* định nghĩa trực tiếp giới hạn của một hàm số, và chứng minh rằng nó khớp với định nghĩa này.

::: proposition prop:sec-square-slope (Hệ số góc của hàm bình phương)
Đồ thị của $y = x^2$ có hệ số góc $2a$ tại điểm $(a, a^2)$. Tiếp tuyến tại đó là $y = 2ax - a^2$.
:::

::: proof
Với $h \ne 0$, hệ số góc của cát tuyến là
$$ \frac{(a + h)^2 - a^2}{h} = \frac{2ah + h^2}{h} = 2a + h. $$
Cho $h_n \ne 0$ và $h_n \to 0$. Theo @thm:sql-rules, $2a + h_n \to 2a + 0 = 2a$. Tiếp tuyến là $y = a^2 + 2a(x - a) = 2ax - a^2$.
:::

Đây là tiếp tuyến của @prop:sys-tangent-slope trong S15, nơi nó là đường thẳng duy nhất với hệ số góc ấy cắt parabol tại một điểm. Định nghĩa mới không cần đến hình dạng đặc biệt của parabol, nên nó dùng được cho mọi đường cong.

Ý tưởng giống như với vận tốc trong @sec:pmc-speed, nơi bước thời gian co lại. Với hòn đá rơi của @sec:sec-average-rate, vận tốc trung bình giữa $1$ và $1 + h$ giây là $10 + 5h$, dần tới 10 với mọi dãy các bước $h_n \to 0$. Vậy tại thời điểm $t = 1$, hòn đá rơi với vận tốc 10 mét trên giây. Đó là con số mà đồng hồ tốc độ sẽ cho, nếu hòn đá có một chiếc.

::: pitfall pit:sec-zero (Đừng thay h = 0 vào thương)
Thương $\frac{(1 + h)^2 - 1}{h}$ tại $h = 0$ là $\frac00$, không có giá trị. Nó không có nghĩa là 0, 1 hay “bất cứ số nào”. Hãy rút gọn trước, chia cho $h \ne 0$, và chỉ sau đó mới cho $h$ tiến về 0.
:::

## Góc nhọn không có hệ số góc

Không phải đường cong nào cũng có hệ số góc tại mọi điểm. Đồ thị của $|x|$ có một góc nhọn tại gốc tọa độ (@fig:sec-corner).

::: proposition prop:sec-corner (Không có hệ số góc tại góc nhọn)
Đồ thị của $y = |x|$ không có hệ số góc tại $(0, 0)$.
:::

::: proof
Hệ số góc của cát tuyến với bước $h \ne 0$ là $\frac{|h| - 0}{h}$. Nó bằng 1 khi $h > 0$ và bằng $-1$ khi $h < 0$. Lấy $h_n = \frac{(-1)^n}{n}$, dãy này dần tới 0. Hệ số góc của các cát tuyến là $-1, 1, -1, 1, \dots$, tức là $(-1)^n$, và dãy này không có giới hạn. Vậy không có số $m$ nào có tính chất của @def:sec-slope.
:::

::: figure fig:sec-corner {fig=s24-sec-corner width=0.7}
(a) Đồ thị của $y = |x|$. Mọi cát tuyến từ gốc tọa độ tới một điểm bên phải có hệ số góc 1, và mọi cát tuyến tới một điểm bên trái có hệ số góc $-1$. (b) Hệ số góc của các cát tuyến theo bước $h$. Dù bước nhỏ đến đâu, hai phía vẫn không khớp nhau, và đồ thị không có hệ số góc tại góc nhọn.
:::

Tại mọi điểm khác, $|x|$ có hệ số góc. Với $a > 0$ và $|h| < a$, điểm $a + h$ dương, nên $|a + h| - |a| = h$ và mọi hệ số góc của cát tuyến đều bằng 1. Với $a < 0$, mọi hệ số góc đều bằng $-1$.

::: pitfall pit:sec-one-side (Bảng từ một phía là chưa đủ)
Với $|x|$ tại 0, các bước $h = 1, 0.1, 0.01, 0.001$ cho các hệ số góc $1, 1, 1, 1$. Một bảng chỉ có những bước này gợi ý hệ số góc 1. Các bước bên trái cho $-1$ mỗi lần. Luôn lập bảng từ cả hai phía.
:::

::: check chk:sec-shrinking
1. Lập bảng hệ số góc của cát tuyến của $y = x^2$ tại $(3, 9)$ với $h = \pm 0.1$ và $\pm 0.01$. Chúng gợi ý hệ số góc nào? Chứng minh điều đó bằng công thức $2a + h$.
2. Một hòn đá rơi $d(t) = 5t^2$ mét trong $t$ giây. Tại $t = 2$ nó rơi nhanh đến mức nào?
3. Tìm tiếp tuyến của $y = x^2$ tại $(-2, 4)$.
4. Đồ thị của $y = |x - 2|$ có hệ số góc tại $(2, 0)$ không? Tại $(5, 3)$ thì sao?
:::
