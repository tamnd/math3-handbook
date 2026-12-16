---
title: Ghi chú
source: content/S21-counting-and-probability/07-equally-likely/notes.md
source_hash: "18e1974b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Girolamo Cardano (1501 đến 1576) kiếm tiền nhờ chơi bài, xúc xắc và cờ vua, và ông viết một cuốn sách về các trò chơi may rủi, Liber de ludo aleae. Có lẽ ông hoàn thành nó vào năm 1563, nhưng nó chỉ được xuất bản năm 1663, rất lâu sau khi ông mất. Đây là nghiên cứu đầu tiên được biết đến về việc gieo xúc xắc dựa trên các nguyên lý toán học [@oconnor1998].

Lý thuyết xác suất như một phần của toán học thường được tính từ năm 1654. Mùa hè năm đó, Blaise Pascal và Pierre de Fermat trao đổi năm lá thư về hai câu hỏi may rủi [@oconnor1996p; @oconnor2002f]. Câu hỏi thứ nhất là một ván cược vào hai mặt 6 khi gieo xúc xắc, và câu hỏi thứ hai là cách chia công bằng tiền cược của một ván chơi chưa kết thúc. Chương 9 quay lại với ván cược vào hai mặt 6.

Pierre-Simon Laplace viết quy tắc $P(A) = \frac{|A|}{|\Omega|}$ bằng lời: xác suất của một biến cố là số trường hợp thuận lợi chia cho số tất cả các trường hợp có thể, nếu các trường hợp đó có khả năng như nhau. Ông đưa ra quy tắc này trong cuốn Théorie analytique des probabilités năm 1812, và cho bạn đọc phổ thông trong cuốn Essai philosophique sur les probabilités năm 1814 [@laplace1812; @laplace1814]. Cụm từ “có khả năng như nhau” cho thấy điểm yếu của quy tắc, chính là câu hỏi của @sec:eql-model: làm sao ta biết rằng các trường hợp có khả năng như nhau?

Năm 1933, Andrey Kolmogorov lấy các quy tắc của @thm:eql-model-rules làm điểm xuất phát [@kolmogorov1933]. Một xác suất là một cách gán số cho các biến cố bất kỳ tuân theo các quy tắc này, và các kết quả đồng khả năng chỉ là một ví dụ. Đây là nền tảng của lý thuyết ngày nay.

Bài toán ngày sinh nhật là một ví dụ quen thuộc trong các khóa học nhập môn. Feller tính xác suất trùng ngày sinh nhật bằng phần bù, như trong @thm:eql-birthday [@feller1968]. Mosteller đưa ra bài toán ngày sinh nhật và cả câu hỏi của @exr:eql-your-birthday, với đáp số 253 [@mosteller1965].

## Đi tiếp đến đâu

Chương 8 hỏi một xác suất thay đổi như thế nào khi ta biết rằng một biến cố đã xảy ra. Chương 9 định nghĩa các biến cố độc lập, làm cho ý tưởng hai con xúc xắc của chương này “không ảnh hưởng đến nhau” trở nên chính xác. Chương 10 đảo ngược các xác suất có điều kiện bằng công thức Bayes, Chương 11 gắn các số vào các kết quả dưới dạng biến ngẫu nhiên, và Chương 12 đếm số lần thành công trong các phép thử lặp lại. P1 Xác suất cho phép các không gian mẫu có vô hạn kết quả, ở đó quy tắc đếm $\frac{|A|}{|\Omega|}$ không còn dùng được, và giữ các quy tắc của @thm:eql-model-rules làm tiên đề.

## Các sách khác

Patrick [@patrick2007] có nhiều bài toán thi về xác suất bằng phép đếm, ở trình độ của chương này. Grinstead và Snell [@grinstead1997] là một khóa học nhập môn miễn phí với các mô phỏng và lịch sử. Blitzstein và Hwang [@blitzstein2019] bắt đầu với quy tắc đếm của chương này và bài toán ngày sinh nhật, và họ giải thích tại sao việc chọn không gian mẫu là quan trọng.
