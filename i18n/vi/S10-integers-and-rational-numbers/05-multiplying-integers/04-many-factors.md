---
title: "Nhiều thừa số"
source: content/S10-integers-and-rational-numbers/05-multiplying-integers/04-many-factors.md
source_hash: "31d55f5e"
translator: agent
reviewed_by: ""
---

Dấu của $(-1) \times (-1) \times (-1)$ là gì? Hãy nhân từ trái sang phải. Hai thừa số đầu cho 1, và $1 \times (-1) = -1$. Với thừa số thứ tư là $-1$, tích lại bằng 1. Mỗi thừa số $-1$ đổi dấu của tích. Với tích của nhiều thừa số, chỉ cần đếm các thừa số âm là tìm được dấu.

## Đếm các thừa số âm

@fig:imu-running cho thấy tích $(-2) \times 3 \times (-1) \times (-4)$, tính từ trái sang phải. Sau mỗi thừa số âm, dấu của tích đổi. Sau mỗi thừa số dương, dấu giữ nguyên.

::: figure fig:imu-running {fig=s10-imu-running width=1}
Tích $(-2) \times 3 \times (-1) \times (-4)$ tính từ trái sang phải. Các tích tính đến mỗi bước là $-2$, $-6$, 6 và $-24$. Các ô tô màu chứa số âm. Ba thừa số âm làm cho tích âm.
:::

::: proposition prop:imu-count (Dấu của một tích)
Trong một tích của nhiều số:

1. nếu một thừa số bằng 0, thì tích bằng 0;
2. nếu không có thừa số nào bằng 0, thì tích dương khi số các thừa số âm là số chẵn, và âm khi số đó là số lẻ.
:::

::: proof
Theo tính chất kết hợp, ta có thể nhân từ trái sang phải, mỗi lần một thừa số. Với phần 1, ở một bước nào đó các tích tính dần gặp thừa số 0. Tích ở bước đó là một số nhân với 0, bằng 0 theo @prop:imu-zero và tính chất giao hoán. Sau đó, mỗi bước nhân 0 với một số và cho 0. Với phần 2, bắt đầu từ thừa số thứ nhất. Theo @thm:imu-sign-rules, nhân với một thừa số dương giữ nguyên dấu, và nhân với một thừa số âm đổi dấu. Trước mọi thừa số, dấu là dương, và nó đổi một lần ứng với mỗi thừa số âm. Sau một số chẵn lần đổi, dấu là dương, và sau một số lẻ lần đổi, dấu là âm.
:::

::: example ex:imu-many (Tích của nhiều thừa số)
1. $(-1) \times (-1) \times (-1) = -1$: ba thừa số âm, một số lẻ.
2. $(-2) \times (-2) \times (-2) \times (-2) = 16$: bốn thừa số âm, một số chẵn.
3. $(-5) \times 4 \times (-3) \times 0 \times (-7) = 0$: một thừa số bằng 0.
4. $(-0.5) \times (-4) \times (-3) = -6$.
5. $(-1) \times 2 \times (-3) \times 4 \times (-5) = -120$.
:::

::: example ex:imu-many-non (Một ví dụ sai)
Leo nói: “$(-2) \times (-3) \times 5$ có số âm, nên tích âm.” Nhưng có hai thừa số âm, một số chẵn. Dấu của chúng triệt tiêu nhau, như trong $(-2) \times (-3) = 6$. Vậy tích là $6 \times 5 = 30$, một số dương.
:::

## Cách nhân nhiều thừa số

Tính chất kết hợp và giao hoán cho phép bạn nhân các thừa số theo thứ tự bất kỳ. Hãy chọn một thứ tự làm cho phần độ lớn dễ tính.

::: example ex:imu-method-many (Một tích của bốn thừa số)
Tính $(-25) \times (-7) \times 4 \times (-2)$.

Bước 1. Tìm thừa số 0. Không có.

Bước 2. Đếm các thừa số âm: $-25$, $-7$ và $-2$. Có 3 thừa số, một số lẻ, nên tích âm.

Bước 3. Nhân các giá trị tuyệt đối theo một thứ tự dễ: $25 \times 4 = 100$ và $7 \times 2 = 14$, nên độ lớn là $100 \times 14 = 1{,}400$.

Bước 4. Ghép dấu và độ lớn. Tích là $-1{,}400$.
:::

::: pitfall pit:imu-count-factors (Đếm thừa số, không đếm gạch ngang)
Chỉ đếm các thừa số âm của một tích. Dấu trừ của một phép trừ không phải là một thừa số. Trong $(-2) \times 3 - 4$, có một thừa số âm và một phép trừ: giá trị là $-6 - 4 = -10$. Ngoài ra, một thừa số như $-(-3)$ là số dương 3.
:::

::: check chk:imu-many-factors
1. Tìm dấu, rồi tìm giá trị: $(-2) \times (-3) \times (-4)$ và $(-1) \times (-1) \times (-1) \times (-1) \times (-1) \times (-1)$.
2. Tính $(-4) \times 5 \times (-25)$ theo một thứ tự dễ.
3. Tính $(-8) \times 13 \times 0 \times (-6)$.
4. Một tích của 7 số, không số nào bằng 0, là số dương. Có thể có bao nhiêu thừa số âm?
:::
