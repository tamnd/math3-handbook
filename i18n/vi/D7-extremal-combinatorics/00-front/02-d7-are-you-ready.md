---
title: "Bạn đã sẵn sàng chưa?"
source: content/D7-extremal-combinatorics/00-front/02-d7-are-you-ready.md
source_hash: "b0886a0d"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ D4 Phương pháp xác suất và từ các cuốn sách trước nó. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:d7-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1, 2 và 6 cần cho Chương 1, Câu 3 cho Chương 2, và Câu 4 và 9 cho Chương 3. Câu 5 cần cho Chương 4, Câu 13 cho Chương 6, và Câu 11 và 15 cho Chương 7. Câu 7, 12 và 14 cần cho Chương 8, Câu 10 cho Chương 11, và Câu 8 cho Chương 12.

## Đồ thị

1. Số cạnh lớn nhất của một đồ thị không có tam giác trên 9 đỉnh là bao nhiêu? Những đồ thị nào có nhiều cạnh như vậy?
2. Đồ thị Turán $T_3(10)$ có bao nhiêu cạnh? Một đồ thị trên 10 đỉnh có 33 cạnh và không có $K_4$. Đó là đồ thị nào?
3. Hãy tìm sắc số của chu trình $C_7$, của $K_{3,3}$ và của đồ thị bát diện $K_{2,2,2}$. Định lý Erdős-Simonovits nói gì về $\operatorname{ex}(n, H)$ cho mỗi đồ thị này?
4. Một đồ thị trên $n$ đỉnh không có chu trình độ dài 4, và mỗi đỉnh có bậc 4. Hãy đếm các cặp láng giềng của một đỉnh để chứng minh rằng $n \ge 13$.
5. Hãy tìm các trị riêng của $K_{3,3}$ cùng bội của chúng. Cận tỉ số nói gì về các tập độc lập của đồ thị này?

## Phương pháp xác suất

6. Mỗi cạnh của $K_{10}$ được giữ lại với xác suất $1/2$, và các lựa chọn là độc lập. Số tam giác kỳ vọng là bao nhiêu? Con số này nói gì về sự tồn tại của một đồ thị có ít tam giác?
7. Với $i = 1, \ldots, h$, cho $A_i$ là một tập có kích thước 2 và $B_i$ là một tập có kích thước 3. Giả sử $A_i \cap B_j$ rỗng khi và chỉ khi $i = j$. Số $h$ có thể lớn đến đâu, và ví dụ nào đạt cận đó?
8. Ngưỡng để có một $K_4$ trong đồ thị ngẫu nhiên $G(n, p)$ là gì? Với $n$ lớn, $G(n, n^{-1/2})$ có chứa một $K_4$ với xác suất gần 1 không?
9. Một đồ thị trên $n$ đỉnh có bậc trung bình $n/2$. Hãy chọn hai đỉnh một cách ngẫu nhiên, độc lập và có lặp lại. Hãy chứng minh rằng trung bình chúng có ít nhất $n/4$ đỉnh kề chung.
10. Hãy tung 1000 đồng xu cân đối, độc lập với nhau, và cho $f$ là một hàm của các kết quả. Nếu một đồng xu thay đổi, $f$ thay đổi nhiều nhất 1. Hãy chặn xác suất để $f$ lớn hơn trung bình của nó ít nhất 100.
11. Hoa hướng dương có 3 cánh hoa là gì? Theo bổ đề của Erdős và Rado, bao nhiêu tập có kích thước 2 là đủ để có một hoa hướng dương như vậy? Hãy tìm 6 tập có kích thước 2 mà không có hoa nào như vậy.

## Phép đếm

12. Hãy chứng minh rằng mỗi cách tô các cạnh của $K_6$ bằng hai màu có một tam giác đơn sắc. Hãy tô $K_5$ sao cho không có tam giác nào như vậy.
13. Trong một họ các bộ ba của $\{1, \ldots, 7\}$, mỗi cặp điểm nằm trong đúng một bộ ba. Họ này có bao nhiêu bộ ba, và bao nhiêu bộ ba trong số đó chứa điểm 1?

## Vectơ và biến ngẫu nhiên

14. Cho $M$ là ma trận $3 \times 3$ có 0 trên đường chéo và 1 ở các vị trí khác. Hãy tìm hạng của nó trên $\mathbb{Q}$ và trên trường $\mathbb{F}_2$. Vì sao bốn vectơ trong $\mathbb{F}_2^3$ luôn phụ thuộc tuyến tính?
15. Một biến ngẫu nhiên $X \ge 0$ có trung bình 5 và phương sai 5. Bất đẳng thức Jensen nói gì về $\mathbb{E}[X^2]$, và giá trị của nó là bao nhiêu? Hãy chặn $\mathbb{P}(X = 0)$ bằng bất đẳng thức Chebyshev.
