---
title: "Đáp án bài kiểm tra"
source: content/G8-riemannian-geometry/99-back/01-g8-answers.md
source_hash: "9b1581a2"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:g8-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. Với một mêtric $dr^2 + f(r)^2 \, d\theta^2$, độ cong là $K = -f''/f$, nên ở đây $K = -1$. Đường tròn có độ dài $2\pi\sinh 1 = 7.384$, và đĩa có diện tích $2\pi\int_0^1 \sinh r \, dr = 2\pi(\cosh 1 - 1) = 3.412$. Trong mặt phẳng các giá trị nhỏ hơn, là $2\pi = 6.283$ và $\pi = 3.142$. (G3, các Mục 4.3 và 8.7.)
2. Trải mặt trụ ra thành một mặt phẳng. Các đường trắc địa là các đường cong $(\cos 2\pi kt, \sin 2\pi kt, t)$ với $0 \le t \le 1$, mỗi số nguyên $k$ cho một đường, và độ dài là $\sqrt{1 + 4\pi^2k^2}$. Đường cong ngắn nhất là đoạn thẳng với $k = 0$, có độ dài 1. Câu trả lời cuối là có: mỗi đường trắc địa là đường cong ngắn nhất giữa hai điểm bất kỳ của nó đủ gần nhau. (G3, các Mục 8.3 và 8.6.)
3. Góc này là tích phân của $K$ trên chỏm cầu phía bắc của đường tròn, tức là diện tích của chỏm cầu. Nó bằng $2\pi(1 - \sin 30°) = \pi$. Vậy khi trở về, vectơ đã quay một góc $180°$, và nó chỉ theo hướng ngược lại. (G3, Mục 9.5.)
4. Theo định lý Gauss-Bonnet, tổng các góc bằng $\pi$ cộng với tích phân của $K$, nên diện tích là $\pi - 3\pi/4 = \pi/4$. Một mặt giống 2 có đặc trưng Euler $-2$, nên tích phân của $K$ trên mặt đó là $-4\pi$. Vậy $K < 0$ tại một điểm nào đó. (G3, các Mục 9.4, 10.3 và 10.5.)
5. Theo hệ thức Clairaut, tích $\rho\cos\theta$ không đổi dọc theo đường trắc địa, trong đó $\rho$ là khoảng cách đến trục và $\theta$ là góc với vĩ tuyến. Hằng số này là $2\cos 60° = 1$. Vì $\cos\theta \le 1$, khoảng cách $\rho$ ít nhất là 1 tại mỗi điểm của đường trắc địa. (G3, Mục 8.4.)
6. Vi phân $dF = 2x \, dx + 2y \, dy - 2z \, dz$ chỉ bằng 0 tại gốc tọa độ, nơi $F = 0$. Vậy với mỗi $s \ne 0$, tập mức là một mặt theo định lý về các giá trị chính quy. Với $s = 0$ nó là một mặt nón kép, và nó không phải là một mặt ở gần gốc tọa độ. Mặt phẳng tiếp xúc tại $p$ là hạt nhân của $dF_p$, gồm các vectơ $(u, v, w)$ với $au + bv - cw = 0$. (G4, Mục 3.5.)
7. Ta có $[X, Y]f = \partial_x(x \, \partial_y f) - x \, \partial_y\partial_x f = \partial_y f$, nên $[X, Y] = \partial_y$. Trường này khác 0, nên các dòng không giao hoán. Với $\alpha = dy$, vế trái là 0. Ở vế phải $\alpha(Y) = x$ và $\alpha(X) = 0$, nên vế phải là $X(x) - 0 - dy(\partial_y) = 1 - 1 = 0$. (G4, các Mục 5.6 và 8.4.)
8. Gradient $V$ thỏa mãn $g(V, W) = d\theta(W)$ với mỗi $W$. Vậy $V = r^{-2} \, \partial_\theta$, vì $g(\partial_\theta, \partial_\theta) = r^2$ và $\partial_r$ trực giao với $\partial_\theta$. Độ dài của nó là $r^{-2} \cdot r = 1/r$. Gradient phụ thuộc vào mêtric, và $\partial_\theta$ có độ dài $r$ chứ không phải 1. (G4, Mục 7.4.)
9. Dòng của $\partial_x$ là $(x + t, y)$, và nó làm thay đổi thừa số $1 + x^2 + y^2$. Đạo hàm Lie của $g$ là $2x(dx^2 + dy^2)$, khác 0, nên $\partial_x$ không phải là một trường Killing. Dòng của trường thứ hai là nhóm các phép quay quanh gốc tọa độ. Chúng bảo toàn $x^2 + y^2$ và $dx^2 + dy^2$, nên trường thứ hai là một trường Killing. (G4, Mục 7.7.)
10. Vì $A^2 = -I$, ta có $e^{tA} = I\cos t + A\sin t$, phép quay với góc $t$. Các phép quay quanh trục thứ ba giữ cố định $e_3$, và chúng tạo thành một nhóm con là một bản sao của $SO(2)$. Vì $SO(3)$ tác động bắc cầu lên $S^2$, định lý nói rằng $S^2$ vi phôi với $SO(3)/SO(2)$. (G4, các Mục 12.4 và 12.6.)
11. Đồng nhất thức Green khi không có biên cho $\int_M f \, \Delta f \, dV_g = -\int_M |\nabla f|^2 \, dV_g$. Vế trái là $-\lambda\int_M f^2 \, dV_g$. Vì $f$ không đồng nhất bằng $0$, ta được $\lambda = \int |\nabla f|^2 / \int f^2 \ge 0$. Nếu $\lambda = 0$ thì $\nabla f = 0$, và $f$ là hằng, vì $M$ liên thông. (G4, Mục 9.7.)
12. Nhóm của một tích là tích của các nhóm, và $S^2$ đơn liên, nên $\pi_1(S^1 \times S^2) = \mathbb{Z}$. Phủ phổ dụng là $\mathbb{R} \times S^2$, không compact. Không gian xạ ảnh $\mathbb{R}P^3$ là thương của $S^3$ theo $x \mapsto -x$, nên nhóm của nó là $\mathbb{Z}/2$ và phủ phổ dụng của nó là $S^3$, vốn compact. Phủ phổ dụng của một đa tạp compact là compact đúng khi nhóm này hữu hạn. (G5, các Mục 2.4, 2.6, 4.4 và 4.5.)
13. Mặt cầu $S^2$ đơn liên, nên ánh xạ nâng được thành một ánh xạ từ $S^2$ đến phủ phổ dụng $\mathbb{R}^2$ của mặt xuyến. Trong $\mathbb{R}^2$, ánh xạ nâng có thể co về một điểm dọc theo các đoạn thẳng. Hình chiếu của phép đồng luân này là phép đồng luân cần tìm. (G5, Mục 4.3.)
14. Với $q = 1$ ta có $T^k(z, w) = (i^kz, i^kw)$. Nếu nó giữ cố định $(z, w)$ thì $(i^k - 1)z = (i^k - 1)w = 0$. Vì $z$ và $w$ không cùng bằng 0, điều này cho $i^k = 1$, và $T^k$ là ánh xạ đồng nhất. Nhóm có cấp 4 và tác động tự do lên không gian đơn liên $S^3$, nên thương có nhóm cơ bản $\mathbb{Z}/4$. Với $q = 2$ ta được $T^2(z, w) = (-z, w)$, không phải là ánh xạ đồng nhất và giữ cố định mỗi điểm $(0, w)$. Vậy tác động không tự do. (G5, Mục 4.4.)
15. Mặt cầu có đặc trưng Euler 2, và mặt phẳng xạ ảnh có đặc trưng Euler 1. Mặt xuyến và chai Klein có đặc trưng Euler 0. Các mặt khác có đặc trưng Euler âm. Mặt cầu và mặt xuyến định hướng được, còn hai mặt kia thì không. (G5, Mục 5.6.)
