---
title: "Giá trị tuyệt đối là một khoảng cách"
source: content/S17-functions-and-graphs/04-absolute-value-functions/01-abs-distance.md
source_hash: "787bdc6c"
translator: agent
reviewed_by: ""
---

Trong S10, giá trị tuyệt đối $|a|$ là khoảng cách từ số $a$ đến 0 trên trục số (@def:opp-absolute-value). Vậy $|-5| = 5$ và $|5| = 5$. Trong mục này ta biến hình ảnh đó thành một công thức, và ta chứng minh các quy tắc mà phần còn lại của chương sử dụng.

## Công thức theo hai trường hợp

Các quy tắc của S10 (@prop:opp-abs-rules) đã chứa sẵn công thức. Một số dương hoặc bằng 0 là khoảng cách của chính nó đến 0. Một số âm $a$ nằm bên trái 0, cách 0 một khoảng $-a$ đơn vị.

::: proposition prop:abs-cases (Giá trị tuyệt đối theo hai trường hợp)
Với mọi số thực $a$,
$$|a| = \begin{cases} a & \text{nếu } a \ge 0, \\ -a & \text{nếu } a < 0. \end{cases}$$
:::

Dòng thứ hai thường gây ngạc nhiên: $|a| = -a$ với $a$ âm. Dấu “trừ” trong $-a$ không làm cho kết quả âm. Với $a = -7$, công thức cho $-a = -(-7) = 7$.

::: example ex:abs-cases-use (Bỏ dấu giá trị tuyệt đối)
Viết $|x - 4|$ không dùng dấu giá trị tuyệt đối.

Số ở bên trong là $x - 4$. Nó dương hoặc bằng 0 khi $x \ge 4$, và âm khi $x < 4$. Vậy
$$|x - 4| = \begin{cases} x - 4 & \text{nếu } x \ge 4, \\ 4 - x & \text{nếu } x < 4. \end{cases}$$
Với $x = 1$, dòng thứ hai cho $4 - 1 = 3$, và đúng là $|1 - 4| = |-3| = 3$.
:::

## Khoảng cách giữa hai số

Khoảng cách từ $a$ đến $b$ trên trục số là độ dài của đoạn thẳng nối chúng. Nó bằng số lớn hơn trừ đi số nhỏ hơn.

::: proposition prop:abs-distance (Khoảng cách trên trục số)
Với mọi số thực $a$ và $b$, khoảng cách giữa $a$ và $b$ trên trục số là $|a - b|$. Ngoài ra $|a - b| = |b - a|$.
:::

::: proof
Nếu $a \ge b$, khoảng cách là $a - b$. Số này dương hoặc bằng 0, nên nó bằng $|a - b|$ theo @prop:abs-cases. Nếu $a < b$, khoảng cách là $b - a$. Khi đó $a - b$ âm, nên $|a - b| = -(a - b) = b - a$ theo @prop:abs-cases. Trong cả hai trường hợp, khoảng cách là $|a - b|$. Khoảng cách từ $a$ đến $b$ bằng khoảng cách từ $b$ đến $a$, nên $|a - b| = |b - a|$.
:::

@fig:abs-distance cho thấy hai ví dụ. Khoảng cách giữa $-2$ và 3 là $|-2 - 3| = |-5| = 5$. Khoảng cách giữa $-4$ và $-1$ là $|-4 - (-1)| = |-3| = 3$.

::: figure fig:abs-distance {fig=s17-abs-distance width=0.8}
(a) Khoảng cách giữa $-2$ và 3 là $|-2 - 3| = 5$. (b) Khoảng cách giữa $-4$ và $-1$ là $|-4 - (-1)| = 3$.
:::

Cách đọc này biến nhiều câu thành công thức. “Số $x$ cách 5 chưa đến 2 đơn vị” trở thành $|x - 5| < 2$. “Số $x$ cách $-1$ đúng 3 đơn vị” trở thành $|x - (-1)| = 3$, tức là $|x + 1| = 3$. Dấu ở bên trong dấu giá trị tuyệt đối ngược với dấu của điểm: $|x + 1|$ là khoảng cách từ $x$ đến $-1$.

::: example ex:abs-distance-read (Đọc dấu giá trị tuyệt đối như một khoảng cách)
Tìm mọi $x$ với $|x + 1| = 3$.

Phương trình nói rằng $x$ cách $-1$ đúng 3 đơn vị. Trên trục số, ta đi 3 đơn vị sang bên phải của $-1$ và 3 đơn vị sang bên trái. Vậy $x = 2$ hoặc $x = -4$. Kiểm tra: $|2 + 1| = 3$ và $|-4 + 1| = |-3| = 3$.
:::

## Tích và thương

Giá trị tuyệt đối của một tích là tích các giá trị tuyệt đối. Chứng minh dùng căn bậc hai của một bình phương từ S15: $\sqrt{a^2} = |a|$ với mọi $a$ (@prop:surd-sqrt-square).

::: proposition prop:abs-product (Tích và thương)
Với mọi số thực $a$ và $b$, $|ab| = |a| \cdot |b|$. Nếu $b \ne 0$ thì $\left|\frac ab\right| = \frac{|a|}{|b|}$.
:::

::: proof
Theo @prop:surd-sqrt-square, $|ab| = \sqrt{(ab)^2} = \sqrt{a^2 b^2}$. Căn bậc hai của tích hai số dương hoặc bằng 0 là tích các căn bậc hai, nên $\sqrt{a^2 b^2} = \sqrt{a^2} \cdot \sqrt{b^2} = |a| \cdot |b|$.

Với thương, đặt $q = \frac ab$. Khi đó $a = qb$, nên $|a| = |q| \cdot |b|$ theo phần thứ nhất. Vì $b \ne 0$ nên cũng có $|b| \ne 0$, và $|q| = \frac{|a|}{|b|}$.
:::

Hai trường hợp đặc biệt hay gặp. Với $b = -1$ ta được $|-a| = |a|$, quy tắc của S10. Với $a = b$ ta được $|a^2| = |a|^2$, và vì $a^2 \ge 0$, điều này là $a^2 = |a|^2$.

::: example ex:abs-factor-out (Đưa một thừa số ra ngoài dấu giá trị tuyệt đối)
Theo @prop:abs-product, $|2x - 6| = |2(x - 3)| = 2|x - 3|$ và $|-3x| = 3|x|$. Ngoài ra $|5 - x| = |-(x - 5)| = |x - 5|$. Khoảng cách từ $x$ đến 5 bằng khoảng cách từ 5 đến $x$.
:::

## Bất đẳng thức tam giác

Với tổng thì không có dấu bằng. Lấy $a = 3$ và $b = -5$. Khi đó $|a + b| = |-2| = 2$, nhưng $|a| + |b| = 8$. Ở đây tổng các giá trị tuyệt đối quá lớn. Nó không bao giờ quá nhỏ.

::: theorem thm:abs-triangle (Bất đẳng thức tam giác)
Với mọi số thực $a$ và $b$, $|a + b| \le |a| + |b|$. Dấu bằng xảy ra khi và chỉ khi $ab \ge 0$, tức là khi $a$ và $b$ không trái dấu.
:::

::: proof
Cả hai vế đều dương hoặc bằng 0, nên ta so sánh bình phương của chúng. Theo @prop:abs-product, $|a|^2 = a^2$, $|b|^2 = b^2$ và $|a| \cdot |b| = |ab|$. Vậy
$$(|a| + |b|)^2 - |a + b|^2 = a^2 + 2|ab| + b^2 - (a^2 + 2ab + b^2) = 2(|ab| - ab).$$
Theo @prop:abs-cases, $|ab| - ab = 0$ khi $ab \ge 0$, và $|ab| - ab = -2ab > 0$ khi $ab < 0$. Vậy hiệu của hai bình phương dương hoặc bằng 0, và nó bằng 0 khi và chỉ khi $ab \ge 0$.

Còn lại việc đi từ các bình phương về các số. Đặt $u = |a + b|$ và $v = |a| + |b|$, cả hai đều dương hoặc bằng 0. Nếu $u > v$ thì $u^2 > v^2$, vì $u^2 - v^2 = (u - v)(u + v)$ và cả hai thừa số đều dương. Ta đã chứng minh $u^2 \le v^2$, nên $u \le v$. Theo cùng cách đó, $u^2 = v^2$ cho $u = v$, và $u = v$ cho $u^2 = v^2$. Vậy dấu bằng xảy ra khi và chỉ khi $ab \ge 0$.
:::

Cái tên đến từ hình học. Trong một tam giác, một cạnh không bao giờ dài hơn tổng hai cạnh còn lại. Trên trục số, đường đi từ 0 đến $a$ rồi đi tiếp một đoạn $b$ có độ dài $|a| + |b|$. Nó kết thúc tại $a + b$, điểm cách 0 một khoảng $|a + b|$. Đường đi dài hơn khi nó quay ngược lại, và điều này xảy ra khi $a$ và $b$ trái dấu.

::: example ex:abs-triangle-use (Một cận trên nhờ bất đẳng thức tam giác)
Cho $|x| \le 2$. Tìm một cận trên của $|x^2 - 3x + 1|$.

Dùng @thm:abs-triangle hai lần và @prop:abs-product,
$$|x^2 - 3x + 1| \le |x^2| + |3x| + 1 = |x|^2 + 3|x| + 1 \le 4 + 6 + 1 = 11.$$
Cận 11 đạt được tại $x = -2$: $4 + 6 + 1 = 11$. Tại đó cả ba hạng tử đều dương.
:::

::: pitfall pit:abs-minus-x (Dấu giá trị tuyệt đối không xóa các dấu trừ)
Một lỗi hay gặp là “$|-x| = x$” hay “$|a - b| = a + b$”. Dấu giá trị tuyệt đối không biến mọi dấu trừ thành dấu cộng. Quy tắc là $|-x| = |x|$, và $|-x| = x$ chỉ đúng với $x \ge 0$. Với $x = -3$, $|-x| = 3$, không phải $-3$. Theo cùng cách đó, $|a - b|$ là một khoảng cách, và $|a + b| = |a| + |b|$ chỉ đúng khi $a$ và $b$ không trái dấu.
:::

::: check chk:abs-distance
1. Viết $|2x + 5|$ không dùng dấu giá trị tuyệt đối, theo hai trường hợp.
2. Tìm khoảng cách giữa $-3.5$ và 2, và giữa $-7$ và $-12$.
3. Viết câu “số $t$ cách $-2$ nhiều nhất 4 đơn vị” bằng giá trị tuyệt đối.
4. Tìm $a$ và $b$ với $|a + b| < |a| + |b|$, và tìm $a$ và $b$ với $|a + b| = |a| + |b|$ và $a \ne b$.
:::
