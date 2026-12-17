---
title: Đáp án bài kiểm tra
source: content/G3-curves-and-surfaces/99-back/01-g3-answers.md
source_hash: "6e092a58"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:g3-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc ghi tên mục của N2, A1 hoặc A2 dạy kỹ năng đó. Nếu bạn sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Vận tốc là $\boldsymbol{\gamma}'(t) = (e^t(\cos t - \sin t), e^t(\sin t + \cos t), e^t)$. Bình phương của hai thành phần đầu cộng lại bằng $2e^{2t}$, nên $\lVert \boldsymbol{\gamma}'(t) \rVert^2 = 3e^{2t}$ và tốc độ là $\sqrt{3}\, e^t$. Độ dài là $\int_0^1 \sqrt{3}\, e^t \, dt = \sqrt{3}(e - 1)$. (N2, Mục 3.2.)
2. Tốc độ là $\lVert (-\sin t, \cos t, 1) \rVert = \sqrt{2}$, nên $s = \sqrt{2}\, t$ và $\boldsymbol{\beta}(s) = (\cos(s/\sqrt{2}), \sin(s/\sqrt{2}), s/\sqrt{2})$. Khi đó $\boldsymbol{\beta}''(s) = -\tfrac{1}{2}(\cos(s/\sqrt{2}), \sin(s/\sqrt{2}), 0)$, nên $\kappa = 1/2$ và $\mathbf{N} = -(\cos(s/\sqrt{2}), \sin(s/\sqrt{2}), 0)$. Trùng pháp tuyến là $\mathbf{B} = \mathbf{T} \times \mathbf{N} = \tfrac{1}{\sqrt{2}}(\sin(s/\sqrt{2}), -\cos(s/\sqrt{2}), 1)$, và $\mathbf{B}' = \tfrac{1}{2}(\cos(s/\sqrt{2}), \sin(s/\sqrt{2}), 0) = -\tfrac{1}{2}\mathbf{N}$. Với quy ước dấu của N2, $\mathbf{B}' = -\tau\mathbf{N}$, nên $\tau = 1/2$. (N2, các Mục 3.3 đến 3.5.)
3. $\mathbf{T}' = \kappa\mathbf{N}$, $\mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B}$ và $\mathbf{B}' = -\tau\mathbf{N}$. Phương trình thứ ba nói rằng $\mathbf{B}'$ là một bội của $\mathbf{N}$. Để thấy điều đó từ hệ khung, lấy đạo hàm $\mathbf{B} \cdot \mathbf{B} = 1$ để được $\mathbf{B}' \cdot \mathbf{B} = 0$, và lấy đạo hàm $\mathbf{B} \cdot \mathbf{T} = 0$ để được $\mathbf{B}' \cdot \mathbf{T} = -\mathbf{B} \cdot \kappa\mathbf{N} = 0$. Vậy $\mathbf{B}'$ không có thành phần nào dọc theo $\mathbf{T}$ hay $\mathbf{B}$. (N2, Mục 3.5.)
4. $h_x = 2x = 2$ và $h_y = -2y = -2$ tại $(1, 1)$, và $h(1, 1) = 0$. Mặt phẳng tiếp xúc là $z = 2(x - 1) - 2(y - 1)$, hay $2x - 2y - z = 0$. (N2, Mục 4.6.)
5. $\nabla f = (2x, 2y, -2z)$ chỉ bằng $\mathbf{0}$ tại gốc tọa độ, và $f(\mathbf{0}) = -1 \ne 0$. Vậy mọi điểm của tập mức là một điểm chính quy, và 0 là một giá trị chính quy. Không gian tiếp xúc tại $(1, 0, 0)$ là hạt nhân của $df$, gồm các vectơ trực giao với $\nabla f(1, 0, 0) = (2, 0, 0)$, nên nó là mặt phẳng $\{(0, b, c)\}$. (N2, Mục 8.6.)
6. $\nabla f = (2x + 3y, 3x + 2y)$ chỉ bằng $\mathbf{0}$ tại gốc tọa độ. Ma trận Hesse là $\begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix}$ với định thức $4 - 9 = -5 < 0$, nên gốc tọa độ là một điểm yên ngựa. (N2, các Mục 7.3 và 7.4.)
7. $\mathbf{x}_u = (1, 0, v)$ và $\mathbf{x}_v = (0, 1, u)$, nên $\mathbf{x}_u \times \mathbf{x}_v = (-v, -u, 1)$. Tại $(u, v) = (1, 2)$ nó bằng $(-2, -1, 1)$ với độ dài $\sqrt{6}$, và pháp tuyến đơn vị là $(-2, -1, 1)/\sqrt{6}$. (N2, Mục 14.2.)
8. $\lVert \mathbf{x}_\varphi \times \mathbf{x}_\theta \rVert = \sin\varphi$. Điều kiện $z = \cos\varphi \ge 1/2$ nghĩa là $0 \le \varphi \le \pi/3$. Diện tích là $\int_0^{2\pi} \int_0^{\pi/3} \sin\varphi \, d\varphi \, d\theta = 2\pi(1 - \cos(\pi/3)) = \pi$. (N2, Mục 14.3.)
9. Diện tích là $\tfrac{1}{2}\oint (x \, dy - y \, dx) = \tfrac{1}{2}\int_0^{2\pi} (ab\cos^2 t + ab\sin^2 t) \, dt = \pi ab$. (N2, Mục 13.5.)
10. Số vòng quấn là $\frac{1}{2\pi}\oint \frac{x \, dy - y \, dx}{x^2 + y^2} = \frac{1}{2\pi}\int_0^{2\pi} 2 \, dt = 2$: đường cong đi quanh gốc tọa độ hai lần. (N2, Mục 12.6.)
11. $\mathbf{u} \times \mathbf{v} = (6, -3, 1)$, nên vế trái bằng $36 + 9 + 1 = 46$. Vế phải bằng $5 \cdot 10 - 2^2 = 46$. Vế trái là bình phương diện tích của hình bình hành dựng trên $\mathbf{u}$ và $\mathbf{v}$. (A1, Mục 1.6.)
12. $Q = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}$. Các cột của nó là các vectơ đơn vị và trực giao với nhau, nên $Q^{\mathsf{T}} Q = I$, và $\det Q = \cos^2\theta + \sin^2\theta = 1$. Phép phản xạ $\operatorname{diag}(1, 1, -1)$ qua mặt phẳng $z = 0$ là trực giao với định thức $-1$. (A1, Mục 10.6.)
13. Đa thức đặc trưng là $(2 - \lambda)^2 - 1$, với các nghiệm 3 và 1. Các vectơ riêng đơn vị là $(1, 1)/\sqrt{2}$ cho 3 và $(1, -1)/\sqrt{2}$ cho 1, và chúng trực giao, đúng như định lý phổ nói. (A1, các Mục 12.1 và 12.2.)
14. $\lambda \langle \mathbf{v}, \mathbf{w} \rangle = \langle T\mathbf{v}, \mathbf{w} \rangle = \langle \mathbf{v}, T\mathbf{w} \rangle = \mu \langle \mathbf{v}, \mathbf{w} \rangle$, nên $(\lambda - \mu)\langle \mathbf{v}, \mathbf{w} \rangle = 0$, và $\lambda \ne \mu$ cho $\langle \mathbf{v}, \mathbf{w} \rangle = 0$. (A2, Mục 8.6; A1, Mục 12.1.)
15. Ma trận của $q$ là $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$, với các giá trị riêng 3 và $-1$. Vậy ký số có một dấu dương và một dấu âm, và $q$ không xác định dương: $q(1, -1) = -2$. (A2, Mục 10.4; A1, Mục 12.4.)
