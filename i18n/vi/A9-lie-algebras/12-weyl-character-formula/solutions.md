---
title: "Lời giải"
source: content/A9-lie-algebras/12-weyl-character-formula/solutions.md
source_hash: "dedd2536"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wchf-opening
1. $\dim L(4, 0) = \tfrac12 \cdot 5 \cdot 1 \cdot 6 = 15$ và $\dim L(1, 4) = \tfrac12 \cdot 2 \cdot 5 \cdot 7 = 35$.
2. Mỗi nghiệm có bội $1$, nên $0$ có bội $8 - 6 = 2$.
3. $(x - x^{-1})(x^3 + x + x^{-1} + x^{-3}) = x^4 - x^{-4}$, vì mọi số hạng khác triệt tiêu nhau.
:::

::: answer chk:wchf-characters
1. $(x^2 + 1 + x^{-2})^2 = x^4 + 2x^2 + 3 + 2x^{-2} + x^{-4}$. Trừ $\operatorname{ch} V(4) = x^4 + x^2 + 1 + x^{-2} + x^{-4}$. Phần còn lại $x^2 + 2 + x^{-2}$ là $\operatorname{ch} V(2) + \operatorname{ch} V(0)$. Vậy $V(2) \otimes V(2) \cong V(4) \oplus V(2) \oplus V(0)$.
2. Không. Một đặc trưng được $W$ cố định, và $s_1\omega_1 = \omega_1 - \alpha_1 \neq \omega_1$.
3. Có. Hai môđun có cùng đặc trưng, nên chúng đẳng cấu theo @prop:wchf-character-determines.
:::

::: answer chk:wchf-denominator
1. Các nghiệm dương là các tổng $\alpha_i + \dots + \alpha_j$ với $1 \leq i \leq j \leq 3$. Nghiệm $\alpha_1$ xuất hiện trong ba tổng, $\alpha_2$ trong bốn tổng và $\alpha_3$ trong ba tổng. Vậy $\rho = \tfrac12(3\alpha_1 + 4\alpha_2 + 3\alpha_3)$.
2. $A_{\omega_1} = 0$, vì $\langle\omega_1, \alpha_2\rangle = 0$. Phép phản xạ $s_2$ cố định $\omega_1$, nên các số hạng triệt tiêu nhau theo từng cặp.
3. Cả hai vế trở thành $0$. Ở vế trái mọi thừa số là $1 - 1$. Ở vế phải có số phần tử $w$ với $\varepsilon(w) = 1$ bằng số phần tử với $\varepsilon(w) = -1$.
:::

::: answer chk:wchf-infinitesimal
1. Chỉ với $\lambda = -1$, nghiệm của phương trình $\lambda = -\lambda - 2$.
2. Theo định lý Harish-Chandra chúng là các trọng $w\rho - \rho$. Nhóm con ổn định của $\rho$ trong $W$ là $\{1\}$, nên có sáu trọng. Chúng là sáu trọng của @ex:hwm-six.
:::

::: answer chk:wchf-freudenthal
1. Môđun phụ hợp là $L(\theta)$. Vậy $(\theta, \theta + 2\rho) = 1$ với dạng đến từ dạng Killing.
2. Lấy $(\alpha, \alpha) = 2$, và cho $\mu$ có trị riêng của $h$ là $m - 2j$, trong đó $1 \leq j \leq m$. Bình phương chuẩn của trọng có trị riêng $a$ là $\tfrac12a^2$. Vậy thừa số là $\tfrac12\bigl((m + 1)^2 - (m - 2j + 1)^2\bigr) = 2j(m + 1 - j)$. Nếu mọi bội cao hơn là $1$, thì vế phải là $2\sum_{k=1}^{j} (m - 2j + 2k) = 2j(m + 1 - j)$. Vậy bội tại $\mu$ là $1$.
3. $\alpha_1$, $\alpha_2$ và $\alpha_1 + \alpha_2$. Các nghiệm nhân đôi không phải là trọng.
:::

::: answer chk:wchf-character-formula
1. Đồng cấu $\mathbb{Z}[\Lambda] \to \mathbb{Z}$ với $e^\mu \mapsto 1$ đưa $D$ đến $0$. Một phần tử khả nghịch không thể được đưa đến $0$.
2. Nó nói rằng $\operatorname{ch} L(0) = 1$, vì tử thức và mẫu thức bằng nhau.
3. Đó là các $\mu$ trong $-Q^+$ với $\lvert\mu + \rho\rvert = \lvert\rho\rvert$. Các vectơ $\mu + \rho$ thuộc $Q$ và có độ dài của $\rho = \alpha_1 + \alpha_2$, nên chúng là sáu nghiệm. Vậy $S$ gồm $0$, $-\alpha_1$, $-\alpha_2$, $-2\alpha_1 - \alpha_2$, $-\alpha_1 - 2\alpha_2$ và $-2\alpha_1 - 2\alpha_2$.
:::

::: answer chk:wchf-dimension
1. $A = 4$ và $B = 1$ trong @eq:wchf-g2-dimension cho $\tfrac1{120} \cdot 4 \cdot 1 \cdot 5 \cdot 6 \cdot 7 \cdot 11 = 77$.
2. Định lý cho $\dim V(m) = m + 1$. Với $(\alpha, \alpha) = 2$, @eq:wchf-principal là $\sum_{i=0}^{m} e^{t(m - 2i)/2} = (e^{t(m + 1)/2} - e^{-t(m + 1)/2})/(e^{t/2} - e^{-t/2})$.
3. $\dim L(k\rho) = (k + 1)^N$ với $N = \lvert\Phi^+\rvert$, vì mỗi thừa số là $(k + 1)(\rho, \alpha)/(\rho, \alpha)$.
:::

::: answer chk:wchf-kostant
1. Cho $\lambda$ và $\mu$ có các trị riêng $m$ và $a$. Nếu $m - a$ lẻ, cả hai số hạng là $0$. Nếu không $m_\lambda(\mu) = p(\tfrac{m - a}2\alpha) - p(\tfrac{-m - a - 2}2\alpha)$, và $p(k\alpha) = 1$ với $k \geq 0$ và là $0$ với $k < 0$. Với $a > m$ đây là $0 - 0$. Với $-m \leq a \leq m$ nó là $1 - 0$. Với $a \leq -m - 2$ nó là $1 - 1$.
2. Với $w = 1$ số hạng là $p(k\rho) = k + 1$. Với $w \neq 1$ nghiệm $w\rho$ là một trong $\alpha_1$, $\alpha_2$ hoặc là một nghiệm âm. Khi đó $(k + 1)w\rho - \rho$ có một hệ số âm. Vậy $m_\lambda(0) = k + 1$.
:::

::: answer chk:wchf-tensor
1. Ở đây $\mu + \rho = (3, 1)$. Ba trọng cho $(4, 1)$, $(2, 2)$ và $(3, 0)$. Điểm cuối nằm trên một gương. Vậy $L(2, 0) \otimes L(1, 0) \cong L(3, 0) \oplus L(1, 1)$, và $18 = 10 + 8$.
2. Một lần. Mọi trọng của tích tensor đều $\leq \lambda + \mu$, và $\lambda + \mu$ có bội $1$.
:::

::: answer chk:wchf-link-a8
1. Các trọng là các trọng của các tích $e_ie_j$ với $i \leq j$. Vậy giá trị là $t_1^2 + t_2^2 + t_3^2 + t_1t_2 + t_1t_3 + t_2t_3 = 3 - 1 - 1 + 1 = 2$.
2. Với $x = e^{iu}$, @eq:wchf-sl2-character cho $\sin((m + 1)u)/\sin u$ khi $u$ không phải là một bội của $\pi$.
:::

## Bài tập

::: solution exr:wchf-dims-sl3
1. $1$ tại $(0, 0)$. $3$ tại $(1, 0)$ và $(0, 1)$. $6$, $8$, $6$ tại $(2, 0)$, $(1, 1)$, $(0, 2)$. $10$, $15$, $15$, $10$ tại $(3, 0)$, $(2, 1)$, $(1, 2)$, $(0, 3)$.
2. Nếu $a + 1$ và $b + 1$ đều lẻ, thì tổng $a + b + 2$ của chúng là chẵn. Vậy một trong ba thừa số là chẵn.
:::

::: solution exr:wchf-product-sl2
1. $(x^2 + 1 + x^{-2})(x + x^{-1}) = x^3 + 2x + 2x^{-1} + x^{-3}$.
2. Đây là $(x^3 + x + x^{-1} + x^{-3}) + (x + x^{-1})$. Vậy $V(2) \otimes V(1) \cong V(3) \oplus V(1)$ theo @prop:wchf-character-determines.
:::

::: solution exr:wchf-rho-g2
Các nghiệm dương là $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$, $2\alpha_1 + \alpha_2$, $3\alpha_1 + \alpha_2$ và $3\alpha_1 + 2\alpha_2$. Các hệ số của $\alpha_1$ có tổng $1 + 0 + 1 + 2 + 3 + 3 = 10$, và các hệ số của $\alpha_2$ có tổng $0 + 1 + 1 + 1 + 1 + 2 = 6$. Vậy $\rho = 5\alpha_1 + 3\alpha_2$. Khi đó $\langle\rho, \alpha_1\rangle = 5 \cdot 2 + 3 \cdot (-3) = 1$ và $\langle\rho, \alpha_2\rangle = 5 \cdot (-1) + 3 \cdot 2 = 1$.
:::

::: solution exr:wchf-tensor-other-side
Ta có $(1, 1) + \rho = (2, 2)$. Các trọng $(1, 0)$, $(-1, 1)$ và $(0, -1)$ cho $(3, 2)$, $(1, 3)$ và $(2, 1)$. Cả ba đều là trội ngặt. Trừ đi $\rho$ chúng là $(2, 1)$, $(0, 2)$ và $(1, 0)$. Vậy $L(1, 1) \otimes L(1, 0) \cong L(2, 1) \oplus L(0, 2) \oplus L(1, 0)$. Trong ví dụ có tám số hạng, ba số hạng nằm trên các gương và một số hạng có dấu $-$. Lấy các trọng của môđun nhỏ hơn thì dễ hơn.
:::

::: solution exr:wchf-rho-pairs
1. Theo @lem:wgrp-simple-permutes, $s_i$ hoán vị tập $P$ các nghiệm dương khác $\alpha_i$. Với $\beta \in P$ ta có $\langle s_i\beta, \alpha_i\rangle = \langle\beta, s_i\alpha_i\rangle = -\langle\beta, \alpha_i\rangle$, vì $s_i$ bảo toàn dạng. Vậy tổng trên $P$ bằng số đối của chính nó, và nó là $0$.
2. Nghiệm dương còn lại là $\alpha_i$, với $\langle\alpha_i, \alpha_i\rangle = 2$. Vậy $\langle2\rho, \alpha_i\rangle = 2$. Ánh xạ $v \mapsto (\langle v, \alpha_i\rangle)_i$ là đơn ánh trên $E$, vì các $\alpha_i$ sinh ra không gian $E$. Cả $\rho$ và $\omega_1 + \dots + \omega_\ell$ đều có ảnh $(1, \dots, 1)$, nên chúng bằng nhau.
:::

::: solution exr:wchf-casimir-lowest
1. Phần tử $w_0$ đưa $\Phi^+$ đến $-\Phi^+$ (@prop:wgrp-longest). Vậy $w_0\lambda - \alpha = w_0(\lambda - w_0\alpha)$ với $\alpha \in \Phi^+$, và $-w_0\alpha$ là một nghiệm dương. Vectơ $\lambda - w_0\alpha$ không $\leq \lambda$, nên nó không phải là một trọng, và $w_0\lambda - \alpha$ cũng không. Vậy $y_\alpha u = 0$. Trong @eq:wchf-casimir ta có $x_\alpha y_\alpha + y_\alpha x_\alpha = 2x_\alpha y_\alpha - t_\alpha$, và phần tử này tác động lên $u$ như $-(w_0\lambda, \alpha)$. Vậy giá trị là $(w_0\lambda, w_0\lambda) - (w_0\lambda, 2\rho)$. Vì $w_0\rho = -\rho$ và $w_0$ bảo toàn dạng, đây là $(\lambda, \lambda) + (w_0\lambda, 2w_0\rho) = (\lambda, \lambda + 2\rho)$.
2. Với $i \neq j$ các ma trận $E_{ij}$ và $E_{ji}$ đối ngẫu với nhau đối với dạng $\operatorname{tr}(xy)$. Tổng $\sum_{i \neq j} E_{ij}E_{ji}e_1$ có các số hạng với $i = 1$ và $j = 2, 3$, nên nó là $2e_1$. Phần từ $H$ cho $(\varepsilon_1, \varepsilon_1)$. Phần tử $t = E_{11} - \tfrac13I$ của $H$ thỏa mãn $\operatorname{tr}(th) = \varepsilon_1(h)$ với $h \in H$, nên số này là $\operatorname{tr}(t^2) = \tfrac49 + \tfrac19 + \tfrac19 = \tfrac23$. Giá trị là $\tfrac83$. @eq:wchf-casimir-sl3 cho $\tfrac23 + 2 = \tfrac83$ tại $(1, 0)$.
:::

::: solution exr:wchf-zero-weight
Lấy $(\alpha, \alpha) = 2$. Ở đây $\lambda = \rho = \alpha_1 + \alpha_2$. Thừa số tại $\mu = 0$ là $\lvert2\rho\rvert^2 - \lvert\rho\rvert^2 = 8 - 2 = 6$. Trọng trội khác không duy nhất $\leq \rho$ là $\rho$, nên mọi trọng khác không thuộc quỹ đạo của $\rho$. Chúng là sáu nghiệm, với bội $1$, và $k\alpha$ với $k \geq 2$ không phải là một trọng. Vế phải là $2 \cdot 3 \cdot (\alpha, \alpha) = 12$. Vậy $6m(0) = 12$ và $m(0) = 2$.
:::

::: solution exr:wchf-a2-denominator
Tích là $(a - a^{-1})(b - b^{-1})(ab - a^{-1}b^{-1})$. Hai thừa số đầu cho $ab - ab^{-1} - a^{-1}b + a^{-1}b^{-1}$. Nhân với $ab$ và với $-a^{-1}b^{-1}$:
$$ (a^2b^2 - a^2 - b^2 + 1) + (-1 + b^{-2} + a^{-2} - a^{-2}b^{-2}) . $$
Các số hạng $1$ và $-1$ triệt tiêu nhau. Với $a^2 = e^{\alpha_1}$, $b^2 = e^{\alpha_2}$ và $\rho = \alpha_1 + \alpha_2$ đây là
$$ e^\rho - e^{\alpha_1} - e^{\alpha_2} + e^{-\alpha_1} + e^{-\alpha_2} - e^{-\rho} . $$
Bây giờ $s_1\rho = \rho - \alpha_1 = \alpha_2$ và $s_2\rho = \alpha_1$, cả hai với dấu $-$. Rồi $s_1s_2\rho = s_1\alpha_1 = -\alpha_1$ và $s_2s_1\rho = -\alpha_2$, với dấu $+$. Phần tử cuối cùng $s_1s_2s_1$ đưa $\rho$ đến $s_1(-\alpha_2) = -\alpha_1 - \alpha_2 = -\rho$, với dấu $-$. Vậy tổng là $A_\rho$.
:::

::: solution exr:wchf-g2-dims
Với $(\alpha_1, \alpha_1) = 2$ và $(\alpha_2, \alpha_2) = 6$ ta có $d_1 = 1$ và $d_2 = 3$. Với $A = a + 1$ và $B = b + 1$, @eq:wchf-pairing cho các cột.

| $\lambda$ | $A$ | $3B$ | $A + 3B$ | $2A + 3B$ | $3A + 3B$ | $3A + 6B$ | tích |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $0$ | $1$ | $3$ | $4$ | $5$ | $6$ | $9$ | $3240$ |
| $(1, 0)$ | $2$ | $3$ | $5$ | $7$ | $9$ | $12$ | $22680$ |
| $(0, 1)$ | $1$ | $6$ | $7$ | $8$ | $9$ | $15$ | $45360$ |
| $(2, 0)$ | $3$ | $3$ | $6$ | $9$ | $12$ | $15$ | $87480$ |
| $(1, 1)$ | $2$ | $6$ | $8$ | $10$ | $12$ | $18$ | $207360$ |

Chia cho $3240$ để được $7$, $14$, $27$ và $64$.
:::

::: solution exr:wchf-linked
1. $s_i(\tau + \rho) = \tau + \rho - \langle\tau + \rho, \alpha_i\rangle\alpha_i$.
2. Vì $\langle\rho, \alpha_i\rangle = 1$, $k = \langle\tau, \alpha_i\rangle + 1$ là một số nguyên. Nếu $k = 0$, thì $\tau' = \tau$. Cho $k \geq 1$. Khi đó $\langle\tau, \alpha_i\rangle = k - 1 \geq 0$, và theo @lem:hwm-simple-step $M(\tau)$ có một vectơ trọng cao nhất có trọng $\tau - k\alpha_i = \tau'$. Một phần tử $z \in Z(\mathfrak{g})$ tác động lên vectơ này như $\chi_{\tau'}(z)$, và lên toàn bộ $M(\tau)$ như $\chi_\tau(z)$. Vậy hai số bằng nhau. Nếu $k < 0$, thì $\langle\tau' + \rho, \alpha_i\rangle = -k \geq 1$ và $s_i(\tau' + \rho) - \rho = \tau$. Vậy trường hợp trước áp dụng được khi đổi chỗ $\tau$ và $\tau'$.
3. Các phần tử $s_i$ sinh ra $W$. Áp dụng phần 2 nhiều lần để được khẳng định với $\tau \in \Lambda$ và mọi $w$. Bây giờ cố định $z \in Z(\mathfrak{g})$. Theo định lý PBW $z$ là một tổ hợp của các tích $y^ah^bx^c$, với một đơn thức $h^b$ trong cơ sở $h_{\alpha_1}, \dots, h_{\alpha_\ell}$ của $H$. Trên $v_\tau$ các tích với $c \neq 0$ cho $0$. Các tích với $c = 0$ và $a \neq 0$ cho các vectơ có trọng thấp hơn. Các tích với $a = c = 0$ cho $\prod_i \tau(h_{\alpha_i})^{b_i}v_\tau$. Vậy $\chi_\tau(z)$ là một đa thức theo các số $\tau(h_{\alpha_i})$. Với $w$ cố định hàm $\tau \mapsto \chi_\tau(z) - \chi_{w(\tau + \rho) - \rho}(z)$ cũng là một đa thức. Nó là $0$ khi mọi $\tau(h_{\alpha_i})$ là số nguyên. Một đa thức bằng $0$ trên $\mathbb{Z}^\ell$ là $0$, bằng quy nạp theo số biến. Vậy khẳng định đúng với mọi $\tau \in H^*$.
:::

::: solution exr:wchf-strings
1. Trong cơ sở của @eq:sltw-action ta có $fv_i = (i + 1)v_{i+1}$ với $i < m$, $fv_m = 0$ và $ev_{i+1} = (m - i)v_i$. Vậy $efv_i = (i + 1)(m - i)v_i$, cả với $i = m$. Các trị riêng của $h$ trên $v_0, \dots, v_i$ là $m, m - 2, \dots, m - 2i$. Chúng có trung bình $m - i$, nên tổng của chúng là $(i + 1)(m - i)$.
2. Tổng $X = \bigoplus_k V_{\mu + k\alpha}$ được $e$, $h$, $f$ giữ nguyên, và $h$ có trị riêng $n + 2k$ trên $V_{\mu + k\alpha}$, trong đó $n = \langle\mu, \alpha\rangle$. Các trị riêng này khác nhau với các $k$ khác nhau. Vậy trong một phân tích của $X$ thành các hạng tử trực tiếp bất khả quy mỗi không gian trọng của $X$ là tổng của các không gian trọng của các hạng tử. Cho $Y \cong V(m)$ là một hạng tử trực tiếp. Ta chứng tỏ rằng $Y$ cho cùng một số vào cả hai vế của
$$ \operatorname{tr}_{V_\mu}(ef) = \sum_{k \geq 0} \langle\mu + k\alpha, \alpha\rangle\, m(\mu + k\alpha) . $$
Nếu $n$ là một trị riêng của $h$ trên $Y$, đây là phần 1. Nếu không, $Y$ cho $0$ vào vế trái. Mọi trị riêng trên $Y$ có cùng tính chẵn lẻ với $n$, nên $m < \lvert n\rvert$. Nếu $n > m$, thì không trị riêng nào trên $Y$ là $\geq n$, và $Y$ cho $0$ vào vế phải. Nếu $n < -m$, thì mọi trị riêng trên $Y$ đều $> n$. Tổng của chúng là $m + (m - 2) + \dots + (-m) = 0$, nên $Y$ lại cho $0$.
3. Chọn $x_\alpha = e$. Khi đó $y_\alpha = \tfrac12(\alpha, \alpha)f$, vì $[e, f] = h_\alpha = 2t_\alpha/(\alpha, \alpha)$ và $[x_\alpha, y_\alpha] = t_\alpha$. Nhân phương trình của phần 2 với $\tfrac12(\alpha, \alpha)$. Ta được
$$ \operatorname{tr}_{V_\mu}(x_\alpha y_\alpha) = \sum_{k \geq 0} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) . $$
Ngoài ra $x_\alpha y_\alpha + y_\alpha x_\alpha = 2x_\alpha y_\alpha - t_\alpha$. Vậy theo @eq:wchf-casimir vết của phần tử Casimir trên $V_\mu$ là
$$ (\mu, \mu)m(\mu) + \sum_{\alpha \in \Phi^+} \Bigl(2\sum_{k \geq 0} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) - (\mu, \alpha)m(\mu)\Bigr) . $$
Các số hạng với $k = 0$ và các số hạng cuối cùng nhau cho $\sum_\alpha (\mu, \alpha)m(\mu) = (\mu, 2\rho)m(\mu)$. Theo @prop:wchf-casimir-value vết là $(\lambda, \lambda + 2\rho)m(\mu)$. Trừ $(\mu, \mu + 2\rho)m(\mu)$, và dùng $(\nu, \nu + 2\rho) = \lvert\nu + \rho\rvert^2 - \lvert\rho\rvert^2$ với $\nu = \lambda$ và $\nu = \mu$. Đây là công thức cần chứng minh.
:::

::: solution exr:wchf-laplacian
1. Với $f = e^\mu$ và $g = e^\nu$ đây là $(\mu + \nu, \mu + \nu) = (\mu, \mu) + 2(\mu, \nu) + (\nu, \nu)$. Cả hai vế song tuyến tính theo $f$ và $g$.
2. Hệ số của $e^\mu$ trong $e^{-\alpha}G_\alpha$ là $g_\alpha(\mu + \alpha)$. Các ánh xạ $x_\alpha : V_\mu \to V_{\mu + \alpha}$ và $y_\alpha$ theo chiều ngược lại cho $\operatorname{tr}_{V_\mu}(y_\alpha x_\alpha) = g_\alpha(\mu + \alpha)$. Móc $[x_\alpha, y_\alpha] = t_\alpha$ là $(\mu, \alpha)$ trên $V_\mu$. Vậy $g_\alpha(\mu) - g_\alpha(\mu + \alpha) = (\mu, \alpha)m_\lambda(\mu)$, đây là phương trình thứ nhất. Vết của phần tử Casimir trên $V_\mu$ là $(\lambda, \lambda + 2\rho)m_\lambda(\mu)$, và theo @eq:wchf-casimir nó là $(\mu, \mu)m_\lambda(\mu) + \sum_\alpha (g_\alpha(\mu) + g_\alpha(\mu + \alpha))$. Đây là phương trình thứ hai.
3. Cho $D_\alpha$ là tích của các thừa số $e^{\beta/2} - e^{-\beta/2}$ trên các nghiệm dương $\beta \neq \alpha$. Với $g$ cố định ánh xạ $f \mapsto B(f, g)$ thỏa mãn quy tắc tích. Ngoài ra $B(e^{\pm\alpha/2}, \chi) = \pm\tfrac12e^{\pm\alpha/2}\nabla_\alpha(\chi)$. Vậy
$$ 2B(D, \chi) = \sum_{\alpha \in \Phi^+} D_\alpha\,(e^{\alpha/2} + e^{-\alpha/2})\nabla_\alpha(\chi) . $$
Mặt khác $D = D_\alpha e^{\alpha/2}(1 - e^{-\alpha})$, nên theo phần 2
$$ D(1 + e^{-\alpha})G_\alpha = D_\alpha e^{\alpha/2}(1 + e^{-\alpha})\nabla_\alpha(\chi) = D_\alpha(e^{\alpha/2} + e^{-\alpha/2})\nabla_\alpha(\chi) . $$
Vậy $D\sum_\alpha (1 + e^{-\alpha})G_\alpha = 2B(D, \chi)$, và phần 2 cho $2B(D, \chi) = (\lambda, \lambda + 2\rho)D\chi - D\mathcal{L}(\chi)$. Theo đồng nhất thức mẫu thức mọi số hạng của $D$ là $\pm e^{w\rho}$, nên $\mathcal{L}(D) = \lvert\rho\rvert^2D$. Theo phần 1
$$ \mathcal{L}(D\chi) = \lvert\rho\rvert^2D\chi + 2B(D, \chi) + D\mathcal{L}(\chi) = \bigl(\lvert\rho\rvert^2 + (\lambda, \lambda + 2\rho)\bigr)D\chi = \lvert\lambda + \rho\rvert^2D\chi . $$
4. Theo phần 3 mọi $\nu$ có hệ số khác không trong $D\chi$ thỏa mãn $\lvert\nu\rvert = \lvert\lambda + \rho\rvert$. Các trọng của $D$ đều $\leq \rho$ và các trọng của $\chi$ đều $\leq \lambda$, nên $\nu \leq \lambda + \rho$. Hệ số tại $\lambda + \rho$ là $1$. Tích $D\chi$ phản đối xứng, nên theo @lem:wchf-alternating nó là một tổ hợp của các $A_\nu$ với các $\nu$ trội ngặt thuộc loại này. Với một $\nu$ như vậy viết $\lambda + \rho - \nu = \sum k_i\alpha_i$ với $k_i \geq 0$. Khi đó $0 = \lvert\lambda + \rho\rvert^2 - \lvert\nu\rvert^2 = \sum k_i(\lambda + \rho + \nu, \alpha_i)$. Mọi số $(\lambda + \rho + \nu, \alpha_i)$ là dương, nên mọi $k_i$ là $0$. Vậy $\nu = \lambda + \rho$ và $D\chi = A_{\lambda + \rho}$. Vì $D = A_\rho$, đây là công thức đặc trưng.
:::

::: solution exr:wchf-q-dimension
1. Các đối nghiệm $\alpha^\vee = 2\alpha/(\alpha, \alpha)$ lập thành một hệ nghiệm trong $E$ với cùng các phép phản xạ, nên với cùng nhóm $W$. Nếu $\gamma$ là một vectơ chính quy với $\Phi^+ = \{\alpha : (\gamma, \alpha) > 0\}$, thì các $\alpha^\vee$ với $\alpha \in \Phi^+$ là một tập các nghiệm dương của $\Phi^\vee$. Cho $\rho^\vee$ là một nửa tổng của chúng. Một $\alpha_i^\vee$ không phải là tổng của hai đối nghiệm dương: các bội dương của các đối nghiệm này là các nghiệm dương $\beta$, $\beta'$, và $\alpha_i$ sẽ là một tổ hợp của $\beta$ và $\beta'$ với các hệ số dương. Khi đó cả hai sẽ là các bội của $\alpha_i$, một mâu thuẫn. Vậy các $\alpha_i^\vee$ là các nghiệm đơn của $\Phi^\vee$. Có $\ell$ nghiệm như vậy, nên chúng lập thành cơ sở nghiệm. Theo @prop:wchf-rho cho $\Phi^\vee$ và @eq:rsys-dual-pairing ta được
$$ (\alpha_i, \rho^\vee) = 2(\rho^\vee, \alpha_i^\vee)/(\alpha_i^\vee, \alpha_i^\vee) = 1 . $$
Vậy một trọng $\mu$ có độ sâu $j$ thỏa mãn $(\lambda - \mu, \rho^\vee) = j$.

   Đồng nhất thức mẫu thức cho $\Phi^\vee$ là $\sum_w \varepsilon(w)e^{w\rho^\vee} = \prod_{\alpha \in \Phi^+} (e^{\alpha^\vee/2} - e^{-\alpha^\vee/2})$. Với $\nu \in \Lambda$ thay $e^\sigma$ bằng $q^{-(\sigma, \nu)}$. Phép thay này bảo toàn các tích. Vì $(\alpha^\vee, \nu) = \langle\nu, \alpha\rangle$, ta được
$$ \sum_{w \in W} \varepsilon(w)q^{-(w\nu, \rho^\vee)} = \prod_{\alpha \in \Phi^+} \bigl(q^{-\langle\nu, \alpha\rangle/2} - q^{\langle\nu, \alpha\rangle/2}\bigr) = q^{-(\nu, \rho^\vee)}\prod_{\alpha \in \Phi^+} \bigl(1 - q^{\langle\nu, \alpha\rangle}\bigr) , $$
trong đó ta đã thay $w$ bằng $w^{-1}$ ở vế trái, và đã dùng $\sum_{\alpha} \tfrac12\langle\nu, \alpha\rangle = (\nu, \rho^\vee)$ ở vế phải. Vế trái là giá trị của $A_\nu$ dưới $e^\mu \mapsto q^{-(\mu, \rho^\vee)}$. Áp dụng ánh xạ này vào $A_\rho \cdot \operatorname{ch} L(\lambda) = A_{\lambda + \rho}$. Với $q > 0$, $q \neq 1$ giá trị của $A_\rho$ khác $0$, vì mọi $\langle\rho, \alpha\rangle$ là dương. Vậy
$$ \sum_\mu m_\lambda(\mu)q^{-(\mu, \rho^\vee)} = q^{-(\lambda, \rho^\vee)}\prod_{\alpha \in \Phi^+} \frac{1 - q^{\langle\lambda + \rho, \alpha\rangle}}{1 - q^{\langle\rho, \alpha\rangle}} . $$
Nhân với $q^{(\lambda, \rho^\vee)}$.
2. Khi $q \to 1$ vế trái dần đến $\sum d_j = \dim L(\lambda)$. Thương $(1 - q^r)/(1 - q)$ dần đến $r$ với mỗi số thực $r$. Vậy vế phải dần đến $\prod \langle\lambda + \rho, \alpha\rangle/\langle\rho, \alpha\rangle$.
3. Các số $\langle\lambda + \rho, \alpha\rangle$ là $3, 3, 6$, và các $\langle\rho, \alpha\rangle$ là $1, 1, 2$. Vậy tổng là
$$ (1 + q + q^2)^2(1 + q^2 + q^4) = 1 + 2q + 4q^2 + 4q^3 + 5q^4 + 4q^5 + 4q^6 + 2q^7 + q^8 . $$
Các số $d_0, \dots, d_8$ là $1, 2, 4, 4, 5, 4, 4, 2, 1$, với tổng $27$.
:::

::: solution exr:wchf-kostant-recursion
1. So sánh các hệ số của $e^{\mu + \rho}$ trong $A_\rho \cdot \operatorname{ch} L(\lambda) = A_{\lambda + \rho}$. Ở vế trái nó là $\sum_w \varepsilon(w)m_\lambda(\mu + \rho - w\rho)$. Ở vế phải các điểm $u(\lambda + \rho)$ khác nhau, vì $\lambda + \rho$ là trội ngặt. Vậy hệ số là $\varepsilon(u)$ hoặc $0$.
2. Theo @lem:wchf-verma-character với $\lambda = 0$ và theo @eq:wchf-partition, $D \cdot \sum_\gamma p(\gamma)e^{-\gamma} = e^\rho$ trong $\mathcal{E}$. Ở đây $D = \sum_w \varepsilon(w)e^{w\rho}$. Hệ số của $e^{\rho - \gamma}$ ở vế trái là tổng của $\varepsilon(w)p(\gamma')$ trên các cặp với $w\rho - \gamma' = \rho - \gamma$, tức là, $\gamma' = \gamma - (\rho - w\rho)$.
3. Cho $K(\mu) = \sum_u \varepsilon(u)p(u(\lambda + \rho) - (\mu + \rho))$. Khi đó
$$ \sum_{w \in W} \varepsilon(w)K(\mu + \rho - w\rho) = \sum_{u \in W} \varepsilon(u)\sum_{w \in W} \varepsilon(w)\,p\bigl(u(\lambda + \rho) - (\mu + \rho) - (\rho - w\rho)\bigr) . $$
Nếu $u(\lambda + \rho) - (\mu + \rho)$ thuộc $Q$, thì theo phần 2 tổng bên trong là $1$ khi $u(\lambda + \rho) = \mu + \rho$ và là $0$ nếu không. Nếu nó không thuộc $Q$, thì mọi số hạng của tổng bên trong là $0$, vì $\rho - w\rho \in Q$. Vậy $K$ có tính chất của phần 1.

   Cho $\delta = m_\lambda - K$. Khi đó $\sum_w \varepsilon(w)\delta(\mu + \rho - w\rho) = 0$, nên
$$ \delta(\mu) = -\sum_{w \neq 1} \varepsilon(w)\,\delta(\mu + (\rho - w\rho)) . $$
Mọi $\rho - w\rho$ với $w \neq 1$ là một phần tử khác không của $Q^+$, vì $\rho$ là trội ngặt. Nếu $\mu \leq \lambda$ là sai, thì $\delta(\mu) = 0$. Với $m_\lambda$ điều này suy ra từ @thm:hwm-structure. Với $K$ nó suy ra từ $u(\lambda + \rho) \leq \lambda + \rho$. Với $\mu = \lambda - \sum k_i\alpha_i$ dùng quy nạp theo $\sum k_i \geq 0$. Mọi số hạng ở vế phải ứng với một tổng nhỏ hơn hoặc với một trọng không $\leq \lambda$, nên chúng là $0$. Vậy $\delta = 0$.
:::

::: solution exr:wchf-kostant-source
1. Theo @eq:wchf-kostant với $\nu = \lambda + \rho$ ta phải chứng tỏ rằng với $w \neq 1$ vectơ $w\nu - \nu + \gamma$ không thuộc $Q^+$. Vectơ $w\nu$ không trội, vì mỗi quỹ đạo chỉ có một vectơ trội và $\nu$ có nhóm con ổn định $\{1\}$. Vậy có một $i$ với $\langle w\nu, \alpha_i\rangle < 0$. Đặt $\beta = -w^{-1}\alpha_i$. Khi đó $n = \langle\nu, \beta\rangle = -\langle w\nu, \alpha_i\rangle > 0$, và $\beta$ là một nghiệm dương vì $\nu$ là trội. Đối nghiệm của $\beta$ là một tổng của các đối nghiệm đơn với các hệ số nguyên $\geq 0$ không đồng thời bằng $0$. Vậy $n \geq \min_j \langle\nu, \alpha_j\rangle \geq k_i + 1$. Bây giờ
$$ \nu - w\nu = (\nu - s_iw\nu) + (s_iw\nu - w\nu) = (\nu - s_iw\nu) + n\alpha_i . $$
Biểu thức trong ngoặc thứ nhất thuộc $Q^+$, vì $\nu$ là trội. Vậy hệ số của $\alpha_i$ trong $\gamma - (\nu - w\nu)$ nhiều nhất là $k_i - n < 0$. Chỉ còn lại $w = 1$, với số hạng $p(\gamma)$.
2. Đặt $A = a + 1$ và $B = b + 1$. Các vectơ $\nu - w\nu$ là $0$, $A\alpha_1$ và $B\alpha_2$ với $w = 1, s_1, s_2$. Với ba $w$ còn lại chúng là $(A + B)\alpha_1 + B\alpha_2$, $A\alpha_1 + (A + B)\alpha_2$ và $(A + B)(\alpha_1 + \alpha_2)$. Vì $\mu$ là trội,
$$ a - 2k + l \geq 0, \qquad b - 2l + k \geq 0 . $$
Hai lần bất đẳng thức thứ nhất cộng với bất đẳng thức thứ hai cho $3k \leq 2a + b$, nên $k < A + B$. Theo cùng cách đó $l < A + B$. Vậy ba $w$ cuối cho $0$, và
$$ m_\lambda(\mu) = p(k\alpha_1 + l\alpha_2) - p((k - A)\alpha_1 + l\alpha_2) - p(k\alpha_1 + (l - B)\alpha_2) . $$
Theo @eq:hwm-partition-a2 số hạng thứ nhất là $\min(k, l) + 1$. Nếu $k \leq a$ và $l \leq b$, các số hạng khác là $0$. Khi đó $\min(k, l) \leq a$ và $\min(k, l) \leq b$, và khẳng định đúng. Cho $k > a$. Bất đẳng thức thứ nhất cho $l \geq k + (k - a) > k$. Bất đẳng thức thứ hai cho $b \geq l + (l - k) > l$. Vậy số hạng thứ ba là $0$, và $m_\lambda(\mu) = (k + 1) - (k - A + 1) = A = a + 1$. Vì $a < k < l < b$, đây là $\min(k, l, a, b) + 1$. Trường hợp $l > b$ cũng như vậy với hai nghiệm đổi chỗ cho nhau.
3. Các trọng $(2, 2)$, $(0, 3)$, $(3, 0)$, $(1, 1)$ và $(0, 0)$ có $(k, l) = (0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$ và $(2, 2)$. Vậy các bội là $1, 1, 1, 2, 3$, như trong @ex:wchf-freudenthal-22.
:::

::: solution exr:wchf-adjoint-zero
1. Phần tử Casimir của dạng Killing tác động lên $\mathfrak{g} = L(\theta)$ như một số $s$. Vết của nó ở đó là $\sum_i \operatorname{tr}(\operatorname{ad} x_i \operatorname{ad} y_i) = \sum_i \kappa(x_i, y_i) = \dim \mathfrak{g}$ với các cơ sở đối ngẫu, nên $s = 1$. Trong @eq:wchf-freudenthal với $\mu = 0$ thừa số là $\lvert\theta + \rho\rvert^2 - \lvert\rho\rvert^2 = 1$. Các trọng khác không là các nghiệm, với bội $1$. Với một nghiệm $\alpha$ vectơ $k\alpha$ với $k \geq 2$ không phải là một nghiệm. Vậy $m(0) = 2\sum_{\alpha \in \Phi^+} (\alpha, \alpha) = \sum_{\alpha \in \Phi} (\alpha, \alpha)$. Ở đây $m(0) = \dim H$.

   Với chứng minh kia cho $u_1, \dots, u_\ell$ là một cơ sở trực chuẩn của $E$. Theo @eq:rtsp-form-as-sum, $1 = (u_j, u_j) = \sum_{\alpha \in \Phi} (\alpha, u_j)^2$. Tổng trên $j$ là $\ell = \sum_{\alpha \in \Phi} (\alpha, \alpha)$.
2. Quỹ đạo của một nghiệm ngắn chứa một vectơ trội, và đây là một nghiệm ngắn. Giả sử $\beta \neq \beta'$ là hai nghiệm ngắn trội. Một nghiệm trội $\beta = \sum k_i\alpha_i$ là dương, và mọi $k_i$ là dương. Thật vậy, cho $k_i = 0$. Khi đó $(\beta, \alpha_i) = \sum_j k_j(\alpha_j, \alpha_i) \leq 0$. Vậy số này là $0$, và $\alpha_i$ trực giao với mọi $\alpha_j$ có $k_j > 0$. Khi đó cơ sở nghiệm tách thành hai phần trực giao, trái với tính bất khả quy (@prop:rsys-irreducible-base). Vậy $(\beta, \beta') = \sum k_i(\alpha_i, \beta') > 0$, vì $\beta' \neq 0$ là trội. Hai nghiệm khác nhau có cùng độ dài với tích dương thỏa mãn $\langle\beta, \beta'\rangle = 1$. Vậy $\beta - \beta' = s_{\beta'}\beta$ là một nghiệm. Đổi tên hai nghiệm nếu nó âm, để nó là dương. Khi đó $(\beta', \beta - \beta') \geq 0$, vì $\beta'$ là trội. Nhưng $(\beta', \beta) - (\beta', \beta') = -\tfrac12(\beta', \beta') < 0$, một mâu thuẫn.
3. Mọi trọng $\mu$ của $L(\theta_s)$ thỏa mãn $(\mu, \mu) \leq (\theta_s, \theta_s)$ theo @eq:hwm-norm. Môđun là không gian sinh bởi các vectơ mà ta được từ một vectơ trọng cao nhất bằng các $f_i$ của các nghiệm đơn (@lem:hwm-generators). Vậy ta đi được từ $\theta_s$ đến mọi trọng qua các trọng, mỗi lần trừ một nghiệm đơn. Ta chứng tỏ rằng mỗi bước dẫn từ một nghiệm ngắn hoặc $0$ đến một nghiệm ngắn hoặc $0$.

   - Cho $\nu$ là một nghiệm ngắn, và cho $\nu - \alpha_i$ là một trọng. Nếu $\nu = \alpha_i$, kết quả là $0$. Cho $\nu \neq \alpha_i$. Từ $\lvert\nu - \alpha_i\rvert^2 \leq \lvert\nu\rvert^2$ ta được $2(\nu, \alpha_i) \geq (\alpha_i, \alpha_i)$, nên $\langle\nu, \alpha_i\rangle \geq 1$. Vì $\nu$ không dài hơn $\alpha_i$ và không phải là một bội của nó, $\langle\nu, \alpha_i\rangle < 2$ theo bất đẳng thức Cauchy và Schwarz. Vậy $\nu - \alpha_i = s_i\nu$ là một nghiệm ngắn.
   - Cho $\nu = 0$, và cho $-\alpha_i$ là một trọng. Khi đó $(\alpha_i, \alpha_i) \leq (\theta_s, \theta_s)$, nên $-\alpha_i$ là một nghiệm ngắn.

   Theo phần 2 mọi nghiệm ngắn thuộc quỹ đạo của $\theta_s$. Vậy tất cả đều là trọng, với bội $1$. Bây giờ lấy $\mu = 0$ trong công thức Freudenthal. Các trọng $k\alpha$ với $k \geq 1$ và $\alpha \in \Phi^+$ là các nghiệm ngắn dương, với $k = 1$. Vậy
$$ (\theta_s, \theta_s + 2\rho)\,m(0) = 2 \cdot \tfrac12N_s\,(\theta_s, \theta_s) . $$
Chia cho $(\theta_s, \theta_s)$ và dùng $2(\rho, \theta_s)/(\theta_s, \theta_s) = \langle\rho, \theta_s\rangle$.
4. Số chiều là $N_s + m(0)$.

   - $B_n$: các nghiệm ngắn là các $\pm\varepsilon_i$, nên $N_s = 2n$ và $\theta_s = \varepsilon_1$. Ở đây $\rho = (n - \tfrac12, \dots, \tfrac12)$, nên $\langle\rho, \varepsilon_1\rangle = 2n - 1$ và $m(0) = 1$. Số chiều là $2n + 1$.
   - $C_n$ với $n \geq 2$: các nghiệm ngắn là các $\pm\varepsilon_i \pm \varepsilon_j$ với $i < j$, nên $N_s = 2n(n - 1)$ và $\theta_s = \varepsilon_1 + \varepsilon_2$. Ở đây $\rho = (n, n - 1, \dots, 1)$, nên $\langle\rho, \theta_s\rangle = 2n - 1$ và $m(0) = n - 1$. Số chiều là $(n - 1)(2n + 1)$.
   - $F_4$: các nghiệm ngắn là $8$ nghiệm $\pm\varepsilon_i$ và $16$ nghiệm có các tọa độ nửa nguyên, nên $N_s = 24$. Nghiệm trội là $\varepsilon_1$, vì $(\varepsilon_1, \rho)$ là tích lớn nhất của một nghiệm ngắn với $\rho$. Khi đó $\langle\rho, \varepsilon_1\rangle = 11$ và $m(0) = 2$. Số chiều là $26$.
   - $G_2$: $N_s = 6$ và $\theta_s = 2\alpha_1 + \alpha_2$. Với $(\alpha_1, \alpha_1) = 2$ ta có $(\rho, \theta_s) = 2 + 3 = 5$, nên $\langle\rho, \theta_s\rangle = 5$ và $m(0) = 1$. Số chiều là $7$.
:::

::: solution exr:wchf-compute
1. Các hàm `Freudenthal` và `Dimension` của `examples/A9/characters` cho các bảng sau. Quỹ đạo của $(a, b)$ có $6$ phần tử nếu $a, b > 0$, có $3$ phần tử nếu đúng một trong hai số là $0$, và có $1$ phần tử với $(0, 0)$.

   | $L(2, 2)$ | $(2, 2)$ | $(3, 0)$ | $(0, 3)$ | $(1, 1)$ | $(0, 0)$ |
   | --- | --- | --- | --- | --- | --- |
   | quỹ đạo | $6$ | $3$ | $3$ | $6$ | $1$ |
   | bội | $1$ | $1$ | $1$ | $2$ | $3$ |

   Tổng là $6 + 3 + 3 + 12 + 3 = 27$.

   | $L(3, 3)$ | $(3, 3)$ | $(4, 1)$ | $(1, 4)$ | $(2, 2)$ | $(3, 0)$ | $(0, 3)$ | $(1, 1)$ | $(0, 0)$ |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | quỹ đạo | $6$ | $6$ | $6$ | $6$ | $3$ | $3$ | $6$ | $1$ |
   | bội | $1$ | $1$ | $1$ | $2$ | $2$ | $2$ | $3$ | $4$ |

   Tổng là $18 + 12 + 12 + 18 + 4 = 64$.
2. $\dim L(\omega_8) = 248$ và $\dim L(\omega_1) = 3875$.
:::

::: solution exr:wchf-lean
```lean
import Mathlib

example :
    ((2 + 1) / 1 * ((2 + 1) / 1) * ((2 + 2 + 2) / 2) : ℚ) = 27 ∧
      ((3 + 1) / 1 * ((3 + 1) / 1) * ((3 + 3 + 2) / 2) : ℚ) = 64 := by
  constructor <;> norm_num
```

Các thừa số là $\langle\lambda + \rho, \alpha\rangle/\langle\rho, \alpha\rangle$ với $\alpha_1$, $\alpha_2$ và $\alpha_1 + \alpha_2$. Tactic `norm_num` tính cả hai số hữu tỉ.
:::
