---
title: "Bạn đã sẵn sàng chưa?"
source: content/C21-game-theory/00-front/02-c21-are-you-ready.md
source_hash: "f5f02f27"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ C4 Tối ưu hóa và P3 Lý thuyết xác suất, và từ P1, N2, N3 và D1, các cuốn làm nền tảng cho chúng. Bài có 16 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối sách, trong @sec:c21-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 cần cho Chương 2, 3, 8 và 12. Câu 2 và 3 cần cho Chương 2, 4, 5, 8 và 9 và cho một bài tập của Chương 1, và Câu 4 cần cho Chương 1, 2 và 8. Câu 5 cần cho Chương 8 và 9, và Câu 6 cần cho Chương 3, 4 và 9.

Các Câu 7 đến 10 nói về xác suất. Câu 7 cần cho Chương 5, 6 và 7, Câu 8 cần cho Chương 6, 7 và 8, Câu 9 cần cho Chương 7 và 8, và Câu 10 cần cho Chương 4, 8 và 10. Các Câu 11 đến 14 nói về giải tích. Câu 11 cần cho Chương 3, Câu 12 và 13 cần cho Chương 2, 3 và 12, và Câu 14 cần cho Mục 2.7. Câu 15 và 16 cần cho Mục 9.7. Bạn có thể đọc Chương 1 với Câu 2 và 4, và lộ trình ngắn nhất đến cột mốc với Câu 1, 6, 11, 12 và 13.

## Tính lồi và quy hoạch tuyến tính

1. Cho $C$ là tam giác có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$, và cho $y = (2, 1)$. Tìm điểm $p$ của $C$ gần $y$ nhất, và chứng minh rằng đó là điểm gần nhất. Sau đó tìm một vectơ $a$ và một số $\beta$ sao cho $\langle a, x \rangle < \beta < \langle a, y \rangle$ với mọi $x \in C$.
2. Cực tiểu hóa $2x_1 + 3x_2$ với các điều kiện $x_1 + x_2 \ge 2$, $x_1 + 3x_2 \ge 3$ và $x_1, x_2 \ge 0$. Viết bài toán đối ngẫu, và chứng minh rằng mỗi điểm của bài toán đối ngẫu cho một cận dưới của giá trị của bài toán này.
3. Điểm $x^* = (3/2, 1/2)$ là một nghiệm của bài toán ở Câu 2. Dùng điều kiện bù để tìm một nghiệm $y^*$ của bài toán đối ngẫu, và kiểm tra rằng hai giá trị bằng nhau.
4. Trong trò chơi tổng bằng không với ma trận $A$ có các hàng $(3, -1)$ và $(-2, 1)$, người chơi hàng nhận $A_{ij}$ từ người chơi cột. Viết bài toán quy hoạch tuyến tính của người chơi hàng. Tìm giá trị của trò chơi và một chiến lược tối ưu cho mỗi người chơi, và chứng minh rằng chúng tối ưu.
5. Chứng minh rằng không có $x \in \mathbb{R}^2$ với $x \ge 0$ nào thỏa mãn cả $x_1 - 2x_2 \ge 1$ lẫn $-2x_1 + x_2 \ge 1$. Cho các nhân tử không âm chứng minh điều đó, theo dạng của bổ đề Farkas cho các bất đẳng thức. Hệ có nghiệm không nếu bỏ điều kiện $x \ge 0$?
6. Tìm các điểm cực biên của đa diện lồi $P = \{x \in \mathbb{R}^2 : x \ge 0, \ x_1 + x_2 \le 3, \ x_1 + 3x_2 \le 5\}$. Vì sao điểm $(1, 1)$ không phải là một điểm cực biên?

## Xác suất

7. Cứ 100 người thì có một người mắc một bệnh. Một xét nghiệm phát hiện bệnh ở 90% số người mắc bệnh, và cho kết quả dương tính giả ở 5% số người không mắc bệnh. Một người có kết quả dương tính. Xác suất để người đó mắc bệnh là bao nhiêu?
8. Gieo một con xúc xắc cân đối, và cho $X$ là bình phương của số mà nó hiện ra. Cho $\mathcal{G}$ được sinh bởi phân hoạch $\{\{1, 2, 3\}, \{4, 5, 6\}\}$. Tính $\mathbb{E}[X \mid \mathcal{G}]$, và kiểm tra rằng kỳ vọng của nó là $\mathbb{E}[X]$.
9. Một bước ngẫu nhiên cân đối trên các số nguyên bắt đầu tại 3. Nó dừng khi lần đầu đến 0 hoặc 10, tại thời điểm $\tau$. Tìm xác suất để nó dừng tại 10. Sau đó dùng martingale $S_n^2 - n$ để tìm $\mathbb{E}[\tau]$.
10. Tung một đồng xu cân đối 200 lần, độc lập. Dùng bất đẳng thức Hoeffding để chặn trên xác suất có ít nhất 120 lần mặt ngửa.

## Giải tích

11. Cho $K \subseteq \mathbb{R}^m$ và $L \subseteq \mathbb{R}^n$ là compact. Dùng dãy, chứng minh rằng $K \times L$ là một tập con compact của $\mathbb{R}^{m + n}$. Vì sao $\Delta_2 \times \Delta_3$ compact?
12. Cho $K \subseteq \mathbb{R}^m$ và $L \subseteq \mathbb{R}^n$ là compact và khác rỗng, và cho $f \colon K \times L \to \mathbb{R}$ liên tục. Chứng minh rằng $g(x) = \max_{y \in L} f(x, y)$ được xác định và liên tục trên $K$.
13. Cho $x^k = (1/k, \, 1 - 1/k, \, 0)$ với $k$ chẵn và $x^k = (1/k, \, 0, \, 1 - 1/k)$ với $k$ lẻ. Chứng minh rằng $x^k \in \Delta_3$ với mỗi $k \ge 1$. Tìm hai dãy con có giới hạn khác nhau, và chứng minh rằng giới hạn của mỗi dãy hội tụ trong $\Delta_3$ nằm trong $\Delta_3$.
14. Cho $f(x) = (x^2 + 1)/4$ trên $[0, 1]$. Chứng minh rằng $f$ biến $[0, 1]$ vào chính nó và là một ánh xạ co. Tìm điểm bất động của nó. Bắt đầu từ $x_0 = 0$. Sau bao nhiêu bước thì đánh giá tiên nghiệm bảo đảm một sai số không quá $10^{-3}$?

## Cặp ghép

15. Ba người đàn ông $A$, $B$, $C$ và ba người phụ nữ $X$, $Y$, $Z$ có các thứ tự ưu tiên sau. $A$: $X, Y, Z$. $B$: $X, Z, Y$. $C$: $Y, X, Z$. $X$: $B, A, C$. $Y$: $A, C, B$. $Z$: $A, B, C$. Chạy thuật toán chấp nhận trì hoãn với những người đàn ông là bên cầu hôn. Thuật toán cho cặp ghép nào?
16. Với các ưu tiên của Câu 15, chứng minh rằng cặp ghép $\{A, X\}$, $\{B, Y\}$, $\{C, Z\}$ không ổn định.
