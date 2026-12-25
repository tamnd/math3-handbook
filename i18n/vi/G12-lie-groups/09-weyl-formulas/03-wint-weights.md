---
title: "Trọng và dàn"
source: content/G12-lie-groups/09-weyl-formulas/03-wint-weights.md
source_hash: "71698d67"
translator: agent
reviewed_by: ""
---

Các biểu diễn bất khả quy của một xuyến $T$ là các $e^\lambda$ với $\lambda \in X^*(T)$. Bây giờ ta thu hẹp một biểu diễn của $G$ lên $T$ và xét các trọng xuất hiện.

## Hai dàn của xuyến

::: definition def:wint-cocharacter-lattice (Dàn đối đặc trưng)
**Dàn đối đặc trưng** của $T$ là $X_*(T) = \{H \in i\mathfrak{t} : \exp(2\pi iH) = e\}$.
:::

::: lean def:wint-cocharacter-lattice
:::

::: definition def:wint-integral-weights (Trọng nguyên)
Một **trọng nguyên giải tích** của $T$ là một phần tử của
$$ X^*(T) = \{\lambda \in i\mathfrak{t}^* : \lambda(H) \in \mathbb{Z} \text{ với mọi } H \in X_*(T)\} . $$ {#eq:wint-integral}
Trọng này là trội nếu $\lambda(\alpha^\vee) \ge 0$ với mọi $\alpha \in \Phi^+$.
:::

::: lean def:wint-integral-weights
:::

Đây là các dàn của @eq:mtor-lattices, và cả hai có hạng $\dim T$. Trong A9, một trọng là nguyên nếu các giá trị của nó trên các đối nghiệm là số nguyên. Ta viết
$$ P = \{\lambda \in i\mathfrak{t}^* : \lambda(\alpha^\vee) \in \mathbb{Z} \text{ với mọi } \alpha \in \Phi\} . $$ {#eq:wint-algebraic}
Nếu $G$ nửa đơn thì đây là [[weight-lattice|dàn trọng]] của A9. Nó chỉ phụ thuộc vào đại số Lie. Dàn $X^*(T)$ phụ thuộc vào nhóm.

::: proposition prop:wint-lattices (Ba dàn) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $G$ nửa đơn. Khi đó $\mathbb{Z}\Phi \subseteq X^*(T) \subseteq P$, cả ba đều là các dàn trong $i\mathfrak{t}^*$ có hạng $\dim T$, và mỗi dàn có chỉ số hữu hạn trong dàn tiếp theo.
:::

::: proof
Các nghiệm là các trọng của biểu diễn $\operatorname{Ad}$, nên $\Phi \subset X^*(T)$. Các đối nghiệm nằm trong $X_*(T)$ theo @thm:mtor-su2-root. Vậy các giá trị của $\lambda \in X^*(T)$ trên chúng là số nguyên, và $\lambda \in P$.

Vì $G$ nửa đơn, $\mathfrak{z} = 0$, và cơ sở nghiệm $\alpha_1, \dots, \alpha_\ell$ là một cơ sở của $i\mathfrak{t}^*$ (@prop:mtor-roots-a9). Vậy $\mathbb{Z}\Phi$ là một dàn có hạng $\ell = \dim T$. Các phép phản xạ qua các gương của các $\alpha_i$ cho mỗi nghiệm từ cơ sở nghiệm (@thm:wgrp-generated), và $s_i\beta = \beta - \beta(\alpha_i^\vee)\alpha_i$. Các đối nghiệm $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ là một cơ sở của $i\mathfrak{t}$. Do đó các $\lambda$ có giá trị nguyên trên chúng lập thành một dàn có hạng $\ell$, và $P$ nằm trong dàn đó. Vậy $P$ là một dàn, và một nhóm con của $P$ có cùng hạng thì có chỉ số hữu hạn trong $P$.
:::

Nếu $G$ có tâm với số chiều dương thì hai bao hàm thức vẫn đúng, nhưng $\mathbb{Z}\Phi$ có hạng nhỏ hơn và $P$ không là một dàn. Với $U(n)$, các nghiệm chỉ sinh ra một không gian có số chiều $n - 1$. Các bội $c(\theta_1 + \dots + \theta_n)$ với $c$ thực đều nằm trong $P$. Dàn $X^*(T)$ gồm các $\lambda = \lambda_1\theta_1 + \dots + \lambda_n\theta_n$ với các số nguyên $\lambda_j$, và $\lambda$ trội khi và chỉ khi $\lambda_1 \ge \dots \ge \lambda_n$. Các thành phần có thể âm. Ta cũng viết $\lambda = (\lambda_1, \dots, \lambda_n)$.

::: example ex:wint-lattices (Hạng một và hạng hai)
*$SU(2)$ và $SO(3)$.* Cả hai nhóm có một cặp nghiệm $\pm\alpha$, và $P = \mathbb{Z}\frac\alpha2$. Với $SU(2)$, đối nghiệm $\operatorname{diag}(1, -1)$ là một cơ sở của $X_*(T)$, nên $X^*(T) = P$. Với $SO(3)$, đối nghiệm bằng hai lần một phần tử cơ sở, nên $X^*(T) = \mathbb{Z}\alpha$. Ở đây $\rho = \frac\alpha2$, và với $SO(3)$ nó *không* nằm trong $X^*(T)$.

*$SU(3)$.* Các đối nghiệm $\operatorname{diag}(1, -1, 0)$ và $\operatorname{diag}(0, 1, -1)$ là một cơ sở của $X_*(T)$, nên $X^*(T) = P$. Các [[fundamental-weight|trọng cơ bản]] là $\omega_1 = \theta_1$ và $\omega_2 = \theta_1 + \theta_2$. Các trọng trội là các $a\omega_1 + b\omega_2$ với các số nguyên $a, b \ge 0$, và $\rho = \omega_1 + \omega_2 = \alpha_1 + \alpha_2$. Trọng $a\omega_1 + b\omega_2$ nằm trong $\mathbb{Z}\Phi$ khi và chỉ khi $a - b$ chia hết cho $3$ (@fig:wint-lattices).
:::

::: figure fig:wint-lattices {fig=g12-wint-lattices width=0.75}
Các trọng của $SU(3)$. Các chấm lớn là các điểm của dàn nghiệm $\mathbb{Z}\Phi$, và các chấm nhỏ là các điểm khác của $P = X^*(T)$. Nón được tô đậm chứa các trọng trội, bắt đầu với $0$, $\omega_1$ và $\omega_2$. Các mũi tên là các nghiệm $\alpha_1$ và $\alpha_2$.
:::

## Các trọng của một biểu diễn

Cho $V$ là một biểu diễn của $G$. Các phần tử của $T$ tác động bởi các toán tử unita giao hoán với nhau, nên $V$ là tổng trực giao của các không gian
$$ V_\mu = \{v \in V : tv = e^\mu(t)v \text{ với mọi } t \in T\} , \qquad \mu \in X^*(T) . $$ {#eq:wint-weight-spaces}
Các $\mu$ với $V_\mu \ne 0$ là các trọng của $V$, và $\dim V_\mu$ là bội của $\mu$. Vậy trên $T$, đặc trưng là một tổng hữu hạn với các hệ số nguyên,
$$ \chi_V|_T = \sum_{\mu} (\dim V_\mu)\, e^\mu , \qquad \dim V_{w\mu} = \dim V_\mu \;\; \text{với } w \in W . $$ {#eq:wint-character-sum}
Với đẳng thức thứ hai, cho $w = nT$. Khi đó $nV_\mu = V_{w\mu}$, vì $tnv = n(n^{-1}tn)v = e^\mu(w^{-1}t)nv = e^{w\mu}(t)nv$.

Theo @thm:mtor-conjugacy, ta biết đặc trưng trên $G$ khi ta biết nó trên $T$. Vậy theo @cor:pewe-characters, các trọng của $V$ cùng với các bội của chúng xác định $V$ sai khác một đẳng cấu. Các trọng của $\mathbb{C}^n$ dưới $U(n)$ là $\theta_1, \dots, \theta_n$. Các trọng của $\mathfrak{g}_{\mathbb{C}}$ dưới $\operatorname{Ad}$ là các nghiệm, mỗi nghiệm một lần, và $0$ với bội $\dim T$.

## Thứ tự

Với $\mu, \lambda \in i\mathfrak{t}^*$, ta viết $\mu \le \lambda$ nếu $\lambda - \mu = k_1\alpha_1 + \dots + k_\ell\alpha_\ell$ với các số nguyên $k_i \ge 0$. Đây là thứ tự bộ phận của A9. Với các trọng $\mu, \lambda \in X^*(T)$ của $U(n)$, nó có nghĩa là tổng tất cả các thành phần của hai trọng bằng nhau, và $\mu_1 + \dots + \mu_j \le \lambda_1 + \dots + \lambda_j$ với mỗi $j$. Nếu $G$ là một xuyến thì $\mu \le \lambda$ chỉ khi $\mu = \lambda$.

::: lemma lem:wint-dominant (Trọng trội và quỹ đạo) {lean="none: phát biểu dùng trọng trội, mà thư viện này chưa định nghĩa"}
1. Mỗi quỹ đạo của $W$ trong $X^*(T)$ chứa đúng một trọng trội.
2. Nếu $\lambda \in X^*(T)$ là trội thì $w\lambda \le \lambda$ với mọi $w \in W$.
3. $\lambda \in X^*(T)$ là trội khi và chỉ khi $(\lambda + \rho)(\alpha_i^\vee) > 0$ với mọi $i$. Trong trường hợp này, các $w(\lambda + \rho)$ với $w \in W$ là $|W|$ điểm đôi một khác nhau.
:::

::: proof
*Phần 1.* Tích vô hướng @eq:mtor-form đồng nhất $i\mathfrak{t}^*$ với $i\mathfrak{t}$. Nó đưa $\lambda$ đến một điểm của $\overline{C}$ khi và chỉ khi $\lambda$ trội. Mỗi quỹ đạo của $W$ trong $i\mathfrak{t}$ gặp $\overline{C}$ tại một điểm (@prop:wgrp-fundamental-domain).

*Phần 2.* Cho $\mu$ nằm trong quỹ đạo của $\lambda$, và cho $\mu'$ là một phần tử tối đại của quỹ đạo với $\mu \le \mu'$. Với mỗi $i$, số $\mu'(\alpha_i^\vee)$ là một số nguyên, và $s_i\mu' = \mu' - \mu'(\alpha_i^\vee)\alpha_i$. Nếu số nguyên này âm thì $s_i\mu' > \mu'$, trái với cách chọn $\mu'$. Vậy $\mu'$ là trội. Theo phần 1, $\mu' = \lambda$.

*Phần 3.* Ta có $\rho(\alpha_i^\vee) = 1$ theo chứng minh của @lem:wint-denominator, và $\lambda(\alpha_i^\vee)$ là một số nguyên. Mỗi đối nghiệm dương là một tổng các đối nghiệm đơn, nên chỉ cần xét các $\alpha_i^\vee$. Vậy $\lambda(\alpha_i^\vee) \ge 0$ có cùng nghĩa với $(\lambda + \rho)(\alpha_i^\vee) > 0$. Một điểm như vậy ứng với một điểm của buồng $C$, và chỉ $w = e$ giữ cố định nó.
:::

::: check chk:wint-weights
1. Tìm các trọng của $S^2\mathbb{C}^3$ dưới $U(3)$ và nói trọng nào trong số chúng là lớn nhất theo thứ tự này.
2. $\rho$ có nằm trong $X^*(T)$ với $U(2)$ không? Với $U(3)$ thì sao?
3. Những $a\omega_1 + b\omega_2$ nào có tính chất $e^{a\omega_1 + b\omega_2}$ bằng $1$ trên tâm của $SU(3)$?
:::
