---
title: Cách dùng cuốn sách này
source: content/S23-vectors-and-complex-numbers/00-front/01-s23-how-to-use.md
source_hash: "d8dc42bd"
translator: agent
reviewed_by: ""
---

Một chiếc thuyền hướng thẳng sang bờ bên kia của một con sông với tốc độ 4 km/h, và dòng nước đẩy nó xuôi dòng với tốc độ 3 km/h. Thuyền cập bờ ở đâu, và nó đi nhanh bao nhiêu? Hãy nhân mọi điểm của một tam giác với số $1 + i$. Tam giác thay đổi thế nào? Câu hỏi thứ nhất nói về những mũi tên cộng được với nhau, còn câu hỏi thứ hai nói về những số có bình phương có thể âm. Cuốn sách này cho thấy hai câu hỏi có chung một câu trả lời: các điểm của mặt phẳng có thể cộng với nhau như mũi tên và nhân với nhau như số.

## Vì sao nên đọc

Lực, vận tốc và các phép dịch chuyển trong mặt phẳng là những mũi tên cộng được với nhau. Số phức làm cho mọi phương trình đa thức đều giải được, và biến một phép quay thành một phép nhân. Cả hai là những công cụ đầu tiên của vật lý và kỹ thuật.

Khi học xong cuốn sách, bạn tính toán được với vectơ trong mặt phẳng và trong không gian. Bạn dùng được tích vô hướng để tìm độ dài và góc, và bạn viết được phương trình của đường thẳng và mặt phẳng. Bạn tính toán được với số phức ở dạng $a + bi$ và ở dạng lượng giác, và bạn tìm được mọi căn bậc $n$ của một số phức bất kỳ bằng công thức De Moivre. Chương 11 phát biểu định lý cơ bản của đại số, nói rằng mọi đa thức đều có nghiệm trong tập số phức, và dùng hình vẽ để cho thấy vì sao định lý đúng.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học sinh lớp 11 và lớp 12, và cho người lớn học lại toán và muốn đi tới toán học đại học. Cuốn sách cũng dành cho những học sinh sẽ học vật lý, kỹ thuật hay tin học, nơi vectơ và số phức được dùng hằng ngày.

Bạn cần phần lượng giác của S19 *Lượng giác*, và dãy số, tổng và chứng minh quy nạp của S20 *Dãy số và chuỗi*. Bạn cũng cần tọa độ, định lý Pythagore, phương trình đường thẳng, công thức nghiệm của phương trình bậc hai và đại số đa thức từ các cuốn sách trước. Trước hết, hãy làm bài kiểm tra @sec:s23-are-you-ready ở những trang tiếp theo. Bài này mất khoảng 20 phút. Mỗi đáp án ghi tên chương của một cuốn sách trước dạy kỹ năng đó, nên một câu làm sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương gồm những gì

Chương nào cũng có cùng các phần.

1. Một bài toán hoặc một câu chuyện lịch sử mà chương sẽ giải hoặc giải thích.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và các sự kiện từ các cuốn sách trước mà chương dùng đến.
4. Một ghi chú cho giáo viên. Bạn cũng có thể đọc. Ghi chú nói chương tập trung vào đâu, và nêu những lỗi hay gặp nhất trong các bài kiểm tra.
5. Các mục. Mỗi mục đưa ra định nghĩa, ví dụ, và định lý kèm chứng minh. Một chứng minh trong cuốn sách này là đầy đủ, trừ khi sách nói khác. Hãy đọc từng chứng minh với cây bút chì, và điền vào những bước mà sách viết gọn.
6. Các khung có tên “Lỗi hay gặp”. Đó là một lỗi mà nhiều học sinh mắc phải, chẳng hạn $\sqrt{-4} \cdot \sqrt{-9} = \sqrt{36}$. Mỗi khung chỉ ra lỗi và cách tránh nó.
7. Các khung có tên “Trong Lean”. Các định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Khung này ghi tên của định lý trong Lean và phát biểu của nó dưới dạng mà Lean đọc. Bạn có thể bỏ qua các khung này, nhưng chúng cho bạn biết mỗi định lý đều đã được kiểm tra.
8. “Tự kiểm tra” ở cuối mỗi mục: những câu hỏi ngắn có đáp án ở cuối chương. Hãy làm chúng trước khi đọc tiếp.
9. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và những cuốn sách khác.
10. Tóm tắt, cùng danh sách các ký hiệu mới.
11. Bài tập theo một chiếc thang bốn bậc. Một sao (★) là dùng trực tiếp một mục. Hai sao (★★) cần chọn cách làm hoặc dùng hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là những bài khó hơn, một số lấy từ các cuốn sách kinh điển. Mọi bài tập đều có đáp số hoặc lời giải đầy đủ ở cuối chương của nó, chỉ trừ một số bài bốn sao chỉ có gợi ý.
12. “Cùng thảo luận”: những câu hỏi để bàn trong nhóm, một ý để giải thích cho người khác, và một dự án nhỏ.

## Cách đọc

Hãy vẽ một hình cho mỗi phép tính với vectơ và cho mỗi số phức. Một vectơ là một mũi tên, và một số phức là một điểm. Hầu hết các lỗi về dấu, về góc và về góc phần tư lộ ra ngay trên hình vẽ. Giấy kẻ ô vuông, thước kẻ và thước đo góc có ích trong các chương đầu.

Máy tính cầm tay hay máy vi tính có ích để kiểm tra các con số, và để vẽ các căn của đơn vị và các đa giác đều của Chương 10. Hãy tự tay làm phần đại số. Mỗi chương cho đáp số chính xác, như $\sqrt{2}$ và $\frac{\pi}{4}$, và dạng chính xác thường cho thấy ý tưởng mà một số thập phân che đi.

## Hai nửa của cuốn sách

Các chương 1 đến 5 nói về vectơ. Chương 1 cộng các mũi tên, Chương 2 cho chúng tọa độ, và Chương 3 đưa ra tích vô hướng và góc. Chương 4 viết đường thẳng dưới dạng vectơ, và Chương 5 đưa vectơ vào không gian. Các chương 6 đến 11 nói về số phức. Chương 6 đưa vào số $i$ với $i^2 = -1$, Chương 7 đưa vào mặt phẳng phức, và Chương 8 đưa vào dạng lượng giác. Chương 9 đưa ra công thức De Moivre, Chương 10 đưa ra các căn của đơn vị, và Chương 11 đưa ra định lý cơ bản của đại số.

Chương 6 không dùng vectơ của các chương 1 đến 5. Vì vậy bạn có thể đọc hai nửa theo thứ tự nào cũng được. Chương 7 nối hai nửa lại: ở đó số phức trở thành các điểm của mặt phẳng, và tổng của chúng trở thành tổng của các vectơ.

## Ở cuối sách

Ở cuối sách có @sec:s23-milestone-check, cùng cỡ với bài kiểm tra “Bạn đã sẵn sàng chưa?”. Đáp án của cả hai bài nằm trong @sec:s23-answers. Nếu bạn qua được bài kiểm tra cuối sách, bạn đã sẵn sàng cho S24 *Tiền giải tích*, cuốn sách cuối cùng của giá sách phổ thông.
