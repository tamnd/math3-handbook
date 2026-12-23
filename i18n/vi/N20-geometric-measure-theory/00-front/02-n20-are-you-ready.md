---
title: "Bạn đã sẵn sàng chưa?"
source: content/N20-geometric-measure-theory/00-front/02-n20-are-you-ready.md
source_hash: "0b7eb8a0"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ N11 Phương trình eliptic, từ G4 Đa tạp và từ các cuốn sách trước chúng. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:n20-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1 đến 4 và 14 cần cho Chương 1, và Câu 6 cho Chương 2. Câu 5, 10, 11 và 12 cần cho Chương 3, và Câu 13 cho Chương 4. Câu 9 cần cho Chương 8, Câu 15 cho Chương 10, và Câu 7 và 8 cho Chương 11.

## Độ đo

1. Tập Cantor $C$ gồm hai bản sao của chính nó, mỗi bản nhỏ đi 3 lần. Số chiều Hausdorff $s$ của nó là bao nhiêu? Khi phóng to một tập lên 3 lần, $\mathcal{H}^s$ của nó tăng lên bao nhiêu lần?
2. Cho $f$ bằng 1 trên hình vuông $[0, 1]^2$ và bằng 0 bên ngoài nó. Hãy tìm giới hạn của các trung bình của $f$ trên các hình tròn nhỏ quanh một điểm trong, quanh trung điểm của một cạnh và quanh một đỉnh. Định lý vi phân Lebesgue nói gì về các giới hạn này?
3. Xét các khoảng $(0, 2)$, $(1, 4)$, $(3, 5)$ và $(4.5, 8)$. Hãy chọn các khoảng rời nhau như trong chứng minh của bổ đề phủ Vitali, khoảng dài nhất trước. Hãy kiểm tra rằng các khoảng được chọn, khi phóng to 3 lần quanh tâm của chúng, phủ được hợp của các khoảng đã cho.
4. Cho $\mu_j$ là độ đo trên $\mathbb{R}$ có khối lượng $1/j$ tại mỗi điểm $1/j, 2/j, \ldots, j/j$. Cho $\nu_j$ là khối lượng đơn vị đặt tại điểm $j$. Với một hàm liên tục $f$ có giá compact, hãy tìm giới hạn của $\int f \, d\mu_j$ và của $\int f \, d\nu_j$. Khối lượng của $\nu_j$ đi đâu?
5. Cho $f(x) = \max(1 - |x|, 0)$ trên $\mathbb{R}^2$. Các tập $\{f > t\}$ với $0 < t < 1$ là gì? Hãy tìm $\int f \, dx$ bằng công thức bánh nhiều tầng.

## Đạo hàm yếu và phương trình eliptic

6. Đạo hàm yếu của $|x|$ trên $(-1, 1)$ là gì? Hãy chứng minh rằng hàm bằng 0 trên $(-1, 0)$ và bằng 1 trên $(0, 1)$ không có đạo hàm yếu trong $L^1_{\mathrm{loc}}(-1, 1)$. Đạo hàm của nó theo nghĩa phân bố là gì?
7. Cho $u$ là một nghiệm yếu của $-\operatorname{div}(A\nabla u) = 0$ trong hình cầu đơn vị với $|u| \le 1$. Ma trận $A$ đo được, và các hằng số eliptic của nó là 1 và 4. Định lý De Giorgi-Nash-Moser nói gì về $u$ trong hình cầu bán kính $1/2$? Các hằng số của định lý phụ thuộc vào những gì?
8. Hãy viết diện tích của đồ thị của $u$ trên một miền phẳng $U$. Hàm $u \in C^2(U)$ thỏa mãn phương trình nào nếu đồ thị của nó có diện tích nhỏ nhất với các giá trị biên của nó? Các hàm $ax + by + c$ và $x^2 + y^2$ có thỏa mãn phương trình đó không?

## Dạng vi phân và đa tạp con

9. Cho $\omega = x \, dy - y \, dx$ trên $\mathbb{R}^2$. Hãy tìm $d\omega$, và tìm tích phân của $\omega$ trên đường tròn đơn vị bằng định lý Stokes.
10. Cho $f(r, \theta) = (r\cos\theta, r\sin\theta)$. Hãy tìm dạng kéo lùi $f^*(dx \wedge dy)$.
11. Cho $F(x, y, z) = x^2 + y^2 - z^2$. Với những $c$ nào thì $c$ là một giá trị chính quy của $F$? Điều gì không ổn khi $c = 0$?
12. Hãy tìm diện tích của hình bình hành trong $\mathbb{R}^3$ có các cạnh $(1, 0, 2)$ và $(0, 1, 2)$ bằng hai cách: từ ba định thức con cỡ $2 \times 2$ của nó, và từ ma trận các tích vô hướng của các cạnh.

## Tính compact và hàm điều hòa

13. Các hàm $f_j : [0, 1] \to [0, 1]$ đều thỏa mãn $|f_j(x) - f_j(y)| \le |x - y|$. Định lý Arzelà-Ascoli cho điều gì? Bạn biết gì về giới hạn?
14. Cho $\ell_j$ là các phiếm hàm tuyến tính có chuẩn không quá 1 trên một không gian Banach khả ly. Định lý Banach-Alaoglu nói gì về một dãy con? Có thể nào mọi $\ell_j$ có chuẩn 1 mà giới hạn bằng 0 không?
15. Một hàm $u$ điều hòa ở lân cận của hình tròn đơn vị đóng, và $u(\cos\theta, \sin\theta) = \cos^2\theta$. Hãy tìm $u(0)$. Một hàm khác $v$ điều hòa trên cả mặt phẳng với $|v| \le 1$. Hãy chặn $|\nabla v(0)|$ bằng một hình tròn bán kính $R$, rồi cho $R \to \infty$. Từ đó suy ra điều gì về $v$?
