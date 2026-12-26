---
title: Các tiên đề của trường sắp thứ tự
source: content/N1-calculus/01-real-numbers/02-ordered-field.md
source_hash: "d6982340"
translator: agent
reviewed_by: ""
---

Đại số ở phổ thông dùng một danh sách ngắn các quy tắc, như $a + b = b + a$ và “nếu $a < b$ thì $a + c < b + c$”. Ta viết đầy đủ danh sách này, vì mọi chứng minh trong tập sách đều dựa vào nó. Danh sách có ba nhóm: các quy tắc của hai phép toán, các quy tắc của thứ tự, và ở @sec:completeness-axiom thêm một quy tắc cho các lỗ hổng.

::: definition def:reals-ordered-field (Trường sắp thứ tự)
Một **trường sắp thứ tự** là một tập $F$ cùng với hai phần tử $0 \neq 1$, hai phép toán $+$ và $\cdot$, và một quan hệ $<$, sao cho các quy tắc sau đúng với mọi $x, y, z$ thuộc $F$.

- (A1) $x + y = y + x$ và $(x + y) + z = x + (y + z)$.
- (A2) $x + 0 = x$.
- (A3) Mỗi $x$ có một phần tử đối $-x$ với $x + (-x) = 0$.
- (M1) $xy = yx$ và $(xy)z = x(yz)$.
- (M2) $x \cdot 1 = x$.
- (M3) Mỗi $x \neq 0$ có một phần tử nghịch đảo $x^{-1}$ với $x x^{-1} = 1$.
- (D) $x(y + z) = xy + xz$.
- (O1) Có đúng một trong ba điều $x < y$, $x = y$, $y < x$ xảy ra.
- (O2) Nếu $x < y$ và $y < z$ thì $x < z$.
- (O3) Nếu $x < y$ thì $x + z < y + z$.
- (O4) Nếu $x < y$ và $0 < z$ thì $xz < yz$.
:::

::: lean def:reals-ordered-field
:::

Các quy tắc từ A1 đến D làm cho $F$ thành một trường: chúng cho phép bạn cộng, trừ, nhân và chia. Các quy tắc từ O1 đến O4 làm cho $F$ thành một trường sắp thứ tự. Ta viết $x - y$ thay cho $x + (-y)$, $x / y$ thay cho $x y^{-1}$, $x > y$ thay cho $y < x$, và $x \le y$ thay cho “$x < y$ hoặc $x = y$”. Một số $x$ là dương khi $x > 0$ và là âm khi $x < 0$.

Tập các số hữu tỉ $\mathbb{Q}$ với các phép toán và thứ tự thông thường là một trường sắp thứ tự. Trường các số thực mà mục sau đưa vào cũng vậy. Tập $\{0, 1\}$ với $1 + 1 = 0$ là một trường, nhưng nó không có thứ tự nào tuân theo O1 đến O4, như @ex:reals-no-order chỉ ra.

## Các quy tắc suy ra

Mọi quy tắc của đại số phổ thông về phương trình và bất đẳng thức đều suy ra từ mười một tiên đề này. Ta chứng minh một số quy tắc ở đây để bạn thấy phương pháp, và để các quy tắc khác cho phần bài tập.

::: proposition prop:reals-order-rules (Các quy tắc về thứ tự)
Trong một trường sắp thứ tự, với mọi $x, y, z$:

1. $0 \cdot x = 0$ và $(-1)x = -x$.
2. Nếu $x < y$ thì $-y < -x$. Đặc biệt, $x > 0$ khi và chỉ khi $-x < 0$.
3. $x^2 \ge 0$, dấu bằng chỉ xảy ra khi $x = 0$. Đặc biệt, $1 > 0$.
4. Nếu $x < y$ và $z < 0$ thì $xz > yz$.
5. Nếu $0 < x < y$ thì $0 < 1/y < 1/x$.
6. Nếu $x \le y$ và $u \le v$ thì $x + u \le y + v$.
:::

::: proof
1. Theo D và A2, $0 \cdot x = (0 + 0) x = 0 \cdot x + 0 \cdot x$. Cộng $-(0 \cdot x)$ vào hai vế, ta được $0 = 0 \cdot x$. Khi đó $x + (-1)x = (1 + (-1))x = 0 \cdot x = 0$, nên $(-1)x$ là phần tử đối của $x$. (Phần tử đối là duy nhất: nếu $x + a = 0$ và $x + b = 0$ thì $a = a + (x + b) = (a + x) + b = b$.)
2. Theo O3, cộng $-x - y$ vào hai vế của $x < y$. Ta được $-y < -x$.
3. Nếu $x > 0$ thì O4 với $z = x$ cho $x \cdot x > 0 \cdot x = 0$. Nếu $x < 0$ thì $-x > 0$ theo phần 2, và $x^2 = (-x)^2 > 0$, vì $(-x)(-x) = (-1)(-1)x^2$ và $(-1)(-1) = -(-1) = 1$. Nếu $x = 0$ thì $x^2 = 0$. Ta có $1 = 1^2$ và $1 \neq 0$, nên $1 > 0$.
4. Theo phần 2, $-z > 0$. O4 cho $x(-z) < y(-z)$, tức là $-xz < -yz$, và phần 2 biến điều này thành $yz < xz$.
5. Trước hết $1/x > 0$: nếu $1/x < 0$ thì phần 4 cho $1 = x \cdot (1/x) < 0$, mâu thuẫn với phần 3. Tương tự, $1/y > 0$. Nhân hai vế của $x < y$ với số dương $1/(xy)$ theo O4. Ta được $1/y < 1/x$.
6. O3 cho $x + u \le y + u$ và $y + u \le y + v$, và O2 nối hai bất đẳng thức lại.
:::

::: lean prop:reals-order-rules
:::

::: example ex:reals-no-order (Một trường không có thứ tự)
Cho $F = \{0, 1\}$ với $1 + 1 = 0$. Giả sử $F$ có một thứ tự thỏa O1 đến O4. Phần 3 của @prop:reals-order-rules cho $1 > 0$. Khi đó O3 cho $1 + 1 > 0 + 1 = 1 > 0$, nên $1 + 1 > 0$ theo O2. Nhưng $1 + 1 = 0$, và O1 không cho phép $0 > 0$. Vậy không có thứ tự nào như thế. Cùng lập luận đó chứng tỏ rằng trong một trường sắp thứ tự, các số $1$, $1 + 1$, $1 + 1 + 1$, v.v. đều khác nhau và đều dương. Vậy một trường sắp thứ tự chứa một bản sao của $\mathbb{N}$, của $\mathbb{Z}$ và của $\mathbb{Q}$.
:::

## Giá trị tuyệt đối

Trên trục số, một số có một độ lớn và một phía. Giá trị tuyệt đối bỏ qua phía.

::: definition def:reals-absolute-value (Giá trị tuyệt đối)
**Giá trị tuyệt đối** của $x$ trong một trường sắp thứ tự là
$$ \lvert x \rvert = \begin{cases} x & \text{nếu } x \ge 0, \\ -x & \text{nếu } x < 0 . \end{cases} $$
Khoảng cách giữa $x$ và $y$ là $\lvert x - y \rvert$.
:::

::: lean def:reals-absolute-value
:::

Vậy $\lvert 3 \rvert = 3$, $\lvert -3 \rvert = 3$ và $\lvert 0 \rvert = 0$. Khoảng cách giữa $-2$ và $3$ là $\lvert -2 - 3 \rvert = 5$, đúng bằng số bước đơn vị đi từ số này tới số kia. @fig:reals-abs-distance vẽ hai khoảng cách và tập các điểm cách một điểm cho trước không quá một khoảng cách cho trước.

::: figure fig:reals-abs-distance {fig=n1-abs-distance width=1}
Giá trị tuyệt đối là khoảng cách. (a) $\lvert x - y \rvert$ là độ dài đoạn thẳng từ $x$ đến $y$, theo thứ tự nào cũng được: $\lvert -2 - 3 \rvert = \lvert 3 - (-2) \rvert = 5$. (b) Các điểm $x$ với $\lvert x - 1 \rvert < 2$ lấp đầy khoảng mở từ $-1$ đến $3$, bán kính 2 quanh 1.
:::

Các quy tắc dưới đây suy ra từ định nghĩa bằng cách xét hai trường hợp $x \ge 0$ và $x < 0$.

::: proposition prop:reals-abs-rules (Các quy tắc về giá trị tuyệt đối)
Với mọi $x, y$ và mỗi $a \ge 0$:

1. $\lvert x \rvert \ge 0$, dấu bằng chỉ xảy ra khi $x = 0$, và $\lvert -x \rvert = \lvert x \rvert$.
2. $-\lvert x \rvert \le x \le \lvert x \rvert$.
3. $\lvert xy \rvert = \lvert x \rvert \, \lvert y \rvert$.
4. $\lvert x \rvert \le a$ khi và chỉ khi $-a \le x \le a$. Điều này vẫn đúng khi dùng $<$ ở cả hai chỗ.
:::

::: lean prop:reals-abs-rules
:::

Phần 4 biến một mệnh đề về khoảng cách thành hai bất đẳng thức không có giá trị tuyệt đối. Thay $x$ bằng $x - c$, nó trở thành
$$ \lvert x - c \rvert < r \quad \Longleftrightarrow \quad c - r < x < c + r . $$ {#eq:reals-abs-interval}
Dạng này trở lại trong mọi chương của tập sách: “$x$ cách $c$ không quá $r$”.

::: example ex:reals-abs-solve (Bất đẳng thức chứa giá trị tuyệt đối)
1. $\lvert 2x - 5 \rvert < 3$ nghĩa là $-3 < 2x - 5 < 3$, nên $2 < 2x < 8$ và $1 < x < 4$.
2. $\lvert x - 1 \rvert < \lvert x + 1 \rvert$ nói rằng $x$ gần 1 hơn gần $-1$. Cả hai vế đều không âm, nên ta có thể bình phương chúng: $x^2 - 2x + 1 < x^2 + 2x + 1$, tức là $x > 0$. Hình vẽ cũng cho cùng kết quả: các điểm gần 1 hơn gần $-1$ nằm bên phải trung điểm 0.
3. $\lvert x^2 - 4 \rvert \le 5$ nghĩa là $-5 \le x^2 - 4 \le 5$, nên $x^2 \le 9$, tức là $-3 \le x \le 3$. Bất đẳng thức bên trái $x^2 \ge -1$ đúng với mọi $x$.
:::

## Bất đẳng thức tam giác

::: theorem thm:reals-triangle (Bất đẳng thức tam giác)
Với mọi $x$ và $y$ trong một trường sắp thứ tự, $\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert$.
:::

::: proof
Theo phần 2 của @prop:reals-abs-rules, $-\lvert x \rvert \le x \le \lvert x \rvert$ và $-\lvert y \rvert \le y \le \lvert y \rvert$. Cộng hai dòng này theo phần 6 của @prop:reals-order-rules:
$$ -\bigl(\lvert x \rvert + \lvert y \rvert\bigr) \le x + y \le \lvert x \rvert + \lvert y \rvert . $$
Phần 4 của @prop:reals-abs-rules, với $a = \lvert x \rvert + \lvert y \rvert$, biến điều này thành $\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert$.
:::

::: lean thm:reals-triangle
:::

@fig:reals-triangle-inequality cho thấy khi nào hai vế bằng nhau. Nếu $x$ và $y$ cùng hướng, các bước cộng dồn lại và dấu bằng xảy ra. Nếu chúng ngược hướng, một phần của bước này triệt tiêu bước kia, và vế trái nhỏ hơn. Với $x = 5$ và $y = -2$, vế trái bằng $3$ và vế phải bằng $7$.

::: figure fig:reals-triangle-inequality {fig=n1-triangle-inequality width=1}
Bất đẳng thức tam giác trên một đường thẳng. Mỗi số được vẽ như một bước đi từ 0. (a) $x = 3$ và $y = 2$ cùng hướng: $\lvert x + y \rvert = 5 = \lvert x \rvert + \lvert y \rvert$. (b) $x = 5$ và $y = -2$ ngược hướng: $\lvert x + y \rvert = 3 < 7 = \lvert x \rvert + \lvert y \rvert$.
:::

Tên gọi này đến từ mặt phẳng, ở đó ba cạnh của một tam giác tuân theo cùng quy tắc (tập A1 chứng minh điều này cho vectơ). Trên đường thẳng, ta dùng nó nhiều nhất cho khoảng cách. Thay $x$ và $y$ bằng $x - z$ và $z - y$, ta được
$$ \lvert x - y \rvert \le \lvert x - z \rvert + \lvert z - y \rvert , $$ {#eq:reals-triangle-distance}
nên một chuyến đi từ $x$ đến $y$ có dừng lại ở $z$ không bao giờ ngắn hơn chuyến đi thẳng. Ở Chương 2, đây là bước biến “$a_n$ gần $L$ và $L$ gần $M$” thành “$a_n$ gần $M$”.

::: check chk:ordered-field
1. Khi đã biết $1 > 0$, tiên đề nào cho $x + 1 > x$?
2. Giải $\lvert x + 2 \rvert \le 1$ và viết đáp số dưới dạng hai bất đẳng thức.
3. Tìm $x$ và $y$ với $\lvert x + y \rvert = 1$ và $\lvert x \rvert + \lvert y \rvert = 9$.
:::
