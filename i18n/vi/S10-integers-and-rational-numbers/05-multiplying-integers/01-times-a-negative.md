---
title: "Nhân với một số âm"
source: content/S10-integers-and-rational-numbers/05-multiplying-integers/01-times-a-negative.md
source_hash: "2f0e6401"
translator: agent
reviewed_by: ""
---

Mai nợ mỗi người trong 3 người bạn 4 đồng. Tất cả bạn ấy nợ bao nhiêu? Bạn ấy nợ $4 + 4 + 4 = 12$. Viết bằng số có dấu, mỗi khoản nợ là $-4$, và số dư của bạn ấy là $(-4) + (-4) + (-4) = -12$. Ba khoản nợ 4 làm thành một khoản nợ 12. Trong những cuốn sách trước, $3 \times 4$ có nghĩa là $4 + 4 + 4$. Vậy viết $3 \times (-4) = -12$ là hợp lý.

## Phép cộng lặp lại

Với các số tự nhiên, phép nhân là phép cộng lặp lại: $3 \times 4$ là tổng của 3 số, mỗi số bằng 4. Nghĩa này vẫn dùng được khi số được cộng là số âm.

::: definition def:imu-repeated (Một số tự nhiên nhân với một số) {lean="none: the school meaning of n x b as repeated addition; Mathlib has nsmul_eq_mul"}
Với một số tự nhiên $n$ và một số $b$ bất kì, tích $n \times b$ là tổng của $n$ số, mỗi số bằng $b$. Với $n = 0$, tích bằng 0.
:::

Vậy $3 \times (-4) = (-4) + (-4) + (-4)$. Trên trục số, đó là ba bước đi 4 đơn vị sang trái, bắt đầu từ 0. Các bước dừng ở $-12$, như trong @fig:imu-jumps.

::: figure fig:imu-jumps {fig=s10-imu-jumps width=1}
$3 \times (-4)$ là ba bước $-4$ bắt đầu từ 0. Các bước dừng ở $-12$.
:::

Với thẻ, $-4$ là một nhóm 4 thẻ âm. Ba nhóm như vậy làm thành 12 thẻ âm, như trong @fig:imu-counters. Không có thẻ dương nào, nên không có [[zero-pair|cặp triệt tiêu]] nào, và giá trị là $-12$.

::: figure fig:imu-counters {fig=s10-imu-counters width=0.85}
$3 \times (-4)$ bằng thẻ. Ba nhóm 4 thẻ âm làm thành 12 thẻ âm, nên $3 \times (-4) = -12$.
:::

::: proposition prop:imu-whole-times-negative (Một số tự nhiên nhân với một số âm)
Với một số tự nhiên $n$ và một số dương $b$,
$$n \times (-b) = -(n \times b).$$
:::

::: proof
Theo định nghĩa, $n \times (-b)$ là tổng của $n$ số, mỗi số bằng $-b$. Các số này đều âm. Theo Chương 3, để cộng các số cùng dấu, ta cộng các giá trị tuyệt đối của chúng và giữ nguyên dấu. Các giá trị tuyệt đối là $n$ số, mỗi số bằng $b$, và tổng của chúng là $n \times b$. Dấu là dấu âm, nên tổng là $-(n \times b)$. Với $n = 0$, cả hai vế đều bằng 0.
:::

::: example ex:imu-repeated (Số tự nhiên nhân với số âm)
1. $3 \times (-4) = (-4) + (-4) + (-4) = -12$.
2. $5 \times (-2) = -10$.
3. $4 \times (-2.5) = -10$.
4. $2 \times (-\tfrac{3}{4}) = -\tfrac{6}{4} = -\tfrac{3}{2}$.
5. $1 \times (-7) = -7$ và $0 \times (-7) = 0$.
:::

::: example ex:imu-repeated-non (Một ví dụ sai)
Leo viết $3 \times (-4) = -1$. Bạn ấy đã dùng quy tắc cộng hai số khác dấu, và tính $3 + (-4)$. Nhưng $3 \times (-4)$ không phải là tổng của 3 và $-4$. Nó là tổng của ba số, mỗi số bằng $-4$. Vậy $3 \times (-4) = -12$.
:::

## Tốc độ thay đổi

Nhiều sự thay đổi diễn ra với tốc độ đều. Một thợ lặn xuống sâu thêm 6 m mỗi phút. Sự thay đổi mỗi phút là $-6$ m. Sau 5 phút, sự thay đổi là $5 \times (-6)$.

::: example ex:imu-diver (Một thợ lặn lặn xuống)
Một thợ lặn đang ở $-2$ m. Cô ấy xuống sâu thêm 6 m mỗi phút trong 5 phút. Khi đó cô ấy ở đâu?

Bước 1. Viết sự thay đổi mỗi phút thành một số có dấu. Đi xuống là âm, nên nó là $-6$ m.

Bước 2. Sự thay đổi trong 5 phút là tổng của 5 lần thay đổi $-6$: $5 \times (-6) = -30$ m.

Bước 3. Cộng sự thay đổi vào điểm xuất phát: $-2 + (-30) = -32$.

Bước 4. Cô ấy ở $-32$ m, tức là 32 m dưới mặt nước.
:::

::: pitfall pit:imu-not-adding (Tích không phải là tổng)
Các quy tắc cộng của Chương 3 không cho ta tích. Trong $3 + (-4)$, hai số triệt tiêu nhau một phần, và tổng là $-1$. Trong $3 \times (-4)$, ta cộng ba số bằng $-4$, và không có gì triệt tiêu, nên tích là $-12$. Trước hết hãy hỏi: đây là một tổng hay một tích?
:::

::: check chk:imu-times-a-negative
1. Viết $4 \times (-3)$ thành một tổng, và tính nó. Biểu diễn nó trên trục số.
2. Tính $6 \times (-5)$, $2 \times (-1.5)$ và $3 \times (-\tfrac{2}{5})$.
3. Nhiệt độ giảm 2 độ mỗi giờ trong 7 giờ. Tìm sự thay đổi của nhiệt độ.
4. Tính $5 + (-3)$ và $5 \times (-3)$.
:::
