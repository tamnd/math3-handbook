---
title: "Các môđun hữu hạn chiều"
source: content/A9-lie-algebras/11-highest-weight-modules/06-hwm-finite.md
source_hash: "161295cb"
translator: agent
reviewed_by: ""
---

Theo @thm:hwm-classification mỗi $\lambda \in H^*$ cho một môđun bất khả quy $L(\lambda)$ với trọng cao nhất $\lambda$. Khi nào số chiều của nó hữu hạn? Với $1 \leq i \leq \ell$ cho $e_i, h_i, f_i$ là bộ ba của nghiệm đơn $\alpha_i$ từ @eq:rtsp-triple, và cho $S_i$ là không gian sinh bởi nó.

::: lemma lem:hwm-generators (Các phần tử sinh từ các nghiệm đơn) {lean="none: needs the triangular decomposition, which Mathlib does not have"}
Đại số Lie $\mathfrak{n}^+$ sinh bởi $e_1, \dots, e_\ell$, và $\mathfrak{n}^-$ sinh bởi $f_1, \dots, f_\ell$.
:::

::: proof
Cho $\beta$ là một nghiệm dương. Theo @prop:rsys-add-simple ta có thể viết $\beta = \alpha_{i_1} + \dots + \alpha_{i_k}$ sao cho mọi tổng riêng là một nghiệm. Nếu $\gamma$ và $\gamma + \alpha_i$ là các nghiệm, thì $[L_{\alpha_i}, L_\gamma] = L_{\gamma + \alpha_i}$ (@prop:rtsp-string). Vậy $L_\beta$ sinh bởi $[e_{i_k}, [\dots, [e_{i_2}, e_{i_1}] \dots]]$. Cùng chứng minh đó với $-\beta$ cho khẳng định về $\mathfrak{n}^-$.
:::

Vậy một vectơ trọng $v \neq 0$ là một vectơ trọng cao nhất ngay khi $e_iv = 0$ với mọi $i$.

## Trọng cao nhất là trội

::: proposition prop:hwm-finite-dominant (Điều kiện cần) {lean="none: needs the modules of sl2 of finite dimension, which Mathlib does not classify"}
Cho $V$ là một $\mathfrak{g}$-môđun bất khả quy hữu hạn chiều. Khi đó $V \cong L(\lambda)$ với đúng một $\lambda \in H^*$, và $\lambda$ là một trọng trội.
:::

::: proof
Theo @prop:rtsp-weight-decomposition, $V$ là tổng của các không gian trọng của nó và có hữu hạn trọng. Cho $\lambda$ là một trọng tối đại theo thứ tự @eq:hwm-order, và cho $0 \neq v \in V_\lambda$. Với $\beta \in \Phi^+$ không gian $L_\beta v$ nằm trong $V_{\lambda + \beta} = 0$. Vậy $v$ là một vectơ trọng cao nhất, và nó sinh ra $V$, vì $V$ bất khả quy. Theo @thm:hwm-classification, $V \cong L(\lambda)$, và $\lambda$ là duy nhất.

Với mỗi $i$ vectơ $v$ là một [[primitive-vector|vectơ nguyên thủy]] có trọng $\lambda(h_i)$ đối với $S_i \cong \mathfrak{sl}_2$. Vì $\dim V$ hữu hạn, @thm:sltw-classification nói rằng $\lambda(h_i)$ là một số nguyên $\geq 0$. Vậy $\lambda \in \Lambda^+$ theo @prop:hwm-lattice-basis.
:::

## Mọi trọng trội đều xuất hiện

::: theorem thm:hwm-dominant-finite (Số chiều hữu hạn) {lean="none: needs Verma modules and the Weyl group action on weights, which Mathlib does not have"}
Cho $\lambda \in H^*$. Môđun $L(\lambda)$ có số chiều hữu hạn khi và chỉ khi $\lambda$ là một trọng trội. Trong trường hợp đó $W$ hoán vị các trọng của $L(\lambda)$ và giữ nguyên các bội của chúng.
:::

::: proof
Một chiều là @prop:hwm-finite-dominant, và câu cuối khi đó là một phần của @prop:hwm-weights-integral. Với chiều còn lại, ta chứng tỏ rằng các lũy thừa của $e_i$ và $f_i$ triệt tiêu mỗi vectơ. Khi đó $W$ hoán vị các trọng, và chỉ có thể có hữu hạn trọng.

Cho $\lambda$ là trội, $m_i = \lambda(h_i)$ và $V = L(\lambda)$, với vectơ trọng cao nhất $v$.

*Một lũy thừa của $f_i$ triệt tiêu $v$.* Cho $w = f_i^{m_i + 1}v$. Theo @lem:hwm-simple-step, $w$ bằng $0$ hoặc là một vectơ trọng cao nhất có trọng $\lambda - (m_i + 1)\alpha_i$. Trong trường hợp thứ hai mọi trọng của môđun con $U(\mathfrak{g})w$ đều $\leq \lambda - (m_i + 1)\alpha_i$, theo @thm:hwm-structure. Khi đó $\lambda$ không nằm trong số chúng, và môđun con này không phải là $0$ cũng không phải là $V$. Điều này mâu thuẫn với tính bất khả quy của $V$. Vậy $w = 0$.

*Các lũy thừa của $e_i$ và $f_i$ triệt tiêu mọi vectơ.* Cho $V'$ là tập các $u \in V$ với $f_i^nu = 0$ với một $n$ nào đó. Nó là một không gian con chứa $v$. Với $x \in \mathfrak{g}$ và $u \in V$, quy nạp theo $n$ cho
$$ f_i^n x u = \sum_{j=0}^{n} \binom{n}{j} (\operatorname{ad} f_i)^j(x) \, f_i^{n-j} u . $$ {#eq:hwm-leibniz}
Ánh xạ $\operatorname{ad} f_i$ lũy linh trên $\mathfrak{g}$, vì nó hạ các trọng đi $\alpha_i$. Vậy nếu $u \in V'$, thì mọi số hạng bằng $0$ với $n$ lớn, và $xu \in V'$. Do đó $V'$ là một môđun con, và $V' = V$. Với $e_i$ cho $u \in V_\mu$. Vectơ $e_i^nu$ có trọng $\mu + n\alpha_i$, và trọng này không $\leq \lambda$ với $n$ lớn. Khi đó $e_i^nu = 0$.

*$W$ hoán vị các trọng.* Cho $\mu$ là một trọng của $V$ và $u \in V_\mu$. Vì $\mu \in \lambda - Q^+ \subseteq \Lambda$, $\mu(h_i)$ là một số nguyên. Theo định lý PBW cho $S_i$, môđun $U(S_i)u$ sinh bởi các vectơ $f_i^ae_i^cu$. Chỉ hữu hạn vectơ trong số này khác $0$, nên số chiều của nó hữu hạn. Theo @thm:hwm-structure các không gian $V_\mu$ và $V_{s_i\mu}$ có số chiều hữu hạn. Cho $U$ là tổng của các môđun $U(S_i)u$ với mọi $u$ trong một cơ sở của $V_\mu$ và một cơ sở của $V_{s_i\mu}$. $S_i$-môđun này có số chiều hữu hạn, và các trọng của nó như một môđun của $H$ nằm trong $\mu + \mathbb{Z}\alpha_i$. Như trong chứng minh của @prop:hwm-weights-integral, $V_\mu$ và $V_{s_i\mu}$ là các không gian trọng của nó ứng với các trọng $\mu(h_i)$ và $-\mu(h_i)$ của $S_i$. Theo @prop:sltw-symmetric chúng có cùng số chiều. Các $s_i$ sinh ra $W$, nên $\dim V_{w\mu} = \dim V_\mu$ với mọi $w \in W$.

*Có hữu hạn trọng.* Mọi trọng của $V$ thuộc $\lambda - Q^+ \subseteq \Lambda \subseteq E$. Mỗi trọng liên hợp qua $W$ với một trọng trội $\mu$ của $V$. Bây giờ $\lambda + \mu$ thuộc $\overline{C}$ và $\lambda - \mu$ là một tổng của các nghiệm đơn, nên
$$ (\lambda, \lambda) - (\mu, \mu) = (\lambda + \mu, \lambda - \mu) \geq 0 . $$ {#eq:hwm-norm}
Vậy $\mu$ nằm trong một hình cầu của $E$. Vì $\Lambda$ sinh bởi một cơ sở của $E$, hình cầu chỉ chứa hữu hạn điểm của nó. Nhóm $W$ hữu hạn (@prop:wgrp-finite), nên $V$ có hữu hạn trọng. Mỗi không gian trọng có số chiều hữu hạn, và $V$ cũng vậy.
:::

::: corollary cor:hwm-finite-classification (Định lý về trọng cao nhất) {lean="none: Mathlib has no theorem of the highest weight"}
Ánh xạ $\lambda \mapsto L(\lambda)$ là một song ánh từ tập $\Lambda^+$ các trọng trội đến tập các lớp đẳng cấu của các $\mathfrak{g}$-môđun bất khả quy hữu hạn chiều. Mọi $\mathfrak{g}$-môđun hữu hạn chiều là một tổng trực tiếp của các môđun $L(\lambda)$ với $\lambda \in \Lambda^+$.
:::

::: proof
Kết hợp @prop:hwm-finite-dominant và @thm:hwm-dominant-finite. Câu thứ hai suy ra từ định lý Weyl (@thm:ssla-weyl).
:::

## Tập các trọng

Những trọng $\leq \lambda$ nào thuộc về $L(\lambda)$? Chỉ cần tìm các trọng trội là đủ.

::: proposition prop:hwm-weight-set (Các trọng của một môđun hữu hạn chiều) {lean="none: needs the theorem of the highest weight, which Mathlib does not have"}
Cho $\lambda \in \Lambda^+$. Các trọng trội của $L(\lambda)$ là các $\mu \in \Lambda^+$ với $\mu \leq \lambda$. Tập mọi trọng là hợp của các quỹ đạo của chúng.
:::

::: proof
Các trọng của $L(\lambda)$ đều $\leq \lambda$, và $W$ hoán vị chúng. Vậy ta phải chứng tỏ rằng mỗi $\mu \in \Lambda^+$ với $\mu \leq \lambda$ là một trọng. Trong số các trọng $\nu$ của $L(\lambda)$ với $\nu \geq \mu$, ví dụ $\nu = \lambda$, chọn một trọng mà $\nu - \mu = \sum k_i\alpha_i$ có $\sum k_i$ nhỏ nhất. Giả sử $\gamma = \nu - \mu \neq 0$. Khi đó $(\gamma, \gamma) = \sum k_i(\gamma, \alpha_i) > 0$, nên có $j$ với $k_j > 0$ và $(\gamma, \alpha_j) > 0$. Vì $\mu$ là trội, $\langle\nu, \alpha_j\rangle = \langle\mu, \alpha_j\rangle + \langle\gamma, \alpha_j\rangle > 0$. Theo @prop:hwm-weights-integral, $\nu - \alpha_j$ là một trọng của $L(\lambda)$. Nó $\geq \mu$ với một tổng nhỏ hơn, và đây là một mâu thuẫn. Vậy $\nu = \mu$.
:::

Chứng minh này cũng là một thuật toán.

::: algorithm alg:hwm-dominant (Các trọng trội ở dưới một trọng trội)
Đầu vào: các số nguyên $\langle\alpha_i, \alpha_j\rangle$ và một trọng trội $\lambda$. Đầu ra: mọi trọng trội $\mu \leq \lambda$.

1. Bắt đầu một danh sách với $\lambda$.
2. Với mỗi $\nu$ của danh sách, theo thứ tự, và mỗi $j$ với $\langle\nu, \alpha_j\rangle > 0$, thêm $\nu - \alpha_j$ vào cuối nếu nó mới.
3. Trả về các phần tử của danh sách là trội.
:::

Mọi phần tử của danh sách là các trọng của $L(\lambda)$, nên danh sách hữu hạn. Chứng minh của @prop:hwm-weight-set, với tổng nhỏ nhất trên danh sách, chứng tỏ rằng mọi $\mu \leq \lambda$ trội đều được tìm thấy. Hàm `Dominant` trong `examples/A9/weights` là thuật toán này.

::: example ex:hwm-dominant (Các trọng trội của $A_2$)
Trừ $\alpha_1$ khỏi $(a, b)$ cho $(a - 2, b + 1)$, và trừ $\alpha_2$ cho $(a + 1, b - 2)$. Từ $(2, 2)$ thuật toán tìm thấy các trọng trội $(2, 2)$, $(0, 3)$, $(3, 0)$, $(1, 1)$ và $(0, 0)$. @fig:hwm-dominant-region cho thấy chúng trong buồng cơ bản. Các quỹ đạo có $6$, $3$, $3$, $6$ và $1$ điểm, nên $L(2\omega_1 + 2\omega_2)$ có $19$ trọng.
:::

::: figure fig:hwm-dominant-region {fig=a9-hwm-dominant-region width=0.66}
Các trọng trội của $A_2$ là các điểm của $\Lambda$ trong buồng cơ bản đóng. Cặp $(a, b)$ thay cho $a\omega_1 + b\omega_2$. Các điểm tô đặc là các trọng trội $\leq 2\omega_1 + 2\omega_2$. Chúng nằm trong miền tối, ở đó $\lambda - \mu$ là một tổ hợp của $\alpha_1$ và $\alpha_2$ với các hệ số $\geq 0$.
:::

::: check chk:hwm-finite
1. Với những $\lambda$ nào thì $L(\lambda)$ có số chiều $1$?
2. Cho $\mathfrak{g} = \mathfrak{sl}_3$ và $\lambda = \tfrac12\omega_1$. Những $f_i$ nào có một lũy thừa triệt tiêu vectơ trọng cao nhất của $L(\lambda)$?
3. Liệt kê các trọng của $L(2\omega_1)$ với $\mathfrak{sl}_3$ bằng @prop:hwm-weight-set.
:::
