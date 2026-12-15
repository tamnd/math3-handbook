---
title: "Cộng với số đối"
source: content/S10-integers-and-rational-numbers/04-subtracting-integers/02-adding-the-opposite.md
source_hash: "9742265f"
translator: agent
reviewed_by: ""
---

Các lần di chuyển trên trục số dùng tốt với những số nhỏ. Nhưng $-348 - 275$ bằng bao nhiêu? Đếm từng đơn vị trên trục số thì chậm. Ở Chương 3 bạn đã học các quy tắc nhanh để cộng. Trong mục này bạn chứng minh một quy tắc biến mọi phép trừ thành một phép cộng. Sau đó các quy tắc cộng làm phần việc còn lại.

## Hai đường đến cùng một điểm

Ta nhìn $3 - 5$ và $3 + (-5)$. Biểu thức thứ nhất là lần di chuyển từ 5 đến 3, đi 2 đơn vị sang trái, nên $3 - 5 = -2$. Biểu thức thứ hai bắt đầu tại 3 và di chuyển 5 đơn vị sang trái, và dừng ở $-2$. @fig:isb-same-move cho thấy cả hai. Hai đáp số giống nhau.

::: figure fig:isb-same-move {fig=s10-isb-same-move width=1}
(a) $3 - 5$ là lần di chuyển từ 5 đến 3, tức là $-2$. (b) $3 + (-5)$ bắt đầu tại 3 và di chuyển 5 đơn vị sang trái, tới $-2$. Vậy $3 - 5 = 3 + (-5)$.
:::

Điều tương tự xảy ra với các số khác. Bảng dưới đây so sánh một vài hiệu với các tổng.

| Hiệu | Tổng | Giá trị |
| --- | --- | --- |
| $8 - 3$ | $8 + (-3)$ | $5$ |
| $2 - 6$ | $2 + (-6)$ | $-4$ |
| $-1 - 4$ | $-1 + (-4)$ | $-5$ |
| $-7 - (-2)$ | $-7 + 2$ | $-5$ |

Ở mỗi hàng, tổng cộng với [[opposite-number|số đối]] của số đứng sau dấu trừ. Một bảng cho thấy một quy luật, nhưng nó không chứng minh rằng quy luật đó tiếp tục đúng với mọi số. Phần chứng minh ở ngay sau đây.

::: theorem thm:isb-add-opposite (Phép trừ là cộng với số đối)
Với hai số bất kỳ $a$ và $b$,
$$a - b = a + (-b).$$
:::

::: proof
Theo định nghĩa, $a - b$ là số mà bạn cộng vào $b$ để được $a$. Vậy ta phải chứng tỏ rằng $a + (-b)$ là một số như thế: $b$ cộng với $a + (-b)$ bằng $a$. Theo tính chất giao hoán và tính chất kết hợp, ta có thể đổi thứ tự và cách nhóm của một tổng. Vậy $b + (a + (-b)) = a + (b + (-b))$. Theo Chương 3, một số cộng với số đối của nó bằng 0, nên biểu thức này bằng $a + 0 = a$. Và chỉ có một lần di chuyển từ $b$ đến $a$, nên chỉ có một số cộng vào $b$ cho kết quả $a$. Số đó là $a - b$, và nó cũng là $a + (-b)$.
:::

## Trừ bằng thẻ

Các tấm thẻ cho thấy cùng quy tắc này. Để tìm $2 - 5$, bắt đầu với 2 thẻ dương. Bạn phải bớt đi 5 thẻ dương, nhưng bạn chỉ có 2 thẻ. Vậy bạn đặt thêm 3 [[zero-pair|cặp triệt tiêu]]. Chúng có giá trị 0, nên nhóm vẫn có giá trị 2, nhưng bây giờ nó có 5 thẻ dương. Bớt chúng đi. Còn lại 3 thẻ âm, nên $2 - 5 = -3$. @fig:isb-take-positive cho thấy hai bước này.

::: figure fig:isb-take-positive {fig=s10-isb-take-positive width=0.9}
$2 - 5$ bằng thẻ. (a) Số 2 dưới dạng 5 thẻ dương và 3 thẻ âm: ba cặp triệt tiêu đã được đặt thêm vào. (b) 5 thẻ dương được bớt đi, và còn lại 3 thẻ âm. Vậy $2 - 5 = -3$.
:::

Bớt đi 5 thẻ dương để lại cùng một nhóm như khi đặt thêm 5 thẻ âm rồi lấy ra 5 cặp triệt tiêu. Vậy bớt đi 5 có cùng tác dụng như cộng với $-5$: $2 - 5 = 2 + (-5)$.

::: example ex:isb-add-opp (Cộng với số đối)
1. $4 - 9 = 4 + (-9) = -5$.
2. $-6 - 2 = -6 + (-2) = -8$.
3. $-348 - 275 = -348 + (-275) = -623$.
4. $1.5 - 4 = 1.5 + (-4) = -2.5$.
5. $\tfrac{1}{3} - \tfrac{1}{2} = \tfrac{1}{3} + (-\tfrac{1}{2}) = \tfrac{2}{6} + (-\tfrac{3}{6}) = -\tfrac{1}{6}$.
:::

::: example ex:isb-add-opp-non (Một phản ví dụ)
Leo viết $4 - 9 = -4 + 9 = 5$. Bạn ấy đã đổi dấu của số thứ nhất. Nhưng quy tắc chỉ thay đổi số đứng sau dấu trừ. Số thứ nhất giữ nguyên. Đáp số đúng là $4 - 9 = 4 + (-9) = -5$. Một phép kiểm tra cho thấy lỗi sai: $9 + 5 = 14$, không phải 4, nhưng $9 + (-5) = 4$.
:::

## Một cách làm cho mọi hiệu

::: example ex:isb-rewrite (Trừ hai số bất kỳ)
Tìm $-15 - 27$.

Bước 1. Đổi phép trừ thành phép cộng với số đối. Số đối của 27 là $-27$, nên $-15 - 27 = -15 + (-27)$.

Bước 2. Nhìn các dấu. Cả hai số đều là số âm, nên dùng quy tắc cho hai số cùng dấu ở Chương 3.

Bước 3. Cộng các giá trị tuyệt đối: $15 + 27 = 42$.

Bước 4. Giữ nguyên dấu. Cả hai số đều là số âm, nên $-15 - 27 = -42$.

Bước 5. Kiểm tra bằng định nghĩa: $27 + (-42) = -15$. Kết quả đúng.
:::

::: pitfall pit:isb-change-both (Hai thay đổi, không phải một)
Để dùng quy tắc, bạn làm hai thay đổi. Dấu trừ trở thành dấu cộng, và số đứng sau nó trở thành số đối của nó. Giữ nguyên số thứ nhất. Nếu bạn chỉ làm một thay đổi, đáp số sẽ sai: $8 - 3$ không phải là $8 + 3$, và cũng không phải là $8 - (-3)$.
:::

::: check chk:isb-adding-the-opposite
1. Viết mỗi hiệu thành một tổng và tìm nó: $3 - 8$, $-5 - 4$ và $0 - 7$.
2. Tìm $2.5 - 6$ và $-\tfrac{1}{4} - \tfrac{1}{2}$.
3. Biểu diễn $1 - 4$ bằng thẻ. Bạn phải đặt thêm bao nhiêu cặp triệt tiêu?
4. Mai nói: “Quy tắc $a - b = a + (-b)$ chỉ đúng khi $b$ là số dương.” Bạn ấy có đúng không? Hãy nhìn phần chứng minh.
:::
