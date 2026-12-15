---
title: "Hàm số đơn ánh"
source: content/S17-functions-and-graphs/06-inverse/01-finv-one-to-one.md
source_hash: "0c12b949"
translator: agent
reviewed_by: ""
---

Một cỗ máy chạy ngược được khi mỗi đầu ra chỉ đến từ một đầu vào. Khi đó đầu ra cho ta biết đầu vào. Trong mục này ta đặt tên cho tính chất đó, và ta học hai cách kiểm tra nó: bằng đại số và bằng đồ thị.

## Đầu vào khác nhau, đầu ra khác nhau

::: definition def:finv-one-to-one (Đơn ánh)
Một hàm số $f$ là đơn ánh khi các đầu vào khác nhau cho các đầu ra khác nhau: với mọi $x_1$ và $x_2$ thuộc tập xác định của $f$, nếu $x_1 \ne x_2$ thì $f(x_1) \ne f(x_2)$.
:::

Một hàm số **đơn ánh** không bao giờ nhận cùng một giá trị hai lần. Điều kiện trong định nghĩa có một dạng tương đương, thường dễ dùng hơn: nếu $f(x_1) = f(x_2)$ thì $x_1 = x_2$. Hai dạng này nói cùng một điều. Dạng thứ hai là mệnh đề phản đảo của dạng thứ nhất, theo ngôn ngữ của F1.

Để chứng minh $f$ là đơn ánh, ta bắt đầu từ $f(x_1) = f(x_2)$ và chỉ ra $x_1 = x_2$. Để chứng minh $f$ không là đơn ánh, một ví dụ là đủ: hai đầu vào khác nhau có cùng một đầu ra.

::: example ex:finv-test (Ba lần kiểm tra bằng đại số)
(a) $f(x) = 2x + 3$ là đơn ánh. Giả sử $2x_1 + 3 = 2x_2 + 3$. Trừ đi 3 rồi chia cho 2: $x_1 = x_2$.

(b) $g(x) = x^2$ không là đơn ánh, vì $g(-3) = 9 = g(3)$ và $-3 \ne 3$.

(c) $h(x) = \frac{1}{x - 1}$ với $x \ne 1$ là đơn ánh. Giả sử $\frac{1}{x_1 - 1} = \frac{1}{x_2 - 1}$. Cả hai vế đều khác 0, nên ta có thể lấy nghịch đảo: $x_1 - 1 = x_2 - 1$, và $x_1 = x_2$.
:::

Hàm lập phương cần một phép phân tích thành nhân tử.

::: proposition prop:finv-cube (Hàm lập phương là đơn ánh)
Hàm số $x \mapsto x^3$ với tập xác định $\mathbb{R}$ là đơn ánh.
:::

::: proof
Giả sử $x_1^3 = x_2^3$. Khi đó $0 = x_1^3 - x_2^3 = (x_1 - x_2)(x_1^2 + x_1 x_2 + x_2^2)$. Nhân tử thứ hai là
$$ x_1^2 + x_1 x_2 + x_2^2 = \left(x_1 + \frac{x_2}{2}\right)^2 + \frac34 x_2^2. $$
Nó là tổng của hai bình phương, nên nó bằng 0 chỉ khi $x_2 = 0$ và $x_1 + \frac{x_2}{2} = 0$, tức là khi $x_1 = x_2 = 0$. Vậy hoặc nhân tử thứ nhất bằng 0, hoặc $x_1 = x_2 = 0$. Trong cả hai trường hợp, $x_1 = x_2$.
:::

## Phép thử đường thẳng nằm ngang

Trên đồ thị, một đầu ra $c$ là một độ cao. Các đầu vào có đầu ra $c$ là tọa độ thứ nhất của các điểm mà đồ thị cắt đường thẳng nằm ngang $y = c$. Điều này cho ta một phép thử chỉ cần một cây thước.

::: theorem thm:finv-horizontal-line (Phép thử đường thẳng nằm ngang)
Một hàm số $f$ là đơn ánh khi và chỉ khi mỗi đường thẳng nằm ngang cắt đồ thị của $f$ tại nhiều nhất một điểm.
:::

::: proof
Cho $f$ là đơn ánh, và giả sử đường thẳng $y = c$ cắt đồ thị tại các điểm $(x_1, c)$ và $(x_2, c)$. Khi đó $f(x_1) = c = f(x_2)$, nên $x_1 = x_2$, và hai điểm đó trùng nhau.

Ngược lại, cho mỗi đường thẳng nằm ngang cắt đồ thị tại nhiều nhất một điểm, và giả sử $f(x_1) = f(x_2) = c$. Các điểm $(x_1, c)$ và $(x_2, c)$ nằm trên đồ thị và trên đường thẳng $y = c$. Vậy chúng là cùng một điểm, và $x_1 = x_2$.
:::

Phép thử đường thẳng đứng của @thm:dom-vertical-line quyết định một đường cong có phải là đồ thị của một hàm số hay không. Phép thử đường thẳng nằm ngang quyết định một hàm số có phải là đơn ánh hay không. @fig:finv-hline cho thấy cả hai trường hợp. Mỗi đường thẳng nằm ngang cắt đồ thị của $y = x^3$ đúng một lần. Đường thẳng $y = 4$ cắt parabol $y = x^2$ hai lần, tại $x = -2$ và $x = 2$.

::: figure fig:finv-hline {fig=s17-finv-hline width=1}
(a) Mỗi đường thẳng nằm ngang cắt đồ thị của $y = x^3$ một lần, nên hàm lập phương là đơn ánh. (b) Đường thẳng $y = 4$ cắt đồ thị của $y = x^2$ tại $(-2, 4)$ và $(2, 4)$, nên hàm bình phương không là đơn ánh.
:::

## Hàm số đồng biến và hàm số nghịch biến

Một đồ thị luôn đi lên từ trái sang phải thì vượt qua phép thử đường thẳng nằm ngang: sau khi đạt tới một độ cao, nó leo lên trên độ cao đó và không bao giờ quay lại. Ta làm cho điều này trở nên chính xác.

::: definition def:finv-monotone (Đồng biến và nghịch biến)
Cho $I$ là một tập số nằm trong tập xác định của $f$. Hàm số $f$ đồng biến trên $I$ khi với mọi $x_1$ và $x_2$ thuộc $I$, $x_1 < x_2$ kéo theo $f(x_1) < f(x_2)$. Nó nghịch biến trên $I$ khi $x_1 < x_2$ kéo theo $f(x_1) > f(x_2)$.
:::

Một hàm số **đồng biến** là một hàm số đồng biến trên toàn bộ tập xác định của nó, và một hàm số **nghịch biến** là một hàm số nghịch biến trên toàn bộ tập xác định của nó. Chẳng hạn, $2x + 3$ đồng biến, và $-x + 5$ nghịch biến. Một hàm số bậc nhất $mx + b$ đồng biến khi $m > 0$, nghịch biến khi $m < 0$, và không đồng biến cũng không nghịch biến khi $m = 0$.

::: proposition prop:finv-square-increasing (Hàm bình phương ở mỗi phía của 0)
Hàm số $x \mapsto x^2$ đồng biến trên $[0, \infty)$ và nghịch biến trên $(-\infty, 0]$.
:::

::: proof
Giả sử $0 \le x_1 < x_2$. Khi đó $x_2^2 - x_1^2 = (x_2 - x_1)(x_2 + x_1)$. Nhân tử thứ nhất dương, và nhân tử thứ hai dương vì $x_2 > 0$. Vậy $x_1^2 < x_2^2$.

Giả sử $x_1 < x_2 \le 0$. Khi đó $-x_1 > -x_2 \ge 0$, và phần thứ nhất cho $(-x_2)^2 < (-x_1)^2$, tức là $x_2^2 < x_1^2$.
:::

::: proposition prop:finv-monotone (Hàm số đồng biến là đơn ánh)
Một hàm số đồng biến trên tập xác định của nó là đơn ánh. Một hàm số nghịch biến trên tập xác định của nó là đơn ánh.
:::

::: proof
Cho $f$ đồng biến, và cho $x_1 \ne x_2$ thuộc tập xác định của nó. Một trong hai số nhỏ hơn số kia. Nếu $x_1 < x_2$ thì $f(x_1) < f(x_2)$. Nếu $x_2 < x_1$ thì $f(x_2) < f(x_1)$. Trong cả hai trường hợp, $f(x_1) \ne f(x_2)$. Chứng minh cho hàm số nghịch biến cũng vậy, với các bất đẳng thức giữa các giá trị được đảo chiều.
:::

::: example ex:finv-sum-increasing (Tổng của các hàm số đồng biến)
Chứng minh rằng $f(x) = x^3 + x$ là đơn ánh.

Giả sử $x_1 < x_2$. Như trong chứng minh của @prop:finv-cube, $x_2^3 - x_1^3 = (x_2 - x_1)(x_1^2 + x_1 x_2 + x_2^2)$. Nhân tử thứ nhất dương. Nhân tử thứ hai cũng dương, vì nó bằng 0 chỉ khi $x_1 = x_2 = 0$. Vậy $x_1^3 < x_2^3$, và hàm lập phương đồng biến. Ngoài ra $x_1 < x_2$. Cộng hai bất đẳng thức: $x_1^3 + x_1 < x_2^3 + x_2$. Vậy $f$ đồng biến, và theo @prop:finv-monotone nó là đơn ánh.
:::

::: pitfall pit:finv-monotone-converse (Đơn ánh nhưng không đồng biến)
Mệnh đề đảo của @prop:finv-monotone là sai. Hàm số $h(x) = \frac1x$ với $x \ne 0$ là đơn ánh, theo cùng lập luận như trong @ex:finv-test. Nó nghịch biến trên $(-\infty, 0)$ và trên $(0, \infty)$. Nhưng nó không nghịch biến trên toàn bộ tập xác định: $-1 < 1$ và $h(-1) = -1 < 1 = h(1)$. Nó cũng không đồng biến, vì $1 < 2$ và $h(1) > h(2)$.
:::

::: check chk:finv-one-to-one
1. Những hàm số nào sau đây là đơn ánh? Hãy đưa ra một chứng minh hoặc hai đầu vào có cùng một đầu ra: $5 - 3x$, $x^2 - 2x$, $\frac{2}{x + 4}$ và $|x - 1|$.
2. Dùng phép thử đường thẳng nằm ngang để giải thích vì sao một parabol $y = ax^2 + bx + c$ với $a \ne 0$ không bao giờ là đơn ánh trên $\mathbb{R}$.
3. Chứng minh rằng $f(x) = (x - 2)^2$ đồng biến trên $[2, \infty)$.
:::
