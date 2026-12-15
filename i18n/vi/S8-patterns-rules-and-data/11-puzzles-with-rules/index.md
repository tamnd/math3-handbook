---
title: "Những câu đố có quy tắc"
source: content/S8-patterns-rules-and-data/11-puzzles-with-rules/index.md
source_hash: "92bd094c"
translator: agent
reviewed_by: ""
---

Kim có một câu đố cho Ben. “Hãy đặt các số từ 1 đến 9 vào hình vuông, mỗi ô một số. Mỗi hàng, mỗi cột và mỗi đường chéo phải có cùng một tổng.” Hãy nhìn @fig:pzr-opening. Bạn bắt đầu từ đâu?

::: figure fig:pzr-opening {fig=s8-pzr-opening width=0.6}
Câu đố của Kim: một hình vuông trống gồm 9 ô, và các thẻ số từ 1 đến 9.
:::

Ben có thể thử đặt các thẻ một cách ngẫu nhiên, nhưng có quá nhiều cách đặt chúng. Một câu đố hay có một quy tắc ở đằng sau. Khi bạn tìm ra quy tắc, câu đố trở nên dễ. Trong chương này, bạn tìm các quy tắc của năm câu đố và trò chơi. Bạn dùng các công cụ của cả cuốn sách: mẫu, bảng, chữ cái và phương trình.

## Mục tiêu

Trong chương này, bạn học cách:

- giải những hình vuông mà mỗi đường có cùng một tổng;
- đếm số cái bắt tay bằng một quy tắc;
- giải thích một trò ảo thuật với số bằng một chữ cái;
- giải bài toán tháp Hà Nội và đếm số lần chuyển của nó;
- thắng một trò chơi bằng cách làm ngược.

## Trước khi bắt đầu

Bạn tìm được một quy tắc bước (@sec:nxt-step-rule) và bạn biết các số tam giác (@sec:grw-square-triangle). Bạn viết được một quy tắc bằng một chữ cái (@sec:ltr-number) và dùng được một bảng (@sec:iro-tables). Bạn giải được một phương trình với ô trống (@sec:mbx-box).

::: note {for=parents}
Chương này gom các ý tưởng của cuốn sách lại trong những câu đố. Mỗi câu đố có một quy tắc làm cho nó trở nên dễ, và trẻ đi tìm quy tắc đó. Các thói quen chính là: thử các trường hợp nhỏ trước, ghi các kết quả vào một bảng, và làm ngược từ cuối. Các lỗi hay gặp là thử ngẫu nhiên trong một thời gian dài, và tin vào một quy tắc sau vài lần thử mà không có lý do. Cách giúp trẻ: hãy cùng trẻ giải các câu đố, và hỏi “Vì sao nó đúng?” nhiều hơn là “Đáp số là gì?”.
:::
