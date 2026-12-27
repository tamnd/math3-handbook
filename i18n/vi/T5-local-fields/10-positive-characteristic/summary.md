---
title: "Tóm tắt"
source: content/T5-local-fields/10-positive-characteristic/summary.md
source_hash: "fc4d06a9"
translator: agent
reviewed_by: ""
---

- Các chỗ của $\mathbb{F}_q(t)$ là các đa thức bất khả quy monic và $\infty$. Với $q$ lẻ, có một quy tắc duy nhất cho biết một chỗ phân rã, trơ hay phân nhánh trong một mở rộng bậc hai, và không có số nguyên tố đặc biệt $2$ (@prop:lpos-quadratic).
- Trường $\mathbb{F}_q((t))$ có đúng một mở rộng không tách được bậc $p$ trong một bao đóng đại số cho trước (@prop:lpos-inseparable).
- Mỗi mở rộng cyclic bậc $p$ của $\mathbb{F}_q((t))$ đến từ một phương trình $y^p - y = a$ với $a$ rút gọn. Cực điểm của phần tử rút gọn cho điểm nhảy $m$, và số mũ của iđêan sai phân là $(p - 1)(m + 1)$ (@thm:lpos-artin-schreier). Mỗi $m \geq 1$ với $p \nmid m$ là một điểm nhảy, nên có vô số mở rộng như vậy (@cor:lpos-infinitely-many).
- Với $q$ lẻ và hai đa thức bất khả quy monic khác nhau $P$ và $Q$, tích của hai ký hiệu là $(-1)^{\frac{q - 1}2\deg P\deg Q}$ (@thm:lpos-reciprocity). Chứng minh viết ký hiệu thành một lũy thừa của một kết thức.
- Hàm zeta của $\mathbb{F}_q[t]$ là $\frac1{1 - qu}$ với $u = q^{-s}$. Hàm L của $F(\sqrt g)$ là một đa thức có bậc không vượt quá $\deg g - 1$ (@prop:lpos-zeta).
- Các nghiệm của đa thức Carlitz $C_P(x)$ sinh ra một mở rộng Galois của $\mathbb{F}_q(t)$ có nhóm $(A/P)^\times$. Trong số các đa thức bất khả quy monic, chỉ có $P$ phân nhánh trong mở rộng này (@thm:lpos-carlitz).
- Nếu tổng các bậc nhỏ hơn số biến thì số nghiệm chung trên $\mathbb{F}_q$ chia hết cho $p$ (@thm:lpos-chevalley-warning). Vậy $\mathbb{F}_q$ là một trường $C_1$.
- Mỗi dạng bậc $d$ có nhiều hơn $d^2$ biến trên $\mathbb{F}_q((t))$ đều có một nghiệm không tầm thường (@thm:lpos-lang). Đối với $\mathbb{Q}_2$, điều này sai: dạng Terjanian bậc $4$ có $18$ biến và chỉ có nghiệm tầm thường (@thm:lpos-terjanian).

## Ký hiệu

Trong chương này, $A = \mathbb{F}_q[t]$ và $F = \mathbb{F}_q(t)$.

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lvert a \rvert$ | số $q^{\deg a}$ với một đa thức $a \neq 0$ | trang mở đầu chương |
| $\wp(y)$ | ánh xạ $y \mapsto y^p - y$ | @sec:lpos-artin-schreier |
| $c_0$ | một phần tử cố định của $\mathbb{F}_q$ có vết $1$ | @sec:lpos-artin-schreier |
| $\left(\frac ab\right)$ | ký hiệu bậc hai cho đa thức | @sec:lpos-reciprocity |
| $\chi(c)$ | bằng $1$ nếu $c \in \mathbb{F}_q^\times$ là một bình phương, và bằng $-1$ nếu không | @sec:lpos-reciprocity |
| $\operatorname{Res}(P, Q)$ | kết thức | @sec:lpos-reciprocity |
| $Z(u)$ | hàm zeta của $\mathbb{F}_q[t]$ viết thành một chuỗi theo $u$ | @sec:lpos-zeta |
| $L(u, g)$ | hàm L của mở rộng sinh bởi $\sqrt g$ | @sec:lpos-zeta |
| $C_a(x)$ | đa thức Carlitz ứng với $a \in A$ | @sec:lpos-carlitz |
| $\Lambda_P$ | tập các nghiệm của $C_P(x)$ | @sec:lpos-carlitz |

## Hai cột

| Câu hỏi | Trường $\mathbb{Q}$ hoặc $\mathbb{Q}_p$ | Trường $\mathbb{F}_q(t)$ hoặc $\mathbb{F}_q((t))$ |
| --- | --- | --- |
| các mở rộng bậc $p$ của trường địa phương | chỉ có hữu hạn mở rộng | có vô số mở rộng, và một trong số đó không tách được |
| các điểm nhảy ở bậc $p$ | không vượt quá $\frac{p\,e_K}{p - 1}$ | mọi $m \geq 1$ với $p \nmid m$ |
| các mở rộng không phân nhánh tại mọi phần tử nguyên tố | không có mở rộng nào bậc $n > 1$ | có một mở rộng hằng số với mỗi $n$ |
| giả thuyết Riemann | chưa có chứng minh đã được bình duyệt (tháng 12 năm 2026) | đã được Weil chứng minh |
| nhóm $(R/P)^\times$ với vai trò nhóm Galois | các căn của đơn vị | các nghiệm của $C_P(x)$ |
| các dạng bậc $4$ có $17$ biến | với $p = 2$, có thể chỉ có nghiệm tầm thường | luôn có một nghiệm không tầm thường |
