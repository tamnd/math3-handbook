---
title: Bao nhiêu cái bắt tay?
source: content/S8-patterns-rules-and-data/11-puzzles-with-rules/02-pzr-handshakes.md
source_hash: "c04086bc"
translator: agent
reviewed_by: ""
---

Năm người bạn gặp nhau. Mỗi người bắt tay một lần với mỗi người còn lại. Có tất cả bao nhiêu cái bắt tay?

Hãy thử với các số nhỏ trước. Vẽ mỗi người là một chấm, và mỗi cái bắt tay là một đoạn thẳng nối hai chấm, như ở @fig:pzr-hands. Rồi ghi các kết quả vào một bảng.

::: figure fig:pzr-hands {fig=s8-pzr-hands width=0.9}
Một đoạn thẳng cho mỗi cái bắt tay. 2 người có 1 cái bắt tay, 3 người có 3, 4 người có 6 và 5 người có 10.
:::

| Số người | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- |
| Số cái bắt tay | 1 | 3 | 6 | 10 | 15 |

Số cái bắt tay là các số tam giác ở @sec:grw-square-triangle. Một người mới đến bắt tay với tất cả những người đã ở đó. Vậy người thứ 6 thêm 5 cái bắt tay, và $10 + 5 = 15$. Với một nhóm lớn, một quy tắc có chữ cái thì nhanh hơn.

::: proposition prop:pzr-hands (Quy tắc bắt tay)
Khi $n$ người, mỗi người bắt tay một lần với mỗi người còn lại, thì có $n \times (n - 1) \div 2$ cái bắt tay.
:::

::: proof
Mỗi người trong $n$ người bắt $n - 1$ bàn tay. Ta được $n \times (n - 1)$ lần bắt một bàn tay. Nhưng mỗi cái bắt tay có hai bàn tay, nên ta đã đếm mỗi cái bắt tay hai lần. Hãy chia đôi.
:::

::: example ex:pzr-class (Một lớp 30 bạn)
Trong một lớp 30 bạn, có $30 \times 29 \div 2 = 435$ cái bắt tay. Kiểm tra quy tắc với 5 người: $5 \times 4 \div 2 = 10$, như ở @fig:pzr-hands.
:::

::: pitfall pit:pzr-twice (Mỗi cái bắt tay bị đếm hai lần)
Ben nói: “5 người, mỗi người bắt 4 bàn tay, nên có 20 cái bắt tay.” Nhưng khi Kim bắt tay Lan, đó là một cái bắt tay, và Ben đã đếm nó cho Kim rồi lại đếm cho Lan. Hãy chia đôi 20 để được 10.
:::

::: check chk:pzr-handshakes
1. 10 người có bao nhiêu cái bắt tay?
2. Trong một giải bóng đá có 8 đội, mỗi đội đấu với mỗi đội khác một trận. Có bao nhiêu trận đấu?
3. Một nhóm có 21 cái bắt tay. Nhóm đó có bao nhiêu người?
:::
