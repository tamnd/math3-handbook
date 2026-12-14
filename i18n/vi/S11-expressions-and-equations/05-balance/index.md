---
title: "Cân đĩa: phương trình là gì?"
source: content/S11-expressions-and-equations/05-balance/index.md
source_hash: "ba03ecde"
translator: agent
reviewed_by: ""
---

Một cô bán hàng ở chợ có một chiếc cân đĩa cũ. Trên đĩa cân bên trái, cô đặt ba túi bột mì và 4 quả cân 1 ki-lô-gam. Trên đĩa cân bên phải, cô đặt một túi bột mì và 10 quả cân 1 ki-lô-gam. Cân thăng bằng, như trong @fig:bal-opening. Các túi bột đều nặng như nhau. Một túi nặng bao nhiêu?

::: figure fig:bal-opening {fig=s11-bal-opening width=0.6}
Ba túi nặng $x$ ki-lô-gam và 4 ki-lô-gam cân bằng với một túi và 10 ki-lô-gam. Cân thăng bằng cho biết $3x + 4$ và $x + 10$ có cùng giá trị. Điều đó chỉ đúng với một khối lượng của túi.
:::

Chiếc cân thăng bằng là một câu được nói bằng hình: “$3x + 4$ bằng $x + 10$”. Với hầu hết các khối lượng của túi, câu này sai, và cân bị nghiêng. Với một khối lượng, câu này đúng. Trong chương này, bạn học cách đọc một câu như vậy, thử một số trong câu, và biến đổi câu từng bước thành một câu cho thấy đáp số. Mỗi bước phải giữ cho cân thăng bằng, và mỗi bước phải giữ nguyên các đáp số.

::: note {for=teachers}
Chương này đưa ra nghĩa của phương trình mà phần còn lại của tập sách sử dụng. Phương trình là một câu đúng với một số giá trị và sai với những giá trị khác. Giải phương trình là tìm tất cả các số làm cho câu đó đúng. Các phép biến đổi khi giải được phép dùng vì chúng giữ nguyên tập nghiệm, và chương này chứng minh điều đó. Lỗi hay gặp nhất là đọc dấu “$=$” thành “kết quả là”. Người học đọc theo cách này sẽ viết những chuỗi như $3 + 4 = 7 + 2 = 9$, và nghĩ rằng $8 = 3 + 5$ bị viết ngược. Lỗi thứ hai là biến đổi một vế của phương trình mà không biến đổi vế kia. Lỗi thứ ba là chia cả hai vế cho một biểu thức có thể bằng 0. Wu [@wu2020] cũng xem phương trình theo cách đó, như một câu hỏi: câu này đúng với những số nào?
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định một câu có dấu “$=$” là đúng hay sai, và một số có phải là nghiệm của một phương trình hay không;
- giải thích một phương trình bằng cân đĩa, và giải một phương trình nhỏ bằng cách bớt cùng một thứ ở cả hai đĩa cân;
- viết tập nghiệm của một phương trình, kể cả khi nó có hai nghiệm, không có nghiệm nào, hoặc mọi số đều là nghiệm;
- giải thích vì sao cộng cùng một số vào hai vế, hoặc nhân hai vế với cùng một số khác 0, giữ nguyên các nghiệm;
- tìm lỗi trong một lời giải chỉ biến đổi một vế hoặc chia cho 0.

## Trước khi bắt đầu

Bạn cần [[expression|biểu thức]] và giá trị của chúng: [[substitution|thay số]] vào một chữ và tính [[value-of-expression|giá trị của biểu thức]]. Từ Chương 3, bạn cần [[like-terms|hạng tử đồng dạng]], để có thể viết $x + x$ thành $2x$. Từ Chương 4, bạn cần ý tưởng về [[equivalent-expressions|biểu thức tương đương]]: hai biểu thức có cùng giá trị với mọi số.
