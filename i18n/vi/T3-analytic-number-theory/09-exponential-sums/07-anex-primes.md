---
title: "Tổng mũ theo các số nguyên tố"
source: content/T3-analytic-number-theory/09-exponential-sums/07-anex-primes.md
source_hash: "56c33e0e"
translator: agent
reviewed_by: ""
---

Vinogradov chứng minh cận đầu tiên thuộc loại này vào năm 1937, bằng một sàng phức tạp. Với đồng nhất thức Vaughan, chứng minh trở nên ngắn.

## Cận

::: theorem thm:anex-vinogradov (Cận của Vinogradov, theo dạng của Vaughan)
Cho $N \ge 2$ là một số nguyên, và cho $|\alpha - \frac aq| \le \frac{1}{q^2}$ với các số nguyên $a$ và $q \ge 1$ sao cho $\gcd(a, q) = 1$. Khi đó
$$ \sum_{n \le N} \Lambda(n) \, e(n\alpha) = O\Big( \Big( \frac{N}{\sqrt q} + N^{4/5} + \sqrt{Nq} \Big) \log^4 N \Big) . $$ {#eq:anex-vinogradov}
Cận này cũng đúng với $\sum_{p \le N} \log p \; e(p\alpha)$. Hằng số là tuyệt đối.
:::

::: proof
Hai tổng này khác nhau nhiều nhất $\sum_{p^j \le N, \, j \ge 2} \log p \le \pi(\sqrt N) \log N = O(\sqrt N)$, theo @thm:cheb-bounds. Cũng từ đó, ta dùng $\sum_{n \le x} \Lambda(n) \le \pi(x) \log x \le 4x$ với $x \ge 2$. Nếu $q > N$, thì $\sqrt{Nq} > N$, và cận tầm thường này là đủ. Cho $q \le N$. Viết $\ell = \log 8N$, nên $\ell = O(\log N)$.

Lấy $U = V = \lfloor N^{2/5} \rfloor$ trong @thm:anex-vaughan và gọi bốn tổng là $S_1, S_2, S_3, S_4$.

*Bước 1: tổng ngắn.* Ta có $|S_1| \le \sum_{n \le U} \Lambda(n) = O(N^{2/5})$.

*Bước 2: loại I.* Trong $S_2$, ta có $a_d = \mu(d)$, $D = V$ và trọng số $\log m$. Trong $S_3$, viết $r = md$. Khi đó $a_r = - \sum \Lambda(m) \mu(d)$, tổng lấy theo các cặp với $md = r$, $m \le U$ và $d \le V$. Vậy $|a_r| \le \sum_{m \mid r} \Lambda(m) = \log r$, và $D = UV \le N^{4/5}$. Theo @lem:anex-type-one, $S_2$ và $S_3$ là $O((\frac Nq + N^{4/5} + q) \ell^2)$. Vì $1 \le q \le N$, ta có $\frac Nq \le \frac{N}{\sqrt q}$ và $q \le \sqrt{Nq}$.

*Bước 3: các hệ số của loại II.* Trong $S_4$, ta có $a_m = \Lambda(m)$ với $m > U$ và $b_k = \sum_{d \mid k, \, d > V} \mu(d)$, và số này bằng 0 khi $k \le V$. Khi đó $\sum_{M < m \le 2M} \Lambda(m)^2 \le \log(2M) \sum_{m \le 2M} \Lambda(m) = O(M \log 2M)$. Hơn nữa $|b_k| \le \tau(k)$. Cho $\tau_4(k)$ là số cách viết $k$ thành tích của bốn thừa số có thứ tự. Với $k = p^j$, số này là $\frac{(j + 1)(j + 2)(j + 3)}{6} \ge (j + 1)^2$ khi $j \ge 1$, vì $(j + 2)(j + 3) - 6(j + 1) = j(j - 1)$. Cả hai hàm đều nhân tính, nên $\tau(k)^2 \le \tau_4(k)$. Vậy $\sum_{k \le x} \tau(k)^2 \le \sum_{k_1, k_2, k_3 \le x} \frac{x}{k_1 k_2 k_3} \le x (1 + \log x)^3$ với $x \ge 1$.

*Bước 4: loại II.* Trong $S_4$, ta có $U < m \le \frac NV$. Cắt khoảng này thành $O(\log N)$ khối $M < m \le 2M$ với $M = 2^i U$ và $M < \frac NV$. Trong khối cuối, đặt $a_m = 0$ với $m > \frac NV$. Theo @lem:anex-type-two và Bước 3, bình phương của một khối là $O( M \ell \cdot \frac NM \, \ell^3 \cdot (\frac Nq + M + \frac NM + q) \ell)$. Ở đây $M$ và $\frac NM$ là $O(N^{3/5})$, vì $M \ge U$ và $M < \frac NV$. Vậy khối này là $O((\frac{N}{\sqrt q} + N^{4/5} + \sqrt{Nq}) \ell^{5/2})$. Tổng của các khối lớn gấp $O(\log N)$ lần. Vậy $S_4$ có thừa số $\ell^{7/2}$, và số này không vượt quá $\ell^4$.
:::

Số mũ $\frac45$ đến từ sự cân bằng giữa hai số hạng. Với $U = V = N^c$, loại I tốn $N^{2c}$ và loại II tốn $N^{1 - c/2}$. Hai số này bằng nhau khi $c = \frac25$.

::: pitfall pit:anex-log-powers
Với $N = 10^6$, ta có $\log^4 N = 36431$ và $N^{1/5} = 15.8$. Vậy cận này kém hơn cận tầm thường, và chỉ tốt hơn với $N$ lớn hơn nhiều.
:::

## Các mẫu số nhỏ

Nếu $q$ nhỏ, tổng có thể lớn. Với $\alpha = \frac13$, mọi số nguyên tố $p \neq 3$ có $e(\frac p3) = e(\pm\frac13)$. Hai lớp này có số các số nguyên tố xấp xỉ nhau, nên tổng với các trọng số $\log p$ gần bằng $N \cos \frac{2\pi}{3} = - \frac N2$.

| $\alpha$ | $\frac{1}{N} \lvert \sum_{p \le N} \log p \; e(p\alpha) \rvert$ với $N = 10^6$ | $\frac{\lvert \mu(q) \rvert}{\varphi(q)}$ |
| --- | --- | --- |
| $\frac13$ | 0.4992 | 0.5000 |
| $\frac14$ | 0.0018 | 0 |
| $\frac15$ | 0.2501 | 0.2500 |
| $\sqrt2$ | 0.0008 | |
| $\frac{\sqrt5 - 1}{2}$ | 0.0028 | |

Với một số hữu tỉ $\alpha$, tổng phụ thuộc vào các số nguyên tố trong các lớp modulo $q$, và với $q$ nhỏ ta biết chúng nhờ @thm:ansg-siegel-walfisz.

::: lemma lem:anex-small-q (Các mẫu số nhỏ)
Cho $B \ge 1$. Có các hằng số $c > 0$ và $C$ chỉ phụ thuộc vào $B$ với tính chất sau. Cho $N \ge 3$, $1 \le q \le \log^B N$, $\gcd(a, q) = 1$ và $\delta = \beta - \frac aq$. Khi đó
$$ \Big|\sum_{n \le N} \Lambda(n) \, e(n\beta) \Big| \le \frac{N}{\varphi(q)} + C (1 + |\delta| N) N \exp({-c \sqrt{\log N}}) . $$ {#eq:anex-small-q}
:::

::: proof
*Bước 1: phân số.* Với $2 \le u \le N$, đặt $W(u) = \sum_{n \le u} \Lambda(n) e(\frac{an}{q})$. Các $n$ có $\gcd(n, q) > 1$ và $\Lambda(n) \neq 0$ là các lũy thừa của những ước nguyên tố của $q$. Chúng cho nhiều nhất $\sum_{p \mid q} \log u \le q \log N$. Các $n$ khác nằm trong các lớp khả nghịch $r$ modulo $q$, nên
$$ W(u) = \sum_{\substack{r \bmod q \\ \gcd(r, q) = 1}} e\Big( \frac{ar}{q} \Big) \psi(u; q, r) + O(q \log N) . $$
Gọi $\rho$ là tổng của các số $e(\frac{ar}{q})$ theo các lớp này. Đó là tổng của mọi căn nguyên thủy bậc $q$ của đơn vị. Tổng của tất cả các căn bậc $q$ của đơn vị bằng 0 khi $q > 1$, nên $\rho = \mu(q)$ theo phép nghịch đảo Möbius (@prop:arf-mobius-sum). Với $\sqrt N \le u \le N$ và $N$ lớn, ta có $q \le \log^{B + 1} u$. Khi đó @thm:ansg-siegel-walfisz với $A = B + 1$ cho
$$ W(u) = \frac{\mu(q)}{\varphi(q)} u + E(u) , \qquad E(u) = O_B(N \exp( -c \sqrt{\log N})) , $$
trong đó một $c$ nhỏ hơn đã bù cho thừa số $q$ đến từ tổng theo $r$. Với $u < \sqrt N$, điều này là tầm thường.

*Bước 2: từ $\frac aq$ tới $\beta$.* Phép lấy tổng từng phần với thừa số $e(n\delta)$ cho
$$ \sum_{n \le N} \Lambda(n) e(n\beta) = W(N) e(N\delta) - 2\pi i \delta \int_0^N W(u) e(u\delta) \, du . $$
Thay $W(u) = \frac{\mu(q)}{\varphi(q)} u + E(u)$. Theo tích phân từng phần, phần thứ nhất cho $\frac{\mu(q)}{\varphi(q)} \int_0^N e(u\delta) \, du$. Số này không vượt quá $\frac{N}{\varphi(q)}$. Phần chứa $E$ không vượt quá $(1 + 2\pi |\delta| N) \max |E(u)|$.
:::

Các hằng số của @thm:ansg-siegel-walfisz không hữu hiệu, nên ta không thể tính $C$ từ chứng minh. Vì vậy chứng minh của định lý tiếp theo không cho tốc độ nào.

## Các bội của số nguyên tố modulo 1

Cho $x_1, x_2, \dots$ là các số thực. Chúng *phân bố đều modulo 1* nếu với mọi $0 \le c < d \le 1$, tỉ lệ các $n \le N$ thỏa mãn $c \le \{x_n\} < d$ dần tới $d - c$ khi $N \to \infty$.

::: lemma lem:anex-weyl-criterion (Tiêu chuẩn Weyl)
Dãy $x_1, x_2, \dots$ phân bố đều modulo 1 khi và chỉ khi với mọi số nguyên $h \neq 0$
$$ \lim_{N \to \infty} \frac1N \sum_{n = 1}^N e(h x_n) = 0 . $$ {#eq:anex-weyl-criterion}
:::

::: proof
Với một hàm $g$ có chu kỳ 1, viết $m_N(g) = \frac1N \sum_{n \le N} g(x_n)$. Phân bố đều có nghĩa là $m_N(g) \to \int_0^1 g$ với hàm chỉ thị tuần hoàn $g$ của mỗi khoảng $[c, d)$. Khi đó điều này cũng đúng với các hàm bậc thang. Hàm $e(hx)$ là giới hạn đều của các hàm bậc thang, và $\int_0^1 e(hx) \, dx = 0$. Điều này chứng minh một chiều.

Bây giờ giả sử @eq:anex-weyl-criterion đúng. Khi đó $m_N(g) \to \int_0^1 g$ với mọi đa thức lượng giác $g$. Cho $g$ liên tục với chu kỳ 1 và $\varepsilon > 0$. Theo @cor:sw-trigonometric, có một đa thức lượng giác $P$ với $|g - P| \le \varepsilon$. Vậy $|m_N(g) - \int_0^1 g| \le 2\varepsilon + |m_N(P) - \int_0^1 P|$, và số này không vượt quá $3\varepsilon$ khi $N$ lớn. Với hàm chỉ thị $g$ của $[c, d)$, có các hàm liên tục tuần hoàn $g^- \le g \le g^+$ với $\int_0^1 (g^+ - g^-) \le \varepsilon$. Khi đó $m_N(g^-) \le m_N(g) \le m_N(g^+)$, và $m_N(g)$ cách $\int_0^1 g$ không quá $2\varepsilon$ khi $N$ lớn.
:::

::: theorem thm:anex-alpha-p (Vinogradov)
Cho $\alpha$ là số vô tỉ, và cho $p_1 < p_2 < \dots$ là các số nguyên tố. Khi đó các số $p_1 \alpha, p_2 \alpha, \dots$ phân bố đều modulo 1.
:::

::: proof
Cho $h \neq 0$ là một số nguyên và $\beta = h\alpha$. Số này là vô tỉ. Ta chứng tỏ rằng $S(N) = \sum_{n \le N} \Lambda(n) e(n\beta)$ là $o(N)$.

*Bước 1: một phân số.* Đặt $L = \log N$ và $Q = \lfloor N L^{-10} \rfloor$, với $N$ lớn. Theo @prop:cfr-dirichlet, có các số nguyên $a$ và $q$ với $1 \le q \le Q$ và $|\beta - \frac aq| < \frac{1}{qQ} \le \frac{1}{q^2}$. Ta có thể giản ước các thừa số chung, vì điều đó chỉ làm $q$ nhỏ đi. Đặt $\delta = \beta - \frac aq$.

*Bước 2: $q$ lớn.* Nếu $q > L^{10}$, thì @thm:anex-vinogradov cho $S(N) = O(N L^{-5} L^4 + N^{4/5} L^4) = O(\frac NL)$.

*Bước 3: $q$ nhỏ.* Nếu $q \le L^{10}$, thì $|\delta| N \le \frac NQ \le 2 L^{10}$. Khi đó @lem:anex-small-q với $B = 10$ cho $|S(N)| \le \frac{N}{\varphi(q)} + o(N)$. Ở đây $q = q(N)$ phụ thuộc vào $N$. Khi $N \to \infty$, ta có $|\beta - \frac aq| \to 0$. Vì $\beta$ là số vô tỉ, nó có khoảng cách dương tới các phân số có mẫu số không vượt quá một cận cho trước bất kỳ. Vậy $q(N) \to \infty$ trong trường hợp này. Ta cũng có $\varphi(q) \to \infty$ khi $q \to \infty$: nếu $\varphi(q) \le T$, thì các số nguyên tố trong $q$ không vượt quá $T + 1$, và số mũ của chúng bị chặn. Vậy $\frac{N}{\varphi(q)} = o(N)$.

*Bước 4: từ các trọng số tới các số nguyên tố.* Đặt $\vartheta(u) = \sum_{p \le u} \log p \; e(p\beta)$. Tổng này là $S(u) + O(\sqrt u)$, nên nó là $o(u)$. Theo phép lấy tổng từng phần
$$ \sum_{p \le N} e(p\beta) = \frac{\vartheta(N)}{\log N} + \int_2^N \frac{\vartheta(u)}{u \log^2 u} \, du = o\Big( \frac{N}{\log N} \Big) . $$
Có khoảng $\frac{N}{\log N}$ số nguyên tố không vượt quá $N$. Vậy các trung bình của $e(h p_n \alpha)$ dần tới 0, và @lem:anex-weyl-criterion kết thúc chứng minh.
:::

::: example ex:anex-prime-points (Các số nguyên tố tới một triệu)
Có 78498 số nguyên tố $p \le 10^6$. Với $\alpha = \sqrt 2$, tỉ lệ các số thỏa mãn $c \le \{p\alpha\} < d$ khác $d - c$ nhiều nhất 0.0025, với mọi $c$ và $d$.
:::

Định lý Vinogradov về tổng của ba số nguyên tố cũng xuất phát từ @thm:anex-vinogradov. Cuốn về phương pháp đường tròn (T19) chứng minh định lý đó.

::: check chk:anex-primes
1. @thm:anex-vinogradov nói gì với $q = 1$?
2. Bước nào trong chứng minh của @thm:anex-alpha-p không hữu hiệu?
:::
