---
title: Phân loại Euclid
source: content/G2-classical-geometry/06-conics-quadrics/03-cnq-euclidean.md
source_hash: "d0686ec1"
translator: agent
reviewed_by: ""
---

Trong @ex:sym-ellipse của A1, một phép quay biến $5x^2 + 4xy + 2y^2 = 6$ thành một elip không có số hạng $xy$. Ở đó cônic có tâm tại $0$. Bây giờ ta cho phép các số hạng tuyến tính. Một phép đẳng cự của mặt phẳng là $x \mapsto R x + t$ với một ma trận trực giao $R$ (@thm:ipl-affine). Nó đổi các ma trận của một cônic theo @eq:cnq-change với $M = R$.

::: theorem thm:cnq-euclidean-normal-form (Dạng chuẩn Euclid) {lean="none: chứng minh cần định lý phổ cho ma trận đối xứng, và chứng minh này dài"}
Với mỗi cônic $q$ có một phép đẳng cự, sau khi nhân với một thừa số khác không, đưa $q$ về một trong các cônic sau, với $a \ge b > 0$ và $p > 0$.

| Dạng chuẩn | Tên | Dạng chuẩn | Tên |
| --- | --- | --- | --- |
| $x^2/a^2 + y^2/b^2 - 1$ | elip | $x^2/a^2 + y^2/b^2$ | điểm |
| $x^2/a^2 + y^2/b^2 + 1$ | elip ảo | $x^2/a^2 - y^2/b^2$ | hai đường thẳng cắt nhau |
| $x^2/a^2 - y^2/b^2 - 1$ | hypebol | $x^2 - a^2$ | hai đường thẳng song song |
| $y^2 - 2 p x$ | parabol | $x^2 + a^2$ | hai đường thẳng song song ảo |
| | | $x^2$ | đường thẳng kép |

Với hypebol, điều kiện $a \ge b$ được bỏ đi. Với điểm và với hai đường thẳng cắt nhau, $b = 1$.
:::

::: proof
Theo định lý phổ (@thm:spectral-real) có một ma trận trực giao $R$ với $R^{\mathsf T} A R = \operatorname{diag}(\lambda_1, \lambda_2)$. Ta có thể lấy $\det R = 1$, bằng cách đổi dấu một cột. Sau phép quay $x = R x'$,
$$ q = \lambda_1 x_1^2 + \lambda_2 x_2^2 + 2 b_1' x_1 + 2 b_2' x_2 + c , $$
trong đó ta bỏ các dấu phẩy trên $x$. Vì $A \ne 0$, ít nhất một $\lambda_k$ khác không. Cho $\lambda_1 \ne 0$.

Nếu cả $\lambda_2 \ne 0$, phép tịnh tiến $x_k \mapsto x_k - b_k' / \lambda_k$ bổ sung cả hai bình phương và cho $\lambda_1 x_1^2 + \lambda_2 x_2^2 + k$. Nhân $q$ với $\pm 1/|k|$ khi $k \ne 0$. Nếu $\lambda_1$ và $\lambda_2$ cùng dấu, ta được elip, elip ảo hoặc điểm. Nếu chúng trái dấu, ta được hypebol, sau khi đổi chỗ hai trục, hoặc hai đường thẳng cắt nhau. Phép đổi chỗ là một phép quay góc $\pi/2$, và nó cũng làm cho $a \ge b$.

Nếu $\lambda_2 = 0$, bổ sung thành bình phương theo $x_1$ để được $\lambda_1 x_1^2 + 2 b_2' x_2 + c'$. Nếu $b_2' \ne 0$, tịnh tiến $x_2$ một lượng $c' / (2 b_2')$ để khử $c'$. Còn lại $\lambda_1 x_1^2 + 2 b_2' x_2$. Một phép quay góc $\pm\pi/2$ và thừa số $1/\lambda_1$ cho $y^2 - 2 p x$ với $p = |b_2' / \lambda_1|$. Nếu $b_2' = 0$, ta được $\lambda_1 x_1^2 + c'$, và nó cho ba dạng cuối.
:::

@fig:cnq-normal-form cho thấy một ví dụ. Các trục của một cônic có tâm là các trục chính của nó, tức các vectơ riêng của $A$ (@cor:principal-axes).

::: example ex:cnq-euclidean (Một dạng chuẩn)
Cho $q = 5x^2 + 4xy + 8y^2 - 18x - 36y + 9$. Ở đây $A$ có các hàng $(5, 2)$ và $(2, 8)$, với các trị riêng $4$ và $9$ và các vectơ riêng đơn vị $u_1 = (2, -1)/\sqrt5$ và $u_2 = (1, 2)/\sqrt5$. Tâm là nghiệm của $A t = (9, 18)$, nên $t = (1, 2)$, và $q(t) = -36$. Trong tọa độ $x = t + s_1 u_1 + s_2 u_2$,
$$ q = 4 s_1^2 + 9 s_2^2 - 36 , \qquad \text{hay} \qquad \frac{s_1^2}{9} + \frac{s_2^2}{4} = 1 . $$
Vậy $q$ là một elip với tâm $(1, 2)$, các bán trục $3$ và $2$, trục lớn dọc theo $u_1$ và tâm sai $\sqrt5/3$.
:::

::: figure fig:cnq-normal-form {fig=g2-cnq-normal-form}
Dạng chuẩn Euclid. (a) Elip $5x^2 + 4xy + 8y^2 - 18x - 36y + 9 = 0$ của @ex:cnq-euclidean, với tâm $(1, 2)$ và các trục dọc theo các vectơ riêng $u_1$ và $u_2$. (b) Dạng chuẩn $x^2/9 + y^2/4 = 1$ của nó, sau một phép tịnh tiến và một phép quay.
:::

## Các bất biến

Dạng chuẩn của một cônic là duy nhất. Để chứng minh điều này, ta tìm các số mà một phép đẳng cự không làm thay đổi.

::: proposition prop:cnq-invariants (Các bất biến của một cônic) {lean="none: chứng minh cần dạng chuẩn Euclid, mà thư viện này chưa phát biểu"}
Qua một phép đẳng cự, các số $\operatorname{tr} A$, $\det A$ và $\det \hat A$ không thay đổi. Qua $q \mapsto \lambda q$ chúng được nhân với $\lambda$, $\lambda^2$ và $\lambda^3$. Đặc biệt:

1. Nếu $\det A \ne 0$, dạng chuẩn là $\lambda_1 x^2 + \lambda_2 y^2 + k$, trong đó $\lambda_1$, $\lambda_2$ là các nghiệm của $\lambda^2 - (\operatorname{tr} A) \lambda + \det A$ và $k = \det \hat A / \det A$.
2. Nếu $\det A = 0$ và $\det \hat A \ne 0$, cônic là một parabol với $p^2 = -\det \hat A / (\operatorname{tr} A)^3$.
:::

::: proof
Với một phép đẳng cự $x = R x' + t$, @eq:cnq-change cho $A' = R^{\mathsf T} A R = R^{-1} A R$. Ma trận này đồng dạng với $A$, nên có cùng vết và định thức. Ngoài ra $\det \hat A' = (\det R)^2 \det \hat A = \det \hat A$. Thừa số $\lambda$ nhân một định thức $2 \times 2$ với $\lambda^2$ và một định thức $3 \times 3$ với $\lambda^3$.

Với phần 1, dạng $\lambda_1 x^2 + \lambda_2 y^2 + k$ có $\operatorname{tr} A = \lambda_1 + \lambda_2$, $\det A = \lambda_1 \lambda_2$ và $\det \hat A = \lambda_1 \lambda_2 k$. Với phần 2, chứng minh của @thm:cnq-euclidean-normal-form đưa $q$ về $\lambda x^2 + 2 \beta y$, không cần thừa số. Ma trận của nó có $\operatorname{tr} A = \lambda$ và $\det \hat A = -\lambda \beta^2$. Nó là parabol $x^2 = -2(\beta/\lambda) y$, nên $p^2 = \beta^2 / \lambda^2 = -\det \hat A / (\operatorname{tr} A)^3$.
:::

Vậy các bất biến xác định dạng chuẩn khi $\det A \ne 0$ và với parabol. Với ba dạng cuối của @thm:cnq-euclidean-normal-form, khoảng cách $2a$ giữa hai đường thẳng xác định nó. Chẳng hạn, elip của @ex:cnq-euclidean có $\operatorname{tr} A = 13$, $\det A = 36$ và $\det \hat A = -1296$. Vậy $k = -36$, và $\lambda_1$, $\lambda_2$ là các nghiệm $4$ và $9$ của $\lambda^2 - 13 \lambda + 36$. Các số $(\operatorname{tr} A)^2 / \det A$ và $(\det \hat A)^2 / (\det A)^3$ không thay đổi qua $q \mapsto \lambda q$. Số thứ nhất xác định tỉ số $\lambda_1 / \lambda_2$, và do đó xác định hình dạng của một cônic có tâm sai khác một phép đồng dạng. Với elip $x^2/a^2 + y^2/b^2 = 1$ số thứ hai là $a^2 b^2$, và nó cho diện tích $\pi a b$ (@exr:cnq-invariant-shape).

::: check chk:cnq-euclidean
1. Tìm $\operatorname{tr} A$, $\det A$ và $\det \hat A$ của cônic $xy - 1$.
2. Tìm dạng chuẩn Euclid của $xy - 1$.
3. Tìm $p$ trong dạng chuẩn của parabol $x^2 - y$.
:::
