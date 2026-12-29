---
title: Bạn đã sẵn sàng chưa?
source: content/G26-convex-geometry/00-front/02-g26-are-you-ready.md
source_hash: "bdd51d01"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ A1 Đại số tuyến tính, N2 Giải tích nhiều biến, N3 Giải tích thực và N6 Độ đo. Bài có 15 câu hỏi. Hãy làm với một cây bút chì. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối sách, trong @sec:g26-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1, 2, 6 và 8 cần cho Chương 1. Câu 5, 9, 10 và 11 cần cho Chương 2, và Câu 12 và 15 cần cho Chương 5. Câu 4 và 14 cần cho Chương 6, và Câu 7 cần cho Chương 8. Câu 3 cần cho Chương 9, và Câu 13 cần cho Chương 10.

## Đại số tuyến tính

1. Bốn điểm $(0, 0)$, $(2, 0)$, $(0, 2)$ và $(2, 2)$ nằm trong mặt phẳng. Tìm các số $\lambda_1, \lambda_2, \lambda_3, \lambda_4$, không đồng thời bằng 0, với $\sum \lambda_i = 0$ và $\sum \lambda_i x_i = 0$. Vì sao có các số như vậy với $n + 2$ điểm bất kỳ của $\mathbb{R}^n$?
2. Các không gian con $U$ và $W$ của $\mathbb{R}^5$ có số chiều 4 và 3. $U \cap W$ có thể có những số chiều nào?
3. Cho $A = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$. Chứng minh rằng $E = \{x \in \mathbb{R}^2 : \langle x, Ax \rangle \le 1\}$ là một hình elip. Tìm độ dài và hướng của các bán trục của nó, và tìm diện tích của nó.
4. Tìm diện tích của hình bình hành trong $\mathbb{R}^3$ có các cạnh $a = (1, 0, 1)$ và $b = (0, 1, 1)$. Cho $c = (1, 1, 0)$. Thể tích của hình hộp có các cạnh $a$, $b$ và $c$ bằng bao nhiêu?

## Giải tích nhiều biến

5. Cho $f(x, y) = x^2 + xy + y^2$. Chứng minh rằng $f$ lồi. Viết mặt phẳng tiếp xúc tại $(1, 0)$, và cho biết đồ thị nằm ở phía nào của nó.
6. Tìm khoảng cách từ gốc tọa độ tới mặt phẳng $x + 2y + 2z = 9$ và điểm gần nhất của mặt phẳng. Điểm $(1, 1, 1)$ nằm ở phía nào của mặt phẳng?
7. Tìm giá trị lớn nhất của $x + 2y + 2z$ trên mặt cầu đơn vị và trên ellipsoid $\frac{x^2}{4} + y^2 + z^2 = 1$. Trên ellipsoid, giá trị đó đạt được ở đâu?
8. Cho $F$ là một tập con đóng khác rỗng của $\mathbb{R}^n$, có thể không bị chặn, và cho $p$ là một điểm. Chứng minh rằng $F$ có một điểm gần $p$ nhất. Cho một ví dụ có nhiều hơn một điểm gần nhất.

## Không gian mêtric

9. Tìm khoảng cách Hausdorff giữa hình tròn đơn vị đóng và hình vuông $[-1, 1]^2$.
10. Các hàm $f_1, f_2, \ldots$ trên $[0, 2\pi]$ thỏa mãn $|f_k(s)| \le 3$ và $|f_k(s) - f_k(t)| \le 3|s - t|$ với mọi $s$, $t$ và $k$. Vì sao có một dãy con hội tụ đều? Bạn nói được gì về giới hạn của nó? Dùng các hàm $\sin(k t)$ để chứng tỏ rằng điều kiện thứ hai là cần thiết.

## Độ đo và tích phân

11. Tìm thể tích của $T = \{(x, y, z) : x, y, z \ge 0, \ x + y + z \le 1\}$ bằng các lát cắt. Thể tích của tập tương tự trong $\mathbb{R}^n$ bằng bao nhiêu?
12. Cho $f(x) = 1 - |x|^2$ trên hình tròn đơn vị đóng của $\mathbb{R}^2$, và $f = 0$ ở ngoài. Tìm diện tích của $\{f > t\}$ với $0 \le t < 1$, và tính $\int f$ từ các diện tích này.
13. Cho $\rho$ là một hàm liên tục dương trên mặt cầu $S^{n-1}$, và cho $K$ là tập mọi điểm $t u$ với $u \in S^{n-1}$ và $0 \le t \le \rho(u)$. Viết thể tích của $K$ dưới dạng một tích phân trên mặt cầu. Kiểm tra công thức với hình cầu bán kính 2 trong $\mathbb{R}^3$.
14. Với một hàm liên tục $f$ trên đường tròn đơn vị, đặt $\Lambda(f) = f(1, 0) + f(0, 1) + f(-1, 0) + f(0, -1)$. Độ đo $\mu$ nào có $\Lambda(f) = \int f \, d\mu$ với mọi $f$? Đó có phải là độ đo duy nhất không? Bây giờ cho $\mu_k$ có khối lượng $\frac1k$ tại mỗi đỉnh trong $k$ đỉnh của một $k$-giác đều nội tiếp đường tròn. Giới hạn yếu của $\mu_k$ khi $k \to \infty$ là gì?
15. Cho $f \colon [0, 1] \to \mathbb{R}$ liên tục và tăng. $f$ có đạo hàm hầu khắp nơi không? Có nhất thiết $\int_0^1 f'(t) \, dt = f(1) - f(0)$ không? Điều gì thay đổi nếu $|f(s) - f(t)| \le C |s - t|$ với mọi $s$ và $t$?
