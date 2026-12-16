---
title: "Mỗi số hạng từ số hạng đứng trước: truy hồi và các số Fibonacci"
source: content/S20-sequences-and-series/07-recursion-fibonacci/index.md
source_hash: "1418b84e"
translator: agent
reviewed_by: ""
---

Một người nông dân thả một cặp thỏ mới sinh vào một cánh đồng có tường bao quanh. Một cặp thỏ đủ lớn để sinh con sau một tháng. Từ đó trở đi, mỗi tháng mỗi cặp sinh ra một cặp mới, và không con thỏ nào chết. Sau một năm, trên cánh đồng có bao nhiêu cặp thỏ?

::: figure fig:rcs-opening {fig=s20-rcs-opening width=0.85}
Các cặp thỏ trong sáu tháng đầu. Một chấm rỗng là một cặp thỏ con và một chấm đặc là một cặp thỏ trưởng thành. Mỗi cặp trưởng thành sinh một cặp thỏ con vào tháng sau, và mỗi cặp thỏ con trở thành cặp trưởng thành. Các số đếm là 1, 1, 2, 3, 5, 8.
:::

Trong @fig:rcs-opening, ta có thể đếm các cặp thỏ theo từng tháng, nhưng hình vẽ sớm trở nên quá lớn. Có một cách tốt hơn. Mỗi tháng, số cặp thỏ được tính từ số cặp của hai tháng trước. Với quy tắc này, ta có thể đi xa bao nhiêu tùy ý. Trong chương này, ta nghiên cứu các dãy số được cho theo cách đó, bằng một số hạng đầu và một quy tắc cho số hạng tiếp theo. Nổi tiếng nhất trong số chúng là dãy số của những con thỏ, các số Fibonacci.

::: note {for=teachers}
@sec:rcs-rules định nghĩa công thức truy hồi và công thức tường minh, và chứng minh rằng hai dãy số có cùng điểm bắt đầu và cùng quy tắc thì bằng nhau. Lập luận ngắn này là hạt giống của các chứng minh quy nạp ở Chương 8. @sec:rcs-rabbits xây dựng dãy Fibonacci từ những con thỏ của Leonardo xứ Pisa. @sec:rcs-counting đếm số cách leo cầu thang và lát một dải, và lại tìm thấy các số Fibonacci. @sec:rcs-patterns chứng minh các quy tắc tính tổng bằng tổng thu gọn và nghiên cứu các số hạng chẵn và một câu đố với một ô vuông bị thiếu. @sec:rcs-golden tìm tỉ số vàng là giới hạn của các tỉ số và chứng minh công thức Binet. Các lỗi thường gặp là một quy tắc không có điểm bắt đầu, một quy tắc hai bước chỉ có một số hạng đầu, và một phỏng đoán từ năm số hạng bị coi là một chứng minh. Hãy cho học sinh tính các số hạng bằng tay hoặc trong một cột của bảng tính trước khi đi tìm công thức.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. cho một dãy số bằng một công thức truy hồi, tính các số hạng của nó, và chứng minh một công thức tường minh từ điểm bắt đầu và quy tắc;
2. tính các số Fibonacci và tìm thấy chúng trong các bài toán đếm với cầu thang, viên gạch lát và nhịp điệu;
3. chứng minh các quy tắc tính tổng của các số Fibonacci bằng tổng thu gọn;
4. giải thích vì sao tỉ số của hai số Fibonacci kề nhau tiến gần tới tỉ số vàng, và dùng công thức Binet.

## Kiến thức cần có

Từ Chương 1, bạn cần [[number-sequence|dãy số]], các [[sequence-term|số hạng]] của nó và công thức của [[nth-term]]. Từ Chương 2, bạn cần [[arithmetic-sequence]] và @prop:ari-nth. Từ Chương 6, bạn cần [[sigma-notation]] và các [[telescoping-sum|tổng thu gọn]] của @thm:sig-telescope. Từ S17, bạn cần các [[function-iterate|phép lặp]] của một hàm số, các [[fixed-point-of-function|điểm bất động]] của nó và @thm:fcomp-linear-iterate. Từ S15, bạn cần công thức nghiệm, @thm:qf-formula.
