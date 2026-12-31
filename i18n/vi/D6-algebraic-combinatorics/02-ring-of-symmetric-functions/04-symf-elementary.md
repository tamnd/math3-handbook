---
title: "Định lý cơ bản"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/04-symf-elementary.md
source_hash: "1b0b0efa"
translator: agent
reviewed_by: ""
---

Phần mở đầu cần một sự kiện: một biểu thức đối xứng theo các nghiệm của một đa thức monic có hệ số nguyên là một số nguyên. Lý do là mọi hàm đối xứng là một đa thức với hệ số nguyên theo các hàm đối xứng sơ cấp. Mục này chứng minh điều đó bằng một ma trận gồm các số 0 và 1.

::: definition def:symf-elementary (Hàm đối xứng sơ cấp) {lean="none: Mathlib chỉ có esymm theo hữu hạn biến"}
Với $k \ge 1$, **hàm đối xứng sơ cấp** $e_k = m_{1^k}$ là tổng của mọi tích của $k$ biến khác nhau. Ta đặt $e_0 = 1$. Với một phân hoạch $\lambda$, ta viết $e_\lambda = e_{\lambda_1} e_{\lambda_2} \cdots e_{\lambda_\ell}$, với $e_\emptyset = 1$.
:::

Vậy $e_1 = m_1$, $e_2 = \sum_{i < j} x_i x_j$, và $e_\lambda \in \Lambda^{\lvert \lambda \rvert}$. Trong $n$ biến, $\pi_n(e_k) = 0$ với $k > n$, và

$$ (t - x_1)(t - x_2) \cdots (t - x_n) = t^n - e_1 t^{n-1} + e_2 t^{n-2} - \cdots + (-1)^n e_n , $$ {#eq:symf-vieta}

trong đó $e_k$ có nghĩa là $e_k(x_1, \dots, x_n)$. Để thấy điều này, ta khai triển tích: hệ số của $t^{n-k}$ gom một tích của $k$ số $-x_i$ khác nhau cho mỗi tập gồm $k$ nhân tử.

## Ma trận 0-1

Ta khai triển $e_\lambda$ như một tích của các tổng. Một số hạng chọn, với mỗi $i \le \ell(\lambda)$, một tập $S_i$ gồm $\lambda_i$ biến khác nhau. Ta viết cách chọn này thành một ma trận $A$ có $\ell(\lambda)$ hàng và các phần tử $0$ và $1$: $A_{ij} = 1$ khi và chỉ khi $x_j \in S_i$. Hàng $i$ có tổng $\lambda_i$. Số hạng này là $x^\alpha$, trong đó $\alpha_j$ là tổng của cột $j$. Vậy hệ số của $x^\alpha$ trong $e_\lambda$ là số ma trận $0$-$1$ có tổng theo hàng $\lambda$ và tổng theo cột $\alpha$. Khi $\alpha = \mu$ là một phân hoạch, ta gọi số này là $M_{\lambda\mu}$.

::: example ex:symf-matrices-21 (Bốn ma trận 0-1) {lean="none: một ví dụ tính cụ thể"}
Lấy $\lambda = (2, 1)$. Với $\mu = (1, 1, 1)$, số $1$ duy nhất của hàng thứ hai nằm ở một trong ba cột, và hàng thứ nhất lấp đầy hai cột còn lại. Vậy $M_{(2,1),(1,1,1)} = 3$. Với $\mu = (2, 1)$, cả hai hàng có một số $1$ ở cột $1$, và hàng thứ nhất có số $1$ thứ hai ở cột $2$. Vậy $M_{(2,1),(2,1)} = 1$. Với $\mu = (3)$, không có ma trận nào, vì một cột của ma trận có hai hàng có tổng không quá $2$. @fig:symf-matrices cho thấy bốn ma trận này. Do đó $e_{21} = m_{21} + 3 m_{111}$, đẳng thức của @ex:symf-product-two.
:::

::: figure fig:symf-matrices {fig=d6-symf-matrices width=0.8}
Các ma trận $0$-$1$ có tổng theo hàng $(2, 1)$. Bên trái là ba ma trận có tổng theo cột $(1, 1, 1)$. Bên phải là ma trận duy nhất có tổng theo cột $(2, 1, 0)$, và ma trận này chính là biểu đồ của $(2, 1)$.
:::

Thứ tự trội của @def:symr-dominance so sánh hai phân hoạch của một số bằng các tổng riêng của chúng. A8 viết $\mu \trianglerighteq \lambda$. Trong D6, ta viết $\lambda \le \mu$ cho cùng quan hệ đó: $\lambda_1 + \dots + \lambda_k \le \mu_1 + \dots + \mu_k$ với mọi $k$. Theo @prop:symr-dominance-transpose, $\lambda \le \mu$ khi và chỉ khi $\mu' \le \lambda'$.

::: proposition prop:symf-zero-one (Ma trận 0-1) {lean="none: một phát biểu về vành các hàm đối xứng, mà Mathlib không có"}
Với mọi phân hoạch $\lambda$ của $n$,

$$ e_\lambda = \sum_{\mu \vdash n} M_{\lambda\mu} \, m_\mu . $$

Ở đây $M_{\lambda\mu} = 0$, trừ khi $\mu \le \lambda'$, và $M_{\lambda\lambda'} = 1$.
:::

::: proof
Khai triển này đúng vì $e_\lambda \in \Lambda^n$, nên hệ số của nó tại $x^\mu$ là hệ số của nó tại $m_\mu$ (@prop:symf-ring-basis).

Cho $A$ là một ma trận $0$-$1$ có tổng theo hàng $\lambda$ và tổng theo cột $\mu$, và cố định $k \ge 1$. Hàng $i$ có nhiều nhất $\min(\lambda_i, k)$ số $1$ trong $k$ cột đầu tiên. Mà $\sum_i \min(\lambda_i, k)$ là số ô của biểu đồ của $\lambda$ trong $k$ cột đầu tiên của nó, tức là $\lambda'_1 + \dots + \lambda'_k$. Vậy

$$ \mu_1 + \dots + \mu_k \le \lambda'_1 + \dots + \lambda'_k \qquad \text{với mọi } k , $$

tức là $\mu \le \lambda'$. Bây giờ cho $\mu = \lambda'$. Khi đó đẳng thức xảy ra với mọi $k$, nên hàng $i$ có đúng $\min(\lambda_i, k)$ số $1$ trong $k$ cột đầu tiên, với mọi $k$. Điều này buộc các số $1$ của hàng $i$ nằm trong các cột $1, \dots, \lambda_i$. Vậy $A$ là biểu đồ của $\lambda$ được điền đầy các số $1$, và các tổng theo cột của nó đúng là $\lambda'$. Do đó $M_{\lambda\lambda'} = 1$.
:::

## Định lý

Ta sắp các phân hoạch của $d$ theo thứ tự từ điển. Thứ tự này mở rộng thứ tự trội: nếu $\mu \le \lambda$ và $\mu \neq \lambda$, gọi $i$ là vị trí đầu tiên sao cho $\mu_i \neq \lambda_i$. Các tổng riêng bằng nhau trước $i$, nên $\mu_i < \lambda_i$.

::: theorem thm:symf-fundamental (Định lý cơ bản về hàm đối xứng) {lean="none: Mathlib chứng minh dạng hữu hạn dưới tên MvPolynomial.esymmAlgEquiv, và không có vành các hàm đối xứng"}
Với mỗi $d \ge 0$, các $e_\lambda$ với $\lambda \vdash d$ tạo thành một cơ sở của $\Lambda^d$. Vậy mọi $f \in \Lambda$ là một đa thức theo $e_1, e_2, \dots$ với hệ số nguyên, và đa thức này là duy nhất. Trong $n$ biến, mọi $f \in \Lambda_n$ là một đa thức duy nhất theo $e_1(x_1, \dots, x_n), \dots, e_n(x_1, \dots, x_n)$ với hệ số nguyên.
:::

Định lý này là **định lý cơ bản về hàm đối xứng**. Tính duy nhất nói rằng các $e_k$ là độc lập đại số: không có đa thức khác 0 nào theo chúng bằng $0$.

::: proof
Kế hoạch của chứng minh có bốn bước:

1. Viết $e_{\lambda'}$ theo các $m_\mu$ bằng một ma trận tam giác.
2. Nghịch đảo ma trận này trên $\mathbb{Z}$.
3. Chuyển các cơ sở của các $\Lambda^d$ thành các đa thức theo các $e_k$.
4. Lặp lại lập luận trong $n$ biến.

Bước 1. Thay $\lambda$ bằng $\lambda'$ trong @prop:symf-zero-one. Vì $\lambda'' = \lambda$,

$$ e_{\lambda'} = m_\lambda + \sum_{\mu < \lambda} M_{\lambda'\mu} \, m_\mu , $$ {#eq:symf-triangular}

trong đó $\mu < \lambda$ có nghĩa là $\mu \le \lambda$ và $\mu \neq \lambda$. Vậy $\mu$ đứng trước $\lambda$ trong thứ tự từ điển. Ta liệt kê các phân hoạch của $d$ theo thứ tự này. Ma trận viết các $e_{\lambda'}$ theo các $m_\mu$ là tam giác dưới, có các phần tử nguyên và các số $1$ trên đường chéo.

Bước 2. Một ma trận như vậy có nghịch đảo cùng loại. Thật vậy, ta giải @eq:symf-triangular theo $m_\lambda$ và quy nạp theo thứ tự từ điển: $m_\lambda = e_{\lambda'} - \sum_{\mu < \lambda} M_{\lambda'\mu} m_\mu$, và mỗi $m_\mu$ ở vế phải đã là một tổ hợp nguyên của các $e_{\nu'}$. Các phần tử trên đường chéo bằng $1$, nên ta không bao giờ phải chia. Do đó $\Lambda^d$ là bao tuyến tính của các $e_{\lambda'}$, tức là của các $e_\lambda$. Có $p(d)$ phần tử như vậy, và ma trận khả nghịch, nên chúng là một cơ sở.

Bước 3. Một tích của các $e_k$ với $k \ge 1$ là $e_\lambda$ với một phân hoạch $\lambda$, đó là danh sách các chỉ số đã sắp xếp. Vậy một đa thức theo các $e_k$ là một tổ hợp nguyên của các $e_\lambda$, và các đơn thức khác nhau cho các $\lambda$ khác nhau. Vì mỗi $\Lambda^d$ là bao tuyến tính của các $e_\lambda$, mọi $f \in \Lambda$ là một đa thức như vậy. Nếu một đa thức theo các $e_k$ bằng $0$, thì phần bậc $d$ của nó, với mỗi $d$, là một tổ hợp của các $e_\lambda$ với $\lambda \vdash d$ và tổ hợp này bằng $0$. Vậy mọi hệ số của đa thức bằng $0$.

Bước 4. Áp dụng $\pi_n$ vào @eq:symf-triangular với một phân hoạch $\lambda$ sao cho $\ell(\lambda) \le n$. Các số hạng có $\ell(\mu) > n$ trở thành $0$. Ở vế trái, phần lớn nhất của $\lambda'$ là $\ell(\lambda) \le n$, nên $e_{\lambda'}$ chỉ dùng $e_1, \dots, e_n$. Bây giờ các Bước 1 đến 3 thực hiện được trong $\Lambda_n^d$. Các $m_\lambda(x_1, \dots, x_n)$ với $\ell(\lambda) \le n$ tạo thành cơ sở của $\Lambda_n^d$ theo @prop:symf-monomial-basis. Các $e_\nu$ với $\nu_1 \le n$ tương ứng với chúng qua $\nu = \lambda'$. Các tích của $e_1, \dots, e_n$ đúng là các $e_\nu$ này.
:::

## Giá trị nguyên tại các nghiệm

Cho $t^n + c_1 t^{n-1} + \dots + c_n$ có hệ số nguyên và có các nghiệm phức $a_1, \dots, a_n$, mỗi nghiệm lặp lại theo bội của nó. Theo @eq:symf-vieta, $e_k(a_1, \dots, a_n) = (-1)^k c_k$. Lấy $f \in \Lambda_n$. Theo @thm:symf-fundamental, $f = F(e_1, \dots, e_n)$ với $F$ có hệ số nguyên, nên $f(a_1, \dots, a_n) = F(-c_1, c_2, \dots, (-1)^n c_n)$ là một số nguyên. Với phần mở đầu, $x^3 - x - 1$ cho $e_1 = 0$, $e_2 = -1$ và $e_3 = 1$, và mỗi $p_k(a, b, c)$ là một số nguyên.

::: example ex:symf-discriminant (Biệt thức của một đa thức bậc ba) {lean="none: một ví dụ tính cụ thể"}
Biệt thức $\Delta = \prod_{i < j} (x_i - x_j)^2$ trong ba biến thuộc $\Lambda_3^6$. Theo @thm:symf-fundamental, nó là một tổ hợp nguyên của các $e_\nu$ với $\nu \vdash 6$ và $\nu_1 \le 3$. Ta chỉ cần nó khi $e_1 = 0$. Khi đó các số hạng có một phần bằng $1$ triệt tiêu, và các phân hoạch của $6$ thành các phần $2$ và $3$ là $(2, 2, 2)$ và $(3, 3)$. Vậy $\Delta = \alpha e_2^3 + \beta e_3^2$ khi $e_1 = 0$.

Với các nghiệm của $x^3 + p x + q$, ta có $e_1 = 0$, $e_2 = p$ và $e_3 = -q$. Hai đa thức bậc ba cho $\alpha$ và $\beta$. Với $x^3 - x$, các nghiệm là $0, 1, -1$, nên $\Delta = 1 \cdot 1 \cdot 4 = 4 = \alpha (-1)^3$ và $\alpha = -4$. Với $x^3 - 1$, các nghiệm là $1, \zeta, \zeta^2$ với $\zeta = e^{2\pi i/3}$. Ở đây $(1 - \zeta)(1 - \zeta^2) = 3$ và $(\zeta - \zeta^2)^2 = -3$, nên $\Delta = -27 = \beta \cdot 1$. Do đó biệt thức của $x^3 + px + q$ là $-4p^3 - 27q^2$. Với $x^3 - x - 1$, biệt thức bằng $4 - 27 = -23$.
:::

Khai triển đầy đủ, có cả $e_1$, là $e_1^2 e_2^2 - 4 e_2^3 - 4 e_1^3 e_3 + 18 e_1 e_2 e_3 - 27 e_3^2$. Hai hệ số ở trên là hai hệ số cuối cùng của danh sách này.

::: check chk:symf-elementary
1. Tính $M_{(2,2),(2,1,1)}$ và $M_{(2,2),(1,1,1,1)}$, và viết $e_{22}$ theo các $m_\mu$.
2. Viết $m_{21}$ trong ba biến như một đa thức theo $e_1$, $e_2$ và $e_3$.
3. Vì sao Bước 2 của chứng minh @thm:symf-fundamental không thực hiện được với một ma trận tam giác có một số $2$ trên đường chéo?
:::
