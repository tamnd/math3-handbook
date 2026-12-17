---
title: "Dạng hoàn thành bình phương cho ta biết gì"
source: content/S15-polynomials-and-quadratic-equations/07-completing-square/05-cs-least-value.md
source_hash: "0e0be361"
translator: agent
reviewed_by: ""
---

Dạng hoàn thành bình phương không chỉ giúp giải phương trình. Nó cho thấy ngay một đa thức bậc hai có thể nhỏ tới đâu hoặc lớn tới đâu, và tại đâu.

## Giá trị nhỏ nhất

Lấy [[quadratic-polynomial|đa thức bậc hai]] $p(x) = x^2 - 6x + 11$. Hoàn thành bình phương:
$$ p(x) = (x - 3)^2 + 2. $$
Một bình phương không bao giờ là số âm, nên $(x - 3)^2 \ge 0$, và $p(x) \ge 2$ với mọi $x$. Tại $x = 3$, bình phương bằng 0 và $p(3) = 2$. Với mọi $x$ khác, bình phương là số dương và $p(x) > 2$. Vậy 2 là giá trị nhỏ nhất của $p$, và $p$ chỉ đạt giá trị đó tại $x = 3$ (@fig:cs-lowest).

::: figure fig:cs-lowest {fig=s15-cs-lowest width=0.75}
Đồ thị của $y = x^2 - 6x + 11 = (x - 3)^2 + 2$. Điểm thấp nhất là $(3, 2)$. Các điểm cách 3 cùng một khoảng có cùng độ cao: $p(2) = p(4) = 3$ và $p(1) = p(5) = 6$.
:::

Dạng ban đầu, $x^2 - 6x + 11$, không cho thấy điều này. Một bảng giá trị gợi ý điều đó, nhưng một bảng chỉ có một vài giá trị. Dạng hoàn thành bình phương chứng minh điều đó cùng lúc cho mọi $x$. Đồ thị có điểm thấp nhất tại $(3, 2)$.

::: proposition prop:cs-least (Giá trị nhỏ nhất và giá trị lớn nhất)
Cho $a \ne 0$, và cho $p(x) = a(x - h)^2 + k$.

1. Nếu $a > 0$, thì $p(x) \ge k$ với mọi $x$, dấu bằng xảy ra khi và chỉ khi $x = h$.
2. Nếu $a < 0$, thì $p(x) \le k$ với mọi $x$, dấu bằng xảy ra khi và chỉ khi $x = h$.
:::

::: proof
Với mọi $x$, $(x - h)^2 \ge 0$, dấu bằng xảy ra khi và chỉ khi $x = h$ (một bình phương chỉ bằng 0 khi cơ số của nó bằng 0).

Nếu $a > 0$, nhân với $a$: $a(x - h)^2 \ge 0$, dấu bằng xảy ra khi và chỉ khi $x = h$. Cộng $k$: $p(x) \ge k$, dấu bằng xảy ra khi và chỉ khi $x = h$.

Nếu $a < 0$, phép nhân với $a$ đổi chiều bất đẳng thức: $a(x - h)^2 \le 0$, dấu bằng xảy ra khi và chỉ khi $x = h$. Cộng $k$: $p(x) \le k$, dấu bằng xảy ra khi và chỉ khi $x = h$.
:::

Theo @prop:cs-general-form, mọi đa thức bậc hai $ax^2 + bx + c$ đều có một dạng hoàn thành bình phương, với $h = -\frac{b}{2a}$ và $k = c - \frac{b^2}{4a}$. Vậy khi $a > 0$, đa thức có giá trị nhỏ nhất $k$, đạt tại $x = h$. Khi $a < 0$, nó có giá trị lớn nhất $k$, cũng tại $x = h$. Chương 10 nghiên cứu chi tiết các giá trị này và các ứng dụng của chúng. Ở đây ta xem một vài ví dụ đầu tiên.

::: example ex:cs-least
(a) $x^2 + 8x + 20 = (x + 4)^2 + 4$. Giá trị nhỏ nhất là 4, tại $x = -4$.

(b) $2x^2 - 4x + 7 = 2(x - 1)^2 + 5$. Giá trị nhỏ nhất là 5, tại $x = 1$.

(c) $-x^2 + 6x - 4 = -(x - 3)^2 + 5$. Ở đây $a = -1 < 0$, nên giá trị lớn nhất là 5, tại $x = 3$. Không có giá trị nhỏ nhất: khi $x$ tăng, các giá trị giảm xuống dưới mọi số mà ta đưa ra.

(d) $x^2 - 3x + 1 = \left(x - \frac{3}{2}\right)^2 - \frac{5}{4}$. Giá trị nhỏ nhất là $-\frac{5}{4}$, tại $x = \frac{3}{2}$.
:::

::: pitfall pit:cs-sign-h
Trong $(x - 3)^2 + 2$, giá trị nhỏ nhất đạt tại $x = 3$, nơi biểu thức trong ngoặc bằng 0. Nó không đạt tại $x = -3$: ở đó $(-6)^2 + 2 = 38$. Trong $(x + 4)^2 + 4$, biểu thức trong ngoặc bằng 0 tại $x = -4$. Hãy hỏi biểu thức trong ngoặc bằng 0 ở đâu, và đừng đọc dấu từ biểu thức trong ngoặc.
:::

## Luôn dương

Một đa thức có giá trị nhỏ nhất dương thì dương với mọi $x$. Vậy dạng hoàn thành bình phương chứng minh được các bất đẳng thức.

::: example ex:cs-positive
Chứng minh rằng $x^2 + 4x + 7 > 0$ với mọi số $x$.

$x^2 + 4x + 7 = (x + 2)^2 + 3 \ge 3 > 0$.
:::

Cùng lập luận đó cho thấy $x^2 + 4x + 7 = 0$ không có nghiệm nào. Tương tự, $x^2 + x + 1 = \left(x + \frac{1}{2}\right)^2 + \frac{3}{4} > 0$ với mọi $x$. Chương 5 đã chứng minh rằng đa thức này không phân tích được thành nhân tử với các số nguyên. Dạng hoàn thành bình phương cho thấy nhiều hơn thế. Đa thức không bao giờ bằng 0, nên nó không có nhân tử $x - r$ với bất kỳ số $r$ nào: một nhân tử như vậy sẽ làm cho giá trị của nó bằng 0 tại $x = r$.

## Tính đối xứng

Xét các giá trị của $p(x) = (x - 3)^2 + 2$ tại hai điểm cùng cách 3 một khoảng $t$:
$$ p(3 + t) = t^2 + 2 \quad\text{và}\quad p(3 - t) = (-t)^2 + 2 = t^2 + 2. $$
Chúng bằng nhau. Vậy các giá trị của $p$ lặp lại theo thứ tự đối xứng như qua gương ở hai phía của 3: $p(2) = p(4) = 3$ và $p(1) = p(5) = 6$ (@fig:cs-lowest). Tổng quát, nếu $p(x) = a(x - h)^2 + k$, thì $p(h + t) = p(h - t)$ với mọi $t$. Đường thẳng đứng $x = h$ là một tấm gương cho đồ thị. Chương 9 gọi nó là trục đối xứng.

Tính đối xứng cho một cách nhanh để tìm $h$. Nếu hai số có cùng giá trị qua $p$, thì $h$ là trung bình cộng của chúng. Ví dụ, các nghiệm $6$ và $-2$ của $x^2 - 4x - 12$ đều cho 0, nên $h = \frac{6 + (-2)}{2} = 2$. Thật vậy, $x^2 - 4x - 12 = (x - 2)^2 - 16$.

## Hai số có tổng cho trước

Hai số nào có tổng bằng 10 thì có tích lớn nhất? Gọi chúng là $x$ và $10 - x$. Tích của chúng là
$$ x(10 - x) = -x^2 + 10x = -\left(x^2 - 10x\right) = -\left[(x - 5)^2 - 25\right] = 25 - (x - 5)^2. $$
Vậy tích nhiều nhất là 25, và nó bằng 25 khi và chỉ khi $x = 5$. Cách chọn tốt nhất là $5$ và $5$.

Nói theo hình chữ nhật: trong mọi hình chữ nhật có chu vi 20 m, hình vuông cạnh 5 m có diện tích lớn nhất (@fig:cs-product). Các cạnh $x$ và $10 - x$ có tổng là 10, và diện tích là $25 - (x - 5)^2$. Cạnh $x$ càng xa 5 thì diện tích càng nhỏ.

::: figure fig:cs-product {fig=s15-cs-product width=0.9}
Ba hình chữ nhật có chu vi 20 m. (a) $2 \times 8$, diện tích 16. (b) $4 \times 6$, diện tích 24. (c) $5 \times 5$, diện tích 25. Diện tích là $25 - (x - 5)^2$, trong đó $x$ là một cạnh.
:::

Chương 4 đã đưa ra một chứng minh thứ hai cho cùng sự kiện này: $a^2 + b^2 \ge 2ab$ (@prop:sp-square-nonneg-sum). Hai chứng minh dựa trên cùng một sự kiện: một bình phương không bao giờ là số âm.

## Hoàn thành bình phương với hai chữ

Phương pháp này cũng dùng được với hai chữ. Hãy hoàn thành bình phương riêng theo $x$ và theo $y$.

::: example ex:cs-two-letters
Tìm giá trị nhỏ nhất của $q = x^2 + y^2 - 2x + 4y + 7$, và các số $x$ và $y$ mà tại đó $q$ đạt giá trị này.

Nhóm các hạng tử: $q = \left(x^2 - 2x\right) + \left(y^2 + 4y\right) + 7$. Hoàn thành từng bình phương:
$$ q = (x - 1)^2 - 1 + (y + 2)^2 - 4 + 7 = (x - 1)^2 + (y + 2)^2 + 2. $$
Cả hai bình phương đều không nhỏ hơn 0, nên $q \ge 2$. Dấu bằng cần cả hai bình phương bằng 0, nên $x = 1$ và $y = -2$. Giá trị nhỏ nhất là 2.
:::

Một tổng các bình phương bằng 0 chỉ khi mỗi bình phương bằng 0. Vậy phương trình $x^2 + y^2 - 2x + 4y + 5 = 0$, tức là $(x - 1)^2 + (y + 2)^2 = 0$, có đúng một nghiệm: $x = 1$, $y = -2$. Một phương trình hai ẩn thường có nhiều nghiệm. Phương trình này chỉ có một nghiệm.

::: check chk:cs-least-value
1. Tìm giá trị nhỏ nhất của $x^2 - 10x + 30$, và $x$ mà tại đó nó đạt giá trị này.
2. Tìm giá trị lớn nhất của $-2x^2 + 8x + 1$.
3. Chứng minh rằng $x^2 - 6x + 10 > 0$ với mọi $x$.
4. Một đa thức $p(x) = x^2 + bx + c$ có $p(1) = p(9)$. Tìm $b$.
:::
