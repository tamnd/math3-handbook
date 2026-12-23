---
title: Lời giải
source: content/A4-rings/02-quotient-rings/solutions.md
source_hash: "e3166513"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rquo-quotients
1. $100 = 14 \cdot 7 + 2$ và $45 = 6 \cdot 7 + 3$, nên tích là $\bar 2 \cdot \bar 3 = \bar 6$.
2. Với $\alpha^2 = -1$ và $\alpha^3 = -\alpha$, lớp đó là $-\alpha - 2 + 3 = 1 - \alpha$.
3. $(2 + i)^2 = 3 + 4i$, và đại diện của nó là $0 + 1 \cdot i = i$.
4. Các lớp $0 + 2\mathbb{Z}$ và $2 + 2\mathbb{Z}$ bằng nhau. Với $b = \tfrac12$, quy tắc cho $0 + 2\mathbb{Z}$ với lớp thứ nhất và $1 + 2\mathbb{Z}$ với lớp thứ hai, và $1 \notin 2\mathbb{Z}$.
:::

::: answer chk:rquo-first
1. Phép lấy giá trị tại $0$ ánh xạ $\mathbb{Q}[x]$ lên $\mathbb{Q}$, và hạt nhân của nó là $(x)$. Vậy $\mathbb{Q}[x]/(x) \cong \mathbb{Q}$.
2. Có, vì $2^2 = 4 \equiv -1 \pmod 5$, nên chứng minh của @ex:rquo-gaussian-z5 vẫn đúng với $2$ thay cho $3$. Hạt nhân là $(2 - i)$, vì $a + bi = -b(2 - i) + (a + 2b)$ và $5 = (2 - i)(2 + i)$.
3. $x^2 - x = x(x - 1)$ triệt tiêu tại $0$ và tại $1$.
:::

::: answer chk:rquo-correspondence
1. Mỗi ước $d$ của 18 cho một iđêan $(\bar d)$: $d = 1, 2, 3, 6, 9, 18$, với $18, 9, 6, 3, 2, 1$ phần tử.
2. $(\bar 6) = (\bar 2)$ trong $\mathbb{Z}/20$, vì $\gcd(6, 20) = 2$. Nó ứng với $2\mathbb{Z}$.
3. $(\mathbb{Z}/30)/(\bar 6) \cong \mathbb{Z}/6$.
4. Một số nguyên $n = 3(c + di)$ đòi hỏi $d = 0$, nên $S \cap I = 3\mathbb{Z}$. Còn $S + I = \{a + 3di\}$ là tập các $a + bi$ với $3 \mid b$.
:::

::: answer chk:rquo-prime-maximal
1. $(4)$ không là cả hai, vì $2 \cdot 2 \in (4)$. $(7)$ là nguyên tố và tối đại. $(0)$ là nguyên tố nhưng không tối đại.
2. $\mathbb{Q}[x]/(x) \cong \mathbb{Q}$ là một trường, nên $(x)$ tối đại trong $\mathbb{Q}[x]$. Trong $\mathbb{Z}[x]$ thương là $\mathbb{Z}$, nên ở đó $(x)$ không tối đại.
3. Theo @exr:rquo-primes-zn, chúng là $(\bar 2)$ và $(\bar 3)$.
4. Có. Ánh xạ $f \mapsto \overline{f(0)}$ lên $\mathbb{F}_3$ có hạt nhân $(3, x)$, như trong @ex:rquo-zx-chain.
:::

::: answer chk:rquo-zorn
1. $(2)$, $(3)$ và $(5)$, mỗi iđêan ứng với một ước nguyên tố của $60$. Có ba iđêan.
2. Trong chứng minh rằng $a - b \in U$: hai phần tử của $U$ phải nằm trong cùng một iđêan của $\mathcal{C}$.
3. Không. Nó nằm trong $M_0$, và hàm $f(t) = t$ thuộc $M_0$ nhưng không thuộc iđêan đó, vì $f(1) = 1$. Vậy $M_0$ là một iđêan tối đại chứa nó, và $M_1$ cũng vậy.
:::

::: answer chk:rquo-adjoin
1. Các số chính phương trong $\mathbb{F}_7$ là $0, 1, 2, 4$, nên $x^2 + 1$ không có nghiệm và bất khả quy. Như trong @ex:rquo-two-steps, $\mathbb{Z}[i]/(7) \cong \mathbb{F}_7[x]/(x^2 + 1)$ là một trường.
2. $\alpha + 1 = \alpha^3$ và $\alpha^2 + \alpha = \alpha^4$, nên tích là $\alpha^7 = 1$.
3. $(3 + \sqrt 2)(3 - \sqrt 2) = 7$, nên nghịch đảo là $(3 - \sqrt 2)/7$.
4. Đa thức nhận giá trị 1 tại $0$, $1$ và $2$, nên nó bất khả quy, và trường có $3^3 = 27$ phần tử.
:::

::: answer chk:rquo-linear
1. $T^2(x, y) = T(y, 2x) = (2x, 2y)$, nên $T^2 = 2I$. Vì $T$ không phải là một bội của $I$, $m_T = x^2 - 2$. Đa thức này bất khả quy trên $\mathbb{Q}$, nên $\mathbb{Q}[T] \cong \mathbb{Q}(\sqrt 2)$ là một trường.
2. Không. $m_T = x(x - 1)$ không bất khả quy, và $T(T - I) = 0$ với $T \neq 0$ và $T \neq I$.
:::

## Bài tập

::: solution exr:rquo-tables-z2x
1. Rút gọn các hệ số modulo 2 và bỏ các bội của $x^2$: mỗi lớp chứa một $a + bx$ nào đó với $a, b \in \{0, 1\}$. Các phần tử của $(2, x^2)$ có hệ số của $1$ và của $x$ là số chẵn, nên bốn lớp này khác nhau.
2. Phép cộng là phép cộng $a$ và $b$ modulo 2, nên mỗi phần tử là phần tử đối của chính nó. Với phép nhân, $\alpha^2 = 0$, $\alpha(1 + \alpha) = \alpha$ và $(1 + \alpha)^2 = 1 + 2\alpha + \alpha^2 = 1$. Phần tử $1$ là phần tử đơn vị, và $0$ nhân với bất cứ phần tử nào cũng bằng $0$.
3. Các phần tử khả nghịch là $1$ và $1 + \alpha$. Ước của không duy nhất là $\alpha$, vì $\alpha \cdot \alpha = 0$. Các phần tử lũy linh là $0$ và $\alpha$.
4. Không đẳng cấu với cái nào. Trong $R$ có $1 + 1 = 0$, nhưng trong $\mathbb{Z}/4$ thì không. Và $R$ có một phần tử lũy linh khác không, nhưng một trường không có phần tử nào như vậy.
:::

::: solution exr:rquo-x2-plus-1
- $\mathbb{R}[x]$: tối đại, vì thương là $\mathbb{C}$ (@ex:rquo-complex).
- $\mathbb{C}[x]$: không tối đại. $x^2 + 1 = (x - i)(x + i)$, và $(\alpha - i)(\alpha + i) = 0$.
- $\mathbb{F}_2[x]$: không tối đại. $x^2 + 1 = (x + 1)^2$, và $\alpha + 1$ là một ước của không (@ex:rquo-f2-not-field).
- $\mathbb{F}_3[x]$: tối đại (@ex:rquo-f9).
- $\mathbb{F}_5[x]$: không tối đại. $x^2 + 1 = (x - 2)(x + 2)$, và $(\alpha - 2)(\alpha + 2) = 0$.
:::

::: solution exr:rquo-order-zi-3
Iđêan $(n)$ là tập các $n(c + di) = nc + ndi$. Vậy $a + bi$ và $a' + b'i$ nằm trong cùng một lớp khi và chỉ khi $n$ chia hết cả $a - a'$ lẫn $b - b'$. Thay $a$ và $b$ bằng số dư của chúng khi chia cho $n$: điều này cho một đại diện với $0 \leq a, b \leq n - 1$, và hai đại diện như vậy trong cùng một lớp thì bằng nhau. Có $n \cdot n$ đại diện như vậy. Với $n = 3$ chúng là chín điểm của ô được tô đậm.
:::

::: solution exr:rquo-zx-mod-x
1. Phép lấy giá trị tại $a$ ánh xạ $\mathbb{Z}[x]$ lên $\mathbb{Z}$. Vì $x - a$ monic, phép chia thực hiện được trên $\mathbb{Z}$: $f = q \cdot (x - a) + f(a)$. Vậy $f(a) = 0$ khi và chỉ khi $f \in (x - a)$, và định lý đẳng cấu thứ nhất cho $\mathbb{Z}[x]/(x - a) \cong \mathbb{Z}$.
2. Lớp $\alpha$ của $x$ khác không, nhưng $\alpha^2 = 0$. Các lớp là $a + b\alpha$ với $a, b \in \mathbb{Z}$, và $(a + b\alpha)^k = a^k + k a^{k-1} b \alpha$. Vậy $a + b\alpha$ lũy linh khi và chỉ khi $a = 0$. Các phần tử lũy linh là các $b\alpha$.
3. Không. $x^2 - x = x(x - 1)$, nên $\alpha(\alpha - 1) = 0$, và không nhân tử nào bằng không, vì $x^2 - x$ không chia hết một đa thức khác không bậc 1.
:::

::: solution exr:rquo-primes-zn
Theo @thm:rquo-correspondence các iđêan của $\mathbb{Z}/n$ là các $(\bar d)$ với $d \mid n$, $d \geq 1$. Theo @prop:rquo-third-isomorphism, $(\mathbb{Z}/n)/(\bar d) \cong \mathbb{Z}/d$. Theo @thm:rquo-prime-maximal, $(\bar d)$ là nguyên tố khi và chỉ khi $\mathbb{Z}/d$ là một miền nguyên, và tối đại khi và chỉ khi $\mathbb{Z}/d$ là một trường. Theo @cor:rquo-zn-field cả hai xảy ra khi và chỉ khi $d$ là số nguyên tố. Với $n = 60$ các iđêan nguyên tố là $(\bar 2)$, $(\bar 3)$ và $(\bar 5)$.
:::

::: solution exr:rquo-zi-mod-1-plus-i
Trong $\mathbb{F}_2$ ta có $1^2 = 1 = -1$, nên $\bar 1$ đóng vai trò của $i$. Với tổng thì hiển nhiên. Với tích, $\varphi$ của $(a + bi)(c + di)$ là $\overline{ac - bd + ad + bc}$, và $(a + b)(c + d) = ac + ad + bc + bd$. Hai biểu thức chênh nhau $2bd$, là số chẵn. Ánh xạ là toàn ánh, vì $\varphi(1) = \bar 1$.

Hạt nhân chứa $1 + i$. Ngược lại, cho $a + b$ chẵn. Khi đó $a - b$ cũng chẵn, chẳng hạn bằng $2k$, và
$$ a + bi = b(1 + i) + (a - b) = b(1 + i) + (1 + i)(1 - i)k . $$
Vậy hạt nhân là $(1 + i)$ và $\mathbb{Z}[i]/(1 + i) \cong \mathbb{F}_2$. Vì $\mathbb{F}_2$ là một trường, $(1 + i)$ là tối đại.
:::

::: solution exr:rquo-build-f8
1. Đa thức $x^3 + x^2 + 1$ nhận giá trị 1 tại $0$ và tại $1$, và nó có bậc 3, nên nó bất khả quy. Theo @thm:rquo-adjoin-root, $K$ là một trường có $2^3 = 8$ phần tử.
2. Với $\beta^3 = \beta^2 + 1$: $\beta^0 = 1$, $\beta$, $\beta^2$, $\beta^3 = \beta^2 + 1$, $\beta^4 = \beta^2 + \beta + 1$, $\beta^5 = \beta + 1$, $\beta^6 = \beta^2 + \beta$, và $\beta^7 = \beta^3 + \beta^2 = 1$. Bảy lũy thừa này đôi một khác nhau, nên $\beta$ có cấp 7.
3. $\gamma = \alpha^2 + 1 = \alpha^6$. Khi đó $\gamma^2 = \alpha^{12} = \alpha^5$ và $\gamma^3 = \alpha^{18} = \alpha^4$. Vậy $\gamma^3 + \gamma^2 + 1 = (\alpha^2 + \alpha) + (\alpha^2 + \alpha + 1) + 1 = 0$. Do đó phép lấy giá trị tại $\gamma$ triệt tiêu $x^3 + x^2 + 1$, và theo @prop:rquo-universal nó cho một đồng cấu từ $K$ với $\beta \mapsto \gamma$. Đồng cấu này là đơn ánh vì $K$ là một trường, và là toàn ánh vì cả hai trường đều có tám phần tử.
:::

::: solution exr:rquo-third-proof
Ánh xạ thương $\pi : R \to R/I$ là toàn ánh, nên $J/I = \pi(J)$ là một iđêan theo @prop:rquo-image-preimage. Ánh xạ thương $R \to R/J$ triệt tiêu $I$, vì $I \subseteq J$. Theo @prop:rquo-universal nó cho một đồng cấu $\psi : R/I \to R/J$ với $\psi(a + I) = a + J$. Đồng cấu này là toàn ánh. Hạt nhân của nó là tập các $a + I$ với $a \in J$, tức là $J/I$. Theo @thm:rquo-first-isomorphism, $(R/I)/(J/I) \cong R/J$, với $(a + I) + J/I \mapsto a + J$.
:::

::: solution exr:rquo-preimage-prime
1. Cho $P$ là nguyên tố trong $S$ và $Q = \varphi^{-1}(P)$. Nó là một iđêan theo @prop:rquo-image-preimage. Nó không phải là $R$, vì $\varphi(1) = 1 \notin P$. Nếu $ab \in Q$ thì $\varphi(a)\varphi(b) \in P$, nên $\varphi(a) \in P$ hoặc $\varphi(b) \in P$, tức là $a \in Q$ hoặc $b \in Q$.
2. Ánh xạ $R \to S \to S/M$ là toàn ánh, với hạt nhân $\varphi^{-1}(M)$. Vậy $R/\varphi^{-1}(M) \cong S/M$, là một trường, và $\varphi^{-1}(M)$ tối đại theo @thm:rquo-prime-maximal.
3. Phép lấy giá trị tại $i$ là một đồng cấu $\mathbb{Z}[x] \to \mathbb{Z}[i]$. Iđêan $(2 + i)$ là nguyên tố, vì $\mathbb{Z}[i]/(2 + i) \cong \mathbb{Z}/5$ là một miền nguyên. Tập đang xét là nghịch ảnh của nó.
:::

::: solution exr:rquo-prime-maximal-proof
1. $M + (a)$ là một iđêan chứa $M$ và $a \notin M$, nên nó khác $M$, và nó bằng $R$ vì $M$ tối đại. Vậy $1 = m + ra$, và $\bar r \bar a = \bar 1$ trong $R/M$. Ngoài ra $\bar 1 \neq \bar 0$, vì $M \neq R$. Vậy mỗi lớp khác không đều có nghịch đảo, và $R/M$ là một trường.
2. Vì $R/M$ là một trường, $\bar 1 \neq \bar 0$, nên $M \neq R$. Lớp $\bar a$ khác không, nên có $b$ với $\bar a \bar b = \bar 1$, tức là $ab - 1 \in M \subseteq J$. Vì $ab \in J$, ta được $1 \in J$ và $J = R$. Vậy $M$ tối đại.
:::

::: solution exr:rquo-finite-prime-maximal
1. Nếu $P$ là nguyên tố trong một vành giao hoán hữu hạn $R$ thì $R/P$ là một miền nguyên hữu hạn. Theo @exr:rng-finite-domain nó là một trường, nên $P$ tối đại.
2. $P = \{0\} \times \mathbb{Z}$ là hạt nhân của $(a, b) \mapsto a$, ánh xạ $\mathbb{Z} \times \mathbb{Z}$ lên $\mathbb{Z}$. Thương $\mathbb{Z}$ là một miền nguyên nhưng không phải là một trường, nên $P$ là nguyên tố nhưng không tối đại.
:::

::: solution exr:rquo-sum-quotient
1. $I + J$ là một iđêan chứa $I$. Ảnh của $J$ là tập các $b + I$ với $b \in J$. Vì $a + b + I = b + I$ với $a \in I$, nó cũng là tập các lớp của các phần tử của $I + J$, tức là $(I + J)/I$. Bây giờ áp dụng @prop:rquo-third-isomorphism cho $I \subseteq I + J$.
2. Lấy $I = (m)$ và $J = (n)$ trong $\mathbb{Z}$. Theo Bézout, $(m) + (n) = (\gcd(m, n))$, và phần 1 cho khẳng định.
3. Triệt tiêu $x^2 + 1$ trước cho $\mathbb{Z}[i]/(i - 2) = \mathbb{Z}[i]/(2 - i)$. Triệt tiêu $x - 2$ trước cho $\mathbb{Z}$ theo @exr:rquo-zx-mod-x, và $x^2 + 1$ đi tới $5$, nên kết quả là $\mathbb{Z}/5$. Vậy $\mathbb{Z}[i]/(2 - i) \cong \mathbb{Z}/5$. Phép liên hợp phức ánh xạ $(2 + i)$ lên $(2 - i)$, khớp với @ex:rquo-gaussian-z5.
:::

::: solution exr:rquo-2x-not-principal
Giả sử $(2, x) = (g)$. Khi đó $2 = gh$ với một $h$ nào đó. Bậc cộng lại trong $\mathbb{Z}[x]$, nên $g$ là một hằng số, và nó chia hết 2: $g \in \{\pm 1, \pm 2\}$. Nếu $g = \pm 1$ thì $(2, x) = \mathbb{Z}[x]$, nhưng $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$ không phải là vành không (@ex:rquo-zx-chain). Nếu $g = \pm 2$ thì $x = 2k$ với một $k \in \mathbb{Z}[x]$ nào đó, nhưng hệ số của $x$ ở vế phải là số chẵn. Vậy $(2, x)$ không phải là iđêan chính.
:::

::: solution exr:rquo-kronecker
1. Phép rút gọn các hệ số modulo $p$ ánh xạ $\mathbb{Z}[x]$ lên $\mathbb{F}_p[x]$ với hạt nhân $(p)$, và nó ánh xạ $(p, f)$ lên $(\bar f)$. Theo @exr:rquo-sum-quotient, $\mathbb{Z}[x]/(p, f) \cong \mathbb{F}_p[x]/(\bar f)$. Đây là một trường có $p^n$ phần tử, theo @thm:rquo-adjoin-root, nên $(p, f)$ tối đại.
2. Lặp lại @ex:rquo-two-steps với $p$ thay cho 3.
3. Với $p = 2$, $x^2 + 1 = (x + 1)^2$. Cho $p \equiv 1 \pmod 4$ và $m = (p - 1)/2$, là số chẵn. Ghép cặp $k$ với $p - k \equiv -k$ trong $(p - 1)!$:
$$ -1 \equiv (p - 1)! \equiv \prod_{k = 1}^{m} k(-k) = (-1)^m (m!)^2 = (m!)^2 \pmod p . $$
Vậy $m!$ là một nghiệm của $x^2 + 1$, nên đa thức này không bất khả quy. Cho $p \equiv 3 \pmod 4$, và giả sử $a^2 = -1$ trong $\mathbb{F}_p$. Khi đó $a^4 = 1$ và $a^2 \neq 1$, nên $a$ có cấp 4 trong $\mathbb{F}_p^{\times}$. Theo Lagrange, 4 chia hết $p - 1$, nhưng $p - 1 \equiv 2 \pmod 4$. Vậy không có nghiệm, và một đa thức bậc 2 không có nghiệm thì bất khả quy.
4. $(p)$ tối đại khi và chỉ khi $\mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1)$ là một trường, khi và chỉ khi $x^2 + 1$ bất khả quy trên $\mathbb{F}_p$, khi và chỉ khi $p \equiv 3 \pmod 4$.
:::

::: solution exr:rquo-primes-zx
1. $P \cap \mathbb{Z}$ là nghịch ảnh của $P$ qua phép nhúng $\mathbb{Z} \to \mathbb{Z}[x]$, nên nó là nguyên tố theo @exr:rquo-preimage-prime.
2. Cho $J \neq (0)$ là một iđêan và $g \in J$ là một phần tử khác không có bậc nhỏ nhất. Với $f \in J$, chia: $f = qg + r$ với $\deg r < \deg g$ hoặc $r = 0$. Khi đó $r = f - qg \in J$, nên $r = 0$ theo cách chọn $g$. Vậy $J = (g)$.
3. $P$ chứa $(p)$, nên theo @thm:rquo-correspondence nó ứng với một iđêan nguyên tố của $\mathbb{Z}[x]/(p) \cong \mathbb{F}_p[x]$. Theo phần 2 iđêan đó là $(\bar g)$ với một $\bar g$ nào đó, mà ta lấy monic hoặc bằng không. Nếu $\bar g = 0$ thì $P = (p)$. Ngược lại $\mathbb{F}_p[x]/(\bar g)$ là một miền nguyên, nên $\bar g$ bất khả quy theo @prop:rquo-irreducible-maximal. Nâng $\bar g$ thành một đa thức monic $f$ trong $\mathbb{Z}[x]$. Khi đó $P$ là nghịch ảnh của $(\bar g)$, tức là $(p, f)$. Các iđêan $(p, f)$ là tối đại theo @exr:rquo-kronecker. Iđêan $(p)$ thì không, vì $\mathbb{F}_p[x]$ không phải là một trường.
4. Cho $a$ là hệ số cao nhất của $f$, và cho $p$ là một số nguyên tố không chia hết $a$. Khi đó $\bar f$ có bậc ít nhất 1 trong $\mathbb{F}_p[x]$, nên nó không khả nghịch, và $\mathbb{Z}[x]/(p, f) \cong \mathbb{F}_p[x]/(\bar f)$ không phải là vành không. Vậy $(p, f)$ là iđêan thực sự. Nó chứa $P = (f)$, và nó lớn hơn, vì $p \notin P$ do $P \cap \mathbb{Z} = (0)$. Vậy $P$ không tối đại.
:::

::: solution exr:rquo-compute-tables
Với `fpoly`, `NewQuotient(f)` dựng vành, `Tables` cho hai bảng, và `IsField` kiểm tra xem mọi phần tử khác không có nghịch đảo hay không.

1. Thương theo $x^2 + 1$ là một trường với $p = 3, 7, 11$ và không phải là trường với $p = 2, 5, 13$. Đây là các số nguyên tố với $p \equiv 3 \pmod 4$, như @exr:rquo-kronecker chứng minh.
2. Chỉ $x^3 + x + 1$ và $x^3 + x^2 + 1$ cho trường. Sáu đa thức còn lại có $0$ hoặc $1$ là nghiệm.
:::
