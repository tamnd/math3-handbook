---
title: Các quy luật trên bảng 100 số
source: content/S3-multiplying-and-dividing/03-tables-of-2-5-10/04-hundred-chart-patterns.md
source_hash: "80494f74"
translator: agent
reviewed_by: ""
---

Hãy tô màu các tích của một bảng nhân trên bảng 100 số, và bạn thấy một quy luật. @fig:tab-chart cho thấy ba bảng nhân. Ở (a), các tích với 2 lấp đầy cứ cách một ô lại một ô. Ở (b), các tích với 5 tạo thành hai cột, dưới số 5 và dưới số 10. Ở (c), các tích với 10 tạo thành một cột ở tận cùng bên phải.

::: figure fig:tab-chart {fig=s3-tab-chart width=1}
Các bảng nhân trên bảng 100 số, từ 1 đến 100: (a) đếm cách 2; (b) đếm cách 5; (c) đếm cách 10.
:::

::: proposition prop:tab-last-digits (Chữ số cuối cho biết)
Các tích với 10 tận cùng là 0. Các tích với 5 tận cùng là 0 hoặc 5. Các tích với 2 tận cùng là 0, 2, 4, 6 hoặc 8.
:::

::: proof (Vì sao lại như vậy)
Mỗi hàng của bảng 100 số có 10 ô. Vì thế một bước 10 đi thẳng xuống dưới, và chữ số hàng đơn vị vẫn là 0. Một bước 5 đi nửa hàng, nên chữ số hàng đơn vị lần lượt là 5, 0, 5, 0. Một bước 2 nhảy qua một ô, nên chữ số hàng đơn vị lần lượt là 2, 4, 6, 8, 0, rồi lặp lại.
:::

::: example ex:tab-is-it-five (Có trong bảng nhân 5 không?)
45 có trong bảng nhân 5 không? Nó tận cùng là 5, nên có: đếm cách 5 đến 45, bạn đi 9 bước, nên $9 \times 5 = 45$. 52 có trong bảng nhân 5 không? Nó tận cùng là 2, nên không.
:::

::: pitfall pit:tab-first-digit (Hãy nhìn chữ số cuối)
Ben nói: “27 bắt đầu bằng 2, nên nó có trong bảng nhân 2.” Nhưng chữ số đầu không cho biết điều đó. Hãy nhìn chữ số cuối: 27 tận cùng là 7, nên khi đếm cách 2 ta nhảy qua nó: 24, 26, 28.
:::

## Trò chơi: Bingo bảng nhân

Trò chơi cho hai người chơi trở lên. Mỗi người vẽ một tấm thẻ gồm 3 hàng, mỗi hàng 3 ô, và viết vào đó 9 số khác nhau lấy từ bảng nhân 2, 5 và 10. Gieo hai con xúc xắc. Con xúc xắc thứ nhất là số bước. Con xúc xắc thứ hai chọn bảng nhân: 1 hoặc 2 là bảng 2, 3 hoặc 4 là bảng 5, còn 5 hoặc 6 là bảng 10. Hãy nói tích. Người nào có số đó trên thẻ thì gạch nó đi. Người đầu tiên gạch hết một hàng thì thắng. @fig:tab-game cho thấy một tấm thẻ và một lần gieo.

::: figure fig:tab-game {fig=s3-tab-game width=1}
Bingo bảng nhân: (a) lần gieo 3 và 5 nghĩa là $3 \times 10 = 30$; (b) thẻ của Lan, với số 30 đã bị gạch.
:::

::: check chk:tab-patterns
1. Những số nào trong các số này có trong bảng nhân 10: 40, 45, 100?
2. Những số nào trong các số này có trong bảng nhân 5: 15, 22, 35?
3. 18 có trong bảng nhân 2 không? Hãy đếm cách 2 để xem cần bao nhiêu bước.
:::
