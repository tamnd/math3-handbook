---
title: Lời giải
source: content/A4-rings/04-factorization-domains/solutions.md
source_hash: "3bd6ec77"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ufd-divisibility
1. Các phần tử liên kết là $2 - i$, $i(2 - i) = 1 + 2i$, $-2 + i$ và $-1 - 2i$. Phần tử nằm trong góc phần tư là $1 + 2i$.
2. Có: $(3 + 5i)/(1 + i) = (3 + 5i)(1 - i)/2 = 4 + i$. Không: $N(2 + i) = 5$ không chia hết $N(3 + 5i) = 34$.
3. Các phần tử liên kết là $c(2x^2 - 4)$ với $c \in \mathbb{Q}$, $c \neq 0$. Phần tử đơn khởi là $x^2 - 2$.
4. $1 - i = -i(1 + i)$, và $-i$ khả nghịch, nên hai phần tử này liên kết và sinh ra cùng một iđêan (@prop:ufd-associates-ideal).
:::

::: answer chk:ufd-irreducible
1. $5 = (2 + i)(2 - i)$ với hai phần tử không khả nghịch, nên $5$ không bất khả quy. $N(1 + 2i) = 5$ là số nguyên tố, nên $1 + 2i$ bất khả quy: một phân tích sẽ cần một nhân tử có chuẩn 1, tức là một phần tử khả nghịch.
2. Ánh xạ $a + b\sqrt{-5} \mapsto a \bmod 5$ là một đồng cấu vành lên $\mathbb{Z}/5$, vì $(\sqrt{-5})^2 = -5 \equiv 0$. Hạt nhân của nó là $(\sqrt{-5})$: nếu $a = 5c$, thì $a + b\sqrt{-5} = \sqrt{-5}\,(b - c\sqrt{-5})$. Vậy thương là trường $\mathbb{Z}/5$, iđêan là nguyên tố, và $\sqrt{-5}$ nguyên tố, do đó bất khả quy (@prop:ufd-prime-irreducible).
3. Nếu $x = fg$, các bậc cho một nhân tử hằng $c$, và $c$ chia hết hệ số $1$, nên $c = \pm 1$ khả nghịch. Vậy $x$ bất khả quy. Nhưng $2x = 2 \cdot x$ với hai phần tử không khả nghịch, vì $2$ không khả nghịch trong $\mathbb{Z}[x]$.
4. $a^2 + 5b^2 = 9$ cho $\pm 3$ và $\pm 2 \pm \sqrt{-5}$. Chỉ có $\pm 3$ liên kết với $3$, vì các phần tử khả nghịch là $\pm 1$. Vậy $9 = (2 + \sqrt{-5})(2 - \sqrt{-5})$.
:::

::: answer chk:ufd-euclidean
1. $(7 + 5i)(2 - 3i)/13 = (29 - 11i)/13$, làm tròn thành $q = 2 - i$. Khi đó $r = 7 + 5i - (2 - i)(2 + 3i) = 7 + 5i - (7 + 4i) = i$, với $N(r) = 1 \leq 13/2$.
2. $5 = 2(3 + i) + (-1 - 2i)$, và $3 + i = (-1 + i)(-1 - 2i)$. Vậy ước chung lớn nhất là $-1 - 2i$, hay $1 + 2i$ trong góc phần tư thứ nhất.
3. Không. $1 = 0 \cdot 2 + 1 = 1 \cdot 2 + (-1)$, và cả hai số dư có chuẩn $1 \leq 4/2$.
4. Chia $1$ cho $b$: $1 = qb + r$ với $r = 0$ hoặc $\delta(r) < \delta(b)$. Trường hợp thứ hai không thể xảy ra, vì $\delta(b)$ nhỏ nhất. Vậy $qb = 1$.
:::

::: answer chk:ufd-pid
1. $(4, 6) = (2)$, vì $2 = 6 - 4$. Vì $x^2 - 1 = (x - 1)(x + 1)$ và $x^2 - 3x + 2 = (x - 1)(x - 2)$, ước chung lớn nhất là $x - 1$, và iđêan là $(x - 1)$.
2. Theo đáp án của @chk:ufd-euclidean, ước chung lớn nhất của $5$ và $3 + i$ là $1 + 2i$, nên iđêan là $(1 + 2i)$.
3. $\mathbb{Z}[i]/(3) \cong \mathbb{F}_3[x]/(x^2 + 1)$ là một trường có 9 phần tử (@ex:rquo-two-steps). $\mathbb{Z}[i]/(5)$ không phải trường, vì ở đó $(2 + i)(2 - i) = 0$ với hai nhân tử khác không.
4. Một trường $F$ chỉ có các iđêan $0 = (0)$ và $F = (1)$, và cả hai đều là iđêan chính. Mọi phần tử khác không đều khả nghịch, nên không phần tử nào bất khả quy.
:::

::: answer chk:ufd-ufd
1. $-360 = (-1) \cdot 2^3 \cdot 3^2 \cdot 5$.
2. Trên $\mathbb{Q}$ và trên $\mathbb{R}$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, vì $x^2 + 1$ không có nghiệm thực. Trên $\mathbb{C}$, $x^4 - 1 = (x - 1)(x + 1)(x - i)(x + i)$.
3. $72 = 2^3 \cdot 3^2$ có năm thừa số nguyên tố, nên một xích có nhiều nhất năm bước: $(72) \subset (36) \subset (18) \subset (9) \subset (3) \subset (1)$.
4. $x^3 - x = x(x - 1)(x + 1)$ và $x^3 + x^2 = x^2(x + 1)$. Các số mũ nhỏ nhất cho $\gcd = x(x + 1) = x^2 + x$.
:::

::: answer chk:ufd-gaussian
1. $5 = (2 + i)(2 - i)$, $7$ là một số nguyên tố Gauss vì $7 \equiv 3 \pmod 4$, và $13 = (3 + 2i)(3 - 2i)$.
2. $N(4 + i) = 17$ là số nguyên tố, nên $4 + i$ là một số nguyên tố Gauss. $6 = -i (1 + i)^2 \cdot 3$ thì không.
3. $N(3 + 4i) = 25$, và $(2 + i)^2 = 3 + 4i$.
4. $29 = 5^2 + 2^2$, và các số nguyên tố nằm trên $29$ là $5 + 2i$ và $5 - 2i$.
:::

::: answer chk:ufd-failure
1. Gửi $a + b\sqrt{-5}$ tới $a - b \bmod 3$. Đây là một đồng cấu vành lên $\mathbb{F}_3$, vì $(-1)^2 = 1 \equiv -5 \pmod 3$. Nó gửi $3$ và $1 + \sqrt{-5}$ tới $0$, nên hạt nhân của nó chứa $Q$. Nó không gửi $1$ tới $0$, nên $1 \notin Q$.
2. $-2\omega = -2 \cdot \tfrac{-1 + \sqrt{-3}}{2} = 1 - \sqrt{-3}$.
3. $a^2 + 3b^2 = 1$ buộc $b = 0$ và $a = \pm 1$. Vậy các phần tử khả nghịch là $\pm 1$.
4. $x^8 = x^2 \cdot x^2 \cdot x^2 \cdot x^2 = x^2 \cdot x^3 \cdot x^3$. Tích thứ nhất có bốn nhân tử và tích thứ hai có ba.
:::

## Bài tập

::: solution exr:ufd-associates-zi
1. Các phần tử liên kết của $3 + 2i$ là $3 + 2i$, $-2 + 3i$, $-3 - 2i$, $2 - 3i$. Các phần tử liên kết của $4 - i$ là $4 - i$, $1 + 4i$, $-4 + i$, $-1 - 4i$.
2. Không phần tử nào. Các phần tử liên kết của $3 + i$ là $3 + i$, $-1 + 3i$, $-3 - i$, $1 - 3i$. Bốn số đã cho là các phần tử liên kết của số liên hợp $3 - i$.
3. $-(-5 - 2i) = 5 + 2i$.
:::

::: solution exr:ufd-3-prime-zi
Theo @ex:rquo-two-steps, $\mathbb{Z}[i]/(3) \cong \mathbb{F}_3[x]/(x^2 + 1)$, và đây là một trường, vì $x^2 + 1$ không có nghiệm trong $\mathbb{F}_3$. Vậy $(3)$ là một iđêan nguyên tố, và $3$ nguyên tố. Số $5$ không nguyên tố: nó chia hết $(2 + i)(2 - i) = 5$, nhưng không chia hết nhân tử nào, vì $(2 \pm i)/5 \notin \mathbb{Z}[i]$.
:::

::: solution exr:ufd-gcd-algorithm
$(4 + 7i)(2 + i)/5 = (1 + 18i)/5$ làm tròn thành $4i$, và $4 + 7i = 4i(2 - i) + (-i)$. Khi đó $2 - i = (1 + 2i)(-i) + 0$. Vậy ước chung lớn nhất là $-i$, một phần tử khả nghịch, và ở dạng chuẩn nó là $1$. Từ bước đầu tiên, $-i = (4 + 7i) - 4i(2 - i)$. Nhân với $i$: $1 = i(4 + 7i) + 4(2 - i)$. Vậy $s = i$ và $t = 4$, đó là kết quả của `ExtGCD`.
:::

::: solution exr:ufd-sqrt-minus-two
1. Viết $a/b = x + y\sqrt{-2}$ với $x, y \in \mathbb{Q}$. Cho $m$ và $k$ là các số nguyên với $|x - m| \leq \tfrac12$ và $|y - k| \leq \tfrac12$, và $q = m + k\sqrt{-2}$. Khi đó $N(a/b - q) \leq \tfrac14 + 2 \cdot \tfrac14 = \tfrac34$, và $r = a - qb$ có $N(r) = N(b) N(a/b - q) \leq \tfrac34 N(b)$.
2. $3 = (1 + \sqrt{-2})(1 - \sqrt{-2})$ và $11 = (3 + \sqrt{-2})(3 - \sqrt{-2})$, với các nhân tử có chuẩn nguyên tố $3$ và $11$, nên chúng bất khả quy (@exr:ufd-norm-prime). Ngoài ra $2 = -(\sqrt{-2})^2$, nên $6 = -(\sqrt{-2})^2 (1 + \sqrt{-2})(1 - \sqrt{-2})$.
3. $a^2 + 2b^2 = 1$ buộc $b = 0$ và $a = \pm 1$. Vì $-(1 - \sqrt{-2}) \neq 1 + \sqrt{-2}$, hai nhân tử của $3$ không liên kết.
:::

::: solution exr:ufd-3-sqrt-minus-five
1. Một phân tích của $3$ thành các phần tử không khả nghịch sẽ có hai nhân tử có chuẩn $3$, nhưng $a^2 + 5b^2 = 3$ không có nghiệm. Vậy $3$ bất khả quy. Nó chia hết $9 = (2 + \sqrt{-5})(2 - \sqrt{-5})$ nhưng không chia hết nhân tử nào, vì $\tfrac23 \notin \mathbb{Z}$. Vậy $3$ không nguyên tố.
2. Ánh xạ $a + b\sqrt{-5} \mapsto a + b \bmod 2$ là một đồng cấu vành lên $\mathbb{F}_2$, vì $1^2 = 1 \equiv -5 \pmod 2$. Hạt nhân $K$ của nó là tập $a \equiv b \pmod 2$, và nó chứa $2$ và $1 + \sqrt{-5}$, nên $P \subseteq K$. Ngược lại, nếu $a \equiv b$, thì $a + b\sqrt{-5} = b(1 + \sqrt{-5}) + (a - b)$ với $a - b$ chẵn, nên nó thuộc $P$. Tương tự, $Q$ là hạt nhân của $a + b\sqrt{-5} \mapsto a - b \bmod 3$, và $Q' = \{a \equiv -b \pmod 3\}$ là hạt nhân của $a + b\sqrt{-5} \mapsto a + b \bmod 3$. Các thương là $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_3$.
3. $QQ'$ được sinh bởi $9$, $3(1 - \sqrt{-5})$, $3(1 + \sqrt{-5})$ và $(1 + \sqrt{-5})(1 - \sqrt{-5}) = 6$. Tất cả đều là bội của $3$, và $3 = 9 - 6 \in QQ'$. Vậy $QQ' = (3)$. Tiếp theo, $PQ$ được sinh bởi $6$, $2(1 + \sqrt{-5})$, $3(1 + \sqrt{-5})$ và $(1 + \sqrt{-5})^2$. Tất cả đều là bội của $1 + \sqrt{-5}$, và $1 + \sqrt{-5} = 3(1 + \sqrt{-5}) - 2(1 + \sqrt{-5}) \in PQ$. Cuối cùng, $PQ'$ được sinh bởi $6$, $2(1 - \sqrt{-5})$, $3(1 + \sqrt{-5}) = (1 - \sqrt{-5})(-2 + \sqrt{-5})$ và $6$. Nó cũng chứa $3(1 - \sqrt{-5})$, vì $1 - \sqrt{-5} \in P$ và $3 \in Q'$. Vậy $1 - \sqrt{-5} = 3(1 - \sqrt{-5}) - 2(1 - \sqrt{-5}) \in PQ'$, và $PQ' = (1 - \sqrt{-5})$.
:::

::: solution exr:ufd-associate-of-prime
1. Vì $u$ khả nghịch, $up$ khác không và không khả nghịch khi và chỉ khi $p$ cũng vậy. Nếu $up = ab$, thì $p = (u^{-1}a)b$, nên $u^{-1}a$ hoặc $b$ khả nghịch, và khi đó $a$ hoặc $b$ khả nghịch. Nếu $p$ nguyên tố và $up \mid ab$, thì $p \mid ab$, nên chẳng hạn $p \mid a$, tức là $a = pc$. Khi đó $a = (up)(u^{-1}c)$, nên $up \mid a$.
2. Cho $p = ac$. Khi đó $p \mid ac$, nên $p \mid a$ hoặc $p \mid c$. Nếu $p \mid a$, thì $(a) \subseteq (p)$, nên $(a) = (p)$. Nếu $c = pd$, thì $p = apd$, và giản ước cho $1 = ad$. Khi đó $a$ khả nghịch và $(a) = R$. Vậy $p$ bất khả quy: nếu $p = ac$ và $a$ không khả nghịch, thì $(a) = (p)$, nên $a = pv$, và $p = pvc$ cho $vc = 1$.
:::

::: solution exr:ufd-pid-prime-maximal
Cho $I \neq 0$ là một iđêan nguyên tố. Vì $R$ là một PID, $I = (p)$ với $p \neq 0$. Khi đó $p$ nguyên tố (@prop:ufd-prime-ideal), nên nó bất khả quy (@prop:ufd-prime-irreducible), và $(p)$ là tối đại (@prop:ufd-pid-irreducible-maximal). Trong $\mathbb{Z}[x]$ iđêan $(x)$ là nguyên tố và không tối đại, vì $\mathbb{Z}[x]/(x) \cong \mathbb{Z}$ là một miền nguyên và không phải trường.
:::

::: solution exr:ufd-lcm
1. $d \mid a$ và $d \mid b$, vì $\min(e_j, f_j) \leq e_j, f_j$. Cho $c$ là một ước chung, và phân tích nó. Mỗi nhân tử bất khả quy của $c$ chia hết $a$, nên nó nguyên tố và liên kết với một $p_j$ nào đó. Vậy $c = w \prod p_j^{g_j}$, và vì $c$ nhân với một phân tích của $a/c$ là một phân tích của $a$, tính duy nhất cho $g_j \leq e_j$. Tương tự $g_j \leq f_j$. Vậy $g_j \leq \min(e_j, f_j)$, và $c \mid d$.
2. Cùng lập luận với phân tích của một bội chung $c$ cho $g_j \geq \max(e_j, f_j)$, nên $m \mid c$. Và $m$ là một bội chung.
3. $\min(e, f) + \max(e, f) = e + f$, nên $dm = \prod p_j^{e_j + f_j} = (uv)^{-1} ab$.
:::

::: solution exr:ufd-norm-prime
1. Cho $N(\alpha) = p$. Khi đó $\alpha \neq 0$, và $\alpha$ không khả nghịch, vì các phần tử khả nghịch có chuẩn 1 (@prop:idom-units-norm). Nếu $\alpha = \beta\gamma$, thì $N(\beta)N(\gamma) = p$, nên một nhân tử có chuẩn 1 và khả nghịch.
2. Phần tử $3$ của $\mathbb{Z}[i]$ bất khả quy (@thm:ufd-gaussian-primes), và $N(3) = 9$.
3. Một phân tích thành các phần tử không khả nghịch sẽ có một nhân tử có chuẩn $2$ hoặc $3$, và $a^2 + 5b^2$ không nhận giá trị nào trong hai giá trị này.
:::

::: solution exr:ufd-factor-length
1. Một phần tử khác không và không khả nghịch có chuẩn ít nhất là 2, và $a^2 + 5b^2 \neq 2, 3$.
2. Nếu $a$ bất khả quy, ta xong. Trong trường hợp ngược lại $a = bc$ với các phần tử không khả nghịch, và $N(b), N(c) < N(a)$, vì cả hai chuẩn đều ít nhất là 4. Theo quy nạp $b$ và $c$ là tích các phần tử bất khả quy, và $a$ cũng vậy. Một tích của $n$ phần tử bất khả quy có chuẩn ít nhất là $4^n$, nên $n \leq \log_4 N(a)$.
3. $N(6) = 36 < 4^3$, nên một phân tích của $6$ có hai nhân tử, có các chuẩn $4$ và $9$ hoặc $6$ và $6$. Các phần tử có chuẩn 4 là $\pm 2$, các phần tử có chuẩn 6 là $\pm 1 \pm \sqrt{-5}$, và các phần tử có chuẩn 9 là $\pm 3$ và $\pm 2 \pm \sqrt{-5}$. Vậy các phân tích là $2 \cdot 3$ và $(1 + \sqrt{-5})(1 - \sqrt{-5})$. Với $9$, $N(9) = 81$, và cách duy nhất viết $81$ thành tích các chuẩn ít nhất là 4 là $9 \cdot 9$. Vậy các phân tích là $3 \cdot 3$ và $(2 + \sqrt{-5})(2 - \sqrt{-5})$.
:::

::: solution exr:ufd-gaussian-primes-quotient
1. Hạt nhân chứa $p = \pi\bar\pi$, và nó không bằng $\mathbb{Z}$, vì $1 \notin (\pi)$. Vậy nó bằng $p\mathbb{Z}$. Cho $\pi = a + bi$. Nếu $p \mid b$, thì cũng có $p \mid a$, vì $p \mid a^2 + b^2$, và khi đó $p^2 \mid N(\pi) = p$, điều này sai. Vậy $b$ có một nghịch đảo $b'$ modulo $p$. Trong thương $bi \equiv -a$, nên $i \equiv -ab'$, và mọi lớp $x + yi$ là lớp của số nguyên $x - yab'$. Vậy ánh xạ là toàn ánh, và $\mathbb{Z}[i]/(\pi) \cong \mathbb{F}_p$.
2. Theo @prop:ufd-gaussian-mod-p thương là $\mathbb{F}_q[x]/(x^2 + 1)$. Theo @lem:ufd-minus-one-square, $x^2 + 1$ không có nghiệm trong $\mathbb{F}_q$, nên nó bất khả quy, và thương là một trường. Các phần tử của nó là $q^2$ lớp $a + b\alpha$.
3. Theo @thm:ufd-gaussian-primes, $\pi$ liên kết với một phần tử có chuẩn nguyên tố hoặc với một số nguyên tố $q \equiv 3 \pmod 4$. Các phần tử liên kết sinh ra cùng một iđêan, và chuẩn của chúng bằng nhau.
:::

::: solution exr:ufd-zx-not-pid
1. Các ước của $2$ trong $\mathbb{Z}[x]$ là $\pm 1$ và $\pm 2$, và $\pm 2$ không chia hết $x$. Vậy các ước chung là các phần tử khả nghịch, và $1$ là một ước chung lớn nhất. Nhưng $2s + xt$ có hệ số tự do chẵn $2s(0)$, nên nó không bao giờ bằng $1$.
2. $x$ bất khả quy theo đáp án của @chk:ufd-irreducible. Thương $\mathbb{Z}[x]/(x) \cong \mathbb{Z}$ là một miền nguyên và không phải trường, nên $(x)$ là nguyên tố và không tối đại.
3. Theo bậc, các ước của $x$ là các hằng số khác không và tích của chúng với $x$, và $x \nmid y$. Vậy các ước chung của $x$ và $y$ là các phần tử khả nghịch, và $\gcd(x, y) = 1$. Nếu $(x, y) = (d)$, thì $d$ chia hết $x$ và $y$, nên $d$ khả nghịch, và $(x, y)$ là toàn bộ vành. Nhưng mọi phần tử của $(x, y)$ có hệ số tự do bằng $0$.
:::

::: solution exr:ufd-semigroup-ring
1. Một phần tử khả nghịch của $R$ là một phần tử khả nghịch của $\mathbb{Z}[x]$, nên nó bằng $\pm 1$. Trong $\mathbb{Z}[x]$ các ước của $x^n$ là $\pm x^k$ với $0 \leq k \leq n$. Trong $R$ thiếu số mũ $1$. Vậy $x^2 = fg$ trong $R$ buộc $f = \pm 1$ hoặc $g = \pm 1$, và $x^3 = fg$ buộc các số mũ $0$ và $3$, vì $3 = 2 + 1$ sẽ cần $x$.
2. Theo phần 1, đây là các phân tích thành các phần tử bất khả quy, với ba và hai nhân tử.
3. Các ước của $x^n$ trong $R$ là $\pm x^k$ với $k \neq 1$ và $n - k \neq 1$. Vậy các ước chung của $x^5$ và $x^6$ là $\pm x^k$ với $k \in \{0, 2, 3\}$. Một ước chung lớn nhất sẽ là một trong số này, chia hết cho cả $x^2$ và $x^3$. Nhưng trong $R$ thì $x^3 \nmid x^2$, $x^2 \nmid x^3$, và $x^2$, $x^3$ không chia hết $1$. Vậy không có ước chung lớn nhất.
:::

::: solution exr:ufd-eisenstein-integers
1. Vì $\omega^2 = -1 - \omega$, tích $(a + b\omega)(c + d\omega) = (ac - bd) + (ad + bc - bd)\omega$ thuộc $R$. Ngoài ra $\bar\omega = \omega^2 \in R$, $\omega + \bar\omega = -1$ và $\omega\bar\omega = 1$, nên $(a + b\omega)(a + b\bar\omega) = a^2 - ab + b^2$. Một phần tử khả nghịch có chuẩn 1, và $4N = (2a - b)^2 + 3b^2 = 4$ cho $(a, b) = (\pm 1, 0)$, $\pm(0, 1)$ hoặc $\pm(1, 1)$. Đó là $\pm 1$, $\pm\omega$ và $\pm(1 + \omega) = \mp\omega^2$.
2. Các điểm của $R$ là các đỉnh của một cách lát mặt phẳng bằng các tam giác đều cạnh 1. Một điểm của một tam giác cách một đỉnh không quá $1/\sqrt 3 < 1$. Vậy với $b \neq 0$ có $q \in R$ với $|a/b - q| < 1$, và $r = a - qb$ có $N(r) = N(b)\,|a/b - q|^2 < N(b)$.
3. $(1 - \omega)^2 = 1 - 2\omega + \omega^2 = -3\omega$, nên $-\omega^2 (1 - \omega)^2 = 3\omega^3 = 3$. Một nhân tử của $2$ sẽ có chuẩn 2, và $(2a - b)^2 + 3b^2 = 8$ không có nghiệm, nên $2$ bất khả quy, và nguyên tố vì $R$ là một PID. Cuối cùng, $(3 + \omega)(3 + \omega^2) = 9 + 3(\omega + \omega^2) + 1 = 7$.
:::

::: solution exr:ufd-sum-two-squares-n
1. $a^2 + b^2 = N(a + bi)$.
2. Chuẩn của các số nguyên tố Gauss là $2$, các số nguyên tố $p \equiv 1 \pmod 4$, và các bình phương $q^2$ của các số nguyên tố $q \equiv 3 \pmod 4$. Nếu $n = N(\alpha)$, hãy phân tích $\alpha$; chuẩn có tính nhân, nên mỗi $q$ chia hết $n$ với số mũ chẵn. Ngược lại, nếu $n = 2^a \prod p^{b} \prod q^{2c}$, viết $p = \pi_p \bar\pi_p$. Khi đó $n = N\bigl((1 + i)^a \prod \pi_p^{b} \prod q^{c}\bigr)$.
3. $65 = (2 + i)(2 - i)(3 + 2i)(3 - 2i)$. Các tích $(2 + i)(3 + 2i) = 4 + 7i$ và $(2 + i)(3 - 2i) = 8 - i$ cho $65 = 4^2 + 7^2 = 8^2 + 1^2$. Các cách chọn khác cho các số liên hợp và các phần tử liên kết của hai số này.
:::

::: solution exr:ufd-kummer
1. Theo lời giải của @exr:ufd-3-sqrt-minus-five, ba phép thử mô tả các hạt nhân $P$, $Q$ và $Q'$ của các đồng cấu vành lên các trường. Vậy mỗi hạt nhân là một iđêan nguyên tố, và các phép thử là nguyên tố.
2. Một $\gamma$ như vậy sẽ cho $(\gamma) = P$, nhưng $P$ không phải iđêan chính (@sec:ufd-failure).
3. $P^2 = (2)$ và $P^3 = 2P$, không chứa $2$, vì $1 \notin P$. Với $Q$, $Q^2 = (2 - \sqrt{-5})$ theo phần 4. Các số mũ là: với $2$, $(2, 0, 0)$; với $3$, $(0, 1, 1)$; với $1 + \sqrt{-5}$, $(1, 1, 0)$; với $1 - \sqrt{-5}$, $(1, 0, 1)$, theo thứ tự $\mathfrak p$, $\mathfrak q$, $\mathfrak q'$. Chẳng hạn, $1 + \sqrt{-5} \notin Q^2$, vì $(1 + \sqrt{-5})/(2 - \sqrt{-5}) = (-3 + 3\sqrt{-5})/9 \notin R$. Cả $2 \cdot 3$ và $(1 + \sqrt{-5})(1 - \sqrt{-5})$ đều cho các số mũ $(2, 1, 1)$, nên cả hai đều là $\mathfrak p^2 \mathfrak q \mathfrak q'$.
4. $P^2 = (2)$ theo @ex:ufd-ideal-factorization. $Q^2$ được sinh bởi $9$, $3(1 + \sqrt{-5})$ và $(1 + \sqrt{-5})^2 = -4 + 2\sqrt{-5}$. Chúng bằng $(2 - \sqrt{-5})$ nhân với $2 + \sqrt{-5}$, $-1 + \sqrt{-5}$ và $-2$. Ngược lại $2 - \sqrt{-5} = 9 - 3(1 + \sqrt{-5}) + (1 + \sqrt{-5})^2$. Vậy $Q^2 = (2 - \sqrt{-5})$, và bằng phép liên hợp $Q'^2 = (2 + \sqrt{-5})$.
:::

::: solution exr:ufd-motzkin
1. $\theta$ là một nghiệm của $x^2 - x + 5$, nên $\theta + \bar\theta = 1$, $\theta\bar\theta = 5$ và $N(\alpha) = \alpha\bar\alpha$ có tính nhân. Vì $4N(a + b\theta) = (2a + b)^2 + 19b^2$, các giá trị $4$, $8$ và $12$ buộc $b = 0$, và khi đó $4a^2 = 4$, $8$ hoặc $12$. Vậy các phần tử khả nghịch là $\pm 1$, và không phần tử nào có chuẩn 2 hoặc 3.
2. Chia $a$ cho $u$: $a = qu + r$ với $r = 0$ hoặc $\delta(r) < \delta(u)$. Trong trường hợp thứ hai, theo cách chọn $u$, $r$ không phải là một phần tử khác không và không khả nghịch, nên $r$ khả nghịch, tức là $\pm 1$.
3. Vậy $R/(u)$ có nhiều nhất các lớp $0$, $1$ và $-1$, và ở đó $1 \neq 0$. Lớp của $2$ là một trong ba lớp này. Nó không phải $1$, nên nó là $0$, và $u \mid 2$, hoặc nó là $-1$, và $u \mid 3$. Theo phần 1, $2$ và $3$ bất khả quy, vì một nhân tử thực sự sẽ có chuẩn 2 hoặc 3. Vậy $u \sim 2$ hoặc $u \sim 3$.
4. $R = \mathbb{Z} \oplus \mathbb{Z}\theta$, và $(2) = 2\mathbb{Z} \oplus 2\mathbb{Z}\theta$. Vậy $R/(2)$ có 4 lớp $a + b\theta$ với $a, b \in \{0, 1\}$. Tương tự $R/(3)$ có 9 phần tử. Cả hai đều có nhiều hơn 3 phần tử, trái với phần 3. Vậy không tồn tại hàm Euclid nào.
:::

::: solution exr:ufd-factor-compute
1. `FactorInt` cho
   - $2025 + 1000i = -(1 + 2i)^2 (2 + i)^2 (81 + 40i)$, với $N(81 + 40i) = 8161$;
   - $10^6 + i = -i\,(3 + 8i)(11 + 4i)(9999 + 100i)$, từ $10^{12} + 1 = 73 \cdot 137 \cdot 99990001$;
   - $12345 + 6789i = -i\,(1 + i) \cdot 3 \cdot (926 + 3189i)$, với $N(926 + 3189i) = 11027197$.

   Trong mỗi trường hợp `Product` cho lại số ban đầu.
2. Các số đếm là $167$, $1232$, $9601$ và $78438$. Các giá trị của $x / \ln x$ xấp xỉ $145$, $1086$, $8686$ và $72382$. Tỉ số giảm từ $1.15$ xuống $1.08$. Giống như với các số nguyên tố của $\mathbb{Z}$, nó tiến tới 1, nhưng chậm.
3. Có 39175 số nguyên tố như vậy, và phép kiểm tra đúng với tất cả. Trên một lõi của máy thử của chúng tôi, nó mất khoảng một giây.
:::
