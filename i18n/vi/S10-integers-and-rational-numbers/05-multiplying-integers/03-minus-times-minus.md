---
title: "Âm nhân âm"
source: content/S10-integers-and-rational-numbers/05-multiplying-integers/03-minus-times-minus.md
source_hash: "34a4f6b7"
translator: agent
reviewed_by: ""
---

Bây giờ là câu hỏi chính: $(-3) \times (-4)$ bằng bao nhiêu? Phép cộng lặp lại không trả lời được, và tính chất giao hoán cũng không giúp được, vì cả hai thừa số đều âm. Trước hết hãy nhìn một quy luật. Trong bảng, thừa số thứ hai giảm 1 ở mỗi hàng, và tích tăng 3.

| Tích | Giá trị |
| --- | --- |
| $(-3) \times 3$ | $-9$ |
| $(-3) \times 2$ | $-6$ |
| $(-3) \times 1$ | $-3$ |
| $(-3) \times 0$ | $0$ |
| $(-3) \times (-1)$ | $?$ |
| $(-3) \times (-2)$ | $?$ |

Nếu quy luật tiếp tục, các giá trị tiếp theo là 3 và 6. Cái bể ở đầu chương cũng cho một câu trả lời như vậy: $(-3) \times (-4) = 12$. Nhưng một quy luật không phải là một chứng minh. Vì sao quy luật phải tiếp tục? Chứng minh đến từ tính chất phân phối.

## Chứng minh

::: theorem thm:imu-minus-one-squared (Âm một nhân âm một)
$$(-1) \times (-1) = 1.$$
:::

::: proof
Theo @prop:imu-zero và tính chất giao hoán, $(-1) \times 0 = 0$. Viết 0 thành $1 + (-1)$. Khi đó
$$0 = (-1) \times (1 + (-1)) = (-1) \times 1 + (-1) \times (-1),$$
theo tính chất phân phối. Theo quy tắc nhân với 1, $(-1) \times 1 = -1$. Vậy $0 = -1 + (-1) \times (-1)$. Điều này nói rằng $(-1) \times (-1)$ là một số cộng với $-1$ được 0. Chỉ có một số như vậy, là số đối của $-1$, tức là 1. Vậy $(-1) \times (-1) = 1$.
:::

Chứng minh chỉ dùng các tính chất và các quy tắc của Chương 3. Vậy nếu muốn các tính chất đúng với các số âm, thì không có sự lựa chọn nào khác: $(-1) \times (-1)$ phải bằng 1. Từ đây, mọi tích của các số có dấu đều suy ra được.

::: theorem thm:imu-sign-rules (Quy tắc dấu)
Với mọi số $a$ và $b$,
$$(-a) \times b = -(a \times b), \qquad a \times (-b) = -(a \times b), \qquad (-a) \times (-b) = a \times b.$$
:::

::: proof
Theo @prop:imu-minus-one, $-a = (-1) \times a$ và $-b = (-1) \times b$. Với quy tắc thứ nhất, $(-a) \times b = ((-1) \times a) \times b = (-1) \times (a \times b)$ theo tính chất kết hợp, và số này bằng $-(a \times b)$ theo @prop:imu-minus-one. Quy tắc thứ hai suy ra từ quy tắc thứ nhất theo tính chất giao hoán. Với quy tắc thứ ba, tính chất giao hoán và kết hợp cho phép ta gom hai thừa số $-1$ lại:
$$(-a) \times (-b) = ((-1) \times a) \times ((-1) \times b) = ((-1) \times (-1)) \times (a \times b) = 1 \times (a \times b) = a \times b.$$
Các bước cuối dùng @thm:imu-minus-one-squared và quy tắc nhân với 1.
:::

Nói bằng lời: để nhân hai số, hãy nhân các [[absolute-value-as-distance|giá trị tuyệt đối]] của chúng. Tích dương khi hai dấu giống nhau, và âm khi hai dấu khác nhau. @fig:imu-grid cho thấy các tích của các số từ $-3$ đến 3. Các tích âm nằm ở hai góc, nơi các thừa số khác dấu.

::: figure fig:imu-grid {fig=s10-imu-grid width=0.65}
Các tích $a \times b$ với $a$ và $b$ từ $-3$ đến 3. Các ô tô màu có tích âm. Chúng nằm ở hai góc mà một thừa số âm và thừa số kia dương.
:::

::: example ex:imu-sign-rules (Dùng các quy tắc)
1. $(-2) \times (-5) = 2 \times 5 = 10$.
2. $(-4) \times (-6) = 24$.
3. $(-4) \times 3 = -12$ và $4 \times (-3) = -12$.
4. $(-1.5) \times (-4) = 6$.
5. $(-\tfrac{2}{3}) \times \tfrac{3}{4} = -\tfrac{6}{12} = -\tfrac{1}{2}$.
:::

::: example ex:imu-sign-rules-non (Một ví dụ sai)
Leo viết $(-2) \times (-5) = -10$. Bạn ấy nói: “Cùng dấu thì giữ dấu.” Nhưng đó là quy tắc của phép cộng: $-2 + (-5) = -7$. Với phép nhân, hai thừa số cùng dấu cho một tích dương. Vậy $(-2) \times (-5) = 10$.
:::

## Cách nhân hai số bất kỳ

::: example ex:imu-method-two (Nhân hai số có dấu)
Tính $(-12) \times (-15)$ và $(-12) \times 15$.

Bước 1. Xác định dấu. Trong $(-12) \times (-15)$ hai dấu giống nhau, nên tích dương. Trong $(-12) \times 15$ hai dấu khác nhau, nên tích âm.

Bước 2. Nhân các giá trị tuyệt đối: $12 \times 15 = 180$.

Bước 3. Ghép dấu và độ lớn: $(-12) \times (-15) = 180$ và $(-12) \times 15 = -180$.

Bước 4. Kiểm tra bằng tính chất phân phối: $(-12) \times (-15) + (-12) \times 15 = (-12) \times 0 = 0$. Hai tích là hai số đối nhau, đúng như phải thế.
:::

::: pitfall pit:imu-addition-rule (Quy tắc cộng không phải là quy tắc nhân)
Với phép cộng, $-2 + (-5)$ giữ dấu và bằng $-7$. Với phép nhân, $(-2) \times (-5)$ dương và bằng 10. Trước khi dùng một quy tắc, hãy nói to quy tắc đó dành cho phép tính nào.
:::

::: check chk:imu-minus-times-minus
1. Tính $(-6) \times (-7)$, $(-6) \times 7$ và $6 \times (-7)$.
2. Tính $(-0.5) \times (-12)$ và $(-\tfrac{1}{2}) \times (-\tfrac{2}{5})$.
3. Hoàn thành bảng ở đầu mục này, và kiểm tra nó bằng các quy tắc.
4. Trong chứng minh của @thm:imu-minus-one-squared, vì sao ta có thể viết 0 thành $1 + (-1)$?
:::
