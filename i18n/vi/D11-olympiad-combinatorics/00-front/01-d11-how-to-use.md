---
title: "Cách dùng cuốn sách này"
source: content/D11-olympiad-combinatorics/00-front/01-d11-how-to-use.md
source_hash: "06e59f65"
translator: agent
reviewed_by: ""
---

Năm số nằm ở các đỉnh của một ngũ giác, và tổng của chúng dương. Chừng nào còn một số $y$ âm, bạn có thể thay nó bằng $-y$ và cộng $y$ vào mỗi số trong hai số kề nó. Quá trình này có buộc phải dừng không? Đây là Bài 3 của Olympic Toán học Quốc tế năm 1986. Không công thức nào của D1 trả lời được câu hỏi này, và không định lý nào của D1 có nó như một trường hợp riêng. Nó cần một ý tưởng: một đại lượng mà mỗi bước đi làm cho nhỏ đi, và không thể nhỏ đi mãi mãi. Cuốn sách này dạy các ý tưởng giải được phần lớn các bài toán loại này, và đưa ra vài trăm bài toán để bạn luyện tập chúng. @fig:d11-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:d11-chapter-graph {fig=d11-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần. Một mũi tên từ một phần tới một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Mọi phần đều bắt đầu từ Phần I. Phần III cũng dùng các lập luận chuồng bồ câu và các phép đếm hai cách của Phần II. Phần IV chỉ cần Phần I.
:::

## Vì sao nên đọc

D1 đã dạy các công cụ của toán rời rạc: đếm, nguyên lý chuồng bồ câu, hệ thức truy hồi, đồ thị và tô màu. Trong D1, một chương dạy một công cụ và các bài tập dùng công cụ đó. Trong một kỳ thi, hay trong nghiên cứu, một bài toán không nói nó cần công cụ nào. Bạn phải tìm ra công cụ, và thường bạn phải tìm trước một câu hỏi mà công cụ đó trả lời được. Cuốn sách này nói về bước đó. Mỗi chương dạy một phương pháp, chẳng hạn một bất biến, một đối tượng cực hạn hay một cách tô màu bàn cờ, và cho thấy nó hoạt động trên các bài toán từ các kỳ thi Olympic khắp thế giới.

Học xong cuốn sách, bạn có thể:

- tấn công một bài toán mới: thử các trường hợp nhỏ, lập bảng, đoán đáp số và chứng minh dự đoán;
- tìm một bất biến chứng tỏ một trạng thái không thể đạt tới, và một đơn biến chứng tỏ một quá trình dừng;
- chọn một đối tượng cực hạn và lập luận từ nó, và thực hiện một phép xuống thang vô hạn;
- chọn các chuồng của một lập luận chuồng bồ câu và hai cách của một phép đếm hai cách;
- chứng minh một đẳng thức bằng một song ánh hay bằng một phép đối hợp;
- tô màu một bàn cờ để một cách lát hay một dãy bước đi trở thành không thể;
- mô hình hóa một bài toán bằng một đồ thị và dùng bậc, đường đi, cặp ghép và các lập luận Ramsey;
- lập luận với bao lồi, đường thẳng quay, điểm nguyên và phép tam giác phân;
- chứng minh một đáp số là tốt nhất, bằng một cận và một ví dụ đạt cận đó;
- giải các trò chơi vô tư bằng định lý Sprague-Grundy, và dùng phép ghép cặp và đánh cắp chiến lược.

## Cuốn sách này dành cho ai

Cuốn sách dành cho hai kiểu bạn đọc. Kiểu thứ nhất là sinh viên năm thứ nhất đại học đã học xong D1 Toán rời rạc và muốn giải bài toán, chứ không chỉ theo dõi chứng minh. Kiểu thứ hai là học sinh phổ thông giỏi đang chuẩn bị cho một kỳ thi Olympic quốc gia hay cho Olympic Toán học Quốc tế. Bạn đọc thứ hai không cần toán đại học: F1 Chứng minh và D1 chỉ dùng đại số phổ thông, và mục “Các lộ trình đọc” bên dưới nêu các chương của F1 và D1 mà cuốn sách này dùng.

Cuốn sách được viết cho người tự học nhưng cũng làm việc với bạn bè, trong một câu lạc bộ, một nhóm học hay một trại huấn luyện. Học giải toán tốt nhất là trong một nhóm. Một người tìm ra ý tưởng đầu tiên, người khác tìm ra lỗi trong đó, và người thứ ba tìm ra cách sửa. Mỗi chương kết thúc bằng các bài toán để thảo luận, và các lời giải được viết sao cho bạn có thể giải thích chúng cho người khác.

Bạn cần F1 và các phần của D1 mà các lộ trình đọc nêu tên. Hãy làm bài kiểm tra @sec:d11-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của F1 hay D1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của F1 và D1 mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một bài toán có lời giải. Sau đó nó gọi tên phương pháp, phát biểu phương pháp thành một định lý khi có thể, và đưa ra thêm các bài toán theo độ khó tăng dần. Lời giải của một bài toán mẫu trước hết cho thấy quá trình tìm kiếm: ta đã thử gì, vì sao nó thất bại, và ý tưởng đến từ đâu. Sau đó nó đưa ra chứng minh, đầy đủ và được viết như bạn sẽ viết trong một kỳ thi.
5. Thuật toán. Một số mục đưa ra một chương trình viết bằng ngôn ngữ Go, để tính các trường hợp nhỏ, kiểm tra một dự đoán, hay chơi một trò chơi. Các chương trình nằm trong thư mục `examples/D11` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng.
6. Các khung có tên “Trong Lean”. Một số định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Bạn có thể bỏ qua các khung này. F1 dạy cách đọc chúng, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng và của các bài toán, và nơi các phương pháp đi tới trong toán học về sau.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một phương pháp. Hai sao (★★) cần chọn phương pháp. Ba sao (★★★) cần một ý tưởng, và nhiều bài là bài toán từ các kỳ thi Olympic quốc gia. Bốn sao (★★★★) là các bài khó, phần lớn lấy từ Olympic Toán học Quốc tế hay từ các bài báo nơi một phương pháp ra đời, và mỗi bài nêu tên nguồn của nó. Mỗi bài tập có gợi ý hoặc lời giải ở cuối chương của nó.

## Cách làm một bài toán

Đừng đọc lời giải trước khi bạn đã làm bài toán. Một kế hoạch tốt cho một bài toán hai hay ba sao là như sau.

1. Làm bài ít nhất 20 phút. Thử các trường hợp nhỏ, vẽ hình, và ghi lại những gì bạn tìm thấy, kể cả khi nó không dẫn tới đâu.
2. Nếu bạn học cùng bạn bè, hãy so sánh những gì mỗi người đã thử trước khi đọc bất cứ thứ gì. Hai lần thử thất bại thường chứa một cách làm được ở giữa chúng.
3. Đọc gợi ý, nếu có, và làm thêm 20 phút nữa.
4. Đọc lời giải. Sau đó gấp sách lại và viết lời giải bằng lời của chính bạn.
5. Tự hỏi ý tưởng là gì, và nó còn có thể dùng được ở đâu. Phần ghi chú của mỗi chương giúp bạn trả lời câu hỏi này.

Một bài toán bạn giải được sau một giờ dạy bạn nhiều hơn mười bài toán mà bạn chỉ đọc lời giải.

## Các bài toán và nguồn của chúng

Phần lớn các bài toán trong cuốn sách này đến từ các kỳ thi. Một bài toán từ một kỳ thi nêu tên kỳ thi, năm và số thứ tự của bài, như “IMO 1986, Bài 3”, và danh mục tài liệu tham khảo cho biết một nơi in đề bài gốc. Đôi khi chúng tôi thay đổi lời của một đề bài, nhưng không bao giờ thay đổi nội dung toán học của nó. Mọi lời giải trong cuốn sách này là của chúng tôi. Một bài toán không có nguồn là bài toán của cuốn sách này, hoặc một bài tập quen thuộc không rõ nguồn đầu tiên.

## Ký hiệu

Cuốn sách dùng ký hiệu của F1 và D1. Tập $\{1, 2, \dots, n\}$ là $[n]$, và $\binom{n}{k}$ là một hệ số nhị thức. Một đồ thị có tập đỉnh $V$ và tập cạnh $E$, và $\deg(v)$ là bậc của đỉnh $v$. Một tham chiếu như “D1, Mục 4.2” chỉ đến một mục của D1. Chương 12 đưa vào ký hiệu của trò chơi: tổng Nim $a \oplus b$, số bị loại trừ nhỏ nhất $\operatorname{mex}$, và giá trị Grundy $\mathcal{G}(x)$ của một trạng thái $x$.

## Bốn phần

Phần I, Chương 1 đến 4, đưa ra các cách suy nghĩ: cách bắt đầu một bài toán, bất biến, đơn biến và nguyên lý cực hạn. Phần II, Chương 5 đến 7, đưa ra các lập luận đếm: nguyên lý chuồng bồ câu với đầy đủ sức mạnh, đếm bằng hai cách với ma trận liên thuộc, và song ánh. Phần III, Chương 8 đến 10, áp dụng các ý tưởng này cho ba loại cấu trúc: bàn cờ và các cách tô màu của chúng, đồ thị, và các tập hữu hạn điểm trong mặt phẳng. Phần IV, Chương 11 và 12, nói về xây dựng và chơi: các cách xây dựng chứng tỏ một cận là chặt, và trò chơi, với định lý Sprague-Grundy là kết quả chính của cuốn sách.

## Các lộ trình đọc

- Một học sinh phổ thông giỏi. Đọc F1 Chương 1 đến 3 (logic và chứng minh), 7 (quy nạp), 8 và 9 (số nguyên và đồng dư) và 10 (tập hữu hạn và tập đếm được, với nguyên lý chuồng bồ câu). Sau đó đọc D1 Chương 1 đến 6 (đếm, hệ số nhị thức, nguyên lý chuồng bồ câu, bao hàm và loại trừ, hệ thức truy hồi) và 9 đến 15 (đồ thị, cây, cặp ghép, tô màu, lý thuyết Ramsey và xác suất hữu hạn). Sau đó đọc cuốn sách này theo thứ tự. Không chương nào trong số này cần giải tích hay đại số tuyến tính.
- Một sinh viên đã học xong D1. Đọc cuốn sách này theo thứ tự. Bạn có thể đọc nhanh Chương 1, nhưng hãy làm các bài tập của nó.
- Một trại huấn luyện một tuần. Đọc Chương 2, 3, 4, 8 và 12, mỗi ngày một chương, và dùng các bài tập hai sao và ba sao làm bộ bài luyện.
- Sau cuốn sách này. T1 Lý thuyết số sơ cấp đưa ra lý thuyết số của các kỳ thi Olympic, và G24 Hình học Olympic đưa ra phần hình học. D2 Tổ hợp và D3 Lý thuyết đồ thị tiếp nối Phần II và III ở trình độ năm thứ hai, và D4 Phương pháp xác suất tiếp nối các lập luận đếm của Chương 6.
