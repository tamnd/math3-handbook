---
title: "Vì sao âm nhân âm lại thành dương?"
source: content/S10-integers-and-rational-numbers/05-multiplying-integers/index.md
source_hash: "c9d96f23"
translator: agent
reviewed_by: ""
---

Nước trong một bể chảy ra đều đặn. Mỗi giờ mực nước hạ xuống 4 cm. Bây giờ mực nước ở vạch 0. Sau 3 giờ nữa mực nước sẽ ở đâu? Cách đây 3 giờ nó ở đâu? Sau 3 giờ nữa nó sẽ thấp hơn 12 cm, ở $-12$. Cách đây 3 giờ nó cao hơn 12 cm, ở 12. Leo viết sự thay đổi mỗi giờ là $-4$, một thời điểm trong tương lai là một số dương, và một thời điểm trong quá khứ là một số âm. Khi đó “cách đây 3 giờ” là $(-3) \times (-4)$, và đáp số là 12. Vậy một số âm nhân với một số âm là một số dương. @fig:imu-opening cho thấy cái bể như một thang đo.

::: figure fig:imu-opening {fig=s10-imu-opening width=0.55}
Mực nước hạ xuống 4 cm mỗi giờ. Sau 3 giờ nữa nó ở $3 \times (-4) = -12$. Cách đây 3 giờ nó ở $(-3) \times (-4) = 12$.
:::

Nhiều người học câu “âm nhân âm thành dương” như một quy tắc không có lý do. Chương này đưa ra lý do. Trước hết, bạn nhân một số âm với một số tự nhiên, như một phép cộng lặp lại. Sau đó bạn gặp một câu hỏi mà phép cộng lặp lại không trả lời được: $(-3) \times (-4)$ bằng bao nhiêu? Câu trả lời đến từ các tính chất của phép tính. Nếu muốn các tính chất đúng với mọi số, thì chỉ có một đáp số có thể, và đó là 12. Câu chuyện cái bể cũng cho kết quả như vậy, nhưng chính các tính chất mới quyết định.

::: note {for=teachers}
Chương này không yêu cầu học sinh chấp nhận quy tắc dấu. Chương cho thấy các quy tắc này suy ra từ những tính chất mà học sinh đã tin. Một số tự nhiên nhân với một số âm là một phép cộng lặp lại, như với các số tự nhiên. Khi thừa số thứ nhất là số âm, tính chất giao hoán quyết định. Quy tắc $0 \times a = 0$ và quy tắc $(-1) \times a = -a$ suy ra từ tính chất phân phối. Sau đó tính chất phân phối buộc $(-1) \times (-1) = 1$, và các quy tắc tổng quát suy ra từ đó. Các quy luật và câu chuyện, như cái bể, giúp hiểu các quy tắc, nhưng không chứng minh chúng, và bài viết nói rõ điều đó. Các lỗi hay gặp là dùng quy tắc của phép cộng cho phép nhân, như $(-2) \times (-5) = -10$, và coi dấu trừ của phép trừ là thừa số âm. Hãy yêu cầu học sinh xác định dấu trước, rồi mới tính độ lớn. Wu [@wu2020] đưa ra cùng chứng minh này với nhiều chi tiết hơn.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nhân một số âm với một số tự nhiên như một phép cộng lặp lại, trên trục số và bằng thẻ;
- giải thích vì sao $0 \times a = 0$ và $(-1) \times a = -a$ từ tính chất phân phối;
- chứng minh rằng $(-1) \times (-1) = 1$, và dùng các quy tắc $(-a) \times b = -(a \times b)$ và $(-a) \times (-b) = a \times b$;
- tìm dấu của một tích có nhiều thừa số từ số các thừa số âm;
- giải các bài toán về tốc độ thay đổi, tiền và nhiệt độ bằng tích của các số nguyên.

## Trước khi bắt đầu

Bạn cần các [[integer-on-number-line|số nguyên]] và [[opposite-number|số đối]] của một số từ Chương 1 và 2. Bạn cần các quy tắc cộng và trừ từ Chương 3 và 4, và sự kiện rằng một số chỉ có đúng một số đi cùng nó để cộng lại bằng 0. Bạn cũng cần phép nhân các số tự nhiên, phân số và số thập phân, và các tính chất giao hoán, kết hợp và phân phối, từ những cuốn sách trước.
