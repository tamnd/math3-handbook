---
title: Bạn đã sẵn sàng chưa?
source: content/G4-manifolds/00-front/02-g4-are-you-ready.md
source_hash: "10aa7b90"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ G1 Tôpô, A2 Đại số tuyến tính nâng cao và N2 Giải tích nhiều biến. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:g4-answers, và mỗi đáp án ghi tên mục của G1, A2 hoặc N2 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó ghi tên trước khi bạn đến chương của cuốn sách này cần đến kỹ năng đó. Các câu 1 đến 4 cần cho Chương 1 và 4. Các câu 5 đến 8 cần cho Chương 2, 7 và 8. Các câu 9 và 10 cần cho Chương 2 và 3, và các câu 11 đến 15 cần cho Chương 8 đến 10.

## Tôpô

1. Dán hai bản sao của đường thẳng thực tại mọi điểm trừ 0: trên $\mathbb{R} \times \{0, 1\}$, đồng nhất $(x, 0)$ với $(x, 1)$ với mọi $x \ne 0$. Chứng minh rằng mỗi điểm của không gian thương có một lân cận mở đồng phôi với $\mathbb{R}$, nhưng không gian thương không Hausdorff.
2. Chứng minh rằng một tập con compact $K$ của một không gian Hausdorff $X$ là đóng trong $X$. Sau đó tìm một tập con compact của không gian ở câu 1 mà không đóng.
3. Phủ $\mathbb{R}$ bởi các tập mở $U_1 = (-\infty, 1)$ và $U_2 = (-1, \infty)$. Tìm các hàm liên tục $\psi_1, \psi_2 \colon \mathbb{R} \to [0, 1]$ với $\psi_1 + \psi_2 = 1$, sao cho giá của $\psi_1$ nằm trong $U_1$ và giá của $\psi_2$ nằm trong $U_2$.
4. Chứng minh rằng $\mathbb{R}^n$ thỏa tiên đề đếm được thứ hai: tìm một cơ sở đếm được cho tôpô của nó.

## Đại số đa tuyến tính

5. Tìm cơ sở đối ngẫu của cơ sở $\mathbf{v}_1 = (1, 0)$, $\mathbf{v}_2 = (1, 1)$ của $\mathbb{R}^2$. Viết mỗi phiếm hàm của cơ sở đối ngẫu dưới dạng $(x, y) \mapsto ax + by$.
6. Số chiều của $\Lambda^2(\mathbb{R}^4)$ là bao nhiêu? Hãy cho một cơ sở.
7. Trên $\mathbb{R}^2$, cho $\alpha = dx + 2\, dy$ và $\beta = 3\, dx - dy$. Tính $\alpha \wedge \beta$ dưới dạng một bội của $dx \wedge dy$, và so sánh hệ số đó với một định thức.
8. Cho $\omega$ là một dạng song tuyến tính trên $\mathbb{R}^2$ với $\omega(\mathbf{u}, \mathbf{u}) = 0$ với mọi $\mathbf{u}$. Chứng minh rằng $\omega(\mathbf{u}, \mathbf{v}) = \omega(\mathbf{e}_1, \mathbf{e}_2)\det[\mathbf{u}\ \mathbf{v}]$, trong đó $[\mathbf{u}\ \mathbf{v}]$ là ma trận có các cột $\mathbf{u}$ và $\mathbf{v}$.

## Đạo hàm

9. Cho $F(x, y) = (x^2 - y^2, 2xy)$. Tại những điểm nào của $\mathbb{R}^2$ thì định lý hàm ngược cho một nghịch đảo địa phương của $F$? $F$ có đơn ánh trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ không?
10. Chứng minh rằng 6 là một giá trị chính quy của $f(x, y, z) = x^2 + 2y^2 + 3z^2$. Tìm mặt phẳng tiếp xúc của tập mức $f = 6$ tại điểm $(1, 1, 1)$.

## Tích phân và dạng vi phân

11. Tính $\iint_D e^{-(x^2 + y^2)} \, dA$, trong đó $D$ là đĩa đơn vị, bằng tọa độ cực.
12. Cho $C$ là đường tròn bán kính $r$ tâm tại gốc tọa độ, đi một vòng ngược chiều kim đồng hồ. Tính $\oint_C (x \, dy - y \, dx)$, và cho biết kết quả liên hệ thế nào với diện tích của đĩa.
13. Cho $f$ là một hàm thuộc lớp $C^2$ trên $\mathbb{R}^3$. Chứng minh rằng $\operatorname{curl} \nabla f = \mathbf{0}$. Chứng minh dùng định lý nào của giải tích?
14. Cho $\omega = y \, dx + z \, dy + x \, dz$ trên $\mathbb{R}^3$. Tính $d\omega$, và so sánh nó với rot của trường vectơ $(y, z, x)$.
15. Cho $S$ là nửa trên của mặt cầu đơn vị, với pháp tuyến hướng lên trên, và cho $\mathbf{F} = (-y, x, 0)$. Tính thông lượng của $\operatorname{curl} \mathbf{F}$ qua $S$ và tích phân đường của $\mathbf{F}$ dọc theo biên của $S$, và kiểm tra rằng hai giá trị bằng nhau.
