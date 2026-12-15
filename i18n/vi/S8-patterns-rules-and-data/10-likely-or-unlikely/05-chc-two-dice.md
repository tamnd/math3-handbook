---
title: Các tổng của hai con xúc xắc
source: content/S8-patterns-rules-and-data/10-likely-or-unlikely/05-chc-two-dice.md
source_hash: "101c05ef"
translator: agent
reviewed_by: ""
---

Gieo hai con xúc xắc và cộng các số lại. Tổng có thể là bất kỳ số nào từ 2 đến 12. Tất cả các tổng có khả năng như nhau không? Ben nghĩ là có: “Có 11 tổng, nên mỗi tổng có khả năng 1 trên 11.”

Để tìm ra câu trả lời, hãy đếm số cách hai con xúc xắc có thể rơi. Con xúc xắc thứ nhất có 6 cách, và với mỗi cách đó, con xúc xắc thứ hai có 6 cách. Vậy có $6 \times 6 = 36$ cách, và chúng có khả năng như nhau. @fig:chc-table cho thấy cả 36 cách cùng với tổng của chúng.

::: figure fig:chc-table {fig=s8-chc-table width=0.55}
36 cách hai con xúc xắc có thể rơi, cùng với tổng của chúng. 6 cách được tổng 7 được tô màu.
:::

Tổng 7 xuất hiện theo 6 cách: $1 + 6$, $2 + 5$, $3 + 4$, $4 + 3$, $5 + 2$ và $6 + 1$. Vậy khả năng của nó là 6 trên 36, tức là $\frac{1}{6}$. Tổng 2 chỉ xuất hiện theo 1 cách, $1 + 1$, nên khả năng của nó là 1 trên 36. Tổng 12 cũng chỉ xuất hiện theo 1 cách.

| Tổng | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số cách | 1 | 2 | 3 | 4 | 5 | 6 | 5 | 4 | 3 | 2 | 1 |

::: pitfall pit:chc-eleven (Mười một tổng không có khả năng như nhau)
Ben đã đếm các tổng, chứ không đếm các cách hai con xúc xắc rơi. 11 tổng không có khả năng như nhau, nên bạn không thể đếm chúng để tìm một khả năng. Hãy đếm 36 cách của hai con xúc xắc. Chú ý rằng $3 + 4$ và $4 + 3$ là hai cách khác nhau: con xúc xắc thứ nhất có thể ra 3, hoặc có thể ra 4.
:::

::: check chk:chc-two-dice
1. Hai con xúc xắc có thể được tổng 9 theo bao nhiêu cách? Khả năng của nó là bao nhiêu?
2. Với hai con xúc xắc, tổng 4 hay tổng 10 có nhiều khả năng hơn?
3. Khả năng hai con xúc xắc ra cùng một số là bao nhiêu?
:::

## Trò chơi: Cuộc đua của các tổng

Dành cho 2 đến 4 người chơi, với hai con xúc xắc, 11 thẻ đếm và một bảng chơi có 11 làn đua cho các tổng từ 2 đến 12, mỗi làn dài 5 bước, như ở @fig:chc-race.

1. Mỗi người chơi chọn một số con ngựa trong các con ngựa từ 2 đến 12, sao cho mỗi người chơi có cùng số con ngựa. Để các con ngựa còn lại sang một bên.
2. Lần lượt gieo hai con xúc xắc. Con ngựa mang số của tổng tiến lên một bước, dù nó là của ai.
3. Con ngựa đầu tiên vượt qua vạch đích thắng cuộc đua cho chủ của nó.

::: figure fig:chc-race {fig=s8-chc-race width=0.66}
Cuộc đua của các tổng sau một vài lần gieo. Ngựa 7 dẫn đầu, còn ngựa 2 và ngựa 12 chưa đi bước nào.
:::

Hãy chơi vài cuộc đua. Những con ngựa nào thắng nhiều nhất? Trước cuộc đua tiếp theo, hãy chọn các con ngựa của bạn bằng bảng các cách.
