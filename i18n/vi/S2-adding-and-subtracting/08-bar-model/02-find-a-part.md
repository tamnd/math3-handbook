---
title: Tìm một phần còn thiếu
source: content/S2-adding-and-subtracting/08-bar-model/02-find-a-part.md
source_hash: "dda800aa"
translator: agent
reviewed_by: ""
---

Một lớp cần 500 hình dán cho một trò chơi. Lớp có 326 hình dán. Lớp cần thêm bao nhiêu hình dán nữa? Vẽ một đoạn cho 500 hình dán mà lớp cần. Một phần là 326 hình dán mà lớp có. Phần kia là số hình dán mà lớp vẫn còn cần. Phần đó còn thiếu, nên nó có dấu chấm hỏi, như trong @fig:bar-find-part (a).

::: figure fig:bar-find-part {fig=s2-bar-find-part width=1}
Hai đoạn thẳng có một phần còn thiếu. (a) Lớp cần 500 hình dán và có 326. (b) Bây giờ Ben có 81 viên bi. Hôm nay bạn ấy thắng được 27 viên trong số đó.
:::

Bây giờ tổng thể đã biết, và một phần còn thiếu. Lấy tổng thể trừ đi phần đã biết: $500 - 326 = 174$. Lớp cần thêm 174 hình dán nữa. Kiểm tra bằng một phép cộng: $326 + 174 = 500$.

::: proposition prop:bar-part (Tìm một phần còn thiếu)
Khi một sơ đồ đoạn thẳng cho thấy tổng thể và một phần, còn phần kia thiếu, hãy lấy tổng thể trừ đi phần đã biết.
:::

::: proof (Vì sao lại như vậy)
Hai phần làm thành tổng thể. Lấy tổng thể bớt đi một phần, thì còn lại phần kia. Đây là một phép tính trong nhóm phép tính (@sec:think-addition): nếu $a + b = c$, thì $c - a = b$.
:::

::: example ex:bar-marbles (Số lúc đầu còn thiếu)
Ben có một số viên bi. Hôm nay bạn ấy thắng được 27 viên bi, và bây giờ bạn ấy có 81 viên. Lúc đầu bạn ấy có bao nhiêu viên? 81 viên bi là tổng thể: đó là số bi lúc đầu và số bi bạn ấy thắng được. Một phần là 27. Phần kia, số lúc đầu, còn thiếu, như trong @fig:bar-find-part (b). Vậy hãy trừ: $81 - 27 = 54$. Lúc đầu Ben có 54 viên bi. Kiểm tra: $54 + 27 = 81$.
:::

::: pitfall pit:bar-won-means-add (Chữ “thắng được” không có nghĩa là cộng)
Trong câu chuyện về các viên bi, Ben “thắng được” bi, và Kim cộng: $81 + 27 = 108$. Nhưng 81 là số bi sau khi bạn ấy thắng. Tổng thể đã là 81. Hãy hỏi trước: số nào là tổng thể? Nếu tổng thể đã biết, bạn trừ để tìm một phần.
:::

::: example ex:bar-bus (Một số người xuống xe)
Có 45 người trên một chiếc xe buýt. Ở một bến, một số người xuống xe. Bây giờ có 28 người trên xe. Có bao nhiêu người đã xuống xe? Tổng thể là 45: những người ở lại và những người đã xuống. Một phần là 28. Trừ: $45 - 28 = 17$. Vậy có 17 người đã xuống xe.
:::

::: check chk:bar-part
1. Một hộp đựng 300 cái bút chì. 185 cái màu xanh, còn lại là màu đỏ. Vẽ một sơ đồ đoạn thẳng. Có bao nhiêu cái màu đỏ?
2. Lan đọc một số trang vào thứ Hai và 46 trang vào thứ Ba. Trong hai ngày, bạn ấy đọc 120 trang. Vào thứ Hai, bạn ấy đọc bao nhiêu trang?
3. Trong câu chuyện nào dưới đây có một phần còn thiếu? (a) 64 bạn nam và 59 bạn nữ. Có bao nhiêu bạn? (b) 123 bạn; 64 bạn là nam. Có bao nhiêu bạn nữ?
:::
