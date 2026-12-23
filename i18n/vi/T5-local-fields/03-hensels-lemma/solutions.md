---
title: "Lời giải"
source: content/T5-local-fields/03-hensels-lemma/solutions.md
source_hash: "c5efcf5a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lhen-opening
1. Các nghiệm là $42, 44, 169$ modulo $256$, nên modulo $8$ chúng là $2$, $4$ và $1$. Các nghiệm $0$ và $6$ không phải là rút gọn của một nghiệm trong $\mathbb{Z}_2$.
2. Theo hệ số của $x^2$, tổng các nghiệm là $-1$, và $255 \equiv -1 \pmod{256}$.
3. Modulo $2$, nghiệm là $1$; modulo $4$, các nghiệm là $1$ và $3$; và modulo $8$ không có nghiệm nào, vì các bình phương modulo $8$ là $0, 1, 4$. Vậy $x^2 - 5$ không có nghiệm trong $\mathbb{Z}_2$.
:::

::: answer chk:lhen-factorization
1. Gọi $s, t$ là các chữ số tiếp theo. Với tích $(x^2 + 7 + 25s)(x^2 + 18 + 25t)$, ta cần $s + t \equiv -1$ và $18s + 7t \equiv -5 \equiv 0 \pmod 5$, vì $126 = 1 + 5 \cdot 25$. Từ đó ta được $s = 2$, $t = 2$ và $(x^2 + 57)(x^2 + 68)$.
2. Ta có $x^2 - 6 \equiv (x - 1)(x + 1)$. Vậy $x^2 - 6 = (x - \rho)(x + \rho)$ với $\rho \equiv 1 \pmod 5$ và $\rho^2 = 6$. Với $x^2 - 5 \equiv x^2$, mọi phép phân tích thành các nhân tử nguyên tố cùng nhau đều có một nhân tử hằng số, và định lý không cho điều gì mới.
3. Khi đó $g$ là một phần tử khả nghịch của $\mathcal{O}$ và $h = g^{-1}f$. Điều này đúng mà không cần định lý.
:::

::: answer chk:lhen-ends
1. Hệ số ở giữa là lớn nhất, nên đa thức phân tích được. Các nghiệm có các giá trị tuyệt đối $\lvert 14/3 \rvert = \frac17$ và $\lvert 3/7 \rvert = 7$, nên chúng khác nhau.
2. $\lvert f(0) \rvert > 1$, và không có hệ số nào khác có giá trị tuyệt đối lớn hơn.
3. Không. Ta có $\lvert \frac13 \rvert_3 = 3$, còn các hệ số ở hai đầu có các giá trị tuyệt đối $1$ và $\frac13$.
:::

::: answer chk:lhen-roots
1. Cả bốn. Đạo hàm $2a - 1$ luôn khả nghịch, và $a^2 - a + 4$ luôn chẵn. Các giá trị ban đầu $0$ và $2$ cho nghiệm chẵn, bằng $0$ modulo $4$. Tổng các nghiệm là $1$, nên $1$ và $3$ cho nghiệm bằng $1$ modulo $4$.
2. Trường thặng dư là $\mathbb{F}_9$, nên có $8$ căn.
3. Mọi phần tử của $1 + \mathfrak{m}$ là lập phương, vì $3$ khả nghịch. Một phần tử khả nghịch là lập phương chỉ khi lớp của nó trong $\mathbb{F}_4^\times$ là lập phương. Nhóm này có cấp $3$, nên chỉ các phần tử khả nghịch trong $1 + \mathfrak{m}$ là lập phương.
:::

::: answer chk:lhen-several
1. Định thức là $2x^2 - 2y^2$, và tại $(1, 2)$ nó bằng $-6$, một phần tử khả nghịch. Tại đó hai đa thức có các giá trị $0$ và $-5$. Vậy ta áp dụng được @thm:lhen-several với $\lvert J \rvert = 1$, và có đúng một nghiệm với $\lVert \xi - (1, 2) \rVert < 1$.
2. Kết thức bằng $(-2 + 3)^2 = 1$. Vậy hai nhân tử nguyên tố cùng nhau modulo mọi số nguyên tố, và trên $\mathbb{Z}_5$ chúng được nâng theo đúng một cách.
3. Sai số là $c$ và kết thức là $2$. Điều kiện là $\lvert c \rvert < \frac14$, nên $c \in 8\mathbb{Z}_2$.
:::

::: answer chk:lhen-congruences
1. Modulo $3$ có $4$ nghiệm $(0, \pm1)$ và $(\pm1, 0)$, và tất cả đều trơn. Vậy các số cần tìm là $4$, $12$ và $36$.
2. Từ $4 \mid x^2 - 2y^2$, ta suy ra $x$ chẵn, rồi $4 \mid 2y^2$, và $y$ chẵn. Theo @prop:lhen-compactness, phương trình chỉ có nghiệm $(0, 0)$, nên $2$ không phải là một bình phương trong $\mathbb{Q}_2$.
3. Đạo hàm $2x$ bằng $0$ modulo $2$ tại mỗi nghiệm, nên không có nghiệm nào trơn.
:::

::: answer chk:lhen-henselian
1. Có. Iđêan tối đại là $0$, và phép rút gọn không thay đổi gì.
2. Lấy $x^2 - 17$ và $a = 1$. Khi đó $\lvert -16 \rvert_2 = \frac1{16} < \frac14 = \lvert 2 \rvert_2^2$, nhưng $17$ không phải là một bình phương trong $\mathbb{Q}$.
3. Các bình phương trong $\mathbb{F}_7^\times$ là $1, 2, 4$. Vậy $A$ chứa một căn bậc hai của $2$ và của $15 \equiv 1$, và không chứa căn bậc hai nào của $3$.
:::

::: answer chk:lhen-computing
1. Ta cần $2^{10} = 1024 \geq 1000$, nên cần $10$ bước. Chứng minh từng bước cần $999$ bước.
2. Nó bất khả quy. Bậc của một nhân tử trên $\mathbb{Z}$ là tổng của một số trong các số $2, 3$ và cũng là tổng của một số trong các số $1, 4$. Chỉ có $0$ và $5$ thỏa mãn cả hai điều kiện.
3. Modulo $5$, nó là $x^4 - 1 = (x - 1)(x + 1)(x - 2)(x + 2)$. Các tích $(x - 1)(x - 2) \equiv x^2 + 2x + 2$ và $(x + 1)(x + 2) \equiv x^2 - 2x + 2$ là các nhân tử trên $\mathbb{Z}$.
:::

## Bài tập

::: solution exr:lhen-root-minus-one
Ta có $5^2 = 25 = -1 + 2 \cdot 13$. Với $x = 5 + 13s$, điều kiện modulo $13^2$ là $2 + 10s \equiv 0 \pmod{13}$, nên $s = 5$ và $x = 70$. Trong bước tiếp theo, $70^2 + 1 = 4901 = 29 \cdot 13^2$, và $29 + 140s \equiv 0 \pmod{13}$ cho $s = 1$ và $x = 239$. Bây giờ $239^2 + 1 = 57122 = 2 \cdot 13^4$, nên chữ số tiếp theo là $0$. Một căn là
$$ 5 + 5 \cdot 13 + 1 \cdot 13^2 + 0 \cdot 13^3 + \cdots . $$
Căn kia là số đối của nó, tức là $28561 - 239 = 28322 = 8 + 7 \cdot 13 + 11 \cdot 13^2 + 12 \cdot 13^3$ modulo $13^4$.
:::

::: solution exr:lhen-cubes-seven
Số $7$ không phải là lập phương, vì cấp $1$ của nó không chia hết cho $3$. Một phần tử khả nghịch $u$ là lập phương khi và chỉ khi lớp của nó trong $\mathbb{F}_7^\times$ là lập phương, vì các nghiệm của $x^3 - \bar u$ là nghiệm đơn. Các lập phương ở đó là $\pm1$. Vậy $6 \equiv -1$ và $8 = 2^3$ là lập phương, còn $2$ thì không.
:::

::: solution exr:lhen-factor-three
Modulo $3$, đa thức là $x^3 - x = x(x - 1)(x + 1)$. Các nhân tử này nguyên tố cùng nhau. Ta tìm nghiệm modulo $27$ trong mỗi lớp. Các giá trị tại $0, 3, 6$ là $6, 30, 216$, và $216 = 8 \cdot 27$, nên $6$ là một nghiệm modulo $27$. Bằng cách tương tự, ta tìm được $25$ và $23$. Tổng là $54 \equiv 0$, đúng như phải có, và
$$ x^3 - x + 6 \equiv (x - 6)(x - 25)(x - 23) \equiv (x - 6)(x + 2)(x + 4) \pmod{27} . $$
:::

::: solution exr:lhen-no-simple-root
Lấy $f(x) = x^2 - 17$. Modulo $2$, nó là $(x + 1)^2$. Nó bất khả quy trên $\mathbb{Q}$, và nó có một nghiệm trong $\mathbb{Z}_2$, vì $\lvert 17 - 1 \rvert_2 < \lvert 2 \rvert_2^2$ (@prop:lhen-powers).
:::

::: solution exr:lhen-artin-schreier
Một nghiệm trong $\mathbb{Q}_2$ nằm trong $\mathbb{Z}_2$, vì đa thức có hệ số cao nhất 1 và các hệ số trong $\mathbb{Z}_2$. Với mỗi $x \in \mathbb{Z}_2$, số $x^2 + x$ là chẵn. Vậy nếu có nghiệm thì $a$ phải chẵn. Nếu $a$ chẵn thì rút gọn là $x(x + 1)$ với hai nghiệm đơn, và cả hai đều được nâng.

Đa thức có nghiệm khi và chỉ khi biệt thức $1 - 4a$ của nó là một bình phương. Vậy một phần tử khả nghịch có dạng $1 - 4a$ là bình phương khi và chỉ khi $a$ chẵn, tức là khi phần tử đó bằng $1$ modulo $8$. Các phần tử khả nghịch bằng $3$ modulo $4$ không phải là bình phương modulo $4$. Từ đó ta được các bình phương trong số các phần tử khả nghịch của $\mathbb{Z}_2$ mà không cần chia cho $2$.
:::

::: solution exr:lhen-not-integral
Đặt $g(y) = y^nf(1/y)/a_0 = y^n + \frac{a_1}{a_0}y^{n - 1} + \dots + \frac{a_{n - 1}}{a_0}y + \frac1{a_0}$. Nó bất khả quy, vì một phép phân tích $g(y)$ cho một phép phân tích $f(x)$. Hạng tử tự do của nó nằm trong $p\mathbb{Z}_p$. Theo phần 2 của @cor:lhen-ends, $g(y) \in \mathbb{Z}_p[y]$. Ta viết $\bar g = y^rh_1$ với $h_1(0) \neq 0$ và $r \geq 1$. Nếu $r < n$ thì @thm:lhen-factorization cho một nhân tử bậc $r$. Vậy $\bar g = y^n$, và $\lvert a_i/a_0 \rvert < 1$ với $1 \leq i \leq n - 1$.

Một ví dụ là $f(x) = x^3 + p^{-1}x^2 + p^{-2}x + p^{-4}$, với $g(y) = y^3 + p^2y^2 + p^3y + p^4$. Một đa thức bậc $3$ không có nghiệm thì bất khả quy. Giả sử $g(y) = 0$ và gọi $s$ là cấp của $y \in \mathbb{Q}_p$. Bốn hạng tử có các cấp $3s$, $2 + 2s$, $3 + s$ và $4$. Với $s \leq 1$, cấp thứ nhất nhỏ hơn mọi cấp khác, và với $s \geq 2$, cấp cuối cùng nhỏ hơn mọi cấp khác. Vậy tổng khác $0$.
:::

::: solution exr:lhen-quartic-every-prime
Trên $\mathbb{Q}$, ta dùng tiêu chuẩn Eisenstein cho $(x + 1)^4 + 1 = x^4 + 4x^3 + 6x^2 + 4x + 2$ tại $2$. Modulo $2$, ta có $x^4 + 1 = (x^2 + 1)^2$. Cho $p$ lẻ. Nếu $-1$ và $2$ không phải là bình phương modulo $p$ thì tích $-2$ của chúng là một bình phương. Vậy có $r$ với $r^2 = -1$, $2$ hoặc $-2$, và trong ba trường hợp này
$$ x^4 + 1 = (x^2 + r)(x^2 - r) , \quad (x^2 + rx + 1)(x^2 - rx + 1) , \quad (x^2 + rx - 1)(x^2 - rx - 1) . $$
:::

::: solution exr:lhen-hyperbola
Modulo $p$, phương trình là $xy = 0$ với $2p - 1$ nghiệm. Các đạo hàm là $y$ và $x$, nên mọi nghiệm trừ $(0, 0)$ đều trơn. Với $n \geq 2$, không có nghiệm nào nằm trên $(0, 0)$, vì khi đó $xy$ chia hết cho $p^2$ còn $p$ thì không. Vậy theo @prop:lhen-smooth, có $2(p - 1)p^{n - 1}$ nghiệm modulo $p^n$. Quy tắc không đúng tại $(0, 0)$, trên điểm này có $0$ nghiệm chứ không phải $p$.
:::

::: solution exr:lhen-roots-power-series
Đó là các phần tử của $\mathbb{F}_q^\times$. Giả sử $\zeta^n = 1$ với $n = p^rm$ và $p \nmid m$. Khi đó $(\zeta^m - 1)^{p^r} = \zeta^n - 1 = 0$, nên $\zeta^m = 1$. Theo @prop:lhen-roots-of-unity, có đúng $q - 1$ căn của đơn vị có cấp nguyên tố cùng nhau với $p$. $q - 1$ hằng số khác không là các căn như vậy.
:::

::: solution exr:lhen-accuracy
1. Theo @prop:lhen-newton, $\lvert \xi - a \rvert = \lvert f(a) \rvert/\lvert 2a \rvert = \lvert 2a \rvert\,t$. Đây là khẳng định với $n = 0$. Bước Newton là $a_{n + 1} = \frac12(a_n + u/a_n)$ với $u = \xi^2$, nên
$$ a_{n + 1} - \xi = \frac{(a_n - \xi)^2}{2a_n} . $$
Ta có $\lvert a_n - a \rvert < \lvert 2a \rvert \leq \lvert a \rvert$, nên $\lvert a_n \rvert = \lvert a \rvert$. Bằng quy nạp, $\lvert \xi - a_{n + 1} \rvert = \lvert 2a \rvert^2t^{2^{n + 1}}/\lvert 2a \rvert$.
2. Ở đây $f(3) = 7$ và $f'(3) = 6$, nên $t = \frac17$ và $\lvert \xi - a_n \rvert = 7^{-2^n}$. Ta cần $2^n \geq 100$, nên cần $7$ bước. Chúng cho đúng $128$ chữ số. Bước đầu tiên cho $\frac{11}6$, với $(\frac{11}6)^2 - 2 = \frac{49}{36}$.
:::

::: solution exr:lhen-selmer-small
*Số nguyên tố $2$.* Đặt $y = 0$, $z = 1$. Phương trình $3x^3 + 5 = 0$ có nghiệm đơn $1$ modulo $2$.

*Số nguyên tố $5$.* Đặt $z = 0$, $y = 1$. Modulo $5$, phương trình $3x^3 + 4 = 0$ có nghiệm $3$, vì $3 \cdot 27 + 4 = 85$. Đạo hàm $9 \cdot 9$ khác $0$ modulo $5$.

*Số nguyên tố $3$.* Đặt $x = 0$, $z = 1$. Với $f(y) = 4y^3 + 5$ và $a = 7$, ta có $f(7) = 1377 = 3^4 \cdot 17$ và $f'(7) = 12 \cdot 49$. Vậy $\lvert f(7) \rvert_3 = 3^{-4} < 3^{-2} = \lvert f'(7) \rvert_3^2$, và @prop:lhen-newton cho một nghiệm.

Phương trình cũng có nghiệm thực với $z = 0$ và $x^3 = -\frac43y^3$. Selmer chứng minh rằng nó không có nghiệm hữu tỉ nào khác $(0, 0, 0)$ [@selmer1951].
:::

::: solution exr:lhen-selmer-large
Theo @prop:lhen-smooth, chỉ cần tìm một nghiệm modulo $p$ khác $(0, 0, 0)$. Nếu ở nghiệm đó $x \neq 0$ thì đạo hàm $9x^2$ khác $0$, và với $y$ và $z$ cũng tương tự.

Nếu $p \equiv 2 \pmod 3$ thì $3$ nguyên tố cùng nhau với $p - 1$ và mọi phần tử của $\mathbb{F}_p$ là lập phương. Lấy $y = 1$, $z = 0$ và $x^3 = -\frac43$.

Cho $p \equiv 1 \pmod 3$ và đặt $n = \frac{p - 1}3$. Giả sử hai trong các hệ số $3, 4, 5$ nằm trong cùng một lớp kề của $C_0$, và gọi chúng là $a$ và $b$. Khi đó $-b/a$ là lập phương, vì $-1 = (-1)^3$. Vậy $ax^3 + b = 0$ có một nghiệm, với tọa độ thứ ba bằng $0$.

Bây giờ giả sử ba hệ số nằm trong ba lớp kề khác nhau. Ta cần $u \in C_0$, $v \in C_1$ và $w \in C_2$ với $u + v + w = 0$. Khi đó mỗi số hạng có dạng hệ số nhân với một lập phương. Ta chia cho $u$ và dùng $-1 \in C_0$. Vậy ta cần một $v \in C_1$ với $v + 1 \in C_2$.

Gọi $N_{ij}$ là số các $v \in C_i$ với $v + 1 \in C_j$, trong đó các chỉ số được lấy modulo $3$. Ánh xạ $v \mapsto -1 - v$ cho $N_{ij} = N_{ji}$. Ánh xạ $v \mapsto 1/v$ cho $N_{ij} = N_{-i, j - i}$, vì $1 + \frac1v = \frac{v + 1}v$. Vậy
$$ N_{11} = N_{20} = N_{02} , \qquad N_{10} = N_{01} . $$
Tổng của $N_{0j}$ theo $j$ là $n - 1$, vì phải bỏ $v = -1$, và tổng của $N_{1j}$ là $n$. Vậy
$$ N_{12} = n - N_{01} - N_{02} = N_{00} + 1 \geq 1 . $$
:::

::: solution exr:lhen-factor-digits
Đặt $G = g - g^*$ và $H = h - h^*$. Bậc của $g$ và $g^*$ bằng nhau, nên $\deg G < \deg g$. Ta có
$$ f - f^* = gH + h^*G . $$
Gọi $c$ là một hệ số của $G$ hoặc $H$ có giá trị tuyệt đối lớn nhất. Trường hợp $c = 0$ là tầm thường. Đẳng thức trên cho $\lVert f - f^* \rVert \leq \lvert c \rvert$. Giả sử bất đẳng thức này là ngặt. Ta chia cho $c$ và rút gọn. Gọi $G_1, H_1 \in k[x]$ là các rút gọn của $G/c$ và $H/c$, không đồng thời bằng $0$. Ta được $\bar gH_1 = -\bar hG_1$. Vì $\bar g$ và $\bar h$ nguyên tố cùng nhau, $\bar g$ là ước của $G_1$. Xét bậc, ta có $G_1 = 0$, rồi $H_1 = 0$. Đây là một mâu thuẫn.

Vậy $f$ modulo $\pi^m$ xác định tất cả $m$ chữ số của các hệ số của cả hai nhân tử. Nó không xác định thêm chữ số nào, vì một thay đổi của $g$ ở chữ số tiếp theo chỉ làm thay đổi $f$ ở chữ số tiếp theo.
:::

::: solution exr:lhen-liouville
Giả sử $f(x) \in \mathbb{Z}[x]$ khác không, có bậc $d$ và $f(\xi) = 0$, và gọi $C$ là tổng các giá trị tuyệt đối của các hệ số của nó. Các số nguyên $s_N$ đôi một khác nhau, nên $f(s_N) \neq 0$ khi $N$ đủ lớn. Trong $\mathbb{Z}_p$, số $s_N - \xi$ là ước của $f(s_N) - f(\xi) = f(s_N)$. Vậy $p^{(N + 1)!}$ là ước của $f(s_N)$, và
$$ p^{(N + 1)!} \leq \lvert f(s_N) \rvert \leq C s_N^d \leq C(2p^{N!})^d $$
với giá trị tuyệt đối thông thường của $\mathbb{R}$. Vậy $(N + 1)! - dN! = N!\,(N + 1 - d)$ bị chặn, và điều này sai.
:::

::: solution exr:lhen-algebraic-series
1. Các phần tử của $\mathbb{Q}((t))$ đại số trên $\mathbb{Q}(t)$ tạo thành một trường $K_0$ với $t \in K_0$. Vành $A$ là vành định giá của trường này, với nhóm giá trị của $\mathbb{Q}((t))$ và với trường thặng dư $\mathbb{Q} \subset A$. Cho $f(x) \in A[x]$ có hệ số cao nhất 1 và có một nghiệm đơn modulo $t$. Nghiệm này được nâng thành một nghiệm trong vành đầy đủ $\mathbb{Q}[[t]]$. Nghiệm được nâng đại số trên $K_0$, nên nó đại số trên $\mathbb{Q}(t)$ và nằm trong $A$.
2. Đa thức $x^2 - (1 + t)$ có nghiệm đơn $1$ modulo $t$, nên nó có một nghiệm trong $A$. Giả sử $e(t)$ là đại số, với đa thức tối tiểu $x^d + c_{d - 1}x^{d - 1} + \dots + c_0$ trên $\mathbb{Q}(t)$. Ta thay $x = e(t)$ và lấy đạo hàm với $e' = e$. Sau đó ta trừ đi $d$ lần chính phương trình đó. Ta được
$$ \sum_{i < d} \bigl( c_i' + (i - d)c_i \bigr)e^i = 0 . $$
Bậc $d$ là nhỏ nhất, nên mọi hệ số bằng $0$, và $c_0' = dc_0$. Ở đây $c_0 \neq 0$, vì $e \neq 0$. Với một thương của hai đa thức, hiệu giữa bậc của tử số và bậc của mẫu số ở đạo hàm nhỏ hơn ở chính hàm đó, hoặc đạo hàm bằng $0$. Vậy không thể có $c_0' = dc_0$.
3. Các đa thức theo $t$ nằm trong $A$, và các tổng riêng của $e(t)$ hội tụ tới $e(t) \notin A$. Chứng minh thứ hai giống như trong @prop:lhen-algebraic: $\mathbb{Q}(t)$ đếm được, nên $A$ đếm được. Vành $\mathbb{Q}[[t]]$ không đếm được, và $A$ trù mật trong vành này.
:::

::: solution exr:lhen-near-polynomials
*Đưa về các hệ số nguyên.* Chọn $r \geq 0$ với $p^{r(n - i)}a_i \in \mathbb{Z}_p$ với mỗi hệ số $a_i$ của $f(x)$. Khi $\lVert f - g \rVert \leq 1$, điều này cũng đúng với $g(x)$. Các đa thức $p^{rn}f(x/p^r)$ và $p^{rn}g(x/p^r)$ có các nghiệm được nhân với $p^r$, và khoảng cách giữa chúng không vượt quá $\lVert f - g \rVert$. Vậy ta có thể giả sử $f, g \in \mathbb{Z}_p[x]$. Khi đó mọi nghiệm trong $\mathbb{Q}_p$ đều nằm trong $\mathbb{Z}_p$.

*Ở gần các nghiệm.* Gọi $\xi_1, \dots, \xi_s$ là các nghiệm của $f(x)$ trong $\mathbb{Z}_p$, và gọi $B_i$ là đĩa $\lvert x - \xi_i \rvert < \lvert f'(\xi_i) \rvert$. Theo @prop:lhen-newton, $\xi_i$ là nghiệm duy nhất của $f(x)$ trong $B_i$. Hai đĩa có điểm chung thì lồng nhau, nên các $B_i$ rời nhau. Gọi $\delta$ là số nhỏ nhất trong các $\lvert f'(\xi_i) \rvert$, hoặc $1$ nếu $s = 0$, và giả sử $\lVert f - g \rVert < \delta^2$. Khi đó $\lvert g'(\xi_i) \rvert = \lvert f'(\xi_i) \rvert \geq \delta$ và $\lvert g(\xi_i) \rvert < \delta^2$. Vậy $g(x)$ có đúng một nghiệm trong $B_i$.

*Ở xa các nghiệm.* Tập $\mathbb{Z}_p$ sau khi bỏ các đĩa $B_i$ là đóng, nên nó compact. Nếu nó rỗng thì chứng minh kết thúc. Nếu không, $\lvert f(x) \rvert$ có một giá trị nhỏ nhất $\mu > 0$ trên tập này. Khi $\lVert f - g \rVert < \mu$, đa thức $g(x)$ không có nghiệm nào ở đó. Vậy $\varepsilon = \min(\delta^2, \mu)$ là đủ.

Đa thức $x^2$ có một nghiệm. Ở gần nó, $x^2 - p^{2r}$ có hai nghiệm, và $x^2 - p^{2r + 1}$ không có nghiệm nào.
:::

::: solution exr:lhen-no-compactness
1. Việc $a \in C_m$ hay không chỉ phụ thuộc vào $a$ modulo $t$. Vậy $C_m$ và phần bù của nó là các hợp của các lớp, và cả hai đều mở. Không có số nguyên $n$ nào thỏa mãn $n \geq m$ với mọi $m$, nên giao là rỗng. Vậy $\mathcal{O}$ không compact. Trong chứng minh, các tập $Z_m$ vẫn đóng, khác rỗng và lồng nhau, nhưng có vô hạn lớp modulo $t^m$, và bước cuối cùng không đúng nữa.
2. Các đa thức $f$ và $f'$ nguyên tố cùng nhau trên $\mathbb{Q}((t))$. Sau khi nhân với một mẫu số chung, có $u, v \in \mathcal{O}[x]$ và một $c \in \mathcal{O}$ khác không với $uf + vf' = c$. Chọn $m$ với $\lvert t \rvert^m < \lvert c \rvert^2$ và $a \in \mathcal{O}$ với $\lvert f(a) \rvert \leq \lvert t \rvert^m$. Khi đó $\lvert u(a)f(a) \rvert < \lvert c \rvert$, nên $\lvert f'(a) \rvert \geq \lvert v(a)f'(a) \rvert = \lvert c \rvert$. Bây giờ $\lvert f(a) \rvert < \lvert c \rvert^2 \leq \lvert f'(a) \rvert^2$, và @prop:lhen-newton cho một nghiệm.
:::

::: solution exr:lhen-two-absolute-values
Giả sử $K$ không đóng tách được. Khi đó có một đa thức tách được bất khả quy $g(x) \in K[x]$ bậc $n \geq 2$ có hệ số cao nhất 1. Trường $K$ vô hạn, vì nó có một giá trị tuyệt đối không tầm thường. Đặt $h(x) = (x - c_1) \cdots (x - c_n)$ với các $c_i \in K$ khác nhau. Ta áp dụng định lý xấp xỉ yếu (@thm:labs-weak-approximation) cho mỗi hệ số. Với mỗi $\varepsilon > 0$, có một $f(x) \in K[x]$ bậc $n$ có hệ số cao nhất 1 với
$$ \lVert f - g \rVert_1 < \varepsilon , \qquad \lVert f - h \rVert_2 < \varepsilon . $$

*Giá trị tuyệt đối thứ hai.* Như trong @exr:lhen-near-polynomials, ta thay $x$ bằng $x/b$ với một $b \in K^\times$ thích hợp, và giả sử $h, f$ có các hệ số trong $\mathcal{O}_2$. Ta có $h(c_1) = 0 \neq h'(c_1)$. Nếu $\varepsilon$ đủ nhỏ thì $\lvert f'(c_1) \rvert_2 = \lvert h'(c_1) \rvert_2$ và $\lvert f(c_1) \rvert_2 < \lvert f'(c_1) \rvert_2^2$. Theo phần 3 của @thm:lhen-henselian, $f(x)$ có một nghiệm $\eta \in K$.

*Giá trị tuyệt đối thứ nhất.* Ta lại có thể giả sử $g, f$ có các hệ số trong $\mathcal{O}_1$. Vì $f(x)$ có hệ số cao nhất 1, $\eta \in \mathcal{O}_1$, và $\lvert g(\eta) \rvert_1 = \lvert (g - f)(\eta) \rvert_1 < \varepsilon$. Như trong @exr:lhen-no-compactness, có một đẳng thức $ug + vg' = c \neq 0$ với $u, v \in \mathcal{O}_1[x]$. Khi $\varepsilon \leq \lvert c \rvert_1^2$, đẳng thức này cho $\lvert g(\eta) \rvert_1 < \lvert g'(\eta) \rvert_1^2$. Vậy $g(x)$ có một nghiệm trong $K$, theo phần 3 của @thm:lhen-henselian. Nhưng $g(x)$ bất khả quy và có bậc ít nhất là $2$. Đây là một mâu thuẫn.

Trường $\mathbb{Q}_p$ không đóng tách được, vì $x^2 - p$ bất khả quy. Vậy nếu không phân biệt các giá trị tuyệt đối tương đương thì giá trị tuyệt đối $p$-adic là giá trị tuyệt đối phi Archimedes không tầm thường duy nhất mà đối với nó $\mathbb{Q}_p$ đầy đủ. Một giá trị tuyệt đối Archimedes cũng không thể có. Theo @thm:labs-archimedean, khi đó trường sẽ đẳng cấu với $\mathbb{R}$ hoặc $\mathbb{C}$. Trường thứ nhất không có căn bậc hai của $1 - 4p$, và trường thứ hai có một nghiệm của $x^2 - p$. Schmidt chứng minh định lý này cho các trường đầy đủ [@schmidt1933].
:::

::: solution exr:lhen-compute-degree-twelve
Modulo $3$, $5$ và $7$, rút gọn có một nhân tử bội. Modulo $11$, nó không có nhân tử bội, và là tích của $5$ nhân tử bất khả quy có các bậc $1, 2, 2, 3, 4$:
$$ (x + 6)(x^2 + 4x + 8)(x^2 + x + 4)(x^3 - x + 3)(x^4 + x^2 + x + 2) . $$
Ở đây $M = 30$, nên mọi hệ số của các nhân tử trên $\mathbb{Z}$ đều nhỏ hơn $32^{12} = 2^{60}$. Ta cần $11^n > 2^{61}$, và $n = 18$ là số $n$ đầu tiên như vậy. Ta kiểm tra lần lượt từng nhân tử đã nâng. Khi nâng hai nhân tử cuối, ta lại được $x^3 - x + 3$ và $x^4 + x^2 + x + 2$, và cả hai đều là ước của đa thức. Ba nhân tử đầu sau khi nâng có các hệ số với $18$ chữ số trở lên. Chẳng hạn, nhân tử đầu tiên là
$$ x - 681982148453077202 , $$
và hạng tử tự do của nó không phải là ước của $30$. Vậy không có nhân tử nào trong ba nhân tử này là nhân tử trên $\mathbb{Z}$. Nếu tích của chúng có một nhân tử thực sự thì một trong ba nhân tử hoặc tích của hai nhân tử còn lại sẽ là một nhân tử. Trong cả hai trường hợp, một trong ba nhân tử sẽ là ước. Vậy chỉ cần $5$ lần kiểm tra, và nhân tử thứ ba là thương:
$$ (x^3 - x + 3)(x^4 + x^2 + x + 2)(x^5 + 2x^3 - x^2 + 5) . $$
:::

::: solution exr:lhen-lean-simple-root
Định lý `hensels_lemma` của Mathlib là @prop:lhen-newton cho $\mathbb{Z}_p$. Nó dùng `Polynomial.aeval`, ở đây chính là `Polynomial.eval`.

```lean
import Mathlib.NumberTheory.Padics.Hensel

open Polynomial

theorem simple_root_lifts (p : ℕ) [Fact p.Prime] (f : Polynomial ℤ_[p]) (a : ℤ_[p])
    (h0 : ‖f.eval a‖ < 1) (h1 : ‖f.derivative.eval a‖ = 1) :
    ∃ z : ℤ_[p], f.eval z = 0 ∧ ‖z - a‖ < 1 := by
  have h : ‖f.aeval a‖ < ‖f.derivative.aeval a‖ ^ 2 := by
    simpa [Polynomial.coe_aeval_eq_eval, h1] using h0
  obtain ⟨z, hz, hza, -⟩ := hensels_lemma h
  refine ⟨z, ?_, ?_⟩
  · simpa [Polynomial.coe_aeval_eq_eval] using hz
  · simpa [Polynomial.coe_aeval_eq_eval, h1] using hza
```
:::
