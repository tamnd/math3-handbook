---
title: Bạn đã sẵn sàng chưa?
source: content/D2-combinatorics/00-front/02-d2-are-you-ready.md
source_hash: "f04212e2"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ D1 Toán rời rạc và A1 Đại số tuyến tính. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:d2-answers, và mỗi đáp án nêu tên mục của D1 hay A1 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 5 cần từ Chương 1 trở đi. Câu 6 đến 9 cần cho Phần III và Chương 5, và câu 7 cần lại cho Chương 12. Câu 10 và 11 cần cho Chương 8, 9 và 12. Câu 12 và 13 cần cho Chương 1 đến 3, còn câu 14 và 15 cần cho Chương 6.

## Đếm

1. Cho $n \ge 1$. Tìm một song ánh từ các tập con của $\{1, \dots, n\}$ có số phần tử chẵn đến các tập con có số phần tử lẻ. Có bao nhiêu tập con mỗi loại?
2. Đếm các cặp $(x, S)$ với $x \in S \subseteq \{1, \dots, n\}$ theo hai cách, và suy ra $\sum_{k=0}^{n} k \binom{n}{k} = n \, 2^{n-1}$.
3. Có bao nhiêu đường đi trên lưới với các bước E và N đi từ $(0, 0)$ đến $(4, 3)$? Bao nhiêu đường trong số đó đi qua điểm $(2, 2)$?
4. Có bao nhiêu số nguyên từ 1 đến 100 không chia hết cho số nào trong các số 2, 3 và 5?
5. Một hoán vị không điểm bất động là một hoán vị không có điểm bất động nào. Hãy nêu công thức của D1 cho số $D_n$ các hoán vị không điểm bất động của $\{1, \dots, n\}$, và tính $D_4$ và $D_5$.

## Hàm sinh

6. Cho $a_0 = 0$, $a_1 = 1$ và $a_n = 5a_{n-1} - 6a_{n-2}$ với $n \ge 2$. Tìm hàm sinh $A(x) = \sum_{n \ge 0} a_n x^n$ dưới dạng thương của hai đa thức, rồi một công thức cho $a_n$.
7. Có bao nhiêu từ gồm bốn chữ U và bốn chữ D mà trong mỗi đoạn đầu, số chữ U ít nhất bằng số chữ D? Hãy nêu công thức của số Catalan $C_n$, và phương trình mà hàm sinh $C(x)$ của nó thỏa mãn.
8. Liệt kê các phân hoạch của 6 thành các phần lẻ và các phân hoạch của 6 thành các phần phân biệt. Viết hàm sinh của các phân hoạch của $n$ dưới dạng một tích vô hạn.
9. Mỗi hoán vị của $\{1, \dots, n\}$ là một tập các điểm bất động cùng với một hoán vị không điểm bất động của các phần tử còn lại. Dùng điều này để chứng minh rằng $n! = \sum_{k=0}^{n} \binom{n}{k} D_{n-k}$, và rằng hàm sinh mũ của các số hoán vị không điểm bất động là $\hat{D}(x) = E(-x) / (1 - x)$, trong đó $E(x) = \sum_{n \ge 0} x^n / n!$.

## Phân hoạch và cây

10. Tính các số Stirling loại hai $S(4, k)$ với $k = 1, 2, 3, 4$, và số Bell $B_4$. Phát biểu hệ thức truy hồi cho $S(n, k)$.
11. Có bao nhiêu cây có tập đỉnh $\{1, 2, 3, 4\}$? Tìm mã Prüfer của cây có tập đỉnh $\{1, 2, 3, 4, 5\}$ và các cạnh $12$, $23$, $24$ và $45$.

## Đại số tuyến tính

12. Viết định thức của một ma trận $3 \times 3$ dưới dạng một tổng có dấu trên sáu hoán vị của $\{1, 2, 3\}$. Dùng tổng này để tính định thức của ma trận có 0 trên đường chéo và 1 ở mọi chỗ khác, và cho biết những hoán vị nào cho các số hạng khác không.
13. Hoán vị $w$ của $\{1, 2, 3, 4\}$ có $w(1), \dots, w(4)$ bằng $2, 4, 1, 3$. Đếm các nghịch thế của nó, tìm dấu của nó, và viết nó theo cách viết chu trình.
14. Cho $A$ là ma trận kề của đường đi có các đỉnh 1, 2 và 3 và các cạnh $12$ và $23$. Tính $A^2$ và $A^3$. Có bao nhiêu hành trình độ dài 3 từ đỉnh 1 đến đỉnh 2? Hãy liệt kê chúng.
15. Tìm các trị riêng của $M = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$. Chứng minh bằng quy nạp rằng $M^n = \begin{bmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{bmatrix}$ với $n \ge 1$, trong đó $F_0 = 0$, $F_1 = 1$ và $F_{n+1} = F_n + F_{n-1}$ là các số Fibonacci.
