---
title: Lời giải
source: content/S4-big-numbers/09-prime-numbers/solutions.md
source_hash: "7402f5bc"
translator: agent
reviewed_by: ""
---

::: answer chk:prime-rectangles
1. $1 \times 10$ và $2 \times 5$. Các thừa số của 10 là 1, 2, 5 và 10.
2. 5 và 11 là số nguyên tố. $4 = 2 \times 2$ và $9 = 3 \times 3$ là hợp số.
3. Một số nguyên tố có đúng hai thừa số. Số 1 chỉ có một thừa số, là chính số 1.
:::

::: answer chk:prime-test
1. $23 \div 2$, $23 \div 3$ và $23 \div 4$ đều có dư, và $5 \times 5 = 25$ lớn hơn 23. Vậy 23 là số nguyên tố.
2. $51 \div 3 = 17$ không có dư, nên $51 = 3 \times 17$ là hợp số.
3. 74 là số chẵn và lớn hơn 2, nên $74 = 2 \times 37$ là hợp số.
:::

::: answer chk:prime-sieve
1. 31, 37, 41, 43 và 47.
2. Không. $77 = 7 \times 11$. Bước gạch bỏ các bội của 7 gạch bỏ nó.
3. Không. Vậy cái sàng không gạch bỏ nó, và 97 là số nguyên tố.
:::

::: answer chk:prime-break
1. $18 = 2 \times 9 = 2 \times 3 \times 3$.
2. $100 = 10 \times 10 = 2 \times 2 \times 5 \times 5$.
3. Chưa, vì 6 và 8 không phải là số nguyên tố. $6 = 2 \times 3$ và $8 = 2 \times 2 \times 2$, nên $48 = 2 \times 2 \times 2 \times 2 \times 3$.
:::

::: answer chk:prime-game
1. 14 và 41. Chỉ có 41 là số nguyên tố, vì $14 = 2 \times 7$.
2. Ví dụ 2 và 2 (chỉ có 22), và 2 và 5 (25 và 52). Còn có 4 và 4, 5 và 5, 6 và 6, và 1 và 5 (15 và $51 = 3 \times 17$).
:::

::: solution exr:prime-rect-list
8: $1 \times 8$ và $2 \times 4$; các thừa số là 1, 2, 4 và 8. 14: $1 \times 14$ và $2 \times 7$; các thừa số là 1, 2, 7 và 14. 16: $1 \times 16$, $2 \times 8$ và $4 \times 4$; các thừa số là 1, 2, 4, 8 và 16.
:::

::: solution exr:prime-factors-list
2: 1 và 2. 17: 1 và 17. 29: 1 và 29. 21: 1, 3, 7 và 21. Vậy 2, 17 và 29 là số nguyên tố, còn 21 thì không, vì $21 = 3 \times 7$.
:::

::: solution exr:prime-or-not
11, 19 và 31 là số nguyên tố. 6, 25 và 27 là hợp số: $6 = 2 \times 3$, $25 = 5 \times 5$, $27 = 3 \times 9$.
:::

::: solution exr:prime-sieve-read
Từ 1 đến 10: bốn số nguyên tố, là 2, 3, 5 và 7. Từ 41 đến 50: ba số, là 41, 43 và 47. Từ 91 đến 100: một số, là 97.
:::

::: solution exr:prime-fill
(a) $18 = 2 \times 9$ và $9 = 3 \times 3$, nên $18 = 2 \times 3 \times 3$. (b) $45 = 5 \times 9$ và $9 = 3 \times 3$, nên $45 = 3 \times 3 \times 5$. (c) Mỗi số 10 là $2 \times 5$, nên $100 = 2 \times 2 \times 5 \times 5$.
:::

::: solution exr:prime-test-numbers
37: chia cho 2, 3, 4, 5 và 6 đều có dư, và $7 \times 7 = 49$ lớn hơn 37, nên 37 là số nguyên tố. 39: $39 = 3 \times 13$, là hợp số. 49: $49 = 7 \times 7$, là hợp số. 53: chia cho 2, 3, 4, 5, 6 và 7 đều có dư, và $8 \times 8 = 64$ lớn hơn 53, nên 53 là số nguyên tố.
:::

::: solution exr:prime-break-list
$12 = 2 \times 2 \times 3$. $30 = 2 \times 3 \times 5$. $45 = 3 \times 3 \times 5$. $64 = 2 \times 2 \times 2 \times 2 \times 2 \times 2$.
:::

::: solution exr:prime-riddle
Các số nguyên tố nằm giữa 20 và 30 là 23 và 29. Hai chữ số của 23 cộng lại bằng 5, và hai chữ số của 29 cộng lại bằng 11. Vậy số đó là 29.
:::

::: solution exr:prime-odd-composite
9, 15, 21, 25, 27, 33, 35, 39, 45 và 49. Có mười số như vậy.
:::

::: solution exr:prime-chairs
Không. 23 là số nguyên tố, nên hình chữ nhật duy nhất của nó là 1 hàng 23 cái ghế. Với 24 cái ghế, cô có thể xếp 2 hàng, mỗi hàng 12 cái, 3 hàng, mỗi hàng 8 cái, hoặc 4 hàng, mỗi hàng 6 cái. Cô cũng có thể xoay các hình chữ nhật này: 6 hàng, mỗi hàng 4 cái, 8 hàng, mỗi hàng 3 cái, hoặc 12 hàng, mỗi hàng 2 cái.
:::

::: solution exr:prime-ends-in-1
Ví dụ $21 = 3 \times 7$, $51 = 3 \times 17$, $81 = 9 \times 9$ và $91 = 7 \times 13$.
:::

::: solution exr:prime-gap-2
3 và 5, 5 và 7, 11 và 13, 17 và 19, 29 và 31, 41 và 43.
:::

::: solution exr:prime-two-choices
Chỉ có lần gieo được 1 và 3: cả 13 và 31 đều là số nguyên tố. Với mọi lần gieo khác, nhiều nhất chỉ một trong hai số là số nguyên tố. Ví dụ, với 1 và 4 bạn có thể tạo số 14 và 41, và chỉ có 41 là số nguyên tố.
:::

::: hint exr:prime-211
211 lớn hơn số ở câu (a) 1 đơn vị. Khi chia 211 cho 2 thì dư bao nhiêu? Chia cho 3 thì sao?
:::

::: solution exr:prime-211
(a) $2 \times 3 \times 5 \times 7 = 210$. (b) 210 là một bội của 2, của 3, của 5 và của 7. Bội tiếp theo của 2 sau 210 là 212, và các bội tiếp theo của 3, 5 và 7 là 213, 215 và 217. Vậy 211, lớn hơn 210 một đơn vị, không phải là bội của số nào trong các số đó: mỗi phép chia đều dư 1. (c) Tiếp theo thử 11 và 13: $211 = 11 \times 19 + 2$ và $211 = 13 \times 16 + 3$. Các số khác đến 14, chẳng hạn 4, 6, 9 và 10, là bội của 2, 3 hoặc 5, còn 211 thì không. Rồi $15 \times 15 = 225$ lớn hơn 211, nên ta có thể dừng lại. Vậy 211 là số nguyên tố.
:::

::: hint exr:prime-sums
Với 11, một trong hai số nguyên tố phải là số chẵn. Số nguyên tố nào là số chẵn?
:::

::: solution exr:prime-sums
$4 = 2 + 2$, $6 = 3 + 3$, $8 = 3 + 5$, $10 = 5 + 5$, $12 = 5 + 7$, $14 = 7 + 7$, $16 = 5 + 11$, $18 = 7 + 11$, $20 = 7 + 13$. Có những số viết được theo nhiều cách, chẳng hạn $10 = 3 + 7$. Với 11: hai số lẻ cộng lại được một số chẵn, nên một trong hai số nguyên tố phải là số chẵn. Số nguyên tố chẵn duy nhất là 2, và $11 = 2 + 9$. Nhưng 9 không phải là số nguyên tố. Vậy 11 không phải là tổng của hai số nguyên tố.
:::

::: hint exr:prime-most-rectangles
Hãy đếm các cặp thừa số. Những số có nhiều thừa số nhỏ, chẳng hạn 2, 3 và 4, là những số nên thử.
:::

::: solution exr:prime-most-rectangles
36 và 48, mỗi số xếp được 5 hình chữ nhật. Với 36: $1 \times 36$, $2 \times 18$, $3 \times 12$, $4 \times 9$ và $6 \times 6$. Với 48: $1 \times 48$, $2 \times 24$, $3 \times 16$, $4 \times 12$ và $6 \times 8$. Những số như 24, 30, 40 và 42 chỉ xếp được 4 hình chữ nhật.
:::
