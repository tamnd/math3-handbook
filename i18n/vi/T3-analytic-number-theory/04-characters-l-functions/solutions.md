---
title: "Lời giải"
source: content/T3-analytic-number-theory/04-characters-l-functions/solutions.md
source_hash: "5c1927e3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anch-opening
1. Chọn $\chi(2) = z$. Khi đó $\chi(1) = \chi(4) = z^2$ phải bằng $1$. Vậy $z = 1$ hoặc $z = -1$: có hai hàm, với các giá trị $1, 1, 0$ và $1, -1, 0$ tại $n = 1, 2, 3$.
2. Các liên hợp của các giá trị $z^2$ tại $4$ ứng với bốn hàng: $1, -1, 1, -1$.
:::

::: answer chk:anch-characters
1. Có $\varphi(24) = 8$ đặc trưng. Mỗi phần tử khả nghịch $n$ modulo $24$ có $n^2 \equiv 1$, nên các giá trị là $0$, $1$ và $-1$.
2. Ta có $\chi(n)^2 = \chi(n^2)$. Với $n = 2$, lớp của $4$ khác $1$, nên tổng bằng $0$. Với $n = 4$ ta có $16 \equiv 1$, nên tổng bằng $4$.
:::

::: answer chk:anch-primitive-characters
1. Không thể là $3$: $7 \equiv 1$ modulo $3$, nhưng $\chi(7) \neq 1$. Dẫn tử là $5$. Các số $n$ nguyên tố cùng nhau với $15$ có $n \equiv 1$ modulo $5$ là $1$ và $11$, và $\chi$ bằng $1$ tại cả hai. Dẫn tử không phải là $1$, vì $\chi \neq \chi_0$.
2. Đặc trưng $\bar\chi$ luôn nguyên thủy, vì phép thử @eq:anch-induced-test giống nhau với $\chi$ và $\bar\chi$. Nhưng $\chi^2$ thì không, chẳng hạn khi thừa số modulo $5$ là ký hiệu Legendre. Bình phương của thừa số đó là đặc trưng chính.
:::

::: answer chk:anch-real
1. Số $-20 = (-4) \cdot 5$ là một biệt thức cơ bản. Số $20 = 4 \cdot 5$ với $5 \equiv 1 \pmod 4$ không phải, và $-12 = 4 \cdot (-3)$ với $-3 \equiv 1 \pmod 4$ cũng không phải.
2. Ta có $21 \equiv 5 \pmod 8$, nên $\chi_{21}(2) = -1$. Tiếp theo, $\chi_{21}(5) = \big( \frac{21}{5} \big) = \big( \frac15 \big) = 1$. Vì $21 > 0$, $\chi_{21}(-1) = 1$.
3. Cả $8$ đặc trưng đều thực. Đó là $\chi_0$ và các đặc trưng được cảm sinh từ $\chi_D$ với $D = -3, -4, 8, -8, 12, 24, -24$.
:::

::: answer chk:anch-gauss-sums
1. Đó là $\chi_{12}$, và $12 > 0$. Vậy $g(\chi) = \sqrt{12} = 2 \sqrt3$.
2. Các số hạng ứng với $a$ và $-a$ triệt tiêu, vì $\chi(-a) = -\chi(a)$ và cosin là hàm chẵn.
:::

::: answer chk:anch-l-functions
1. Từ tổng: $L(0, \chi) = -\frac16 (1 - 5) = \frac23$. Từ @eq:anch-l-induced: $L(0, \chi_{-3}) (1 - \chi_{-3}(2)) = \frac13 \cdot 2 = \frac23$.
2. Các thặng dư bằng $1$ với mọi $a$, nên trong tổng với các trọng số $\chi(a)$, chúng cho $\sum_a \chi(a) = 0$.
:::

::: answer chk:anch-functional
1. Tại $t = 1$ ta được $\theta(1, \chi) = -\theta(1, \chi)$, nên $\theta(1, \chi) = 0$. Tại $s = \frac12$ ta được $\xi(\frac12, \chi) = 0$, nên $L(\frac12, \chi) = 0$. Theo @cor:anch-real-root-number, trường hợp này không xảy ra.
2. Ta có $\xi(1, \chi) = \frac3\pi \Gamma(1) L(1, \chi) = \frac{1}{\sqrt3}$ và $\xi(0, \chi) = \big( \frac3\pi \big)^{1/2} \sqrt\pi \, L(0, \chi) = \sqrt3 \, L(0, \chi)$. Hai số này bằng nhau, nên $L(0, \chi) = \frac13$.
:::

::: answer chk:anch-zeros
1. Đặc trưng $\bar\chi$ cũng chẵn và nguyên thủy. Vậy các không điểm tầm thường là $0, -2, -4, \dots$
2. Đó là $1 - \bar\rho = 0.4 + 7i$ với $L(s, \chi)$, và $\bar\rho = 0.6 - 7i$ cùng $1 - \rho = 0.4 - 7i$ với $L(s, \bar\chi)$.
:::

::: answer chk:anch-computing
1. Chẳng hạn, lấy $N = 60$ và $K = 20$. Có $\varphi(100) = 40$ lớp, nên cần khoảng $40 \cdot 80 = 3200$ bước.
2. Các không điểm của $L(s, \chi)$ không đối xứng qua trục thực. Các không điểm ở dưới trục này là liên hợp của các không điểm của $L(s, \bar\chi)$ ở trên nó.
:::

## Bài tập

::: solution exr:anch-mod-eight
1. Mọi phần tử khả nghịch có $n^2 \equiv 1$, nên $\chi(3), \chi(5) = \pm 1$, và $\chi(7) = \chi(3) \chi(5)$. Từ đó ta được bốn hàm, và theo @thm:anch-count có bốn đặc trưng. Các phần tử khả nghịch $n \equiv 1$ modulo $4$ là $1$ và $5$. Vậy $\chi$ được cảm sinh từ $4$ khi và chỉ khi $\chi(5) = 1$. Hai đặc trưng với $\chi(5) = -1$ là nguyên thủy: một môđun nhỏ hơn sẽ là ước của $4$. Đó là $\chi_8$ với $\chi(3) = -1$ và $\chi_{-8}$ với $\chi(3) = 1$.
2. Đặc trưng $\chi$ được cảm sinh từ $8$ khi và chỉ khi $\chi(9) = 1$, và $9 \equiv 5^2$. Vậy $\chi$ nguyên thủy khi và chỉ khi $\chi(5)^2 \neq 1$, tức là $\chi(5) = \pm i$. Cùng với $\chi(-1) = \pm 1$, có bốn đặc trưng nguyên thủy.
:::

::: solution exr:anch-values
Nếu $\gcd(n, q) = 1$, thì $n^{\varphi(q)} \equiv 1$, nên $\chi(n)^{\varphi(q)} = \chi(1) = 1$, và cấp của $\chi(n)$ là ước của $\varphi(q)$. Các giá trị khác bằng $0$. Với $q = 63 = 9 \cdot 7$, cả $\varphi(9)$ và $\varphi(7)$ đều là $6$. Vậy $n^6 \equiv 1$ modulo $9$ và modulo $7$, do đó cả modulo $63$. Từ đó ta được $\chi(n)^6 = 1$. Không có số $m$ nhỏ hơn nào dùng được, vì có một đặc trưng modulo $7$ nhận giá trị $e(\frac16)$ tại $3$. Vậy $m = 6$, còn $\varphi(63) = 36$.
:::

::: solution exr:anch-two-m
Giả sử $\gcd(n, 2m) = 1$ và $n \equiv 1 \pmod m$. Khi đó $n$ lẻ, nên $n \equiv 1$ modulo $2$ và modulo $m$, do đó cả modulo $2m$. Vậy $\chi(n) = 1$. Theo @lem:anch-induced, $\chi$ được cảm sinh từ môđun $m$.
:::

::: solution exr:anch-mean-square
Khai triển bình phương: $\sum_\chi \sum_{a, b} c_a \bar c_b \, \chi(a) \overline{\chi(b)}$. Các số hạng với $\gcd(b, q) > 1$ bằng $0$. Với các $b$ khác, theo @eq:anch-orthogonality-chi, tổng theo $\chi$ bằng $\varphi(q)$ nếu $a = b$ và bằng $0$ trong các trường hợp khác. Từ đó ta được công thức. Với $c_a = 1$ khi $1 \le a \le N$ và $c_a = 0$ trong các trường hợp khác, vế phải là số các $a \le N$ nguyên tố cùng nhau với $q$, và số này không vượt quá $N$. Vậy tính trung bình, một tổng có độ dài $N$ có độ lớn cỡ $\sqrt N$.
:::

::: solution exr:anch-primitive-count
1. Phép nghịch đảo Möbius cho $\varphi^*(q) = \sum_{d \mid q} \mu(d) \varphi(\frac qd)$. Với $q = q_1 q_2$ có hai thừa số nguyên tố cùng nhau, mỗi $d \mid q$ viết được dưới dạng $d_1 d_2$ theo đúng một cách, và $\mu$ và $\varphi$ có tính nhân. Vậy tổng này là tích của các tổng ứng với $q_1$ và $q_2$.
2. Với $q = p^k$, chỉ có $d = 1$ và $d = p$ đóng góp. Vậy $\varphi^*(p) = (p - 1) - 1 = p (1 - \frac2p)$, và với $k \ge 2$
$$ \varphi^*(p^k) = p^{k - 1}(p - 1) - p^{k - 2}(p - 1) = p^{k - 2} (p - 1)^2 = p^k \Big( 1 - \frac1p \Big)^2 . $$
Tích theo các lũy thừa nguyên tố trong $q$ là @eq:anch-primitive-count.
:::

::: solution exr:anch-gauss-induced
Bỏ điều kiện $\gcd(n, q) = 1$ bằng @prop:arf-mobius-sum:
$$ g(\chi) = \sum_{e \mid q} \mu(e) \chi^*(e) \sum_{m \bmod q/e} \chi^*(m) \, e\Big( \frac{m}{q/e} \Big) . $$
Một số hạng với $\gcd(e, f) > 1$ bằng $0$. Nếu $\gcd(e, f) = 1$, thì $e \mid r$, và $\frac qe = f \cdot \frac re$. Viết $m = m_0 + f j$ với $j$ modulo $\frac re$. Tổng của $e(\frac{j}{r/e})$ theo $j$ bằng $0$, trừ khi $e = r$. Với $e = r$, tổng bên trong là $g(\chi^*)$. Nếu $\gcd(r, f) > 1$, không có số hạng như vậy, và $\chi^*(r)$ cũng bằng $0$.

Vậy $g(\chi) = 0$ khi và chỉ khi $r$ có ước chính phương lớn hơn $1$ hoặc có ước chung lớn hơn $1$ với $f$. Với $\chi_0$ ta có $f = 1$ và $g(\chi^*) = 1$. Vậy $\sum_{\gcd(n, q) = 1} e(\frac nq) = \mu(q)$.
:::

::: solution exr:anch-power-solutions
1. Gọi $g$ là một căn nguyên thủy và đặt $\chi(g) = e(\frac{j}{p - 1})$. Khi đó $\chi^k = \chi_0$ có nghĩa là $(p - 1) \mid kj$, tức là $\frac{p - 1}{d} \mid j$. Có $d$ số $j$ modulo $p - 1$ thỏa mãn điều này.
2. Theo @eq:anch-orthogonality-chi, số nghiệm là
$$ \sum_{x \bmod p} \frac{1}{p - 1} \sum_\chi \chi(x^k) \overline{\chi(a)} = \sum_\chi \overline{\chi(a)} \cdot \frac{1}{p - 1} \sum_x \chi^k(x) = \sum_{\chi^k = \chi_0} \overline{\chi(a)} . $$
Tập các $\chi$ này chứa liên hợp của mỗi phần tử của nó, nên có thể bỏ dấu gạch ngang. Nếu một trong các đặc trưng này, gọi là $\psi$, có $\psi(a) \neq 1$, thì khi thay $\chi$ bằng $\psi\chi$ ta thấy tổng bằng $0$. Nếu không, tổng bằng $d$. Vậy các giá trị là $0$ và $d$.
3. Ở đây $d = 4$, nên có $\frac{12}{4} = 3$ lớp $a \not\equiv 0$: đó là $1$, $2^4 \equiv 3$ và $4^4 \equiv 3^2 = 9$. Ngoài ra, với $a \equiv 0$ có nghiệm $x \equiv 0$.
:::

::: solution exr:anch-jacobi-sum
1. Sắp xếp tổng kép theo $c = a + b$:
$$ g(\chi) g(\psi) = \sum_{a, b} \chi(a) \psi(b) \, e\Big( \frac{a + b}{p} \Big) = \sum_{c \bmod p} e\Big( \frac cp \Big) \sum_{a \bmod p} \chi(a) \psi(c - a) . $$
Với $c \neq 0$, đặt $a = cn$. Tổng bên trong là $\chi(c) \psi(c) J(\chi, \psi)$. Với $c = 0$, nó là $\psi(-1) \sum_a \chi(a) \psi(a) = 0$. Vậy $g(\chi) g(\psi) = g(\chi\psi) J(\chi, \psi)$. Cả ba đặc trưng đều nguyên thủy, nên giá trị tuyệt đối là $\frac{\sqrt p \sqrt p}{\sqrt p}$.
2. Có một đặc trưng $\chi$ cấp $4$, vì $4 \mid p - 1$. Khi đó $\chi^2 \neq \chi_0$. Các giá trị của $\chi$ là $0, \pm 1, \pm i$, nên $J(\chi, \chi) = a + bi$ với các số nguyên $a$ và $b$. Theo phần 1, $a^2 + b^2 = p$.
3. Các lũy thừa của $2$ modulo $13$ là $1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7$. Các số hạng là $\chi(n(1 - n))$, và $n$ với $1 - n$ cho cùng một số hạng.

| $n$ | $2, 12$ | $3, 11$ | $4, 10$ | $5, 9$ | $6, 8$ | $7$ |
|---|---|---|---|---|---|---|
| $n(1 - n)$ modulo $13$ | $11$ | $7$ | $1$ | $6$ | $9$ | $10$ |
| $\chi(n(1 - n))$ | $-i$ | $-i$ | $1$ | $i$ | $1$ | $-1$ |

Tổng là $J(\chi, \chi) = 2(-i - i + 1 + i + 1) - 1 = 3 - 2i$, và $9 + 4 = 13$.
:::

::: solution exr:anch-lower-sum
Phép lấy tổng từng phần với $f(t) = e(\frac tq)$ cho $g(\chi) = S(q) f(q) - \int_0^q S(t) f'(t) \, dt$. Ở đây $S(q) = 0$ và $f'(t) = \frac{2\pi i}{q} e(\frac tq)$. Vậy
$$ \sqrt q = |g(\chi)| \le \frac{2\pi}{q} \int_0^q |S(t)| \, dt \le 2\pi \max_t |S(t)| . $$
:::

::: solution exr:anch-l-one-odd
Ở đây $a = 1$ là tính chẵn lẻ, nên $\xi(1, \chi) = \frac q\pi L(1, \chi)$ và $\xi(0, \bar\chi) = \big( \frac q\pi \big)^{1/2} \sqrt\pi \, L(0, \bar\chi) = \sqrt q \, L(0, \bar\chi)$. Phương trình hàm tại $s = 1$ cho
$$ L(1, \chi) = \frac{\pi}{q} \cdot \frac{g(\chi)}{i \sqrt q} \cdot \sqrt q \, L(0, \bar\chi) = \frac{\pi \, g(\chi)}{iq} \, L(0, \bar\chi) , \qquad L(0, \bar\chi) = - \frac1q \sum_{a = 1}^q a \bar\chi(a) . $$
Vì $-\frac1i = i$, đây là công thức cần chứng minh. Với $D < 0$ ta có $g(\chi_D) = i \sqrt{|D|}$, nên
$$ L(1, \chi_D) = - \frac{\pi}{|D|^{3/2}} \sum_{a = 1}^{|D|} a \, \chi_D(a) . $$
Với $D = -7$, các bình phương modulo $7$ là $1, 2, 4$. Tổng là $(1 + 2 + 4) - (3 + 5 + 6) = -7$. Vậy $L(1, \chi_{-7}) = \frac{\pi}{\sqrt7} = 1.187410\ldots$
:::

::: solution exr:anch-negative-values
Giả sử đặc trưng nguyên thủy $\chi^*$ modulo $f$ cảm sinh $\chi$. Hai đặc trưng này có cùng tính chẵn lẻ. Ta dùng @eq:anch-l-induced.

1. Tích hữu hạn không có cực điểm, nên với $f > 1$, chỉ cần chứng tỏ $L(-n, \chi^*) = 0$. Với $n \ge 1$, đây là phần 2 của @prop:anch-zeros, và với $n = 0$, đây là @ex:anch-l-zero. Với $f = 1$, đặc trưng là $\chi_0$, một đặc trưng chẵn, nên $n$ chẵn. Nếu $n \ge 2$, thì $\zeta(-n) = 0$. Nếu $n = 0$ và $q > 1$, tích có một thừa số $1 - p^{-0} = 0$. Chỉ còn lại $q = 1$, với $\zeta(0) = -\frac12$.
2. Với $n \ge 1$, điểm $-n$ nằm ngoài dải tới hạn, và nó không phải là không điểm tầm thường của $L(s, \chi^*)$, vì $n$ có tính chẵn lẻ khác. Với $f = 1$, dùng @prop:anzf-zeros. Các thừa số $1 - \chi^*(p) p^n$ khác $0$, vì $|\chi^*(p) p^n|$ bằng $0$ hoặc ít nhất là $2$.
3. Với $n = 0$, một thừa số $1 - \chi^*(p)$ bằng $0$ nếu $\chi^*(p) = 1$. Lấy đặc trưng modulo $20$ được cảm sinh từ $\chi_{-4}$, vì $\chi_{-4}(5) = 1$.
:::

::: solution exr:anch-pv-even
1. Đặc trưng $\chi$ chẵn và $\chi(0) = 0$, nên $S = \frac12 \sum_{|n| \le N} \chi(n)$. Thay @eq:anch-chi-expansion vào. Tổng của $e(\frac{an}{q})$ theo $|n| \le N$ là $\frac{\sin(\pi a m/q)}{\sin(\pi a/q)}$. Các số $\sin(\pi a m/q)$ có giá trị tuyệt đối không vượt quá $1$, nên $|S| \le \frac{1}{2\sqrt q} \sum_a \frac{1}{\sin(\pi a/q)}$. Bước 2 trong chứng minh của @thm:anch-polya-vinogradov chặn tổng cuối bởi $\frac{2q}{\pi} \log \frac{4q}{\pi}$.
2. Đặt $x_a = \frac{\pi a}{q}$ và $\Sigma = \sum_{a = 1}^{q - 1} \frac{1}{\sin x_a}$. Chuỗi đã cho dẫn đến
$$ \sum_{a = 1}^{q - 1} \frac{|\sin m x_a|}{\sin x_a} = \frac2\pi \Sigma - \frac4\pi \sum_{k \ge 1} \frac{C_k}{4k^2 - 1} , \qquad C_k = \sum_{a = 1}^{q - 1} \frac{\cos 2km x_a}{\sin x_a} = \Sigma - 2 \sum_{a = 1}^{q - 1} \frac{\sin^2 km x_a}{\sin x_a} . $$
Ta tìm cận trên của $-C_k$. Số $\sin^2 km x_a$ chỉ phụ thuộc vào $\pm km$ modulo $q$, nên ta thay $km$ bằng một số nguyên $l$ với $0 \le l \le \frac q2$. Công thức thứ hai đã cho và $\sum_{a = 1}^{q - 1} \sin \frac{(2j - 1) \pi a}{q} = \cot \frac{(2j - 1)\pi}{2q}$ cho
$$ 2 \sum_{a = 1}^{q - 1} \frac{\sin^2 l x_a}{\sin x_a} = 2 \sum_{j = 1}^l \cot \frac{(2j - 1) \pi}{2q} \le \frac{4q}{\pi} \sum_{j = 1}^l \frac{1}{2j - 1} \le \frac{2q}{\pi} (2 + \log q) . $$
Mặt khác, $\frac{1}{\sin x} \ge \frac1x$. Dùng bất đẳng thức này cho $a$ và $q - a$, ta được $\Sigma \ge \frac{2q}{\pi} \sum_{1 \le a < q/2} \frac1a \ge \frac{2q}{\pi} \log \frac q2$. Vậy $-C_k \le \frac{2q}{\pi}(2 + \log 2) < 2q$. Vì $\sum_{k \ge 1} \frac{1}{4k^2 - 1} = \frac12$,
$$ |S| \le \frac{1}{2\sqrt q} \Big( \frac2\pi \Sigma + \frac{4q}{\pi} \Big) \le \frac{2}{\pi^2} \sqrt q \, \log \frac{4q}{\pi} + \frac2\pi \sqrt q . $$
:::

::: solution exr:anch-gauss-squares
1. Ta có $g(\chi)^2 = \sum_{a, b} \chi(ab) \, e(\frac{a + b}{p})$. Lấy tổng theo $\chi$. Theo @eq:anch-orthogonality-chi, chỉ còn lại các cặp với $ab \equiv 1$, mỗi cặp có thừa số $p - 1$.
2. Các cặp là $(1, 1), (2, 4), (4, 2), (3, 5), (5, 3), (6, 6)$ với các tổng $2, 6, 6, 1, 1, 5$ modulo $7$. Vậy $K(1) = 2 \cos \frac{4\pi}{7} + 4 \cos \frac{2\pi}{7} = -0.4450 + 2.4940 = 2.0489$. Chương trình cho tổng của sáu bình phương $g(\chi)^2$ là $12.2935 = 6 \cdot 2.0489$.
3. Sắp xếp theo $c = ab$, ta được $g(\chi)^2 = \sum_c K(c) \chi(c)$. Theo @exr:anch-mean-square, $\sum_c |K(c)|^2 = \frac{1}{p - 1} \sum_\chi |g(\chi)|^4$. Với $\chi \neq \chi_0$ ta có $|g(\chi)|^4 = p^2$, và $g(\chi_0) = -1$. Vậy tổng là $\frac{(p - 2)p^2 + 1}{p - 1} = p^2 - p - 1$. Do đó $|K(c)|^2 < p^2$, và trung bình của $|K(c)|^2$ theo $p - 1$ lớp nhỏ hơn $p$. Với $p = 7$, tổng là $41$.
:::

::: solution exr:anch-hurwitz-functional
1. Lấy $K = 0$ và $N = 0$ trong @eq:anch-hurwitz-em và dùng $v = u + a$. Với $\sigma > -1$
$$ \zeta(s, a) = \frac{a^{1 - s}}{s - 1} + \frac{a^{-s}}{2} + \frac{s \, a^{-s - 1}}{12} - \frac{s(s + 1)}{2} \int_a^\infty \tilde B_2(v - a) \, v^{-s - 2} \, dv . $$
Vì $\tilde B_2$ có trung bình $0$ trên một chu kỳ, phép lấy tích phân từng phần chứng tỏ rằng tích phân hội tụ với $\sigma > -2$, đều địa phương theo $s$. Vậy công thức đúng với $\sigma > -2$. Với $0 < v < a$ ta có $\tilde B_2(v - a) = (v - a)^2 + (v - a) + \frac16$. Nếu $\sigma < -1$, lấy tích phân từng phần hai lần, ta được
$$ - \frac{s(s + 1)}{2} \int_0^a \Big( (v - a)^2 + (v - a) + \frac16 \Big) v^{-s - 2} \, dv = \frac{s \, a^{-s - 1}}{12} + \frac{a^{-s}}{2} + \frac{a^{1 - s}}{s - 1} . $$
Vậy ba số hạng đầu chính là phần còn thiếu của tích phân.
2. Trên $[0, T]$, chuỗi của $\tilde B_2$ hội tụ đều và $v^{-\sigma - 2}$ khả tích, nên ta có thể lấy tích phân từng số hạng. Tích phân của $\cos(2\pi n(v - a)) v^{-s - 2}$ trên $[T, \infty)$ là $O_s(\frac{T^{-\sigma - 2}}{n})$, theo phép lấy tích phân từng phần. Với các trọng số $n^{-2}$, tổng của các phần đuôi này tiến tới $0$. Vậy ta có thể lấy tích phân từng số hạng trên $[0, \infty)$. Viết cosin thành $\frac12 (e(-na) e^{2\pi inv} + e(na) e^{-2\pi inv})$ và dùng tích phân đã cho với $w = -s - 1$:
$$ \zeta(s, a) = - \frac{s(s + 1)}{4\pi^2} \Gamma(-s - 1) \sum_{n = 1}^\infty \frac{(2\pi n)^{s + 1}}{n^2} \Big( e(-na) e^{-\pi i (s + 1)/2} + e(na) e^{\pi i (s + 1)/2} \Big) . $$
Ở đây $s(s + 1) \Gamma(-s - 1) = \Gamma(1 - s)$ và $-e^{\pm \pi i (s + 1)/2} = e^{\mp \pi i (1 - s)/2}$. Đây là công thức cần chứng minh.
3. Đặt $a = \frac rq$, nhân với $\chi(r) q^{-s}$ rồi lấy tổng theo $r$. Theo @eq:anch-l-hurwitz và @eq:anch-gauss-shift,
$$ L(s, \chi) = \frac{g(\chi)}{q} \Big( \frac{q}{2\pi} \Big)^{1 - s} \Gamma(1 - s) \Big( e^{-\pi i (1 - s)/2} + \chi(-1) e^{\pi i (1 - s)/2} \Big) L(1 - s, \bar\chi) . $$
Với $\chi$ chẵn, biểu thức trong ngoặc là $2 \sin \frac{\pi s}{2}$, và với $\chi$ lẻ, nó là $-2i \cos \frac{\pi s}{2}$. Theo @thm:gz-duplication, $\Gamma(1 - s) = \frac{2^{-s}}{\sqrt\pi} \Gamma(\frac{1 - s}{2}) \Gamma(1 - \frac s2)$. Theo @thm:gz-reflection, $\Gamma(1 - \frac s2) \sin \frac{\pi s}{2} = \frac{\pi}{\Gamma(s/2)}$ và $\Gamma(\frac{1 - s}{2}) \cos \frac{\pi s}{2} = \frac{\pi}{\Gamma(\frac{1 + s}{2})}$. Thay các công thức này và $g(\chi) = i^a \sqrt q \, W(\chi)$ vào. Kết quả là @eq:anch-l-asymmetric với $-2 < \sigma < -1$, và @thm:cif-identity cho mọi $s$.
:::

::: solution exr:anch-off-line
1. Hệ số $c_n$ là $\frac12 (1 - i\kappa) \chi(n)$ cộng với liên hợp của nó, nên $c_n = \operatorname{Re}((1 - i\kappa) \chi(n))$. Giá trị này là $1$ tại $1$, và là $\operatorname{Re}(i + \kappa) = \kappa$ tại $2$. Hàm $c_n$ là hàm lẻ. Đặt $F(s) = \big( \frac5\pi \big)^{(s + 1)/2} \Gamma(\frac{s + 1}{2}) f(s)$. Khi đó $F(s) = \frac{1 - i\kappa}{2} \xi(s, \chi) + \frac{1 + i\kappa}{2} \xi(s, \bar\chi)$. Theo cách chọn $\kappa$ ta có $W(\chi) = \frac{1 + i\kappa}{1 - i\kappa}$, nên $(1 - i\kappa) \xi(s, \chi) = (1 + i\kappa) \xi(1 - s, \bar\chi)$. Số hạng thứ hai cũng biến đổi như vậy. Do đó $F(s) = F(1 - s)$.
2. Chương trình tìm được $s_0 = 0.808517 + 85.699348 i$ với $|f'(s_0)| = 1.256$. Với hình chữ nhật $0.7 \le \sigma \le 0.9$, $85.5 \le t \le 85.9$, chương trình theo dõi $f$ dọc theo biên, và $f$ quay quanh $0$ một vòng. Theo @thm:argp-argument-principle, bên trong có một không điểm. Hình chữ nhật này ở xa đường tới hạn, và do tính đối xứng, $1 - \bar s_0$ là một không điểm khác. Đây là một phép tính chứ không phải là một chứng minh. Với $N = 60$ và $K = 20$, cận của sai số trong @alg:anch-l-value nhỏ hơn $10^{-27}$, nhưng các sai số làm tròn của chương trình lớn hơn, và ta không có cận cho chúng. Nếu dùng số học khoảng, phép tính này sẽ trở thành một chứng minh. Giữa hai điểm kề nhau trên biên, acgumen của $f$ thay đổi ít hơn $0.1$ vòng, nên khó có khả năng chương trình đếm sai.
3. Hàm $f$ không có tích Euler. Các hệ số không có tính nhân: $c_2 c_3 = -\kappa^2$, nhưng $c_6 = c_1 = 1$. Titchmarsh mô tả hàm này trong Mục 10.25 của cuốn sách của ông [@titchmarsh1986]. Vậy một phương trình hàm và các hệ số thực không giữ được các không điểm trên đường tới hạn, và một chứng minh của giả thuyết Riemann cho $L(s, \chi)$ phải dùng tích Euler theo một cách nào đó.
:::

::: solution exr:anch-schur
1. Tổng trong @eq:anch-pv-first có các số hạng bằng nhau tại $a$ và $q - a$, nên chỉ cần xét $a \le \frac q2$, với thừa số $2$. Giả sử $q$ chẵn và $a = \frac q2$. Theo @prop:anch-primitive-count, $4 \mid q$. Vậy $\gcd(\frac q2, q) = \frac q2 \ge 2$, và thừa số $\bar\chi(\frac q2)$ trong @eq:anch-chi-expansion bằng $0$.
2. Hàm sin lõm trên $[0, \frac\pi2]$, nên $\sin \pi x \ge 2x$. Chuỗi $\log \frac{1 + x}{1 - x} = 2(x + \frac{x^3}{3} + \cdots)$ tại $x = \frac{1}{2a}$ cho bất đẳng thức thứ hai. Gọi $A$ là số nguyên lớn nhất nhỏ hơn $\frac q2$. Khi đó
$$ |S| \le \frac{2}{\sqrt q} \sum_{a = 1}^A \frac{q}{2a} < \sqrt q \sum_{a = 1}^A \log \frac{2a + 1}{2a - 1} = \sqrt q \, \log(2A + 1) \le \sqrt q \, \log q . $$
Chứng minh này ngắn hơn và cho ngay hằng số $1$. Chứng minh của chúng tôi dùng độ lớn của hàm sin ở gần $0$, nơi $\sin \pi x$ gần bằng $\pi x$ chứ không phải $2x$. Vì thế nó cho hằng số nhỏ hơn $\frac2\pi$ trong @eq:anch-pv-sharp.
:::

::: solution exr:anch-compute
Các tổng tới $x$ và tới $p - 1 - x$ có cùng giá trị tuyệt đối, nên chỉ cần xét $x \le \frac p2$. Với $9591$ số nguyên tố, cần khoảng $2.3 \cdot 10^8$ phép cộng (`LegendreMax` trong chương trình).

| | giá trị |
|---|---|
| nhỏ nhất | $0.4472$ tại $p = 5$ |
| trung vị | $0.8047$ |
| lớn nhất | $2.0322$ tại $p = 88919$ |
| trung bình với dạng $4k + 1$ | $0.6818$ |
| trung bình với dạng $4k + 3$ | $1.1499$ |

Tỉ số này luôn nhỏ hơn $\log p$ rất nhiều. Hai lớp khác nhau là do tính chẵn lẻ. Với $p = 4k + 1$, ký hiệu Legendre là hàm chẵn, nên $\sum_{n < p/2} \big( \frac np \big) = 0$, và đường đi của các tổng riêng trở về $0$ ở giữa. Ngoài ra, @exr:anch-pv-even cho một cận tốt hơn $2$ lần với các đặc trưng chẵn. Với $p = 4k + 3$, ký hiệu này là hàm lẻ, và các số hạng trên $[0, \frac p2]$ không triệt tiêu. Khi đó các tổng dao động quanh một giá trị trung bình khác $0$.
:::

::: solution exr:anch-lean
Nếu $\chi(b) = 1$ với mọi phần tử khả nghịch $b$, thì $\chi$ là đặc trưng chính. Vậy có một phần tử khả nghịch $b$ với $\chi(b) \neq 1$. Phép nhân với $b$ hoán vị các lớp, và tổng bằng $\chi(b)$ nhân với chính nó. Mathlib có kết quả này dưới tên `MulChar.sum_eq_zero_of_ne_one`.

```lean
import Mathlib

theorem sum_character {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (h : χ ≠ 1) :
    ∑ a : ZMod q, χ a = 0 := by
  obtain ⟨b, hb⟩ : ∃ b : (ZMod q)ˣ, χ b ≠ 1 := by
    by_contra! hall
    exact h (MulChar.ext fun b => by rw [hall b, MulChar.one_apply_coe])
  have key : χ b * ∑ a : ZMod q, χ a = ∑ a : ZMod q, χ a := by
    simp_rw [Finset.mul_sum, ← map_mul]
    exact Fintype.sum_bijective _ (Units.mulLeft_bijective b) _ _ fun _ => rfl
  have : (χ b - 1) * ∑ a : ZMod q, χ a = 0 := by rw [sub_mul, one_mul, key, sub_self]
  exact (mul_eq_zero.mp this).resolve_left (sub_ne_zero.mpr hb)
```
:::
