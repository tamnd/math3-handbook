---
title: "Một hệ thức và mọi liên hợp của nó"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/01-dlwt-opening.md
source_hash: "4a91c583"
translator: agent
reviewed_by: ""
---

Số $1 - \sqrt2\,e$ có thể bằng không hay không? Nếu có, thì $e = 1/\sqrt2$. Vậy ta có thể tính $e = 2.718\ldots$ và thấy rằng điều đó sai. Ta tìm một lập luận không cần đến độ lớn của $e$. Nhân với số có hệ số liên hợp:
$$ (1 - \sqrt2\,e)(1 + \sqrt2\,e) = 1 - 2e^2 . $$ {#eq:dlwt-first-product}
Nếu thừa số thứ nhất bằng không, thì $1 - 2e^2 = 0$. Đây là một hệ thức của $e$ với hệ số nguyên, và @thm:dliu-e loại trừ nó. Thừa số kia không nhất thiết bằng không. Nó có mặt vì nó làm cho các hệ số trở thành hữu tỉ.

Các số ở đây là $1 - \sqrt2\,e = -2.8442\ldots$ và $1 - 2e^2 = -13.7781\ldots$. Tương tự, $\beta_0 + \beta_1e + \dots + \beta_me^m \neq 0$ với mọi số đại số $\beta_0, \dots, \beta_m$ không cùng bằng không: ta nhân trên các liên hợp của các hệ số. Vậy $e$ cũng siêu việt trên $\overline{\mathbb{Q}}$. Các số mũ có thể cũng là số đại số hay không, như trong $1 + e^{\sqrt2} - 3e^{\sqrt3}$?

## Hai cách phát biểu của định lý

::: theorem thm:dlwt-linear (Định lý Lindemann-Weierstrass, cách phát biểu tuyến tính) {lean="none: the pinned Mathlib has only LindemannWeierstrass.exp_polynomial_approx; later versions have linearIndependent_exp"}
Cho $\alpha_1, \dots, \alpha_n$ là các số đại số phân biệt, và cho $\beta_1, \dots, \beta_n$ là các số đại số không cùng bằng không. Khi đó
$$ \beta_1e^{\alpha_1} + \dots + \beta_ne^{\alpha_n} \neq 0 . $$
:::

Nói cách khác, các số $e^\alpha$ với $\alpha \in \overline{\mathbb{Q}}$ độc lập tuyến tính trên $\overline{\mathbb{Q}}$. **Định lý Lindemann-Weierstrass** là phát biểu này, hoặc phát biểu sau đây.

::: theorem thm:dlwt-independence (Định lý Lindemann-Weierstrass, cách phát biểu độc lập) {lean="none: not in the pinned Mathlib; later versions have algebraicIndependent_exp"}
Cho $\alpha_1, \dots, \alpha_n$ là các số đại số độc lập tuyến tính trên $\mathbb{Q}$. Khi đó $e^{\alpha_1}, \dots, e^{\alpha_n}$ độc lập đại số trên $\mathbb{Q}$.
:::

Cách phát biểu thứ hai cho thấy rõ nhất điều mới ở đây. Chẳng hạn, $1$ và $\sqrt2$ độc lập tuyến tính trên $\mathbb{Q}$, nên không có hệ thức đa thức nào giữa $e$ và $e^{\sqrt2}$. Điều kiện này là cần thiết: từ $\alpha_3 = 2\alpha_1 - \alpha_2$, ta được $e^{\alpha_3}e^{\alpha_2} = (e^{\alpha_1})^2$.

Với $\alpha_1 = 0$ và $\alpha_2 = \alpha \neq 0$, cách phát biểu thứ nhất nói rằng $e^\alpha$ siêu việt. Đây là phát biểu mà A5 đưa ra không kèm chứng minh (@prop:aclo-hermite-lindemann). Với $\alpha = i\pi$, nó lại cho @thm:dliu-pi.

::: proposition prop:dlwt-equivalent (Hai cách phát biểu tương đương) {lean="none: a step of the proof on paper"}
Mỗi định lý trong hai định lý @thm:dlwt-linear và @thm:dlwt-independence đều suy ra định lý kia. Cách phát biểu tuyến tính còn suy ra rằng các số $e^{\alpha_i}$ của cách phát biểu thứ hai độc lập đại số trên $\overline{\mathbb{Q}}$.
:::

Chiều thứ nhất cần một nhận xét về các số mũ. Với chiều thứ hai, ta viết các số mũ theo một cơ sở và dùng một mẫu số chung.

::: proof
*Từ tuyến tính đến độc lập.* Cho $\alpha_1, \dots, \alpha_n$ là các số đại số độc lập tuyến tính trên $\mathbb{Q}$, và cho $P \neq 0$ là một đa thức theo $x_1, \dots, x_n$ với hệ số trong $\overline{\mathbb{Q}}$. Viết $P = \sum_kp_kx^k$, trong đó $k = (k_1, \dots, k_n)$ chạy qua hữu hạn vectơ số mũ và $p_k \neq 0$. Khi đó
$$ P(e^{\alpha_1}, \dots, e^{\alpha_n}) = \sum_kp_ke^{k_1\alpha_1 + \dots + k_n\alpha_n} . $$ {#eq:dlwt-monomials}
Các vectơ khác nhau $k$ và $k'$ cho các số mũ khác nhau. Thật vậy, từ $\sum_ik_i\alpha_i = \sum_ik'_i\alpha_i$, ta được $\sum_i(k_i - k'_i)\alpha_i = 0$ với hệ số nguyên, nên $k = k'$. Do đó @eq:dlwt-monomials là một tổng như trong @thm:dlwt-linear, và nó khác không.

*Từ độc lập đến tuyến tính.* Giả sử $\sum_{i=1}^n\beta_ie^{\alpha_i} = 0$ với các $\alpha_i$ phân biệt. Bỏ đi các số hạng có $\beta_i = 0$. Một số hạng $\beta_1e^{\alpha_1}$ với $\beta_1 \neq 0$ thì khác không, nên còn lại ít nhất hai số hạng, và có một số mũ khác $0$. Vì vậy, không gian vectơ trên $\mathbb{Q}$ sinh bởi các số mũ có một cơ sở $\gamma_1, \dots, \gamma_m$ với $m \geq 1$. Các tọa độ của các $\alpha_i$ trong cơ sở này là số hữu tỉ. Gọi $d$ là một mẫu số chung, và đặt $\delta_j = \gamma_j/d$. Khi đó $\alpha_i = \sum_{j=1}^mk_{ij}\delta_j$ với $k_{ij} \in \mathbb{Z}$. Các số $\delta_j$ là số đại số và độc lập tuyến tính trên $\mathbb{Q}$. Theo @thm:dlwt-independence, các số $y_j = e^{\delta_j}$ độc lập đại số trên $\mathbb{Q}$. Chọn một số nguyên $M$ sao cho $k_{ij} + M \geq 0$ với mọi $i$ và $j$. Nhân hệ thức với $(y_1 \cdots y_m)^M$:
$$ P(y_1, \dots, y_m) = 0 \quad\text{với}\quad P = \sum_{i=1}^n\beta_ix_1^{k_{i1}+M} \cdots x_m^{k_{im}+M} . $$
Các $\alpha_i$ phân biệt, nên các đơn thức phân biệt và $P \neq 0$.

Các hệ số của $P$ là số đại số, không phải số hữu tỉ. Gọi $L$ là một trường số trong $\mathbb{C}$ chứa chúng và là Galois trên $\mathbb{Q}$, với nhóm $G$. Gọi $P^\sigma$ là $P$ với $\sigma \in G$ tác động lên các hệ số. Tích $R = \prod_{\sigma \in G}P^\sigma$ không đổi khi một phần tử của $G$ tác động lên các hệ số của nó, nên các hệ số này là số hữu tỉ (@thm:ftgt-galois-equiv). Tích này khác không, vì một vành đa thức trên một trường không có ước của không. Nhưng $R(y_1, \dots, y_m) = 0$, vì $P$ là một trong các thừa số. Điều này mâu thuẫn với sự độc lập của các $y_j$.
:::

Đoạn cuối cùng là thủ thuật của @eq:dlwt-first-product, áp dụng cho đa thức. Ta sẽ còn dùng nó hai lần nữa. Chỉ cần chứng minh cách phát biểu tuyến tính là đủ, và việc này chiếm bốn mục tiếp theo.

## Kế hoạch của chứng minh

1. Thay hệ thức bằng một hệ thức có hệ số nguyên, với các số mũ xuất hiện theo từng tập liên hợp đầy đủ và các hệ số bằng nhau trên mỗi tập (@sec:dlwt-ring và @sec:dlwt-reduction).
2. Với mỗi số mũ $\alpha_i$, lấy một hàm phụ trợ $f_i$ và lập một số $J_i$ từ các tích phân Hermite. Hệ thức biến $J_i$ thành một tổng các giá trị của các đạo hàm (@sec:dlwt-integrals).
3. Tích $N = J_1 \cdots J_n$ là một số nguyên hữu tỉ. Nó chia hết cho $((p-1)!)^n$, và nó khác không (@sec:dlwt-proof).
4. Các tích phân cho $\lvert N\rvert \leq c^p$ với một hằng số $c$. Với một số nguyên tố $p$ lớn, số này nhỏ hơn $((p-1)!)^n$, và ta có mâu thuẫn.

Chứng minh này theo Baker [@baker1975b, Chapter 1]. Lindemann phát biểu định lý vào năm 1882 [@lindemann1882], và Weierstrass đưa ra chứng minh đầy đủ đầu tiên vào năm 1885 [@weierstrass1885b].

::: example ex:dlwt-degree-sine (Một độ và một radian)
Số $\sin 1^\circ$ có siêu việt không? Một độ bằng $\frac{\pi}{180}$. Số $\zeta = e^{i\pi/180}$ thỏa mãn $\zeta^{360} = 1$, nên nó là số đại số, và $\sin1^\circ = \frac{\zeta - \zeta^{-1}}{2i} = 0.01745\ldots$ cũng vậy. Ở đây, số mũ $i\pi/180$ không phải là số đại số, và định lý không nói gì. Nhưng $2i\sin1 = e^i - e^{-i}$, với góc tính bằng radian, có các số mũ đại số. Nếu $s = \sin 1$ là số đại số, thì $e^i - e^{-i} - 2is\,e^0 = 0$ là một hệ thức với các số mũ phân biệt $i$, $-i$, $0$. Vậy $\sin 1 = 0.84147\ldots$ siêu việt.
:::

::: check chk:dlwt-opening
1. Khai triển tích của $1 - \zeta e$ trên ba căn bậc ba $\zeta$ của đơn vị.
2. Các số $e^{\sqrt2}$ và $e^{\sqrt8}$ có độc lập đại số không? Các số mũ có vấn đề gì?
3. Trong nửa sau của chứng minh, cho $n = 2$, $\alpha_1 = \frac12$, $\alpha_2 = -\frac13$. Cho biết $\delta_1$, các $k_{i1}$, và $M$ nhỏ nhất.
:::
