---
title: "Bạn đã sẵn sàng chưa?"
source: content/G8-riemannian-geometry/00-front/02-g8-are-you-ready.md
source_hash: "f9af9b90"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ G3 Đường cong và mặt, G4 Đa tạp và G5 Tôpô đại số. Bài có 15 câu hỏi. Hãy làm với một cây bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:g8-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó nêu tên trước khi bạn đến chương của cuốn sách này cần nó. Các câu 6, 8, 10 và 14 cần cho Chương 1, và các câu 3 và 7 cho Chương 2. Các câu 2, 5 và 9 cần cho Chương 3, các câu 1, 4 và 15 cho Chương 4, và các câu 12 và 13 cho Chương 6. Câu 11 cần cho Chương 12.

## Đường cong và mặt

1. Một mặt có mêtric $dr^2 + \sinh^2 r \, d\theta^2$ trong tọa độ cực quanh một điểm. Tìm độ cong Gauss của nó. Tìm độ dài của đường tròn $r = 1$ và diện tích của đĩa $r < 1$, và so sánh cả hai với các giá trị cho mặt phẳng.
2. Tìm mọi đường trắc địa từ $(1, 0, 0)$ đến $(1, 0, 1)$ trên mặt trụ $x^2 + y^2 = 1$, và độ dài của chúng. Đường nào là đường cong ngắn nhất giữa hai điểm này? Mỗi đường còn lại có phải là đường cong ngắn nhất giữa các điểm gần nhau trên chính nó không?
3. Một vectơ tiếp xúc của mặt cầu đơn vị được vận chuyển song song một vòng quanh đường tròn vĩ độ 30° bắc. Khi trở về, nó đã quay một góc bao nhiêu?
4. Một tam giác trắc địa trên một mặt có $K = -1$ bao một đĩa và có ba góc bằng $\pi/4$. Diện tích của nó là bao nhiêu? Một mặt compact giống 2 có thể có $K \ge 0$ tại mỗi điểm của nó không?
5. Trên một mặt tròn xoay, một đường trắc địa cắt vĩ tuyến bán kính 2 với góc 60° so với vĩ tuyến. Chứng minh rằng nó không bao giờ đến một điểm có khoảng cách đến trục nhỏ hơn 1.

## Đa tạp

6. Cho $F(x, y, z) = x^2 + y^2 - z^2$ trên $\mathbb{R}^3$. Với những số $s$ nào thì $F^{-1}(s)$ là một mặt trơn ở gần mỗi điểm của nó? Tìm mặt phẳng tiếp xúc của $F^{-1}(-1)$ tại một điểm $p = (a, b, c)$ của nó.
7. Trên $\mathbb{R}^2$ đặt $X = \partial_x$ và $Y = x \, \partial_y$. Tính $[X, Y]$. Các dòng của $X$ và $Y$ có giao hoán không? Kiểm tra công thức $d\alpha(X, Y) = X(\alpha(Y)) - Y(\alpha(X)) - \alpha([X, Y])$ với $\alpha = dy$.
8. Trong tọa độ cực, mêtric của mặt phẳng là $dr^2 + r^2 \, d\theta^2$. Tìm gradient của hàm góc $\theta$ và độ dài của gradient đó. Vì sao gradient không phải là $\partial_\theta$?
9. Cho $g = (1 + x^2 + y^2)(dx^2 + dy^2)$ trên $\mathbb{R}^2$. Trường $\partial_x$ có phải là một trường Killing của $g$ không? Trường $-y \, \partial_x + x \, \partial_y$ có phải không? Hãy nêu lý do cho mỗi câu trả lời.
10. Cho $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Tính $e^{tA}$. Nhóm $SO(3)$ tác động lên mặt cầu $S^2$. Nhóm con nào giữ cố định điểm $e_3$, và định lý về các không gian thuần nhất nói gì về $S^2$?
11. Cho $M$ là một đa tạp Riemann compact, liên thông, định hướng, không có biên, và cho $f$ là một hàm trơn, không đồng nhất bằng $0$, với $\Delta f = -\lambda f$ với một số $\lambda$. Chứng minh rằng $\lambda \ge 0$. Hàm $f$ là gì nếu $\lambda = 0$?

## Nhóm cơ bản và phủ

12. Tìm các nhóm cơ bản của $S^1 \times S^2$ và của $\mathbb{R}P^3$, và phủ phổ dụng của mỗi không gian. Với không gian nào trong hai không gian này thì phủ phổ dụng là compact?
13. Chứng minh rằng mỗi ánh xạ liên tục từ $S^2$ đến mặt xuyến $S^1 \times S^1$ đồng luân với một ánh xạ hằng.
14. Đặt $\zeta = e^{2\pi i/4}$, và đặt $T(z, w) = (\zeta z, \zeta^q w)$ trên $S^3 \subset \mathbb{C}^2$. Chứng minh rằng với $q = 1$, không lũy thừa nào của $T$ ngoài ánh xạ đồng nhất có điểm bất động. Nhóm cơ bản của thương của $S^3$ theo nhóm mà $T$ sinh ra là gì? Điều gì hỏng với $q = 2$?
15. Những mặt compact liên thông nào có đặc trưng Euler dương, và những mặt nào có đặc trưng Euler bằng 0? Trong số đó, những mặt nào định hướng được?
