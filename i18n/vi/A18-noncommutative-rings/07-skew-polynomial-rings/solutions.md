---
title: "Lời giải"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/solutions.md
source_hash: "9fa87602"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:skpl-opening

1. $(2 D)(r f) = r \, (2 D) f + 2 r' f$, nên $\sigma = 1$ và $\delta = 2 \, d/ds$. $E^2 (r f) = r(s + 2) \, E^2 f$, nên $\sigma(r) = r(s + 2)$ và $\delta = 0$.
2. $(x + y)^2 = x^2 + x y + y x + y^2 = x^2 + (1 + q) \, x y + y^2 + 1$.
:::

::: answer chk:skpl-construction

1. Có. $c \, \delta(r u) = c \, \sigma(r) \delta(u) + c \, \delta(r) u = \sigma(r) \, c \delta(u) + c \delta(r) \, u$, vì $c$ thuộc tâm. Chứng minh chỉ dùng điều kiện $c$ thuộc tâm, không dùng $\sigma(c) = c$.
2. $x^2 r = x \bigl( \sigma(r) x + \delta(r) \bigr) = \bigl( \sigma^2(r) x + \delta(\sigma(r)) \bigr) x + \sigma(\delta(r)) x + \delta^2(r)$. Vậy $a = \sigma^2(r)$, $b = \delta(\sigma(r)) + \sigma(\delta(r))$ và $c = \delta^2(r)$.
:::

::: answer chk:skpl-division

1. $(x - i)(x - i) = x^2 - x i - i x - 1 = x^2 + i x - i x - 1 = x^2 - 1$, vì $x i = -i x$. Vậy $q = x - i$ và $r = 1$.
2. Có. Với $g \in S$ và $r \in K$, ta có $g t \cdot r = g \sigma(r) t \in S t$, và $t \sum_i r_i t^i = \bigl( \sum_i \sigma(r_i) t^i \bigr) t \in S t$. Vậy $S t$ đóng với phép nhân bên phải với $K$ và với $t$. Nó không bằng $t S$, vì $s t \notin t S$, như trong đoạn văn sau @prop:skpl-division.
3. Trong $(\mathbb{Z}/4)[x]$, cho $f = 2$ và $g = 2 x + 1$. Khi đó $2 g = 4 x + 2 = 2$, nên $f = 2 g + 0 = 0 \cdot g + 2$. Đây là hai phép chia khác nhau với các số dư bậc $< 1$. Chứng minh tính duy nhất không dùng được vì hệ số cao nhất $2$ là một ước của không, và $\deg(2 g) = 0 < \deg g$.
:::

::: answer chk:skpl-hilbert

1. Không có $0$, tập này không đóng với phép cộng. Nếu $a \neq 0$ thuộc tập này, thì $-a$ cũng vậy, nhưng $a + (-a) = 0$ không là một hệ số cao nhất.
2. $I$ gồm các phần tử $2 a + x^2 b$ với $a, b \in \mathbb{Z}[x]$. Một phần tử bậc $\leq 1$ có $b = 0$, nên các hệ số của nó là số chẵn. Do đó $L_0 = L_1 = 2 \mathbb{Z}$, và $L_n = \mathbb{Z}$ với $n \geq 2$, vì $x^n \in I$.
:::

::: answer chk:skpl-quantum-plane

1. Ở đây $q$ có cấp $2$, nên tâm là $k[x^2, y^2]$ theo @prop:skpl-centre. Các đơn thức thuộc tâm với $i + j \leq 4$ là $1$, $x^2$, $y^2$, $x^4$, $x^2 y^2$, $y^4$.
2. Không. Mặt phẳng lượng tử là $k[x][y; \sigma]$ với một tự đẳng cấu $\sigma$, nên bậc theo $y$ của một tích bằng tổng các bậc theo @prop:skpl-domain. Nếu $x g = 1$, thì $g$ có bậc $0$, nên $g \in k[x]$. Nhưng $x g = 1$ không có nghiệm trong $k[x]$.
:::

::: answer chk:skpl-binomial

1. Hệ thức truy hồi cho $\binom{n}{1}_{q} = 1 + q \binom{n-1}{1}_{q}$, nên $\binom{4}{1}_{q} = 1 + q + q^2 + q^3$. Tại $q = -1$, giá trị của nó là $0$.
2. Các từ có một chữ $x$ và hai chữ $y$ là $x y y$, $y x y$ và $y y x$, với $0$, $1$ và $2$ nghịch thế. Vậy $\binom{3}{1}_{q} = 1 + q + q^2$.
3. $i$ có cấp $4$ trong $\mathbb{C}^\times$, nên $(x + y)^4 = x^4 + y^4$ theo phần 2 của @prop:skpl-binomial. Ví dụ, $\binom{4}{2}_{q} = 1 + i - 2 - i + 1 = 0$ tại $q = i$.
:::

::: answer chk:skpl-derivation

1. Cho $J = (f) \neq 0$ với $f$ monic bậc $d$. Khi đó $\delta(f) - d f = x f' - d f$ có bậc $< d$ và thuộc $J$, nên nó bằng $0$. Với $f = \sum_i c_i x^i$, điều này nói rằng $(i - d) c_i = 0$, nên $c_i = 0$ với $i \neq d$, và $f = x^d$. Ngược lại, $\delta(x^d) = d x^d$. Vậy các $\delta$-iđêan là $0$ và các $(x^d)$ với $d \geq 0$.
2. $z = x - e$. Với $r \in R$, $(x - e) r = r x + e r - r e - e r = r (x - e)$. Ngoài ra $x e = e x + \delta(e) = e x$, nên $z$ giao hoán với $x$.
:::

::: answer chk:skpl-quantum-weyl

1. $[3]_{-1} = 1 - 1 + 1 = 1$, nên $\delta(x^3) = x^2$.
2. Với $q = -1$, ta có $y x = 1 - x y$. Vậy $z x = x - 2 x y x = x - 2 x (1 - x y) = -x + 2 x^2 y = -x (1 - 2 x y) = -x z$.
3. $\psi(y x) = u x = (1 - q)^{-1}$. Điều này khớp với $\psi(q x y + 1) = q (1 - q)^{-1} + 1$.
:::

::: answer chk:skpl-next

1. $k[x_1][x_2; \sigma_2][x_3; \sigma_3]$ với $\sigma_2(x_1) = -x_1$, $\sigma_3(x_1) = -x_1$ và $\sigma_3(x_2) = -x_2$.
2. Với $q = 1$, ta có $q^{-1} = 1$ và $q^{-1} - q = 0$. Vậy các quan hệ trở thành $a b = b a$, $a c = c a$, $b d = d b$, $c d = d c$, $b c = c b$ và $a d = d a$: cả sáu cặp đều giao hoán.
:::

## Bài tập

::: solution exr:skpl-square-swap
Theo @eq:skpl-plane-product, $y^2 x^2 = q^{2 \cdot 2} x^2 y^2 = q^4 x^2 y^2$. Tiếp theo, $(y x)^3 = (q x y)^3 = q^3 (x y)^3$. Ở đây $(x y)(x y) = q x^2 y^2$ và $(x^2 y^2)(x y) = q^2 x^3 y^3$, nên $(x y)^3 = q^3 x^3 y^3$ và $(y x)^3 = q^6 x^3 y^3$. Theo @eq:skpl-gauss-words, từ $y x y x y x$ có $3 + 2 + 1 = 6$ nghịch thế.
:::

::: solution exr:skpl-delta-one
$\delta(1) = \delta(1 \cdot 1) = \sigma(1) \delta(1) + \delta(1) \cdot 1 = 2 \delta(1)$, nên $\delta(1) = 0$. Cho $r$ là một phần tử khả nghịch. Khi đó $\sigma(r) \sigma(r^{-1}) = \sigma(1) = 1$ và $\sigma(r^{-1}) \sigma(r) = 1$, nên $\sigma(r)$ khả nghịch. Bây giờ
$$ 0 = \delta(r r^{-1}) = \sigma(r) \, \delta(r^{-1}) + \delta(r) \, r^{-1} , $$
và phép nhân bên trái với $\sigma(r)^{-1}$ cho $\delta(r^{-1}) = -\sigma(r)^{-1} \delta(r) \, r^{-1}$.
:::

::: solution exr:skpl-shift-domain
Với $n = 1$, quy tắc là $x f(y) = \sigma(f) x = f(y + 1) x$. Nếu $x^{n-1} f(y) = f(y + n - 1) x^{n-1}$, thì $x^n f(y) = x \, f(y + n - 1) x^{n-1} = f(y + n) x^n$. Ánh xạ $\sigma$ là một tự đẳng cấu với nghịch đảo $f(y) \mapsto f(y - 1)$, và $k[y]$ là một miền, nên vành này là một miền theo @prop:skpl-domain.

Phần tử $x^n$ giao hoán với $x$ và với $k$. Nó giao hoán với $y$ khi và chỉ khi $(y + n) x^n = y x^n$, tức là khi và chỉ khi $n \cdot 1 = 0$ trong $k$. Khi đó nó giao hoán với mọi phần tử của $k[y]$ và với $x$, và $k[y]$ cùng với $x$ sinh ra vành. Vậy $x^n$ thuộc tâm khi và chỉ khi $p \mid n$. Trong đặc số $0$, không có $x^n$ nào với $n \geq 1$ thuộc tâm. `TestShiftAndDomain` kiểm tra quy tắc $x y = (y + 1) x$ và công thức bậc trên các phần tử ngẫu nhiên.
:::

::: solution exr:skpl-minus-one-square
Với @prop:skpl-binomial: $\binom{2}{1}_{q} = 1 + q = 0$, nên $(x + y)^2 = x^2 + y^2$. Tiếp theo, tại $q = -1$, ta có $\binom{4}{1}_{q} = \binom{4}{3}_{q} = 1 + q + q^2 + q^3 = 0$ và $\binom{4}{2}_{q} = 1 + q + 2 q^2 + q^3 + q^4 = 2$. Vậy $(x + y)^4 = x^4 + 2 x^2 y^2 + y^4$.

Với quy tắc: $(x + y)^2 = x^2 + x y + y x + y^2 = x^2 + y^2$, vì $y x = -x y$. Khi đó $(x + y)^4 = (x^2 + y^2)^2 = x^4 + x^2 y^2 + y^2 x^2 + y^4$. Ở đây $y^2 x^2 = (-1)^4 x^2 y^2 = x^2 y^2$, và ta lại được $x^4 + 2 x^2 y^2 + y^4$.
:::

::: solution exr:skpl-inner-change

1. Ánh xạ này cộng tính. Với $r, u \in R$,
$$ \begin{aligned} \sigma(r) \delta(u) + \delta(r) u &= \sigma(r) a u - \sigma(r) \sigma(u) a + a r u - \sigma(r) a u \\ &= a r u - \sigma(r u) a = \delta(r u) . \end{aligned} $$
2. $x' r = x r - a r = \sigma(r) x + a r - \sigma(r) a - a r = \sigma(r) (x - a) = \sigma(r) x'$. Theo phần 1 của @prop:skpl-domain, $x'^n$ có bậc $n$ và hệ số cao nhất $1$. Vậy một tổng $\sum_{i \leq n} r_i x'^i$ với $r_n \neq 0$ có bậc $n$ và khác $0$, và các $x'^i$ độc lập tuyến tính trên $R$. Mọi $f$ đều là một tổ hợp của chúng, bằng quy nạp theo bậc: nếu $f$ có bậc $n$ và hệ số cao nhất $r$, thì $f - r x'^n$ bằng $0$ hoặc có bậc $< n$. Vậy $S$, với $x'$, thỏa mãn @def:skpl-skew-polynomial-ring cho $\sigma$ và $\delta = 0$, và $S$ là $R[x'; \sigma]$. Theo phần 3 của @prop:skpl-existence, nó đẳng cấu với mọi vành $R[x; \sigma]$ khác.

`TestInnerChange` kiểm tra $(x - a) r = \sigma(r)(x - a)$ với $\sigma(t) = 2 t$ và $a = t + 1$, và kiểm tra rằng $x + a$ không thỏa mãn đẳng thức này.
:::

::: solution exr:skpl-conj-centre

1. Cho $f = \sum_j c_j x^j$. Với $z \in \mathbb{C}$, ta có $x^j z = \sigma^j(z) x^j$, nên $z f - f z = \sum_j c_j \bigl( z - \sigma^j(z) \bigr) x^j$. Với $z = i$, đây là $\sum_{j \text{ lẻ}} 2 i \, c_j x^j$. Tiếp theo, $x f - f x = \sum_j (\bar c_j - c_j) x^{j+1}$. Vậy $f$ thuộc tâm khi và chỉ khi $c_j = 0$ với $j$ lẻ và mọi $c_j$ đều là số thực. Các $f$ này giao hoán với $\mathbb{C}$, vì $x^2 z = z x^2$, và với $x$, vì các $c_j$ là số thực. Hơn nữa, $\mathbb{C}$ và $x$ sinh ra $S$. Vậy tâm là $\mathbb{R}[x^2]$.
2. Phần tử $x^2 + 1$ thuộc tâm, nên $S (x^2 + 1)$ là một iđêan hai phía. Theo phần 1 của @prop:skpl-division, mọi $f$ đều bằng $q (x^2 + 1) + r$ với một $r = c_0 + c_1 x$ duy nhất. Vậy $Q = S / S(x^2 + 1)$ có cơ sở $1, x$ trên $\mathbb{C}$, và có chiều $4$ trên $\mathbb{R}$. Theo @ex:divr-hamilton, $\mathbb{H}$ chứa $\mathbb{C}$ và một phần tử $u$ với $u^2 = -1$ và $u i = -i u$. Vậy $u z = \bar z u$ với $z \in \mathbb{C}$. Phần 2 của @prop:skpl-existence cho một đồng cấu $\psi : S \to \mathbb{H}$ với $\psi(z) = z$ và $\psi(x) = u$. Khi đó $\psi(x^2 + 1) = u^2 + 1 = 0$, nên $\psi$ cảm sinh một ánh xạ $Q \to \mathbb{H}$. Ảnh chứa $1, i, u, i u$, nên ánh xạ này là toàn ánh. Nó là ánh xạ $\mathbb{R}$-tuyến tính giữa hai không gian có chiều $4$, nên nó là một đẳng cấu.
3. Cho $x^2 + 1 = g h$ với $\deg g = \deg h = 1$. Mọi phần tử khác không của $S (x^2 + 1)$ có bậc $\geq 2$, theo @prop:skpl-domain. Vậy các lớp của $g$ và $h$ trong $Q$ khác $0$, và tích của chúng bằng $0$. Điều này không thể xảy ra, vì $Q \cong \mathbb{H}$ là một vành chia.

`TestConjCenter` kiểm tra những đơn thức $c x^j$ nào với $j \leq 5$ thuộc tâm.
:::

::: solution exr:skpl-torus-units
Thứ tự từ điển là thứ tự toàn phần, và nó tương thích với phép cộng: nếu $(a, b) < (a', b')$, thì $(a, b) + (c, d) < (a', b') + (c, d)$. Cho $c_1 x^a y^b$ và $c_2 x^c y^d$ là các số hạng lớn nhất của $f$ và $g$. Mỗi tích khác của một số hạng của $f$ và một số hạng của $g$ có cặp chỉ số $(a', b') + (c', d')$ với $(a', b') \leq (a, b)$ và $(c', d') \leq (c, d)$, và ít nhất một bất đẳng thức là chặt. Vậy cặp chỉ số của nó nhỏ hơn $(a + c, b + d)$. Do đó hệ số của $x^{a+c} y^{b+d}$ trong $f g$ là $c_1 c_2 q^{bc}$, và hệ số này khác $0$, vì $q \neq 0$. Các số hạng nhỏ nhất cũng như vậy. Vậy $f g \neq 0$ với $f, g \neq 0$, và $T \neq 0$, nên $T$ là một miền.

Cho $f g = 1$. Cặp chỉ số lớn nhất và cặp chỉ số nhỏ nhất của $f g$ đều là $(0, 0)$. Vậy $\max(f) + \max(g) = \min(f) + \min(g)$. Vì $\min(f) \leq \max(f)$ và $\min(g) \leq \max(g)$, cả hai bất đẳng thức này đều là đẳng thức. Vậy $f$ chỉ có một số hạng, $f = c x^a y^b$ với $c \neq 0$. Ngược lại, $c x^a y^b$ có nghịch đảo $c^{-1} q^{ab} x^{-a} y^{-b}$.
:::

::: solution exr:skpl-automorphisms

1. Đại số tự do $k\langle x, y \rangle$ có một đồng cấu vào $k_q[x, y]$ với $x \mapsto \alpha x$ và $y \mapsto \beta y$. Nó biến $y x - q x y$ thành $\alpha \beta (y x - q x y) = 0$. Theo phép trình bày trong @sec:skpl-quantum-plane, nó cảm sinh một tự đồng cấu $\theta_{\alpha, \beta}$ của $k_q[x, y]$. Các tự đồng cấu $\theta_{\alpha, \beta} \theta_{\alpha^{-1}, \beta^{-1}}$ và $\theta_{\alpha^{-1}, \beta^{-1}} \theta_{\alpha, \beta}$ giữ cố định $x$ và $y$, nên chúng là ánh xạ đồng nhất.
2. Nếu $\theta$ đổi chỗ $x$ và $y$, thì áp dụng $\theta$ cho $y x = q x y$, ta được $x y = q y x = q^2 x y$. Vì $x y \neq 0$, ta có $q^2 = 1$. Ngược lại, cho $q^2 = 1$. Ánh xạ với $x \mapsto y$ và $y \mapsto x$ biến $y x - q x y$ thành $x y - q y x = (1 - q^2) x y = 0$, nên nó cảm sinh một tự đồng cấu $\theta$. Khi đó $\theta^2$ giữ cố định $x$ và $y$, nên $\theta^2 = 1$ và $\theta$ là một tự đẳng cấu.

`TestAutomorphisms` kiểm tra cả hai phần với $q = 2$, $-1$, $1$ và một phần tử có cấp $4$.
:::

::: solution exr:skpl-minus-one-free

1. $y x^2 = q^2 x^2 y = x^2 y$ và $y^2 x = q^2 x y^2 = x y^2$, nên $x^2$ và $y^2$ giao hoán với $x$ và $y$, và $C$ thuộc tâm. Viết $i = 2 a + \varepsilon$ và $j = 2 b + \eta$ với $\varepsilon, \eta \in \{0, 1\}$. Vì $y^{2b}$ thuộc tâm, $x^i y^j = x^{2a} y^{2b} \cdot x^{\varepsilon} y^{\eta}$. Vậy cơ sở $x^i y^j$ của vành là tập các tích của cơ sở $x^{2a} y^{2b}$ của $C$ với $1, x, y, x y$, mỗi tích xuất hiện một lần. Do đó $k_q[x, y] = C \oplus C x \oplus C y \oplus C x y$, và $C$ tác động tự do trên mỗi hạng tử.
2. Trong đặc số $\neq 2$, phần tử $-1$ có cấp $2$, và @prop:skpl-centre cho tâm $k[x^2, y^2] = C$.
3. Trong đặc số $2$, $q = -1 = 1$, và vành là vành giao hoán $k[x, y]$. Phần 1 vẫn đúng, nhưng tâm là toàn bộ vành, không phải $C$.

`TestMinusOne` kiểm tra sự phân tích $x^i y^j = x^{2a} y^{2b} x^{\varepsilon} y^{\eta}$ với $i, j < 7$, và kiểm tra trường hợp giao hoán với $k = \mathbb{F}_2$.
:::

::: solution exr:skpl-right-chain

1. Ta chỉ ra bằng quy nạp theo $N$: nếu $\sum_{n=0}^{N} b^n a s_n = 0$ với $s_n \in S$, thì mọi $s_n = 0$. Hệ thức này cho $a s_0 = -b \sum_{n=1}^{N} b^{n-1} a s_n$. Phần tử này thuộc $a S \cap b S = 0$. Vì $S$ là một miền, $s_0 = 0$ và $\sum_{n=1}^{N} b^{n-1} a s_n = 0$. Hệ thức này ngắn hơn, nên mọi $s_n = 0$ theo giả thiết quy nạp. Với $N = 0$, hệ thức là $a s_0 = 0$, nên $s_0 = 0$.
2. Cho $I_N = \sum_{n \leq N} b^n a S$, một iđêan phải. Phần tử $b^{N+1} a$ khác $0$, nên theo phần 1, nó không thuộc $I_N$. Do đó $I_0 \subsetneq I_1 \subsetneq \cdots$, và $S$ không là Noether phải.
3. $K[t; \sigma]$ là một miền, và $t S \cap s t S = 0$ theo @prop:oreq-one-sided. Với $a = t$ và $b = s t$, các iđêan phải $\sum_{n \leq N} (s t)^n t S$ tạo thành một dây chuyền tăng chặt.
:::

::: solution exr:skpl-primes-xy

1. $x y^j = q^{-j} y^j x$ và $y x^i = q^i x^i y$, nên $x S = S x$ và $y S = S y$. Đây là các iđêan hai phía. Đồng cấu vành $k[x] \to k[y]$, $f \mapsto f(0)$, và phần tử $y$ thỏa mãn điều kiện của phần 2 của @prop:skpl-existence, vì $f(q \cdot 0) = f(0)$. Vậy có $\psi : S \to k[y]$ với $\psi(x^i y^j) = 0$ khi $i \geq 1$ và $\psi(y^j) = y^j$. Hạt nhân của nó là không gian sinh bởi các $x^i y^j$ với $i \geq 1$, và không gian này là $x S = S x$. Vậy $S / S x \cong k[y]$. Tương tự, ánh xạ đồng nhất của $k[x]$ và phần tử $0$ cho một đồng cấu $S \to k[x]$ có hạt nhân $S y$, nên $S / S y \cong k[x]$.
2. Với một iđêan $A \supseteq S x$, iđêan $A$ là nguyên tố khi và chỉ khi $A / S x$ là nguyên tố trong $S / S x$. Thật vậy, các iđêan của $S$ chứa $S x$ tương ứng với các iđêan của vành thương, và các tích cũng tương ứng, vì $(A B + S x) / S x$ là tích của $A / S x$ và $B / S x$. Trong vành giao hoán $k[y]$, @prop:prsr-elements chỉ ra rằng các iđêan nguyên tố theo nghĩa của @def:prsr-prime là các iđêan nguyên tố thông thường: $0$ và các $(g)$ với $g$ monic và bất khả quy. Nghịch ảnh của chúng là $S x$ và $S x + S g(y)$.
3. Các iđêan nguyên tố chứa $y$ là $S y$ và các $S y + S f(x)$ với $f \in k[x]$ monic và bất khả quy. Một iđêan nguyên tố $S x + S g(y)$ chứa $y$ khi và chỉ khi $g = y$. Vậy $S x + S y$ là iđêan nguyên tố duy nhất chứa $x$ và $y$, và $S / (S x + S y) \cong k$.
:::

::: solution exr:skpl-binomial-compute
Ta lưu một phần tử như một ánh xạ từ các từ tới các hệ số. Để rút gọn một từ, ta tìm một nhân tử $y x$, thay nó bằng $x y$, và nhân hệ số với $q$. Mỗi bước giảm $\operatorname{inv}(w)$ đi một, nên quá trình rút gọn dừng sau $\operatorname{inv}(w)$ bước, tại một bội của $x^i y^{n-i}$. Ta tính $(x + y)^n$ theo cách này, và so sánh hệ số của $x^i y^{n-i}$ với $\binom{n}{i}_{q}$ lấy từ @eq:skpl-gauss-recursion.

Gói này làm việc trong $\mathbb{F}_P$ với $P = 10^9 + 9$, và nó nhân bằng @eq:skpl-plane-product. `TestBinomial` kiểm tra phần 1 của @prop:skpl-binomial với $n \leq 8$ và $q = 1, -1, 2, 3, 0$, cùng với các phần tử có cấp $3$ và $4$. Nó cũng kiểm tra $\mathbb{F}_2$ với $q = 1$, $\mathbb{F}_3$ với $q = -1$, $\mathbb{F}_5$ với $q = 2$ và $\mathbb{F}_7$ với $q = 3$. Để đối chứng, nó kiểm tra rằng công thức sai tại $n = 2$ khi thay $q$ bằng $q^{-1}$, và khi dùng thứ tự $y^{n-i} x^i$. `TestGaussIdentities` kiểm tra @eq:skpl-gauss-factorial trong $\mathbb{Z}[q]$ với $n \leq 9$.
:::

::: solution exr:skpl-matrix-units

1. $z x = x - x (y x) = x - x = 0$, $y z = y - (y x) y = 0$, và $z^2 = z - (z x) y = z$.
2. Từ $y x = 1$, ta được $y^j x^j = 1$, nên $y^j x^l = y^{j-l}$ khi $j \geq l$ và $y^j x^l = x^{l-j}$ khi $j \leq l$. Nếu $j = l$, thì $e_{ij} e_{lm} = x^i z^2 y^m = e_{im}$. Nếu $j > l$, thì $e_{ij} e_{lm} = x^i z \, y^{j-l} z \, y^m = 0$, vì $y z = 0$. Nếu $j < l$, thì $e_{ij} e_{lm} = x^i z \, x^{l-j} z \, y^m = 0$, vì $z x = 0$.
3. $e_{ab} = x^a y^b - x^{a+1} y^{b+1} \neq 0$, vì các $x^i y^j$ tạo thành một cơ sở. Nếu $\sum c_{ij} e_{ij} = 0$, thì theo phần 2, $0 = e_{aa} \bigl( \sum c_{ij} e_{ij} \bigr) e_{bb} = c_{ab} e_{ab}$, nên $c_{ab} = 0$. Với $n \geq 1$, ánh xạ tuyến tính $M_n(k) \to S$ biến ma trận đơn vị cơ sở $E_{ij}$ thành $e_{ij}$, với $i, j < n$, là đơn ánh, và nó bảo toàn tích theo phần 2. Ảnh của nó là một vành với phần tử đơn vị $\sum_{i < n} e_{ii} = 1 - x^n y^n$. Phần tử này không phải là phần tử đơn vị $1$ của $S$, nên bản sao này của $M_n(k)$ không là một vành con của $S$ theo nghĩa của A4, @def:rng-subring.
:::

::: solution exr:skpl-primes-generic
Cho $I \neq 0$ là một iđêan, và cho $f = \sum c_{ij} x^i y^j \in I$ là một phần tử khác không có ít số hạng nhất. Cố định một số hạng với $c_{i_0 j_0} \neq 0$. Theo @eq:skpl-plane-product, $f x = \sum c_{ij} q^j x^{i+1} y^j$ và $y f = \sum c_{ij} q^i x^i y^{j+1}$. Vậy
$$ q^{j_0} x f - f x = \sum c_{ij} \bigl( q^{j_0} - q^j \bigr) x^{i+1} y^j \in I $$
có ít số hạng hơn $f$, và nó bằng $0$. Vậy $q^{j - j_0} = 1$ và $j = j_0$ với mọi số hạng, vì $q$ không là căn của đơn vị. Tương tự, $y f - q^{i_0} f y = \sum c_{ij} (q^i - q^{i_0}) x^i y^{j+1}$ cho $i = i_0$. Vậy $f = c_{i_0 j_0} x^{i_0} y^{j_0}$, và $I$ chứa một đơn thức.

Cho $P \neq 0$ là một iđêan nguyên tố, với $x^i y^j \in P$. Vì $x$ và $y$ là chuẩn tắc, $(S x)^i (S y)^j = S x^i y^j \subseteq P$. Theo @def:prsr-prime, áp dụng $i + j - 1$ lần, ta có $S x \subseteq P$ hoặc $S y \subseteq P$. Ở đây $i + j \geq 1$, vì $1 \notin P$. Vậy $x \in P$ hoặc $y \in P$.

Iđêan $0$ là nguyên tố, vì $S$ là một miền: nếu $A B = 0$ với $A \neq 0$, thì $a B = 0$ với một $a \neq 0$ nào đó, và $B = 0$. Cùng với @exr:skpl-primes-xy, các iđêan nguyên tố là: $0$, $S x$, $S y$, các $S x + S g(y)$ với $g \neq y$, các $S y + S f(x)$ với $f \neq x$, và $S x + S y$. Ở đây $g$ và $f$ là monic và bất khả quy.
:::

::: solution exr:skpl-char-p

1. $d/dy (y^p h) = p y^{p-1} h + y^p h' = y^p h'$, vì $p = 0$ trong $k$. Vậy $d/dy$ ánh xạ $(y^p)$ vào chính nó, và $\delta(r + (y^p)) = r' + (y^p)$ xác định tốt. Nó là một đạo hàm của $R$, vì $d/dy$ là một đạo hàm.
2. $R \neq 0$, và các iđêan của nó là các $(y^m)$ với $0 \leq m \leq p$, tức là ảnh của các iđêan của $k[y]$ chứa $y^p$. Các lớp của $1, y, \dots, y^{p-1}$ tạo thành một cơ sở của $R$, và $(y^m)$ là không gian sinh bởi $y^m, \dots, y^{p-1}$. Với $1 \leq m \leq p - 1$, ta có $\delta(y^m) = m y^{m-1}$ với $m \neq 0$ trong $k$, nên $\delta(y^m) \notin (y^m)$. Vậy chỉ có $(y^0) = R$ và $(y^p) = 0$ là các $\delta$-iđêan. Vành $R$ giao hoán, nên mọi đạo hàm trong đều bằng $0$, trong khi $\delta(y) = 1 \neq 0$.
3. $\delta^p(y^j) = 0$ với $j < p$, vì lấy đạo hàm $p$ lần một đa thức bậc $< p$ cho $0$. Vậy $\delta^p = 0$. Trong @eq:skpl-leibniz với $n = p$, các hệ số nhị thức $\binom{p}{m}$ với $0 < m < p$ chia hết cho $p$. Vậy $x^p r = r x^p + \delta^p(r) = r x^p$. Do đó $x^p$ giao hoán với $R$ và với $x$, nên nó thuộc tâm. Iđêan $S x^p$ khác $0$, và mỗi phần tử khác không của nó có bậc $\geq p$, nên $1 \notin S x^p$. Vậy $R[x; \delta]$ không đơn.
4. Trong $k[y]$, ta có $d/dy(y^p) = 0$, nên $(y^p)$ là một $\delta$-iđêan thực sự khác không, và $k[y]$ không là $\delta$-đơn.

`TestCharP` kiểm tra với $p = 2, 3, 5, 7$ rằng $x^p$ giao hoán với $y$ còn $x^{p-1}$ thì không, và $\delta(y^m) \notin (y^m)$ với $1 \leq m \leq p - 1$.
:::

::: solution exr:skpl-lean
```lean
import Mathlib.Algebra.SkewPolynomial.Basic
open SkewPolynomial

example {R : Type*} [Semiring R] [MulSemiringAction (Multiplicative ℕ) R] (a : R) :
    (X : SkewPolynomial R) * C a = C (φ a) * X := by
  rw [C_mul_X_eq_monomial, ← monomial_zero_left (a := a), X_mul_monomial, zero_add]
```

`C_mul_X_eq_monomial` biến vế phải thành `monomial 1 (φ a)`. Bổ đề `monomial_zero_left` nói rằng `monomial 0 a = C a`, và ta dùng nó từ phải sang trái ở vế trái. Sau đó `X_mul_monomial` cho `monomial (0 + 1) (φ a)`, và `zero_add` làm cho hai vế bằng nhau. Trong Mathlib, tự đồng cấu `φ` là tác động của `ofAdd 1`, nên `SkewPolynomial R` không có số hạng đạo hàm.
:::
