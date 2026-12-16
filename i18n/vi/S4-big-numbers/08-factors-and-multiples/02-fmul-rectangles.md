---
title: Thừa số và hình chữ nhật
source: content/S4-big-numbers/08-factors-and-multiples/02-fmul-rectangles.md
source_hash: "0cfc894a"
translator: agent
reviewed_by: ""
---

Ở S3, Chương 4, bạn đã gặp các [[factor|thừa số]] của một số: trong $3 \times 4 = 12$, các số 3 và 4 là thừa số của 12. Bây giờ bạn tìm tất cả các thừa số của một số bằng các hình chữ nhật.

## Các hình chữ nhật của 24

24 cái ghế của Kim có thể xếp thành các hàng bằng nhau theo nhiều cách. Hãy coi mỗi cái ghế là một ô vuông. Khi đó mỗi cách xếp ghế thành các hàng bằng nhau là một hình chữ nhật gồm 24 ô vuông. @fig:s4-fmul-rectangles cho thấy tất cả các hình chữ nhật đó.

::: figure fig:s4-fmul-rectangles {fig=s4-fmul-rectangles width=0.95}
Tất cả các hình chữ nhật gồm 24 ô vuông: 1 hàng 24 ô, 2 hàng 12 ô, 3 hàng 8 ô và 4 hàng 6 ô.
:::

Mỗi hình chữ nhật cho một phép nhân: $1 \times 24$, $2 \times 12$, $3 \times 8$ và $4 \times 6$. Số hàng và số ô vuông trong một hàng là các thừa số của 24. Vậy các thừa số của 24 là 1, 2, 3, 4, 6, 8, 12 và 24.

24 chia cho một thừa số của nó thì không có dư. Một tên khác của thừa số là ước. 5 hàng của Ben không xếp được, vì $24 \div 5 = 4$ dư 4. Vậy 5 không phải là một thừa số của 24.

## Cặp thừa số

Hai số nhân với nhau được 24 là một **cặp thừa số** của 24. Các cặp thừa số của 24 là 1 và 24, 2 và 12, 3 và 8, và 4 và 6. Mỗi cặp thừa số là một hình chữ nhật. Nếu bạn xoay hình chữ nhật 4 hàng 6 ô, bạn được 6 hàng 4 ô. Đó vẫn là hình chữ nhật đó, nên 6 và 4 là cùng một cặp thừa số với 4 và 6.

## Một sự thật, hai từ

Sự thật $4 \times 6 = 24$ nói hai điều:

- 4 và 6 là thừa số của 24;
- 24 là một bội của 4 và là một bội của 6.

Vậy nếu 6 là một thừa số của 24, thì 24 là một bội của 6. Thừa số là số nhỏ hơn, và bội là số lớn hơn, hoặc là chính số đó.

::: example ex:fmul-twenty (Các hình chữ nhật của 20)
Tìm tất cả các hình chữ nhật gồm 20 ô vuông, và tất cả các thừa số của 20.

*Đáp án.* Thử 1 hàng, 2 hàng, 3 hàng, và cứ thế tiếp tục. 1 hàng 20 ô thì được. 2 hàng 10 ô thì được. 3 hàng thì không được, vì $20 \div 3 = 6$ dư 2. 4 hàng 5 ô thì được. Số tiếp theo, 5, đã có trong cặp 4 và 5. Vậy các hình chữ nhật là $1 \times 20$, $2 \times 10$ và $4 \times 5$. Các thừa số của 20 là 1, 2, 4, 5, 10 và 20.
:::

::: pitfall pit:fmul-long-row (Đừng quên hàng dài)
Lan liệt kê các thừa số của 24 là 2, 3, 4, 6, 8 và 12. Bạn ấy quên hàng dài, $1 \times 24$. Các số 1 và 24 luôn là thừa số của 24. Mỗi số tự nhiên lớn hơn 1 có ít nhất hai thừa số: 1 và chính số đó.
:::

::: check chk:fmul-rectangles
1. Viết tất cả các cặp thừa số của 15.
2. 7 có phải là một thừa số của 24 không? Hãy nói vì sao.
3. Một hình chữ nhật gồm 30 ô vuông có 5 hàng. Mỗi hàng có bao nhiêu ô vuông? Hãy viết một cặp thừa số của 30.
:::
