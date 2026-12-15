---
title: Giữ cho cân thăng bằng
source: content/S8-patterns-rules-and-data/07-missing-number/02-mbx-balance.md
source_hash: "890b1c50"
translator: agent
reviewed_by: ""
---

Cân đĩa của Kim cho thấy một dấu bằng có nghĩa là gì. Khi hai đĩa cân nặng như nhau, cân thăng bằng. Mọi khối lập phương đều nặng như nhau, và mỗi túi đựng cùng một số bí mật khối lập phương. (Những cái túi rỗng gần như không nặng gì.)

Bây giờ Kim đặt 3 túi và 2 khối lập phương rời lên đĩa bên trái, và 14 khối lập phương lên đĩa bên phải. Cân thăng bằng, như trong @fig:mbx-balance (a). Nếu một túi đựng $\square$ khối lập phương, thì $3 \times \square + 2 = 14$. Ben lấy 2 khối lập phương ra khỏi mỗi bên, như ở (b). Mỗi bên nhẹ đi 2 khối lập phương, nên cân vẫn thăng bằng, và $3 \times \square = 12$. Rồi bạn ấy chia mỗi bên thành 3 phần bằng nhau. Một túi cân bằng với một phần ba của 12 khối lập phương, tức là 4 khối lập phương, như ở (c). Vậy mỗi túi đựng 4 khối lập phương.

::: figure fig:mbx-balance {fig=s8-mbx-balance width=1}
Giải bằng một cân đĩa. (a) 3 túi và 2 khối lập phương cân bằng với 14 khối lập phương. (b) Lấy 2 khối lập phương ra khỏi mỗi bên: 3 túi cân bằng với 12 khối lập phương. (c) Chia mỗi bên thành 3 phần bằng nhau: 1 túi cân bằng với 4 khối lập phương.
:::

::: proposition prop:mbx-level (Giữ cho cân thăng bằng)
Khi hai vế bằng nhau, chúng vẫn bằng nhau nếu bạn:

- cộng cùng một số vào cả hai vế;
- bớt cùng một số ở cả hai vế;
- nhân cả hai vế với cùng một số;
- chia cả hai vế cho cùng một số, nếu số đó khác 0.
:::

::: proof (Vì sao lại như vậy)
Hai vế là cùng một số. Khi bạn làm cùng một việc với cùng một số, lần nào bạn cũng được cùng một kết quả. Trên cân đĩa, hai đĩa cân vẫn nặng như nhau khi cả hai cùng được thêm, hoặc cùng bị bớt, một lượng như nhau.
:::

::: example ex:mbx-write (Từ một cân đĩa đến một phương trình)
Một cân đĩa có 2 túi và 5 khối lập phương ở một bên, và 17 khối lập phương ở bên kia. Phương trình là $2 \times \square + 5 = 17$. Bớt 5 ở mỗi bên: $2 \times \square = 12$. Chia đôi mỗi bên: $\square = 6$. Kiểm tra: $2 \times 6 + 5 = 17$.
:::

::: example ex:mbx-both (Túi ở cả hai bên)
Trên đĩa bên trái có 5 túi và 1 khối lập phương. Trên đĩa bên phải có 2 túi và 13 khối lập phương. Cân thăng bằng. Lấy 2 túi ra khỏi mỗi bên: 3 túi và 1 khối lập phương cân bằng với 13 khối lập phương. Lấy 1 khối lập phương ra khỏi mỗi bên: 3 túi cân bằng với 12 khối lập phương. Vậy mỗi túi đựng 4 khối lập phương. Kiểm tra: $5 \times 4 + 1 = 21$ và $2 \times 4 + 13 = 21$. Một cỗ máy chạy ngược không làm được điều này, vì ẩn nằm ở cả hai vế.
:::

::: pitfall pit:mbx-one-side (Chỉ thay đổi một bên)
Ben lấy 2 khối lập phương ra khỏi đĩa bên trái, nhưng không lấy ra khỏi đĩa bên phải. Bây giờ đĩa bên phải nặng hơn, và cân bị nghiêng, như trong @fig:mbx-tip. Hai bên không còn bằng nhau nữa. Hãy luôn làm cùng một việc với cả hai bên.
:::

::: figure fig:mbx-tip {fig=s8-mbx-tip width=0.56}
Ben chỉ lấy 2 khối lập phương ra khỏi đĩa bên trái. Bây giờ đĩa bên phải nặng hơn, và cân bị nghiêng.
:::

::: check chk:mbx-balance
1. 4 túi và 3 khối lập phương cân bằng với 23 khối lập phương. Viết phương trình, và tìm số khối lập phương trong một túi.
2. 3 túi và 7 khối lập phương cân bằng với 1 túi và 15 khối lập phương. Một túi đựng bao nhiêu khối lập phương?
3. Kim nói: “Đặt thêm 3 khối lập phương lên mỗi đĩa của một cân đang thăng bằng. Cân vẫn thăng bằng.” Bạn ấy nói đúng không? Hãy giải thích.
:::
