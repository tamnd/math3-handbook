---
title: Chia hết cho 2, 5 và 10
source: content/S4-big-numbers/08-factors-and-multiples/04-fmul-divisible.md
source_hash: "447f15a0"
translator: agent
reviewed_by: ""
---

Với một số lớn, như 3475, phép chia mất thời gian. Với 2, 5 và 10 có một cách nhanh hơn: hãy nhìn chữ số cuối cùng.

## Ba cách nói một điều

Số 24 **chia hết** cho 6, vì $24 \div 6 = 4$ không có dư. Vậy ba câu sau nói cùng một điều:

- 24 chia hết cho 6;
- 6 là một thừa số của 24;
- 24 là một bội của 6.

Nhưng 24 không chia hết cho 5, vì $24 \div 5 = 4$ dư 4.

## Nhìn chữ số cuối cùng

@fig:s4-fmul-hundred cho thấy hai bảng 100 số. Trong bảng thứ nhất, các bội của 2 được tô màu. Trong bảng thứ hai, các bội của 5 được tô màu.

::: figure fig:s4-fmul-hundred {fig=s4-fmul-hundred width=1}
(a) Các bội của 2 tạo thành các cột có tận cùng là 0, 2, 4, 6 và 8. (b) Các bội của 5 tạo thành các cột có tận cùng là 0 và 5.
:::

Các số được tô màu tạo thành những cột trọn vẹn, và mọi số trong một cột có cùng chữ số cuối cùng. Vì vậy chữ số cuối cùng cho bạn biết một số có phải là bội của 2 hay của 5 không. Cột cuối cùng được tô màu ở cả hai bảng: các bội của 10 có tận cùng là 0.

::: proposition prop:fmul-last-digit (Dấu hiệu chữ số cuối cùng)
Một số tự nhiên chia hết cho 2 khi chữ số cuối cùng của nó là 0, 2, 4, 6 hoặc 8. Nó chia hết cho 5 khi chữ số cuối cùng của nó là 0 hoặc 5. Nó chia hết cho 10 khi chữ số cuối cùng của nó là 0.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn @fig:s4-fmul-tens. Một chục là 5 cặp, nên mỗi chục chia thành các cặp mà không thừa gì. Một chục cũng là 2 nhóm năm. Một số như 47 là 4 chục và 7 đơn vị. 4 chục chia thành các cặp, và thành các nhóm năm, mà không thừa gì. Điều này cũng đúng với các trăm và các nghìn, vì chúng cũng gồm các chục. Vậy chỉ có các đơn vị là có thể thừa ra. Với 47, 7 đơn vị tạo thành 3 cặp và thừa 1. Vậy 47 không chia hết cho 2.
:::

::: figure fig:s4-fmul-tens {fig=s4-fmul-tens width=0.75}
(a) Một chục là 5 cặp. (b) Một chục là 2 nhóm năm. (c) 47 là 4 chục và 7 đơn vị: các chục tạo thành các cặp, và 7 đơn vị tạo thành 3 cặp và thừa 1.
:::

::: example ex:fmul-big-numbers (Các số lớn)
3475 có chia hết cho 2, cho 5 hay cho 10 không? Còn 1230 thì sao?

*Đáp án.* Chữ số cuối cùng của 3475 là 5. Vậy 3475 chia hết cho 5. Nó không chia hết cho 2, và nó không chia hết cho 10. Chữ số cuối cùng của 1230 là 0. Vậy 1230 chia hết cho 2, cho 5 và cho 10.
:::

## Dấu hiệu chia hết cho 3 và cho 9

Với 3 và 9, chữ số cuối cùng không cho bạn biết. Thay vào đó, hãy cộng các chữ số. Nếu tổng các chữ số chia hết cho 3, thì số đó chia hết cho 3. Nếu tổng chia hết cho 9, thì số đó chia hết cho 9. Với 147, tổng là $1 + 4 + 7 = 12$, và 12 chia hết cho 3. Vậy 147 chia hết cho 3: $147 = 3 \times 49$. Lý do là $10 = 9 + 1$ và $100 = 99 + 1$. Mỗi chục và mỗi trăm là một bội của 9 thêm 1.

::: example ex:fmul-digit-sum (Cộng các chữ số)
225 có chia hết cho 3 không? Nó có chia hết cho 9 không? 418 có chia hết cho 3 không?

*Đáp án.* Với 225, tổng các chữ số là $2 + 2 + 5 = 9$. Tổng 9 chia hết cho 3 và cho 9. Vậy 225 chia hết cho 3 và cho 9: $225 = 9 \times 25$. Với 418, tổng là $4 + 1 + 8 = 13$, và 13 không chia hết cho 3. Vậy 418 không chia hết cho 3: $418 \div 3 = 139$ dư 1.
:::

::: pitfall pit:fmul-three (Chữ số cuối cùng không dùng được cho 3)
Kim nói rằng 13 chia hết cho 3, vì nó có tận cùng là 3. Nhưng $13 \div 3 = 4$ dư 1. Và 12 có tận cùng là 2, nhưng nó chia hết cho 3. Dấu hiệu chữ số cuối cùng dùng được cho 2, 5 và 10, vì 10 là một bội của 2 và của 5. Nó không dùng được cho 3.
:::

::: check chk:fmul-divisible
1. Trong các số 135, 240 và 418, số nào chia hết cho 2? Cho 5? Cho 10?
2. Viết một số có bốn chữ số chia hết cho 5 nhưng không chia hết cho 10.
3. 252 có chia hết cho 9 không? Hãy dùng tổng các chữ số.
:::
