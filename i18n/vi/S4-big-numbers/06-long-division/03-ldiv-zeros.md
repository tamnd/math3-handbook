---
title: Mỗi hàng một chữ số
source: content/S4-big-numbers/06-long-division/03-ldiv-zeros.md
source_hash: "8be3c564"
translator: agent
reviewed_by: ""
---

Đôi khi một hàng quá nhỏ để chia. Khi đó mỗi khay không nhận được gì ở hàng đó, và thương cần một chữ số 0 để nói điều này. Chữ số 0 này rất dễ bị quên.

## Chữ số 0 ở thương

Tính $816 \div 8$. Hãy nhìn @fig:s4-ldiv-zeros (a).

1. 8 trăm chia đều cho 8 thì mỗi phần được 1 trăm. Viết 1 ở trên chữ số 8. Nhân: 8. Trừ: 0.
2. Hạ 1: ta có 1 chục. Một chục thì quá ít cho 8 khay, nên mỗi khay nhận được 0 chục. Viết 0 ở trên chữ số 1.
3. Hạ 6: ta có 16 đơn vị. $16 \div 8 = 2$. Viết 2 ở trên chữ số 6. Nhân: 16. Trừ: 0.

Thương là 102. Mỗi khay nhận được 1 trăm, không chục nào và 2 đơn vị.

::: figure fig:s4-ldiv-zeros {fig=s4-ldiv-zeros width=0.85}
Hai phép chia nhiều chữ số có chữ số 0 ở thương. (a) $816 \div 8 = 102$. (b) $1236 \div 4 = 309$. Chữ số 0 giữ chỗ cho một hàng có phần chia quá nhỏ.
:::

Trong @fig:s4-ldiv-zeros, bước có chữ số 0 rất ngắn: 1 chục thì quá ít để chia, nên ta viết 0 ở trên và hạ ngay chữ số tiếp theo. Trong hình, 16 đứng dưới 816 thành một dòng.

::: example ex:ldiv-1236 (Chữ số 0 ở giữa bốn chữ số)
Tính $1236 \div 4$, như trong @fig:s4-ldiv-zeros (b). 1 nghìn thì quá ít cho 4, nên bắt đầu với 12 trăm. $12 \div 4 = 3$: viết 3 ở trên chữ số 2, và không còn lại gì. Hạ 3: 3 chục thì quá ít cho 4, nên viết 0 ở trên chữ số 3. Hạ 6: 36 đơn vị, và $36 \div 4 = 9$. Vậy $1236 \div 4 = 309$.
:::

::: proposition prop:ldiv-zero (Mỗi hàng một chữ số)
Sau chữ số đầu tiên của thương, hãy viết một chữ số ở trên mỗi chữ số của số bị chia. Khi số bạn có nhỏ hơn số chia, chữ số đó là 0.
:::

::: proof (Vì sao lại như vậy)
Mỗi chữ số của thương là phần chia của một hàng. Khi một hàng có quá ít khối cho tất cả các khay, mỗi khay không nhận được gì ở hàng đó, nên chữ số của nó là 0. Chữ số 0 giữ các chữ số khác ở đúng hàng của chúng, như trong @fig:s4-ldiv-ben-zero (b): chữ số 1 phải chỉ 1 trăm, chứ không phải 1 chục.
:::

## Ben quên chữ số 0

::: pitfall pit:ldiv-lost-zero (Đừng bỏ qua một hàng)
Ben tính $816 \div 8 = 12$. Hãy nhìn @fig:s4-ldiv-ben-zero (a). Bạn ấy viết 1 ở trên chữ số 8. Rồi 1 chục thì quá ít, nên bạn ấy bỏ qua nó và viết 2 bên cạnh chữ số 1. Nhưng mỗi khay nhận được 1 trăm, 0 chục và 2 đơn vị, tức là 102. Một phép thử nhanh cho thấy lỗi sai: $12 \times 8 = 96$, và 96 còn rất xa 816.
:::

::: figure fig:s4-ldiv-ben-zero {fig=s4-ldiv-ben-zero width=1}
(a) Bài làm của Ben cho $816 \div 8$: thương 12 của bạn ấy không có chữ số hàng chục. (b) Các khối: mỗi khay trong 8 khay có 1 trăm, không chục nào và 2 đơn vị, tức là 102.
:::

Một thói quen tốt giúp tránh lỗi này. Trước khi bắt đầu, hãy tìm hàng của chữ số đầu tiên của thương. Trong $816 \div 8$, chữ số đầu tiên đứng trên hàng trăm, nên thương có ba chữ số: hàng trăm, hàng chục và hàng đơn vị. Trong $1236 \div 4$, chữ số đầu tiên cũng đứng trên hàng trăm, nên 309 có ba chữ số.

::: example ex:ldiv-920 (Chữ số 0 ở cuối)
Tính $920 \div 4$. $9 \div 4 = 2$, và còn lại 1. Hạ 2: $12 \div 4 = 3$, và không còn lại gì. Hạ 0: ta có 0 đơn vị, và $0 \div 4 = 0$. Viết 0 ở trên chữ số 0. Vậy $920 \div 4 = 230$, chứ không phải 23. Chữ số 0 cuối cùng cũng giữ một hàng.
:::

::: check chk:ldiv-zeros
1. Tính $618 \div 6$.
2. Tính $2436 \div 4$. Thương có bao nhiêu chữ số?
3. Ben tính $840 \div 7 = 12$. Hãy tìm lỗi sai của bạn ấy, và tìm thương đúng.
:::
