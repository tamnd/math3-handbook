---
title: "Trên một đoạn"
source: content/S15-polynomials-and-quadratic-equations/10-max-min/05-mm-interval.md
source_hash: "49f19b2d"
translator: agent
reviewed_by: ""
---

Trong các bài toán thực tế, biến thường có giới hạn. Một chiều rộng nằm giữa hai giá trị, hoặc một thời điểm nằm giữa lúc bắt đầu và lúc kết thúc của một chuyển động. Khi đó đỉnh có thể nằm ngoài các giá trị cho phép, và câu trả lời thay đổi. Ta viết $p \le x \le q$ cho đoạn gồm các số từ $p$ tới $q$.

## Đồng biến và nghịch biến

Một parabol quay lên trên đi xuống ở bên trái đỉnh và đi lên ở bên phải đỉnh. Trước hết ta chứng minh điều này.

::: proposition prop:mm-monotone (Giảm, rồi tăng)
Cho $a > 0$, cho $f(x) = ax^2 + bx + c$, và cho $h = -\frac{b}{2a}$.

1. Nếu $h \le x_1 < x_2$, thì $f(x_1) < f(x_2)$: ở bên phải $h$, hàm số đồng biến.
2. Nếu $x_1 < x_2 \le h$, thì $f(x_1) > f(x_2)$: ở bên trái $h$, hàm số nghịch biến.
:::

::: proof
Viết $f(x) = a(x - h)^2 + k$. Khi đó
$$ f(x_2) - f(x_1) = a\left((x_2 - h)^2 - (x_1 - h)^2\right) = a(x_2 - x_1)(x_2 + x_1 - 2h). $$
Ở đây $a > 0$ và $x_2 - x_1 > 0$. Trong phần 1, $x_2 > h$ và $x_1 \ge h$, nên $x_2 + x_1 - 2h > 0$, và hiệu là số dương. Trong phần 2, $x_1 < h$ và $x_2 \le h$, nên $x_2 + x_1 - 2h < 0$, và hiệu là số âm.
:::

Khi $a < 0$ các từ đổi chỗ cho nhau: hàm số đồng biến ở bên trái $h$ và nghịch biến ở bên phải nó. Hãy áp dụng @prop:mm-monotone cho $-f$.

## Ba trường hợp

::: theorem thm:mm-interval (Giá trị lớn nhất và nhỏ nhất trên một đoạn)
Cho $a > 0$, cho $f(x) = ax^2 + bx + c$, cho $h = -\frac{b}{2a}$, và cho $p < q$. Trên đoạn $p \le x \le q$:

1. Giá trị nhỏ nhất của $f$ là $f(h)$ nếu $p \le h \le q$, là $f(p)$ nếu $h < p$, và là $f(q)$ nếu $h > q$.
2. Giá trị lớn nhất của $f$ là số lớn hơn trong hai số $f(p)$ và $f(q)$.
:::

::: proof
*Trường hợp $h < p$.* Toàn bộ đoạn nằm ở bên phải $h$. Theo @prop:mm-monotone, $f$ đồng biến ở đó, nên $f(p) \le f(x) \le f(q)$ với $p \le x \le q$. Giá trị nhỏ nhất là $f(p)$, và giá trị lớn nhất là $f(q)$, là số lớn hơn.

*Trường hợp $h > q$.* Toàn bộ đoạn nằm ở bên trái $h$, và $f$ nghịch biến ở đó. Giá trị nhỏ nhất là $f(q)$, và giá trị lớn nhất là $f(p)$, là số lớn hơn.

*Trường hợp $p \le h \le q$.* Theo @thm:mm-quadratic-extreme, $f(x) \ge f(h)$ với mọi $x$, và $h$ thuộc đoạn. Vậy giá trị nhỏ nhất là $f(h)$. Với giá trị lớn nhất, cho $x$ thuộc đoạn. Nếu $x \le h$, thì $f$ nghịch biến trên $p \le x \le h$, nên $f(x) \le f(p)$. Nếu $x \ge h$, thì $f$ đồng biến trên $h \le x \le q$, nên $f(x) \le f(q)$. Trong cả hai trường hợp $f(x)$ không lớn hơn số lớn hơn trong hai số $f(p)$ và $f(q)$, và số này là một giá trị của $f$ trên đoạn.
:::

Khi $a < 0$, giá trị lớn nhất là $f(h)$ khi đỉnh thuộc đoạn, và giá trị nhỏ nhất là số nhỏ hơn trong hai số $f(p)$ và $f(q)$.

::: example ex:mm-interval
Cho $f(x) = x^2 - 4x + 1$, với $h = 2$ và $f(2) = -3$ (@fig:mm-interval).

(a) Trên $0 \le x \le 5$: đỉnh nằm bên trong. Giá trị nhỏ nhất là $-3$, tại $x = 2$. Hai đầu mút cho $f(0) = 1$ và $f(5) = 6$, nên giá trị lớn nhất là $6$, tại $x = 5$.

(b) Trên $3 \le x \le 5$: đỉnh nằm ở bên trái. Hàm số đồng biến, nên giá trị nhỏ nhất là $f(3) = -2$ và giá trị lớn nhất là $f(5) = 6$.

(c) Trên $-2 \le x \le 1$: đỉnh nằm ở bên phải. Hàm số nghịch biến, nên giá trị nhỏ nhất là $f(1) = -2$ và giá trị lớn nhất là $f(-2) = 13$.
:::

::: figure fig:mm-interval {fig=s15-mm-interval width=1}
Hàm số $y = x^2 - 4x + 1$ trên ba đoạn, vẽ bằng nét liền; phần còn lại của parabol vẽ bằng nét đứt. (a) $0 \le x \le 5$: điểm thấp nhất là đỉnh. (b) $3 \le x \le 5$: điểm thấp nhất là đầu mút bên trái. (c) $-2 \le x \le 1$: điểm thấp nhất là đầu mút bên phải.
:::

::: pitfall pit:mm-vertex-outside
Đỉnh cho giá trị nhỏ nhất trên một đoạn chỉ khi nó thuộc đoạn đó. Luôn kiểm tra $h$ nằm ở đâu trước khi bạn dùng $f(h)$.
:::

## Một bức tường ngắn

::: example ex:mm-wall
Bác nông dân ở phần mở đầu chương thấy rằng bức tường của nhà kho chỉ dài 16 m. Bây giờ chuồng lớn nhất là bao nhiêu?

Cạnh dọc theo tường phải vừa: $40 - 2x \le 16$, nên $x \ge 12$. Ngoài ra $x < 20$. Đỉnh $x = 10$ của $A(x) = -2x^2 + 40x$ nằm ở bên trái các giá trị cho phép. Vì $a < 0$, hàm số $A$ nghịch biến ở bên phải đỉnh. Vậy diện tích lớn nhất đạt tại đầu mút bên trái: $A(12) = 12 \cdot 16 = 192\ \text{m}^2$ (@fig:mm-wall).
:::

::: figure fig:mm-wall {fig=s15-mm-wall width=0.8}
Diện tích $A(x) = x(40 - 2x)$ của chuồng, vẽ nét liền trên các giá trị cho phép $12 \le x < 20$. Đỉnh $(10, 200)$ nằm ngoài các giá trị đó, và diện tích lớn nhất được phép là $A(12) = 192$.
:::

## Điểm gần nhất của một đường thẳng

::: example ex:mm-distance
Điểm nào của đường thẳng $y = 10 - 2x$ gần gốc tọa độ $O$ nhất?

Một điểm của đường thẳng là $P = (x, 10 - 2x)$. Theo định lí Pythagoras, bình phương khoảng cách từ nó tới $O$ là
$$ d^2 = x^2 + (10 - 2x)^2 = 5x^2 - 40x + 100 = 5(x - 4)^2 + 20. $$
Giá trị nhỏ nhất của $d^2$ là $20$, tại $x = 4$. Một khoảng cách không bao giờ âm, nên $d^2$ nhỏ nhất cho $d$ nhỏ nhất. Điểm gần nhất là $(4, 2)$, và khoảng cách từ nó tới gốc tọa độ là $\sqrt{20} = 2\sqrt5$ (@fig:mm-distance).
:::

::: figure fig:mm-distance {fig=s15-mm-distance width=0.7}
Đường thẳng $y = 10 - 2x$, gốc tọa độ $O$, và ba đoạn thẳng từ $O$ tới các điểm của đường thẳng. Đoạn ngắn nhất đi tới $(4, 2)$ và có độ dài $2\sqrt5$. Nó cắt đường thẳng theo một góc vuông.
:::

Hình vẽ cho thấy đoạn ngắn nhất cắt đường thẳng theo một góc vuông. Hệ số góc của $OP$ là $\frac{2}{4} = \frac12$, và hệ số góc của đường thẳng là $-2$. Tích của chúng là $-1$.

::: pitfall pit:mm-distance-square
Để tìm khoảng cách nhỏ nhất, hãy làm cho bình phương khoảng cách nhỏ nhất. Bình phương không có dấu căn và là một hàm số bậc hai. Cách này đúng vì với $d \ge 0$, $d^2$ nhỏ hơn có nghĩa là $d$ nhỏ hơn.
:::

::: check chk:mm-interval
1. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $x^2 - 2x - 3$ trên (a) $-2 \le x \le 2$ (b) $2 \le x \le 4$.
2. Tìm giá trị lớn nhất của $-x^2 + 6x$ trên $0 \le x \le 2$.
3. Tìm điểm của đường thẳng $y = x + 2$ gần gốc tọa độ nhất.
:::
