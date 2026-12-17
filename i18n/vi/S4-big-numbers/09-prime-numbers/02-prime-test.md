---
title: Có phải là số nguyên tố không?
source: content/S4-big-numbers/09-prime-numbers/02-prime-test.md
source_hash: "f0249a0c"
translator: agent
reviewed_by: ""
---

Để kiểm tra một số, bạn không cần đến gạch. Một bộ gạch xếp được 2 hàng đúng khi số gạch chia hết cho 2, không có dư. Với 3 hàng, 4 hàng, và cứ thế, điều đó cũng đúng. Vậy để kiểm tra một số có phải là số nguyên tố không, hãy thử chia nó cho 2, cho 3, cho 4, và cứ thế. Nếu có một phép chia không có dư thì số đó là hợp số. Nếu phép chia nào cũng có dư thì số đó là số nguyên tố.

## Kiểm tra số 29

29 có phải là số nguyên tố không? @fig:prime-try-29 vẽ ba lần thử với 29 viên sỏi.

::: figure fig:prime-try-29 {fig=s4-prime-try-29 width=1}
Hai mươi chín viên sỏi xếp thành 2 hàng, 3 hàng và 5 hàng. Các vòng tròn là những viên sỏi còn thừa: 1, 2 và 4.
:::

::: example ex:prime-29 (29 có phải là số nguyên tố không?)
Kiểm tra số 29 bằng phép chia.

*Đáp án.* $29 \div 2 = 14$ dư 1. $29 \div 3 = 9$ dư 2. $29 \div 4 = 7$ dư 1. $29 \div 5 = 5$ dư 4. Bây giờ ta có thể dừng lại. Một cặp thừa số của 29 có một thừa số từ 6 trở lên thì thừa số kia phải nhỏ hơn 5, vì $6 \times 5 = 30$ đã lớn hơn 29. Ta đã thử hết các thừa số nhỏ đó, và không thừa số nào được. Vậy các thừa số của 29 chỉ là 1 và 29, và 29 là số nguyên tố.
:::

Khi nào bạn có thể dừng lại? Trong một cặp thừa số, có một thừa số nhỏ và một thừa số lớn, hoặc hai thừa số bằng nhau. Bạn chỉ cần thử thừa số nhỏ. Hãy dừng lại khi số bạn thử nhân với chính nó lớn hơn số của bạn. Với 29, $5 \times 5 = 25$ nhỏ hơn 29, nhưng $6 \times 6 = 36$ lớn hơn, nên bạn dừng lại sau 5.

::: example ex:prime-17-21 (17 và 21)
17 có phải là số nguyên tố không? 21 có phải là số nguyên tố không?

*Đáp án.* Với 17: $17 \div 2 = 8$ dư 1, $17 \div 3 = 5$ dư 2, và $17 \div 4 = 4$ dư 1. Tiếp theo, $5 \times 5 = 25$ lớn hơn 17, nên dừng lại. Số 17 là số nguyên tố. Với 21: $21 \div 2 = 10$ dư 1, nhưng $21 \div 3 = 7$ không có dư. Vậy $21 = 3 \times 7$, và 21 có các thừa số 1, 3, 7 và 21. Nó là hợp số.
:::

## Số chẵn

Một số chẵn là một số xếp được 2 hàng bằng nhau. @fig:prime-even vẽ các số chẵn từ 4 đến 12 xếp thành 2 hàng.

::: figure fig:prime-even {fig=s4-prime-even width=1}
Các số chẵn 4, 6, 8, 10 và 12, mỗi số xếp thành 2 hàng. Mỗi số là 2 nhân với một số lớn hơn 1.
:::

::: proposition prop:prime-even (Số nguyên tố chẵn duy nhất)
Số 2 là số nguyên tố. Mọi số chẵn lớn hơn 2 đều là hợp số. Vậy 2 là số nguyên tố chẵn duy nhất.
:::

::: proof (Vì sao điều này đúng)
Các thừa số của 2 là 1 và 2, nên 2 là số nguyên tố. Bây giờ lấy một số chẵn lớn hơn 2, chẳng hạn 10. Nó xếp được 2 hàng bằng nhau, như trong @fig:prime-even. Mỗi hàng có nhiều hơn 1 viên gạch, vì số đó lớn hơn 2. Vậy các viên gạch xếp được một hình chữ nhật 2 hàng, và số đó còn có thừa số 2. Các thừa số của nó ít nhất là 1, 2 và chính số đó, tức là nhiều hơn hai. Vậy nó là hợp số.
:::

Ý này cũng dùng được với 5. Một số lớn hơn 5 có chữ số tận cùng là 0 hoặc 5 là một bội của 5, nên nó là hợp số. Ví dụ, $35 = 5 \times 7$.

::: pitfall pit:prime-odd (Số lẻ không có nghĩa là số nguyên tố)
Ben nói rằng 9 là số nguyên tố, vì nó là số lẻ. Nhưng $9 = 3 \times 3$: 9 viên gạch xếp được một hình vuông 3 hàng, mỗi hàng 3 viên. Nhiều số lẻ là hợp số: 9, 15, 21, 25, 27 và còn nữa. Để biết một số lẻ có phải là số nguyên tố không, bạn phải kiểm tra nó.
:::

::: check chk:prime-test
1. 23 có phải là số nguyên tố không? Hãy trình bày cách kiểm tra của bạn.
2. 51 có phải là số nguyên tố không? Gợi ý: thử chia cho 3.
3. Không cần kiểm tra, hãy nói vì sao 74 không phải là số nguyên tố.
:::
