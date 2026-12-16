---
title: "Hệ số tương quan"
source: content/S22-statistics/06-correlation/02-crr-coefficient.md
source_hash: "9dd57083"
translator: agent
reviewed_by: ""
---

Ta muốn có một con số cho hướng và độ mạnh của một liên hệ tuyến tính. Con số đó không được phụ thuộc vào đơn vị của $x$ và $y$, và không được phụ thuộc vào cách vẽ. Chương 5 đã cho ta một công cụ không có đơn vị: điểm z.

## Tích của các điểm z

Kẻ một đường thẳng đứng qua $\bar{x}$ và một đường nằm ngang qua $\bar{y}$, như trong @fig:crr-quadrants. Hai đường cắt nhau tại điểm trung bình $(\bar{x}, \bar{y})$ và chia biểu đồ thành bốn phần.

::: figure fig:crr-quadrants {fig=s22-crr-quadrants width=0.6}
Số liệu đồ uống với các đường $x = \bar{x}$ và $y = \bar{y}$ đi qua điểm trung bình. Ở các phần đánh dấu $+$, hai điểm z cùng dấu và tích của chúng dương. Ở đây 10 trong 12 điểm nằm trong các phần này.
:::

Gọi $z_{x,i}$ là điểm z của $x_i$ trong dãy các giá trị $x$, và $z_{y,i}$ là điểm z của $y_i$ trong dãy các giá trị $y$. Một điểm ở phần trên bên phải có hai điểm z dương. Một điểm ở phần dưới bên trái có hai điểm z âm. Trong cả hai trường hợp, tích $z_{x,i} z_{y,i}$ dương. Ở hai phần còn lại, hai điểm z trái dấu, và tích âm.

Khi liên hệ là thuận, phần lớn các điểm nằm ở phần trên bên phải và phần dưới bên trái, và phần lớn các tích dương. Khi liên hệ là nghịch, phần lớn các tích âm. Khi không có liên hệ, các điểm trải ra trên cả bốn phần, và các tích dương và âm triệt tiêu nhau. Vậy trung bình của các tích đo mối liên hệ.

::: definition def:crr-r (Hệ số tương quan)
Cho $(x_1, y_1), \dots, (x_n, y_n)$ là các cặp giá trị với $\sigma_x > 0$ và $\sigma_y > 0$. **Hệ số tương quan** của các cặp là trung bình của các tích điểm z của chúng:
$$ r = \frac{1}{n} \sum_{i=1}^{n} z_{x,i} \, z_{y,i} = \frac{1}{n} \sum_{i=1}^{n} \frac{x_i - \bar{x}}{\sigma_x} \cdot \frac{y_i - \bar{y}}{\sigma_y} . $$
:::

Ta thường nói gọn là “tương quan”. Một điểm z không có đơn vị, nên $r$ cũng không có đơn vị. Khi mọi giá trị $x$ bằng nhau, $\sigma_x = 0$ và các cặp không có hệ số tương quan. Khi đó biểu đồ là một đường thẳng đứng gồm các điểm, và $x$ không cho ta biết gì về $y$.

Một điểm nằm xa điểm trung bình theo cả hai hướng cho một tích lớn. Một điểm nằm gần một trong hai đường cho một tích gần 0, dù tọa độ kia của nó là bao nhiêu. Vậy các điểm nằm xa theo cả hai hướng có trọng lượng lớn nhất.

## Một ví dụ nhỏ

::: example ex:crr-study (Số giờ học và điểm số)
Năm học sinh cho biết số giờ các em đã học cho một bài kiểm tra và điểm số của các em, bằng các số giả định. Tìm $r$.

| Học sinh | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Số giờ $x$ | 1 | 2 | 3 | 4 | 5 |
| Điểm $y$ | 50 | 55 | 65 | 60 | 70 |

Các trung bình là $\bar{x} = 3$ và $\bar{y} = 300 / 5 = 60$. Các độ lệch của $x$ là $-2, -1, 0, 1, 2$, với tổng các bình phương bằng 10, nên $\sigma_x = \sqrt{10 / 5} = \sqrt{2}$. Các độ lệch của $y$ là $-10, -5, 5, 0, 10$, với tổng các bình phương bằng 250, nên $\sigma_y = \sqrt{250 / 5} = 5\sqrt{2}$.

Các điểm z của $x$ là $\frac{-2}{\sqrt{2}}, \frac{-1}{\sqrt{2}}, 0, \frac{1}{\sqrt{2}}, \frac{2}{\sqrt{2}}$. Các điểm z của $y$ là các độ lệch chia cho $5\sqrt{2}$: $\frac{-2}{\sqrt{2}}, \frac{-1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 0, \frac{2}{\sqrt{2}}$. Các tích là $2, \frac{1}{2}, 0, 0, 2$, với tổng 4.5. Vậy
$$ r = \frac{4.5}{5} = 0.9 . $$
Những học sinh học nhiều hơn thường được điểm cao hơn, và năm điểm nằm gần một đường thẳng đi lên.
:::

Với 12 ngày của @fig:crr-opening, cách làm tương tự cho $\bar{x} = 28.5$ độ, $\sigma_x = 3.73$ độ, $\bar{y} = 139.3$ đồ uống và $\sigma_y = 28.0$ đồ uống. Trung bình của 12 tích là $r = 0.966$.

## Một công thức để tính tay

Định nghĩa cần đến mọi điểm z. Với máy tính bỏ túi, một công thức thứ hai thường ngắn hơn. Nó chỉ dùng các tổng của $x_i$, $y_i$ và $x_i y_i$.

::: proposition prop:crr-formula (Công thức thứ hai cho r)
Với các cặp có $\sigma_x > 0$ và $\sigma_y > 0$,
$$ r = \frac{\frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sigma_x \sigma_y} = \frac{\frac{1}{n} \sum_{i=1}^{n} x_i y_i - \bar{x}\bar{y}}{\sigma_x \sigma_y} . $$
:::

::: proof
Dạng thứ nhất suy ra từ định nghĩa nhờ @prop:sig-factor: thừa số $\frac{1}{\sigma_x \sigma_y}$ giống nhau trong mọi số hạng của tổng, nên nó ra ngoài tổng.

Với dạng thứ hai, khai triển từng số hạng: $(x_i - \bar{x})(y_i - \bar{y}) = x_i y_i - \bar{x} y_i - \bar{y} x_i + \bar{x}\bar{y}$. Theo @prop:sig-add, @prop:sig-factor và @prop:sig-constant,
$$ \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y}) = \sum_{i=1}^{n} x_i y_i - \bar{x} \sum_{i=1}^{n} y_i - \bar{y} \sum_{i=1}^{n} x_i + n\bar{x}\bar{y} . $$
Tổng các $y_i$ và tổng các $x_i$ là $n\bar{y}$ và $n\bar{x}$. Vậy vế phải bằng $\sum x_i y_i - n\bar{x}\bar{y} - n\bar{x}\bar{y} + n\bar{x}\bar{y} = \sum x_i y_i - n\bar{x}\bar{y}$. Chia cho $n$.
:::

::: example ex:crr-study-again (Lại số liệu giờ học)
Trong @ex:crr-study, các tích $x_i y_i$ là 50, 110, 195, 240 và 350, với tổng 945. Vậy $\frac{1}{n} \sum x_i y_i = 189$ và $\bar{x}\bar{y} = 3 \cdot 60 = 180$. Ngoài ra $\sigma_x \sigma_y = \sqrt{2} \cdot 5\sqrt{2} = 10$. Theo @prop:crr-formula, $r = \frac{189 - 180}{10} = 0.9$, như trước.
:::

::: pitfall pit:crr-rounding (Làm tròn trong công thức thứ hai)
Trong công thức thứ hai, hai số $\frac{1}{n} \sum x_i y_i$ và $\bar{x}\bar{y}$ thường lớn và gần nhau. Nếu ta làm tròn chúng trước, hiệu của chúng có thể mất gần hết các chữ số. Hãy giữ mọi chữ số đến cuối, hoặc dùng dạng thứ nhất với các độ lệch.
:::

::: remark rem:crr-other-divisor
Nhiều sách và máy tính bỏ túi dùng số chia $n - 1$ cho các độ lệch chuẩn và cho tổng các tích. Hai thay đổi này triệt tiêu nhau trong thương, nên chúng cho cùng một $r$.
:::

::: check chk:crr-coefficient
Tìm hệ số tương quan của bốn cặp $(1, 4)$, $(3, 2)$, $(5, 3)$, $(7, 1)$.
:::
