---
title: "Hàng rào và diện tích"
source: content/S15-polynomials-and-quadratic-equations/10-max-min/02-mm-fences.md
source_hash: "3fec6783"
translator: agent
reviewed_by: ""
---

Nhiều bài toán giá trị lớn nhất hỏi diện tích lớn nhất với một chiều dài hàng rào cho trước. Trước hết ta giải bài toán chuồng ở phần mở đầu chương, rồi ta chứng minh hai sự kiện tổng quát về hình chữ nhật.

## Chuồng dựa vào tường

::: example ex:mm-pen
Tìm chuồng có diện tích lớn nhất ở phần mở đầu chương.

Chiều rộng $x$ phải dương, và chiều dài $40 - 2x$ phải dương, nên $0 < x < 20$. Diện tích là
$$ A(x) = x(40 - 2x) = -2x^2 + 40x. $$
Các nghiệm của $A$ là $0$ và $20$, nên theo @prop:par-factored-axis đỉnh nằm tại $x = 10$. Đỉnh nằm trong khoảng cho phép, và $a = -2 < 0$. Theo @thm:mm-quadratic-extreme diện tích lớn nhất là $A(10) = 10 \cdot 20 = 200\ \text{m}^2$. Chuồng tốt nhất rộng 10 m và dài 20 m (@fig:mm-pen-graph).
:::

::: figure fig:mm-pen-graph {fig=s15-mm-pen-graph width=0.8}
Diện tích $A(x) = x(40 - 2x)$ của chuồng theo chiều rộng $x$, với $0 < x < 20$. Điểm cao nhất là $(10, 200)$. Các chấm là năm chiều rộng trong bảng ở phần mở đầu chương.
:::

Chuồng tốt nhất không phải là hình vuông. Chiều dài của nó gấp đôi chiều rộng. Bức tường cho không một cạnh, nên làm cạnh đó dài là có lợi.

Mọi bài toán trong chương này có cùng ba bước.

1. Chọn một biến, và tìm các giá trị cho phép của nó.
2. Viết đại lượng cần làm cho lớn nhất hoặc nhỏ nhất dưới dạng một hàm số của biến.
3. Tìm đỉnh, kiểm tra rằng nó được phép, và trả lời bằng giá trị và vị trí.

## Hình vuông có diện tích lớn nhất

Khi không có tường, cả bốn cạnh đều cần hàng rào. Khi đó hình vuông là tốt nhất.

::: proposition prop:mm-square-largest (Hình vuông có diện tích lớn nhất)
Trong mọi hình chữ nhật có chu vi $P$, hình vuông có cạnh $\frac{P}{4}$ có diện tích lớn nhất. Diện tích của nó là $\frac{P^2}{16}$, và mọi hình chữ nhật khác có chu vi $P$ đều có diện tích nhỏ hơn.
:::

::: proof
*Cách chứng minh thứ nhất.* Gọi một cạnh là $x$. Hai cạnh kề nhau có tổng bằng nửa chu vi, nên cạnh kia là $\frac{P}{2} - x$. Diện tích là
$$ x\left(\frac{P}{2} - x\right) = -x^2 + \frac{P}{2}x = -\left(x - \frac{P}{4}\right)^2 + \frac{P^2}{16}. $$
Theo @prop:cs-least diện tích không lớn hơn $\frac{P^2}{16}$, dấu bằng chỉ xảy ra khi $x = \frac{P}{4}$. Khi đó cạnh kia cũng là $\frac{P}{4}$, và hình chữ nhật là hình vuông.

*Cách chứng minh thứ hai.* Gọi các cạnh là $a$ và $b$, nên $a + b = \frac{P}{2}$. Khi đó
$$ (a + b)^2 - 4ab = a^2 - 2ab + b^2 = (a - b)^2 \ge 0, $$
nên $4ab \le (a + b)^2 = \frac{P^2}{4}$, và $ab \le \frac{P^2}{16}$. Dấu bằng chỉ xảy ra khi $a = b$.
:::

Cách chứng minh thứ hai là @prop:sp-square-nonneg-sum dưới một dạng mới. Nó dẫn tới một bất đẳng thức nổi tiếng.

::: proposition prop:mm-mean (Trung bình cộng và căn bậc hai của tích)
Với mọi số $a \ge 0$ và $b \ge 0$,
$$ \frac{a + b}{2} \ge \sqrt{ab}, $$
dấu bằng xảy ra khi và chỉ khi $a = b$.
:::

::: proof
Các số $\sqrt a$ và $\sqrt b$ tồn tại, vì $a, b \ge 0$. Một bình phương không bao giờ âm:
$$ 0 \le \left(\sqrt a - \sqrt b\right)^2 = a - 2\sqrt a \sqrt b + b = a + b - 2\sqrt{ab}. $$
Vậy $a + b \ge 2\sqrt{ab}$. Dấu bằng xảy ra khi và chỉ khi $\sqrt a - \sqrt b = 0$, tức là khi $\sqrt a = \sqrt b$, và điều này xảy ra khi và chỉ khi $a = b$.
:::

Số $\frac{a + b}{2}$ là trung bình cộng của $a$ và $b$, và $\sqrt{ab}$ là cạnh của hình vuông có cùng diện tích với hình chữ nhật $a \times b$. Vậy @prop:mm-mean cũng trả lời câu hỏi ngược lại về hình chữ nhật.

::: example ex:mm-least-perimeter
Trong mọi hình chữ nhật có diện tích $36\ \text{m}^2$, hình nào có chu vi nhỏ nhất?

Gọi các cạnh là $a$ và $b$, với $ab = 36$. Theo @prop:mm-mean, $a + b \ge 2\sqrt{36} = 12$, nên chu vi $2(a + b)$ không nhỏ hơn 24 m. Dấu bằng chỉ xảy ra khi $a = b = 6$. Hình vuông có cạnh 6 m có chu vi nhỏ nhất.
:::

## Một mảnh đất có hàng rào bên trong

::: example ex:mm-field
Một bác nông dân có 120 m hàng rào. Bác làm một mảnh đất hình chữ nhật và chia nó thành hai phần bằng thêm một hàng rào, song song với hai cạnh (@fig:mm-field). Mảnh đất nào có diện tích lớn nhất?

Gọi $x$ là chiều dài của ba hàng rào song song, và $y$ là chiều dài của hai cạnh còn lại. Khi đó $3x + 2y = 120$, nên $y = 60 - \frac{3}{2}x$, với $0 < x < 40$. Diện tích là
$$ A = xy = x\left(60 - \frac32 x\right) = -\frac32 x^2 + 60x. $$
Các nghiệm là $0$ và $40$, nên đỉnh nằm tại $x = 20$. Khi đó $y = 60 - 30 = 30$, và diện tích lớn nhất là $20 \cdot 30 = 600\ \text{m}^2$.
:::

::: figure fig:mm-field {fig=s15-mm-field width=0.7}
Một mảnh đất được chia bởi một hàng rào bên trong. Ba hàng rào có chiều dài $x$ song song với nhau, và hai cạnh có chiều dài $y$ vuông góc với chúng. Tổng cộng $3x + 2y = 120$.
:::

Trong @ex:mm-field hàng rào được dùng đều nhau: ba cạnh có chiều dài $x$ dùng 60 m, và hai cạnh có chiều dài $y$ dùng 60 m. Điều này cũng xảy ra với chuồng dựa vào tường: hai chiều rộng 10 m dùng 20 m, và chiều dài dùng 20 m. @exr:mm-half-half hỏi tại sao.

::: pitfall pit:mm-always-square
Hình chữ nhật tốt nhất là hình vuông chỉ khi cả bốn cạnh tốn hàng rào như nhau. Khi có tường, có hàng rào bên trong, hoặc một số cạnh có giá khác, thì hình dạng tốt nhất không phải là hình vuông. Hãy lập hàm số mỗi lần.
:::

::: check chk:mm-fences
1. Trong mọi hình chữ nhật có chu vi 30 cm, hình nào có diện tích lớn nhất? Diện tích đó là bao nhiêu?
2. Một chuồng dựa vào tường dùng 60 m hàng rào cho ba cạnh. Tìm diện tích lớn nhất.
3. Dùng @prop:mm-mean để chứng tỏ rằng $x + \frac{1}{x} \ge 2$ với mọi $x > 0$. Khi nào dấu bằng xảy ra?
4. Hai số có tổng bằng 10. Tìm giá trị nhỏ nhất của tổng các bình phương của chúng.
:::
