---
title: "Đơn biến"
source: content/D11-olympiad-combinatorics/03-monovariants/index.md
source_hash: "74417ea8"
translator: agent
reviewed_by: ""
---

Năm số nguyên nằm ở các đỉnh của một ngũ giác, và tổng của chúng dương. Chừng nào một trong các số đó, chẳng hạn $y$, còn âm, ta có thể cộng $y$ vào hai số kề với nó và thay $y$ bằng $-y$. Đây là Bài 3 của Olympic Toán học Quốc tế năm 1986, và nó hỏi một câu: quá trình có phải dừng không? @fig:mono-opening cho thấy một lần chạy bốn bước kết thúc khi không còn số âm nào.

::: figure fig:mono-opening {fig=d11-mono-opening}
Quá trình ngũ giác của IMO 1986, Bài 3, từ $2, -3, 4, -1, 1$. Mỗi bước tác động tại số âm được tô màu. Dưới mỗi ngũ giác là giá trị của một đại lượng $f$ giảm ở mọi bước: 42, 24, 18, 12 và 6.
:::

Thử vài điểm xuất phát không chứng minh được gì, vì ta không thể thử hết. Các số dưới các ngũ giác chỉ tới một chứng minh. Chúng đến từ một đại lượng $f$ là một số tự nhiên, không bao giờ âm và giảm ở mọi bước. Một số tự nhiên giảm ở mọi bước không thể giảm mãi mãi, nên quá trình dừng. Một đại lượng chỉ thay đổi theo một chiều là một đơn biến, và chương này nói về các đơn biến.

Một bất biến của Chương 2 cho ta biết một quá trình không thể đi tới đâu. Một đơn biến cho ta biết một quá trình không thể tiếp diễn mãi mãi, và nó cũng có thể cho ta biết quá trình kéo dài bao lâu và kết thúc ở đâu. Mục 1 đưa ra định nghĩa và một ví dụ đầu tiên, một bảng số mà ta đổi dấu. Mục 2 chứng minh rằng một số tự nhiên giảm dần phải dừng, và giải quyết bài toán ngũ giác. Mục 3 dùng một trọng số trên các ô của một bàn cờ, xây dựng từ tỉ số vàng, để chặn một đội quân lính. Mục 4 cho đơn biến là một danh sách số, so sánh như trong từ điển. Các Mục 5 và 6 hỏi một quá trình thực hiện bao nhiêu bước và kết thúc ở đâu, với hai bài toán Olympic về đồng xu, từ năm 2019 và 2022.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra một đơn biến, và phân biệt nó với một bất biến;
- chứng minh rằng một quá trình dừng, bằng một đơn biến có giá trị là các số tự nhiên;
- xây dựng một trọng số trên các vị trí của một trò chơi mà không nước đi nào làm tăng được, như với những người lính của Conway;
- so sánh các danh sách số theo thứ tự từ điển, và dùng một danh sách làm đơn biến;
- chặn số bước của một quá trình bằng miền giá trị của một đơn biến, và tìm số bước trung bình trong bài toán đồng xu của IMO 2019;
- tìm các trạng thái mà một quá trình kết thúc, như trong bài toán đồng xu của IMO 2022.

## Kiến thức cần có

Bạn cần [[well-ordering-principle|nguyên lý sắp thứ tự tốt]] và [[proof-by-induction|chứng minh bằng quy nạp]] từ F1 Chương 7, và [[total-order|thứ tự toàn phần]] từ F1 Chương 6. Từ D1 bạn cần [[golden-ratio|tỉ số vàng]] của Chương 6 và, cho một bài tập, [[integer-partition|phân hoạch số nguyên]] từ Chương 7. Từ Chương 2 của cuốn sách này bạn cần [[state-graph|đồ thị trạng thái]] của một quá trình và các [[process-invariant|bất biến của quá trình]], cùng phép thử bất biến, @prop:ivt-unreachable.
