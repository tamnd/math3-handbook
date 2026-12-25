---
title: "Đa thức phụ trợ"
source: content/T8-diophantine-approximation/08-roth/04-drot-polynomial.md
source_hash: "4396454b"
translator: agent
reviewed_by: ""
---

Ta dựng đa thức của bước 1 trong kế hoạch, cho số nguyên đại số thực $\alpha$ bậc $n \geq 2$ với đa thức tối tiểu monic $f$. Ta viết $D = d_1 + \dots + d_m$ và $N = (d_1 + 1)\cdots(d_m + 1)$. Từ $d_h + 1 \leq 2^{d_h}$, ta được $N \leq 2^D$.

## Các lũy thừa của một số nguyên đại số

Mọi lũy thừa của $\alpha$ là một tổ hợp nguyên của $1, \alpha, \dots, \alpha^{n-1}$:
$$ \alpha^k = \sum_{l=0}^{n-1}a_{kl}\,\alpha^l, \qquad a_{kl} \in \mathbb{Z}, \qquad \lvert a_{kl}\rvert \leq (1 + H(f))^k . $$ {#eq:drot-powers}
Với $k < n$, lấy $a_{kl} = 1$ khi $l = k$ và $0$ trong trường hợp khác. Viết $f = x^n + f_{n-1}x^{n-1} + \dots + f_0$. Từ @eq:drot-powers cho $k$ và $\alpha^n = -\sum_lf_l\alpha^l$, ta được $a_{k+1,l} = a_{k,l-1} - f_la_{k,n-1}$, với $a_{k,-1} = 0$. Vậy $\lvert a_{k+1,l}\rvert \leq (1 + H(f))\max_{l'}\lvert a_{kl'}\rvert$, và cận được suy ra bằng quy nạp. Các số $1, \alpha, \dots, \alpha^{n-1}$ độc lập tuyến tính trên $\mathbb{Q}$. Vì vậy, một tổ hợp $\sum_lb_l\alpha^l$ với các $b_l$ hữu tỉ chỉ bằng $0$ khi mọi $b_l$ bằng $0$.

## Mệnh đề

::: proposition prop:drot-polynomial (Đa thức phụ trợ) {lean="none: for this chapter only"}
Cho $\alpha$ là một số nguyên đại số thực bậc $n \geq 2$ với đa thức tối tiểu monic $f$, và cho $c = 4(1 + H(f))$. Cho $0 < \varepsilon < \frac12$, cho $m$ là một số nguyên với
$$ m > \frac{\log(2n)}{\varepsilon^2} , $$ {#eq:drot-m}
và cho $d_1, \dots, d_m$ là các số nguyên dương. Khi đó có $P \in \mathbb{Z}[x_1, \dots, x_m]$, $P \neq 0$, với các tính chất sau.

1. Đa thức $P$ có bậc không quá $d_h$ theo $x_h$ với mỗi $h$.
2. Ta có $H(P) \leq c^D$, trong đó $D = d_1 + \dots + d_m$.
3. Chỉ số của $P$ tại $(\alpha, \dots, \alpha)$ với các trọng số $1/d_1, \dots, 1/d_m$ ít nhất là $(\frac12 - \varepsilon)m$.
:::

::: proof
*Các ẩn.* Viết $P = \sum_{I\in B}p_Ix^I$, với một ẩn nguyên $p_I$ cho mỗi điểm trong $N$ điểm của hộp $B$. Tính chất 1 đúng với mọi cách chọn.

*Các phương trình.* Tính chất 3 đòi hỏi $\partial_JP(\alpha, \dots, \alpha) = 0$ với mỗi $J$ có trọng số nhỏ hơn $(\frac12 - \varepsilon)m$. Với $J$ nằm ngoài hộp, $\partial_JP = 0$ là hiển nhiên, nên ta chỉ cần xét các $J \in B$. Theo @lem:drot-counting, có không quá $e^{-2\varepsilon^2m}N$ điểm như vậy. Với một $J$ như vậy, theo @eq:drot-divided-monomial và @eq:drot-powers,
$$ \partial_JP(\alpha, \dots, \alpha) = \sum_{I\in B}p_I\binom IJ\alpha^{\lvert I\rvert - \lvert J\rvert} = \sum_{l=0}^{n-1}\Bigl(\sum_{I\in B}p_I\binom IJa_{\lvert I-J\rvert,l}\Bigr)\alpha^l , $$
trong đó $\binom IJ = \binom{i_1}{j_1}\cdots\binom{i_m}{j_m}$, và số này bằng $0$ trừ khi $I \geq J$ theo từng tọa độ. Biểu thức trên bằng $0$ nếu $n$ tổng bên trong bằng $0$. Vậy tính chất 3 được suy ra từ $M$ phương trình tuyến tính với hệ số nguyên, trong đó $M \leq n\,e^{-2\varepsilon^2m}N < n\,e^{-2\log(2n)}N = \frac N{4n} \leq \frac N2$ theo @eq:drot-m. Điểm $J = 0$ có trọng số $0 < (\frac12 - \varepsilon)m$, nên $M \geq n \geq 1$.

*Độ lớn của các hệ số.* Ta có $\binom IJ \leq 2^{\lvert I\rvert} \leq 2^D$ và $\lvert I - J\rvert \leq D$. Vậy giá trị tuyệt đối của mỗi hệ số không quá số nguyên $A = (2(1 + H(f)))^D$.

*Bổ đề Siegel.* Theo @lem:dgsc-siegel, có một nghiệm nguyên khác không với
$$ \max_I\lvert p_I\rvert \leq (NA)^{M/(N-M)} \leq NA \leq 2^D\,(2(1 + H(f)))^D = c^D , $$
vì $M \leq N - M$ và $NA \geq 1$. Điều này cho tính chất 2.
:::

Hằng số $c$ chỉ phụ thuộc vào $\alpha$, qua $H(f)$. Nó không phụ thuộc vào $\varepsilon$, $m$ hay các $d_h$, và đây là điều Mục 8.7 cần. Các $d_h$ không cần phải lớn.

## Các đạo hàm

::: corollary cor:drot-derivatives (Các đạo hàm) {lean="none: for this chapter only"}
Cho $P$ như trong @prop:drot-polynomial, và cho $J$ có trọng số $w$. Khi đó $\partial_JP$ có hệ số nguyên, có bậc không quá $d_h$ theo $x_h$, có $H(\partial_JP) \leq (2c)^D$, và có chỉ số ít nhất $(\frac12 - \varepsilon)m - w$ tại $(\alpha, \dots, \alpha)$.
:::

::: proof
Dùng hai hệ quả của @eq:drot-divided-monomial trong Mục 8.2 và quy tắc 3 của @prop:drot-index-rules.
:::

## Một trường hợp nhỏ tính bằng tay

::: example ex:drot-root-two (Đa thức cho căn bậc hai của hai)
Cho $\alpha = \sqrt2$, với $f = x^2 - 2$, $m = 2$ và $d = (2, 2)$. Ta tìm $P \in \mathbb{Z}[x, y]$ có bậc không quá $2$ theo mỗi biến và có chỉ số ít nhất $1 = \frac m2$ tại $(\sqrt2, \sqrt2)$. Các hệ số Taylor có trọng số nhỏ hơn $1$ ứng với $J = (0, 0)$, $(1, 0)$ và $(0, 1)$, mỗi hệ số có trọng số $0$ hoặc $\frac12$. Vậy $P$, $\partial_xP$ và $\partial_yP$ phải triệt tiêu tại $(\sqrt2, \sqrt2)$. Đây là $3$ điều kiện với các hệ số trong $\mathbb{Q}(\sqrt2)$, tức là $6$ phương trình hữu tỉ cho $9$ hệ số chưa biết. Một chương trình cho biết các phương trình có hạng $6$, nên các nghiệm lập thành một không gian có số chiều $3$. Một cơ sở là $(x - y)^2$, $(x - y)(xy - 2)$, $(xy - 2)^2$. Mỗi phần tử là một tích của hai nhân tử triệt tiêu tại $(\sqrt2, \sqrt2)$. Vậy chỉ số của nó ít nhất là $\frac12 + \frac12 = 1$ theo quy tắc 2 của @prop:drot-index-rules. Một phép tìm trên mọi hệ số trong $\{-1, 0, 1\}$ không cho nghiệm khác không nào. Vậy giá trị nhỏ nhất của $H(P)$ là $2$, và $(x - y)^2$ đạt giá trị đó.
:::

Ở đây $M = 6$ và $N = 9$, nên số mũ $M/(N - M)$ của bổ đề Siegel là $2$, chứ không phải không quá $1$: với $m = 2$, chỉ số $\frac m2$ tốn quá nhiều điều kiện. Với $\varepsilon = \frac1{10}$ và một số bậc hai $\alpha$, @eq:drot-m đòi hỏi $m \geq 139$.

::: check chk:drot-polynomial
1. Viết $\alpha^4$ và $\alpha^5$ dưới dạng tổ hợp của $1, \alpha, \alpha^2$ với $\alpha = \sqrt[3]2$, và so sánh với cận của @eq:drot-powers.
2. Tìm $c$ với $\alpha = \sqrt[3]2$ và với $\alpha = \frac{1 + \sqrt5}2$.
3. Kiểm tra rằng $(x - y)(xy - 2)$ có chỉ số bằng $1$, không lớn hơn, tại $(\sqrt2, \sqrt2)$ với $d = (2, 2)$.
:::
