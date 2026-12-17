---
title: Tách các số thành các số nguyên tố
source: content/S4-big-numbers/09-prime-numbers/04-prime-break.md
source_hash: "d71b9ce2"
translator: agent
reviewed_by: ""
---

Một hợp số tách ra được thành tích của hai số nhỏ hơn. Đôi khi các số này lại tách ra được nữa. Cuối cùng, chỉ còn lại các số nguyên tố. Các số nguyên tố giống như những viên gạch xây một bức tường: mọi số tự nhiên lớn hơn 1 đều được xây từ chúng bằng phép nhân.

## Các số nhỏ

@fig:prime-break-arrays vẽ ba bộ gạch.

::: figure fig:prime-break-arrays {fig=s4-prime-break-arrays width=1}
Chín viên gạch xếp được 3 hàng, mỗi hàng 3 viên, nên $9 = 3 \times 3$. Hai mươi mốt viên gạch xếp được 3 hàng, mỗi hàng 7 viên, nên $21 = 3 \times 7$. Mười bảy viên gạch chỉ xếp được một hàng, nên 17 là số nguyên tố.
:::

Chín viên gạch xếp được một hình vuông 3 hàng, mỗi hàng 3 viên. Vậy $9 = 3 \times 3$, và 3 là số nguyên tố. Hai mươi mốt viên gạch xếp được 3 hàng, mỗi hàng 7 viên. Vậy $21 = 3 \times 7$, và cả 3 lẫn 7 đều là số nguyên tố. Nhưng 17 viên gạch chỉ xếp được một hàng. Số 17 là số nguyên tố, nên nó không tách ra được. Nó đã là một viên gạch xây rồi.

## Từng bước một

Bây giờ lấy một số lớn hơn, 60. Nó tách ra được theo nhiều cách. Hãy bắt đầu với $60 = 6 \times 10$. Cả 6 và 10 đều không phải là số nguyên tố, nên ta tách tiếp chúng: $6 = 2 \times 3$ và $10 = 2 \times 5$. Bây giờ mọi số đều là số nguyên tố:

$$
60 = 6 \times 10 = 2 \times 3 \times 2 \times 5.
$$

@fig:prime-break-60 vẽ các bước này, và một cách bắt đầu thứ hai.

::: figure fig:prime-break-60 {fig=s4-prime-break-60 width=1}
Hai cách tách 60 thành các số nguyên tố. (a) $60 = 6 \times 10$, rồi $6 = 2 \times 3$ và $10 = 2 \times 5$. (b) $60 = 4 \times 15$, rồi $4 = 2 \times 2$ và $15 = 3 \times 5$. Cả hai cách đều kết thúc với 2, 2, 3 và 5.
:::

Theo cách thứ hai, $60 = 4 \times 15$, rồi $4 = 2 \times 2$ và $15 = 3 \times 5$. Ta thường viết các số nguyên tố từ nhỏ nhất đến lớn nhất:

$$
60 = 2 \times 2 \times 3 \times 5.
$$

Cả hai cách đều kết thúc với cùng các số nguyên tố: hai số 2, một số 3 và một số 5. Hãy thử cách thứ ba, $60 = 2 \times 30$, và bạn lại tìm được đúng các số nguyên tố đó. S10 giải thích vì sao điều này luôn xảy ra.

::: example ex:prime-break-36 (Tách số 36)
Tách 36 thành các số nguyên tố.

*Đáp án.* $36 = 6 \times 6$. Mỗi số 6 là $2 \times 3$. Vậy $36 = 2 \times 3 \times 2 \times 3$, hay $2 \times 2 \times 3 \times 3$ khi viết các số nguyên tố theo thứ tự. Thử lại: $2 \times 2 = 4$, $3 \times 3 = 9$, và $4 \times 9 = 36$.
:::

::: proposition prop:prime-break (Mọi số đều tách được thành các số nguyên tố)
Mọi số tự nhiên lớn hơn 1 hoặc là một số nguyên tố, hoặc là một tích của các số nguyên tố.
:::

::: proof (Vì sao điều này đúng)
Lấy một số tự nhiên lớn hơn 1. Nếu nó là số nguyên tố thì ta xong. Nếu nó là hợp số thì nó tách ra được thành hai số nhỏ hơn, như $60 = 6 \times 10$ trong @fig:prime-break-60. Mỗi số này đều lớn hơn 1. Bây giờ làm như vậy với từng số nhỏ hơn: giữ nó lại nếu nó là số nguyên tố, và tách nó ra nếu nó là hợp số. Sau mỗi bước, các số nhỏ đi, và không số nào có thể nhỏ hơn 2. Vậy việc tách phải dừng lại. Khi việc tách dừng lại, không số nào tách ra được nữa, nên mọi số còn lại đều là số nguyên tố.
:::

::: example ex:prime-break-84 (Bắt đầu với một số nguyên tố nhỏ)
Tách 84 thành các số nguyên tố.

*Đáp án.* Hãy chia cho số nguyên tố nhỏ nhất mà chia được. 84 là số chẵn: $84 = 2 \times 42$. 42 là số chẵn: $42 = 2 \times 21$. 21 là số lẻ, nhưng $21 = 3 \times 7$. Bây giờ 7 là số nguyên tố. Vậy $84 = 2 \times 2 \times 3 \times 7$. Thử lại: $4 \times 3 = 12$ và $12 \times 7 = 84$.
:::

::: pitfall pit:prime-not-finished (Tách cho đến khi mọi số đều là số nguyên tố)
Ben viết $60 = 2 \times 30$ rồi dừng lại. Nhưng 30 không phải là số nguyên tố: $30 = 2 \times 15$, và $15 = 3 \times 5$. Ben phải tách tiếp cho đến khi mọi số đều là số nguyên tố. Ngoài ra, đừng viết 1 vào tích: 1 không phải là số nguyên tố, và $\times 1$ không làm thay đổi gì.
:::

::: check chk:prime-break
1. Tách 18 thành các số nguyên tố.
2. Tách 100 thành các số nguyên tố.
3. Lan viết $48 = 6 \times 8$ và nói rằng bạn ấy đã làm xong. Bạn ấy đã xong chưa? Hãy làm nốt bài của bạn ấy.
:::
