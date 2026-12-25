---
title: "Dạng toàn phương và mở rộng Friedrichs"
source: content/N12-spectral-theory/06-quadratic-forms/index.md
source_hash: "3dd99146"
translator: agent
reviewed_by: ""
---

Các mode dao động của một cái trống là các hàm riêng của $-\Delta$ với $u = 0$ trên biên. Trên một miền có góc lõm, miền xác định của toán tử không nằm trong $H^2$, nhưng năng lượng $\int |\nabla u|^2$ thì dễ viết ra (@fig:qfrm-opening).

::: figure fig:qfrm-opening {fig=n12-qfrm-opening width=0.95}
Miền hình chữ L ghép từ ba hình vuông đơn vị, với các đường mức của hàm riêng Dirichlet đầu tiên của nó. Gần góc lõm, hàm riêng tăng như $r^{2/3}$. Trị riêng đầu tiên vào khoảng $9.6397$.
:::

Chương này dựng các toán tử tự liên hợp từ các năng lượng. Mỗi dạng đóng bị chặn dưới là $\langle u, A u \rangle$ với đúng một toán tử tự liên hợp $A$, nên mọi toán tử đối xứng bị chặn một phía đều có một mở rộng Friedrichs. Với $-\Delta$ trên $C_c^\infty(U)$, đó là toán tử Laplace Dirichlet. Nó có giải thức compact khi $U$ bị chặn và có một nửa nhóm nhiệt dương, và phần tử hữu hạn tính được các trị riêng của nó.

## Mục tiêu

Sau chương này bạn có thể:

- xét xem một dạng có đóng hoặc đóng hóa được hay không;
- dựng toán tử của một dạng đóng và mở rộng Friedrichs của một toán tử đối xứng bị chặn một phía;
- chứng minh rằng toán tử Laplace Dirichlet của một tập mở bị chặn có một cơ sở trực chuẩn gồm các hàm riêng;
- kiểm tra tính dương của một nửa nhóm nhiệt bằng tiêu chuẩn của Beurling và Deny;
- đặt các điều kiện Dirichlet, Neumann và Robin bằng các dạng, và tính các trị riêng bằng phần tử hữu hạn.

## Kiến thức cần có

Bạn cần các toán tử tự liên hợp và các mở rộng của $-\frac{d^2}{dx^2}$ (@sec:sadj-extensions), định lý phổ (@thm:spub-spectral) cùng với giải thức compact, và công thức Euler (@prop:ston-euler). Bạn cũng cần các không gian Sobolev trên $\mathbb{R}^n$ (@def:tdis-sobolev), định lý Riesz-Fréchet và định lý Kolmogorov-Riesz.

Trong chương này, $\mathcal{H}$ là một không gian Hilbert phức với tích trong $\langle x, y \rangle$, tuyến tính theo $y$. Với một toán tử $A$, $R(z) = (z - A)^{-1}$, và $\hat u(\xi) = \int u(x) e^{-2\pi i x \cdot \xi} \, dx$ là phép biến đổi Fourier. Một dạng được viết là $q(u, v)$, và $q(u) = q(u, u)$.
