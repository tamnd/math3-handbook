---
title: "Nhóm unita"
source: content/G12-lie-groups/09-weyl-formulas/07-wint-unitary.md
source_hash: "b0368f2b"
translator: agent
reviewed_by: ""
---

Với $U(n)$, các đặc trưng là các đa thức đối xứng, và mỗi không gian trọng tiếp tục tách ra cho đến khi chỉ còn các đường thẳng.

## Các đặc trưng

Với $\lambda = (\lambda_1, \dots, \lambda_n)$, ta viết $|\lambda| = \lambda_1 + \dots + \lambda_n$. Tổng này có thể âm.

::: proposition prop:wint-schur (Các đặc trưng của $U(n)$) {lean="none: chứng minh cần công thức đặc trưng Weyl, mà thư viện này chưa phát biểu"}
Cho $\lambda_1 \ge \dots \ge \lambda_n$ là các số nguyên.

1. Nếu $z_1, \dots, z_n \in U(1)$ đôi một khác nhau thì
$$ \chi_\lambda(\operatorname{diag}(z_1, \dots, z_n)) = \frac{\det\big( z_j^{\lambda_k + n - k} \big)}{\det\big( z_j^{n - k} \big)} . $$ {#eq:wint-schur}
2. Với $c \in U(1)$, ta có $\chi_\lambda(cg) = c^{|\lambda|}\chi_\lambda(g)$. Với $k \in \mathbb{Z}$, biểu diễn có trọng cao nhất $(\lambda_1 + k, \dots, \lambda_n + k)$ là $V(\lambda) \otimes \det^k$.
3. Nếu $\lambda_n \ge 0$ thì $\chi_\lambda$ là một đa thức đối xứng thuần nhất theo $z_1, \dots, z_n$ có bậc $|\lambda|$, và các hệ số của nó là các số nguyên $\ge 0$.
:::

::: proof
*Phần 1.* Trọng $\rho$ có các thành phần $\frac{n + 1}2 - k$. Cho $\delta = (n - 1, \dots, 1, 0)$. Khi đó $\delta - \rho = \frac{n - 1}2(1, \dots, 1)$, và $W$ giữ cố định vectơ này. Vậy $A_{\lambda + \delta}$ và $A_\delta$ là $A_{\lambda + \rho}$ và $A_\rho$ nhân với cùng một hàm không có không điểm, và thương không đổi. Ở đây $W$ là nhóm mọi hoán vị của các thành phần, và một chuyển vị là một phép phản xạ. Vậy $\det(w)$ là dấu của hoán vị, và tổng đan dấu $A_{\lambda + \delta}$ là tổng định nghĩa $\det(z_j^{\lambda_k + n - k})$.

*Phần 2.* Thay $z_j$ bằng $cz_j$. Tử thức nhận nhân tử $c^{|\lambda| + |\delta|}$ và mẫu thức nhận nhân tử $c^{|\delta|}$. Nếu ta cộng $k$ vào mọi $\lambda_j$ thì tử thức nhận nhân tử $(z_1 \cdots z_n)^k$.

*Phần 3.* Cho $\mu$ là một trọng trội của $V(\lambda)$. Khi đó $\mu \le \lambda$, nên $|\mu| = |\lambda|$ và $\mu_1 + \dots + \mu_{n-1} \le \lambda_1 + \dots + \lambda_{n-1}$. Do đó $\mu_n \ge \lambda_n \ge 0$. Vậy mọi thành phần của $\mu$ là $\ge 0$, và điều này đúng với cả quỹ đạo của $\mu$. Phần còn lại là @eq:wint-character-sum.
:::

Với $\lambda_n \ge 0$, các đa thức này được gọi là các đa thức Schur. Ví dụ, với $n = 3$
$$ \chi_{(2,1,0)} = z_1^2z_2 + z_1^2z_3 + z_2^2z_1 + z_2^2z_3 + z_3^2z_1 + z_3^2z_2 + 2z_1z_2z_3 . $$

## Từ $U(n)$ đến $U(n-1)$

Cho $n \ge 2$, và cho $U(n - 1)$ là nhóm con gồm các ma trận $\operatorname{diag}(h, 1)$ trong $U(n)$.

::: theorem thm:wint-branching (Quy tắc rẽ nhánh) {lean="none: chứng minh cần công thức đặc trưng Weyl, mà thư viện này chưa phát biểu"}
Dưới $U(n - 1)$, biểu diễn $V(\lambda)$ của $U(n)$ là tổng trực tiếp của các $V(\mu)$ với
$$ \lambda_1 \ge \mu_1 \ge \lambda_2 \ge \mu_2 \ge \dots \ge \mu_{n-1} \ge \lambda_n , $$ {#eq:wint-interlace}
mỗi biểu diễn một lần.
:::

::: proof
Đặt $z_n = 1$ trong @eq:wint-schur, và cho $z_1, \dots, z_{n-1}$ đôi một khác nhau và khác $1$. Cho $l_k = \lambda_k + n - k$, nên $l_1 > \dots > l_n$. Hàng cuối của ma trận $(z_j^{l_k})$ là $(1, \dots, 1)$. Với $k = 1, \dots, n - 1$, lấy cột $k$ trừ đi cột $k + 1$. Điều này không làm thay đổi định thức, và bây giờ hàng cuối là $(0, \dots, 0, 1)$. Các phần tử khác trong cột $k < n$ là
$$ z_j^{l_k} - z_j^{l_{k+1}} = (z_j - 1)\sum_{p = l_{k+1}}^{l_k - 1} z_j^p . $$
Đưa nhân tử $z_j - 1$ ra khỏi mỗi hàng và dùng việc định thức tuyến tính theo mỗi cột:
$$ \det\big( z_j^{l_k} \big)_{j, k \le n} = \prod_{j < n} (z_j - 1) \cdot \sum_{p_1, \dots, p_{n-1}} \det\big( z_j^{p_k} \big)_{j, k < n} , \qquad l_{k+1} \le p_k < l_k . $$
Viết $p_k = \mu_k + (n - 1) - k$. Khi đó điều kiện cho $p_k$ nói rằng $\lambda_{k+1} \le \mu_k \le \lambda_k$, tức là @eq:wint-interlace. Với $\lambda = 0$, số hạng duy nhất là $\mu = 0$. Vậy mẫu thức của @eq:wint-schur là cùng tích đó nhân với $\det(z_j^{n - 1 - k})_{j, k < n}$. Thương là
$$ \chi_\lambda(\operatorname{diag}(z_1, \dots, z_{n-1}, 1)) = \sum_\mu \chi_\mu(\operatorname{diag}(z_1, \dots, z_{n-1})) . $$ {#eq:wint-branch}
Cả hai vế liên tục, nên điều này đúng trên cả xuyến của $U(n - 1)$. Đặc trưng xác định biểu diễn (@cor:pewe-characters).
:::

Với mọi $z \in U(1)^n$, phần thứ hai của @prop:wint-schur, với $c = z_n$, khi đó cho
$$ \chi_\lambda(z_1, \dots, z_n) = \sum_\mu z_n^{|\lambda| - |\mu|}\,\chi_\mu(z_1, \dots, z_{n-1}) . $$ {#eq:wint-branch-weight}

Ta lại thu hẹp lên $U(n - 2)$ và cứ thế cho đến $U(1)$, nơi mọi biểu diễn bất khả quy là các đường thẳng.

::: definition def:wint-gelfand-tsetlin (Mẫu)
Một **mẫu Gelfand-Tsetlin** có hàng trên cùng $\lambda = (\lambda_1, \dots, \lambda_n)$ là một tam giác các số nguyên có các hàng với độ dài $n, n - 1, \dots, 1$ và có $\lambda$ là hàng thứ nhất, trong đó hai hàng kề nhau bất kỳ thỏa mãn @eq:wint-interlace.
:::

::: lean def:wint-gelfand-tsetlin
:::

Vậy số chiều của $V(\lambda)$ là số các mẫu có hàng trên cùng $\lambda$. Theo @eq:wint-branch-weight, mẫu có các hàng $r_n = \lambda, r_{n-1}, \dots, r_1$ ứng với một vectơ có trọng $\mu$ với
$$ \mu_k = |r_k| - |r_{k-1}| , \qquad |r_0| = 0 . $$ {#eq:wint-pattern-weight}
Vậy bội của $\mu$ là số các mẫu có trọng này. Các $V(\mu)$ trong @thm:wint-branching đôi một khác nhau. Vậy xích $U(1) \subset \dots \subset U(n)$ xác định các đường thẳng, và $V(\lambda)$ có một cơ sở trực giao với một vectơ cho mỗi mẫu, duy nhất sai khác các nhân tử.

::: example ex:wint-patterns (Biểu diễn có số chiều 8)
Với $\lambda = (2, 1, 0)$, hàng thứ hai $(p, q)$ thỏa mãn $2 \ge p \ge 1 \ge q \ge 0$. Điều này cho $V(2, 1)$, $V(2, 0)$, $V(1, 1)$ và $V(1, 0)$, và $8 = 2 + 3 + 1 + 2$ (@fig:wint-pattern). Trên $SU(3)$, trọng $(1, 1, 1)$ là $0$, nên đây là biểu diễn có số chiều $8$ của @ex:wint-characters.
:::

::: figure fig:wint-pattern {fig=g12-wint-pattern width=1.0}
Tám mẫu có hàng trên cùng $(2, 1, 0)$, chia thành bốn nhóm theo hàng thứ hai. Các nhóm là các thành phần của $V(2, 1, 0)$ dưới $U(2)$, và chúng có các số chiều $2$, $3$, $1$ và $2$. Bên dưới mỗi mẫu là trọng của nó. Trọng $(1, 1, 1)$ xuất hiện hai lần.
:::

## Các thành phần của các lũy thừa tensor

Nhóm $W$ hoán vị $\theta_1, \dots, \theta_n$, nên
$$ (e^{\theta_1} + \dots + e^{\theta_n})\,A_{\lambda + \rho} = \sum_{w, j} \det(w)\,e^{w(\lambda + \rho) + w\theta_j} = \sum_{j=1}^n A_{\lambda + \theta_j + \rho} . $$ {#eq:wint-add-box}
Nếu $\lambda + \theta_j$ không trội thì $\lambda_{j-1} = \lambda_j$. Trong trường hợp này, một chuyển vị giữ cố định $\lambda + \theta_j + \rho$, và số hạng là $0$. Vậy
$$ V(\lambda) \otimes \mathbb{C}^n \cong \bigoplus_j V(\lambda + \theta_j) , \qquad \text{với mọi } j \text{ mà } \lambda + \theta_j \text{ trội} . $$ {#eq:wint-pieri}
Bắt đầu với $\lambda = 0$ và lặp lại điều này $k$ lần. Bội của $V(\lambda)$ trong $(\mathbb{C}^n)^{\otimes k}$ là số $f^\lambda$ các đường đi từ $0$ đến $\lambda$ mà mỗi bước cộng $1$ vào một thành phần và chỉ đi qua các trọng trội. Theo @eq:wint-squares
$$ M_k(n) = \sum_{|\lambda| = k, \, \lambda_n \ge 0} (f^\lambda)^2 . $$ {#eq:wint-paths}
Với $n = 3$ và $k = 4$, các số $f^\lambda$ là $1$, $3$, $2$ và $3$ với $\lambda = (4, 0, 0)$, $(3, 1, 0)$, $(2, 2, 0)$ và $(2, 1, 1)$. Vậy $M_4(3) = 1 + 9 + 4 + 9 = 23$. Đây là điều mà các trung bình đếm.

::: check chk:wint-unitary
1. Thu hẹp biểu diễn $V(1, 0, -1)$ của $U(3)$ lên $U(2)$. So sánh với @fig:wint-pattern.
2. Có bao nhiêu mẫu có hàng trên cùng $(1, 1, 0, 0)$? Đây là biểu diễn nào của $U(4)$?
3. Tìm $M_3(2)$ từ @eq:wint-paths.
:::
