---
title: "Lời giải"
source: content/T5-local-fields/06-unramified-ramified/solutions.md
source_hash: "31df6229"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lunr-opening
1. Ta có $-1 \equiv 7 \pmod 8$, nên $\sqrt{-1}$ nằm trong trường với $d = 7$. Số $-2 = 2 \cdot (-1)$ thuộc lớp của $14$, nên $\sqrt{-2}$ nằm trong trường với $d = 14$.
2. Không. Đặt $x = \sqrt7 + \sqrt3$ và $y = \sqrt7 - \sqrt3 = x - 2\sqrt3$. Khi đó $v(x) + v(y) = 2$. Nếu $v(x) \neq 1$ thì $v(y) = \min(v(x), 1)$, và tổng khác $2$. Do đó $v(x) = 1$, và $\frac x2$ là một phần tử khả nghịch.
3. Chỉ có trường $\mathbb{Q}_p(\sqrt\varepsilon)$. Lớp của $\sqrt\varepsilon$ không nằm trong $\mathbb{F}_p$. Trong hai trường còn lại, $v(\sqrt p) = \frac12$ hoặc $v(\sqrt{\varepsilon p}) = \frac12$, nên $e = 2$ và $f = 1$.
:::

::: answer chk:lunr-unramified
1. Rút gọn là $x^3 + x + 1$. Đa thức này không có nghiệm trong $\mathbb{F}_2$, nên nó bất khả quy. Mở rộng này là mở rộng không phân nhánh với trường thặng dư $\mathbb{F}_8$. Nó có bậc $3$ và có vành các số nguyên $\mathbb{Z}_2[a]$ với mỗi nghiệm $a$.
2. Các nghiệm của $\bar g(x)$ phải là nghiệm đơn. Điều này cho sự tồn tại của nghiệm nhờ phương pháp Newton, và cho thấy các nghiệm khác nhau có các lớp khác nhau.
3. Các lập phương modulo $7$ là $0, 1, 6$. Do đó $x^3 - 2$ bất khả quy modulo $7$, và mở rộng này không phân nhánh bậc $3$. Đây là mở rộng Galois, vì mở rộng $\mathbb{F}_{343}/\mathbb{F}_7$ của các trường thặng dư là mở rộng Galois.
:::

::: answer chk:lunr-local
1. Các số $n$ là cấp của $2$ modulo $7$, $11$ và $15$, lần lượt là $3$, $10$ và $4$.
2. Có. Số $2$ không phải là một bình phương modulo $5$, nên mở rộng này không phân nhánh bậc $2$. Nhóm chuẩn có chỉ số $2$ và nhóm các bình phương có chỉ số $4$. Mỗi bình phương $x^2$ là chuẩn của $x$.
3. Tự đẳng cấu $\varphi$ giữ cố định $1 + \pi$. Nhưng $(1 + \pi)^q \equiv 1 \pmod{\pi^2}$, vì $p$ là ước của các hệ số nhị thức ở giữa. Do đó $(1 + \pi)^q \neq 1 + \pi$.
:::

::: answer chk:lunr-maximal
1. Trường $L$ chứa $\sqrt{-1}$, và $L_0 = \mathbb{Q}_3(\sqrt{-1})$. Bậc của $L$ là $4$, và $e \geq 2$.
2. Trường $L = K_n$ là mở rộng Galois của $K$. Do đó $[LM : M] = [L : L \cap M]$, và số này là ước của $[L : K]$.
3. Chẳng hạn, lấy phần tử là ánh xạ đồng nhất trên $K_{2^j}$ với mọi $j$ và bằng $\varphi$ trên mọi $K_n$ với $n$ lẻ. Một lũy thừa $\varphi^i$ có tính chất thứ nhất phải thỏa mãn $2^j \mid i$ với mọi $j$, nên $i = 0$.
:::

::: answer chk:lunr-eisenstein
1. Chỉ có đa thức thứ nhất. Trong đa thức thứ hai, $v(9) = 2$, và trong đa thức thứ ba, hệ số tự do là một phần tử khả nghịch. Với đa thức thứ ba, đặt $x = y - 1$. Khi đó $(y - 1)^3 - 3(y - 1) + 1 = y^3 - 3y^2 + 3$ là một đa thức Eisenstein.
2. Định giá $v_M(a_0) = e(M/K)$ phải bằng $1$. Do đó $g(x)$ là một đa thức Eisenstein trên $M$ khi và chỉ khi $e(M/K) = 1$.
3. Từ $\Pi^3 - 2\Pi + 2 = 0$, ta được $2 = \Pi(2 - \Pi^2)$. Do đó $\frac2\Pi = 2 - \Pi^2$.
:::

::: answer chk:lunr-tame
1. Ở đây $g = \gcd(4, 2) = 2$. Có $4$ trường con, chia thành $2$ lớp, mỗi lớp gồm $2$ trường. Không trường nào là mở rộng Galois, vì mỗi trường có một trường liên hợp khác với nó.
2. Số $7$ là ước của $2^f - 1$, nên $3$ là ước của $f$.
3. Giả thiết này cho phần tử $w \in U_K$ thuộc lớp của $u$. Nếu $\ell$ lớn hơn $k$ thì lớp của $u$ không nhất thiết nằm trong $k$.
:::

::: answer chk:lunr-finite
1. Hạng tử ứng với $i = n$ trong công thức lấy số nhỏ nhất là $n - 1 + n\,v_K(n)$. Nó là hạng tử nhỏ nhất khi và chỉ khi $v_K(ia_i) > v_K(n)$ với $1 \leq i < n$. Một ví dụ là $x^n - \pi$.
2. Bậc của $\mathbb{Q}_2(i)$ là $2$, nên có $2^4 - 1 = 15$ mở rộng.
3. Với $x^3 + 3x^2 + 3$, các hạng tử là $3 \cdot 1 + 1 = 4$ và $3 \cdot 1 + 2 = 5$, nên $d(L) = 4$. Với $x^3 - 3$, chỉ còn lại hạng tử $5$, nên $d(L) = 5$.
:::

::: answer chk:lunr-cyclotomic
1. Ta có $45 = 9 \cdot 5$, nên $e = \varphi(9) = 6$. Cấp của $3$ modulo $5$ là $4$, nên $f = 4$.
2. Cấp của $2$ modulo $15$ là $4$. Do đó mỗi nghiệm sinh ra một trường bậc $4$, và $\Phi_{15}(x)$, có bậc $8$, có hai nhân tử.
3. Số $\zeta^3$ có cấp $3$, nên $1 - \zeta^3$ là một phần tử đơn trị hóa của $\mathbb{Q}_3(\zeta_3)$. Định giá là $\frac12$.
:::

::: answer chk:lunr-computing
1. Ba hạng tử có các định giá $6$, $4$ và $5$, nên $v_L = 4$. Ta có $\Pi^2 \cdot \Pi^2 = \Pi^4 = 2\Pi$.
2. Trong $\mathbb{Q}_2(\sqrt[3]2)$, trường thặng dư là $\mathbb{F}_2$, và $h(0) = 1$ và $h(1) = 3$ là các phần tử khả nghịch. Do đó mọi lớp đều bị loại, và không có nghiệm nào. Trong $\mathbb{Q}_7$, các lớp $2$ và $4$ có $h(2) = 7$ và $h(4) = 21$, với $h'(2) = 5$ và $h'(4) = 9$ là các phần tử khả nghịch. Do đó có hai nghiệm.
3. Phần còn thiếu của tổng là $\frac29$. Lớp có $d(L) = 5$ đóng góp $\frac19$, nên còn lại $\frac19$. Phần này ứng với một trường cyclic với $d(L) = 4$. Các tổng khác có thể có, là $1$ và $\frac13$, đều quá lớn.
:::

## Bài tập

::: solution exr:lunr-zeta-eight
Khi $p = 2$, mở rộng này phân nhánh hoàn toàn với $e = 4$ và $f = 1$ (@thm:lunr-cyclotomic). Khi $p$ lẻ, ta có $e = 1$, và $f$ là cấp của $p$ modulo $8$: ta có $3^2 \equiv 7^2 \equiv 1$, nên $f = 2$ khi $p = 3$ và khi $p = 7$. Khi $p = 17 \equiv 1$, ta có $f = 1$, nên $\zeta_8 \in \mathbb{Q}_{17}$.
:::

::: solution exr:lunr-sqrt-three
Vết là $6$ và chuẩn là $9 - 3 = 6$. Do đó $3 + \sqrt3$ là một nghiệm của đa thức Eisenstein $x^2 - 6x + 6$, và nó là một phần tử đơn trị hóa theo @thm:lunr-eisenstein. Ta có $(3 + \sqrt3)^2 = 12 + 6\sqrt3 = 6(2 + \sqrt3)$. Do đó $u = \frac1{3(2 + \sqrt3)} = \frac{2 - \sqrt3}3$. Chuẩn của $2 - \sqrt3$ là $1$, nên $u$ là một phần tử khả nghịch.
:::

::: solution exr:lunr-seven
Các bình phương khác không modulo $7$ là $1, 2, 4$.

- Các phần tử khả nghịch $-1 \equiv 6$, $3$ và $5$ không phải là bình phương. Cả ba trường này đều là mở rộng bậc hai không phân nhánh.
- Số $50 \equiv 1$ là một bình phương, và $98 = 2 \cdot 7^2$ là một bình phương vì $2$ là một bình phương. Hai trường này đều bằng $\mathbb{Q}_7$.
- Các số $7$ và $14$ có định giá lẻ, nên hai trường này phân nhánh. Thương $2$ là một bình phương trong $\mathbb{Q}_7$, nên hai trường này bằng nhau.
:::

::: solution exr:lunr-five
Số $1$ là một bình phương, và $2$ không phải là một bình phương modulo $5$. Do đó $d = 2$. Căn của đơn vị là $\zeta = \frac{-1 + \sqrt{-3}}2$. Ta có $-\frac32 \equiv 1 \pmod 5$, nên $-3 = 2c^2$ với $c \in \mathbb{Z}_5$, $c \equiv 1 \pmod 5$. Modulo $25$, nghịch đảo của $2$ là $13$, nên $c^2 \equiv -39 \equiv 11$. Với $c = 1 + 5s$, ta được $1 + 10s \equiv 11$, nên $s = 1$ và $c \equiv 6$. Khi đó $\zeta = a + b\sqrt2$ với $a = -\frac12 \equiv 12$ và $b = \frac c2 \equiv 3 \pmod{25}$.

Kiểm tra: đẳng thức $\zeta^2 + \zeta + 1 = 0$ đòi hỏi $a^2 + 2b^2 + a + 1 \equiv 144 + 18 + 12 + 1 = 175 \equiv 0 \pmod{25}$.
:::

::: solution exr:lunr-zeta-twelve
Theo @cor:lunr-cyclotomic:

- khi $p = 2$: $12 = 4 \cdot 3$, $e = \varphi(4) = 2$, và $f = 2$ là cấp của $2$ modulo $3$;
- khi $p = 3$: $12 = 3 \cdot 4$, $e = \varphi(3) = 2$, và $f = 2$ là cấp của $3$ modulo $4$;
- khi $p = 5$: $e = 1$, và $5^2 \equiv 1 \pmod{12}$ cho $f = 2$.

Do đó trên $\mathbb{Q}_5$ có hai nhân tử bậc $2$. Lấy $c \in \mathbb{Z}_5$ với $c^2 = -1$. Khi đó
$$ (x^2 - cx - 1)(x^2 + cx - 1) = (x^2 - 1)^2 - c^2x^2 = x^4 - x^2 + 1 . $$
:::

::: solution exr:lunr-cyclotomic-norm
1. Đặt $N = p^{n - m}$. Theo @thm:lunr-cyclotomic, trường $\mathbb{Q}_p(\zeta)$ có bậc $N$ trên $F = \mathbb{Q}_p(\zeta_{p^m})$. Đa thức $x^N - \zeta^N$ có các hệ số trong $F$, vì $\zeta^N$ có cấp $p^m$, và nó có nghiệm $\zeta$. Do đó nó là đa thức tối tiểu của $\zeta$ trên $F$. Chuẩn của $1 - \zeta$ là giá trị của đa thức này tại $1$, tức là $1 - \zeta^N$.
2. Đặt $m = p^sm'$ với $p \nmid m'$. Khi đó $m' > 1$, vì $m$ có một ước nguyên tố khác $p$. Số $1 - \zeta$ nằm trong vành các số nguyên. Nếu nó không phải là phần tử khả nghịch thì lớp của $\zeta$ là $1$. Do đó lớp của $\zeta^{p^s}$ cũng là $1$. Nhưng $\zeta^{p^s}$ có cấp $m' > 1$, nguyên tố cùng nhau với $p$, và $x^{m'} - 1$ tách được modulo $p$. Do đó các nghiệm khác nhau có các lớp khác nhau, và $\zeta^{p^s} = 1$, mâu thuẫn.
:::

::: solution exr:lunr-coprime-roles
Trường $L \cap M$ không phân nhánh trên $K$, vì nó nằm trong $M$. Theo @prop:lext-tower, bậc thặng dư của nó là ước của $f(L/K) = 1$. Do đó bậc của nó là $1$.

Với trường hợp thành, ta có $e(LM/K) \geq e(L/K) = n$ và $f(LM/K) \geq f(M/K) = r$. Do đó $[LM : K] = e(LM/K)f(LM/K) \geq nr$. Bậc của trường hợp thành không vượt quá $nr$. Do đó mọi bất đẳng thức này đều là đẳng thức. Theo các quy tắc cho tháp mở rộng, $f(LM/M) = 1$ và $e(LM/L) = 1$. Mở rộng $LM/L$ không phân nhánh theo @prop:lunr-composite, và mệnh đề này cũng cho biết mở rộng thặng dư tách được.
:::

::: solution exr:lunr-cubic-seven
Các lập phương modulo $7$ là $0, 1, -1$. Do đó $x^3 - 2$ và $x^3 - 5$ bất khả quy modulo $7$, và cả hai cho mở rộng không phân nhánh bậc $3$. Ta có $-\frac52 \equiv 1 \pmod 7$, vì $5 \equiv -2$. Do đó $-\frac52 = c^3$ với $c \in \mathbb{Z}_7$, và $\sqrt[3]5 = -c\sqrt[3]2$ với một cách chọn các căn.

Các mở rộng ứng với $7$ và $14 = 2 \cdot 7$ khác nhau: theo chứng minh của @cor:lunr-tame-count, chúng chỉ đẳng cấu nếu $2$ là một lập phương, và điều này sai.

Có một mở rộng không phân nhánh, và có $e = 3$ mở rộng phân nhánh hoàn toàn. Tổng cộng là $4$. Vì $\gcd(3, 6) = 3$, tất cả đều là mở rộng Galois.
:::

::: solution exr:lunr-quartic-five
Ở đây $e = 4$, $q = 5$ và $g = \gcd(4, 4) = 4$. Theo @cor:lunr-tame-count, có $4$ lớp, mỗi lớp gồm một trường. Đó là các trường $L_u = \mathbb{Q}_5(\sqrt[4]{5u})$ với $u = 1, 2, 3, 4$, vì các lũy thừa bậc bốn của các phần tử khả nghịch đồng dư với $1$ modulo $5$. Trường $\mathbb{Q}_5$ chứa các căn của đơn vị có cấp $4$. Do đó $L_u$ chứa mọi nghiệm của $x^4 - 5u$, và nó là mở rộng Galois. Nhóm của nó là $I$, và nhóm này là cyclic theo @prop:lunr-tame-group.

Một mở rộng cyclic phân nhánh hoàn toàn bậc $4$ có đúng một trường con bậc hai, ở đây là $\mathbb{Q}_5(\sqrt{5u})$. Trường con này chứa $\sqrt5$ khi và chỉ khi $u$ là một bình phương modulo $5$, tức là khi $u = 1$ hoặc $u = 4$. Theo @prop:lunr-zeta-p, trường $\mathbb{Q}_5(\zeta_5)$ được sinh bởi $\sqrt[4]{-5}$, và $-1 \equiv 4$. Do đó trường này là $L_4$.
:::

::: solution exr:lunr-hidden-part
1. Trường thứ nhất chứa $\frac{\sqrt{-3}}{\sqrt3} = \sqrt{-1}$, sai khác dấu, và $\mathbb{Q}_3(\sqrt{-1})$ không phân nhánh. Trường thứ hai chứa $\sqrt{21}$, và $21 \equiv 5 \pmod 8$, nên phần tử này sinh ra trường $\mathbb{Q}_2(\sqrt5)$. Trong cả hai trường hợp, $e \geq 2$ và bậc là $4$. Do đó đây là các mở rộng không phân nhánh lớn nhất.
2. Theo @prop:lunr-quadratic, hai trường này là $K(\sqrt\pi)$ và $K(\sqrt{\varepsilon\pi})$. Trường hợp thành chứa $\sqrt\varepsilon$, nên $f \geq 2$. Ta cũng có $e \geq 2$, và bậc là $4$. Với $\mathbb{Q}_2$, điều này sai: $\mathbb{Q}_2(\sqrt2, \sqrt3)$ chứa các trường bậc hai ứng với $2$, $3$ và $6$, và mọi trường trong số đó đều phân nhánh. Do đó $f = 1$ và $e = 4$.
:::

::: solution exr:lunr-count-tame
Cho $L$ có bậc $n$ và bậc thặng dư $f$, và đặt $e = \frac nf$. Khi đó $L_0 = K_f$, trong đó $K = \mathbb{Q}_p$, và $L$ là một mở rộng phân nhánh hoàn toàn của $K_f$ có bậc $e$. Ngược lại, mỗi mở rộng phân nhánh hoàn toàn của $K_f$ có bậc $e$ trong $\bar{\mathbb{Q}}_p$ là một mở rộng của $\mathbb{Q}_p$ có bậc $n$ với $L_0 = K_f$. Vì $e$ nguyên tố cùng nhau với $p$, có $e$ mở rộng như vậy theo @cor:lunr-tame-count. Tổng lấy theo mọi $f \mid n$ là $\sum_{e \mid n} e = \sigma(n)$.

Khi $n = 2$ và $p$ lẻ, ta được $3$, như trong @prop:lunr-quadratic.
:::

::: solution exr:lunr-tame-splitting
1. Gọi $\zeta$ là một căn của đơn vị có cấp $e$ và $\Pi$ là một nghiệm của $x^e - \pi$. Khi đó $M = K(\zeta, \Pi)$, và $K(\zeta) = K_r$ không phân nhánh bậc $r$ theo @cor:lunr-each-degree. Đa thức $x^e - \pi$ là một đa thức Eisenstein trên $K_r$. Do đó $[M : K] = er$, và đây là cấp của nhóm. Với $\sigma \in \operatorname{Gal}(M/K)$, ta có $\sigma(\zeta) = \zeta^c$ với $c$ là một lũy thừa của $q$, và $\sigma(\Pi) = \zeta^b\Pi$. Do đó $\sigma(\zeta^j\Pi) = \zeta^{cj + b}\Pi$. Tác động trên các số mũ $j$ là một đồng cấu vào nhóm các ánh xạ $j \mapsto cj + b$. Đồng cấu này là đơn ánh, vì các nghiệm sinh ra $M$. Nhóm các ánh xạ đó cũng có $er$ phần tử, vì $q$ có cấp $r$ modulo $e$.
2. Các ánh xạ $j \mapsto j + 1$ và $j \mapsto qj$ giao hoán khi và chỉ khi $q \equiv 1 \pmod e$. Trong trường hợp này, $r = 1$, và nhóm là nhóm cyclic cấp $e$. Do đó nhóm là nhóm abel khi và chỉ khi $e$ là ước của $q - 1$.
:::

::: solution exr:lunr-not-complete
Trường $K^{ur}$ là hợp của các trường $F_n = K_{n!}$ với $n \geq 1$, vì $K_m \subseteq K_{n!}$ khi $m \leq n$. Mỗi $F_n$ là một mở rộng hữu hạn của $K$, nên nó đầy đủ. Do đó nó đóng trong $K^{ur}$. Trường $F_n$ không chứa đĩa nào: lấy $x \in F_n$ và giả sử $x + y \in F_n$ với mọi $y \in K^{ur}$ có $\lvert y \rvert < \rho$. Khi đó $F_n$ chứa mọi phần tử $y$ này. Mỗi phần tử của $K^{ur}$ là một phần tử $y$ như vậy chia cho một lũy thừa của $\pi$, nên $F_n = K^{ur}$. Điều này sai, vì $K_{(n + 1)!}$ lớn hơn khi $n \geq 1$.

Do đó $K^{ur}$ là một hợp đếm được của các tập đóng có phần trong rỗng. Một không gian mêtric đầy đủ khác rỗng không thể biểu diễn như vậy (@cor:cplt-baire). Vậy $K^{ur}$ không đầy đủ.
:::

::: solution exr:lunr-degree-p
Nhóm $(\mathbb{Z}/p^2)^\times$ là nhóm cyclic cấp $p(p - 1)$. Do đó nó có đúng một nhóm con cấp $p - 1$. Nhóm con này ứng với trường con duy nhất $L$ có bậc $p$. Vì nằm trong một mở rộng phân nhánh hoàn toàn, $L$ cũng phân nhánh hoàn toàn.

Khi $p = 3$, lấy $\zeta$ có cấp $9$ và đặt $\theta = \zeta + \zeta^{-1}$. Khi đó $\theta^3 = \zeta^3 + \zeta^{-3} + 3\theta = -1 + 3\theta$. Do đó $\theta$ là một nghiệm của $x^3 - 3x + 1$, và $\theta + 1$ là một nghiệm của $(x - 1)^3 - 3(x - 1) + 1 = x^3 - 3x^2 + 3$. Đây là một đa thức Eisenstein, nên $\theta$ có bậc $3$. Theo @eq:lunr-d-formula, các hạng tử là $3 \cdot 1 + 1 = 4$ ứng với $i = 2$ và $3 \cdot 1 + 2 = 5$ ứng với $i = 3$. Do đó $d(L) = 4$.
:::

::: solution exr:lunr-mass-tame
1. Gọi $\Pi$ là một nghiệm và đặt $L = K(\Pi)$. Trong $\Pi^n = -a_0 - a_1\Pi - \dots - a_{n - 1}\Pi^{n - 1}$, mọi hạng tử sau hạng tử đầu tiên có $v_L \geq n + 1$. Do đó $\Pi^n = -a_0w$ với $w \in U_L^{(1)}$. Vì $n$ nguyên tố cùng nhau với $q$, ta có $w = z^n$ với $z \in U_L$ (@prop:lhen-powers). Do đó $(\Pi/z)^n = -a_0$. Đa thức $x^n + a_0$ là một đa thức Eisenstein, và một nghiệm của nó nằm trong $L$. Vậy $L$ được sinh bởi nghiệm này.
2. Theo @cor:lunr-tame-count, lớp của $L$ chỉ phụ thuộc vào lớp của phần tử khả nghịch $-\frac{a_0}\pi$ trong $k^\times/k^{\times n}$. Nhóm này có $\gamma = \gcd(n, q - 1)$ phần tử, và mỗi phần tử xuất hiện với cùng tỉ lệ $\frac1\gamma$ của các hệ số $a_0$. Số tự đẳng cấu của $L$ là số nghiệm của $x^n + a_0$ trong $L$, và số này là $\gamma$. Ta cũng có $d(L) = n - 1$. Do đó tỉ lệ là $\frac1{\lvert \operatorname{Aut}(L/K) \rvert}q^0$, đúng như khẳng định. Mỗi lớp có $\frac n\gamma$ trường con, và mọi hạng tử của công thức khối lượng đều là $1$. Do đó tổng là $\gamma \cdot \frac n\gamma = n$.
:::

::: solution exr:lunr-mass-two
Nếu $q$ lẻ thì có hai mở rộng bậc hai phân nhánh, cả hai có $d(L) = 1$. Tổng là $1 + 1 = 2$. Bây giờ giả sử $q$ chẵn, và $e = v_K(2) \geq 1$.

1. Đa thức $x^2 - \pi u$ là một đa thức Eisenstein. Theo @eq:lunr-d-formula, $d(L) = 2e + 1$.
2. Đặt $\Pi = \frac{\sqrt c - 1}{\pi^j}$. Khi đó $(1 + \pi^j\Pi)^2 = c$ cho
$$ \Pi^2 + \frac2{\pi^j}\Pi - \pi u = 0 . $$
Ở đây $v_K(2/\pi^j) = e - j \geq 1$. Do đó $\Pi$ là một nghiệm của một đa thức Eisenstein, và $d(L) = \min(2(e - j), 2e + 1) = 2(e - j)$.
3. Ta tính các bình phương trên từng mức. Với $x \in \mathcal{O}_K$ và $a \geq 0$, bình phương của $1 + \pi^ax$ là $1 + 2\pi^ax + \pi^{2a}x^2$. Hạng tử ở giữa có định giá ít nhất là $e + a$.

*Mức $2j$ với $0 < j < e$.* Khi $a = j$, ta có $2a < e + a$. Do đó bình phương này là $1 + \pi^{2j}x^2$ modulo $\pi^{2j + 1}$. Ánh xạ $x \mapsto x^2$ là toàn ánh trên $k$. Do đó mỗi phần tử của $U_K^{(2j)}$ là tích của một bình phương và một phần tử của $U_K^{(2j + 1)}$, và $G_{2j} = G_{2j + 1}$. Khi $j = 0$, điều này cũng đúng, vì mỗi phần tử của $k^\times$ là một bình phương.

*Mức $2j + 1$ với $j < e$.* Cho $w^2 \in U_K^{(1)}$ với $w$ là một phần tử khả nghịch. Ánh xạ $x \mapsto x^2$ là đơn ánh trên $k$, nên $w \in U_K^{(1)}$. Nếu $w \neq 1$ thì $w = 1 + \pi^ax$ với $a \geq 1$ và $x$ là một phần tử khả nghịch. Nếu $a < e$ thì $w^2$ nằm đúng ở mức $2a$. Nếu $a \geq e$ thì $w^2$ nằm trong $U_K^{(2e)}$. Do đó một bình phương trong $U_K^{(2j + 1)}$ cũng nằm trong $U_K^{(2j + 2)}$. Vậy $G_{2j + 1}/G_{2j + 2} \cong U_K^{(2j + 1)}/U_K^{(2j + 2)}$ có $q$ phần tử.

*Mức $2e$.* Theo @prop:lhen-powers, mọi phần tử của $U_K^{(2e + 1)}$ đều là bình phương, nên $G_{2e + 1}$ là tầm thường. Ta viết $2 = \pi^e\eta$. Bình phương của $1 + \pi^ex$ là $1 + \pi^{2e}(x^2 + \eta x)$. Ánh xạ $x \mapsto x^2 + \eta x$ trên $k$ là cộng tính với hạt nhân gồm $2$ phần tử, nên ảnh của nó có chỉ số $2$. Theo bước trước, một bình phương trong $U_K^{(2e)}$ phải đến từ một phần tử với $a \geq e$. Do đó $G_{2e}$ có hai phần tử.

*Đếm các lớp.* Do đó $G_{2j + 1}$ có $2q^{e - j}$ phần tử, và có $2q^{e - j} - 2q^{e - j - 1} = 2q^{e - j - 1}(q - 1)$ lớp nằm trong $G_{2j + 1}$ nhưng không nằm trong $G_{2j + 2}$. Theo phần 2, chúng cho các trường phân nhánh hoàn toàn với $d(L) = 2(e - j)$. Có tất cả $2q^e$ lớp của các phần tử khả nghịch. Do đó cũng có $2q^e$ lớp $\pi u$, với $d(L) = 2e + 1$. Lớp không tầm thường trong $G_{2e}$ phải ứng với mở rộng không phân nhánh, vì có đúng một lớp ứng với mở rộng không phân nhánh. Tổng của mọi $q^{-(d(L) - 1)}$ là
$$ 2q^e \cdot q^{-2e} + \sum_{j = 0}^{e - 1} 2q^{e - j - 1}(q - 1) \cdot q^{1 - 2(e - j)} = 2q^{-e} + 2(q - 1)\sum_{s = 1}^{e} q^{-s} = 2q^{-e} + 2(1 - q^{-e}) = 2 . $$
:::

::: solution exr:lunr-compute-cubic
Với mỗi $p$, chương trình duyệt các đa thức Eisenstein modulo một lũy thừa đủ lớn của $p$, và giữ lại một đa thức cho mỗi lớp. Một lớp gồm các trường có $s$ tự đẳng cấu chứa $\frac ns$ trường con.

*Các mở rộng bậc ba.* Với $\mathbb{Q}_2$ và $\mathbb{Q}_5$, có một lớp, cho bởi $x^3 - p$, với một tự đẳng cấu và $d(L) = 2$. Mỗi trường con trong ba trường con cho hạng tử $1$, và tổng là $3$. Với $\mathbb{Q}_3$, có chín lớp trong @ex:lunr-cubic-three với $6 + 6 + 9 = 21$ trường con. Công thức khối lượng đúng, vì $6 \cdot \frac13 + 6 \cdot \frac19 + 9 \cdot \frac1{27} = 3$. Cùng với mở rộng không phân nhánh, có $4$, $22$ và $4$ trường con bậc $3$ trong $\bar{\mathbb{Q}}_p$ ứng với $p = 2, 3, 5$.

*Các mở rộng bậc bốn của $\mathbb{Q}_2$.* Có $48$ lớp. Bảng này sắp xếp chúng theo số tự đẳng cấu.

| Số mũ $d(L)$ | số lớp có $1$ tự đẳng cấu | số lớp có $2$ tự đẳng cấu | số lớp có $4$ tự đẳng cấu | số trường con | phần của khối lượng |
| --- | --- | --- | --- | --- | --- |
| $4$ | $1$ | $0$ | $0$ | $4$ | $2$ |
| $6$ | $1$ | $2$ | $0$ | $8$ | $1$ |
| $8$ | $2$ | $2$ | $4$ | $16$ | $\frac12$ |
| $9$ | $0$ | $8$ | $0$ | $16$ | $\frac14$ |
| $10$ | $0$ | $8$ | $0$ | $16$ | $\frac18$ |
| $11$ | $0$ | $12$ | $8$ | $32$ | $\frac18$ |

Số trường con khớp với @ex:lunr-quartic-two trong mỗi hàng, tổng cộng là $92$, và tổng của cột cuối cùng là $4$.
:::

::: solution exr:lunr-lean-cube-roots
```lean
open Polynomial

theorem no_root_int (z : ℤ_[2]) : z ^ 2 + z + 1 ≠ 0 := by
  intro h
  have hz : (PadicInt.toZMod z) ^ 2 + PadicInt.toZMod z + 1 = 0 := by
    simpa using congrArg (PadicInt.toZMod (p := 2)) h
  generalize PadicInt.toZMod z = w at hz
  revert w
  decide

theorem no_root (x : ℚ_[2]) : x ^ 2 + x + 1 ≠ 0 := by
  intro h
  have hx : ‖x‖ ≤ 1 := by
    by_contra hlt
    have hlt : 1 < ‖x‖ := lt_of_not_ge hlt
    have h1 : ‖x + 1‖ ≤ ‖x‖ :=
      (Padic.nonarchimedean x 1).trans (by simp [hlt.le])
    have h2 : ‖x‖ ^ 2 = ‖x + 1‖ := by
      rw [← norm_pow, show x ^ 2 = -(x + 1) by linear_combination h, norm_neg]
    nlinarith
  exact no_root_int ⟨x, hx⟩ (Subtype.ext h)

theorem irreducible_cube_roots : Irreducible (X ^ 2 + X + 1 : ℚ_[2][X]) := by
  have hd : (X ^ 2 + X + 1 : ℚ_[2][X]).natDegree = 2 := by compute_degree!
  refine Polynomial.irreducible_of_degree_le_three_of_not_isRoot (by simp [hd]) ?_
  intro x hx
  exact no_root x (by simpa using hx)
```
Một đa thức bậc $2$ trên một trường là bất khả quy nếu nó không có nghiệm. Một nghiệm $x$ trong $\mathbb{Q}_2$ phải nằm trong $\mathbb{Z}_2$, vì $\lvert x \rvert > 1$ cho $\lvert x^2 + x + 1 \rvert = \lvert x \rvert^2$. Khi đó rút gọn của $x$ là một nghiệm của $x^2 + x + 1$ trong $\mathbb{F}_2$, nhưng đa thức này không có nghiệm trong đó.
:::
