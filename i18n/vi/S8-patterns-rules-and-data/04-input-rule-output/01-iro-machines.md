---
title: Các cỗ máy số
source: content/S8-patterns-rules-and-data/04-input-rule-output/01-iro-machines.md
source_hash: "7e4a692c"
translator: agent
reviewed_by: ""
---

Một cỗ máy số có một quy tắc viết trên nó. Bạn cho một số vào, cỗ máy dùng quy tắc của nó, và một số đi ra. Số đi vào là đầu vào, và số đi ra là đầu ra. @fig:iro-one cho thấy hai cỗ máy.

::: figure fig:iro-one {fig=s8-iro-one width=1}
Hai cỗ máy số. (a) Quy tắc là “nhân với 4”: 5 đi vào và 20 đi ra. (b) Quy tắc là “cộng 7”: 5 đi vào và 12 đi ra.
:::

::: example ex:iro-one-step (Một bước)
Cỗ máy “$\times 4$” biến 5 thành 20, 9 thành 36 và 0 thành 0. Cỗ máy “$+ 7$” biến 5 thành 12, 9 thành 16 và 0 thành 7.
:::

Một cỗ máy có thể có hai bước. Đầu ra của bước thứ nhất đi thẳng vào bước thứ hai. Ở @fig:iro-two (a), bước thứ nhất nhân với 2 và bước thứ hai cộng 1. Với đầu vào 3, bước thứ nhất cho 6 và bước thứ hai cho 7.

::: figure fig:iro-two {fig=s8-iro-two width=1}
Hai cỗ máy có cùng hai bước nhưng theo thứ tự khác nhau. (a) Nhân với 2, rồi cộng 1: 3 cho 7. (b) Cộng 1, rồi nhân với 2: 3 cho 8.
:::

::: example ex:iro-rule-letter (Một cỗ máy và một quy tắc có chữ cái)
Cỗ máy “$\times 2$, rồi $+ 1$” làm giống hệt quy tắc $2n + 1$ ở Chương 3. Với đầu vào $n$, bước thứ nhất cho $2n$, và bước thứ hai cho $2n + 1$.
:::

::: pitfall pit:iro-order (Thứ tự của các bước)
Ở @fig:iro-two, hai cỗ máy có cùng các bước, nhưng theo thứ tự khác nhau, và chúng cho các đầu ra khác nhau: 7 và 8. Hãy luôn làm các bước theo thứ tự của cỗ máy, từ trái sang phải.
:::

::: example ex:iro-every-input (Một đầu ra cho mỗi đầu vào)
Một cỗ máy luôn cho cùng một đầu ra với cùng một đầu vào. Nếu hôm nay bạn cho 3 vào cỗ máy ở @fig:iro-two (a), và ngày mai lại cho 3 vào, thì cả hai lần bạn đều được 7.
:::

::: check chk:iro-machines
1. Quy tắc là “$\times 6$”. Số nào đi ra với 4, 7 và 10?
2. Quy tắc là “$- 3$, rồi $\times 5$”. Số nào đi ra với 10?
3. Quy tắc là “$\times 5$, rồi $- 3$”. Số nào đi ra với 10? Nó có giống ở câu 2 không?
:::
