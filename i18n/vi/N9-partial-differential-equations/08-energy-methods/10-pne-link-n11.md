---
title: "Liên kết: không gian Sobolev"
source: content/N9-partial-differential-equations/08-energy-methods/10-pne-link-n11.md
source_hash: "2f4d223c"
translator: agent
reviewed_by: ""
---

Mục này cho thấy không gian năng lượng dẫn tới đâu.

## Không gian đằng sau năng lượng {#sec:pne-n11-link}

N11 xây dựng cả một họ các không gian hàm có đạo hàm yếu trong $L^2(U)$, đó là các không gian Sobolev. Không gian năng lượng $V(U)$ là một trong số đó, và ở đó nó được gọi là $H_0^1(U)$. Từ đó @thm:pne-weak được mở rộng theo ba hướng.

*Các phương trình khác.* Cho hệ số dẫn nhiệt phụ thuộc vào vị trí và hướng, dưới dạng một ma trận $A(x)$. Các phần tử của ma trận này đo được và bị chặn, và $\xi \cdot A(x) \xi \ge a_0 |\xi|^2$ với một $a_0 > 0$ nào đó. Phương trình là $-\operatorname{div}(A \nabla u) = f$. Dạng yếu của nó là $B(u, v) = \int_U f v \, dx$ với $B(u, v) = \int_U A \nabla u \cdot \nabla v \, dx$. Nếu $A$ không đối xứng thì $B$ không phải là một tích trong. Nhưng định lý Lax-Milgram (@thm:hilb-lax-milgram) cho đúng một nghiệm $u \in V(U)$.

*Giá trị biên.* Một hàm thuộc $H^1(U)$ có giá trị trên một biên trơn theo một nghĩa chính xác. Hàm $g$ của Hadamard không nằm trong số các giá trị biên đó.

*Độ trơn.* Nếu $f$ và $\partial U$ trơn thì nghiệm yếu trơn đến tận biên. Vậy sự tồn tại trong không gian năng lượng, cùng với định lý này, cho các nghiệm cổ điển.

::: check chk:pne-n11-link
1. Cho $U = (0, 1)$ và cho $u \in C^1[0, 1]$ với $u(0) = u(1) = 0$. Có đúng là $\max |u| \le D(u)^{1/2}$ không?
2. Điều kiện $a_0 > 0$ cho ta điều gì, và điều gì có thể xảy ra khi $a_0 = 0$?
:::
