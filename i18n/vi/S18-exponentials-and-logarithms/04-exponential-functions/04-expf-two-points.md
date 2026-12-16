---
title: "Một đường cong qua hai điểm"
source: content/S18-exponentials-and-logarithms/04-exponential-functions/04-expf-two-points.md
source_hash: "5e94ed91"
translator: agent
reviewed_by: ""
---

Hai điểm xác định một đường thẳng. Trong mục này ta chứng minh rằng hai điểm có chiều cao dương cũng xác định một đường cong $y = a \cdot b^x$, và ta dùng những đường cong như vậy để mô tả sự tăng và sự giảm trong thực tế.

## Mô hình tăng và giảm

::: definition def:expf-model (Mô hình hàm mũ)
Một **mô hình hàm mũ** của một đại lượng $Q$ thay đổi theo thời gian $t$ là một quy tắc
$$ Q(t) = a \cdot b^t \qquad \text{với } a > 0,\ b > 0,\ b \ne 1. $$
:::

Hai số này có ý nghĩa. Tại $t = 0$ mô hình cho $Q(0) = a$, [[initial-value|giá trị ban đầu]]. Sau mỗi đơn vị thời gian đại lượng được nhân với $b$, vì $Q(t + 1) = b \cdot Q(t)$. Với $b > 1$, số $b$ là [[growth-factor|hệ số tăng]] của Chương 1, và mô hình cho thấy [[exponential-growth|tăng trưởng theo hàm mũ]]. Với $b < 1$, nó là [[decay-factor|hệ số giảm]], và mô hình cho thấy [[exponential-decay|suy giảm theo hàm mũ]].

Một mức tăng $p$ % sau mỗi đơn vị thời gian cho hệ số $b = 1 + \frac{p}{100}$, và một mức giảm $p$ % cho $b = 1 - \frac{p}{100}$. Một thị trấn có 20 000 người và tăng 3 % mỗi năm có mô hình $Q(t) = 20\,000 \cdot 1.03^t$, với $t$ tính bằng năm.

## Hai điểm xác định đường cong

::: theorem thm:expf-two-points (Đường cong qua hai điểm)
Cho $(x_1, y_1)$ và $(x_2, y_2)$ là hai điểm với $x_1 \ne x_2$, $y_1 > 0$ và $y_2 > 0$. Có đúng một hàm số $f(x) = a \cdot b^x$ với $a > 0$ và $b > 0$ có đồ thị đi qua cả hai điểm. Cơ số và hệ số của nó là
$$ b = \left(\frac{y_2}{y_1}\right)^{1/(x_2 - x_1)}, \qquad a = \frac{y_1}{b^{x_1}}. $$
:::

::: proof
Giả sử $a \cdot b^{x_1} = y_1$ và $a \cdot b^{x_2} = y_2$. Chia phương trình thứ hai cho phương trình thứ nhất. Thừa số $a$ bị triệt tiêu, và quy tắc thương cho $b^{x_2 - x_1} = \frac{y_2}{y_1}$. Nâng cả hai vế lên lũy thừa $\frac{1}{x_2 - x_1}$. Theo quy tắc lũy thừa của lũy thừa, $b = \left(\frac{y_2}{y_1}\right)^{1/(x_2 - x_1)}$. Khi đó $a = \frac{y_1}{b^{x_1}}$. Vậy có nhiều nhất một hàm số như vậy.

Ngược lại, định nghĩa $b$ và $a$ bằng các công thức này. Khi đó $b > 0$, $a > 0$ và $a \cdot b^{x_1} = y_1$. Ngoài ra $b^{x_2 - x_1} = \frac{y_2}{y_1}$ theo quy tắc lũy thừa của lũy thừa, nên $a \cdot b^{x_2} = a \cdot b^{x_1} \cdot b^{x_2 - x_1} = y_1 \cdot \frac{y_2}{y_1} = y_2$.
:::

Nếu $y_1 = y_2$, công thức cho $b = 1$, và đường cong là đường thẳng nằm ngang $y = y_1$. Đây không phải là một mô hình hàm mũ, nhưng đường thẳng này vẫn là đường cong duy nhất có dạng $a \cdot b^x$ đi qua hai điểm.

::: example ex:expf-two-points
Tìm đường cong $y = a \cdot b^x$ đi qua $(1, 6)$ và $(3, 54)$.

Chia: $\frac{a b^3}{a b} = b^2 = \frac{54}{6} = 9$. Vì $b > 0$ nên $b = 3$. Khi đó $a \cdot 3 = 6$, nên $a = 2$, và đường cong là $y = 2 \cdot 3^x$. Kiểm tra: $2 \cdot 3^3 = 54$. @fig:expf-two-points so sánh đường cong với đường thẳng đi qua cùng hai điểm.
:::

::: figure fig:expf-two-points {fig=s18-expf-two-points width=0.7}
Đường cong $y = 2 \cdot 3^x$ đi qua $(1, 6)$ và $(3, 54)$. Từ $x = 1$ đến $x = 3$ chiều cao được nhân với $9 = 3^2$, nên mỗi bước một đơn vị nhân nó với 3. Đường nét đứt đi qua cùng hai điểm là mô hình tuyến tính.
:::

::: example ex:expf-yeast
Một nhà sinh học đếm tế bào nấm men trong một giọt dịch nuôi cấy. Sau 2 giờ cô đếm được 240 tế bào, và sau 5 giờ là 1920 tế bào. Tìm một mô hình hàm mũ, số tế bào ban đầu, và số tế bào sau 6 giờ.

Gọi $Q(t) = a \cdot b^t$. Khi đó $b^3 = \frac{1920}{240} = 8$, nên $b = 2$: số tế bào tăng gấp đôi sau mỗi giờ. Từ $a \cdot 2^2 = 240$ ta được $a = 60$. Vậy $Q(t) = 60 \cdot 2^t$, số tế bào ban đầu là 60, và $Q(6) = 60 \cdot 64 = 3840$.
:::

::: example ex:expf-car
Một chiếc ô tô mới có giá 20 000, và sau 2 năm còn 12 800. Giá trị của nó giảm cùng một phần trăm mỗi năm. Tìm mô hình và phần trăm đó.

$b^2 = \frac{12\,800}{20\,000} = 0.64$, nên $b = 0.8$, và $V(t) = 20\,000 \cdot 0.8^t$. Giá trị giảm 20 % mỗi năm. Sau 5 năm nó là $20\,000 \cdot 0.8^5 = 6553.6$. Chương 5 trở lại với kiểu mất giá trị này.
:::

## Tuyến tính hay hàm mũ?

Dữ liệu hiếm khi cho ta biết nên dùng mô hình nào. Phép thử của Chương 1 giúp ta: các bước thời gian bằng nhau với các hiệu bằng nhau thì cần một mô hình tuyến tính, còn với các tỉ số bằng nhau thì cần một mô hình hàm mũ (@prop:dbl-ratio-test).

::: example ex:expf-which
Hai bảng cho một đại lượng tại các thời điểm 0, 1, 2, 3 và 4.

| $t$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $A$ | 100 | 135 | 170 | 205 | 240 |
| $B$ | 100 | 135 | 182 | 246 | 332 |

Với $A$ các hiệu đều bằng 35, nên $A(t) = 100 + 35t$. Với $B$ các hiệu là 35, 47, 64 và 86, nhưng các tỉ số $1.35$, $1.348$, $1.352$ và $1.350$ đều gần $1.35$. Vậy $B(t) \approx 100 \cdot 1.35^t$. Tại $t = 10$ hai mô hình cho 450 và khoảng 2011, như @fig:expf-data cho thấy.
:::

::: figure fig:expf-data {fig=s18-expf-data width=0.92}
Các bảng của @ex:expf-which. (a) Dữ liệu của $A$ nằm trên một đường thẳng, và các bước đi lên bằng nhau. (b) Dữ liệu của $B$ nằm trên đường cong $y = 100 \cdot 1.35^t$, và mỗi bước đi lên gấp 1.35 lần bước trước. (c) Cả hai mô hình cho tới $t = 10$: đường cong bỏ xa đường thẳng.
:::

Một mô hình là một công cụ, không phải một quy luật của tự nhiên. Không đàn vi khuẩn nào tăng gấp đôi mãi mãi, vì thức ăn và chỗ ở sẽ cạn. Một mô hình khớp với vài điểm dữ liệu thì tốt ở gần các điểm đó, và nó có thể sai ở xa chúng. Phần bài tập yêu cầu bạn kiểm tra các mô hình trên dữ liệu thực.

::: check chk:expf-two-points
1. Tìm đường cong $y = a \cdot b^x$ đi qua $(0, 5)$ và $(2, 45)$.
2. Tìm đường cong $y = a \cdot b^x$ đi qua $(2, 1)$ và $(4, \frac{1}{4})$. Đây là tăng hay giảm?
3. Một thị trấn có 8000 người và tăng 2.5 % mỗi năm. Viết mô hình, và cho biết dân số sau 10 năm.
4. Các giá trị 50, 60, 72, 86.4 được đo tại các bước thời gian bằng nhau. Mô hình tuyến tính hay mô hình hàm mũ tốt hơn? Cho biết mô hình.
:::
