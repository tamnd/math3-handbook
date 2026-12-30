---
title: Cách dùng cuốn sách này
source: content/S21-counting-and-probability/00-front/01-s21-how-to-use.md
source_hash: "93239b09"
translator: agent
reviewed_by: ""
---

Có bao nhiêu mật khẩu gồm tám ký tự? Mười người khách có bao nhiêu cách ngồi quanh một cái bàn? Một xét nghiệm cho một bệnh hiếm cho kết quả dương tính. Khả năng bạn mắc bệnh đó là bao nhiêu? Hai câu hỏi đầu hỏi “bao nhiêu”, còn câu hỏi thứ ba hỏi “khả năng bao nhiêu”. Cuốn sách này trả lời cả hai loại câu hỏi, và cho thấy chúng liên quan chặt chẽ với nhau.

Ở S13, bạn đã gặp xác suất như một số từ 0 đến 1. Bạn đã đếm các kết quả khi gieo một con xúc xắc hay tung hai đồng xu, đã vẽ sơ đồ cây và bảng, và đã tìm giá trị kỳ vọng của một trò chơi. Ở đó các kết quả không nhiều, và bạn có thể liệt kê hết. Trong cuốn sách này, các kết quả quá nhiều để liệt kê. Một bộ năm lá bài rút từ cỗ bài 52 lá là một trong 2 598 960 bộ. Vì vậy ta học cách đếm mà không cần liệt kê, rồi dùng các số đếm được để tìm xác suất.

## Bạn làm được gì khi học xong

Khi học xong cuốn sách, bạn quyết định được thứ tự có quan trọng hay không, và đếm được các cách sắp xếp và các cách chọn đồ vật. Bạn tính được những số như $\binom{52}{5}$ và dùng được tam giác Pascal. Bạn khai triển được $(a + b)^n$ với mọi $n$ bằng định lý nhị thức. Bạn đếm được các trường hợp mà bạn không muốn, và đếm được hợp của các tập hợp có phần chung. Bạn tính được xác suất của một biến cố, xác suất của một biến cố khi đã biết một biến cố khác, và xác suất để một kết quả xét nghiệm dương tính là đúng. Bạn tìm được giá trị kỳ vọng và độ phân tán của một số ngẫu nhiên, và xác suất có $k$ lần thành công trong $n$ phép thử.

## Con đường qua cuốn sách

Mười hai chương chia thành ba nhóm.

1. Phép đếm. Chương 1 đưa ra hai quy tắc của mọi phép đếm: nhân khi “và sau đó”, cộng khi “hoặc”. Chương 2 đếm các cách xếp thành hàng và xếp quanh vòng tròn, và giới thiệu $n!$. Chương 3 đếm các cách chọn, khi thứ tự không quan trọng, bằng các hệ số nhị thức $\binom{n}{k}$.
2. Các quy luật trong các số đếm. Chương 4 đặt các hệ số nhị thức vào tam giác Pascal và chứng minh các quy luật của nó. Chương 5 chứng minh định lý nhị thức. Chương 6 đếm phần bù của một tập hợp, và đếm một hợp bằng nguyên lý bao hàm và loại trừ.
3. Xác suất. Chương 7 dùng phép đếm để tìm xác suất khi mọi kết quả đồng khả năng. Chương 8 định nghĩa xác suất có điều kiện, và Chương 9 định nghĩa các biến cố độc lập. Chương 10 đảo chiều một xác suất có điều kiện bằng công thức Bayes, và giải thích bài toán xét nghiệm y tế. Chương 11 gán một số cho mỗi kết quả, và tìm giá trị kỳ vọng và phương sai của nó. Chương 12 đếm số lần thành công trong các phép thử lặp lại bằng phân phối nhị thức.

Hãy đọc các chương theo thứ tự này. Trong các chương về xác suất, chỉ Chương 12 cần đến Chương 4 và Chương 5. Ở Chương 6, có một chứng minh dùng định lý nhị thức của Chương 5: chứng minh quy tắc cho một số bất kỳ các tập hợp. Vì vậy một bạn đọc vội có thể đọc Chương 1, 2, 3, 6 và 7 trước và bỏ qua chứng minh này. Hãy quay lại chứng minh đó, và Chương 4 và 5, trước khi đọc Chương 12.

## Một chương gồm những gì

Chương nào cũng có cùng các phần.

1. Một câu hỏi và một hình. Chương sẽ trả lời câu hỏi đó.
2. Một ghi chú cho giáo viên, rồi mục tiêu của chương và danh sách những gì bạn cần từ các chương và các cuốn sách trước.
3. Các mục. Mỗi mục bắt đầu bằng một ví dụ, rồi đưa ra một định nghĩa, các phát biểu và chứng minh của chúng, và các ví dụ có lời giải. Ở cuối mỗi mục, hãy làm các câu hỏi “Tự kiểm tra” trước khi đọc tiếp. Đáp án của chúng ở cuối chương.
4. Các khung có tên “Lỗi hay gặp”. Mỗi khung nêu một lỗi mà nhiều học sinh mắc phải. Khi đã biết lỗi đó, bạn có thể đề phòng nó.
5. Ghi chú. Chúng kể lịch sử của các ý tưởng, và cho biết các ý tưởng đó đi đến đâu trong các cuốn sách sau.
6. Một bản tóm tắt, và một bảng các ký hiệu mới.
7. Bài tập. Một sao ★ chỉ một bài tập thông thường, và hai sao ★★ chỉ một bài tập cần suy nghĩ một chút. Ba sao ★★★ chỉ một bài toán cần một ý tưởng. Bốn sao ★★★★ chỉ một bài thử thách, thường lấy từ một kỳ thi hoặc một cuốn sách kinh điển. Lời giải của mọi bài tập ở cuối cuốn sách, và các bài ★★★ và ★★★★ có một gợi ý trước lời giải.
8. Cùng trao đổi. Đây là những câu hỏi để trao đổi với một người bạn hoặc trong lớp, và một dự án nhỏ.

## Chứng minh

Mỗi phát biểu trong cuốn sách này đều có chứng minh. Nhiều chứng minh trong phép đếm thuộc cùng một kiểu: ta đếm cùng một tập hợp theo hai cách, và hai kết quả phải bằng nhau. Các chứng minh khác ghép các phần tử của một tập hợp với các phần tử của một tập hợp khác, mỗi phần tử với đúng một phần tử, để hai tập hợp có cùng số phần tử. Một phép ghép tốt kiểu này thường biến một phép đếm khó thành một phép đếm dễ. Một số chứng minh dùng quy nạp theo $n$, như ở S20.

Trong xác suất, một ví dụ nhỏ có thể đánh lừa bạn. Một phép đếm cho 3 trường hợp có thể trông đúng mà lại sai với 4 trường hợp. Vì vậy hãy thử mỗi công thức trên một trường hợp mà bạn liệt kê được bằng tay, và chỉ tin nó sau khi có chứng minh.

## Những thứ cần có bên cạnh

- Giấy và bút chì.
- Một máy tính cầm tay. Các số trong phép đếm tăng rất nhanh: $20!$ có 19 chữ số. Nhiều máy tính tính trực tiếp được $n!$ và $\binom{n}{k}$. Cuốn sách cũng chỉ cách làm cùng phép tính đó bằng tay.
- Hai con xúc xắc, vài đồng xu và một cỗ bài tây 52 lá, để làm thí nghiệm. Một cỗ bài có 4 chất (cơ, rô, nhép, bích), mỗi chất 13 lá (một lá át, các lá số từ 2 đến 10, một lá bồi, một lá đầm và một lá già).

## Trước khi bắt đầu

Hãy làm bài kiểm tra “Bạn đã sẵn sàng chưa?” ở các trang tiếp theo. Nó cho bạn biết cần xem lại những phần nào của các cuốn sách trước.

## Ở cuối cuốn sách

Ở cuối cuốn sách có một bài kiểm tra cột mốc, dài bằng bài kiểm tra “Bạn đã sẵn sàng chưa?”, kèm đáp án. Nếu bạn vượt qua bài kiểm tra cột mốc, bạn đã sẵn sàng cho S22 Thống kê và S24 Tiền giải tích. Phép đếm của cuốn sách này sẽ trở lại trong mọi nội dung sau này về xác suất.
