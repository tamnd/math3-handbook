---
title: Lời giải
source: content/A4-rings/03-domains-fractions/solutions.md
source_hash: "9dd0ad80"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:idom-domains
1. $\mathbb{Z}/9$ không là miền nguyên, vì $3 \cdot 3 = 0$. $\mathbb{Z}/11$ là miền nguyên, vì $11$ là số nguyên tố. Trong $\mathbb{Z}[x]/(x^2)$, lớp $\alpha$ của $x$ khác không, nhưng $\alpha \cdot \alpha = 0$. Trong $\mathbb{Q} \times \mathbb{Q}$, $(1, 0)(0, 1) = (0, 0)$. Vậy chỉ có $\mathbb{Z}/11$ là miền nguyên.
2. Lấy $c = 4$, $a = 0$ và $b = 3$. Khi đó $ac = 0$ và $bc = 12 = 0$.
3. Các giá trị $4x$ với $x = 1, 2, 3$ là $4, 8, 1$. Vậy $4^{-1} = 3$.
4. $x^2 + x = x(x + 1)$ bằng $0$ tại $x = 0, 2, 3, 5$. Đây là bốn nghiệm của một đa thức bậc $2$, nhưng $\mathbb{Z}/6$ không là miền nguyên, nên @prop:idom-roots không áp dụng được.
:::

::: answer chk:idom-quadratic
1. $(2 + \sqrt 3)(5 - 2\sqrt 3) = 10 - 4\sqrt 3 + 5\sqrt 3 - 6 = 4 + \sqrt 3$. Các chuẩn là $4 - 3 = 1$, $25 - 12 = 13$ và $16 - 3 = 13$, và $1 \cdot 13 = 13$.
2. Ta cần $a^2 + 5b^2 = 9$. Khi đó $b = 0$ và $a = \pm 3$, hoặc $b = \pm 1$ và $a = \pm 2$. Các phần tử là $\pm 3$ và $\pm 2 \pm \sqrt{-5}$, tất cả sáu phần tử.
3. $N(3 + 2\sqrt 2) = 9 - 8 = 1$, nên nghịch đảo là liên hợp $3 - 2\sqrt 2$. Vì $(1 + \sqrt 2)^2 = 3 + 2\sqrt 2$, nghịch đảo là $(1 + \sqrt 2)^{-2}$.
4. Không. Nếu $3 = (1 + \sqrt{-5})y$ thì $9 = 6N(y)$, nhưng $6$ không chia hết $9$.
:::

::: answer chk:idom-characteristic
1. Các đặc số là $3$, $6$ và $3$. Với vành cuối, $3 \cdot 1$ nằm trong iđêan $(3)$, nhưng $1$ và $2$ thì không, vì $1/3$ và $2/3$ không là số nguyên Gauss.
2. Không, vì $10$ không là số nguyên tố (@thm:idom-characteristic). Vì $10a = 0$ nên $25a = 5a + 2 \cdot 10a = 5a$.
3. Không có miền nguyên nào có $15$ phần tử, vì $15$ không là lũy thừa của một số nguyên tố (@cor:idom-finite-domain-size). Có một miền nguyên có $49$ phần tử: các số chính phương trong $\mathbb{F}_7$ là $0, 1, 2, 4$, nên $x^2 - 3$ không có nghiệm trong $\mathbb{F}_7$, và $\mathbb{F}_7[x]/(x^2 - 3)$ là một trường.
:::

::: answer chk:idom-frobenius
1. $(a + b)^3 = a^3 + b^3$ theo @eq:idom-freshman. Trong đặc số $2$, $(a + b)^4 = \big((a + b)^2\big)^2 = (a^2 + b^2)^2 = a^4 + b^4$.
2. $3^{13} \equiv 3 \pmod{13}$ theo @cor:idom-fermat. Vì $2^3 = 8 \equiv 1 \pmod 7$, ta được $2^{100} = (2^3)^{33} \cdot 2 \equiv 2 \pmod 7$.
3. $\operatorname{Fr}(2 + \alpha) = 2 - \alpha = 2 + 2\alpha$. Vì $\operatorname{Fr}^2$ là ánh xạ đồng nhất, $(1 + \alpha)^9 = \operatorname{Fr}^2(1 + \alpha) = 1 + \alpha$.
4. Ánh xạ $x \mapsto x^2$ thì không, vì $(1 + 1)^2 = 4$ nhưng $1^2 + 1^2 = 2$. Ánh xạ $x \mapsto x^3$ là ánh xạ đồng nhất của $\mathbb{Z}/6$, vì $x^3 - x = (x - 1)x(x + 1)$ là tích của ba số nguyên liên tiếp, nên là bội của $6$. Vậy nó là một đồng cấu vành, dù $6$ không là số nguyên tố.
:::

::: answer chk:idom-fractions
1. Cặp $(a, b)$ có quan hệ với $(1, 3)$ khi $3a = b$. Điều này đúng với $(2, 6)$, $(-1, -3)$ và $(5, 15)$, nhưng không đúng với $(3, 1)$.
2. $\dfrac{1}{x} + \dfrac{1}{x + 1} = \dfrac{2x + 1}{x^2 + x}$, và $\dfrac{x}{x + 1} \cdot \dfrac{x + 1}{x^2} = \dfrac{x(x + 1)}{x^2(x + 1)} = \dfrac{1}{x}$.
3. $\dfrac{2 + i}{1 + i} = \dfrac{(2 + i)(1 - i)}{2} = \dfrac32 - \dfrac12 i$, và $\dfrac{1}{1 + \sqrt 2} = \dfrac{1 - \sqrt 2}{-1} = -1 + \sqrt 2$.
:::

::: answer chk:idom-universal
1. Có. Một đa thức $f \neq 0$ nằm trong hạt nhân sẽ nhận $\pi$ làm nghiệm. Vậy $\Phi$ tồn tại, và nó biến $(x^2 + 1)/(x - 3)$ thành $(\pi^2 + 1)/(\pi - 3)$.
2. Ánh xạ này không là đơn ánh: nó biến $x - 2 \neq 0$ thành $0$. Một mở rộng sẽ phải biến $1/(x - 2)$ thành một nghịch đảo của $0$.
3. Trường $\mathbb{Q}(\sqrt{-5})$ gồm các số $r + s\sqrt{-5}$ với $r$ và $s$ hữu tỉ, theo @cor:idom-smallest-field và phép tính trong @sec:idom-fractions.
:::

::: answer chk:idom-localization
1. Các lũy thừa của $3$, tập $\{1\} \cup 2\mathbb{Z}$ và các số nguyên lẻ là các tập nhân. Tập thứ hai chứa $0$, nên nó không cho vành các thương nào. Tập $\{1, 2, 3\}$ không là tập nhân, vì $2 \cdot 2 = 4$ không nằm trong nó.
2. Phân số đã tối giản, và $3 \mid 21$, nên nó không nằm trong $\mathbb{Z}_{(3)}$. Nó nằm trong $\mathbb{Z}_{(5)}$, vì $5 \nmid 21$. Nó không là phần tử khả nghịch ở đó, vì $5 \mid 10$ (@prop:idom-local).
3. $\tfrac{18}{5} = 3^2 \cdot \tfrac25$, với $k = 2$ và phần tử khả nghịch $\tfrac25$.
:::

## Bài tập

::: solution exr:idom-is-domain
1. $\mathbb{Z}/15$ không là miền nguyên, vì $3 \cdot 5 = 0$. $\mathbb{Z}/13$ là miền nguyên theo @prop:idom-zn-domain.
2. Không là miền nguyên: các hằng số $2$ và $2$ khác không, và $2 \cdot 2 = 0$.
3. Không là miền nguyên: $(1, 0)(0, 1) = (0, 0)$.
4. Là miền nguyên. Tập này chứa $1$, và $(a + 2bi)(c + 2ei) = (ac - 4be) + 2(ae + bc)i$, nên nó là một vành con của trường $\mathbb{C}$. Một vành con của một trường không có ước của không.
5. Không là miền nguyên: tích của hai ma trận đường chéo với các phần tử $1, 0$ và $0, 1$ bằng $0$.
:::

::: solution exr:idom-char-product
1. Trong $\mathbb{Z}/4 \times \mathbb{Z}/6$, $n(1, 1) = (0, 0)$ khi và chỉ khi $4 \mid n$ và $6 \mid n$, nên đặc số là $12$. Tương tự, $\mathbb{Z}/5 \times \mathbb{Z}/5$ có đặc số $5$. Trong $\mathbb{Z} \times \mathbb{Z}/2$, $n \cdot 1 \neq 0$ trong $\mathbb{Z}$ với $n \neq 0$, nên đặc số là $0$.
2. Hạt nhân của $\mathbb{Z} \to R$ là $m\mathbb{Z}$, nên $k \cdot 1_R = 0$ khi và chỉ khi $m \mid k$. Vậy $k(1_R, 1_S) = 0$ khi và chỉ khi $m \mid k$ và $n \mid k$. Số $k > 0$ nhỏ nhất như vậy là $\operatorname{lcm}(m, n)$.
3. Không vành nào cả, vì $(1, 0)(0, 1) = 0$ trong mỗi tích của hai vành khác không.
:::

::: solution exr:idom-units-sqrt-minus-two
Ở đây $N(a + b\sqrt{-2}) = a^2 + 2b^2$.

1. Chuẩn $1$ đòi hỏi $b = 0$ và $a = \pm 1$. Các phần tử khả nghịch là $\pm 1$.
2. Chuẩn $2$ cho $\pm \sqrt{-2}$. Chuẩn $3$ cho $\pm 1 \pm \sqrt{-2}$. Chuẩn $6$ đòi hỏi $b = \pm 1$ và $a^2 = 4$, nên nó cho $\pm 2 \pm \sqrt{-2}$.
3. $\sqrt{-2}\,(1 - \sqrt{-2}) = \sqrt{-2} - (-2) = 2 + \sqrt{-2}$. Tương tự, $2 - \sqrt{-2} = -\sqrt{-2}\,(1 + \sqrt{-2})$. Ngoài ra $2 = -(\sqrt{-2})^2$ và $3 = (1 + \sqrt{-2})(1 - \sqrt{-2})$. Vậy cả hai cách phân tích $6$ đều tách thành cùng bốn nhân tử $\sqrt{-2}$, $\sqrt{-2}$, $1 + \sqrt{-2}$ và $1 - \sqrt{-2}$, sai khác phần tử khả nghịch $-1$. Trong $\mathbb{Z}[\sqrt{-5}]$ không phần tử nào có chuẩn $2$ hay $3$. Vậy $2$, $3$ và $1 \pm \sqrt{-5}$, với các chuẩn $4$, $9$ và $6$, không tách được thành các nhân tử nhỏ hơn, và hai cách phân tích $6$ vẫn khác nhau.
:::

::: solution exr:idom-norm-mult
1. Vế trái là $a^2c^2 - da^2e^2 - db^2c^2 + d^2b^2e^2$. Vế phải là
$$ a^2c^2 + 2dabce + d^2b^2e^2 - d(a^2e^2 + 2abce + b^2c^2) , $$
và các số hạng $\pm 2dabce$ triệt tiêu nhau. Hai vế bằng nhau.
2. $(1 + 2i)(2 + 3i) = -4 + 7i$ và $(1 + 2i)(2 - 3i) = 8 + i$. Cả hai có chuẩn $5 \cdot 13 = 65$. Vậy $65 = 4^2 + 7^2 = 8^2 + 1^2$.
3. $(3 + \sqrt 2)^2 = 11 + 6\sqrt 2$ có chuẩn $7 \cdot 7 = 49$. Vậy $u = 11$ và $v = 6$: $121 - 72 = 49$.
:::

::: solution exr:idom-sqrt3-units
1. $N(2 + \sqrt 3) = 4 - 3 = 1$, nên $2 + \sqrt 3$ là phần tử khả nghịch với nghịch đảo $2 - \sqrt 3$. Vì $2 + \sqrt 3 > 1$, các lũy thừa của nó tăng dần, nên chúng là các phần tử khả nghịch đôi một khác nhau.
2. $a^2 - 3b^2 \equiv a^2 \pmod 3$, và các bình phương modulo $3$ là $0$ và $1$. Vì $-1 \equiv 2 \pmod 3$, không phần tử nào có chuẩn $-1$.
3. Đặt $\varepsilon = 2 + \sqrt 3$. Cho $v = a + b\sqrt 3$ là một phần tử khả nghịch với $v > 1$. Theo câu 2, $v\bar v = 1$, nên $0 < \bar v < 1$. Như trong @prop:idom-sqrt2-units, $2a = v + \bar v > 0$ và $2b\sqrt 3 = v - \bar v > 0$. Vậy $a, b \geq 1$, và $a^2 = 1 + 3b^2 \geq 4$ cho $a \geq 2$. Vậy $v \geq 2 + \sqrt 3 = \varepsilon$. Phần thứ hai của chứng minh @prop:idom-sqrt2-units giờ áp dụng nguyên văn: mọi phần tử khả nghịch đều có dạng $\pm \varepsilon^n$.
:::

::: solution exr:idom-finite-char
1. Cấp $m$ của $1$ trong nhóm $(R, +)$ là số $m > 0$ nhỏ nhất với $m \cdot 1 = 0$, nên $m = \operatorname{char} R$. Theo định lý Lagrange, $m$ chia hết $n$.
2. Cho $q$ là một số nguyên tố chia hết $n$. Theo @thm:act-cauchy, có $a \neq 0$ trong $R$ với $q \cdot a = 0$. Khi đó $(q \cdot 1)a = 0$ với $a \neq 0$, nên $q \cdot 1 = 0$, vì $R$ là miền nguyên. Vậy $p \mid q$, và $q = p$. Mọi ước nguyên tố của $n$ đều là $p$, nên $n$ là một lũy thừa của $p$.
3. $\mathbb{Z}/6 \times \mathbb{Z}/2$ có $12$ phần tử và đặc số $\operatorname{lcm}(6, 2) = 6$, theo @exr:idom-char-product.
:::

::: solution exr:idom-frac-gaussian
1. Tập $\mathbb{Q}(i)$ chứa $0$ và $1$, và đóng với phép cộng, phép lấy số đối và phép nhân. Với $r + si \neq 0$, nghịch đảo $(r - si)/(r^2 + s^2)$ nằm trong $\mathbb{Q}(i)$. Vậy nó là một trường con của $\mathbb{C}$. Cho $m \geq 1$ là một mẫu số chung của $r$ và $s$. Khi đó $r + si = (a + bi)/m$ với $a$ và $b$ nguyên. Phép nhúng $\mathbb{Z}[i] \to \mathbb{Q}(i)$ là đơn ánh, nên $\Phi$ tồn tại và là đơn ánh. Nó biến $x/y$ thành số phức $x/y$, nên nó là toàn ánh.
2. $\dfrac{3 + 4i}{1 - 2i} = \dfrac{(3 + 4i)(1 + 2i)}{5} = \dfrac{-5 + 10i}{5} = -1 + 2i$. Vậy $1 - 2i$ chia hết $3 + 4i$, với $3 + 4i = (1 - 2i)(-1 + 2i)$. Ngoài ra $\dfrac{2 + i}{1 + i} = \dfrac32 - \dfrac12 i$ không là số nguyên Gauss, nên $1 + i$ không chia hết $2 + i$. Các chuẩn cũng cho thấy điều này: $2 \nmid 5$.
:::

::: solution exr:idom-frac-x2
1. $R$ chứa $1$. Tổng và số đối của các đa thức chẵn là đa thức chẵn, và $x^{2i}x^{2j} = x^{2(i + j)}$. Vậy $R$ là một vành con của miền nguyên $F[x]$, nên là một miền nguyên.
2. Giả sử $x = f/g$ với $f, g \in R$ và $g \neq 0$. Khi đó $f = xg \neq 0$. Nhưng $\deg f$ chẵn còn $\deg(xg) = 1 + \deg g$ lẻ. Điều này không thể xảy ra.
3. Nếu $h = f/g$ với $f, g \in R$ thì $h(-x) = f(-x)/g(-x) = f/g = h$. Ngược lại, cho $h = f/g$ với $h(-x) = h(x)$. Đặt $G = g(x)g(-x)$ và $H = f(x)g(-x)$. Khi đó $G \neq 0$, $h = H/G$, và $G(-x) = G(x)$. Ngoài ra $H = hG$, nên $H(-x) = h(-x)G(-x) = H(x)$. Một đa thức với $P(-x) = P(x)$ có $c = -c$ với mọi hệ số $c$ của một lũy thừa lẻ. Vì $2 \neq 0$ trong $F$, $c = 0$. Vậy $G$ và $H$ nằm trong $R$, và $h \in L$.

Trong đặc số $2$, mọi $h$ đều có $h(-x) = h(x)$, nhưng $x \notin L$. Vậy điều kiện đặt lên $F$ là cần thiết.
:::

::: solution exr:idom-zp-ideals
1. Cho $I \neq (0)$ là một iđêan. Theo @eq:idom-zp-form, mỗi phần tử khác không của $I$ có dạng $p^k u$ với $u$ khả nghịch. Lấy một phần tử như vậy với $k$ nhỏ nhất. Khi đó $p^k = (p^k u)u^{-1} \in I$, nên $p^k\mathbb{Z}_{(p)} \subseteq I$. Mọi phần tử khác không $p^j v$ của $I$ có $j \geq k$, nên nó bằng $p^k \cdot p^{j - k}v$. Vậy $I = p^k\mathbb{Z}_{(p)}$. Số $k$ là duy nhất: với $l > k$, $p^k = p^l c$ cho $c = 1/p^{l - k}$, và số này không nằm trong $\mathbb{Z}_{(p)}$.
2. Mỗi iđêan là $(0)$ hoặc $(p^k)$, nên là iđêan chính. Với $k \leq l$, $(p^l) \subseteq (p^k)$, nên hai iđêan bất kỳ luôn so sánh được với nhau.
3. Ánh xạ $\mathbb{Z}$ vào vành thương bằng $n \mapsto n + M$, với $M = p\mathbb{Z}_{(p)}$. Ánh xạ này là toàn ánh. Với $a/b$ mà $p \nmid b$, lấy $c$ với $bc \equiv 1 \pmod p$. Khi đó $a/b - ac = a(1 - bc)/b$ nằm trong $M$. Hạt nhân là tập các $n$ với $n \in M$, tức là $p\mathbb{Z}$. Theo @thm:rquo-first-isomorphism, vành thương là một bản sao của $\mathbb{Z}/p$, một trường có $p$ phần tử.
:::

::: solution exr:idom-universal-localization
1. Nếu $\Phi$ tồn tại thì $\Phi(a/s)\varphi(s) = \Phi(a/s)\Phi(s/1) = \Phi(a/1) = \varphi(a)$, nên $\Phi(a/s) = \varphi(a)\varphi(s)^{-1}$. Điều này chứng minh tính duy nhất. Để chứng minh sự tồn tại, ta lấy công thức này làm định nghĩa. Nếu $a/s = b/t$ thì $at = bs$, nên $\varphi(a)\varphi(t) = \varphi(b)\varphi(s)$. Nhân với $\varphi(s)^{-1}\varphi(t)^{-1}$ để được cùng một giá trị. Chứng minh rằng $\Phi$ bảo toàn tổng và tích là phép tính trong chứng minh @thm:idom-universal, với $\varphi(s)^{-1}$ thay cho $\varphi(b)^{-1}$.
2. Với $S = R \setminus \{0\}$, $S^{-1}R = \operatorname{Frac} R$. Khi $T$ là một trường và $\varphi$ là đơn ánh, mỗi $\varphi(s)$ với $s \neq 0$ là một phần tử khác không của $T$, nên khả nghịch.
3. Đồng cấu duy nhất $\mathbb{Z} \to \mathbb{Z}/5$ là $n \mapsto \bar n$ (@prop:rng-from-z). Vì $\bar 2$ có nghịch đảo $\bar 3$, câu 1 cho đúng một đồng cấu, $m/2^k \mapsto \overline{m \cdot 3^k}$. Một đồng cấu $\Phi : \mathbb{Z}[\tfrac12] \to \mathbb{Z}/4$ sẽ cho $\Phi(\tfrac12) \cdot \bar 2 = \bar 1$. Nhưng $\bar 2 \cdot y$ bằng $\bar 0$ hoặc $\bar 2$ với mọi $y$.
:::

::: solution exr:idom-frobenius-onto
1. Theo @prop:idom-frobenius-hom, $\operatorname{Fr}$ là đơn ánh. Một đơn ánh từ một tập hữu hạn vào chính nó là toàn ánh. Vậy mỗi $y$ trong $F$ bằng $x^p$ với đúng một $x$. Trong $\mathbb{F}_9$, $\operatorname{Fr}(a + b\alpha) = a - b\alpha$ bằng $\alpha$ khi $a = 0$ và $b = -1 = 2$. Vậy căn bậc ba của $\alpha$ là $2\alpha$. Kiểm tra: $(2\alpha)^3 = 8\alpha^3 = 2 \cdot (-\alpha) = \alpha$.
2. Giả sử $x = (f/g)^p$ với $f, g \in \mathbb{F}_p[x]$ và $g \neq 0$. Khi đó $f^p = xg^p$. Bậc của vế trái là $p \deg f$, một bội của $p$. Bậc của vế phải là $1 + p\deg g$, chia cho $p$ dư $1$. Điều này không thể xảy ra.
3. $\operatorname{Fr}$ là một đồng cấu vành từ một trường, nên nó là đơn ánh (@prop:rng-hom-from-field). Theo câu 2, $x$ không nằm trong ảnh của nó.
:::

::: solution exr:idom-finite-ideals
1. Các iđêan $(a) \supseteq (a^2) \supseteq (a^3) \supseteq \cdots$ không thể đôi một khác nhau. Vậy $(a^n) = (a^m)$ với một cặp $n < m$ nào đó. Khi đó $(a^{n+1})$ nằm giữa hai iđêan này, nên $(a^n) = (a^{n+1})$.
2. $a^n \in (a^{n+1})$, nên $a^n = ra^{n+1}$ với một $r$ nào đó. Khi đó $a^n(1 - ra) = 0$. Vì $a^n \neq 0$ trong một miền nguyên, $ra = 1$. Vậy mọi phần tử khác không đều khả nghịch, và $R$ là một trường.
3. $\mathbb{Z}/4$ có ba iđêan $(0)$, $(2)$ và $\mathbb{Z}/4$, và $2$ không khả nghịch. Nó không là miền nguyên, đúng như câu 2 đòi hỏi.
:::

::: solution exr:idom-subrings-q
1. Theo @thm:bezout, có các số nguyên $u$ và $v$ với $ua + vb = 1$. Khi đó $1/b = u \cdot (a/b) + v$, và số này nằm trong $A$.
2. $S$ chứa $1$, và tích của hai tích các số nguyên tố trong $P$ vẫn là một tích như vậy. Vậy $S$ là một tập nhân, và $0 \notin S$. Nếu $s = p_1 \cdots p_r$ với mỗi $p_j \in P$ thì $1/s = (1/p_1) \cdots (1/p_r) \in A$, nên $a/s \in A$. Ngược lại, cho $a/b \in A$ ở dạng tối giản với $b > 0$. Theo câu 1, $1/b \in A$. Với mỗi số nguyên tố $p \mid b$, $1/p = (b/p) \cdot (1/b) \in A$, nên $p \in P$. Vậy $b \in S$ và $a/b \in S^{-1}\mathbb{Z}$.
3. Mỗi tập $P$ các số nguyên tố cho vành $S^{-1}\mathbb{Z}$, và tập các số nguyên tố của vành này lại là $P$. Thật vậy, nếu $1/q = a/s$ với $s \in S$ thì $s = qa$, nên số nguyên tố $q$ chia hết $s$, và $q \in P$ theo @thm:euclid-lemma. Vậy $A \mapsto P$ là một song ánh. Tập rỗng cho $\mathbb{Z}$, tập mọi số nguyên tố cho $\mathbb{Q}$, và tập mọi số nguyên tố khác $3$ cho $\mathbb{Z}_{(3)}$.
:::

::: solution exr:idom-gauss-fermat
1. Quy nạp theo $k$. Trường hợp $k = 1$ là hiển nhiên. Với $k \geq 2$, @eq:idom-freshman với $a = a_1 + \dots + a_{k-1}$ và $b = a_k$ cho $(a_1 + \dots + a_k)^p = (a_1 + \dots + a_{k-1})^p + a_k^p$. Sau đó áp dụng giả thiết quy nạp.
2. Làm việc trong $\mathbb{Z}/p$. Với $a$ số hạng, $\bar a = \bar 1 + \dots + \bar 1$, nên $\bar a^p = \bar 1^p + \dots + \bar 1^p = \bar a$ theo câu 1.
3. Cho $c = p!/(e_1! \cdots e_k!)$ với $e_1 + \dots + e_k = p$ và mỗi $e_j < p$. Khi đó $c \cdot e_1! \cdots e_k! = p!$, và $p$ chia hết $p!$. Mỗi $e_j!$ là tích của các số nguyên dương nhỏ hơn $p$, nên $p$ không chia hết nó, theo @thm:euclid-lemma. Vậy $p \mid c$. Gauss suy ra câu 1 từ điều này, không cần đến phép quy nạp của chúng ta [@gauss1801, Art. 51].
4. Có $a^p$ xâu, và $a$ xâu trong số đó chỉ dùng một chữ cái. Phép dịch vòng $\sigma$ chuyển chữ cái cuối lên đầu, và $\sigma^p$ là ánh xạ đồng nhất. Vậy nhóm $\langle \sigma \rangle$ có cấp $1$ hoặc $p$, và mỗi quỹ đạo có $1$ hoặc $p$ phần tử. Một xâu được $\sigma$ giữ cố định có mọi chữ cái bằng nhau. Vậy $a^p - a$ xâu còn lại chia thành các quỹ đạo $p$ phần tử, và $p \mid a^p - a$.
:::

::: solution exr:idom-pell
1. Một phần tử có chuẩn $1$ là khả nghịch theo @prop:idom-units-norm, và $x^2 - dy^2 = 1$ nói đúng rằng $N(x + y\sqrt d) = 1$. Theo @prop:idom-norm-multiplicative, $N$ là một đồng cấu từ nhóm các phần tử khả nghịch vào $\{1, -1\}$. Hạt nhân của nó, tức là các phần tử khả nghịch có chuẩn $1$, là một nhóm con có chỉ số $1$ hoặc $2$.
2. Một trong các số $\pm u$, $\pm u^{-1}$ lớn hơn $1$, nên có phần tử khả nghịch lớn hơn $1$. Như trong @prop:idom-sqrt2-units, một phần tử khả nghịch $a + b\sqrt d > 1$ có $a, b \geq 1$. Chỉ có hữu hạn phần tử như vậy nằm dưới một phần tử khả nghịch cho trước. Vậy có một phần tử khả nghịch nhỏ nhất $\varepsilon > 1$. Phần thứ hai của chứng minh @prop:idom-sqrt2-units cho các phần tử khả nghịch $\pm \varepsilon^n$.
3. Các phần tử khả nghịch lớn hơn $1$ có $a = \sqrt{db^2 \pm 1}$, nên $b$ càng lớn thì phần tử khả nghịch càng lớn. Vậy $\varepsilon$ ứng với $b \geq 1$ nhỏ nhất sao cho $7b^2 + 1$ hoặc $7b^2 - 1$ là số chính phương. Với $b = 1, 2$ ta được $8, 6, 29, 27$, và không số nào là số chính phương. Với $b = 3$, $7 \cdot 9 + 1 = 64 = 8^2$. Vậy $\varepsilon = 8 + 3\sqrt 7$, có chuẩn $1$. Vì $a^2 - 7b^2 \equiv a^2 \pmod 7$ và các bình phương modulo $7$ là $0, 1, 2, 4$, không phần tử nào có chuẩn $-1 \equiv 6$.
4. $29718^2 = 883159524$ và $61 \cdot 3805^2 = 61 \cdot 14478025 = 883159525$, nên $N(\varepsilon) = -1$. Khi đó $N(\varepsilon^n) = (-1)^n$, nên các phần tử khả nghịch có chuẩn $1$ và lớn hơn $1$ là các $\varepsilon^{2m}$ với $m \geq 1$. Phần tử nhỏ nhất là
$$ \varepsilon^2 = 1766319049 + 226153980\sqrt{61} , $$
nên $x = 1766319049$ và $y = 226153980$.
:::

::: solution exr:idom-units-compute
1. `FundamentalUnit(100000)` cho $\varepsilon = 1 + \sqrt 2$, $2 + \sqrt 3$, $2 + \sqrt 5$, $5 + 2\sqrt 6$, $8 + 3\sqrt 7$ và $18 + 5\sqrt{13}$. `Units(100000)` trả về lần lượt $58$, $38$, $38$, $22$, $18$ và $14$ phần tử khả nghịch. Với mỗi phần tử khả nghịch $u$, chia liên tiếp cho $\varepsilon$ hoặc cho $\bar\varepsilon$ bằng `Div` sẽ đến $\pm 1$, nên $u = \pm \varepsilon^n$.
2. Các chuẩn của $\varepsilon$ là $-1$, $1$, $-1$, $1$, $1$ và $-1$. Vậy với $d = 2, 5, 13$ có phần tử khả nghịch chuẩn $-1$, còn với $d = 3, 6, 7$ thì không.
3. `Factorizations` cho
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}), \qquad 9 = 3 \cdot 3 = (2 + \sqrt{-5})(2 - \sqrt{-5}), $$
$$ 14 = 2 \cdot 7 = (3 + \sqrt{-5})(3 - \sqrt{-5}), \qquad 21 = 3 \cdot 7 = (4 + \sqrt{-5})(4 - \sqrt{-5}) = (1 + 2\sqrt{-5})(1 - 2\sqrt{-5}) . $$
Cả bốn số đều có nhiều hơn một cách phân tích, và $21$ có ba cách.
:::
