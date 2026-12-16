---
title: Những câu hỏi có nhiều câu trả lời
source: content/S13-data-and-chance/01-asking-questions/01-ask-questions.md
source_hash: "4b435049"
translator: agent
reviewed_by: ""
---

Leo hỏi hai câu cho từng bạn trong 20 học sinh của lớp mình. Câu thứ nhất là “Một tuần có bao nhiêu ngày?”. Câu thứ hai là “Hôm qua bạn đọc sách bao nhiêu phút?”. @fig:ask-vary cho thấy các câu trả lời. Mọi học sinh đều trả lời câu thứ nhất giống nhau, nên Leo không biết thêm điều gì mới từ 19 câu trả lời còn lại. Các câu trả lời cho câu thứ hai trải khắp thang đo, từ 0 đến 90 phút. Để mô tả chúng, Leo cần nhiều hơn một con số.

::: figure fig:ask-vary {fig=s13-ask-vary width=1}
Câu trả lời của cùng 20 học sinh cho hai câu hỏi, mỗi học sinh một chấm. (a) “Một tuần có bao nhiêu ngày?” Mọi câu trả lời đều là 7. (b) “Hôm qua bạn đọc sách bao nhiêu phút?” Các câu trả lời đi từ 0 đến 90.
:::

## Câu hỏi thống kê

Các câu trả lời cho câu hỏi thứ hai của Leo thay đổi: chúng khác nhau từ học sinh này sang học sinh khác. Những câu hỏi loại này là chủ đề của nửa đầu cuốn sách.

::: definition def:ask-statistical (Câu hỏi thống kê) {lean="none: the school name for a question that is answered by collecting many answers that are expected to differ"}
Một **câu hỏi thống kê** là một câu hỏi mà ta trả lời bằng cách thu thập nhiều câu trả lời, gọi là dữ liệu, và chờ đợi các câu trả lời đó khác nhau. Mỗi câu trả lời là một giá trị dữ liệu.
:::

“Các học sinh lớp mình cao bao nhiêu?” là một câu hỏi thống kê. Chiều cao thay đổi, và ta trả lời câu hỏi bằng chiều cao của tất cả học sinh. “Mai cao bao nhiêu?” không phải là một câu hỏi thống kê. Nó có một câu trả lời, và một lần đo cho ta câu trả lời đó.

Một câu hỏi thống kê hỏi về một nhóm: các học sinh của một lớp, các cây của một công viên hoặc các ngày của một tháng. Câu trả lời của nó là một mô tả về nhóm, không phải một con số. Với số phút đọc sách, Leo có thể nói: “Hầu hết học sinh đọc từ 10 đến 30 phút. Hai bạn không đọc chút nào, và một bạn đọc một tiếng rưỡi.” Trong Chương 3 và Chương 4, ta học cách nói điều này bằng một vài con số.

::: example ex:ask-sort (Phân loại câu hỏi)
Những câu hỏi nào sau đây là câu hỏi thống kê?

1. Các gia đình trong phố mình nuôi bao nhiêu con vật?
2. Một con nhện có bao nhiêu chân?
3. Pin của hãng này dùng được bao lâu?
4. Buổi sáng xe buýt của trường chạy lúc mấy giờ?

Câu 1 và câu 3 là câu hỏi thống kê. Các gia đình nuôi số con vật khác nhau, và hai cục pin cùng hãng dùng được những khoảng thời gian khác nhau. Câu 2 có một câu trả lời, 8. Câu 4 cũng có một câu trả lời: giờ ghi trong lịch chạy xe.
:::

::: example ex:ask-one-answer (Một phản ví dụ: một người, nhiều lần)
“Đêm qua Leo ngủ bao nhiêu giờ?” có một câu trả lời, nên nó không phải là một câu hỏi thống kê. Nhưng “Mỗi đêm Leo ngủ bao nhiêu giờ?” là một câu hỏi thống kê. Leo ngủ những khoảng thời gian khác nhau vào những đêm khác nhau, nên ta trả lời câu hỏi bằng dữ liệu của nhiều đêm. Một câu hỏi thống kê có thể nói về một người, khi nó hỏi về nhiều lần.
:::

## Biến một câu hỏi thành câu hỏi thống kê

Một câu hỏi mà ta muốn trả lời thường quá mơ hồ. “Học sinh trường mình có thích thể thao không?” không có một giá trị dữ liệu rõ ràng. “Thích” nghĩa là “chơi mỗi tuần một lần” hay “xem trên ti vi”? Ta biến một câu hỏi như vậy thành một câu hỏi thống kê, nêu rõ nhóm và giá trị dữ liệu của mỗi thành viên trong nhóm.

::: example ex:ask-make (Một câu hỏi về giấc ngủ)
Kim muốn biết: “Học sinh trường mình có ngủ đủ không?” Hãy biến câu này thành một câu hỏi thống kê.

Bước 1. Nêu nhóm: các học sinh của trường Kim.

Bước 2. Nêu giá trị dữ liệu của mỗi thành viên: số giờ mà học sinh đó đã ngủ đêm qua, làm tròn đến nửa giờ gần nhất.

Bước 3. Viết câu hỏi: “Đêm qua các học sinh trường mình đã ngủ bao nhiêu giờ?”

Bước 4. Kiểm tra rằng các câu trả lời sẽ khác nhau. Đúng vậy: có bạn đi ngủ sớm và có bạn đi ngủ muộn. Vậy đây là một câu hỏi thống kê. Câu trả lời của nó có thể cho Kim biết bao nhiêu học sinh đã ngủ ít hơn 9 giờ.
:::

Một câu hỏi thống kê tốt cũng nói rõ ta đo khi nào và đo như thế nào. “Đêm qua” tốt hơn “thường thường”, vì một học sinh có thể nhớ đêm qua. “Làm tròn đến nửa giờ gần nhất” cho mỗi học sinh biết câu trả lời phải chính xác đến mức nào.

::: pitfall pit:ask-one (Một câu hỏi chỉ có một câu trả lời)
Ben muốn thu thập dữ liệu về lớp mình. Bạn ấy hỏi từng học sinh: “Lớp mình có bao nhiêu học sinh?” Tất cả đều nói 28, trừ một bạn quên đếm chính mình và nói 27. Ben có 28 câu trả lời, nhưng câu hỏi chỉ có một câu trả lời đúng, và Ben có thể tự đếm được. Một câu hỏi thống kê chờ đợi những câu trả lời khác nhau mà đều đúng.
:::

::: check chk:ask-questions
1. “Cây già nhất trong công viên bao nhiêu tuổi?” có phải là một câu hỏi thống kê không? “Các cây trong công viên bao nhiêu tuổi?” thì sao?
2. Leo hỏi: “Thủ đô của nước Pháp là gì?” Vì sao đây không phải là một câu hỏi thống kê?
3. Hãy biến câu “Chuối có đắt không?” thành một câu hỏi thống kê về các cửa hàng trong thị trấn của bạn.
4. Hãy viết một câu hỏi thống kê về một người.
:::
