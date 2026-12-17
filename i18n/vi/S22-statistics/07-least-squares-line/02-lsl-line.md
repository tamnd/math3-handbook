---
title: "Đường thẳng bình phương tối thiểu"
source: content/S22-statistics/07-least-squares-line/02-lsl-line.md
source_hash: "da546332"
translator: agent
reviewed_by: ""
---

Bây giờ ta cho đường thẳng nghiêng. Ta tìm các số $a$ và $b$ làm cho tổng bình phương phần dư của $y = a + bx$ nhỏ nhất có thể. Ta làm theo hai bước: trước hết tìm tung độ gốc $a$ tốt nhất với một hệ số góc $b$ cố định, sau đó tìm hệ số góc tốt nhất.

## Tung độ gốc tốt nhất với một hệ số góc cố định

Cố định hệ số góc $b$. Các phần dư của $y = a + bx$ là
$$ e_i = (y_i - b x_i) - a . $$
Vậy $a$ đóng vai trò của hằng số $c$ trong @prop:lsl-constant, với dãy $w_i = y_i - b x_i$. Theo @prop:sig-add và @prop:sig-factor, dãy này có trung bình $\bar{w} = \bar{y} - b\bar{x}$. Theo @prop:lsl-constant, tung độ gốc tốt nhất là $a = \bar{y} - b\bar{x}$.

Với tung độ gốc này, đường thẳng là $y = \bar{y} + b(x - \bar{x})$. Nó đi qua điểm trung bình $(\bar{x}, \bar{y})$. Vậy với mọi hệ số góc, đường thẳng tốt nhất có hệ số góc đó đi qua điểm trung bình. Các phần dư của nó là
$$ e_i = (y_i - \bar{y}) - b(x_i - \bar{x}) . $$

## Hệ số góc tốt nhất

::: theorem thm:lsl-line (Đường thẳng bình phương tối thiểu)
Cho $(x_1, y_1), \dots, (x_n, y_n)$ là các cặp với $\sigma_x > 0$ và $\sigma_y > 0$, và cho $r$ là hệ số tương quan của chúng. Trong mọi đường thẳng $y = a + bx$, có đúng một đường có tổng bình phương phần dư nhỏ nhất. Đường đó có
$$ b = r \, \frac{\sigma_y}{\sigma_x} , \qquad a = \bar{y} - b\bar{x} . $$
Nó đi qua điểm trung bình, và tổng bình phương phần dư của nó là $n\sigma_y^2 (1 - r^2)$.
:::

::: proof
Gọi $S(a, b)$ là tổng bình phương phần dư của đường thẳng $y = a + bx$, và đặt $b^* = r \frac{\sigma_y}{\sigma_x}$ và $a^* = \bar{y} - b^* \bar{x}$.

Bước 1. Theo phần đầu của mục này, $S(a, b) \ge S(\bar{y} - b\bar{x}, b)$ với mọi $a$ và $b$, và dấu bằng xảy ra khi và chỉ khi $a = \bar{y} - b\bar{x}$.

Bước 2. Đặt $Q(b) = S(\bar{y} - b\bar{x}, b)$. Bình phương các phần dư $(y_i - \bar{y}) - b(x_i - \bar{x})$ và cộng lại, nhờ @prop:sig-add và @prop:sig-factor:
$$ Q(b) = \sum (y_i - \bar{y})^2 - 2b \sum (x_i - \bar{x})(y_i - \bar{y}) + b^2 \sum (x_i - \bar{x})^2 . $$
Ba tổng này là $n\sigma_y^2$, $n r \sigma_x \sigma_y$ (theo @prop:crr-formula) và $n\sigma_x^2$. Vậy
$$ Q(b) = n \left( \sigma_x^2 b^2 - 2 r \sigma_x \sigma_y \, b + \sigma_y^2 \right) . $$
Chia biểu thức trong ngoặc cho $\sigma_x^2$ và hoàn thành bình phương nhờ @thm:cs-complete:
$$ b^2 - 2 r \frac{\sigma_y}{\sigma_x} b + \frac{\sigma_y^2}{\sigma_x^2} = \left( b - r\frac{\sigma_y}{\sigma_x} \right)^2 + \frac{\sigma_y^2}{\sigma_x^2} (1 - r^2) . $$
Nhân trở lại với $n\sigma_x^2$:
$$ Q(b) = n\sigma_x^2 (b - b^*)^2 + n\sigma_y^2 (1 - r^2) . $$
Theo @prop:cs-least, $Q(b) \ge n\sigma_y^2(1 - r^2)$, và dấu bằng xảy ra khi và chỉ khi $b = b^*$.

Bước 3. Với mọi $a$ và $b$, Bước 1 và Bước 2 cho $S(a, b) \ge Q(b) \ge Q(b^*) = S(a^*, b^*)$. Nếu $S(a, b) = S(a^*, b^*)$, cả hai bất đẳng thức đều là đẳng thức. Khi đó $b = b^*$ theo Bước 2, và $a = \bar{y} - b^* \bar{x} = a^*$ theo Bước 1. Vậy đường thẳng $y = a^* + b^* x$ là đường thẳng tốt nhất duy nhất. Theo Bước 1, nó đi qua điểm trung bình.
:::

::: definition def:lsl-line (Đường thẳng bình phương tối thiểu)
Đường thẳng của @thm:lsl-line là **đường thẳng bình phương tối thiểu** của các cặp. Nhiều sách gọi nó là đường hồi quy của $y$ theo $x$.
:::

@fig:lsl-slope cho thấy Bước 2 với năm học sinh. Mọi đường thẳng đều đi qua điểm trung bình $(3, 60)$. Tổng bình phương phần dư là một parabol theo hệ số góc $b$, nhỏ nhất tại $b = 4.5$.

::: figure fig:lsl-slope {fig=s22-lsl-slope width=1}
(a) Năm học sinh và ba đường thẳng đi qua điểm trung bình, với các hệ số góc 2, 4.5 và 7. (b) Tổng bình phương phần dư của đường thẳng đi qua $(3, 60)$ với hệ số góc $b$ là $10(b - 4.5)^2 + 47.5$.
:::

::: example ex:lsl-study (Đường thẳng cho năm học sinh)
Với năm học sinh của @ex:crr-study, $r = 0.9$, $\sigma_x = \sqrt{2}$, $\sigma_y = 5\sqrt{2}$, $\bar{x} = 3$ và $\bar{y} = 60$. Theo @thm:lsl-line,
$$ b = 0.9 \cdot \frac{5\sqrt{2}}{\sqrt{2}} = 4.5 , \qquad a = 60 - 4.5 \cdot 3 = 46.5 . $$
Đường thẳng bình phương tối thiểu là $y = 46.5 + 4.5x$: tính trung bình, mỗi giờ học thêm đi cùng 4.5 điểm nhiều hơn. Tổng bình phương phần dư của nó là $5 \cdot 50 \cdot (1 - 0.81) = 47.5$, như ta đã tìm được trong @ex:lsl-residuals.
:::

::: example ex:lsl-drinks (Đường thẳng cho đồ uống)
Với 12 ngày, $\bar{x} = 28.5$, $\sigma_x = 3.731$, $\bar{y} = 139.33$, $\sigma_y = 27.97$ và $r = 0.9662$. Khi đó
$$ b = 0.9662 \cdot \frac{27.97}{3.731} = 7.25 , \qquad a = 139.33 - 7.2455 \cdot 28.5 = -67.2 . $$
Đường thẳng bình phương tối thiểu là $y = -67.2 + 7.25x$. Vào một ngày 30 độ, nó dự đoán $-67.2 + 7.25 \cdot 30 = 150$ đồ uống, làm tròn đến số tự nhiên gần nhất.
:::

## Đường thẳng theo điểm z

Đường thẳng bình phương tối thiểu có một dạng ngắn gọn theo điểm z. Trừ $\bar{y}$ khỏi $\hat{y} = \bar{y} + r \frac{\sigma_y}{\sigma_x}(x - \bar{x})$ và chia cho $\sigma_y$:
$$ \frac{\hat{y} - \bar{y}}{\sigma_y} = r \cdot \frac{x - \bar{x}}{\sigma_x} . $$
Nói bằng lời: điểm z dự đoán của $y$ bằng $r$ nhân với điểm z của $x$. Một ngày ấm hơn trung bình một độ lệch chuẩn được dự đoán bán nhiều hơn trung bình $r = 0.97$ độ lệch chuẩn. Dạng này giải thích hệ số góc: một độ lệch chuẩn của $x$ đi cùng $r$ độ lệch chuẩn của $y$, tức là $r\sigma_y$ đơn vị của $y$. Chia cho $\sigma_x$ đơn vị của $x$ để được hệ số góc $r\frac{\sigma_y}{\sigma_x}$.

::: remark rem:lsl-formula
Theo @prop:crr-formula, $r \frac{\sigma_y}{\sigma_x} = \frac{\frac{1}{n} \sum x_i y_i - \bar{x}\bar{y}}{\sigma_x^2}$. Dạng này của hệ số góc không cần $\sigma_y$. Với năm học sinh, nó cho $\frac{189 - 180}{2} = 4.5$.
:::

::: pitfall pit:lsl-units (Hệ số góc có đơn vị)
Tương quan $r$ không có đơn vị, nhưng hệ số góc $b$ có đơn vị là đơn vị của $y$ trên một đơn vị của $x$: số đồ uống trên một độ, hoặc số điểm trên một giờ. Đổi đơn vị làm thay đổi hệ số góc. Tính theo độ F, đường thẳng của đồ uống tăng $\frac{7.25}{1.8} = 4.03$ đồ uống cho mỗi độ, với cùng $r$.
:::

::: check chk:lsl-line
Với những người lớn của một thị trấn, chiều cao có trung bình 170 cm và độ lệch chuẩn 8 cm (các số giả định). Cân nặng có trung bình 65 kg và độ lệch chuẩn 10 kg, và $r = 0.5$. Hãy tìm đường thẳng bình phương tối thiểu để dự đoán cân nặng từ chiều cao, và cân nặng dự đoán của một người lớn cao 180 cm.
:::
