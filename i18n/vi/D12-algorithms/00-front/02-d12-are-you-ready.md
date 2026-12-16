---
title: "Bạn đã sẵn sàng chưa?"
source: content/D12-algorithms/00-front/02-d12-are-you-ready.md
source_hash: "dcfaa657"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ D1 Toán rời rạc, P1 Xác suất, N1 Giải tích, F1 Chứng minh và trường phổ thông. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 40 phút. Đáp án nằm ở cuối sách, trong @sec:d12-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 4 và câu 6 cần từ Chương 1 trở đi. Câu 5 cần cho Chương 2, câu 7 đến 9 cho Chương 4, 6 và 9, câu 10 cho Chương 5 và 7, và câu 11 cho Chương 9. Câu 12 đến 14 cần cho Chương 1, 2, 4 và 10, và câu 15 cho Chương 3.

## Tốc độ tăng và chi phí

1. Hãy xếp các hàm sau theo tốc độ tăng, từ chậm nhất đến nhanh nhất: $n^2$, $n \log_2 n$, $2^n$, $\sqrt{n}$, $n^3/1000$ và $\log_2 n$. Rồi chứng minh rằng $3n^2 + 10n + 5 = \Theta(n^2)$.
2. Chạy thuật toán tìm kiếm nhị phân của D1 trên danh sách $2, 3, 5, 7, 11, 13, 17, 19, 23, 29$ (các vị trí từ 0 đến 9), trước hết với $x = 19$ rồi với $x = 4$. Thuật toán so sánh $x$ với những phần tử nào? Hãy nêu một tính chất của $\mathit{lo}$ và $\mathit{hi}$ đúng trước mỗi vòng của vòng lặp.
3. Trộn hai danh sách đã sắp xếp $2, 5, 8$ và $1, 3, 9, 10$ như sắp xếp trộn làm. Phép trộn thực hiện bao nhiêu phép so sánh? Hãy viết hệ thức truy hồi cho số phép so sánh của sắp xếp trộn trên $n$ số trong trường hợp xấu nhất.
4. Dùng định lý thợ để tìm cấp tăng của $T(n) = 4T(n/2) + n$, của $T(n) = 2T(n/2) + n$ và của $T(n) = T(n/2) + 1$.
5. Giải thích vì sao mỗi phương pháp sắp xếp ba số bằng phép so sánh cần 3 phép so sánh trong trường hợp xấu nhất.
6. Cho $T(1) = 1$ và $T(n) = 2T(n/2) + n$ với $n = 2, 4, 8, \dots$. Chứng minh bằng quy nạp theo $k$ rằng $T(2^k) = 2^k (k + 1)$.

## Đồ thị

Đồ thị $G$ có các đỉnh $a, b, c, d, e, f$ và các cạnh $ab$, $ac$, $bd$, $be$, $cd$ và $ef$.

7. Chạy tìm kiếm theo chiều rộng trên $G$ từ $a$, và cho biết khoảng cách từ $a$ đến mỗi đỉnh.
8. Chạy tìm kiếm theo chiều sâu trên $G$ từ $a$, và lấy các đỉnh kề của mỗi đỉnh theo thứ tự bảng chữ cái. Phép tìm kiếm đến các đỉnh theo thứ tự nào? Cạnh nào của $G$ không phải là một cạnh của cây tìm kiếm?
9. Trong một đồ thị khác, các đỉnh là $s, a, b, c, t$ và các cạnh có trọng số $w(sa) = 4$, $w(sb) = 1$, $w(ab) = 2$, $w(ac) = 1$, $w(bc) = 5$ và $w(ct) = 3$. Chạy thuật toán Dijkstra từ $s$. Thuật toán cố định các đỉnh theo thứ tự nào, và khoảng cách từ $s$ đến $t$ là bao nhiêu?
10. Chạy thuật toán Kruskal trên đồ thị của câu 9. Thuật toán lấy những cạnh nào, và trọng số của cây là bao nhiêu? Cấu trúc union-find thực hiện những phép hợp tập nào?
11. Cho bốn công nhân và bốn công việc. Công nhân 1 làm được các việc $p$ và $q$, công nhân 2 làm được $p$, công nhân 3 làm được $p$ và $q$, và công nhân 4 làm được $q$, $r$ và $s$. Dùng định lý Hall để chứng tỏ rằng không thể giao cho mọi công nhân các việc khác nhau. Rồi giao cho ba công nhân mỗi người một việc khác nhau.

## Xác suất và tổng

12. Một hoán vị của $1, 2, \dots, n$ được chọn ngẫu nhiên đều. Dùng các biến chỉ thị và tính tuyến tính của kỳ vọng để tìm số kỳ vọng các vị trí $i$ có $\pi(i) = i$, và số kỳ vọng các vị trí $i < n$ có $\pi(i) > \pi(i + 1)$.
13. Gieo một con xúc xắc cân đối cho đến khi nó ra mặt sáu. Xác suất để cần nhiều hơn $k$ lần gieo là bao nhiêu? Số lần gieo kỳ vọng là bao nhiêu?
14. Cho $H_n = 1 + 1/2 + \dots + 1/n$. So sánh tổng này với một tích phân để chứng minh rằng $\ln(n + 1) \le H_n \le 1 + \ln n$. Kiểm tra hai cận với $n = 4$.

## Số phức

15. Cho $\omega = \cos(2\pi/8) + i \sin(2\pi/8)$. Viết tám số $\omega^0, \omega^1, \dots, \omega^7$ ở dạng $x + iy$. Chứng tỏ rằng bình phương của chúng là bốn số $1, i, -1, -i$, mỗi số hai lần, và rằng $\omega^0 + \omega^1 + \dots + \omega^7 = 0$.
