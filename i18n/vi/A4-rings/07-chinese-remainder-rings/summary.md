---
title: Tóm tắt
source: content/A4-rings/07-chinese-remainder-rings/summary.md
source_hash: "68c231ea"
translator: agent
reviewed_by: ""
---

- Hai iđêan $I$ và $J$ của một vành giao hoán nguyên tố cùng nhau khi $I + J = R$, nghĩa là khi $a + b = 1$ với một $a \in I$ và một $b \in J$ nào đó (@def:rcrt-coprime). Trong $\mathbb{Z}$ điều này là $\gcd(m, n) = 1$, và trong $F[x]$ nó có nghĩa là không có nhân tử chung. Trong $\mathbb{Z}[x]$ các phần tử $2$ và $x$ có ước chung lớn nhất $1$, nhưng $(2)$ và $(x)$ không nguyên tố cùng nhau.
- Các iđêan tối đại khác nhau thì nguyên tố cùng nhau, và một iđêan nguyên tố cùng nhau với mỗi $J_1, \dots, J_k$ thì nguyên tố cùng nhau với tích của chúng (@lem:rcrt-coprime-product). Với các iđêan đôi một nguyên tố cùng nhau, tích bằng giao (@prop:rcrt-product-inter).
- Định lý phần dư Trung Hoa: với các iđêan đôi một nguyên tố cùng nhau, $R/(I_1 \cdots I_k) \cong R/I_1 \times \dots \times R/I_k$ (@thm:rcrt-crt). Chứng minh dựng các phần tử $e_i$ bằng $1$ modulo $I_i$ và bằng $0$ modulo các iđêan khác. Các lớp của chúng là các phần tử lũy đẳng với $e_i e_j = 0$ và có tổng bằng $1$. Khi các iđêan không nguyên tố cùng nhau, định lý không đúng: $\mathbb{Z}/4 \not\cong \mathbb{Z}/2 \times \mathbb{Z}/2$.
- Với $R = \mathbb{Z}$, định lý là định lý phần dư Trung Hoa của F1, dưới dạng một đẳng cấu vành (@cor:rcrt-f1). Các phần tử $e_i = u_i M/m_i$ giải mọi hệ có cùng các môđun (@alg:rcrt-integers). Với các môđun $3$, $5$, $7$, chúng là $70$, $21$ và $15$.
- Trong một tích của các vành, các phần tử khả nghịch, các iđêan và các phần tử lũy đẳng là các bộ gồm các phần tử khả nghịch, các iđêan và các phần tử lũy đẳng của các nhân tử (@def:rcrt-product-ring, @prop:rcrt-units-product). Một phần tử lũy đẳng $e \neq 0, 1$ tách một vành thành $R \cong R/(1 - e) \times R/(e)$ (@prop:rcrt-idempotent-split). Một miền nguyên không có phần tử lũy đẳng như vậy.
- Với $F[x]$ và các iđêan $(x - a_i)$, định lý là nội suy Lagrange, và các $e_i$ là các đa thức cơ sở Lagrange (@thm:rcrt-interpolation, @alg:rcrt-polynomials). Các iđêan $(x - a_i)^{m_i}$ cho nội suy Hermite, với các giá trị cho trước của các đạo hàm (@cor:rcrt-hermite).
- Một phép tính trong $\mathbb{Z}$ có thể chạy modulo nhiều số nguyên tố và được dựng lại ở cuối, khi kết quả nằm giữa $0$ và $M$, hoặc giữa $-M/2$ và $M/2$. Việc dựng lại tốn một bội của $k^2$ phép toán trên từ với $k$ số nguyên tố, và phương pháp Garner dựng lại số theo từng chữ số.
- Với $n = p_1^{k_1} \cdots p_r^{k_r}$, $(\mathbb{Z}/n)^\times$ là tích của các nhóm $(\mathbb{Z}/p_i^{k_i})^\times$, điều này cho công thức của $\varphi(n)$. $\mathbb{Z}/n$ có $2^r$ phần tử lũy đẳng (@prop:rcrt-idempotents-zn). Với $n$ lẻ nó có $2^r$ căn bậc hai của $1$, và các lũy thừa của $2$ thêm một nhân tử $1$, $2$ hoặc $4$ (@prop:rcrt-square-roots).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I + J = R$ | các iđêan $I$ và $J$ nguyên tố cùng nhau | @sec:rcrt-coprime |
| $R_1 \times \dots \times R_k$ | tích của các vành $R_1, \dots, R_k$, với các phép toán tại từng vị trí | @sec:rcrt-products |
| $e_i$ | phần tử bằng $1$ modulo $I_i$ và bằng $0$ modulo các iđêan khác | @sec:rcrt-theorem |
| $R^\times$ | nhóm các phần tử khả nghịch của một vành $R$ | @sec:rcrt-products |
| $l_i$ | đa thức cơ sở Lagrange của nút $a_i$ | @sec:rcrt-interpolation |
