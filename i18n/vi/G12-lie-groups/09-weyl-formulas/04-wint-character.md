---
title: "Công thức đặc trưng Weyl"
source: content/G12-lie-groups/09-weyl-formulas/04-wint-character.md
source_hash: "00ef4865"
translator: agent
reviewed_by: ""
---

Đặc trưng của $V_m$ trên xuyến của $SU(2)$ là $\frac{\sin(m+1)t}{\sin t}$. Cả tử thức và mẫu thức đều là các hàm lẻ của $t$: phần tử $w \ne e$ của $W$ đổi dấu của chúng. Quy luật này đúng với mọi nhóm.

## Tổng đan dấu

Với $\nu \in \rho + X^*(T)$, cho
$$ A_\nu = \sum_{w \in W} \det(w)\, e^{w\nu} . $$ {#eq:wint-alternating}
Nếu $\rho$ không nằm trong $X^*(T)$ thì $e^\nu$ không là một hàm trên $T$. Ta xem $e^\nu$ và $A_\nu$ như các hàm trên $\mathfrak{t}$, $e^\nu(H) = e^{\nu(H)}$. Nhưng với $\nu = \mu + \rho$ và $\nu' = \mu' + \rho$, trong đó $\mu, \mu' \in X^*(T)$, các hàm
$$ e^{-\rho}A_\nu = \sum_{w \in W} \det(w)\, e^{w\mu + (w\rho - \rho)} , \qquad A_\nu\overline{A_{\nu'}} = \sum_{w, w' \in W} \det(ww')\, e^{w\nu - w'\nu'} $$ {#eq:wint-descend}
chỉ chứa các trọng trong $X^*(T)$, vì $w\rho - \rho \in \mathbb{Z}\Phi$. Vậy chúng là các hàm trên $T$. Theo @lem:wint-denominator
$$ e^{-\rho}A_\rho = \prod_{\alpha \in \Phi^+} (1 - e^{-\alpha}) , \qquad |A_\rho|^2 = J . $$ {#eq:wint-a-rho}
Vậy $A_\rho$ khác $0$ tại các phần tử chính quy. Với $H \in \mathfrak{t}$ và $w \in W$, ta có $A_\nu(wH) = \det(w)A_\nu(H)$. Ta gọi một hàm có tính chất này là hàm phản đối xứng.

::: lemma lem:wint-alternating (Các tổng đan dấu trực giao) {lean="none: phát biểu dùng các tổng đan dấu trên nhóm Weyl, mà thư viện này chưa định nghĩa"}
Cho $\nu, \nu' \in \rho + X^*(T)$ có giá trị dương trên mọi $\alpha_i^\vee$.

1. Trung bình của $A_\nu\overline{A_{\nu'}}$ trên $T$ là $|W|$ nếu $\nu = \nu'$, và $0$ trong trường hợp còn lại.
2. Cho $f = \sum_\kappa c_\kappa e^\kappa$ là một tổng hữu hạn theo $\kappa \in \rho + X^*(T)$, và giả sử $f$ phản đối xứng. Khi đó $f = \sum_\nu c_\nu A_\nu$, trong đó $\nu$ chạy qua các phần tử của $\rho + X^*(T)$ có giá trị dương trên mọi $\alpha_i^\vee$.
:::

::: proof
*Phần 1.* Trong @eq:wint-descend, trung bình của $e^{w\nu - w'\nu'}$ là $1$ nếu $w\nu = w'\nu'$ và $0$ trong trường hợp còn lại. Theo @lem:wint-dominant, $w\nu = w'\nu'$ chỉ đúng khi $\nu = \nu'$ và $w = w'$. (Các chứng minh ở đó cũng đúng cho các điểm của $\rho + X^*(T)$.) Vậy với $\nu = \nu'$, trung bình là $\sum_w \det(w)^2 = |W|$.

*Phần 2.* Các hệ số $c_\kappa$ được xác định bởi $f$: nhân với $e^{-\rho}$ và dùng việc các trọng khác nhau là các hàm trực giao trên $T$. Từ $f(w^{-1}H) = \det(w)f(H)$, ta được $c_{w^{-1}\kappa} = \det(w)c_\kappa$. Nếu $\kappa(\alpha^\vee) = 0$ với một nghiệm $\alpha$ thì $s_\alpha\kappa = \kappa$, nên $c_\kappa = -c_\kappa = 0$. Mọi $\kappa$ khác là $w\nu$ với đúng một $w$ và đúng một $\nu$ như trong bổ đề, và khi đó $c_\kappa = \det(w)c_\nu$. Tổng của các số hạng này theo $w$ là $c_\nu A_\nu$.
:::

## Công thức

::: theorem thm:wint-character-formula (Công thức đặc trưng Weyl) {lean="none: chứng minh cần công thức tích phân Weyl, mà thư viện này chưa phát biểu"}
Cho $V$ là một biểu diễn bất khả quy của một nhóm Lie compact liên thông $G$. Có đúng một trọng $\lambda$ của $V$ sao cho $\mu \le \lambda$ với mọi trọng $\mu$ của $V$. Nó là trội và có bội $1$. Trên các phần tử chính quy của $T$
$$ \chi_V = \frac{A_{\lambda + \rho}}{A_\rho} = \frac{\sum_{w \in W} \det(w)\, e^{w(\lambda + \rho)}}{\sum_{w \in W} \det(w)\, e^{w\rho}} . $$ {#eq:wint-character-formula}
:::

Ta gọi $\lambda$ là [[highest-weight-module|trọng cao nhất]] của $V$.

::: proof
*Một số hạng.* Đặt $f = \chi_VA_\rho$. Theo @eq:wint-character-sum, đây là một tổng hữu hạn các $e^\kappa$ với $\kappa \in \rho + X^*(T)$ và với các hệ số nguyên. Vì $\chi_V$ bất biến dưới $W$, hàm $f$ phản đối xứng. Vậy $f = \sum_\nu c_\nu A_\nu$ với các số nguyên $c_\nu$, như trong @lem:wint-alternating. Bây giờ ta lấy tích phân. Trung bình của $|\chi_V|^2$ trên $G$ là $1$ (@cor:pewe-characters), nên theo @eq:wint-class và @eq:wint-a-rho
$$ 1 = \frac{1}{|W|}\int_T |\chi_V|^2|A_\rho|^2 \, dt = \frac{1}{|W|}\int_T |f|^2 \, dt = \sum_\nu c_\nu^2 . $$ {#eq:wint-one-term}
Một tổng bình phương của các số nguyên chỉ bằng $1$ nếu một trong số chúng là $\pm1$ và mọi số khác là $0$. Vậy $f = \pm A_{\lambda + \rho}$ với một $\lambda \in X^*(T)$, và $\lambda$ là trội theo @lem:wint-dominant.

*Số hạng cao nhất.* Cho $\mu$ là một trọng của $V$ tối đại theo thứ tự này. Một trọng như vậy là trội: nếu $\mu(\alpha_i^\vee)$ âm thì trọng $s_i\mu = \mu - \mu(\alpha_i^\vee)\alpha_i$ của $V$ sẽ lớn hơn. Ta tìm hệ số của $e^{\mu + \rho}$ trong $f$. Một tích $e^\kappa e^{w\rho}$ cho số hạng này nếu $\kappa = \mu + (\rho - w\rho)$. Theo chứng minh của @lem:wint-dominant, với $\rho$ thay cho $\lambda$, ta có $\rho - w\rho \ge 0$. Vậy $\kappa \ge \mu$, do đó $\kappa = \mu$ và $w\rho = \rho$, tức là $w = e$. Hệ số này là $\dim V_\mu > 0$. Trong $\pm A_{\lambda + \rho}$, số hạng $e^\nu$ duy nhất có các giá trị $\nu(\alpha_i^\vee)$ dương là $\pm e^{\lambda + \rho}$. Vậy $\mu = \lambda$, dấu là $+$, và $\dim V_\lambda = 1$.

Vậy $V$ chỉ có một trọng tối đại, chính là $\lambda$. Mỗi trọng của $V$ nằm dưới một trọng tối đại, nên nó $\le \lambda$.
:::

Tại những chỗ $A_\rho = 0$, thương không có nghĩa. Ở đó $\chi_V$ là giới hạn của thương, hay là giá trị của tổng hữu hạn @eq:wint-character-sum.

::: example ex:wint-characters (Ba đặc trưng)
*Xuyến.* Ở đây $A_\nu = e^\nu$, nên $\chi_V = e^\lambda$.

*$SO(3)$.* Các trọng trội là $\lambda = l\alpha$ với $l \ge 0$, và $\rho = \frac\alpha2$. Với $e^\alpha = e^{i\theta}$ và sau khi nhân với $e^{-\rho}$
$$ \chi_V(R(\theta)) = \frac{e^{il\theta} - e^{-i(l+1)\theta}}{1 - e^{-i\theta}} = e^{il\theta} + e^{i(l-1)\theta} + \dots + e^{-il\theta} . $$
Đây là đặc trưng có số chiều $2l + 1$ trong @eq:sutw-character-so3.

*$SU(3)$.* Cho $V$ là đại số Lie phức hóa với $\operatorname{Ad}$. Nó có số chiều $8$. Sáu nghiệm có bội $1$, và $0$ có bội $2$. Trọng lớn nhất là $\lambda = \alpha_1 + \alpha_2 = \rho$, nên tử thức là $A_{2\rho}$. Tích của tổng tám số hạng với sáu số hạng của $A_\rho$ có $48$ số hạng, và $42$ số hạng trong đó triệt tiêu nhau. @fig:wint-alternating cho thấy những gì còn lại.
:::

::: figure fig:wint-alternating {fig=g12-wint-alternating width=0.95}
Hai tổng đan dấu cho biểu diễn có số chiều $8$ của $SU(3)$. Trái: sáu điểm $w\rho$ của $A_\rho$ với các dấu $\det(w)$. Phải: sáu điểm $w(\lambda + \rho)$ của $A_{\lambda + \rho}$ với $\lambda = \rho$. Các đường thẳng là các gương, và các chấm nhỏ là các trọng trong $P$.
:::

Theo @ex:mtor-su3-triangle, các lớp của $SU(3)$ ứng với các điểm của một tam giác. @fig:wint-character cho thấy các giá trị của cùng đặc trưng đó trên tam giác này.

::: figure fig:wint-character {fig=g12-wint-character width=0.62}
Đặc trưng của biểu diễn có số chiều $8$ trên tam giác $T/W$ của $SU(3)$, với các đường cong mà trên đó nó là hằng số. Nó là $|\operatorname{tr} g|^2 - 1$. Vậy nó bằng $8$ tại các góc, là các phần tử của tâm, và bằng $-1$ tại điểm ở giữa, nơi vết bằng $0$.
:::

::: check chk:wint-character
1. Viết $\chi_V$ cho $SU(2)$ và $\lambda = m\frac\alpha2$ dưới dạng một thương và dưới dạng một tổng.
2. Cho $V$ là một biểu diễn bất kỳ của $G$, và cho $\chi_VA_\rho = \sum_\nu c_\nu A_\nu$ như trong @lem:wint-alternating. Các số $c_\nu$ là gì?
3. Hàm $e^{\theta_1} + e^{\theta_2} - 1$ trên xuyến của $U(2)$ bất biến dưới $W$. Nó có phải là đặc trưng của một biểu diễn không?
:::
