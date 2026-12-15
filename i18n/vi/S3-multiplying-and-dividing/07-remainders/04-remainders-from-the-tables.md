---
title: Tìm số dư bằng bảng cửu chương
source: content/S3-multiplying-and-dividing/07-remainders/04-remainders-from-the-tables.md
source_hash: "d2ddebcf"
translator: agent
reviewed_by: ""
---

Để tìm $29 \div 6$, bạn không cần 29 vật để đếm. Hãy đếm cách 6 trên một tia số, như trong @fig:rem-line: 6, 12, 18, 24. Bước tiếp theo sẽ là 30, đã vượt quá 29. Vậy vừa được 4 bước, và từ 24 đến 29 còn thêm 5. Ta được $29 \div 6 = 4 \text{ r } 5$.

::: figure fig:rem-line {fig=s3-rem-line width=1}
$29 \div 6$: 4 bước nhảy 6 đến 24, và thêm 5 nữa đến 29.
:::

::: proposition prop:rem-tables (Phép nhân lớn nhất còn vừa)
Để chia cho một số, hãy tìm tích lớn nhất trong bảng nhân của số đó mà không lớn hơn số cần chia. Thừa số còn lại của tích ấy là đáp số, và hiệu là số dư.
:::

::: proof (Vì sao lại như vậy)
Tích là số đồ vật trong các nhóm đầy. Một tích lớn hơn trong bảng thì quá nhiều. Vậy các nhóm đầy dùng tích lớn nhất còn vừa, và phần còn lại là hiệu.
:::

::: example ex:rem-legs (Chân bàn)
Ben có 30 cái chân bàn, và mỗi cái bàn cần 4 chân. $7 \times 4 = 28$, còn $8 \times 4 = 32$ thì quá nhiều. Vậy $30 \div 4 = 7 \text{ r } 2$: bạn ấy làm được 7 cái bàn, và còn thừa 2 cái chân.
:::

::: pitfall pit:rem-past-the-number (Đừng vượt quá số cần chia)
Với $29 \div 6$, Kim lấy $5 \times 6 = 30$, vì 30 gần 29. Nhưng 30 lớn hơn 29, nên không xếp đủ được 5 nhóm 6. Hãy lấy $4 \times 6 = 24$.
:::

## Trò chơi: Đua số dư

Trò chơi cho hai người chơi, với một con xúc xắc, một chồng thẻ từ 10 đến 30, và một đường đua từ 0 đến 15. Mỗi người chơi có một quân đặt ở ô 0. Đến lượt mình, bạn rút một thẻ và gieo xúc xắc. Lấy số trên thẻ chia cho số trên xúc xắc, rồi đi quân của bạn tiến lên bằng số dư. Gieo được 1 thì không có số dư, nên mất lượt. Người chơi đầu tiên đến ô 15 thì thắng. @fig:rem-game cho thấy một lượt chơi.

::: figure fig:rem-game {fig=s3-rem-game width=0.95}
Đua số dư: thẻ 23 và xúc xắc 4 cho $23 \div 4 = 5 \text{ r } 3$, nên Lan đi 3 ô.
:::

::: check chk:rem-tables
1. Tìm $25 \div 3$ và $25 \div 7$.
2. Tìm $40 \div 9$ và $50 \div 8$.
3. Số dư lớn nhất mà bạn có thể được trong trò Đua số dư là bao nhiêu?
:::
