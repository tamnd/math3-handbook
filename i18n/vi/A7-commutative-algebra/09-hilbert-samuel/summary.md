---
title: "Tóm tắt"
source: content/A7-commutative-algebra/09-hilbert-samuel/summary.md
source_hash: "b5c22bed"
translator: agent
reviewed_by: ""
---

- Một vành phân bậc $S = \bigoplus S_n$ là Noether đúng khi $S_0$ là Noether và $S$ là một $S_0$-đại số hữu hạn sinh (@prop:hsam-graded-noetherian).
- Vành phân bậc liên kết $\operatorname{gr}_I(A)$ có các tầng $I^n/I^{n + 1}$. Với một siêu mặt tại gốc tọa độ, nó là vành đa thức modulo dạng bậc thấp nhất $f_s$, tức là vành của nón tiếp xúc (@lem:hsam-lowest-form).
- Trên một vành phân bậc sinh bởi $r$ phần tử bậc $1$ trên một vành Artin, chuỗi Hilbert là $N(t)/(1 - t)^r$ với một đa thức $N$, và hàm Hilbert là một đa thức với $n$ đủ lớn (@thm:hsam-hilbert). Mặt nón có $2n + 1$ và đường bậc ba xoắn có $3n + 1$.
- Với một iđêan định nghĩa $\mathfrak{q}$ của một vành địa phương Noether, $\ell(M/\mathfrak{q}^nM)$ là một đa thức với $n$ đủ lớn (@thm:hsam-samuel). Bậc $d(M)$ của nó không phụ thuộc vào $\mathfrak{q}$ (@prop:hsam-independent). Đường cong nút và đường cong lùi có $2n - 1$ với $n \ge 1$.
- Ta có $\dim A = d(A) = \delta(A)$: các xích iđêan nguyên tố, sự tăng trưởng và số phương trình ít nhất cho cùng một số (@thm:hsam-dimension).
- Đầy đủ hóa bảo toàn số chiều (@cor:hsam-completion). Chia cho $f \in \mathfrak{m}$ làm số chiều giảm nhiều nhất $1$, và giảm đúng $1$ nếu $f$ là một phần tử không là ước của không (@prop:hsam-hypersurface).
- Một hệ tham số là một dãy gồm $\dim A$ phần tử sinh ra một iđêan định nghĩa. Nó tồn tại, và các phần đầu của nó là các dãy làm giảm số chiều ở mỗi bước (@prop:hsam-parameters-exist).
- Bội là $d!$ nhân với hệ số của $n^d$. Nó là một số nguyên, nó cộng tính (@prop:hsam-multiplicity-rules), và với một siêu mặt thì nó là cấp của phương trình (@prop:hsam-plane-curve).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\ell(M)$ | độ dài của một môđun $M$, tức độ dài của một dãy hợp thành | @sec:hsam-opening |
| $\operatorname{gr}_I(A)$ | vành phân bậc liên kết của một iđêan $I$ của $A$, tổng của các tầng $I^n/I^{n+1}$ | @sec:hsam-graded |
| $S_+$ | iđêan của một vành phân bậc $S$ sinh bởi các phần tử bậc dương, tổng của các $S_n$ với $n \ge 1$ | @sec:hsam-graded |
| $\operatorname{ord}(g)$ | cấp của $g$ tại gốc tọa độ, bậc nhỏ nhất của một hạng tử của tử số | @sec:hsam-graded |
| $\mathfrak{M}$ | iđêan tối đại của vành địa phương của $k[x_1, \dots, x_r]$ tại gốc tọa độ | @sec:hsam-graded |
| $H_M(n)$ | hàm Hilbert của một môđun phân bậc $M$, độ dài của thành phần bậc $n$ | @sec:hsam-hilbert |
| $P_M$ | đa thức Hilbert của một môđun phân bậc $M$ | @sec:hsam-hilbert |
| $\operatorname{HS}_M(t)$ | chuỗi Hilbert của một môđun phân bậc $M$, tổng của các $H_M(n) t^n$ | @sec:hsam-hilbert |
| $\chi_{\mathfrak{q}, M}$ | đa thức Hilbert-Samuel của $M$ với iđêan định nghĩa $\mathfrak{q}$ | @sec:hsam-samuel |
| $d(M)$ | bậc của đa thức Hilbert-Samuel của một môđun $M$ | @sec:hsam-samuel |
| $\delta(A)$ | số phần tử sinh ít nhất của một iđêan định nghĩa của một vành địa phương $A$ | @sec:hsam-three |
| $e(\mathfrak{q}, M)$ | bội của $M$ với iđêan định nghĩa $\mathfrak{q}$ | @sec:hsam-multiplicity |
| $e(A)$ | bội của một vành địa phương $A$ | @sec:hsam-multiplicity |
