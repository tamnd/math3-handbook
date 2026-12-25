---
title: "Lời giải"
source: content/T8-diophantine-approximation/03-liouville-e-pi/solutions.md
source_hash: "8fa5b323"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dliu-opening
1. Đó là $\frac{110001}{10^6}$, tổng của ba số hạng đầu tiên. Sai số là phần còn lại của chuỗi, $10^{-24} + 10^{-120} + \dots$, nên nó lớn hơn $10^{-24}$ một chút.
2. Theo định lý, một số đại số vô tỉ bậc $d$ có $\mu(\xi) \leq d$. Vậy bậc $2$ bị loại trừ, và bậc $1$ cũng vậy, vì một số hữu tỉ có $\mu = 1$. Định lý không nói gì về các bậc từ $3$ trở lên.
3. Chỉ với $(0, 0)$. Nếu $a_0 + a_1\xi_1 = 0$ với $a_1 \neq 0$, thì $\xi_1$ sẽ là số hữu tỉ, còn $a_1 = 0$ cho $a_0 = 0$.
:::

::: answer chk:dliu-set
1. Định nghĩa của số Liouville đòi hỏi $0 < \lvert\xi - p/q\rvert$. Nếu giữ các tâm, thì mỗi số hữu tỉ sẽ thuộc mọi $U_n$.
2. Một khoảng chứa một số hữu tỉ. Một số hữu tỉ $a/b$ thỏa mãn $\lvert\frac ab - \frac pq\rvert \geq \frac{1}{bq}$ với mọi $p/q \neq \frac ab$, nên nó không phải là số Liouville. Lý do thứ hai: một khoảng có độ đo dương.
3. Cả hai câu trả lời đều là có. Với ba số, áp dụng định lý cho $x - L$. Với một hiệu, viết $x = u + v = u - (-v)$. Nếu $v$ là số Liouville, thì $-v$ cũng vậy.
:::

::: answer chk:dliu-measure
1. Nó lấy $n$ nhỏ nhất với $r^{n(1-\varepsilon)} \leq \frac{1}{2q}$. Với $q$ lớn, $n$ này lớn hơn $n_0$, và ở đó cận dưới $r^{n(1+\varepsilon)}$ của $\lvert l_n\rvert$ là số dương.
2. Ta được $\mu(\xi) \leq 1 + \frac{\log1000}{\log10} = 4$.
3. Cho $\lvert\sqrt2 - p/q\rvert < 1$. Khi đó $\lvert\sqrt2 + p/q\rvert < 2\sqrt2 + 1 < 4$. Tích của hai số này là $\lvert2q^2 - p^2\rvert/q^2 \geq 1/q^2$, vì $\sqrt2$ vô tỉ. Vậy sai số lớn hơn $\frac{1}{4q^2}$. Nếu sai số ít nhất là $1$, thì điều này cũng đúng. Vậy $c = \frac14$ dùng được.
:::

::: answer chk:dliu-hermite
1. Ta có $F(x) = x^2 + 2x + 2$, và $I(t) = 2e^t - t^2 - 2t - 2$.
2. Ở đây $f(x) = x - 1$ và $F(x) = x$. Vậy $Q = 0$ và $P_1 = 1$, và $Qe - P_1 = -1$. Cận trong phần 3 là $e$. Một $s$ nhỏ không cho điều gì có ích.
3. Với $m = 2$, ta có $Q \equiv 2^s$ theo môđun $s$. Vậy $s \nmid Q$ khi và chỉ khi $s \nmid 2^s$, tức là khi và chỉ khi $s$ có một ước nguyên tố lẻ. Nếu $s$ là một lũy thừa của $2$, thì $s \mid Q$.
:::

::: answer chk:dliu-e
1. Điều kiện $p > m$ cho $p \nmid m!$, và $p > \lvert a_0\rvert$ cho $p \nmid a_0$. Cả hai được dùng trong phần “Số $N$ khác $0$”.
2. Chia cho $e$. Hệ thức mới $a_1 + a_2e + \dots + a_me^{m-1} = 0$ có hệ số tự do $a_1 \neq 0$. Nếu $m = 1$, thì nó nói rằng $a_1 = 0$, và điều này sai.
3. Có. Một hệ thức của $e^2$ là một hệ thức của $e$ chỉ có các lũy thừa chẵn. Vậy $e^2$ không phải là số đại số.
:::

::: answer chk:dliu-pi
1. Tập con rỗng có tổng $0$, nên $A \geq 1$. Theo môđun $p$, số nguyên $J/(p-1)!$ là $-A\,l^{np-1}h(0)^p$. Với $A = 0$, số này sẽ là $0$, và ta không suy ra được gì.
2. Bước 3. Số $F(i\pi)$ chỉ là một đa thức theo $i\pi$ với hệ số nguyên. Nói chung, nó không phải là số nguyên. Tổng đối xứng trên mọi $\beta_j$ thì là số nguyên.
3. Cả hai đều siêu việt. Nếu $\sqrt\pi$ là số đại số, thì bình phương $\pi$ của nó cũng vậy. Nếu $\pi^2 + \pi = a$ là số đại số, thì $\pi$ là một nghiệm của $x^2 + x - a$. Các hệ số của đa thức này là số đại số, nên các nghiệm của nó là số đại số.
:::

::: answer chk:dliu-zeta-two
1. Trong Trường hợp 2 của chứng minh của @lem:dliu-sequence, phân số $p/q$ bằng $a_n/b_n$. Khi đó chỉ một cận dưới của dạng mới giữ $\zeta(2)$ ở xa $p/q$. Giới hạn này cho một cận dưới và một cận trên có cùng cơ số $\delta$.
2. Ta khai triển $(1-2x)(1-y) = 1 - y - 2x + 2xy$. Các tích phân của $1$, $y$, $x$ và $xy$, mỗi hàm chia cho $1 - xy$, là $\zeta(2)$, $1$, $1$ và $\zeta(2) - 1$. Vậy $I_1 = \zeta(2) - 1 - 2 + 2(\zeta(2) - 1) = 3\zeta(2) - 5$.
3. Các dạng nguyên có độ lớn $e^{-(\Lambda-D)n(1+o(1))}$ với $D = 2 \cdot 1.1056$. Chúng chỉ tiến đến $0$ nếu $D < \Lambda = 2.4060\ldots$.
:::

::: answer chk:dliu-classes
1. Nó là một số $A$. Định lý Liouville cho $\mu(\xi) \leq 2$, và $\mu(\xi) \geq 2$ đúng với mỗi số vô tỉ. Vậy $w_1(\xi) = 2 - 1 = 1$.
2. Không. Ta có $w_1(\pi) = \mu(\pi) - 1 \leq 48.4$. Điều này không nói gì về các đa thức có bậc cao hơn.
3. Không. Giả sử $L + e$ là một nghiệm của $R \neq 0$ với hệ số nguyên. Khi đó $P(x, y) = R(x + y)$ sẽ là một phương trình đa thức giữa $L$ và $e$, và cả hai số sẽ thuộc cùng một lớp. Nhưng $L$ là một số $U$ và $e$ là một số $S$.
:::

## Bài tập

::: solution exr:dliu-digits
Lấy $2L = \sum_{k \geq 1}2 \cdot 10^{-k!}$. Cắt tổng này sau $k = n$. Ta được một phân số có mẫu số $q = 10^{n!}$. Sai số là số dương và nhỏ hơn $3 \cdot 10^{-(n+1)!}$. Vì $(n+1)! = n \cdot n! + n!$, cận này là $3 \cdot 10^{-n!}q^{-n} < q^{-n}$. Điều này đúng với mỗi $n \geq 1$, nên $2L$ là một số Liouville.
:::

::: solution exr:dliu-linear
Với đồng nhất thức: $F(x) = x + 1$, nên $I(t) = e^tF(0) - F(t) = e^t - t - 1$. Tính trực tiếp bằng tích phân từng phần:
$$ \int_0^te^{t-u}u\,du = \bigl[-e^{t-u}u\bigr]_0^t + \int_0^te^{t-u}\,du = -t + (e^t - 1) . $$
:::

::: solution exr:dliu-e-squared
Giả sử $e^2 = a/b$ với các số nguyên dương $a$ và $b$. Lấy $m = 2$ và một số nguyên tố $s = p$ với $p > 2$ và $p > a$. Đặt $N = bP_2 - aQ$. Theo phần 1 của mệnh đề, $p \mid P_2$, và theo phần 2, $Q \equiv 2^p$ theo môđun $p$. Vậy $N \equiv -a2^p \not\equiv 0$, và $N \neq 0$. Nhưng $N = b(P_2 - Qe^2)$, vì $a = be^2$. Theo phần 3, số này tiến đến $0$ khi $p \to \infty$. Với một $p$ lớn, ta được $0 < \lvert N\rvert < 1$, và đây là một mâu thuẫn.
:::

::: solution exr:dliu-shift
Cho $\xi \in \mathcal{L}$, và cho $a$ và $b \geq 1$ là các số nguyên. Cho $N \geq 1$. Chọn $n \geq N + N\log_2b$ và một phân số với $q \geq 2$ và $0 < \lvert\xi - p/q\rvert < q^{-n}$. Khi đó
$$ \Bigl\lvert\Bigl(\xi + \frac ab\Bigr) - \frac{bp + aq}{bq}\Bigr\rvert = \Bigl\lvert\xi - \frac pq\Bigr\rvert < q^{-n} \leq (bq)^{-N} , $$
vì $q^{n-N} \geq 2^{N\log_2b} = b^N$. Mẫu số $bq$ ít nhất là $2$, và sai số khác $0$. Vậy $\xi + \frac ab$ là một số Liouville.
:::

::: solution exr:dliu-tree
Với một dãy $c = (c_1, c_2, \dots)$ gồm các số $c_k \in \{1, 2\}$, đặt $\xi_c = \sum_kc_k10^{-k!}$. Các dãy này là các đường đi vô hạn của một cây: ở tầng $k$, mỗi đường đi rẽ trái ($1$) hoặc rẽ phải ($2$). Như trong @exr:dliu-digits, khi cắt sau $k = n$, sai số là số dương và nhỏ hơn $3 \cdot 10^{-(n+1)!} < q^{-n}$. Vậy mỗi $\xi_c$ là một số Liouville.

Các đường đi khác nhau cho các số khác nhau. Thật vậy, các chữ số thập phân của $\xi_c$ chỉ là $0, 1, 2$, và một số có không quá một khai triển không có phần đuôi toàn chữ số $9$. Giả sử $c^{(1)}, c^{(2)}, \dots$ là một danh sách mọi đường đi. Đặt $c_k = 3 - c^{(k)}_k$. Đường đi này khác đường đi thứ $k$ ở tầng $k$, nên nó không có trong danh sách. Do đó tập các đường đi không đếm được, và $\mathcal{L}$ cũng vậy.
:::

::: solution exr:dliu-product
Cho $x > 0$. Ánh xạ $t \mapsto x/t$ là một phép đồng phôi của $(0, \infty)$. Tập $G = \mathcal{L} \cap (0, \infty)$ là giao của các tập $U_n \cap (0, \infty)$, và các tập này là mở và trù mật trong $(0, \infty)$. Ánh xạ này biến chúng thành các tập mở trù mật. Vậy $\{x/t : t \in G\}$ cũng là giao của đếm được các tập con mở trù mật của $(0, \infty)$. Khoảng mở $(0, \infty)$ đồng phôi với $\mathbb{R}$. Theo định lý Baire cho khoảng này, hai tập đó có một điểm chung $u$. Khi đó $u$ và $v = x/u$ là các số Liouville, và $uv = x$.
:::

::: solution exr:dliu-rational-powers
Giả sử $e^{a/b}$ là số hữu tỉ. Khi đó lũy thừa bậc $b$ của nó cũng vậy, và $e^a = C/D$ với các số nguyên dương $C$ và $D$. Với một số nguyên tố $p$, đặt $f(x) = x^{p-1}(x-a)^p$. Theo @lem:dliu-hermite-identity
$$ N = \frac{C\,F(0) - D\,F(a)}{(p-1)!} = \frac{D\,I(a)}{(p-1)!} . $$
Theo @lem:dliu-factorials, $F(a)$ chia hết cho $p!$. Ngoài ra, $F(0)/(p-1)!$ là một số nguyên đồng dư với $(-a)^p$ theo môđun $p$, như trong chứng minh của @prop:dliu-hermite-fractions. Vậy $N \equiv C(-a)^p$ theo môđun $p$, và $N \neq 0$ nếu $p > a$ và $p > C$. Trên $[0, a]$, ta có $\lvert f\rvert \leq a^{2p-1}$, nên $\lvert N\rvert \leq Da\,e^aa^{2p-1}/(p-1)!$. Cận này tiến đến $0$ khi $p \to \infty$, và ta có mâu thuẫn.
:::

::: solution exr:dliu-degree-two
Đặt $g(x) = x(x-1)(x-2)$. Với $x = 1 + y$, hàm này là $y^3 - y$, và trên $[-1, 1]$, giá trị tuyệt đối lớn nhất của nó đạt được tại $y^2 = \frac13$. Giá trị đó là $M = \frac{2}{3\sqrt3} = 0.3849\ldots$. Với $m = 2$ và $s = p$, hàm phụ trợ là $f = g^{p-1} \cdot (x-1)(x-2)$, và $0 \leq \lvert(x-1)(x-2)\rvert \leq 2$ trên $[0, 2]$. Vậy ở đó $\lvert f\rvert \leq 2M^{p-1}$.

Đặt $N = a_0Q + a_1P_1 + a_2P_2$, và giả sử $a_0 + a_1e + a_2e^2 = 0$. Như trong @eq:dliu-e-small, nhưng với cận tốt hơn này của $\lvert f\rvert$,
$$ \lvert N\rvert \leq 10(e + 2e^2)\,\frac{2M^{p-1}}{(p-1)!} . $$
Thừa số thứ nhất nhỏ hơn $175$. Vế phải nhỏ hơn $0.33$ với $p = 5$ và nhỏ hơn $0.002$ với $p = 7$. Vậy $N = 0$ trong cả hai trường hợp. Nhưng $N \equiv a_02^p$ theo môđun $p$, trong đó $p > m = 2$. Vì $0 < \lvert a_0\rvert \leq 10$, số $a_0$ không chia hết cho $35$. Vậy có một trong hai số nguyên tố $5$ và $7$ không phải là ước của $a_0$, và với số nguyên tố này, $N \neq 0$. Đây là một mâu thuẫn.
:::

::: solution exr:dliu-sine
Giả sử $\sin1$ là số đại số. Khi đó $\cos1 = \sqrt{1 - \sin^21}$ là số đại số, và $e^i = \cos1 + i\sin1$ cũng vậy. Vậy có một hệ thức $\sum_{k=0}^{m}a_ke^{ik} = 0$ với các số nguyên $a_k$. Ta có $m \geq 1$, và như trong chứng minh của @thm:dliu-e, ta có thể giả sử $a_0 \neq 0$.

Với một số nguyên tố $p$ có $p > m$ và $p > \lvert a_0\rvert$, đặt
$$ f(x) = x^{p-1}\prod_{k=1}^{m}(x - ik)^p, \qquad Q = \frac{F(0)}{(p-1)!}, \qquad P_k = \frac{F(ik)}{(p-1)!} . $$
Các hệ số của $f$ là số nguyên Gauss. Chứng minh của @lem:dliu-factorials dùng được cho chúng và cho các điểm $ik$. Vậy $Q$ và $P_k$ là số nguyên Gauss, mỗi $P_k$ chia hết cho $p$, và $Q$ là $\bigl((-i)^mm!\bigr)^p$ cộng với một bội của $p$. Do đó $N = a_0Q + \sum_ka_kP_k$ là $a_0(-i)^{mp}(m!)^p$ cộng với một bội của $p$ trong $\mathbb{Z}[i]$. Nếu $N$ chia hết cho $p$, thì số nguyên $a_0(m!)^p$ sẽ chia hết cho $p$, vì $(-i)^{mp}$ là một phần tử khả nghịch. Điều này sai, nên $N \neq 0$. Số $\lvert N\rvert^2$ là một số nguyên dương, và do đó $\lvert N\rvert \geq 1$.

Mặt khác, $N = \sum_ka_k(P_k - Qe^{ik}) = -\sum_ka_kI(ik)/(p-1)!$. Trên đoạn thẳng từ $0$ đến $ik$, mỗi thừa số bậc nhất của $f$ có giá trị tuyệt đối không quá $m$. Theo @lem:dliu-hermite-identity, $\lvert I(ik)\rvert \leq ke^km^{(m+1)p-1}$. Vậy $\lvert N\rvert$ nhỏ hơn $1$ với một số nguyên tố $p$ lớn, và ta có mâu thuẫn.
:::

::: solution exr:dliu-chebyshev-quotient
Theo @thm:cheb-legendre-formula, số mũ của một số nguyên tố $p$ trong thương này là $\sum_{k \geq 1}s(30n/p^k)$ với
$$ s(x) = \lfloor x\rfloor - \Bigl\lfloor\frac x2\Bigr\rfloor - \Bigl\lfloor\frac x3\Bigr\rfloor - \Bigl\lfloor\frac x5\Bigr\rfloor + \Bigl\lfloor\frac x{30}\Bigr\rfloor . $$
Số $\lfloor x/i\rfloor$ đếm các bội của $i$ không vượt quá $x$. Vậy ta được $s(x) = \sum_{j \leq x}\varepsilon_j$ với các dấu trong chứng minh của @lem:dliu-lcm. Các dấu khác không luân phiên nhau và bắt đầu bằng $1$, và một chu kỳ từ $1$ đến $30$ có tổng $0$. Vậy $s(x)$ là $0$ hoặc $1$ với mỗi $x > 0$. Mọi số mũ đều ít nhất là $0$, và thương này là một số nguyên.
:::

::: solution exr:dliu-maximum
Gọi $w$ là hàm này. Nó dương trong hình vuông mở. Với $y < 1$, ta có $1 - xy \geq 1 - y$, nên $w \leq x(1-x)y \leq 1 - x$, và cũng có $w \leq x$. Theo tính đối xứng, $w \leq 1 - y$ và $w \leq y$. Vậy $w$ tiến đến $0$ ở biên, kể cả ở góc $(1, 1)$. Do đó $w$ có giá trị lớn nhất trong hình vuông mở, và điểm đạt giá trị đó là một điểm tới hạn.

Các đạo hàm riêng của $\log w$ là
$$ \frac1x - \frac{1}{1-x} + \frac{y}{1-xy}, \qquad \frac1y - \frac{1}{1-y} + \frac{x}{1-xy} . $$
Nhân đạo hàm thứ nhất với $x(1-x)(1-xy)$. Nó bằng $0$ khi và chỉ khi $(1-2x)(1-xy) + xy(1-x) = 0$, tức là $1 - 2x + x^2y = 0$. Tương tự, $1 - 2y + xy^2 = 0$. Hiệu của hai phương trình là $(x-y)(xy - 2) = 0$, và $xy < 1$, nên $x = y$. Khi đó $x^3 - 2x + 1 = (x-1)(x^2 + x - 1) = 0$, và nghiệm duy nhất trong $(0, 1)$ là $v_0 = \frac{\sqrt5-1}{2}$. Với $1 - v_0 = v_0^2$ và $1 - v_0^2 = v_0$, giá trị là $v_0^2(1-v_0)^2/(1-v_0^2) = v_0^6/v_0 = v_0^5$.
:::

::: solution exr:dliu-binomial-sum
Đặt $c_j = (-1)^j\binom nj\binom{n+j}j$, nên $P_n(x) = \sum_jc_jx^j$. Theo @eq:dliu-legendre, $P_n(1-x) = (-1)^nP_n(x)$, vì $x^n(1-x)^n$ không đổi và mỗi lần lấy đạo hàm cho một thừa số $-1$. Đạo hàm cấp $j$ tại $x = 0$ cho $(-1)^jP_n^{(j)}(1) = (-1)^nj!\,c_j$. Mặt khác, $P_n^{(j)}(1)/j! = \sum_kc_k\binom kj$. Vậy
$$ \sum_{k=0}^{n}(-1)^k\binom nk\binom{n+k}k\binom kj = (-1)^{n+j}c_j = (-1)^n\binom nj\binom{n+j}j . $$
Chọn $k$ vật từ $n$ vật của một loại và $k$ vật của một loại khác. Điều này cho $\binom{n+k}k = \sum_j\binom nj\binom k{k-j} = \sum_j\binom nj\binom kj$. Do đó
$$ \sum_{k=0}^{n}(-1)^{n+k}\binom nk\binom{n+k}k^2 = \sum_{j=0}^{n}\binom nj(-1)^n\sum_{k=0}^{n}(-1)^k\binom nk\binom{n+k}k\binom kj = \sum_{j=0}^{n}\binom nj^2\binom{n+j}j = b_n . $$
:::

::: solution exr:dliu-pi-and-e
Giả sử $\pi + e$ và $\pi e$ đều là số đại số. Khi đó đa thức $x^2 - (\pi+e)x + \pi e = (x - \pi)(x - e)$ có hệ số đại số. Vậy các nghiệm của nó là số đại số. Nhưng $\pi$ siêu việt theo @thm:dliu-pi. Do đó ít nhất một trong hai số siêu việt. Chứng minh này không nói đó là số nào.
:::

::: solution exr:dliu-two-bases
Ta sửa chứng minh của @lem:dliu-sequence. Với $\varepsilon \in (0, \frac12)$ cho trước và $n \geq n_0$, ta có $s^{n(1+\varepsilon)} \leq \lvert l_n\rvert \leq r^{n(1-\varepsilon)}$ và $\lvert b_n\rvert \leq R^{n(1+\varepsilon)}$. Vậy $\xi$ vô tỉ như trước. Với một $q$ lớn, gọi $n$ là số nguyên nhỏ nhất với $r^{n(1-\varepsilon)} \leq \frac{1}{2q}$. Trong Trường hợp 1
$$ \lvert b_n\rvert\Bigl\lvert\xi - \frac pq\Bigr\rvert \geq \frac{1}{2q} \geq r^{n(1-\varepsilon)} \geq s^{n(1+\varepsilon)} , $$
và trong Trường hợp 2, vế trái là $\lvert l_n\rvert \geq s^{n(1+\varepsilon)}$. Vậy trong cả hai trường hợp, $\lvert\xi - p/q\rvert \geq (s/R)^{n(1+\varepsilon)}$. Đặt $\lambda = \frac{\log R + \log(1/s)}{\log(1/r)}$, nên $s/R = r^{\lambda}$. Theo @eq:dliu-least-n, $r^n > r(2q)^{-1/(1-\varepsilon)}$. Do đó
$$ \Bigl\lvert\xi - \frac pq\Bigr\rvert \geq r^{n\lambda(1+\varepsilon)} > c\,q^{-\lambda(1+\varepsilon)/(1-\varepsilon)} $$
với một $c > 0$ không phụ thuộc vào $p/q$. Khi $\varepsilon \to 0$, ta được $\mu(\xi) \leq \lambda$. Với $s = r$, đây chính là bổ đề.
:::

::: solution exr:dliu-log-two
*Giá trị.* Đặt $J_k = \int_0^1\frac{x^k}{1+x}\,dx$. Khi đó $J_0 = \log2$ và $J_k = \frac1k - J_{k-1}$. Vậy $(-1)^kJ_k$ là $\log2$ trừ đi một tổng các phân số $\pm\frac1i$ với $i \leq k$. Do đó
$$ I_n = \int_0^1\frac{P_n(x)}{1+x}\,dx = B_n\log2 - A_n, \qquad B_n = \sum_{k=0}^{n}\binom nk\binom{n+k}k, \qquad d_nA_n \in \mathbb{Z} . $$

*Độ lớn.* Lấy tích phân từng phần $n$ lần. Các số hạng ở biên bằng $0$, và đạo hàm cấp $n$ của $\frac{1}{1+x}$ là $(-1)^nn!\,(1+x)^{-n-1}$. Hai dấu triệt tiêu nhau, và
$$ I_n = \int_0^1\Bigl(\frac{x(1-x)}{1+x}\Bigr)^n\frac{dx}{1+x} . $$
Trên $[0, 1]$, hàm trong ngoặc đạt giá trị lớn nhất ở chỗ $1 - 2x - x^2 = 0$, tức là tại $x = \sqrt2 - 1$. Giá trị của nó ở đó là $(\sqrt2-1)^2 = 3 - 2\sqrt2$. Như trong chứng minh của @thm:dliu-beukers, $I_n^{1/n} \to 3 - 2\sqrt2$.

*Các mẫu số.* Với $t > 1$, ta có
$$ B_n = \sum_{k=0}^{n}\binom nkt^k \cdot \binom{n+k}kt^{-k} \leq (1+t)^n\Bigl(1 - \frac1t\Bigr)^{-n-1} . $$
Với $t = 1 + \sqrt2$, thương $\frac{t(1+t)}{t-1}$ là $(1+\sqrt2)^2 = 3 + 2\sqrt2$. Vậy $B_n \leq 2(3 + 2\sqrt2)^n$, vì $1 - \frac1t = 2 - \sqrt2 > \frac12$.

*Bổ đề.* Đặt $\Lambda_2 = \log(3+2\sqrt2) = 1.7627\ldots$ và $D_2 = 1.1056$. Theo @lem:dliu-lcm, các số nguyên $k_n = \lceil e^{D_2n}/d_n\rceil$ thỏa mãn $k_nd_n = e^{D_2n(1+o(1))}$. Các số $k_nd_nB_n$ và $k_nd_nA_n$ là số nguyên. Vậy @lem:dliu-sequence áp dụng được với $r = e^{-(\Lambda_2-D_2)}$ và $R = e^{\Lambda_2+D_2}$, và
$$ \mu(\log2) \leq 1 + \frac{\Lambda_2+D_2}{\Lambda_2-D_2} = 5.36\ldots < 5.37 . $$
:::

::: solution exr:dliu-e-not-liouville
Vì $e$ vô tỉ, $\mu(e) \geq 2$. Để chứng minh $\mu(e) \leq 2$, ta dùng trường hợp $m = 1$ và viết $Q_s$ và $P_s$ cho các số nguyên ứng với cấp $s$.

*Các dạng.* Đặt $l_s = Q_se - P_s = \frac{1}{(s-1)!}\int_0^1e^{1-u}u^{s-1}(u-1)^s\,du$. Hàm dưới dấu tích phân không đổi dấu, và $1 \leq e^{1-u} \leq e$. Tích phân của $u^{s-1}(1-u)^s$ là $\frac{(s-1)!\,s!}{(2s)!}$. Vậy với $\eta_s = \frac{s!}{(2s)!}$
$$ \eta_s \leq \lvert l_s\rvert \leq e\,\eta_s . $$

*Các mẫu số.* Ta có $Q_s = \frac{1}{(s-1)!}\sum_{j=0}^{s}(s-1+j)!\binom sj(-1)^{s-j}$ theo @lem:dliu-factorials. Vậy $\lvert Q_s\rvert \leq 2^s\frac{(2s-1)!}{(s-1)!}$.

*Lập luận của bổ đề.* Cho $p/q$ là một phân số, và gọi $s$ là số nguyên nhỏ nhất với $s \geq 2$ và $e\,\eta_s \leq \frac{1}{2q}$. Ta xét các $q$ lớn đến mức $s \geq 3$. Khi đó $e\,\eta_{s-1} > \frac{1}{2q}$. Đặt $G = 1/\eta_{s-1} = \frac{(2s-2)!}{(s-1)!}$, nên $G < 2eq$. Ta có $Q_s \neq 0$, vì nếu không, $P_s = -l_s$ sẽ là một số nguyên khác $0$ nằm thực sự giữa $-1$ và $1$. Như trong chứng minh của @lem:dliu-sequence, trong cả hai trường hợp, ta có $\lvert Q_s\rvert\lvert e - p/q\rvert \geq \eta_s$. Trong Trường hợp 1, vế trái ít nhất là $\frac{1}{2q} \geq e\,\eta_s$, và trong Trường hợp 2, nó là $\lvert l_s\rvert$. Bây giờ
$$ \frac{1}{\eta_s} = \frac{(2s)!}{s!} = 2(2s-1)G, \qquad \lvert Q_s\rvert \leq 2^s(2s-1)G , $$
và do đó
$$ \Bigl\lvert e - \frac pq\Bigr\rvert \geq \frac{1}{2^{s+1}(2s-1)^2G^2} . $$
Số $G$ là tích của $s - 1$ số nguyên từ $s$ đến $2s - 2$, nên $G \geq s^{s-1}$. Với mỗi $\varepsilon > 0$, thương $2^{s+1}(2s-1)^2/G^{\varepsilon}$ tiến đến $0$ khi $s \to \infty$. Vậy nó bị chặn, và với $G < 2eq$, sai số ít nhất là $c\,q^{-2-\varepsilon}$. Ở đây, $c > 0$ chỉ phụ thuộc vào $\varepsilon$. Theo @prop:dliu-measure-exponent, $\mu(e) \leq 2 + \varepsilon$ với mỗi $\varepsilon > 0$.
:::

::: solution exr:dliu-least-prime
Hàm `LeastPrime` của gói `examples/T8/hermite` đi qua các số nguyên tố $p$ với $p > m$ và $p > \lvert a_0\rvert$. Nó lấy số đầu tiên mà với số đó vế phải của @eq:dliu-e-small nhỏ hơn $1$. Giai thừa được tính qua lôgarit của nó.

| Đa thức | $m$ | Số nguyên tố nhỏ nhất |
| --- | --- | --- |
| $x^2 - 3x + 1$ | $2$ | $29$ |
| $3x - 8$ | $1$ | $11$ |
| $7x - 19$ | $1$ | $23$ |
| $x^2 - 2x - 2$ | $2$ | $29$ |

Với $3x - 8$ và $7x - 19$, cận này nhỏ sớm hơn nhiều. Ở đó, điều kiện $p > \lvert a_0\rvert$ quyết định.
:::

::: solution exr:dliu-lean
Hàm $G(u) = -e^{t-u}F(u)$ có đạo hàm $e^{t-u}(F(u) - F'(u)) = e^{t-u}f(u)$, vì $F = f + F'$. Định lý cơ bản của giải tích cho $G(t) - G(0)$.

```lean
import Mathlib.Algebra.Polynomial.SumIteratedDerivative
import Mathlib.Analysis.Calculus.Deriv.Polynomial
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Topology.Algebra.Polynomial

example (f : Polynomial ℝ) (t : ℝ) :
    ∫ u in (0 : ℝ)..t, Real.exp (t - u) * f.eval u =
      Real.exp t * f.sumIDeriv.eval 0 - f.sumIDeriv.eval t := by
  have hF (u : ℝ) :
      f.sumIDeriv.eval u = f.eval u + f.sumIDeriv.derivative.eval u := by
    rw [← Polynomial.eval_add, ← Polynomial.sumIDeriv_eq_self_add]
  have hG : ∀ u ∈ Set.uIcc 0 t,
      HasDerivAt (fun u => -(Real.exp (t - u) * f.sumIDeriv.eval u))
        (Real.exp (t - u) * f.eval u) u := by
    intro u _
    have he : HasDerivAt (fun u => Real.exp (t - u)) (Real.exp (t - u) * -1) u :=
      ((hasDerivAt_id u).const_sub t).exp
    refine (he.mul (f.sumIDeriv.hasDerivAt u)).neg.congr_deriv ?_
    rw [hF u]
    ring
  have hc : Continuous fun u => Real.exp (t - u) * f.eval u :=
    (Real.continuous_exp.comp (continuous_const.sub continuous_id)).mul
      (Polynomial.continuous f)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hG (hc.intervalIntegrable 0 t)]
  simp
  ring
```
:::
