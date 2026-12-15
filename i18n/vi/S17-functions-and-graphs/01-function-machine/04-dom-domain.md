---
title: "Khoảng và tập xác định tự nhiên"
source: content/S17-functions-and-graphs/01-function-machine/04-dom-domain.md
source_hash: "a14eee8b"
translator: agent
reviewed_by: ""
---

Công thức $\frac{1}{x - 2}$ cho một số với $x = 5$, nhưng không cho số nào với $x = 2$, vì ta không thể chia cho 0. Công thức $\sqrt{3 - x}$ cho một số với $x = -1$, nhưng không cho số nào với $x = 7$, vì một số âm không có căn bậc hai trong tập các số thực. Vậy một công thức quyết định nó chấp nhận những đầu vào nào. Trong mục này ta đặt tên cho các tập đầu vào như vậy và tìm chúng.

## Khoảng

Các tập xác định trong cuốn sách này thường là những phần của trục số không có chỗ hở. Một phần như vậy có một tên gọi ngắn.

::: definition def:dom-interval (Khoảng)
Cho $a < b$ là các số thực. Một **khoảng** là một trong các tập số thực $x$ sau đây.

| Tên | Điều kiện | Các đầu mút được lấy |
|---|---|---|
| $[a, b]$ | $a \le x \le b$ | cả hai |
| $(a, b)$ | $a < x < b$ | không đầu mút nào |
| $[a, b)$ | $a \le x < b$ | chỉ $a$ |
| $(a, b]$ | $a < x \le b$ | chỉ $b$ |
| $[a, \infty)$ | $x \ge a$ | $a$ |
| $(a, \infty)$ | $x > a$ | không đầu mút nào |
| $(-\infty, b]$ | $x \le b$ | $b$ |
| $(-\infty, b)$ | $x < b$ | không đầu mút nào |
| $(-\infty, \infty)$ | mọi số thực $x$ | không đầu mút nào |

Một dấu ngoặc vuông lấy đầu mút, còn một dấu ngoặc tròn bỏ đầu mút ra.
:::

Khoảng $[a, b]$ là khoảng đóng, và $(a, b)$ là khoảng mở. Ký hiệu $\infty$ được đọc là “vô cực”. Nó không phải là một số. Khoảng $[a, \infty)$ không có đầu mút bên phải: nó kéo dài sang phải không giới hạn. Vậy dấu ngoặc cạnh $\infty$ luôn là ngoặc tròn. Khoảng $(-\infty, \infty)$ là toàn bộ trục số $\mathbb{R}$.

Trên trục số, ta vẽ một khoảng bằng một đoạn thẳng đậm hoặc một tia đậm. Một đầu mút được lấy được đánh dấu bằng một chấm đặc, và một đầu mút bị bỏ ra được đánh dấu bằng một chấm rỗng (@fig:dom-intervals).

::: figure fig:dom-intervals {fig=s17-dom-intervals width=0.8}
Bốn khoảng trên trục số, từ trên xuống: $[-1, 3]$, $(-1, 3)$, $[2, \infty)$ và $(-\infty, 1)$. Một chấm đặc là một đầu mút thuộc khoảng; một chấm rỗng là một đầu mút nằm ngoài khoảng.
:::

Một số tập xác định có một chỗ hở. Tập tất cả các số thực trừ 2 gồm hai khoảng, $(-\infty, 2)$ và $(2, \infty)$. Ta viết nó là $(-\infty, 2) \cup (2, \infty)$. Ký hiệu $\cup$ nối hai tập: một số thuộc $P \cup Q$ khi nó thuộc $P$, hoặc thuộc $Q$, hoặc thuộc cả hai.

::: pitfall pit:dom-interval-order (Dấu ngoặc và thứ tự)
Số nhỏ hơn đứng trước: hãy viết $(-1, 3)$, không viết $(3, -1)$. Đừng nhầm khoảng $(-1, 3)$ với điểm $(-1, 3)$ của mặt phẳng. Ngữ cảnh cho biết đó là cái nào. Nếu ngữ cảnh không cho biết, hãy viết “khoảng $(-1, 3)$”.
:::

## Tập xác định tự nhiên

Một hàm số cần có một tập xác định. Khi một bài toán chỉ cho một công thức, ta dùng một quy ước chuẩn.

::: definition def:dom-natural (Tập xác định tự nhiên)
Cho một hàm số được cho bởi một công thức theo $x$. **Tập xác định tự nhiên** của nó là tập tất cả các số thực $x$ mà công thức cho một số thực.
:::

Ở trình độ này, có hai điều có thể hỏng trong một công thức. Một mẫu số có thể bằng 0, và số dưới một căn bậc hai có thể âm. Vậy ta tìm tập xác định tự nhiên theo hai bước. Trước hết viết một điều kiện cho mỗi mẫu số ($\ne 0$) và cho mỗi căn bậc hai ($\ge 0$). Sau đó giải tất cả các điều kiện cùng nhau.

::: example ex:dom-natural
(a) $f(x) = \frac{1}{x - 2}$. Điều kiện là $x - 2 \ne 0$, nên tập xác định tự nhiên là $(-\infty, 2) \cup (2, \infty)$.

(b) $g(x) = \sqrt{3 - x}$. Điều kiện là $3 - x \ge 0$, tức là $x \le 3$. Tập xác định tự nhiên là $(-\infty, 3]$. @fig:dom-natural biểu diễn cả hai đồ thị.

(c) $h(x) = \frac{\sqrt{x}}{x - 4}$. Các điều kiện là $x \ge 0$ và $x \ne 4$. Tập xác định tự nhiên là $[0, 4) \cup (4, \infty)$.

(d) $k(x) = \sqrt{x - 1} + \sqrt{5 - x}$. Các điều kiện là $x \ge 1$ và $x \le 5$. Tập xác định tự nhiên là $[1, 5]$.

(e) $m(x) = \frac{1}{x^2 + 1}$. Mẫu số ít nhất bằng 1 với mọi $x$, vì $x^2 \ge 0$. Không có điều kiện nào, và tập xác định tự nhiên là $\mathbb{R}$.
:::

::: figure fig:dom-natural {fig=s17-dom-natural width=1}
(a) Đồ thị của $y = \sqrt{3 - x}$ kết thúc tại điểm $(3, 0)$. Bóng của nó trên trục $x$, tức là tập xác định tự nhiên $(-\infty, 3]$, được đánh dấu. (b) Đồ thị của $y = \frac{1}{x - 2}$ có hai nhánh. Đường thẳng đứng $x = 2$ không cắt nó, và tập xác định tự nhiên có một chỗ hở tại 2.
:::

## Tích của hai nhân tử

Nhiều điều kiện dẫn đến một bất phương trình bậc hai. Một sự kiện về tích giải được những bất phương trình đơn giản.

::: proposition prop:dom-two-factors (Dấu của $(x - a)(x - b)$)
Cho $a < b$. Khi đó $(x - a)(x - b) > 0$ với $x < a$ và với $x > b$, và $(x - a)(x - b) < 0$ với $a < x < b$.
:::

::: proof
Tích của hai số khác 0 là dương khi chúng cùng dấu, và là âm khi chúng trái dấu. Nếu $x < a$, thì cũng có $x < b$, nên cả hai nhân tử đều âm và tích dương. Nếu $x > b$, thì cũng có $x > a$, nên cả hai nhân tử đều dương và tích dương. Nếu $a < x < b$, thì $x - a > 0$ và $x - b < 0$, nên tích âm.
:::

Tích bằng 0 tại $x = a$ và tại $x = b$. Chương 12 mở rộng mệnh đề này cho tích của nhiều nhân tử.

::: example ex:dom-quadratic-condition
Tìm tập xác định tự nhiên của $f(x) = \frac{1}{\sqrt{x^2 - 4}}$.

Căn cần $x^2 - 4 \ge 0$, và mẫu số cần $\sqrt{x^2 - 4} \ne 0$. Gộp lại, $x^2 - 4 > 0$. Ta có $x^2 - 4 = (x + 2)(x - 2)$, và @prop:dom-two-factors với $a = -2$ và $b = 2$ cho $x < -2$ hoặc $x > 2$. Tập xác định tự nhiên là $(-\infty, -2) \cup (2, \infty)$.
:::

::: example ex:dom-quadratic-root
Tìm tập xác định tự nhiên của $g(x) = \sqrt{6 + x - x^2}$.

Ta cần $6 + x - x^2 \ge 0$, tức là $x^2 - x - 6 \le 0$, hay $(x + 2)(x - 3) \le 0$. Theo @prop:dom-two-factors, tích âm khi $-2 < x < 3$, và bằng 0 tại các đầu mút. Vậy tập xác định tự nhiên là $[-2, 3]$.
:::

## Tập xác định từ một tình huống

Một công thức mô tả một tình huống thực tế thường có tập xác định nhỏ hơn tập xác định tự nhiên của nó. Tình huống quyết định.

::: example ex:dom-situation
(a) Một hình vuông có cạnh $s$ cm có diện tích $A(s) = s^2$ cm$^2$. Công thức chấp nhận mọi số thực $s$. Một cạnh phải dương, nên tập xác định là $(0, \infty)$.

(b) Một quả bóng được ném lên. Sau $t$ giây, độ cao của nó là $h(t) = 20t - 5t^2$ mét, cho đến khi nó chạm đất. Nó chạm đất khi $20t - 5t^2 = 5t(4 - t) = 0$, tại $t = 4$. Vậy tập xác định là $[0, 4]$. Với $t = 5$, công thức cho $-25$, nhưng quả bóng không ở dưới mặt đất 25 m.

(c) Một chiếc hộp không nắp được làm từ một tấm bìa hình vuông 20 cm nhân 20 cm. Một hình vuông cạnh $x$ cm được cắt ra ở mỗi góc, và các cạnh được gấp lên. Thể tích là $V(x) = x(20 - 2x)^2$ cm$^3$. Một chiếc hộp cần $x > 0$ và $20 - 2x > 0$, nên tập xác định là $(0, 10)$.
:::

::: pitfall pit:dom-simplify-first (Rút gọn sau khi tìm tập xác định)
Các công thức $\frac{x^2 - 4}{x - 2}$ và $x + 2$ không phải là cùng một hàm số. Công thức thứ nhất không xác định tại $x = 2$, còn công thức thứ hai thì xác định. Chúng bằng nhau tại mọi $x$ khác, vì $x^2 - 4 = (x - 2)(x + 2)$. Vậy hãy tìm tập xác định trước khi bạn giản ước một nhân tử. Chương 11 cho thấy đồ thị của công thức thứ nhất là một đường thẳng bị thiếu một điểm.
:::

::: check chk:dom-domain
1. Viết dưới dạng khoảng: (a) $-2 < x \le 5$ (b) $x \ge 0$ (c) $x < -1$.
2. Tìm tập xác định tự nhiên: (a) $\frac{3}{2x + 1}$ (b) $\sqrt{2x - 6}$ (c) $\frac{x}{\sqrt{4 - x}}$.
3. Tìm tập xác định tự nhiên của $\sqrt{x^2 - 9}$.
4. Một hình chữ nhật có chu vi 24 cm và chiều rộng $w$ cm. Hãy viết diện tích của nó dưới dạng một hàm số của $w$, và cho biết tập xác định từ tình huống.
:::
