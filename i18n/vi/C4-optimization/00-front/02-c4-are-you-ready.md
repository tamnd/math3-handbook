---
title: Bạn đã sẵn sàng chưa?
source: content/C4-optimization/00-front/02-c4-are-you-ready.md
source_hash: "c0d5cb94"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ N2 Giải tích nhiều biến, N3 Giải tích thực, A1 Đại số tuyến tính và A2 Đại số tuyến tính nâng cao. Bài có 15 câu hỏi. Hãy làm với bút chì và một máy tính bỏ túi, không dùng chương trình. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:c4-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 4, 11, 12 và 14 cần từ Chương 1 trở đi, và Câu 5, 6, 7 và 10 cần từ Chương 2 trở đi. Câu 1 và 2 cần cho các Chương 2, 3, 6 và 8, và Câu 3 cần cho Chương 3 và 4. Câu 8 cần cho Chương 2 và 6, Câu 9 cần cho Chương 6 và 10, và Câu 13 và 15 cần cho Chương 5 và 9.

## Giải tích

1. Tìm gradient và ma trận Hesse của $f(x, y) = x^3 + y^3 - 3xy$.
2. Tìm các điểm tới hạn của hàm $f$ ở Câu 1, và với mỗi điểm, dùng ma trận Hesse để quyết định nó là cực tiểu địa phương, cực đại địa phương hay điểm yên ngựa.
3. Hình tròn $x^2 + y^2 \le 1$ bị cắt bởi đường thẳng $x + y \ge 1$ là tập $D$ gồm các điểm của hình tròn nằm trên hoặc phía trên đường thẳng. Tìm giá trị lớn nhất và nhỏ nhất của $f(x, y) = 2x + y$ trên $D$, và các điểm nơi chúng đạt được. Dùng một nhân tử Lagrange trên cung tròn.
4. Giải thích vì sao mọi hàm liên tục trên hình tròn đóng $x^2 + y^2 \le 1$ đều có giá trị nhỏ nhất ở đó. Cho một hàm liên tục trên hình tròn mở $x^2 + y^2 < 1$ không có giá trị nhỏ nhất, và một hàm liên tục trên $\mathbb{R}^2$ bị chặn dưới mà không có giá trị nhỏ nhất.
5. Chứng minh rằng $g(t) = t \log t$ lồi trên $(0, \infty)$, và tìm giá trị nhỏ nhất của nó. Chứng minh rằng $h(t) = \log(1 + e^t)$ lồi trên $\mathbb{R}$.
6. Viết đa thức Taylor bậc 2 của $f(x, y) = e^x \cos y$ tại $(0, 0)$.
7. Cho $f(x, y) = \tfrac12 (x^2 + 10 y^2)$. Chứng minh rằng $\lVert \nabla f(u) - \nabla f(v) \rVert \le 10 \lVert u - v \rVert$ với mọi $u$ và $v$ trong $\mathbb{R}^2$, và không có hằng số nào nhỏ hơn thỏa mãn điều này.
8. Tìm chuẩn $\lVert A \rVert = \max_{\lVert x \rVert = 1} \lVert Ax \rVert$, theo chuẩn Euclid, của ma trận $A$ có các hàng $(3, 0)$ và $(4, 5)$.
9. Chứng minh rằng $g(x) = x/2 + 1/x$ biến đoạn $[1, 2]$ vào chính nó và là một ánh xạ co ở đó với hằng số $1/2$. Tìm điểm bất động của nó, và chặn $\lvert x_k - x^* \rvert$ cho phép lặp $x_{k+1} = g(x_k)$ từ $x_0 = 1$.

## Đại số tuyến tính

10. Tìm các trị riêng và các vectơ riêng đơn vị của ma trận $A$ có các hàng $(5, 2)$ và $(2, 2)$. Giá trị lớn nhất và nhỏ nhất của $x^{\mathsf{T}} A x$ trên đường tròn đơn vị là bao nhiêu?
11. Với những số $t$ nào thì ma trận có các hàng $(2, t)$ và $(t, 2)$ xác định dương? Với những số nào thì nó nửa xác định dương?
12. Cho $T : \mathbb{R}^3 \to \mathbb{R}^2$ là ánh xạ tuyến tính $T(x_1, x_2, x_3) = (x_1 + x_2, x_2 - x_3)$, và cho $\varphi$ là phiếm hàm tuyến tính $\varphi(u, v) = 2u - v$ trên $\mathbb{R}^2$. Tìm phiếm hàm $T^*(\varphi) = \varphi \circ T$ trên $\mathbb{R}^3$, và ma trận của ánh xạ đối ngẫu $T^*$ trong các cơ sở đối ngẫu.
13. Tìm không gian không và không gian ảnh của ma trận có các hàng $(1, 1, 1)$ và $(1, 2, 3)$, và kiểm tra định lý về hạng và số chiều không gian không.
14. Tìm hình chiếu trực giao của $b = (3, 1)$ lên đường thẳng sinh bởi $a = (1, 2)$, và khoảng cách từ $b$ đến đường thẳng đó.
15. Giải hệ $2x + y = 4$, $x + y = 3$ bằng phép khử.
