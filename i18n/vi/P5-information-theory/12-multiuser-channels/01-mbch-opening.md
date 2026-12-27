---
title: "Hai người nói cùng một lúc"
source: content/P5-information-theory/12-multiuser-channels/01-mbch-opening.md
source_hash: "960ae30a"
translator: agent
reviewed_by: ""
---

Anna và Ben đều muốn gửi các bit cho cùng một bên nhận. Ở mỗi bước, cả hai cùng gửi một số 0 hoặc một số 1, và bên nhận chỉ thấy tổng. Tổng này là 0, 1 hoặc 2. Khi tổng bằng 0, bên nhận biết rằng cả hai đã gửi số 0, và khi tổng bằng 2, bên nhận biết rằng cả hai đã gửi số 1. Khi tổng bằng 1, bên nhận biết rằng hai bit khác nhau, nhưng không biết số 1 là của ai.

Kế hoạch thận trọng là thay phiên nhau. Trong khi Ben gửi số 0, tổng là bit của Anna, và ở bước tiếp theo tổng là bit của Ben. Khi đó tính cả hai người, mỗi bước có một bit đến nơi, và không có sai số nào.

Nếu cả hai nói suốt thời gian thì sao? Giả sử các bit độc lập và cân đối. Các tổng 0, 1 và 2 có các xác suất $\frac14$, $\frac12$ và $\frac14$, như trong @fig:mbch-adder. Vậy tổng có entropy 1.5 bit, và tổng được xác định bởi hai bit. Theo @ex:mutu-two-bits, ở mỗi bước bên nhận biết được 1.5 bit về cặp bit. Như vậy là thêm được nửa bit so với khi thay phiên nhau.

Nhưng 1.5 bit này chưa phải là một thông điệp. Một nửa số tổng là 1, và khi đó bên nhận không biết ai đã gửi gì. Anna và Ben có thể chọn các từ của mình sao cho cuối cùng gần như mọi thứ đều đọc được không? Họ không thể nói chuyện với nhau, và mỗi người chỉ biết một trong hai thông điệp.

Một mã nhỏ cho thấy rằng có thể được lợi một phần nào đó. Trong hai bước, Anna gửi một trong các từ 00 và 11, và Ben gửi một trong các từ 00, 01 và 10. Sáu dãy tổng có thể là
$$ 00, \; 01, \; 10, \; 11, \; 12, \; 21 . $$ {#eq:mbch-six-sums}
Các dãy này đều khác nhau. Vậy bên nhận tìm được cả hai từ mà không có sai số nào. Trong hai bước, bên nhận nhận được một trong sáu cặp, tức là $\frac12 \log 6 = 1.292$ bit cho mỗi bước.

Chương này trả lời ba câu hỏi.

1. *Hai bên gửi có thể cùng lúc đạt tới những cặp tốc độ nào?* Câu trả lời không còn là một số mà là một tập trong mặt phẳng (@sec:mbch-mac đến @sec:mbch-mac-converse). Với tổng của hai bit, tập này chứa các cặp có $R_1 + R_2 = 1.5$, và không có cặp nào vượt quá mức đó. @sec:mbch-gaussian-mac xét hai bên gửi vô tuyến với nhiễu chuẩn.
2. *Còn một bên gửi và hai bên nhận thì sao?* Một máy phát muốn nói một điều với bên nhận ở gần và một điều khác với bên nhận ở xa. @sec:mbch-broadcast đến @sec:mbch-degraded-converse giải quyết trường hợp trong đó một bên nhận là một bản sao có nhiễu của bên nhận kia.
3. *Còn các mạng tổng quát thì sao?* Ở đây các câu trả lời dừng lại sớm. @sec:mbch-open nói những gì đã biết vào cuối năm 2026.

::: check chk:mbch-opening
1. Trong mã của @eq:mbch-six-sums, Anna gửi 11 và Ben gửi 01. Bên nhận thấy gì, và tìm cả hai từ như thế nào?
2. Có thể thêm từ thứ tư 11 vào danh sách của Ben không?
3. Anna gửi các bit cân đối, và Ben luôn gửi số 1. Ở mỗi bước, bên nhận biết được bao nhiêu bit?
:::
