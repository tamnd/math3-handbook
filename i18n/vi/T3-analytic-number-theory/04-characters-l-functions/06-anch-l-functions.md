---
title: "Hàm L của các đặc trưng"
source: content/T3-analytic-number-theory/04-characters-l-functions/06-anch-l-functions.md
source_hash: "6a83f56e"
translator: agent
reviewed_by: ""
---

::: definition def:anch-l-function (Hàm L của một đặc trưng)
Cho $\chi$ là một đặc trưng modulo $q$. Với $\sigma > 1$, đặt
$$ L(s, \chi) = \sum_{n = 1}^{\infty} \frac{\chi(n)}{n^s} . $$ {#eq:anch-l-function}
:::

Đây là một chuỗi Dirichlet (@def:ands-dirichlet-series), và với $q = 1$ nó là $\zeta(s)$.

::: remark rem:anch-l-name (Khái niệm này thuộc cuốn nào)
Hàm L Dirichlet là một khái niệm của T2. Chương này nhắc lại định nghĩa và chứng minh mọi điều mà các chương sau dùng.
:::

## Các tính chất đầu tiên

::: proposition prop:anch-l-basic (Sự hội tụ và tích Euler)
Cho $\chi$ là một đặc trưng modulo $q$.

1. Với $\sigma > 1$, chuỗi hội tụ tuyệt đối, và $L(s, \chi) = \prod_p \big( 1 - \chi(p) p^{-s} \big)^{-1} \neq 0$.
2. Giả sử $\chi \neq \chi_0$. Khi đó chuỗi hội tụ với $\sigma > 0$, và $L(s, \chi)$ chỉnh hình ở đó. Với mỗi số thực $x \ge 1$
$$ \Big| \sum_{n > x} \frac{\chi(n)}{n^s} \Big| \le \frac{q \, |s|}{\sigma} \, x^{-\sigma} \quad \text{và} \quad |L(s, \chi)| \le \frac{q \, |s|}{\sigma} . $$ {#eq:anch-l-tail}
3. Giả sử đặc trưng nguyên thủy $\chi^*$ modulo $f$ cảm sinh $\chi$. Khi đó với $\sigma > 1$
$$ L(s, \chi) = L(s, \chi^*) \prod_{p \mid q} \Big( 1 - \frac{\chi^*(p)}{p^s} \Big) . $$ {#eq:anch-l-induced}
Với đặc trưng chính, đây là $L(s, \chi_0) = \zeta(s) \prod_{p \mid q} (1 - p^{-s})$.
:::

::: proof
Phần 1 là @thm:ands-euler-product, vì $|\chi(n)| \le 1$ và $\chi$ nhân tính hoàn toàn.

Với phần 2, đặt $A(t) = \sum_{x < n \le t} \chi(n)$. Theo @eq:anch-trivial-sum, $|A(t)| \le q$. Theo phép lấy tổng từng phần (@thm:ands-partial-summation), tổng trên $x < n \le y$ là $A(y) y^{-s} + s \int_x^y A(t) t^{-s - 1} \, dt$. Khi $y \to \infty$, số hạng thứ nhất tiến tới $0$, và tích phân của các giá trị tuyệt đối không vượt quá $q \frac{x^{-\sigma}}{\sigma}$. Từ đó ta được cận thứ nhất, và $A(t) = \sum_{n \le t} \chi(n)$ với $x = 1$ cho cận thứ hai. Theo @thm:ands-convergence, tổng của chuỗi chỉnh hình với $\sigma > 0$.

Với phần 3, so sánh các tích Euler. Nếu $p \nmid q$, thì $\chi(p) = \chi^*(p)$. Nếu $p \mid q$, tích hữu hạn khử thừa số ứng với $p$ của $L(s, \chi^*)$.
:::

::: example ex:anch-l-one (Hai giá trị tại 1)
Theo @thm:ands-convergence, $L(1, \chi)$ là giới hạn của $L(s, \chi)$ khi $s$ giảm về $1$. Với $\chi_{-4}$, đây là chuỗi Leibniz $1 - \frac13 + \frac15 - \frac17 + \cdots = \frac\pi4 = 0.785398\ldots$ Với $\chi_5$, dùng @eq:anch-chi-expansion với $g(\chi_5) = \sqrt5$. Với $0 < \theta < 1$, chuỗi $\sum_{n \ge 1} \frac{e(n\theta)}{n}$ bằng $-\log(1 - e(\theta))$, với phần thực $-\log(2 \sin \pi\theta)$. Vậy
$$ L(1, \chi_5) = - \frac{1}{\sqrt5} \sum_{a = 1}^4 \chi_5(a) \log\Big( 2 \sin \frac{\pi a}{5} \Big) = \frac{2}{\sqrt5} \log \frac{\sin(2\pi/5)}{\sin(\pi/5)} = \frac{2}{\sqrt5} \log \frac{1 + \sqrt5}{2} = 0.430409\ldots $$
Bước cuối dùng $\frac{\sin 2x}{\sin x} = 2 \cos x$ và $2 \cos \frac\pi5 = \frac{1 + \sqrt5}{2}$.
:::

## Thác triển bằng hàm zeta Hurwitz

Một đặc trưng không đổi trên mỗi lớp $a$ modulo $q$. Vậy $L(s, \chi)$ là một tổ hợp hữu hạn của các tổng $\sum (a + nq)^{-s} = q^{-s} \sum (\frac aq + n)^{-s}$.

::: definition def:anch-hurwitz (Hàm zeta Hurwitz)
Với $0 < a \le 1$ và $\sigma > 1$, **hàm zeta Hurwitz** là $\zeta(s, a) = \sum_{n = 0}^\infty \frac{1}{(n + a)^s}$.
:::

Vậy $\zeta(s, 1) = \zeta(s)$ và $\zeta(s, \frac12) = \sum_{n \ge 0} \frac{2^s}{(2n + 1)^s} = (2^s - 1) \zeta(s)$ (@fig:anch-hurwitz). Với mỗi đặc trưng $\chi$ modulo $q$ và $\sigma > 1$
$$ L(s, \chi) = q^{-s} \sum_{a = 1}^q \chi(a) \, \zeta\Big( s, \frac aq \Big) . $$ {#eq:anch-l-hurwitz}

Công thức Euler-Maclaurin của Mục 2.3 cũng dùng được cho $\zeta(s, a)$. Đặt $T_k(s, x) = \frac{B_{2k}}{(2k)!} \, s (s + 1) \cdots (s + 2k - 2) \, x^{1 - s - 2k}$, là số hạng @eq:anzf-em-term với số thực $x > 0$ thay cho $N$.

::: proposition prop:anch-continuation (Thác triển)
Cho $K \ge 0$ và $N \ge 0$ là các số nguyên, và cho $0 < a \le 1$. Đặt $x = N + a$.

1. Hàm $\zeta(s, a)$ có một thác triển chỉnh hình lên $\mathbb{C} \setminus \{1\}$, với một cực điểm đơn tại $1$ có thặng dư $1$. Với $\sigma > -2K - 1$ và $s \neq 1$
$$ \zeta(s, a) = \sum_{n = 0}^{N - 1} \frac{1}{(n + a)^s} + \frac{x^{1 - s}}{s - 1} + \frac{x^{-s}}{2} + \sum_{k = 1}^K T_k(s, x) + R , \qquad |R| \le \frac{|s + 2K + 1|}{\sigma + 2K + 1} \, |T_{K + 1}(s, x)| . $$ {#eq:anch-hurwitz-em}
2. Nếu $\chi \neq \chi_0$, thì $L(s, \chi)$ thác triển thành một hàm nguyên. Nếu $\chi = \chi_0$, nó thác triển lên $\mathbb{C} \setminus \{1\}$, với một cực điểm đơn tại $1$ có thặng dư $\frac{\varphi(q)}{q}$. Các công thức @eq:anch-l-hurwitz và @eq:anch-l-induced đúng với mọi $s \neq 1$.
3. $\zeta(0, a) = \frac12 - a$, và $L(0, \chi) = - \frac1q \sum_{a = 1}^q a \chi(a)$ với $\chi \neq \chi_0$.
:::

::: proof
Dùng chứng minh của @thm:anzf-zeta-em cho $f(u) = (u + a)^{-s}$ trên $[N, \infty)$ thay cho $u^{-s}$. Bước 1 và Bước 2 cho @eq:anch-hurwitz-em với
$$ R = \frac{s (s + 1) \cdots (s + 2K + 1)}{(2K + 2)!} \int_N^\infty \frac{B_{2K + 2} - \tilde B_{2K + 2}(u)}{(u + a)^{s + 2K + 2}} \, du , $$
là một hàm chỉnh hình với $\sigma > -2K - 1$. Bước 3 và Bước 4 cho cận, vì $(u + a)^{-\sigma - 2K - 2}$ dương, giảm và lồi theo $u$. Cực điểm duy nhất là cực điểm của $\frac{x^{1 - s}}{s - 1}$, với thặng dư $1$.

Phần 2 suy ra từ @eq:anch-l-hurwitz. Tại $s = 1$, thặng dư của vế phải là $\frac1q \sum_a \chi(a)$, bằng $0$ với $\chi \neq \chi_0$ và bằng $\frac{\varphi(q)}{q}$ với $\chi_0$. Theo @thm:cif-identity, các công thức đúng ở mọi nơi.

Với phần 3, đặt $s = 0$, $K = 0$ và $N = 0$ trong @eq:anch-hurwitz-em. Khi đó $R = 0$, vì $T_1(0, x) = 0$. Vậy $\zeta(0, a) = -a + \frac12$. Thay giá trị này vào @eq:anch-l-hurwitz và dùng $\sum_a \chi(a) = 0$.
:::

::: figure fig:anch-hurwitz {fig=t3-anch-hurwitz width=0.85}
$\zeta(\sigma, a)$ với $\sigma$ thực từ $-3$ tới $4$ và $a = 1$ (nét liền), $\frac34$ (gạch chấm), $\frac12$ (nét đứt) và $\frac14$ (chấm chấm). Mọi đường cong đều có cực điểm tại $1$. Tại $\sigma = 0$, chúng đi qua $\frac12 - a$ (các chấm).
:::

::: example ex:anch-l-zero (Các giá trị tại 0)
$L(0, \chi_{-4}) = -\frac14(1 - 3) = \frac12$ và $L(0, \chi_{-3}) = -\frac13(1 - 2) = \frac13$. Với một đặc trưng chẵn $\chi \neq \chi_0$, tổng của hai số hạng ứng với các lớp $a$ và $q - a$ là $\chi(a)(a + q - a) = q \chi(a)$. Vậy tổng là $\frac q2 \sum_a \chi(a) = 0$, và $L(0, \chi) = 0$.
:::

Trong @eq:anch-hurwitz-em với $N = 0$, khi $\sigma$ bị chặn và $|t| \ge 1$, mỗi số hạng bị chặn bởi một lũy thừa của $|t|$. Với $|t| \le 1$, ta dùng tính liên tục của $L$. Vậy với $\chi \neq \chi_0$ và $a < b$ cố định, có các hằng số $C$ và $A$ phụ thuộc vào $\chi$, $a$ và $b$ với
$$ |L(\sigma + it, \chi)| \le C (|t| + 2)^A \qquad (a \le \sigma \le b) . $$ {#eq:anch-l-polynomial}

## Ở gần đường thẳng 1

Trong Chương 6 và Chương 8, môđun thay đổi, nên ta cần một cận cho thấy nó phụ thuộc vào $q$ như thế nào. Đặt
$$ \mathcal{L} = \log\big( q (|t| + 2) \big) . $$ {#eq:anch-script-l}

::: proposition prop:anch-near-one (Các cận ở gần đường thẳng 1)
Cho $c > 0$. Với mọi $q$, mọi đặc trưng $\chi \neq \chi_0$ modulo $q$ và mọi $s = \sigma + it$ với $\sigma \ge 1 - \frac{c}{\mathcal{L}}$,
$$ L(s, \chi) = O_c(\mathcal{L}) , \qquad L'(s, \chi) = O_c(\mathcal{L}^2) . $$ {#eq:anch-near-one}
Các hằng số chỉ phụ thuộc vào $c$.
:::

::: proof
Trước hết giả sử $\sigma \ge \frac12$. Cắt chuỗi tại $x = q(|t| + 2) = e^{\mathcal{L}}$. Với $n \le x$ ta có $n^{-\sigma} \le \frac1n n^{c/\mathcal{L}} \le \frac{e^c}{n}$. Vậy tổng của các số hạng với $n \le x$ không vượt quá $e^c (1 + \mathcal{L})$. Với phần còn lại, dùng @eq:anch-l-tail. Vì $\frac{|s|}{\sigma} \le 1 + 2|t| \le 2(|t| + 2)$, phần còn lại không vượt quá $2 q (|t| + 2) x^{-\sigma} = 2 x^{1 - \sigma} \le 2e^c$. Do đó $|L(s, \chi)| \le e^c (\mathcal{L} + 3)$.

Bây giờ giả sử $\sigma < \frac12$. Khi đó $\mathcal{L} < 2c$, nên $q$ và $|t|$ bị chặn theo $c$. Ngoài ra $\sigma \ge 1 - c$, vì $q \ge 3$ và $\mathcal{L} > 1$. Vậy $s$ nằm trong một tập compact, và chỉ có hữu hạn đặc trưng $\chi$. Do đó $|L(s, \chi)|$ bị chặn theo $c$.

Với đạo hàm, dùng ước lượng Cauchy @eq:cif-estimates trên đường tròn tâm $s$, bán kính $\frac{1}{\mathcal{L}} < 1$. Với một điểm $s'$ trên đường tròn này, gọi $\mathcal{L}'$ là số @eq:anch-script-l. Khi đó $|t'| \le |t| + 1$ và $\mathcal{L}' \le \mathcal{L} + \log\frac32 \le 2\mathcal{L}$. Vậy $\sigma' \ge 1 - \frac{c + 1}{\mathcal{L}} \ge 1 - \frac{2c + 2}{\mathcal{L}'}$. Theo phần đầu với $2c + 2$ thay cho $c$, $L(s', \chi) = O_c(\mathcal{L})$.
:::

::: check chk:anch-l-functions
1. Gọi $\chi$ là đặc trưng modulo $6$ được cảm sinh từ $\chi_{-3}$. Tìm $L(0, \chi)$ bằng hai cách.
2. Vì sao $L(s, \chi)$ là hàm nguyên với $\chi \neq \chi_0$, mặc dù mỗi $\zeta(s, \frac aq)$ đều có một cực điểm?
:::
