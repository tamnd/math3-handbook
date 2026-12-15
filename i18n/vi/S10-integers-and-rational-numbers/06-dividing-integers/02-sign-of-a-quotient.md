---
title: "Dấu của một thương"
source: content/S10-integers-and-rational-numbers/06-dividing-integers/02-sign-of-a-quotient.md
source_hash: "a47ee9ee"
translator: agent
reviewed_by: ""
---

$(-18) \div (-6)$ bằng bao nhiêu? Hãy đặt câu hỏi về phép nhân: “số nào nhân với $-6$ thì được $-18$?”. Trên trục số, một bước $-6$ đi 6 đơn vị sang trái. Cần bao nhiêu bước như vậy để đi từ 0 đến $-18$? Ba bước, như trong @fig:idv-how-many. Và $3 \times (-6) = -18$. Vậy $(-18) \div (-6) = 3$, một số dương.

::: figure fig:idv-how-many {fig=s10-idv-how-many width=0.8}
Ba bước $-6$ đưa 0 đến $-18$. Vậy $3 \times (-6) = -18$ và $(-18) \div (-6) = 3$.
:::

Bảng cho thấy bốn thương của 12 và 3 với mọi cách chọn dấu. Mỗi thương được kiểm tra bằng cách nhân ngược lại.

| Thương | Giá trị | Kiểm tra |
| --- | --- | --- |
| $12 \div 3$ | $4$ | $4 \times 3 = 12$ |
| $(-12) \div 3$ | $-4$ | $(-4) \times 3 = -12$ |
| $12 \div (-3)$ | $-4$ | $(-4) \times (-3) = 12$ |
| $(-12) \div (-3)$ | $4$ | $4 \times (-3) = -12$ |

Độ lớn luôn là 4. Chỉ có dấu thay đổi. Định lý sau cho thấy điều này đúng với mọi số.

::: theorem thm:idv-sign-rules (Quy tắc dấu của phép chia)
Cho $a$ và $b$ là các số, trong đó $b$ khác 0. Khi đó
$$(-a) \div b = -(a \div b), \qquad a \div (-b) = -(a \div b), \qquad (-a) \div (-b) = a \div b.$$
:::

::: proof
Đặt $c = a \div b$, nên $c \times b = a$. Ta dùng quy tắc dấu của Chương 5.

Với quy tắc thứ nhất, $(-c) \times b = -(c \times b) = -a$. Vậy $-c$ nhân với $b$ được $-a$, và theo @prop:idv-one-quotient, $(-a) \div b = -c$.

Với quy tắc thứ hai, $(-c) \times (-b) = c \times b = a$. Vậy $-c$ nhân với $-b$ được $a$, và $a \div (-b) = -c$.

Với quy tắc thứ ba, $c \times (-b) = -(c \times b) = -a$. Vậy $c$ nhân với $-b$ được $-a$, và $(-a) \div (-b) = c$.
:::

Nói bằng lời: để chia hai số, hãy chia các [[absolute-value-as-distance|giá trị tuyệt đối]] của chúng. Thương dương khi hai dấu giống nhau, và âm khi hai dấu khác nhau. Đây cũng chính là các quy tắc của tích. Điều này không phải ngẫu nhiên: một thương là một thừa số còn thiếu, nên nó phải theo các quy tắc của tích.

::: example ex:idv-sign-rules (Dùng các quy tắc)
1. $(-18) \div (-6) = 18 \div 6 = 3$.
2. $(-56) \div 8 = -7$ và $56 \div (-8) = -7$.
3. $(-4.8) \div (-1.2) = 4$.
4. $9 \div (-0.5) = -18$.
5. $(-1) \div (-1) = 1$ và $a \div (-1) = -a$ với mọi số $a$.
:::

::: example ex:idv-sign-rules-non (Một ví dụ sai)
Leo viết $(-18) \div (-6) = -3$. Bạn ấy nói: “Cả hai số đều âm, nên đáp số âm.” Bạn ấy kiểm tra: $(-3) \times (-6) = 18$. Nhưng bạn ấy cần $-18$. Vậy $-3$ sai. Hai số cùng dấu cho một thương dương: $(-18) \div (-6) = 3$.
:::

Gạch phân số cũng có nghĩa là phép chia. Vậy $\tfrac{-12}{3} = (-12) \div 3 = -4$ và $\tfrac{12}{-3} = 12 \div (-3) = -4$. Chương 9 dùng điều này để viết phân số âm theo ba cách.

## Cách chia hai số bất kì

::: example ex:idv-method-signs (Chia hai số có dấu)
Tính $(-84) \div (-12)$ và $(-84) \div 12$.

Bước 1. Xác định dấu. Trong $(-84) \div (-12)$ hai dấu giống nhau, nên thương dương. Trong $(-84) \div 12$ hai dấu khác nhau, nên thương âm.

Bước 2. Chia các giá trị tuyệt đối: $84 \div 12 = 7$.

Bước 3. Ghép dấu và độ lớn: $(-84) \div (-12) = 7$ và $(-84) \div 12 = -7$.

Bước 4. Kiểm tra bằng cách nhân ngược lại: $7 \times (-12) = -84$ và $(-7) \times 12 = -84$.
:::

Khi tích và thương đi cùng nhau, ý tưởng đó vẫn dùng được. Trong $((-6) \times 4) \div (-3)$, trước hết $(-6) \times 4 = -24$, rồi $(-24) \div (-3) = 8$. Hai trong các số là số âm, nên kết quả dương.

::: pitfall pit:idv-smaller (Phép chia không phải lúc nào cũng làm một số nhỏ đi)
Với các số dương, chia cho 3 làm một số nhỏ đi: $12 \div 3 = 4$. Với một số âm thì không. $(-12) \div 3 = -4$, và $-4$ lớn hơn $-12$, vì nó nằm bên phải $-12$ trên trục số. Chia cho 3 đưa một số lại gần 0 hơn.
:::

::: check chk:idv-sign-of-a-quotient
1. Tính $(-42) \div (-7)$, $(-42) \div 7$ và $42 \div (-7)$.
2. Tính $(-2.4) \div 0.6$ và $(-2.4) \div (-0.6)$.
3. Dùng chứng minh của @thm:idv-sign-rules để giải thích vì sao $20 \div (-4) = -5$.
4. Tính $((-8) \times (-3)) \div (-6)$.
:::
