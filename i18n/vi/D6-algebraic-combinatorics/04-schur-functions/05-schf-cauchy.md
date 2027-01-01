---
title: "Cơ sở trực chuẩn"
source: content/D6-algebraic-combinatorics/04-schur-functions/05-schf-cauchy.md
source_hash: "a15481d4"
translator: agent
reviewed_by: ""
---

@sec:schf-bialternant đã chứng minh một đẳng thức theo $n$ biến mỗi loại. Giờ ta chuyển sang mọi biến và được **đẳng thức Cauchy**. Sau đó Chương 3 cho ta biết đẳng thức này có ý nghĩa gì đối với tích trong Hall.

::: theorem thm:schf-cauchy (Đẳng thức Cauchy) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Trong $\mathbb{Z}[\![x, y]\!]$,

$$ \sum_{\lambda} s_\lambda(x) \, s_\lambda(y) = \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} , $$ {#eq:schf-cauchy}

trong đó $\lambda$ chạy qua mọi phân hoạch. Với mỗi $n \ge 1$, đẳng thức này cũng đúng theo $x_1, \dots, x_n$ và $y_1, \dots, y_n$, với tổng theo các $\lambda$ sao cho $\ell(\lambda) \le n$.
:::

::: proof
Vế trái là một chuỗi: $s_\lambda(x) s_\lambda(y)$ có song bậc $(\lvert \lambda \rvert, \lvert \lambda \rvert)$, và với mỗi cỡ chỉ có hữu hạn $\lambda$. Cố định $n \ge 1$ và áp dụng $\pi_n$. Theo @lem:schf-first-column, các số hạng với $\ell(\lambda) > n$ trở thành $0$. Chứng minh của @thm:schf-bialternant đã chỉ ra trong các bước 3 và 4 rằng

$$ \prod_{i, j \le n} \frac{1}{1 - x_i y_j} = \sum_{\ell(\lambda) \le n} \tilde{s}_\lambda(x) \, \tilde{s}_\lambda(y) = \sum_{\ell(\lambda) \le n} s_\lambda(x_1, \dots, x_n) \, s_\lambda(y_1, \dots, y_n) . $$

Đây là khẳng định thứ hai. Vậy hai vế của @eq:schf-cauchy có cùng ảnh qua $\pi_n$. Hệ số của $x^\alpha y^\beta$ chỉ liên quan đến các biến xuất hiện trong $x^\alpha y^\beta$, và khi $n$ đủ lớn, các biến này nằm trong $n$ biến đầu tiên của mỗi loại. Vậy hai vế có cùng các hệ số, và chúng bằng nhau (@sec:hinn-kernel).
:::

Với một biến mỗi loại, chỉ còn lại các hình dạng một hàng $\lambda = (k)$. Khi đó $s_{(k)}(x_1) s_{(k)}(y_1) = x_1^k y_1^k$, và @eq:schf-cauchy trở thành chuỗi hình học của $1/(1 - x_1 y_1)$.

::: corollary cor:schf-orthonormal (Các hàm Schur trực chuẩn) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Với mỗi $d \ge 0$:

1. các $s_\lambda$ với $\lambda \vdash d$ lập thành một $\mathbb{Z}$-cơ sở trực chuẩn của $\Lambda^d$, tức là $\langle s_\lambda, s_\mu \rangle = 1$ nếu $\lambda = \mu$ và bằng $0$ trong các trường hợp khác;
2. mỗi $\mathbb{Z}$-cơ sở trực chuẩn của $\Lambda^d$ gồm các $\pm s_\lambda$ với $\lambda \vdash d$, mỗi $\lambda$ đúng một lần với một dấu;
3. với mọi phân hoạch $\mu \vdash d$, $h_\mu = \sum_{\lambda \vdash d} K_{\lambda\mu} \, s_\lambda$;
4. với mọi $\mu, \nu \vdash d$, $\langle h_\mu, h_\nu \rangle = \sum_{\lambda \vdash d} K_{\lambda\mu} K_{\lambda\nu}$.
:::

::: proof
1. Trong @thm:hinn-dual-bases, lấy cả hai họ bằng họ các $s_\lambda$. Các hàm này nằm trong $\Lambda^{\lvert \lambda \rvert}$ theo @prop:schf-symmetric, và @eq:schf-cauchy là @eq:hinn-dual-kernel cho chúng. Vậy với mỗi $d$, hai họ $(s_\lambda)_{\lambda \vdash d}$ và $(s_\lambda)_{\lambda \vdash d}$ là hai cơ sở đối ngẫu. Điều này nói rằng $\langle s_\lambda, s_\mu \rangle = 1$ với $\lambda = \mu$ và bằng $0$ trong các trường hợp khác. Theo phần 2 của cùng định lý đó, chúng lập thành một $\mathbb{Z}$-cơ sở của $\Lambda^d$, như @prop:schf-basis cũng đã chỉ ra.
2. Đây là @prop:hinn-orthonormal-unique với $u$ là cơ sở của phần 1.
3. Viết $h_\mu = \sum_\lambda c_\lambda s_\lambda$. Theo phần 1, $c_\lambda = \langle h_\mu, s_\lambda \rangle$. Theo @eq:schf-kostka, $s_\lambda = \sum_\nu K_{\lambda\nu} m_\nu$, và $\langle h_\mu, m_\nu \rangle$ bằng $1$ với $\nu = \mu$ và bằng $0$ trong các trường hợp khác (@def:hinn-hall-inner-product). Vậy $c_\lambda = K_{\lambda\mu}$.
4. Khai triển cả hai hàm theo phần 3 và dùng phần 1.
:::

Theo @eq:hinn-transition, $\langle h_\mu, h_\nu \rangle = N_{\mu\nu}$ là số bảng có tổng biên cho trước với tổng theo hàng $\mu$ và tổng theo cột $\nu$. Vậy phần 4 nói rằng số các bảng này bằng số các cặp bảng Young có cùng một hình dạng, với các trọng số $\mu$ và $\nu$. Với $\mu = \nu = (1^d)$, các bảng này là các ma trận hoán vị, và số đếm là $d! = \sum_{\lambda \vdash d} (f^\lambda)^2$, trong đó $f^\lambda = K_{\lambda, (1^d)}$ đếm các bảng Young chuẩn. Chương 6 cho một song ánh giải thích số đếm này.

::: check chk:schf-cauchy
1. Viết $h_{(2,1)}$ theo cơ sở Schur bằng phần 3, với các số Kostka cỡ $3$.
2. Kiểm tra phần 4 với $\mu = \nu = (2, 1)$: đếm các bảng có tổng biên cho trước với tổng theo hàng và tổng theo cột đều là $(2, 1)$.
3. Vì sao đẳng thức Cauchy theo $n$ biến mỗi loại chỉ là một tổng theo $\ell(\lambda) \le n$?
:::
