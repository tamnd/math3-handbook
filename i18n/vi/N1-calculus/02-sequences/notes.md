---
title: Ghi chú
source: content/N1-calculus/02-sequences/notes.md
source_hash: "b92b1b9c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các nhà toán học đã dùng giới hạn suốt hai nghìn năm trước khi định nghĩa nó. Archimedes tìm diện tích của một mảnh parabol bằng một tổng các diện tích nhỏ dần theo hệ số $\tfrac14$. Ông chứng minh kết quả bằng một phép phản chứng kép: diện tích đó không thể lớn hơn và cũng không thể nhỏ hơn $\tfrac43$ diện tích tam giác. Lập luận ấy có logic của một giới hạn, nhưng chưa có tên gọi cho nó. Newton nói về các tỉ số cuối cùng, Leibniz nói về các đại lượng vô cùng bé, và những người phê phán họ, như Berkeley năm 1734, hỏi các đại lượng đó là gì.

Augustin-Louis Cauchy đưa ra câu trả lời dùng được đầu tiên trong cuốn *Cours d'analyse* năm 1821 [@cauchy1821]. Ông định nghĩa giới hạn bằng lời: các giá trị liên tiếp của một biến tiến tới một giá trị cố định, gần bao nhiêu cũng được. Trong các chứng minh, ông dùng bất đẳng thức với các đại lượng nhỏ $\varepsilon$ và $\delta$, cũng là những công cụ mà lý thuyết xấp xỉ thế kỷ mười tám đã dùng để chặn sai số. Grabiner lần theo mạch phát triển này trong [@grabiner1983]. Cauchy không phải lúc nào cũng giữ đúng thứ tự các lượng từ, và một vài định lý của ông sai khi phát biểu như ông viết.

Karl Weierstrass và các học trò của ông ở Berlin, từ những năm 1850, viết định nghĩa bằng lượng từ theo dạng của @def:sequence-limit, không có chuyển động và không có biến nào “tiến tới”. Eduard Heine công bố dạng của Weierstrass năm 1872. Ký hiệu $\lim$ với mũi tên $n \to \infty$ ở dưới được dùng phổ biến từ đầu thế kỷ hai mươi.

## Đi tiếp từ đây

Chương 3 chứng minh một dãy hội tụ mà không cần biết giới hạn của nó: một dãy đơn điệu bị chặn thì hội tụ, và một dãy Cauchy cũng vậy. Chương đó cũng định nghĩa số $e$ là giới hạn của $(1 + 1/n)^n$. Chương 4 coi một chuỗi là dãy các tổng riêng của nó, và @prop:geometric-sequence-limit cho ngay chuỗi hình học. Chương 5 định nghĩa giới hạn của hàm số và liên hệ nó với giới hạn của dãy, và dạng $\varepsilon$ và $\delta$ của tính liên tục đi theo cùng trò chơi như @sec:seq-limit-definition. Trong các tập sau, dải $\lvert a_n - L \rvert < \varepsilon$ trở thành một hình cầu trong không gian mêtric, rồi một lân cận trong không gian tôpô; các chứng minh của chương này chuyển sang gần như nguyên văn.

## Sách khác

[@abbott2015, Chapter 2] trình bày cùng nội dung với nhiều bài tập hay, và mở đầu bằng một câu đố về chuỗi sắp xếp lại. [@spivak2008, Chapter 22] trình bày dãy sau giới hạn của hàm số, với một loạt bài toán dài. [@rudin1976, Chapter 3] phát biểu các kết quả cho không gian mêtric, ngắn gọn và đầy đủ. [@polya1972, Part One] là một tuyển tập các bài toán khó hơn về dãy, và @exr:seq-sine-iteration là một trong số đó.
