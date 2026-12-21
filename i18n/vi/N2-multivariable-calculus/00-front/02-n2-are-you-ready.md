---
title: Bạn đã sẵn sàng chưa?
source: content/N2-multivariable-calculus/00-front/02-n2-are-you-ready.md
source_hash: "f3cacbe5"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ N1 Giải tích và A1 Đại số tuyến tính. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:n2-answers, và mỗi đáp án nêu tên mục của N1 hay A1 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 3, 13 và 14 cần từ Chương 1 trở đi, và Câu 4 đến 6 cần từ Chương 3 trở đi. Câu 7 và 8 cần cho Chương 6, 7 và 9, và Câu 15 cần cho Chương 6, 7, 9 và 11. Câu 9 và 10 cần cho Chương 3, 10, 12 và 13. Câu 11 cần cho Chương 10 và 11, và Câu 12 cần cho Chương 8.

## Giới hạn và tính liên tục

1. Cho $x_n = \cos(n\pi/2) + 1/n$ với $n = 1, 2, 3, \dots$. Tìm cận trên đúng của tập các số hạng của dãy. Nó có phải là một số hạng không? Tìm ba dãy con hội tụ có ba giới hạn khác nhau. Vì sao định lý Bolzano-Weierstrass hứa có ít nhất một dãy con hội tụ?
2. Chứng minh bằng $\varepsilon$ và $\delta$ rằng $f(x) = x^2$ liên tục tại $3$. Sau đó cho $g(x) = x/|x|$ với $x \ne 0$ và $g(0) = 0$. Dùng một dãy để chỉ ra rằng $g$ không liên tục tại $0$.
3. Cho $f(x) = 1/x$. Hàm $f$ có giá trị lớn nhất trên $[1, 2]$ không? Trên $(0, 1]$ thì sao? Hàm $f$ có liên tục đều trên $[1, 2]$ không? Trên $(0, 1]$ thì sao?

## Đạo hàm

4. Cho $f(x) = x^3$. Viết $f(2 + h) = 8 + 12h + r(h)$, tìm $r(h)$, và chỉ ra rằng $r(h)/h \to 0$ khi $h \to 0$. Tiếp tuyến của đồ thị tại $x = 2$ là gì?
5. Tính đạo hàm của $\sin(t^2)$ và $e^{\cos t}$. Sau đó cho $f(x) = x^3 + x$. Chỉ ra rằng $f$ có hàm ngược trên $\mathbb{R}$, và tìm $(f^{-1})'(2)$.
6. Dùng định lý giá trị trung bình để chứng minh rằng $|\arctan x - \arctan y| \le |x - y|$ với mọi số thực $x$ và $y$.
7. Tìm đa thức Taylor cấp 2 của $f(x) = \sqrt{1 + x}$ tại $0$. Dùng phần dư Lagrange để chỉ ra rằng sai số của nó nhỏ hơn $10^{-4}$ với $|x| \le 0.1$.
8. Cho $f(x) = x^3 - 3x$. Tìm các điểm tới hạn của nó, và dùng đạo hàm cấp hai để quyết định mỗi điểm là cực tiểu địa phương hay cực đại địa phương. Sau đó tìm giá trị lớn nhất và giá trị nhỏ nhất của $f$ trên $[-2, 3]$.

## Tích phân và phương pháp số

9. Cho $f = 0$ trên $[0, 2]$, trừ tại một điểm, nơi $f(1) = 3$. Dùng tổng dưới và tổng trên để chứng minh rằng $f$ khả tích trên $[0, 2]$ với tích phân bằng $0$.
10. Tính $\int_0^1 x e^{x^2} \, dx$. Sau đó tìm đạo hàm của $F(x) = \int_0^{x^2} \cos t \, dt$.
11. Chỉ ra rằng $\int_1^\infty dx/x^2$ hội tụ, và tìm giá trị của nó. Tích phân $\int_1^\infty dx/x$ có hội tụ không? Sau đó dùng $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$ để tìm $\int_{-\infty}^{\infty} e^{-x^2/2} \, dx$.
12. Chỉ ra rằng $g(x) = \cos x$ biến $[0, 1]$ vào chính nó và $|g(x) - g(y)| \le \sin(1) \, |x - y|$ với $x$ và $y$ trong $[0, 1]$. Điều này nói gì về phép lặp $x_{k+1} = \cos x_k$? Sau đó làm hai bước của phương pháp Newton cho $x^2 - 2 = 0$ từ $x_0 = 1$.

## Đại số tuyến tính

13. Cho $\mathbf{u} = (1, 2, 2)$ và $\mathbf{v} = (2, -2, 1)$. Tìm độ dài của chúng và góc giữa chúng. Tìm tích có hướng $\mathbf{u} \times \mathbf{v}$ và diện tích của hình bình hành dựng trên $\mathbf{u}$ và $\mathbf{v}$. Sau đó tìm một phương trình của mặt phẳng qua gốc tọa độ chứa $\mathbf{u}$ và $\mathbf{v}$.
14. Cho $S$ quay mặt phẳng một góc $90^\circ$ ngược chiều kim đồng hồ quanh gốc tọa độ, và cho $T(x, y) = (x + 2y, 3y)$. Viết ma trận của $S$, $T$ và $T \circ S$. Tìm định thức của $T \circ S$ bằng hai cách. Diện tích của ảnh của hình vuông đơn vị qua $T \circ S$ là bao nhiêu? Ánh xạ $T \circ S$ có khả nghịch không?
15. Cho $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Tìm các trị riêng của nó và một cơ sở trực giao gồm các vectơ riêng. Viết dạng toàn phương $q(\mathbf{x}) = \mathbf{x}^{\mathsf T} A \mathbf{x}$, và quyết định $A$ có xác định dương không. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $q$ trên đường tròn đơn vị. Ma trận $B = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ có xác định dương không?
