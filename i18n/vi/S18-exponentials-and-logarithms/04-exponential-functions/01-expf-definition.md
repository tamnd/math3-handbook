---
title: "Hàm số $b^x$"
source: content/S18-exponentials-and-logarithms/04-exponential-functions/01-expf-definition.md
source_hash: "02cb2994"
translator: agent
reviewed_by: ""
---

Trong Chương 1, một đàn vi khuẩn tăng gấp đôi sau mỗi giờ, và ta chỉ biết số vi khuẩn tại các giờ tròn. Chương 3 đã cho $2^x$ một nghĩa với mọi số thực $x$. Bây giờ ta có thể hỏi số vi khuẩn tại mọi thời điểm, và vẽ một đường cong thay cho các điểm rời nhau.

## Định nghĩa

::: definition def:expf-function (Hàm số mũ)
Cho $b$ là một số dương với $b \ne 1$. Hàm số $f$ với $f(x) = b^x$ cho mọi số thực $x$ là **hàm số mũ** cơ số $b$.
:::

Theo Chương 3, lũy thừa $b^x$ có nghĩa với mọi số thực $x$ khi $b > 0$. Vậy [[function-domain|tập xác định]] của một hàm số mũ là tập tất cả các số thực. Cơ số 1 bị loại ra, vì $1^x = 1$ với mọi $x$, và hàm số sẽ là hằng số 1. Các cơ số âm bị loại ra vì $b^x$ không có nghĩa với chúng khi $x$ không là số nguyên (@prop:rexp-no-negative).

Biến nằm ở số mũ. Đây là chỗ khác nhau giữa hàm số mũ $2^x$ và hàm bình phương $x^2$, trong đó biến là cơ số.

::: pitfall pit:expf-power (Một lũy thừa của $x$ không phải là hàm số mũ)
Ben gọi $y = x^3$ là một hàm số mũ, “vì nó có số mũ”. Không phải vậy. Trong $x^3$ số mũ cố định và cơ số thay đổi; trong $3^x$ cơ số cố định và số mũ thay đổi. Hãy thử cả hai tại $x = 2$ và $x = 4$: $x^3$ đi từ 8 lên 64, còn $3^x$ đi từ 9 lên 81.
:::

## Từ bảng giá trị đến đường cong

::: example ex:expf-table
Bảng cho $2^x$ và $\left(\frac{1}{2}\right)^x = 2^{-x}$ với một số giá trị của $x$. Các giá trị tại các số có phần lẻ một nửa đến từ $2^{1/2} = \sqrt{2} \approx 1.414$.

| $x$ | $-3$ | $-2$ | $-1$ | $-\frac{1}{2}$ | $0$ | $\frac{1}{2}$ | $1$ | $\frac{3}{2}$ | $2$ | $3$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $2^x$ | $\frac{1}{8}$ | $\frac{1}{4}$ | $\frac{1}{2}$ | $0.707$ | $1$ | $1.414$ | $2$ | $2.828$ | $4$ | $8$ |
| $2^{-x}$ | $8$ | $4$ | $2$ | $1.414$ | $1$ | $0.707$ | $\frac{1}{2}$ | $0.354$ | $\frac{1}{4}$ | $\frac{1}{8}$ |

@fig:expf-table vẽ các điểm của hàng thứ nhất, rồi vẽ toàn bộ [[function-graph|đồ thị]].
:::

::: figure fig:expf-table {fig=s18-expf-table width=0.9}
(a) Các điểm $(x, 2^x)$ tại các số nguyên và các số có phần lẻ một nửa từ $-3$ đến $3$. (b) Chương 3 lấp các khoảng trống, và các điểm nối lại thành một đường cong trơn, đồ thị của $y = 2^x$.
:::

Mỗi bước 1 sang phải làm chiều cao tăng gấp đôi, và mỗi bước 1 sang trái làm chiều cao giảm một nửa. Một bước $\frac{1}{2}$ nhân chiều cao với $\sqrt{2}$. Tổng quát, một bước $h$ sang phải nhân chiều cao với $2^h$, vì $2^{x + h} = 2^x \cdot 2^h$ theo quy tắc tích. Vậy hình dạng của đường cong ở mọi chỗ đều như nhau: chỉ có tỉ lệ của các chiều cao thay đổi.

## Tăng trưởng tại mọi thời điểm

::: example ex:expf-bacteria
Một đàn vi khuẩn có 500 con lúc 12 giờ trưa và tăng gấp đôi sau mỗi giờ. Sau $t$ giờ nó có $Q(t) = 500 \cdot 2^t$ con. Chương 1 đã cho $Q(t)$ với các số nguyên $t$. Bây giờ $t$ có thể là bất kỳ số thực nào. Sau một giờ rưỡi, $Q(1.5) = 500 \cdot 2^{1.5} = 500 \cdot 2\sqrt{2} \approx 1414$. Nửa giờ trước 12 giờ trưa, $Q(-0.5) = \frac{500}{\sqrt{2}} \approx 354$. @fig:expf-bacteria cho thấy đường cong.

Hệ số cho nửa giờ là $\sqrt{2} \approx 1.414$, nên đàn vi khuẩn tăng khoảng 41 % sau mỗi nửa giờ. Hai lần nửa giờ cho $\sqrt{2} \cdot \sqrt{2} = 2$, hệ số của một giờ.
:::

::: figure fig:expf-bacteria {fig=s18-expf-bacteria width=0.75}
Đàn vi khuẩn của @ex:expf-bacteria. Các chấm là số vi khuẩn tại các giờ tròn từ Chương 1. Đường cong $Q(t) = 500 \cdot 2^t$ cho số vi khuẩn tại mọi thời điểm, ở đây $Q(1.5) \approx 1414$.
:::

## Nhiều cơ số

@fig:expf-family cho thấy các hàm số mũ với cơ số $1.5$, $2$, $3$ và $5$. Tất cả đều đi qua $(0, 1)$, vì $b^0 = 1$. Ở bên phải trục $y$, cơ số lớn hơn cho đường cong cao hơn, và ở bên trái thì cho đường cong thấp hơn. Đây là quy tắc “cơ số lớn hơn, lũy thừa lớn hơn” của @prop:rexp-base-order. Một cơ số gần 1 cho một đường cong thoải: $1.5^x$ cần khoảng 1,7 bước để tăng gấp đôi, còn $5^x$ nhân với 5 sau mỗi bước.

::: figure fig:expf-family {fig=s18-expf-family width=0.7}
Các hàm số mũ với cơ số $1.5$, $2$, $3$ và $5$. Tất cả đều đi qua $(0, 1)$. Với $x > 0$ cơ số lớn hơn thì cao hơn, và với $x < 0$ thì thấp hơn.
:::

::: check chk:expf-definition
1. Hàm số nào sau đây là hàm số mũ? $y = 4^x$, $y = x^4$, $y = 1^x$, $y = 0.3^x$, $y = (-2)^x$.
2. Tính $9^x$ với $x = -1$, $-\frac{1}{2}$, $0$, $\frac{1}{2}$ và $\frac{3}{2}$.
3. Trong @ex:expf-bacteria, lúc 1 giờ 15 phút chiều có bao nhiêu vi khuẩn? Cho giá trị chính xác và một số thập phân.
4. Số nào lớn hơn, $1.5^{-2}$ hay $5^{-2}$? Dùng @fig:expf-family, rồi kiểm tra bằng số.
:::
