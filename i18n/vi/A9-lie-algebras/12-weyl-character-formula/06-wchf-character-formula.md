---
title: "Công thức đặc trưng Weyl"
source: content/A9-lie-algebras/12-weyl-character-formula/06-wchf-character-formula.md
source_hash: "0f044995"
translator: agent
reviewed_by: ""
---

Đặc trưng của một môđun Verma đã biết từ Chương 11. Ta viết $\operatorname{ch} L(\lambda)$ thành một tổ hợp của các đặc trưng như vậy. Khi đó phần tử Casimir và tính đối xứng dưới $W$ không để lại lựa chọn nào cho các hệ số.

## Các đặc trưng có vô hạn số hạng

Một môđun Verma có vô hạn trọng, nên đặc trưng của nó không thuộc $\mathbb{Z}[\Lambda]$. Ta cần một vành lớn hơn.

Cho $\mathcal{E}$ là tập các tổng hình thức $f = \sum_{\mu \in H^*} f_\mu e^\mu$ với $f_\mu \in \mathbb{Z}$ thỏa mãn điều kiện sau. Có hữu hạn phần tử $\nu_1, \dots, \nu_r \in H^*$ sao cho mọi $\mu$ với $f_\mu \neq 0$ thỏa mãn $\mu \leq \nu_i$ với một $i$ nào đó. Ta cộng các tổng như vậy theo từng số hạng, và ta nhân chúng theo công thức
$$ fg = \sum_{\sigma} \Bigl(\sum_{\mu + \nu = \sigma} f_\mu g_\nu\Bigr)e^\sigma . $$

Tích được xác định, vì tổng bên trong là hữu hạn. Giả sử $\mu \leq \nu_i$ và $\nu \leq \nu'_j$ với $\mu + \nu = \sigma$. Khi đó $\nu_i - \mu$ và $\nu'_j - \nu$ là các phần tử của $Q^+$ có tổng $\nu_i + \nu'_j - \sigma$. Một phần tử của $Q^+$ là tổng của hai phần tử của $Q^+$ theo hữu hạn cách. Hơn nữa $\sigma \leq \nu_i + \nu'_j$, nên $fg \in \mathcal{E}$. Vậy $\mathcal{E}$ là một vành giao hoán, và nó chứa $\mathbb{Z}[\Lambda]$ như một vành con. Nhóm $W$ tác động lên $\mathbb{Z}[\Lambda]$ nhưng không tác động lên $\mathcal{E}$, vì $w$ có thể biến một tổng bị chặn trên thành một tổng không bị chặn trên.

Cho $V$ là một môđun trọng cao nhất có trọng cao nhất $\lambda \in H^*$. Các không gian trọng của nó có số chiều hữu hạn, và các trọng của nó đều $\leq \lambda$ (@thm:hwm-structure). Vậy $\operatorname{ch} V = \sum_\mu (\dim V_\mu)e^\mu$ thuộc $\mathcal{E}$, và ta định nghĩa $\operatorname{ch}$ theo cùng cách cho các môđun con và các thương của $V$. Quy tắc $\operatorname{ch} V = \operatorname{ch} U + \operatorname{ch}(V/U)$ với một môđun con $U$ vẫn đúng, với chứng minh của @prop:wchf-character-ring.

::: lemma lem:wchf-verma-character (Đặc trưng của một môđun Verma) {lean="none: Mathlib has no Verma modules and no formal characters of modules of infinite dimension"}
Trong $\mathcal{E}$ mẫu thức Weyl khả nghịch, và với mọi $\lambda \in H^*$
$$ \operatorname{ch} M(\lambda) = e^\lambda\prod_{\alpha \in \Phi^+} (1 - e^{-\alpha})^{-1}, \qquad D \cdot \operatorname{ch} M(\lambda) = e^{\lambda + \rho} . $$
:::

::: proof
Với $\alpha \in \Phi^+$ tổng cấp số nhân $\sum_{a \geq 0} e^{-a\alpha}$ thuộc $\mathcal{E}$, và tích của nó với $1 - e^{-\alpha}$ là $1$. Vậy $1 - e^{-\alpha}$ khả nghịch. Tích của các nghịch đảo này trên mọi $\alpha \in \Phi^+$ là tổng của $e^{-\sum a_\alpha\alpha}$ trên mọi họ $(a_\alpha)$ các số nguyên $\geq 0$. Theo @def:hwm-partition-function đây là
$$ \prod_{\alpha \in \Phi^+} (1 - e^{-\alpha})^{-1} = \sum_{\gamma \in Q^+} p(\gamma)\, e^{-\gamma} . $$ {#eq:wchf-partition}
Theo @cor:hwm-verma-dims, $\operatorname{ch} M(\lambda) = \sum_\gamma p(\gamma)e^{\lambda - \gamma}$. Đây là phương trình thứ nhất. Nhân nó với $D = e^\rho\prod (1 - e^{-\alpha})$ để được phương trình thứ hai.
:::

## Một tổ hợp của các đặc trưng Verma

Cho $\lambda \in \Lambda^+$. Các đặc trưng $\operatorname{ch} M(\mu)$ nào có thể xuất hiện trong $\operatorname{ch} L(\lambda)$? Đặt
$$ S = \{\mu \in H^* : \mu \leq \lambda \text{ và } \lvert\mu + \rho\rvert = \lvert\lambda + \rho\rvert\} . $$
Các $\mu$ này thuộc $\lambda - Q^+ \subseteq \Lambda \subseteq E$, và $\mu + \rho$ nằm trên một mặt cầu của $E$. Một dàn có hữu hạn điểm trên một mặt cầu, nên $S$ hữu hạn. Theo @prop:wchf-casimir-value phần tử Casimir $c$ tác động lên một môđun trọng cao nhất như cùng một số mỗi khi trọng cao nhất thuộc $S$.

::: lemma lem:wchf-verma-expansion (Khai triển theo các đặc trưng Verma) {lean="none: needs Verma modules and composition series, which Mathlib does not have for Lie modules"}
Cho $\lambda \in \Lambda^+$, với tập hữu hạn $S$ ở trên. Có các số nguyên $a_\mu$ cho các $\mu \in S$, trong đó $a_\lambda = 1$, sao cho
$$ \operatorname{ch} L(\lambda) = \sum_{\mu \in S} a_\mu \operatorname{ch} M(\mu) . $$
:::

::: proof
Kế hoạch là viết mỗi $\operatorname{ch} M(\mu)$ thành một tổng của các đặc trưng $\operatorname{ch} L(\nu)$ với $\nu \in S$, rồi nghịch đảo một ma trận tam giác.

*Từ $M$ đến $L$.* Cho $V$ là một môđun trọng cao nhất có trọng cao nhất $\mu \in S$. Ta chứng tỏ rằng $\operatorname{ch} V$ là một tổng của các đặc trưng $\operatorname{ch} L(\nu)$ với $\nu \in S$ và $\nu \leq \mu$. Dùng quy nạp theo $d(V) = \sum_{\nu \in S} \dim V_\nu$, số này hữu hạn và $\geq 1$. Nếu $V$ bất khả quy, thì $V \cong L(\mu)$. Nếu không, cho $V'$ là môđun con tối đại của $V$. Mọi trọng của nó đều $\leq \mu$, và chỉ có hữu hạn phần tử của $\mu - Q^+$ cao hơn một phần tử cho trước. Vậy $V'$ có một trọng tối đại $\nu$. Một $u \in V'_\nu$ khác không bị $\mathfrak{n}^+$ triệt tiêu, nên nó là một vectơ trọng cao nhất.

Phần tử $c$ tác động lên $V$ như $\lvert\mu + \rho\rvert^2 - \lvert\rho\rvert^2$ và lên $u$ như $\lvert\nu + \rho\rvert^2 - \lvert\rho\rvert^2$. Hai số này bằng nhau, và $\nu \leq \mu \leq \lambda$. Vậy $\nu \in S$. Cho $U = U(\mathfrak{g})u$. Khi đó $U$ và $V/U$ là các môđun trọng cao nhất với các trọng cao nhất $\nu$ và $\mu$ trong $S$. Vậy $d(U) \geq 1$ và $d(V/U) \geq 1$, và $d(U) + d(V/U) = d(V)$. Theo quy nạp cả hai đặc trưng là các tổng có dạng đã nêu, và $\operatorname{ch} V$ cũng vậy.

*Từ $L$ đến $M$.* Áp dụng điều này cho $V = M(\mu)$. Trọng $\mu$ có bội $1$ trong $M(\mu)$, nên $\operatorname{ch} L(\mu)$ xuất hiện đúng một lần. Vậy với $\mu \in S$
$$ \operatorname{ch} M(\mu) = \operatorname{ch} L(\mu) + \sum_{\nu \in S,\; \nu < \mu} b_{\mu\nu} \operatorname{ch} L(\nu) $$
với các số nguyên $b_{\mu\nu} \geq 0$. Đánh số các phần tử của $S$ sao cho các trọng nhỏ hơn đứng trước. Khi đó các phương trình này có một ma trận tam giác với các phần tử nguyên và với $1$ trên đường chéo. Nghịch đảo của nó cũng thuộc loại này. Hàng của $\lambda$ trong ma trận nghịch đảo cho khẳng định.
:::

## Công thức

::: theorem thm:wchf-character-formula (Công thức đặc trưng Weyl) {lean="none: Mathlib has no Weyl character formula in v4.36.0"}
Cho $\lambda \in \Lambda^+$. Khi đó
$$ \operatorname{ch} L(\lambda) = \frac{\displaystyle\sum_{w \in W} \varepsilon(w)\, e^{w(\lambda + \rho)}}{\displaystyle\sum_{w \in W} \varepsilon(w)\, e^{w\rho}} . $$ {#eq:wchf-character-formula}
:::

Đây là **công thức đặc trưng Weyl**. Nó có nghĩa là $A_\rho \cdot \operatorname{ch} L(\lambda) = A_{\lambda + \rho}$ trong $\mathbb{Z}[\Lambda]$. Vành này là một miền nguyên và $A_\rho \neq 0$, nên phương trình này xác định $\operatorname{ch} L(\lambda)$.

::: proof
Kế hoạch là tính $D \cdot \operatorname{ch} L(\lambda)$ trong $\mathcal{E}$. Phần tử Casimir hạn chế các trọng xuất hiện, và tính đối xứng dưới $W$ đưa câu hỏi về các trọng trội. Chỉ còn lại một trong số đó.

*Ít trọng.* Theo @lem:wchf-verma-expansion và @lem:wchf-verma-character,
$$ D \cdot \operatorname{ch} L(\lambda) = \sum_{\mu \in S} a_\mu\, D \cdot \operatorname{ch} M(\mu) = \sum_{\mu \in S} a_\mu e^{\mu + \rho}, \qquad a_\lambda = 1 . $$ {#eq:wchf-surviving}
Mọi $\mu$ ở đây thỏa mãn $\mu \leq \lambda$ và $\lvert\mu + \rho\rvert = \lvert\lambda + \rho\rvert$.

*Tính đối xứng.* Vế trái là tích của hai phần tử của $\mathbb{Z}[\Lambda]$, và ở đó $W$ tác động. Ta có $w(D) = \varepsilon(w)D$ theo chứng minh của @prop:wchf-denominator, và $w(\operatorname{ch} L(\lambda)) = \operatorname{ch} L(\lambda)$. Vậy tích phản đối xứng. Theo @lem:wchf-alternating nó là tổng của $a_\mu A_{\mu + \rho}$ trên những $\mu \in S$ mà $\mu + \rho$ là trội ngặt.

*Một trọng trội.* Cho $\mu \in S$ với $\mu + \rho$ trội ngặt. Khi đó $\mu \in \Lambda^+$, và $\lambda - \mu = \sum k_i\alpha_i$ với $k_i \geq 0$. Vậy
$$ 0 = \lvert\lambda + \rho\rvert^2 - \lvert\mu + \rho\rvert^2 = (\lambda + \mu + 2\rho, \lambda - \mu) = \sum_{i=1}^{\ell} k_i\,(\lambda + \mu + 2\rho, \alpha_i) . $$
Mỗi $(\lambda + \mu + 2\rho, \alpha_i)$ là dương, vì $\lambda$ và $\mu$ là trội và $(\rho, \alpha_i) > 0$. Vậy mọi $k_i$ là $0$, và $\mu = \lambda$. Do đó $D \cdot \operatorname{ch} L(\lambda) = a_\lambda A_{\lambda + \rho} = A_{\lambda + \rho}$. Theo @prop:wchf-denominator, $D = A_\rho$.
:::

Từ tâm $Z(\mathfrak{g})$ chứng minh chỉ dùng phần tử Casimir, và không dùng @thm:wchf-harish-chandra. @exr:wchf-laplacian cho một chứng minh thứ hai, không có các môđun Verma.

Theo @eq:wchf-surviving ta cũng biết mọi $a_\mu$. Các phần tử của $S$ với $a_\mu \neq 0$ là các $w(\lambda + \rho) - \rho$, với $a_\mu = \varepsilon(w)$, nên
$$ \operatorname{ch} L(\lambda) = \sum_{w \in W} \varepsilon(w) \operatorname{ch} M(w(\lambda + \rho) - \rho) . $$ {#eq:wchf-verma-sum}
Với $\mathfrak{sl}_2$ đây là $\operatorname{ch} V(m) = \operatorname{ch} M(m) - \operatorname{ch} M(-m - 2)$.

## Ví dụ

::: example ex:wchf-lambda-rho (Môđun $L(\rho)$)
Cho $\lambda = \rho$. Tử thức là $A_{2\rho}$. Đồng cấu vành $\mathbb{Z}[\tfrac12\Lambda] \to \mathbb{Z}[\Lambda]$ với $e^\mu \mapsto e^{2\mu}$ đưa $A_\rho$ đến $A_{2\rho}$. Vậy theo đồng nhất thức mẫu thức $A_{2\rho} = \prod (e^\alpha - e^{-\alpha})$. Mỗi thừa số là $(e^{\alpha/2} - e^{-\alpha/2})(e^{\alpha/2} + e^{-\alpha/2})$, và
$$ \operatorname{ch} L(\rho) = \prod_{\alpha \in \Phi^+} (e^{\alpha/2} + e^{-\alpha/2}) = e^\rho\prod_{\alpha \in \Phi^+} (1 + e^{-\alpha}) . $$ {#eq:wchf-rho-module}
Vậy $\dim L(\rho) = 2^N$ với $N = \lvert\Phi^+\rvert$. Với $\mathfrak{sl}_3$, $L(\rho) = L(1, 1)$ là môđun phụ hợp có số chiều $2^3 = 8$. Bội của nó tại $0$ là số cách viết $\rho = \alpha_1 + \alpha_2$ thành một tổng các nghiệm dương khác nhau, và số này là $2$. @fig:wchf-alternating-sum cho thấy tử thức. Với $B_2$ và $G_2$ các số chiều là $16$ và $64$.
:::

::: figure fig:wchf-alternating-sum {fig=a9-wchf-alternating-sum width=0.72}
Sáu số hạng của tử thức cho môđun $L(1, 1)$ của $\mathfrak{sl}_3$. Chúng đứng tại các điểm $w(\lambda + \rho)$, là các nghiệm nhân đôi, với các dấu $\varepsilon(w)$. Các dấu xen kẽ nhau quanh hình lục giác. Các chấm nhỏ là các trọng của $L(1, 1)$.
:::

Ở hạng hai gói `examples/A9/characters` tính thương trong @eq:wchf-character-formula bằng phép chia. Nó lấy số hạng của tử thức có $(\mu, \rho)$ lớn nhất và chia số hạng ấy cho $e^\rho$, số hạng lớn nhất của mẫu thức. Rồi nó trừ và lặp lại. Với $A_2$, $B_2$ và $G_2$ và mọi $\lambda = (a, b)$ với $a, b \leq 3$ kết quả khớp với công thức Freudenthal.

::: check chk:wchf-character-formula
1. Vì sao $D^{-1}$ không phải là một phần tử của $\mathbb{Z}[\Lambda]$?
2. Định lý nói gì với $\lambda = 0$?
3. Với $\mathfrak{sl}_3$ và $\lambda = 0$ hãy liệt kê tập $S$.
:::
