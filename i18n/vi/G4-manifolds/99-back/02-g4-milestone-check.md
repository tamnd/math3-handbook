---
title: Bài kiểm tra cột mốc
source: content/G4-manifolds/99-back/02-g4-milestone-check.md
source_hash: "d46538b9"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra cột mốc của cuốn sách: định lý Stokes cho một đa tạp compact định hướng có biên, $\int_M d\omega = \int_{\partial M} \omega$, và ứng dụng đầu tiên của nó, các nhóm de Rham. Bài cũng kiểm tra các công cụ dẫn tới đó, với 15 câu hỏi: bốn nhóm cho các phần của cuốn sách và một nhóm cho cột mốc. Hầu hết mọi người cần khoảng hai giờ với bút chì. Đáp án nằm trong @sec:g4-milestone-answers, và mỗi đáp án nêu tên các mục cần đọc lại.

## Đa tạp và ánh xạ

1. Viết $[x : y : z]$ cho các điểm của $\mathbb{R}P^2$. Hãy cho ba bản đồ phủ $\mathbb{R}P^2$, cùng với miền xác định của chúng. Tìm ánh xạ chuyển từ bản đồ trên $\{x \ne 0\}$ sang bản đồ trên $\{y \ne 0\}$, miền xác định của nó và định thức Jacobi của nó. Vì sao tập bản đồ này trơn? Định thức có giữ một dấu trên phần giao không?
2. Chứng minh rằng $SO(3)$ là một đa tạp con nhúng compact của không gian $M(3, \mathbb{R}) = \mathbb{R}^9$ gồm các ma trận thực $3 \times 3$. Tìm số chiều của nó và các không gian tiếp xúc của nó tại $I$ và tại một phép quay $A$. Vì sao $SO(3)$ vừa mở vừa đóng trong $O(3)$?
3. Dùng một phân hoạch đơn vị để chứng minh rằng mỗi đa tạp trơn đều có một mêtric Riemann. Cùng phương pháp đó, áp dụng cho các trường vectơ địa phương không có không điểm, thất bại trên $S^2$. Tìm bước thất bại, và cho biết định lý nào chỉ ra rằng không thể sửa chữa được.

## Trường và phân thớ

4. Trên $\mathbb{R}^2$, cho $X = -y \, \partial_x + x \, \partial_y$ và $Y = \partial_x$. Tìm các dòng của $X$ và $Y$, và tính $[X, Y]$. Hai dòng có giao hoán không? Kiểm tra câu trả lời của bạn tại gốc tọa độ, với dòng của $Y$ trong thời gian $1$ và dòng của $X$ trong thời gian $\pi/2$, theo cả hai thứ tự.
5. Chứng minh rằng phân thớ tiếp xúc của $S^3$ là tầm thường. Định lý nào nói rằng $TS^2$ không tầm thường? Chứng minh rằng tổng của $TS^2$ và một phân thớ đường tầm thường là tầm thường, và giải thích vì sao điều này không mâu thuẫn với định lý đó.
6. Cho $X$ là trường của Câu 4 và $Z = x \, \partial_x - y \, \partial_y$. Tính các đạo hàm Lie dọc theo $X$ và dọc theo $Z$ của $1$-dạng $dx$, của dạng diện tích $dx \wedge dy$ và của mêtric $g = dx^2 + dy^2$. Trường nào trong hai trường bảo toàn diện tích? Trường nào là trường Killing?

## Dạng vi phân và tích phân

7. Trên $\mathbb{R}^2 \setminus \{0\}$, cho $\omega = (x \, dy - y \, dx)/(x^2 + y^2)$. Chứng minh rằng $d\omega = 0$. Tìm kéo lùi của $\omega$ bởi tọa độ cực, và bởi ánh xạ $F(x, y) = (x^2 - y^2, 2xy)$. Tìm $\int_C \omega$ trên đường tròn đơn vị $C$, đi ngược chiều kim đồng hồ, và kết luận rằng $\omega$ không khớp.
8. Những đa tạp nào sau đây định hướng được: $\mathbb{R}P^2$, $\mathbb{R}P^3$, dải Möbius mở, $T^2$ và $SO(3)$? Chứng minh câu trả lời của bạn cho $\mathbb{R}P^2$ và $\mathbb{R}P^3$ bằng ánh xạ xuyên tâm đối của mặt cầu.
9. Tìm $H^k(\mathbb{R}^3 \setminus \{0\})$ với mỗi $k$. Chứng minh rằng $\mathbb{R}^2 \setminus \{0\}$ và $\mathbb{R}^3 \setminus \{0\}$ không tương đương đồng luân. Chứng minh rằng $2$-dạng $(x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy)/(x^2 + y^2 + z^2)^{3/2}$ trên $\mathbb{R}^3 \setminus \{0\}$ đóng và không khớp.

## Tính khả tích và đối xứng

10. Với một số thực $a$, đặt $\theta = dz - a y \, dx - x \, dy$ và $D_a = \ker\theta$, một trường mặt phẳng trên $\mathbb{R}^3$. Tìm một khung của $D_a$ và móc của hai trường trong khung đó. Với những $a$ nào thì $D_a$ khả tích? Kiểm tra câu trả lời của bạn bằng $\theta \wedge d\theta$, và tìm các lá khi $D_a$ khả tích.
11. Cho $\mathbf{n} = (1, 1, 1)/\sqrt{3}$ và $K = \hat{\mathbf{n}}$. Tính $\exp(\frac{2\pi}{3} K)$ bằng công thức Rodrigues, và mô tả phép quay mà bạn nhận được. Tìm tất cả các $B \in \mathfrak{so}(3)$ có cùng hàm mũ đó.
12. Cho $\rho \colon S^3 \to SO(3)$, $\rho(q)(v) = q v \bar{q}$, là phủ kép. Tìm hai quaternion đơn vị mà $\rho$ biến thành phép quay của Câu 11. Vòng lặp $t \mapsto \exp(tK)$, $0 \le t \le 2\pi$, là đóng trong $SO(3)$. Hãy nâng nó lên $S^3$ từ $1$, và tìm điểm cuối. Các số Betti của $SO(3)$ là gì?

## Cột mốc

13. Cho $\eta = z \, dx \wedge dy$ trên $\mathbb{R}^3$. Tìm $\int_{S^2} \eta$, với định hướng hướng ra ngoài, từ hai bán cầu xem như các đồ thị, và tính lại bằng định lý Stokes trên quả cầu đơn vị đóng. Sau đó cho $T$ là mặt xuyến $\psi(u, v) = ((2 + \cos v)\cos u, (2 + \cos v)\sin u, \sin v)$ với định hướng hướng ra ngoài. Tìm $\int_T \eta$ từ $\psi$, và tính lại bằng định lý Stokes trên xuyến đặc. Thu hẹp của $\eta$ lên $T$ có khớp không?
14. Cho $U$ và $V$ là mặt xuyến $T^2$ bỏ đi đường tròn $\varphi = 0$ và bỏ đi đường tròn $\varphi = \pi$, theo các góc $(\theta, \varphi)$. Tìm các nhóm de Rham của $U$, $V$ và $U \cap V$. Dùng dãy Mayer-Vietoris của phủ này, cùng với hạng của mỗi ánh xạ, để tính $H^0(T^2)$, $H^1(T^2)$ và $H^2(T^2)$. Kết luận rằng $T^2$ và $S^2$ không vi phôi, và thậm chí không tương đương đồng luân.
15. Cho $F \colon S^2 \to S^2$ là ánh xạ $F(z) = z^3 - 3z$ trong bản đồ chiếu nổi, với $F(\infty) = \infty$. Tìm các điểm tới hạn của $F$, kể cả điểm $\infty$, và các giá trị tới hạn. Tính $\deg F$ từ các nghịch ảnh của $0$, và kiểm tra lại bằng các nghịch ảnh của $1$. Ánh xạ $F$ có đồng luân trơn với ánh xạ đồng nhất, với ánh xạ xuyên tâm đối hay với một ánh xạ hằng không?

## Bắt đầu từ đâu

Nếu bạn làm đúng từ 12 câu trở lên, trong đó có các Câu 13 đến 15, bạn đã đạt cột mốc, và bạn đã sẵn sàng cho các cuốn sách trong @sec:g4-where-next. Nếu bạn sai một câu, hãy đọc các mục mà đáp án của câu đó nêu tên, và làm lại câu đó. Nếu bạn sai từ hai câu trở lên trong cùng một nhóm, hãy đọc lại các chương của phần đó, cùng với các bài tập mức 2 của chúng.
