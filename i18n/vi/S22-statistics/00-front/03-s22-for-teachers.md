---
title: Đôi lời gửi giáo viên và phụ huynh
source: content/S22-statistics/00-front/03-s22-for-teachers.md
source_hash: "489f629a"
translator: agent
reviewed_by: ""
---

Cuốn sách này dành cho học sinh lớp 11 và lớp 12, khoảng 16 đến 18 tuổi. Nó đi sau S21. Học sinh đã biết tính xác suất bằng quy tắc nhân và bằng xác suất có điều kiện, và đã biết phân phối nhị thức. Từ S13, các em biết mô tả dữ liệu bằng biểu đồ, số trung bình cộng, số trung vị và các tứ phân vị. Các em chưa gặp ý tưởng rằng một con số tính từ một mẫu cũng là một đại lượng ngẫu nhiên.

## Cuốn sách dạy gì

Cuốn sách xây dựng lối suy luận thống kê qua ba bước: dữ liệu được tạo ra thế nào, một mẫu thay đổi ra sao, và một hiệu ứng phải lớn đến đâu thì ngẫu nhiên không giải thích được nó. Chương 1 bàn về cách thiết kế một nghiên cứu, vì không phép tính nào sửa được dữ liệu từ một mẫu bị lệch hay từ một nghiên cứu không có nhóm đối chứng. Chương 2 đến Chương 5 mô tả một biến: hình dạng, trung tâm, độ phân tán của nó, và đường cong chuẩn như một mô hình cho nhiều phân phối. Chương 6 và Chương 7 mô tả hai biến bằng hệ số tương quan và đường thẳng bình phương tối thiểu. Chương 8 đến Chương 10 là trọng tâm của cuốn sách: phân phối mẫu, khoảng tin cậy và kiểm định ý nghĩa. Chương 11 tập hợp các sai lầm thường gặp.

Khi học xong cuốn sách, học sinh có thể tính và giải thích một khoảng tin cậy cho một tỉ lệ hoặc một số trung bình, kiểm định một giả thuyết đơn giản, và lập rồi đánh giá một đường thẳng bình phương tối thiểu.

## Chứng minh ở trình độ này

Các mệnh đề của cuốn sách có chứng minh đầy đủ, bằng đại số của các tổng trong S20 và xác suất của S21. Chẳng hạn: tổng các độ lệch so với số trung bình bằng 0, hệ số tương quan nằm giữa $-1$ và 1, và đường thẳng bình phương tối thiểu đi qua điểm của các số trung bình. Đường thẳng bình phương tối thiểu được tìm bằng cách đưa về bình phương đầy đủ, không cần giải tích. Công thức của sai số chuẩn của một tỉ lệ mẫu được suy ra từ phân phối nhị thức.

Ba sự kiện được dùng mà không chứng minh, và văn bản nói rõ điều đó mỗi lần: công thức của đường cong chuẩn, việc diện tích dưới nó bằng 1, và định lý giới hạn trung tâm. Chương 9 cũng dùng phân phối t cho các mẫu nhỏ mà không chứng minh. Chứng minh của chúng cần đến giải tích và xác suất của P1. Cuốn sách kiểm tra các sự kiện này bằng bảng số và mô phỏng, để học sinh thấy chúng đúng trước khi dùng.

## Bốn khó khăn thường gặp

### Đọc tương quan thành nguyên nhân

Học sinh thấy một tương quan mạnh và kết luận rằng biến này gây ra biến kia. Chương 1 giải thích vì sao một thí nghiệm ngẫu nhiên hóa là cách đáng tin cậy nhất để cho thấy nguyên nhân, và Chương 6 trở lại vấn đề này với các biến gây nhiễu. Mỗi khi gặp một tương quan, hãy hỏi “còn điều gì khác có thể giải thích việc này?”, và yêu cầu học sinh nêu tên một biến thứ ba.

### Đọc giá trị p thành xác suất để giả thuyết đúng

Một giá trị p bằng 0.03 không nói rằng xác suất để giả thuyết không là đúng bằng 3%. Nó nói rằng, nếu giả thuyết không là đúng, một kết quả ít nhất cũng cực đoan như dữ liệu sẽ xuất hiện khoảng 3 lần trong 100 lần. Chương 10 phát biểu cách đọc đúng trong một câu và yêu cầu học sinh nhắc lại bằng lời của mình. Sự nhầm lẫn này giống sự nhầm lẫn giữa $P(A \mid B)$ và $P(B \mid A)$ trong S21, và Chương 11 chỉ ra mối liên hệ này qua ví dụ xét nghiệm y khoa.

### Một mẫu bị lệch

Học sinh tin vào một mẫu lớn. Nhưng một mẫu lớn bị lệch cho câu trả lời sai với độ chính xác cao. Chương 1 cho thấy điều này qua một cuộc thăm dò nổi tiếng với hơn hai triệu người. Các công thức của Chương 9 và Chương 10 chỉ đúng cho các mẫu ngẫu nhiên, và các câu hỏi “Tự kiểm tra” thường hỏi trước tiên dữ liệu được thu thập thế nào.

### Hai độ lệch chuẩn

Máy tính có hai phím độ lệch chuẩn, với số chia $n$ và $n - 1$. Chương 3 định nghĩa độ lệch chuẩn của một dãy số liệu với số chia $n$, và độ lệch chuẩn mẫu $s$ với số chia $n - 1$ để ước lượng cho một tổng thể. Hãy nói với học sinh rằng với các mẫu lớn, hai con số này gần nhau, và sự lựa chọn chỉ quan trọng với các mẫu nhỏ.

## Cách dùng cuốn sách trên lớp

Mỗi chương có năm hoặc sáu mục, mỗi mục vừa cho hai hoặc ba tiết học. Các câu hỏi “Tự kiểm tra” ở cuối mỗi mục là một phần khởi động ngắn cho tiết học sau. Các bài tập một sao và hai sao là bài luyện tập cho mọi học sinh. Các bài ba sao hợp với một nhóm cùng làm. Các câu hỏi “Cùng trao đổi” ở cuối mỗi chương dùng để thảo luận theo cặp hoặc cả lớp. Mỗi chương kết thúc bằng một dự án nhỏ với dữ liệu thật, mà học sinh có thể trình bày cho người khác.

Thống kê được học tốt nhất với dữ liệu do chính học sinh thu thập. Một lớp có thể đo chiều cao và sải tay của mình cho Chương 2 đến Chương 7, tung đồng xu cho Chương 8, và tổ chức một cuộc thăm dò nhỏ trong trường cho Chương 9 và Chương 10. Một bảng tính làm cho các phép tính nhanh, và các số ngẫu nhiên của nó làm cho việc mô phỏng dễ dàng.
