---
title: "Trị riêng của các toán tử elliptic"
source: content/N12-spectral-theory/09-min-max/08-mmax-n11-link.md
source_hash: "5d854ca0"
translator: agent
reviewed_by: ""
---

## Nguyên lý min-max trong N11 {#sec:mmax-link-n11 link=N11}

Chương 8 của N11 làm việc với các dạng $a$ và $\langle \cdot, \cdot \rangle_\rho$ của @eq:eei-forms trên $H_0^1(U)$ với $U$ bị chặn. Trong $L^2(U, \rho \, dx)$, dạng $a$ đóng và bị chặn dưới, và toán tử $\rho^{-1}(-\operatorname{div}(A \nabla \cdot) + c)$ của nó có giải thức compact. Vậy @eq:eei-minmax là @thm:mmax-min-max với $\Sigma = \infty$, và giá trị nhỏ nhất đạt được. @cor:eei-monotone là @cor:mmax-monotone: trong phần 1 các dạng tăng trên cùng một không gian, và trong phần 2, với $c \ge 0$, mỗi thương Rayleigh giảm khi $\rho$ tăng. Các trị riêng Neumann của @prop:eei-neumann có được từ cùng nguyên lý ấy trên $H^1(U)$. Chúng không đơn điệu theo $U$ (@pit:eei-neumann-monotone), nên @thm:mmax-bracketing dùng điều kiện Neumann chỉ trên những mảnh cùng nhau phủ $U$.

Cận của Courant cho số miền nút, @thm:eei-courant, cũng là một lập luận min-max. Theo @lem:eei-piece, các hạn chế của một hàm riêng ứng với $\lambda_k$ trên $m$ miền nút sinh ra một không gian con $m$ chiều của $H_0^1(U)$, và ở đó thương Rayleigh không quá $\lambda_k$. Công thức Hadamard @prop:eei-hadamard cho biết một trị riêng đơn thay đổi thế nào theo miền, và @eq:eei-faber-krahn cho một cận dưới của $\lambda_1$ theo diện tích. Về mặt tính toán, @cor:eei-min-max cho các cận dưới của $\lambda_1$ từ các hàm dương, không cần khoảng hở $\nu$ như trong @thm:mmax-temple, và @eq:eei-weyl-two thêm số hạng biên vào @exr:mmax-weyl-box.

::: check chk:mmax-link-n11
1. Cho $c \ge 0$ và $\rho \le \tilde \rho$. Chứng minh từ @eq:eei-minmax rằng $\lambda_k \ge \tilde \lambda_k$.
2. Vì sao giá trị nhỏ nhất trong @eq:eei-minmax tồn tại, trong khi @eq:mmax-mu là một cận dưới đúng?
:::
