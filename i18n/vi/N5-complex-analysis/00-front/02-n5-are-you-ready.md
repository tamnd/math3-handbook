---
title: Bạn đã sẵn sàng chưa?
source: content/N5-complex-analysis/00-front/02-n5-are-you-ready.md
source_hash: "922fc0e7"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ N1 Giải tích, N2 Giải tích nhiều biến và N3 Giải tích thực. Bài có 15 câu hỏi. Hãy làm với một cây bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:n5-answers, và mỗi đáp án nêu tên mục của N1, N2 hoặc N3 dạy kỹ năng đó.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 8 đến 10, 12 và 13 cần đến từ Chương 1 trở đi. Câu 1 đến 3, 6 và 7 cần cho Chương 2 và 4. Câu 14 và 15 cần cho Chương 3. Câu 4 và 5 cần cho Chương 6 và 12, và Câu 11 cần cho Chương 10.

## Chuỗi và tích phân

1. Tìm bán kính hội tụ của $\sum_{n \ge 1} \frac{n^2 x^n}{3^n}$ và của $\sum_{n \ge 0} \frac{x^n}{n!}$.
2. Viết chuỗi lũy thừa của $\sin x$ và của $\cos x$ quanh 0. Lấy đạo hàm từng số hạng của chuỗi của $\sin x$, và chứng tỏ rằng bạn được chuỗi của $\cos x$. Định lý nào cho phép lấy đạo hàm từng số hạng?
3. Chứng tỏ rằng $\sum_{n \ge 1} \frac{1}{n^2}$ hội tụ. Chứng tỏ rằng $\sum_{n \ge 1} \frac{(-1)^n}{n}$ hội tụ, nhưng không hội tụ tuyệt đối.
4. Xác định tích phân suy rộng nào sau đây hội tụ, và tìm giá trị của các tích phân hội tụ: $\int_0^\infty e^{-x} \, dx$, $\int_1^\infty \frac{dx}{x}$ và $\int_0^\infty \frac{dx}{1 + x^2}$.
5. Hàm gamma là $\Gamma(x) = \int_0^\infty t^{x - 1} e^{-t} \, dt$ với $x > 0$. Tính $\Gamma(1)$. Chứng tỏ bằng tích phân từng phần rằng $\Gamma(x + 1) = x \, \Gamma(x)$, và suy ra $\Gamma(n + 1) = n!$.

## Hội tụ đều

6. Chứng tỏ rằng $\sum_{n \ge 1} \frac{x^n}{n^2}$ hội tụ đều trên $[-1, 1]$, và tổng của nó liên tục trên đó.
7. Cho $f_n(x) = n x e^{-n x}$ trên $[0, 1]$. Chứng tỏ rằng $f_n(x) \to 0$ với mỗi $x$, nhưng không đều trên $[0, 1]$. Dãy $f_n$ có hội tụ đều trên $[a, 1]$ với một số $a$ thỏa $0 < a < 1$ không?

## Không gian mêtric

8. Tập con nào sau đây của $\mathbb{R}^2$ là mở, tập nào là đóng, và tập nào là compact? Tập $\{(x, y) : x^2 + y^2 < 1\}$, tập $\{(x, y) : x^2 + y^2 \le 1\}$, đường thẳng $\{(x, y) : y = 0\}$, và dải $\{(x, y) : 0 < x \le 1\}$.
9. Phát biểu định lý về giá trị lớn nhất của một hàm thực liên tục trên một không gian mêtric compact. Sau đó cho một hàm liên tục trên đĩa đơn vị mở của $\mathbb{R}^2$ mà không bị chặn.
10. Chứng tỏ rằng hình vành $\{p \in \mathbb{R}^2 : 1 < |p| < 2\}$ là liên thông đường. Chứng tỏ rằng $\mathbb{R}^2$ bỏ đi đường thẳng $y = 0$ là không liên thông.
11. Cho $f_n(x) = \sin(n x)$ trên $[0, \pi]$. Họ $\{f_n\}$ có bị chặn không? Họ đó có đồng liên tục không? Dãy $f_n$ có một dãy con hội tụ đều trên $[0, \pi]$ không?

## Giải tích trong mặt phẳng

12. Tìm ma trận Jacobi và định thức Jacobi của $F(x, y) = (x^2 - y^2, 2xy)$.
13. Chứng tỏ rằng $u(x, y) = x^2 - y^2$ và $v(x, y) = e^x \cos y$ là điều hòa trên $\mathbb{R}^2$.
14. Tính tích phân đường $\int_C (-y \, dx + x \, dy)$, trong đó $C$ là đường tròn đơn vị đi một lần ngược chiều kim đồng hồ. Sau đó kiểm tra đáp số bằng định lý Green.
15. Cho $\mathbf{F}(x, y) = \left( \frac{-y}{x^2 + y^2}, \frac{x}{x^2 + y^2} \right)$ trên $\mathbb{R}^2$ bỏ đi gốc tọa độ. Tính tích phân đường của $\mathbf{F}$ quanh đường tròn bán kính 2 tâm tại gốc, đi một lần ngược chiều kim đồng hồ. Tích phân đường quanh đường tròn bán kính 1 tâm $(3, 0)$ bằng bao nhiêu, và vì sao?
