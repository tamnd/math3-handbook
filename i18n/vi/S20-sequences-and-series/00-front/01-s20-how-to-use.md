---
title: "Cách dùng cuốn sách này"
source: content/S20-sequences-and-series/00-front/01-s20-how-to-use.md
source_hash: "af9b28f2"
translator: agent
reviewed_by: ""
---

Hôm nay bỏ 1 đồng xu vào một chiếc hộp, ngày mai bỏ 2 đồng, ngày kia bỏ 3 đồng, và cứ thế trong 100 ngày. Cuối cùng trong hộp có bao nhiêu đồng xu? Bây giờ bắt đầu lại với 1 đồng xu, và mỗi ngày bỏ vào gấp đôi ngày trước. Khi nào trong hộp có một triệu đồng xu? Những danh sách số theo một quy tắc được gọi là dãy số, và tổng của chúng được gọi là chuỗi. Các kế hoạch tiết kiệm, các khoản vay, những chồng đạn pháo xếp hình chóp và sự tăng dân số đều tuân theo chúng.

## Hai loại tổng

Cuốn sách cộng các số theo hai cách. Loại tổng thứ nhất có một số hữu hạn số hạng, như $1 + 2 + \dots + 100$, và bạn học cách tìm nó bằng một công thức ngắn thay cho 99 phép cộng. Loại tổng thứ hai không bao giờ kết thúc, như $\frac12 + \frac14 + \frac18 + \dots$. Vô số số có thể cộng lại thành một số hữu hạn được không? @fig:s20-front-sums cho thấy một câu trả lời cho mỗi câu hỏi.

::: figure fig:s20-front-sums {fig=s20-front-sums width=0.95}
Hai câu hỏi của cuốn sách. (a) Các chấm của $1 + 2 + 3 + 4 + 5$ và một bản sao của chúng được xoay ngược lại lấp đầy một hình chữ nhật 5 hàng và 6 cột, nên tổng là $\frac{5 \cdot 6}{2} = 15$. (b) Một hình vuông được cắt làm đôi, phần còn lại lại được cắt làm đôi, và cứ thế. Các mảnh $\frac12, \frac14, \frac18, \dots$ lấp đầy hình vuông ngày càng nhiều, và không bao giờ vượt quá hình vuông.
:::

## Con đường qua cuốn sách

Mười một chương tạo thành bốn nhóm. Hãy đọc chúng theo thứ tự này, vì mỗi chương dùng các chương trước nó.

1. Dãy số với bước cố định. Chương 1 tìm quy tắc của một mẫu hình số. Chương 2 nghiên cứu các dãy số cộng thêm cùng một số ở mỗi bước, và Chương 3 cộng các số hạng của chúng, như cậu bé Gauss đã làm.
2. Dãy số với thừa số cố định. Chương 4 nghiên cứu các dãy số nhân với cùng một số ở mỗi bước. Chương 5 cộng các số hạng của chúng và dùng tổng đó cho tiết kiệm và vay nợ.
3. Công cụ. Chương 6 viết các tổng dài dưới dạng ngắn gọn với ký hiệu $\sum$. Chương 7 định nghĩa một dãy số bằng bước đi từ một số hạng sang số hạng tiếp theo, như các số Fibonacci. Chương 8 chứng minh một mệnh đề cho mọi số tự nhiên $n$ bằng quy nạp, và Chương 9 dùng quy nạp cho tổng các bình phương và tổng các lập phương.
4. Tổng vô hạn. Chương 10 hỏi khi nào một tổng vô hạn có giá trị, và Chương 11 tìm giá trị của mọi chuỗi cấp số nhân vô hạn có giá trị.

## Một chương gồm những gì

Mỗi chương bắt đầu bằng một câu hỏi và một hình vẽ, và chương sẽ trả lời câu hỏi đó. Tiếp theo là một ghi chú cho giáo viên, các mục tiêu, và danh sách những gì bạn cần từ các cuốn sách trước. Mỗi mục dạy một ý, với các ví dụ, định nghĩa, mệnh đề và chứng minh của chúng. Một khung “Lỗi hay gặp” chỉ ra một lỗi mà nhiều học sinh mắc phải. Ở cuối mỗi mục, hãy thử làm các câu hỏi trong “Tự kiểm tra” trước khi đọc tiếp. Đáp án của chúng ở cuối chương. Các ghi chú sau phần bài tập kể lịch sử của các ý tưởng, và các ý tưởng đó đi tới đâu trong những cuốn sách sau.

Các bài tập có sao. Một sao ★ là một bài tập thường gặp, hai sao ★★ là một bài tập cần suy nghĩ một chút, và ba sao ★★★ là một bài toán cần một ý tưởng. Lời giải của các bài ★ và ★★ ở cuối sách, và các bài ★★★ có gợi ý. Phần bài tập kết thúc bằng “Cùng trao đổi”: những câu hỏi để bàn với một người bạn hay trong lớp, và một dự án nhỏ.

## Chứng minh

Trong cuốn sách này, mỗi mệnh đề đều đi kèm một chứng minh. Một bảng số có thể gợi ý một quy tắc, nhưng không thể chứng minh nó: Chương 8 đưa ra một quy tắc đúng với $n = 1, 2, \dots, 39$ và sai với $n = 40$. Từ Chương 8 trở đi, phần lớn các chứng minh là chứng minh bằng quy nạp. Khi giải một bài tập, hãy viết cả các lý do của bạn.

## Máy tính cầm tay

Bạn cần một máy tính cầm tay có các phím $x^y$ và $\log$ cho Chương 4, 5 và 11. Hãy dùng nó để kiểm tra đáp số và để tính với số liệu thật, chẳng hạn các khoản trả của một khoản vay. Phần lớn đáp số trong cuốn sách này là chính xác, chẳng hạn $\frac{3^{11} - 1}{2}$, và một công thức cho biết nhiều hơn giá trị thập phân của nó.

## Trước khi bắt đầu

Hãy làm bài kiểm tra “Bạn đã sẵn sàng chưa?” ở những trang tiếp theo. Bài này cho bạn biết bạn cần đọc lại những phần nào của các cuốn sách trước. Ở cuối sách có @sec:s20-milestone-check, với đáp án trong @sec:s20-answers. Nếu bạn vượt qua bài kiểm tra này, bạn đã sẵn sàng cho S21 Đếm và xác suất và cho S23 Vectơ và số phức.
