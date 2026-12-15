---
title: "Tìm số còn thiếu: phương trình với ô trống"
source: content/S8-patterns-rules-and-data/07-missing-number/index.md
source_hash: "5e0b5827"
translator: agent
reviewed_by: ""
---

Kim có một câu đố cho Ben. Bạn ấy đặt một cái túi đựng khối lập phương được buộc kín lên một đĩa của cân đĩa, cùng với 7 khối lập phương rời bên cạnh. Trên đĩa kia, bạn ấy đặt 15 khối lập phương. Cân thăng bằng, như trong @fig:mbx-opening. “Trong túi có bao nhiêu khối lập phương?” bạn ấy hỏi. Ben viết $\square + 7 = 15$ và nói: “Có 8 khối.”

::: figure fig:mbx-opening {fig=s8-mbx-opening width=1}
Một cân đĩa thăng bằng. Trên đĩa bên trái: một cái túi đựng một số bí mật khối lập phương, và 7 khối lập phương. Trên đĩa bên phải: 15 khối lập phương. Ben viết câu $\square + 7 = 15$.
:::

Từ S1, bạn đã điền những ô trống như thế này. Trong chương này, các ô trống khó hơn. Một cân đĩa cho bạn thấy dấu bằng nói gì. Bạn làm ngược hai bước theo đúng thứ tự, và bạn tìm một ô trống mà bạn không thể làm ngược, bằng cách đoán rồi điều chỉnh. Cuối cùng, bạn biến các câu chuyện thành ô trống và giải chúng.

## Mục tiêu

Trong chương này, bạn học cách:

- tìm số trong một ô trống chỉ với một bước, và kiểm tra nó;
- đọc dấu bằng là “hai vế là cùng một số”;
- giữ cho cân đĩa thăng bằng: làm cùng một việc với cả hai bên;
- làm ngược hai bước, bước ở ngoài trước;
- tìm một ô trống bằng cách đoán, kiểm tra và điều chỉnh;
- biến một câu chuyện thành một câu có ô trống, và giải nó.

## Trước khi bắt đầu

Bạn tìm được một phần còn thiếu của một sơ đồ đoạn thẳng (@sec:find-a-part) và một thừa số còn thiếu trong các bảng nhân (@sec:divide-with-the-tables). Bạn cho được một cỗ máy chạy ngược (@sec:iro-backwards). Bạn biết rằng một chữ cái thay cho một số (@sec:ltr-number).

::: note {for=parents}
Chương này giải những phương trình đầu tiên, với một ô trống hoặc một chữ cái cho số chưa biết. Có hai ý. Dấu bằng nói rằng hai vế là cùng một số, giống như một cân đĩa thăng bằng, nên ta được làm cùng một việc với cả hai vế. Và các bước được làm ngược theo thứ tự ngược lại. Các lỗi hay gặp là đọc “=” thành “tiếp theo là đáp số”, làm ngược các bước sai thứ tự, và quên kiểm tra. Cách giúp trẻ: hãy chơi “Nghĩ một số” trên xe hay trong bữa tối, và luôn hỏi “Làm sao con kiểm tra được?”. Một cái cân nhà bếp và vài đồng xu cũng làm thành một cái cân tốt.
:::
