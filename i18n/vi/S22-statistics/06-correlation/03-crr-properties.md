---
title: "Các tính chất của r"
source: content/S22-statistics/06-correlation/03-crr-properties.md
source_hash: "e1b1ca96"
translator: agent
reviewed_by: ""
---

Các ví dụ đến giờ cho $r = 0.9$ và $r = 0.966$, cả hai đều nhỏ hơn 1. Bây giờ ta chứng minh rằng $r$ luôn nằm giữa $-1$ và 1, và rằng hai đầu mút thuộc về các điểm nằm trên một đường thẳng. Sau đó ta chỉ ra rằng $r$ không phụ thuộc vào đơn vị.

## Miền giá trị của r

::: theorem thm:crr-range (r nằm giữa -1 và 1)
Với các cặp có $\sigma_x > 0$ và $\sigma_y > 0$,
$$ -1 \le r \le 1 . $$
:::

::: proof
Đặt $u_i = z_{x,i}$ và $v_i = z_{y,i}$. Theo @prop:zsc-mean-sd, mỗi dãy điểm z có trung bình 0 và độ lệch chuẩn 1. Vậy trung bình các bình phương của nó bằng 1:
$$ \sum_{i=1}^{n} u_i^2 = n , \qquad \sum_{i=1}^{n} v_i^2 = n . $$
Theo định nghĩa của $r$, $\sum u_i v_i = nr$.

Một tổng các bình phương không bao giờ âm. Khai triển các bình phương và dùng @prop:sig-add và @prop:sig-factor:
$$ 0 \le \sum_{i=1}^{n} (u_i + v_i)^2 = \sum u_i^2 + 2\sum u_i v_i + \sum v_i^2 = n + 2nr + n = 2n(1 + r) . $$
Vậy $1 + r \ge 0$, tức là $r \ge -1$. Tương tự,
$$ 0 \le \sum_{i=1}^{n} (u_i - v_i)^2 = n - 2nr + n = 2n(1 - r) , $$
nên $r \le 1$.
:::

Chứng minh cho ta nhiều hơn hai cận. Trung bình các bình phương hiệu của các điểm z là $\frac{1}{n} \sum (u_i - v_i)^2 = 2(1 - r)$. Khi $r$ gần 1, mỗi điểm có hai điểm z gần nhau. Khi $r$ gần $-1$, các tổng $u_i + v_i$ gần 0.

## Hai đầu mút: các điểm trên một đường thẳng

::: theorem thm:crr-line (r = 1 hoặc r = -1 khi và chỉ khi các điểm nằm trên một đường thẳng)
Cho các cặp có $\sigma_x > 0$ và $\sigma_y > 0$.

1. $r = 1$ khi và chỉ khi mọi điểm nằm trên một đường thẳng có hệ số góc dương.
2. $r = -1$ khi và chỉ khi mọi điểm nằm trên một đường thẳng có hệ số góc âm.
:::

::: proof
1. Giả sử $r = 1$. Theo chứng minh của @thm:crr-range, $\sum (u_i - v_i)^2 = 2n(1 - r) = 0$. Một tổng các bình phương bằng 0 chỉ khi mỗi bình phương bằng 0, nên $v_i = u_i$ với mọi $i$. Tức là
$$ \frac{y_i - \bar{y}}{\sigma_y} = \frac{x_i - \bar{x}}{\sigma_x} , \qquad y_i = \bar{y} + \frac{\sigma_y}{\sigma_x} (x_i - \bar{x}) . $$
Vậy mọi điểm $(x_i, y_i)$ nằm trên đường thẳng $y = \bar{y} + \frac{\sigma_y}{\sigma_x}(x - \bar{x})$, với hệ số góc dương $\frac{\sigma_y}{\sigma_x}$.

Ngược lại, giả sử mọi điểm nằm trên một đường thẳng $y = ax + b$ với $a > 0$. Khi đó $y_i = a x_i + b$ với mọi $i$. Theo @prop:zsc-change, điểm z của $y_i$ bằng điểm z của $x_i$, nên $v_i = u_i$. Khi đó $r = \frac{1}{n} \sum u_i^2 = 1$ theo @prop:zsc-mean-sd.

2. Cùng chứng minh đó với $\sum (u_i + v_i)^2 = 2n(1 + r)$ cho $v_i = -u_i$ và đường thẳng $y = \bar{y} - \frac{\sigma_y}{\sigma_x}(x - \bar{x})$. Ngược lại, một đường thẳng với $a < 0$ cho $v_i = -u_i$ theo @prop:zsc-change, và khi đó $r = -1$.
:::

Các điểm trên một đường nằm ngang có $\sigma_y = 0$, nên chúng hoàn toàn không có $r$. Giữa hai đầu mút, một giá trị $r$ gần 1 hoặc gần $-1$ cho biết các điểm nằm gần một đường thẳng, như ở hình (d) của @fig:crr-strength.

::: pitfall pit:crr-percent (r không phải là phần trăm số điểm)
Giá trị $r = 0.5$ không có nghĩa là một nửa số điểm nằm trên một đường thẳng, hay mối liên hệ “mạnh bằng một nửa” một mối liên hệ có $r = 1$. Hãy so sánh các hình của @fig:crr-strength: đám mây có $r = 0.5$ thì rộng, còn đám mây có $r = 0.95$ thì hẹp. Chương 7 cho một cách đọc $r$ tốt hơn qua $r^2$.
:::

## Đổi đơn vị

Một cửa hàng ở nước khác có thể ghi nhiệt độ theo độ F và doanh số theo trăm đồ uống. Biểu đồ có các thang đo mới, nhưng các điểm giữ nguyên vị trí tương đối với nhau. Tương quan không nên thay đổi, và nó thật sự không thay đổi.

::: proposition prop:crr-units (r sau khi đổi đơn vị)
Cho $a \ne 0$, $b$, $c \ne 0$ và $d$ là các số, và đặt $x_i' = a x_i + b$ và $y_i' = c y_i + d$. Nếu $a$ và $c$ cùng dấu, các cặp mới $(x_i', y_i')$ có cùng hệ số tương quan $r$ như các cặp cũ. Nếu $a$ và $c$ trái dấu, hệ số tương quan mới là $-r$.
:::

::: proof
Theo @prop:zsc-change, điểm z của $x_i'$ là $\frac{a}{|a|} z_{x,i}$, và điểm z của $y_i'$ là $\frac{c}{|c|} z_{y,i}$. Mỗi tích điểm z nhận thêm thừa số $\frac{a}{|a|} \cdot \frac{c}{|c|}$, bằng 1 khi $a$ và $c$ cùng dấu và bằng $-1$ trong trường hợp còn lại. Theo @prop:sig-factor, trung bình của các tích nhận cùng thừa số đó.
:::

::: example ex:crr-units (Đồ uống theo các đơn vị khác)
Theo độ F, $x' = 1.8x + 32$. Theo trăm đồ uống, $y' = \frac{1}{100} y$. Cả hai thừa số đều dương, nên 12 ngày vẫn có $r = 0.966$. Nếu thay vào đó ta đếm số độ dưới 40, sao cho $x' = 40 - x$, thì thừa số là $-1$ và $r$ trở thành $-0.966$.
:::

## Đổi vai trò

::: proposition prop:crr-swap (r không phụ thuộc vào thứ tự của x và y)
Các cặp $(x_i, y_i)$ và các cặp đổi chỗ $(y_i, x_i)$ có cùng hệ số tương quan.
:::

::: proof
Đổi chỗ hai biến làm đổi chỗ hai thừa số trong mỗi tích $z_{x,i} z_{y,i}$. Một tích không phụ thuộc vào thứ tự các thừa số của nó, nên trung bình của các tích giữ nguyên.
:::

Vậy $r$ đo mối liên hệ, không phải một dự đoán theo một chiều. Chương 7 chỉ ra rằng đường thẳng tốt nhất để dự đoán $y$ từ $x$ không phải là đường thẳng tốt nhất để dự đoán $x$ từ $y$, dù cả hai dùng cùng một $r$.

::: pitfall pit:crr-slope (r không phải là hệ số góc)
Tương quan không cho biết độ dốc của đám mây điểm. Với số liệu đồ uống, $r = 0.966$, nhưng đường xu hướng tăng khoảng 7.2 đồ uống cho mỗi độ. Tính theo trăm đồ uống, nó tăng 0.072, và $r$ vẫn là 0.966. Một đám mây có độ dốc thoải có thể có $r$ gần 1, và một đám mây dốc có thể có $r$ nhỏ. Chương 7 chứng minh rằng hệ số góc của đường thẳng tốt nhất là $r \frac{\sigma_y}{\sigma_x}$.
:::

::: check chk:crr-properties
Chiều cao $x$ (tính bằng cm) và cân nặng $y$ (tính bằng kg) của một lớp có $r = 0.6$. Trong mỗi trường hợp, $r$ bằng bao nhiêu? (a) Chiều cao tính bằng mét và cân nặng tính bằng gam. (b) Chiều cao tính bằng centimét, và mỗi cân nặng được thay bằng $100 - y$. (c) Cân nặng nằm theo chiều ngang và chiều cao theo chiều dọc.
:::
