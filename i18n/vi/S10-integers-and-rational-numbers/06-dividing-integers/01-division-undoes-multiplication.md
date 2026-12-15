---
title: "Phép chia làm ngược phép nhân"
source: content/S10-integers-and-rational-numbers/06-dividing-integers/01-division-undoes-multiplication.md
source_hash: "fc4ac31d"
translator: agent
reviewed_by: ""
---

Ana có 12 thẻ âm. Bạn ấy chia chúng thành 3 nhóm bằng nhau. Mỗi nhóm được 4 thẻ âm, nên mỗi nhóm có giá trị $-4$, như trong @fig:idv-share. Ba nhóm $-4$ làm thành $-12$. Vậy chia $-12$ thành 3 phần bằng nhau thì được $-4$.

::: figure fig:idv-share {fig=s10-idv-share width=0.7}
Mười hai thẻ âm chia thành 3 nhóm bằng nhau. Mỗi nhóm có giá trị $-4$, nên $(-12) \div 3 = -4$.
:::

Cách chia đều dùng được khi ta chia cho một số tự nhiên. Nhưng chia thành $-3$ nhóm thì làm thế nào? Ở đó chia đều không có nghĩa. Có một ý tưởng tốt hơn dùng được cho mọi số: phép chia làm ngược phép nhân. Trong những cuốn sách trước, $12 \div 3 = 4$ vì $4 \times 3 = 12$. Ta giữ nghĩa này cho mọi số.

::: definition def:idv-quotient (Thương) {lean="none: the school meaning of a / b as the missing factor; Mathlib defines division on Rat as multiplication by the inverse"}
Với hai số $a$ và $b$, trong đó $b$ khác 0, thương $a \div b$ là số $c$ sao cho $c \times b = a$.
:::

Vậy để tìm $a \div b$, hãy hỏi “số nào nhân với $b$ thì được $a$?”. Để tìm $(-12) \div 3$, hãy hỏi “số nào nhân với 3 thì được $-12$?”. Theo Chương 5, $(-4) \times 3 = -12$, nên $(-12) \div 3 = -4$.

Định nghĩa nói “số $c$”. Có thể có hai số khác nhau cùng thỏa mãn không? Mệnh đề sau cho thấy điều đó không thể xảy ra khi $b$ khác 0.

::: proposition prop:idv-one-quotient (Chỉ có một thương)
Cho $b$ là một số khác 0. Nếu $c \times b = a$ và $d \times b = a$, thì $c = d$.
:::

::: proof
Giả sử $c$ và $d$ khác nhau. Khi đó $c - d$ khác 0. Theo tính chất phân phối, $(c - d) \times b = c \times b - d \times b = a - a = 0$. Nhưng $c - d$ và $b$ đều khác 0. Theo Chương 5, độ lớn của tích của chúng là tích của hai số dương, $\lvert c - d \rvert \times \lvert b \rvert$, và số này khác 0. Điều này mâu thuẫn. Vậy $c = d$.
:::

Một phép nhân cho hai phép chia. Từ $(-4) \times 3 = -12$ ta được $(-12) \div 3 = -4$. Theo tính chất giao hoán, $3 \times (-4) = -12$ cũng đúng, nên $(-12) \div (-4) = 3$. @fig:idv-family cho thấy bộ ba phép tính này.

::: figure fig:idv-family {fig=s10-idv-family width=0.65}
Một bộ phép tính. Tích ở trên, $-12$, chia cho một số ở dưới thì được số còn lại ở dưới.
:::

::: example ex:idv-quotient (Thương suy ra từ tích)
1. $(-15) \div 5 = -3$, vì $(-3) \times 5 = -15$.
2. $15 \div (-5) = -3$, vì $(-3) \times (-5) = 15$.
3. $(-15) \div (-5) = 3$, vì $3 \times (-5) = -15$.
4. $0 \div (-5) = 0$, vì $0 \times (-5) = 0$.
5. $(-7) \div 2 = -3.5$, vì $(-3.5) \times 2 = -7$. Thương của hai số nguyên không phải lúc nào cũng là số nguyên.
:::

::: example ex:idv-quotient-non (Một ví dụ sai)
Ben viết $(-12) \div 3 = 4$, vì $12 \div 3 = 4$. Bạn ấy kiểm tra bằng cách nhân ngược lại: $4 \times 3 = 12$. Nhưng bạn ấy cần $-12$, không phải 12. Vậy 4 không phải là thương. Thương đúng là $-4$, và $(-4) \times 3 = -12$.
:::

## Cách làm: đặt câu hỏi về phép nhân

::: example ex:idv-method-check (Tìm thương bằng cách nhân ngược lại)
Tính $(-35) \div 7$.

Bước 1. Viết câu hỏi về phép nhân: “số nào nhân với 7 thì được $-35$?”.

Bước 2. Tìm độ lớn. Không kể dấu, $5 \times 7 = 35$. Vậy đáp số là 5 hoặc $-5$.

Bước 3. Tìm dấu. $5 \times 7 = 35$, nhưng $(-5) \times 7 = -35$. Vậy đáp số là $-5$.

Bước 4. Viết thương và kiểm tra: $(-35) \div 7 = -5$, và $(-5) \times 7 = -35$.
:::

::: pitfall pit:idv-order (Thứ tự của các số là quan trọng)
Với phép nhân, thứ tự không làm thay đổi tích. Với phép chia, thứ tự là quan trọng. $(-12) \div 3 = -4$, nhưng $3 \div (-12) = -0.25$, vì $(-0.25) \times (-12) = 3$. Luôn hỏi “số nào nhân với số thứ hai thì được số thứ nhất?”.
:::

::: check chk:idv-division-undoes-multiplication
1. Tính $(-24) \div 6$ và kiểm tra bằng cách nhân ngược lại.
2. Từ phép tính $(-9) \times 5 = -45$, hãy viết hai phép chia.
3. Mia nói rằng $(-20) \div 4 = 5$. Dùng phép nhân để chỉ ra rằng bạn ấy sai.
4. Tính $(-9) \div 2$ và $2 \div (-8)$.
:::
