---
title: Đáp án bài kiểm tra
source: content/G2-classical-geometry/99-back/01-g2-answers.md
source_hash: "be73e3ba"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án cho @sec:g2-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc ghi tên mục dạy kỹ năng đó. Nếu bạn sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. $R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$: các cột của nó là ảnh của $\mathbf{e}_1$ và $\mathbf{e}_2$. Tích $R_\alpha R_\beta$ có phần tử $\cos\alpha\cos\beta - \sin\alpha\sin\beta = \cos(\alpha + \beta)$ ở góc trên bên trái và $\sin\alpha\cos\beta + \cos\alpha\sin\beta = \sin(\alpha + \beta)$ ngay bên dưới, và cột thứ hai suy ra theo cùng cách. Vậy $R_\alpha R_\beta = R_{\alpha + \beta}$. (A1, các Mục 3.1 và 3.2.)
2. $S\mathbf{u} = 2\mathbf{u}(\mathbf{u}^{\mathsf{T}}\mathbf{u}) - \mathbf{u} = \mathbf{u}$, vì $\mathbf{u}^{\mathsf{T}}\mathbf{u} = 1$. Với $\mathbf{w} = (-4/5, 3/5)$, ta có $\mathbf{u}^{\mathsf{T}}\mathbf{w} = 0$, nên $S\mathbf{w} = -\mathbf{w}$. Vậy $S$ là phép phản xạ qua đường thẳng đi qua $\mathbf{u}$. $S = \frac{1}{25}\begin{bmatrix} -7 & 24 \\ 24 & 7 \end{bmatrix}$, $S^{\mathsf{T}} S = I$ và $\det S = (-49 - 576)/625 = -1$. (A1, Mục 10.6.)
3. $(1, 2, 3) \times (0, 1, 1) = (2 \cdot 1 - 3 \cdot 1, 3 \cdot 0 - 1 \cdot 1, 1 \cdot 1 - 2 \cdot 0) = (-1, -1, 1)$. Các tích vô hướng của nó với hai vectơ là $-1 - 2 + 3 = 0$ và $-1 + 1 = 0$. (A1, Mục 1.6.)
4. Khai triển theo phần bù đại số dọc hàng thứ nhất: $1(1 \cdot 0 - 3 \cdot 1) - 2(0 \cdot 0 - 3 \cdot 2) + 1(0 \cdot 1 - 1 \cdot 2) = -3 + 12 - 2 = 7$. (A1, Mục 7.5.)
5. Đa thức đặc trưng là $(3 - \lambda)^2 - 1$, với các nghiệm 4 và 2. Các vectơ riêng đơn vị là $(1, 1)/\sqrt{2}$ cho 4 và $(1, -1)/\sqrt{2}$ cho 2, và chúng trực giao. (A1, các Mục 12.1 và 12.2.)
6. $\lVert Q\mathbf{x} \rVert^2 = (Q\mathbf{x})^{\mathsf{T}} Q\mathbf{x} = \mathbf{x}^{\mathsf{T}} Q^{\mathsf{T}} Q \mathbf{x} = \mathbf{x}^{\mathsf{T}}\mathbf{x} = \lVert \mathbf{x} \rVert^2$. Ngoài ra $1 = \det I = \det(Q^{\mathsf{T}})\det Q = (\det Q)^2$, nên $\det Q = \pm 1$. (A1, Mục 10.6.)
7. Phép tịnh tiến là $\begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Phép quay quanh $(1, 0)$ là phép tịnh tiến theo $(1, 0)$ sau phép quay quanh gốc tọa độ sau phép tịnh tiến theo $(-1, 0)$, nên ma trận của nó là $\begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 1 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Nó giữ nguyên $(1, 0, 1)$, đúng như phải thế. (A1, Mục 6.7.)
8. Đưa về bình phương đủ: $q = (x + y)^2 + y^2 - z^2$. Với các tọa độ mới $u = x + y$, $v = y$, $w = z$, dạng là $u^2 + v^2 - w^2$, nên ký số gồm hai dấu cộng và một dấu trừ, $(2, 1)$. Theo luật quán tính Sylvester, mọi dạng chéo khác của $q$ có cùng các dấu. (A2, Mục 10.4.)
9. $\mathbb{Z}/5\mathbb{Z}$ là một trường, vì 5 là số nguyên tố. $\mathbb{Z}/4\mathbb{Z}$ thì không: $2 \cdot 2 = 0$, nên 2 không có nghịch đảo. Trong $\mathbb{Z}/7\mathbb{Z}$, $3 \cdot 5 = 15 = 1$, nên nghịch đảo của 3 là 5. (A2, Mục 1.1.)
10. $s r s = r^{-1} = r^3$: một phép phản xạ đảo chiều của một phép quay. Các phép phản xạ là bốn phần tử $s$, $rs$, $r^2 s$ và $r^3 s$: hai phép qua các đường chéo và hai phép qua các đường thẳng đi qua trung điểm của các cạnh đối nhau. (A3, Mục 1.4.)
11. Mỗi mặt có thể được quay đến mỗi mặt khác, nên quỹ đạo có 6 phần tử. Khi đó $|G| = 6 \cdot 4 = 24$. (A3, các Mục 4.2 và 4.3.)
12. Cho $g(x) = ax + c$, nên $g^{-1}(x) = (x - c)/a$. Khi đó $g(g^{-1}(x) + b) = x + ab$, một phép tịnh tiến. Vậy mọi liên hợp của một phép tịnh tiến là một phép tịnh tiến, và $N$ chuẩn tắc. Với $g(x) = ax$, liên hợp của $x \mapsto x + b$ là $x \mapsto x + ab$. Nhóm $G$ là tích nửa trực tiếp của $N$ và nhóm các ánh xạ $x \mapsto ax$. (A3, các Mục 3.3 và 7.3.)
13. Có. Bốn phép quay tạo thành một nhóm con có chỉ số 2 trong một nhóm cấp 8. Một nhóm con có chỉ số 2 là chuẩn tắc, vì các lớp ghép trái và các lớp ghép phải của nó đều là chính nhóm con đó và phần bù của nó. (A3, Mục 3.3.)
14. Trong các tam giác $ABC$ và $ACB$, các cạnh $AB$ và $AC$ ứng với $AC$ và $AB$, vốn có cùng độ dài, và góc tại $A$ là cùng một góc. Theo trường hợp c.g.c, hai tam giác bằng nhau, với $B$ ứng với $C$. Vậy góc tại $B$ bằng góc tại $C$. (S16, Mục 2.3.)
15. Góc lớn nhất là góc đối diện với cạnh 7. $\cos C = (3^2 + 5^2 - 7^2)/(2 \cdot 3 \cdot 5) = -15/30 = -1/2$, nên $C = 120^\circ$. Tổng các góc là $180^\circ$, nên hai góc còn lại có tổng $60^\circ$. (S19, Mục 4.3; S16, Mục 3.4.)
