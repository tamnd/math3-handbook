---
title: Thứ tự thực hiện phép tính
source: content/S4-big-numbers/07-which-comes-first/03-ord-rules.md
source_hash: "dbe3cc93"
translator: agent
reviewed_by: ""
---

Bây giờ bạn đã biết hai quy tắc: trong ngoặc trước, và nhân chia trước khi cộng trừ. Còn lại một câu hỏi. Bạn làm gì khi hai dấu cùng một loại?

## Ba bậc

Đây là toàn bộ quy ước. Ta gọi nó là **thứ tự thực hiện phép tính**.

1. Tính phần trong ngoặc trước.
2. Rồi nhân và chia, từ trái sang phải.
3. Rồi cộng và trừ, từ trái sang phải.

@fig:s4-ord-levels cho thấy thứ tự này như một cầu thang có ba bậc. Hãy bắt đầu ở bậc trên cùng. Khi trên một bậc không còn gì để làm, hãy đi xuống bậc tiếp theo. Trên hai bậc dưới, các mũi tên nói “từ trái sang phải”.

::: figure fig:s4-ord-levels {fig=s4-ord-levels width=0.8}
Thứ tự thực hiện phép tính như một cầu thang. Bậc 1 là trong ngoặc. Bậc 2 là nhân và chia. Bậc 3 là cộng và trừ. Trên bậc 2 và bậc 3, hãy tính từ trái sang phải.
:::

Nhân và chia ở trên cùng một bậc, nên không phép nào được làm trước. Hãy làm chúng theo thứ tự mà bạn đọc, từ trái sang phải. Cộng và trừ cũng làm như vậy.

## Bớt đi, rồi lại bớt đi

Ben có 20 tấm thẻ. Bạn ấy cho Lan 5 tấm thẻ rồi cho Kim 3 tấm thẻ. Bây giờ bạn ấy có bao nhiêu tấm thẻ? Biểu thức là $20 - 5 - 3$. Hãy tính từ trái sang phải:
$$20 - 5 - 3 = 15 - 3 = 12.$$
Ben có 12 tấm thẻ. Hãy nhìn @fig:s4-ord-hops. Ben lùi lại 5 từ 20 và dừng ở 15. Rồi bạn ấy lùi lại 3 và dừng ở 12.

::: figure fig:s4-ord-hops {fig=s4-ord-hops width=0.85}
Hai bước nhảy lùi từ 20: một bước nhảy 5 đến 15, rồi một bước nhảy 3 đến 12. Một bước nhảy dài lùi 8 từ 20 cũng dừng ở 12.
:::

Bước nhảy dài trong @fig:s4-ord-hops cho thấy thêm một điều. Ben cho đi tất cả $5 + 3 = 8$ tấm thẻ, và $20 - 8 = 12$ cũng vậy. Điều này luôn đúng.

::: proposition prop:ord-take-two (Bớt đi hai số)
Bớt đi một số rồi bớt đi một số khác cũng giống như bớt đi tổng của chúng:
$$a - b - c = a - (b + c).$$
Ví dụ, $20 - 5 - 3 = 20 - (5 + 3) = 12$.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn tia số trong @fig:s4-ord-hops. Bớt đi $b$ là một bước nhảy lùi $b$. Rồi bớt đi $c$ là một bước nhảy lùi $c$ từ chỗ bạn vừa dừng. Hai bước nhảy gộp lại lùi tất cả $b + c$. Một bước nhảy lùi $b + c$ từ $a$ đi cùng một đường và dừng ở cùng một số.
:::

::: pitfall pit:ord-add-first (Đừng cộng trước)
Lan tính $20 - 5 - 3$ như sau: “$5 - 3 = 2$, và $20 - 2 = 18$.” Nhưng các bước của bạn ấy tìm $20 - (5 - 3)$. Đó là một biểu thức khác. Ben cho đi 5 tấm thẻ rồi cho đi thêm 3 tấm thẻ nữa. Bạn ấy không cho đi 5 tấm rồi nhận lại 3 tấm. Theo @prop:ord-take-two, giá trị là $20 - (5 + 3) = 12$. Cũng như vậy, $20 - 5 + 3 = 15 + 3 = 18$, chứ không phải $20 - 8 = 12$.
:::

## Chia, rồi nhân

Quy tắc này cũng đúng với $\times$ và $\div$. Ben có 24 quả trứng trong 4 hộp bằng nhau. Bạn ấy lấy 2 hộp. Bạn ấy lấy bao nhiêu quả trứng? Biểu thức là $24 \div 4 \times 2$. Hãy tính từ trái sang phải:
$$24 \div 4 \times 2 = 6 \times 2 = 12.$$
Mỗi hộp có $24 \div 4 = 6$ quả trứng, và 2 hộp có 12 quả trứng.

Nếu bạn nhân trước, bạn được $4 \times 2 = 8$ và $24 \div 8 = 3$. Đó là giá trị của $24 \div (4 \times 2)$, một biểu thức khác. Nó không khớp với câu chuyện: Ben lấy nhiều hơn 3 quả trứng.

::: example ex:ord-same-step (Các dấu trên cùng một bậc)
Tìm giá trị của mỗi biểu thức.

1. $30 - 10 + 5$
2. $36 \div 6 \times 3$
3. $8 \times 5 \div 4$

*Đáp án.* Trong mỗi biểu thức, hãy tính từ trái sang phải.

1. $30 - 10 + 5 = 20 + 5 = 25$.
2. $36 \div 6 \times 3 = 6 \times 3 = 18$.
3. $8 \times 5 \div 4 = 40 \div 4 = 10$.
:::

::: example ex:ord-all-steps (Cả ba bậc)
Tìm giá trị của $40 - 12 \div (5 - 2) \times 3$.

*Đáp án.* Bậc 1 là trong ngoặc. Bậc 2 là chia, rồi nhân, từ trái sang phải. Bậc 3 là phép trừ.
$$40 - 12 \div (5 - 2) \times 3 = 40 - 12 \div 3 \times 3 = 40 - 4 \times 3 = 40 - 12 = 28.$$
:::

::: check chk:ord-rules
1. Tìm giá trị của $50 - 20 - 10$ và của $50 - 20 + 10$.
2. Tìm giá trị của $18 \div 3 \times 2$.
3. Tìm giá trị của $5 \times (8 - 2) \div 3$.
:::
