---
title: "Giá trị lớn nhất và giá trị nhỏ nhất"
source: content/S15-polynomials-and-quadratic-equations/10-max-min/01-mm-values.md
source_hash: "38dadb66"
translator: agent
reviewed_by: ""
---

Một hàm số có thể có một giá trị lớn nhất, một giá trị nhỏ nhất, cả hai, hoặc không có giá trị nào trong hai. Với một hàm số bậc hai, đỉnh của parabol quyết định điều này. Trong mục này ta làm cho các từ ngữ chính xác và chứng minh câu trả lời cho mọi hàm số bậc hai.

## Lớn nhất và nhỏ nhất

::: definition def:mm-values (Giá trị lớn nhất và giá trị nhỏ nhất)
Cho $f$ là một hàm số, và cho $S$ là một tập hợp số mà $f$ xác định trên đó.

1. Một số $M$ là **giá trị lớn nhất** của $f$ trên $S$ nếu $f(x) \le M$ với mọi $x$ thuộc $S$, và $f(x_0) = M$ với ít nhất một $x_0$ thuộc $S$.
2. Một số $m$ là **giá trị nhỏ nhất** của $f$ trên $S$ nếu $f(x) \ge m$ với mọi $x$ thuộc $S$, và $f(x_0) = m$ với ít nhất một $x_0$ thuộc $S$.

Khi không cho $S$, thì $S$ là tập hợp mọi số thực.
:::

Định nghĩa có hai phần, và cả hai đều cần thiết. Với $f(x) = x^2$, mọi giá trị đều không nhỏ hơn $-1$, nhưng $-1$ không phải là giá trị nhỏ nhất: không có $x$ nào cho $x^2 = -1$. Giá trị nhỏ nhất là $0$, tại $x = 0$.

Câu trả lời cho một bài toán giá trị lớn nhất hoặc giá trị nhỏ nhất có hai phần: giá trị và vị trí. Với chuồng ở phần mở đầu chương, diện tích lớn nhất là $200\ \text{m}^2$, và nó đạt được tại chiều rộng $x = 10$ m.

::: pitfall pit:mm-value-place
Đừng nhầm giá trị với vị trí. Với $f(x) = (x - 3)^2 + 2$, giá trị nhỏ nhất là $2$, và nó đạt được tại $x = 3$. Câu trả lời “giá trị nhỏ nhất là 3” là sai.
:::

## Hàm số bậc hai

Chương 7 đã tìm giá trị nhỏ nhất của $a(x - h)^2 + k$ khi $a > 0$ (@prop:cs-least). Bây giờ ta thêm dạng tổng quát và câu hỏi về phía còn lại.

::: theorem thm:mm-quadratic-extreme (Giá trị lớn nhất và nhỏ nhất của hàm số bậc hai)
Cho $f(x) = ax^2 + bx + c$ với $a \ne 0$, đặt $D = b^2 - 4ac$, và đặt $h = -\frac{b}{2a}$.

1. Nếu $a > 0$, thì giá trị nhỏ nhất của $f$ là $f(h) = -\frac{D}{4a}$, và nó chỉ đạt được tại $x = h$. Hàm số $f$ không có giá trị lớn nhất.
2. Nếu $a < 0$, thì giá trị lớn nhất của $f$ là $f(h) = -\frac{D}{4a}$, và nó chỉ đạt được tại $x = h$. Hàm số $f$ không có giá trị nhỏ nhất.
:::

::: proof
Theo @prop:cs-general-form, $f(x) = a(x - h)^2 + k$ với $k = -\frac{D}{4a}$, và $f(h) = k$.

1. Cho $a > 0$. Theo @prop:cs-least, $f(x) \ge k$ với mọi $x$, dấu bằng chỉ xảy ra tại $x = h$. Vậy $k$ là giá trị nhỏ nhất. Giả sử $f$ có một giá trị lớn nhất $M$. Khi đó $M \ge f(h) = k$. Đặt $t = \sqrt{\frac{M - k}{a}} + 1$. Khi đó $t > \sqrt{\frac{M - k}{a}} \ge 0$, nên $t^2 > \frac{M - k}{a}$, và
$$ f(h + t) = at^2 + k > (M - k) + k = M. $$
Điều này không thể xảy ra, vì $M$ là giá trị lớn nhất. Vậy $f$ không có giá trị lớn nhất.

2. Cho $a < 0$. Khi đó $-f(x) = (-a)x^2 - bx - c$ có hệ số cao nhất $-a > 0$ và cùng một $h$. Theo phần 1, $-f$ có giá trị nhỏ nhất $-k$, chỉ tại $h$, và không có giá trị lớn nhất. Vậy $f$ có giá trị lớn nhất $k$, chỉ tại $h$, và không có giá trị nhỏ nhất.
:::

Định lí nói đúng điều mà @fig:mm-values cho thấy. Một parabol quay lên trên có một điểm thấp nhất, là đỉnh của nó, và nó đi lên mãi ở cả hai phía. Một parabol quay xuống dưới có một điểm cao nhất và đi xuống mãi.

::: figure fig:mm-values {fig=s15-mm-values width=1}
(a) Khi $a > 0$, đỉnh là điểm thấp nhất, và đường nét đứt $y = k$ nằm dưới toàn bộ đồ thị, trừ đỉnh. Đồ thị đi lên không có giới hạn trên. (b) Khi $a < 0$, đỉnh là điểm cao nhất.
:::

Để tìm giá trị lớn nhất hoặc nhỏ nhất trong thực hành, hãy tính $h = -\frac{b}{2a}$, rồi tính trực tiếp $f(h)$. Công thức $-\frac{D}{4a}$ cho cùng một số, nhưng tính trực tiếp ít có nguy cơ sai dấu hơn.

::: example ex:mm-find
(a) $f(x) = x^2 - 6x + 11$. Ở đây $a = 1 > 0$ và $h = 3$. Giá trị nhỏ nhất là $f(3) = 9 - 18 + 11 = 2$, tại $x = 3$. Không có giá trị lớn nhất.

(b) $g(x) = -3x^2 + 12x - 5$. Ở đây $a = -3 < 0$ và $h = \frac{-12}{-6} = 2$. Giá trị lớn nhất là $g(2) = -12 + 24 - 5 = 7$, tại $x = 2$. Không có giá trị nhỏ nhất.

(c) $p(x) = (x - 1)(x - 5)$. Các nghiệm là $1$ và $5$, nên theo @prop:par-factored-axis đỉnh nằm tại $x = 3$. Giá trị nhỏ nhất là $p(3) = 2 \cdot (-2) = -4$.
:::

## Một phép đặt ẩn phụ

Cùng định lí này giúp ta với một số hàm số không phải bậc hai.

::: example ex:mm-quartic
Tìm giá trị nhỏ nhất của $q(x) = x^4 - 4x^2 + 1$.

Đặt $t = x^2$. Khi đó $q(x) = t^2 - 4t + 1 = (t - 2)^2 - 3$. Vậy $q(x) \ge -3$ với mọi $x$, dấu bằng xảy ra khi $t = x^2 = 2$, tức là khi $x = \sqrt2$ hoặc $x = -\sqrt2$. Giá trị nhỏ nhất là $-3$, và nó đạt được tại hai vị trí.
:::

::: example ex:mm-quartic-edge
Tìm giá trị nhỏ nhất của $r(x) = x^4 + 2x^2 + 3$.

Với $t = x^2$: $r = t^2 + 2t + 3 = (t + 1)^2 + 2$. Đỉnh của parabol theo $t$ này nằm tại $t = -1$. Nhưng $t = x^2$ không bao giờ âm, nên $t = -1$ không được phép. Với $t \ge 0$ ta có $(t + 1)^2 \ge 1$, nên $r \ge 3$, dấu bằng xảy ra tại $t = 0$, tức là tại $x = 0$. Giá trị nhỏ nhất là $3$, không phải $2$.
:::

::: pitfall pit:mm-forbidden-vertex
Sau một phép đặt ẩn phụ, hãy kiểm tra rằng đỉnh là một giá trị cho phép của biến mới. Trong @ex:mm-quartic-edge đỉnh $t = -1$ không phải là một giá trị của $x^2$, và câu trả lời $2$ sẽ sai. Mục 5 xét các giới hạn như vậy trong trường hợp tổng quát.
:::

::: check chk:mm-values
1. Tìm giá trị lớn nhất hoặc giá trị nhỏ nhất, và vị trí đạt được: (a) $x^2 + 10x$ (b) $-x^2 + 4x + 5$ (c) $2x^2 - 2x + 1$.
2. Hàm số $f(x) = 7 - 2x^2$ có giá trị nhỏ nhất không? Có giá trị lớn nhất không?
3. Số $-1$ nhỏ hơn mọi giá trị của $x^2 + 1$. Tại sao nó không phải là giá trị nhỏ nhất của $x^2 + 1$?
4. Tìm giá trị nhỏ nhất của $(x^2 - 3)^2 + 1$ và của $(x^2 + 3)^2 + 1$.
:::
