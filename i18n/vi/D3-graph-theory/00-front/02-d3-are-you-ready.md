---
title: Bạn đã sẵn sàng chưa?
source: content/D3-graph-theory/00-front/02-d3-are-you-ready.md
source_hash: "a93e690f"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ D1 Toán rời rạc và A1 Đại số tuyến tính. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:d3-answers, và mỗi đáp án nêu tên mục của D1 hay A1 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 5 cần từ Chương 1 trở đi. Câu 6 đến 8 cần cho Chương 2, 3 và 6. Câu 9 đến 11 cần cho Chương 5, 6, 7 và 12. Câu 12 cần cho Mục 5.4 và 10.4, còn câu 13 đến 15 cần cho Chương 10 và 11.

## Đồ thị

1. Chứng minh rằng không có đồ thị nào có 9 đỉnh đều có bậc 3. Một đồ thị có 8 đỉnh bậc 3 thì có bao nhiêu cạnh?
2. Đồ thị lập phương $Q_3$ có phải là đồ thị hai phía không? Đồ thị Petersen có phải là đồ thị hai phía không? Hãy chứng minh mỗi câu trả lời.
3. Đồ thị $G$ có các đỉnh $1, \dots, 6$ và các cạnh $12$, $13$, $23$, $34$, $45$, $46$ và $56$. Những cạnh nào của $G$ là cầu? Hãy nêu dấu hiệu của D1 cho một cầu theo ngôn ngữ chu trình.
4. Một cây có 10 đỉnh thì có bao nhiêu cạnh? Một cây chỉ có các đỉnh bậc 1 và bậc 3, và bốn đỉnh của nó có bậc 3. Cây đó có bao nhiêu lá?
5. Đồ thị nào trong các đồ thị $K_4$, $K_5$ và $K_{2,4}$ có chu trình Euler? Hãy nêu định lý mà bạn dùng.

## Cặp ghép

6. Hãy phát biểu định lý Hall. Trong đồ thị hai phía có hai phần $\{a, b, c, d\}$ và $\{1, 2, 3, 4\}$, các đỉnh $a$, $b$ và $c$ chỉ kề với 1 và 2, còn $d$ kề với 3 và 4. Có cặp ghép nào phủ $a$, $b$, $c$ và $d$ không? Hãy chỉ ra tập mà trên đó điều kiện Hall không thỏa, nếu có.
7. Đường đi $P$ có các đỉnh $1, \dots, 6$ theo thứ tự, và $M = \{23, 45\}$ là một cặp ghép của $P$. Hãy tìm một đường tăng cho $M$ và cặp ghép lớn hơn mà nó cho. Hãy phát biểu định lý Berge.
8. Hãy phát biểu định lý Kőnig. Tìm một cặp ghép lớn nhất và một phủ đỉnh nhỏ nhất của $K_{2,3}$.

## Tô màu và đồ thị phẳng

9. Giải thích vì sao thuật toán tham lam tô màu mọi đồ thị bằng nhiều nhất $\Delta(G) + 1$ màu. Tìm $\chi(C_5)$ và $\chi$ của đồ thị Petersen.
10. Một đồ thị phẳng đã vẽ liên thông có 10 đỉnh và 15 cạnh. Nó có bao nhiêu mặt? Chứng minh rằng một đồ thị đơn phẳng với $n \ge 3$ đỉnh có nhiều nhất $3n - 6$ cạnh, và suy ra $K_5$ không phẳng.
11. Tô màu các cạnh của $K_4$ bằng ba màu sao cho các cạnh có chung một đầu nhận các màu khác nhau. Vì sao $K_3$ cần ba màu trên các cạnh?

## Xác suất

12. Mỗi đỉnh của một đồ thị có $m$ cạnh được tô màu đỏ hay xanh một cách ngẫu nhiên, mỗi màu với xác suất $1/2$, độc lập với các đỉnh khác. Kỳ vọng của số cạnh có hai đầu khác màu là bao nhiêu? Suy ra mọi đồ thị đều có một lát cắt với ít nhất $m/2$ cạnh.

## Đại số tuyến tính

13. Tính định thức của $\begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$ bằng khai triển theo phần bù đại số dọc hàng thứ nhất.
14. Cho $A$ là ma trận kề của $K_3$. Tính $A^2$ và $A^3$. Có bao nhiêu hành trình đóng độ dài 3 bắt đầu tại một đỉnh cho trước? Vết của $A^3$ đếm các tam giác của một đồ thị như thế nào?
15. Viết ma trận Laplace $L = D - A$ của đường đi có các đỉnh 1, 2 và 3 và các cạnh $12$ và $23$. Chứng minh rằng $(1, 1, 1)$, $(1, 0, -1)$ và $(1, -2, 1)$ là các vectơ riêng của $L$, và tìm các trị riêng. Có bao nhiêu trị riêng bằng 0, và số đó đếm cái gì?
