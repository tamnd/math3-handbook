---
title: Cách dùng cuốn sách này
source: content/F4-formal-mathematics/00-front/01-f4-how-to-use.md
source_hash: "31e9b15d"
translator: agent
reviewed_by: ""
---

A1 chứng minh rằng một ánh xạ tuyến tính từ một không gian có số chiều 5 lên một không gian có số chiều 3 có hạt nhân với số chiều 2. Chứng minh dài nửa trang, và bạn đã tự kiểm tra từng dòng của nó. Một chứng minh trong một bài báo nghiên cứu có thể dài một trăm trang, và nó dùng đến một nghìn trang của các bài báo khác. Ai kiểm tra tất cả những điều đó? Một trợ lý chứng minh là một chương trình máy tính kiểm tra mọi bước của một chứng minh, cho tới tận các tiên đề. Cuốn sách này dạy bạn phát biểu và chứng minh toán học trong trợ lý chứng minh Lean 4, cùng với thư viện toán học của nó, Mathlib. Ở cuối Phần III, bạn chứng minh định lý hạng và số khuyết của A1 trong Lean, từ các định nghĩa đến bước cuối cùng. @fig:f4-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:f4-chapter-graph {fig=f4-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này trong bốn phần. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Phần III và Phần IV đều bắt đầu từ Phần II, và Phần II bắt đầu từ Phần I.
:::

## Vì sao nên đọc

F1 đã cho bạn cái nhìn đầu tiên về Lean: một mục ngắn ở cuối phần lớn các chương, và toàn bộ Chương 12. Ở đó bạn đã đọc và viết các chứng minh ngắn. Cuốn sách này đi xa hơn theo ba hướng. Nó cho thấy các đối tượng của Lean là gì: hạng thức, kiểu, mệnh đề, kiểu quy nạp, cấu trúc và lớp. Nó cho thấy cách làm việc trong một thư viện có hơn 100 000 định nghĩa và 250 000 định lý. Bạn học cách thư viện được sắp xếp, cách đặt tên trong đó, và cách tìm một bổ đề trong đó. Nó cho thấy một chứng minh hình thức lớn được lập kế hoạch và chia cho nhiều người như thế nào.

Chứng minh hình thức nay đã là một phần của nghiên cứu. Chứng minh của giả thuyết Kepler về cách xếp các quả cầu, định lý bốn màu và một định lý trung tâm của toán học cô đặc đều đã được các trợ lý chứng minh kiểm tra. Mỗi cuốn sách về sau của bộ sách gắn các định lý của nó với các chứng minh Lean, và cuốn sách này dạy bạn đọc và viết các chứng minh đó.

Học xong cuốn sách, bạn có thể:

- cài đặt Lean 4 và Mathlib, đọc trạng thái mục tiêu và các thông báo lỗi, và tìm sự trợ giúp;
- đọc bất kỳ hạng thức, kiểu và mệnh đề nào, và giải thích vì sao một chứng minh là một hạng thức có kiểu là phát biểu của nó;
- định nghĩa các kiểu quy nạp và các hàm bằng đệ quy, và chứng minh các tính chất của chúng bằng quy nạp;
- viết một chứng minh bằng tactic, dưới dạng một hạng thức, hay pha trộn cả hai;
- định nghĩa các cấu trúc và lớp, và theo dõi các lớp của Mathlib từ vị nhóm đến không gian vectơ;
- tìm một bổ đề trong Mathlib theo tên, theo phát biểu hay bằng tìm kiếm theo lời;
- chọn đúng tactic tự động, và nói được nó chứng minh được gì và không chứng minh được gì;
- làm việc với tập hợp, hàm số và thương theo cách Mathlib làm;
- hình thức hóa một chương của A1 từ các định nghĩa đến định lý hạng và số khuyết;
- đọc kế hoạch của một dự án lớn và đóng góp một phần của nó;
- nói được nhân kiểm tra của Lean kiểm tra gì, một chứng minh dùng những tiên đề nào, và các chứng minh Lean của bộ sách được gắn với các cuốn sách như thế nào.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong F1 Chứng minh và A1 Đại số tuyến tính. Sách cũng dành cho người lớn tự học và muốn kiểm tra toán học của mình bằng máy tính. Bạn không cần kinh nghiệm lập trình. Mỗi chương trình trong sách đều ngắn, và cuốn sách giải thích từng dòng ở lần đầu tiên nó xuất hiện.

Bạn cần toàn bộ F1, và nhất là Chương 12. Chương 9 của cuốn sách này cũng dùng Chương 4 đến 6 của A1: không gian vectơ, cơ sở, số chiều và ánh xạ tuyến tính. Hãy làm bài kiểm tra @sec:f4-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục của F1 hay A1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

F7 Lý thuyết kiểu tiếp nối cuốn sách này. Nó trình bày lý thuyết đằng sau Lean: các quy tắc của lý thuyết kiểu, và các chứng minh về các quy tắc đó. Cuốn sách này dùng các quy tắc và không chứng minh điều gì về chúng.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ và một bài toán mà chương giải.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục đưa ra định nghĩa, ví dụ trong Lean và, ở chỗ có phát biểu về toán học, chứng minh. Một khung có tên “Lỗi hay gặp” nêu một lỗi dễ mắc. Một khung có tên “Trong Lean”, ở một vài mục, cho biết tên của một phát biểu trong thư viện Lean của bộ sách và phát biểu đó theo cách Lean đọc.
5. Các chương trình bằng ngôn ngữ Go, trong một vài chương. Mỗi chương trình cho thấy một phần của Lean hoạt động thế nào, ở dạng nhỏ: một bộ kiểm tra kiểu, một cuộc tìm kiếm thực thể, một dạng chuẩn cho đa thức. Các chương trình nằm trong thư mục `examples/F4` của mã nguồn cuốn sách, kèm các bài kiểm thử kiểm tra chúng.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng dẫn tới đâu, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hay kết hợp hai mục. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Phần lớn bài tập được làm trong Lean. Mọi bài tập đều có lời giải hay gợi ý ở cuối chương của nó.

## Mã Lean của cuốn sách này

Lean đã kiểm tra toàn bộ mã Lean trong cuốn sách này. Nó dùng phiên bản Lean và Mathlib mà các chứng minh Lean của bộ sách dùng: Lean 4.36.0 và bản phát hành Mathlib cùng số hiệu. Mỗi mục của một chương là một tệp Lean. Tệp bắt đầu bằng dòng `import Mathlib`, và các khối mã của nó chạy theo thứ tự. Những gì Lean in ra, như một trạng thái mục tiêu hay một thông báo lỗi, được đặt trong một khung xám không có màu, và được chép từ Lean chứ không phải gõ tay.

Lean và Mathlib thay đổi mỗi tháng. Một bổ đề có thể có tên mới, và một tactic có thể trở nên mạnh hơn. Nếu một khối của cuốn sách này lỗi trong một phiên bản mới hơn, thông báo lỗi thường nêu tên thay đổi đó, và Chương 6 chỉ cách tìm tên mới. Để có đúng kết quả của cuốn sách, hãy dùng các phiên bản ở trên. Chương 1 chỉ cách làm.

## Cách đọc

Hãy đọc cuốn sách này với Lean đang mở. Hãy tự gõ từng ví dụ, đừng sao chép. Hãy nhìn trạng thái mục tiêu sau mỗi dòng, và đoán dòng tiếp theo làm gì trước khi chạy nó. Khi một chứng minh thất bại, hãy đọc thông báo lỗi đầu tiên, sửa dòng đó, và chạy lại.

Trước khi đọc một chứng minh trong Lean, hãy viết chứng minh đó trên giấy. Một trợ lý chứng minh kiểm tra một chứng minh, nhưng nó không tìm ra ý tưởng. Sau khi đọc chứng minh Lean, hãy gấp sách lại và viết lại nó.

## Ký hiệu

Mã Lean được in bằng phông chữ có độ rộng cố định, như `Nat.succ_le_iff`. Toán học được in như trong các cuốn khác của bộ sách, như $n + 1 \le m$. Lean dùng cùng các ký hiệu như toán học ở chỗ có thể: `ℕ`, `ℝ`, `∀`, `∃`, `→`, `∧`, `∨`, `¬`, `↔`, `∈`, `⊆`. Chương 1 chỉ cách gõ chúng. Một tham chiếu như “F1, Mục 12.4” chỉ tới một mục trong F1, và “A1, Định lý 6.2” chỉ tới một phát biểu được đánh số trong A1.

## Bốn phần

Phần I, Chương 1 đến 4, trình bày ngôn ngữ: trình soạn thảo và trạng thái mục tiêu, hạng thức và kiểu, mệnh đề như kiểu, kiểu quy nạp, chứng minh bằng tactic và chứng minh bằng hạng thức, cùng cấu trúc và lớp. Phần II, Chương 5 đến 8, chuyển sang thư viện. Nó cho thấy Mathlib được sắp xếp thế nào và cách đặt tên trong đó, cách tìm một bổ đề, các tactic tự động, và tập hợp, hàm số và thương trong Lean. Phần III, Chương 9, hình thức hóa Chương 6 của A1 từ các định nghĩa đến định lý hạng và số khuyết. Phần IV, Chương 10 và 11, nói về các dự án lớn. Nó kể lịch sử của các chứng minh hình thức lớn và các kế hoạch cho phép nhiều người cùng chia nhau một chứng minh. Nó cũng cho thấy các chứng minh Lean của bộ sách được xây dựng và gắn với các cuốn sách như thế nào.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn.

- Để dùng Lean trong toán học của chính bạn: Chương 1 đến 4 và 6 đến 9. Bạn đi tới chứng minh hình thức của định lý hạng và số khuyết.
- Hướng tới F7 Lý thuyết kiểu: Chương 1 đến 4, và Mục 8.6 và 8.7. Sau đó đọc F7.
- Để đọc các chứng minh Lean của các cuốn khác trong bộ sách: Chương 1 và 2, và Chương 11.
- Để đóng góp cho Mathlib hay cho các chứng minh Lean của bộ sách: Chương 1 đến 6, rồi Chương 10 và 11.
