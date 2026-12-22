---
title: "Lời giải"
source: content/T2-algebraic-number-theory/08-quadratic-fields/solutions.md
source_hash: "fecf5bbc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qfld-opening
1. $61 = 4^2 + 5 \cdot 3^2$ và $109 = 8^2 + 5 \cdot 3^2$. Với dạng thứ hai, $(x, y) = (4, 1)$ cho $32 + 8 + 3 = 43$ và $(x, y) = (-1, 5)$ cho $2 - 10 + 75 = 67$.
2. $5 = 0^2 + 5 \cdot 1^2$ có dạng thứ nhất, và $2 = 2 \cdot 1^2$ có dạng thứ hai. Dạng còn lại không nhận các giá trị này: $x^2 + 5y^2 \neq 2$, và $2x^2 + 2xy + 3y^2 = 5$ sẽ cho $(2x + y)^2 + 5y^2 = 10$, phương trình này vô nghiệm.
3. Các nguyên tố $\mathfrak{p}$ và $\mathfrak{q}$ trên $p$ và $q$ không phải iđêan chính. Nhóm có hai lớp, nên $\mathfrak{p}\mathfrak{q}$ là iđêan chính, với một phần tử sinh $x + y\sqrt{-5}$ có chuẩn $pq$. Với $21$ ta có $21 = 4^2 + 5 \cdot 1^2$.
:::

::: answer chk:qfld-character
1. $-24 = 4 \cdot (-6)$ ứng với $\mathbb{Q}(\sqrt{-6})$, $21$ ứng với $\mathbb{Q}(\sqrt{21})$, và $60 = 4 \cdot 15$ ứng với $\mathbb{Q}(\sqrt{15})$. Các số khác không phải biệt thức cơ bản: $-28 = 4 \cdot (-7)$ với $-7 \equiv 1 \pmod 4$, còn $-9$ và $45$ có nhân tử bình phương.
2. $-24 = (-3) \cdot 8$, $60 = (-3) \cdot 5 \cdot (-4)$ và $-104 = 13 \cdot (-8)$.
3. Ở đây $d = 40 = 5 \cdot 8$. Số nguyên tố $2$ rẽ nhánh. Với $3$ cả hai thừa số là $-1$, nên nó phân rã. Với $11$ ta có $\chi_5(11) = 1$ và $\chi_8(11) = -1$, nên nó quán tính. Một số nguyên tố phân rã khi hai thừa số bằng nhau. Đó là các thặng dư $1, 9, 31, 39$ với các giá trị $1$ và $3, 13, 27, 37$ với các giá trị $-1$.
:::

::: answer chk:qfld-norm-euclidean
1. Thương là $\frac58 - \frac58\sqrt{-7}$. Số nguyên $\kappa = \frac{1 - \sqrt{-7}}{2}$ của trường ở gần đó, và $\kappa(1 + \sqrt{-7}) = 4$. Vậy số dư là $1$, có chuẩn $1$.
2. Điểm $\frac{1 + \sqrt{-5}}{2}$ có khoảng cách theo chuẩn ít nhất $\frac{1 + 5}{4} = \frac32$ tới mọi số nguyên của trường. Định lý nói rằng $\mathbb{Q}(\sqrt{-5})$ không phải Euclid theo chuẩn, và điểm này là lý do.
3. Điểm $\frac{1 + \sqrt{-3}}{2}$ có khoảng cách $1$ tới $0$, $1$, $\sqrt{-3}$ và $1 + \sqrt{-3}$, và mọi phần tử khác ở xa hơn. Định lý nói về $\mathcal{O}_K$, và điểm này nằm trong $\mathcal{O}_K$.
:::

::: answer chk:qfld-forms
1. Ở đây $d = -104$ và $a = 3$, $b = 2$, $c = (4 + 104)/12 = 9$. Dạng $[3, 2, 9]$ là rút gọn.
2. $[3, 4, 6] \sim [3, -2, 5]$ bởi phép dịch với $k = -1$, và $[3, -4, 6] \sim [3, 2, 5]$. Đây là hai dạng rút gọn khác nhau. Bước thứ hai của @eq:qfld-steps đưa $[5, 4, 5]$ tới $[5, -4, 5]$.
3. Các giá trị tới $10$ là $2, 3, 4, 6, 8, 9$. Cho $\mathfrak{p} = \mathbb{Z}2 + \mathbb{Z}\frac{1 + \sqrt{-23}}{2}$. Số $\frac{3 + \sqrt{-23}}{2}$ có chuẩn $8$ và không chia hết cho $2$, nên nó sinh ra $\mathfrak{p}^3$ hoặc $\mathfrak{p}'^3$. Vậy lập phương của lớp của $\mathfrak{p}$ là $1$, và $\mathfrak{p}'^2$ có chuẩn $4$ và nằm trong lớp của $\mathfrak{p}$.
:::

::: answer chk:qfld-composition
1. $e = \gcd(2, 2, 0) = 2$ với $u = 1$, $v = w = 0$. Vậy $A = 1$ và $B \equiv 2 \cdot (-1)/2 \equiv 1 \pmod 2$. Tích là $[1, 1, 6]$, đúng như phải thế với các dạng đối nhau.
2. $e = 1$ với $w = 1$, $A = 4$ và $B \equiv (1 - 47)/2 = -23 \equiv 1 \pmod 8$. Dạng $[4, 1, 3]$ tương đương với $[3, -1, 4]$, là một dạng rút gọn.
3. Với $a_1 = a_2 = 1$, $B = 0$, $C = 5$ ta được $X = 4 \cdot 1 - 5 \cdot 1 \cdot 1 = -1$ và $Y = 4 \cdot 1 + 1 \cdot 1 = 5$. Thật vậy $1 + 5 \cdot 25 = 126$.
:::

::: answer chk:qfld-real
1. Với $d = 24$, giá trị $y = 1$ cho $20$ và $28$, và $y = 2$ cho $92$ và $100 = 10^2$. Vậy $\varepsilon = 5 + 2\sqrt 6$. Với $d = 60$ và $y = 1$ ta được $56$ và $64 = 8^2$. Vậy $\varepsilon = 4 + \sqrt{15}$.
2. Số $b$ là lẻ và $b < \sqrt{13}$. Với $b = 1$ ta cần $ac = -3$ và $\lvert a + c \rvert < 1$, điều này không thể. Với $b = 3$ ta có $ac = -1$. Vậy chu trình là $[1, 3, -1], [-1, 3, 1]$, và tích là $\bigl(\frac{3 + \sqrt{13}}{2}\bigr)^2$. Đây là $\varepsilon^2 = \eta$, vì $\varepsilon$ có chuẩn $-1$.
3. Không, vì $2$ không phải một bình phương modulo $5$. Chu trình thứ nhất chứa $[-1, 6, 1]$, nên $x^2 - 10y^2$ nhận giá trị $-1$, chẳng hạn tại $(3, 1)$. Chu trình thứ hai chứa $[2, 4, -3]$ và $[3, 4, -2]$, nên giá trị $3$ xuất hiện, chẳng hạn tại $(1, 1)$.
:::

::: answer chk:qfld-genus
1. $-104 = 13 \cdot (-8)$ có $t = 2$, nên có $2$ giống, mỗi giống có $6/2 = 3$ lớp. Với $-420$ ta có $t = 4$ và $8$ giống.
2. Dạng $x^2 + 21y^2$ là lớp duy nhất của giống chính. Vậy điều kiện là $\chi_{-4}(p) = \chi_{-3}(p) = \chi_{-7}(p) = 1$, tức là $p \equiv 1 \pmod{12}$ và $p \equiv 1, 2, 4 \pmod 7$. Đó là các thặng dư $1$, $25$ và $37$.
3. Với phương trình thứ nhất, $-bc = 35 \equiv 2$ phải là một bình phương modulo $3$, và nó không phải. Vậy không có nghiệm khác không. Với $5x^2 + 7y^2 - 3z^2 = 0$, ta cần $21 \equiv 1$ là một bình phương modulo $5$, $15 \equiv 1$ modulo $7$, và $-35 \equiv 1$ modulo $3$. Tất cả đều đúng, và $(1, 1, 2)$ là một nghiệm.
:::

::: answer chk:qfld-limits
1. $71 = 2 \cdot 2^2 + 7 \cdot 3^2$ và $127 = 1^2 + 14 \cdot 3^2$.
2. Các căn bậc hai của $8$ modulo $71$ là $\pm 24$. Vậy $x^2$ sẽ là $23$ hoặc $-25$. Không số nào là bình phương modulo $71$. Vậy $71$ không phải $x^2 + 14y^2$.
3. Một giá trị nguyên tố cùng nhau với $20$ bằng $1$ hoặc $9$ modulo $20$ đối với $x^2 + 5y^2$, và bằng $3$ hoặc $7$ đối với $2x^2 + 2xy + 3y^2$, theo các đặc trưng $\chi_5$ và $\chi_{-4}$. Mệnh đề nói về các dạng trong cùng một giống, còn các dạng này thuộc hai giống.
:::

::: answer chk:qfld-euler
1. Các giá trị là $17, 19, 23, 29, 37, 47, 59, 73, 89, 107, 127, 149, 173, 199, 227, 257$, tất cả đều là số nguyên tố. Ở đây $q = 17$ và $q - 2 = 15$, nên $h(-67) = 1$.
2. Với mỗi bội $n$ của $41$, giá trị chia hết cho $41$. Nếu một số nguyên tố $p$ chia hết $n^2 + n + 41 = \operatorname{N}(n + \omega)$ thì có một iđêan có chuẩn $p$, vì $p \nmid n + \omega$. Nó là iđêan chính vì $h(-163) = 1$. Vậy $4p = (2x + y)^2 + 163y^2$ với $y \neq 0$, và $p \geq 41$.
3. Với $n = 10$ giá trị là $121 = 11^2$ và với $n = 11$ nó là $143 = 11 \cdot 13$. Với $n = 12$ nó là số nguyên tố $167$.
:::

## Bài tập

::: solution exr:qfld-list
Một số lẻ $d \equiv 1 \pmod 4$ phải không có nhân tử bình phương và khác $1$. Điều này cho $-19, -15, -11, -7, -3, 5, 13, 17$ ứng với các trường $\mathbb{Q}(\sqrt d)$. Một số chẵn $d = 4m$ cần $\lvert m \rvert \leq 5$, không có nhân tử bình phương, $m \equiv 2, 3 \pmod 4$. Điều này cho $m = -5, -2, -1, 2, 3$ và $d = -20, -8, -4, 8, 12$ ứng với các trường $\mathbb{Q}(\sqrt m)$. Có tất cả $13$ biệt thức cơ bản.
:::

::: solution exr:qfld-split-23
Theo @ex:qfld-chi-23, các số nguyên tố $2$ và $3$ phân rã, còn $5$ và $7$ quán tính. Với $p = 2$ và $b = 1$ ta có $(1 + 23)/8 = 3$, nên dạng là $[2, 1, 3]$. Với $p = 3$ và $b = 1$ ta có $(1 + 23)/12 = 2$, nên dạng là $[3, 1, 2] \sim [2, -1, 3]$. Các iđêan liên hợp có các dạng đối.
:::

::: solution exr:qfld-reduce
Biệt thức là $121 - 140 = -19$. Phép dịch với $k = -1$ cho $[7, -3, 1]$, phép đổi chỗ cho $[1, 3, 7]$, và phép dịch với $k = -1$ cho $[1, 1, 5]$. Dạng này là rút gọn. Phép dịch thứ nhất thay $x$ bởi $x - y$. Vậy giá trị của $7x^2 + 11xy + 5y^2$ tại $(-1, 1)$ là giá trị của $[7, -3, 1]$ tại $(0, 1)$, tức là $1$. Thật vậy $7 - 11 + 5 = 1$.
:::

::: solution exr:qfld-39
Ta cần $a \leq \sqrt{13} < 4$ và $b$ lẻ. Với $b = \pm 1$ ta có $ac = 10$, điều này cho $[1, 1, 10]$, $[2, 1, 5]$ và $[2, -1, 5]$. Với $b = \pm 3$ ta có $ac = 12$ với $a \geq 3$, điều này cho $[3, 3, 4]$. Vậy $h(-39) = 4$.

Lớp $C$ của $[2, 1, 5]$ có bình phương với $e = 1$, $w = 1$, $A = 4$ và $B \equiv (1 - 39)/2 = -19 \equiv 5 \pmod 8$. Đó là $[4, 5, 4] \sim [4, -3, 3] \sim [3, 3, 4]$. Nó không phải lớp chính, nên $C$ có cấp $4$ và nhóm là cyclic.
:::

::: solution exr:qfld-norm-nine
Vì $10 \equiv 1 \pmod 3$, ta có $(3) = \mathfrak{p}\mathfrak{p}'$ với $\mathfrak{p} \neq \mathfrak{p}'$. Các iđêan có chuẩn $9$ là $(3)$, $\mathfrak{p}^2$ và $\mathfrak{p}'^2$. Số $1 + \sqrt{10}$ có chuẩn $-9$ và không chia hết cho $3$, nên nó sinh ra $\mathfrak{p}^2$ hoặc $\mathfrak{p}'^2$, và liên hợp của nó sinh ra iđêan kia. Phần tử khả nghịch $\varepsilon = 3 + \sqrt{10}$ có chuẩn $-1$. Vậy $(1 + \sqrt{10})(3 + \sqrt{10}) = 13 + 4\sqrt{10}$ là một phần tử sinh có chuẩn $9$, và $13 - 4\sqrt{10}$ sinh ra iđêan liên hợp.

Các phần tử khả nghịch có chuẩn $1$ là $\pm\eta^n$ với $\eta = \varepsilon^2 = 19 + 6\sqrt{10}$. Vậy các nghiệm được cho bởi
$$ x + y\sqrt{10} = \pm 3\eta^n, \quad \pm(13 + 4\sqrt{10})\eta^n, \quad \pm(13 - 4\sqrt{10})\eta^n, \qquad n \in \mathbb{Z} . $$
Chẳng hạn $(13 - 4\sqrt{10})\eta = 7 + 2\sqrt{10}$, và $49 - 40 = 9$.
:::

::: solution exr:qfld-six
Ở đây $d = -24 = (-3) \cdot 8$. Với các dạng rút gọn ta có $a \leq \sqrt 8 < 3$ và $b$ chẵn. Chúng là $[1, 0, 6]$ và $[2, 0, 3]$; với $a = b = 2$, số $c = 28/8$ không phải số nguyên. Vậy $h(-24) = 2$, và có hai giống, mỗi giống một lớp.

Theo @cor:qfld-genus-primes, một số nguyên tố $p \nmid 24$ là $x^2 + 6y^2$ khi và chỉ khi $\chi_{-3}(p) = \chi_8(p) = 1$. Điều này có nghĩa là $p \equiv 1 \pmod 3$ và $p \equiv \pm 1 \pmod 8$, tức là $p \equiv 1$ hoặc $7 \pmod{24}$. Dạng $2x^2 + 3y^2$ nhận các số nguyên tố có cả hai giá trị bằng $-1$: $p \equiv 2 \pmod 3$ và $p \equiv \pm 3 \pmod 8$, tức là $p \equiv 5$ hoặc $11 \pmod{24}$. Nó cũng nhận các số nguyên tố $2$ và $3$.
:::

::: solution exr:qfld-sqrt-three
Các số nguyên của trường là $\mathbb{Z}[\sqrt 3]$. Cho $\xi = r + s\sqrt 3 \in K$. Chọn các số nguyên $x, y$ với $\lvert r - x \rvert \leq \frac12$ và $\lvert s - y \rvert \leq \frac12$, và đặt $\kappa = x + y\sqrt 3$. Khi đó
$$ -\frac34 \leq \operatorname{N}(\xi - \kappa) = (r - x)^2 - 3(s - y)^2 \leq \frac14 , $$
nên $\lvert \operatorname{N}(\xi - \kappa) \rvert < 1$.
:::

::: solution exr:qfld-cycles-60
Số $b$ là chẵn với $b^2 < 60$, và $\lvert ac \rvert = (60 - b^2)/4$ bằng $14$ với $b = 2$, $11$ với $b = 4$ và $6$ với $b = 6$. Điều kiện $b > \lvert a + c \rvert$ không thỏa mãn với $14 = 1 \cdot 14 = 2 \cdot 7$ và với $11 = 1 \cdot 11$. Với $6 = 1 \cdot 6 = 2 \cdot 3$ nó thỏa mãn, vì $5 < 6$ và $1 < 6$. Vậy có tám dạng rút gọn. Dạng kề phải của $[a, 6, c]$ là $[c, 6, a]$, vì $6 \equiv -6 \pmod{2c}$ với $c \mid 6$. Các chu trình là
$$ \begin{gathered} [1, 6, -6], [-6, 6, 1]; \qquad [-1, 6, 6], [6, 6, -1]; \\ [2, 6, -3], [-3, 6, 2]; \qquad [-2, 6, 3], [3, 6, -2] . \end{gathered} $$
Vậy $h^+(60) = 4$. Phần tử khả nghịch $\varepsilon = 4 + \sqrt{15}$ có chuẩn $1$, nên $h(60) = 2$. Vì $60 = (-3) \cdot 5 \cdot (-4)$ có ba ước nguyên tố, có $4$ giống, mỗi giống một lớp.
:::

::: solution exr:qfld-narrow
Ánh xạ $[\mathfrak{a}]^+ \mapsto [\mathfrak{a}]$ là một đồng cấu toàn ánh từ $\operatorname{Cl}^+(K)$ lên $\operatorname{Cl}(K)$. Hạt nhân của nó gồm các lớp hẹp của các iđêan chính $(\lambda)$. Nếu $\operatorname{N}(\lambda) > 0$ thì lớp này là $1$. Nếu $\operatorname{N}(\lambda) < 0$ thì $(\lambda) = \lambda/\sqrt d \cdot (\sqrt d)$ và $\operatorname{N}(\lambda/\sqrt d) = -\operatorname{N}(\lambda)/d > 0$, nên nó là lớp của $(\sqrt d)$. Vậy hạt nhân là $\{1, [(\sqrt d)]^+\}$.

Lớp của $(\sqrt d)$ là $1$ khi và chỉ khi iđêan này có một phần tử sinh $u\sqrt d$ với chuẩn dương, trong đó $u$ là một phần tử khả nghịch. Vì $\operatorname{N}(u\sqrt d) = -d\operatorname{N}(u)$, điều này có nghĩa là có một phần tử khả nghịch có chuẩn $-1$. Mọi phần tử khả nghịch là $\pm\varepsilon^k$ với chuẩn $\operatorname{N}(\varepsilon)^k$, nên điều đó có nghĩa là $\operatorname{N}(\varepsilon) = -1$. Trong trường hợp này hạt nhân có một phần tử và $h^+(d) = h(d)$. Nếu không, nó có hai phần tử và $h^+(d) = 2h(d)$.
:::

::: solution exr:qfld-lucky
Trong mỗi trường hợp $b$ là lẻ và $\lvert b \rvert \leq a \leq \sqrt{\lvert d \rvert/3}$. Với $d = -43$ ta có $a \leq 3$, và $ac = (b^2 + 43)/4$ là $11$ hoặc $13$. Với $d = -67$ ta có $a \leq 4$, và $ac$ là $17$ hoặc $19$ với $\lvert b \rvert = 1, 3$. Với $d = -163$ ta có $a \leq 7$, và $ac$ là $41, 43, 47$ hoặc $53$. Tất cả các số này là số nguyên tố, và $a < c$, nên $a = 1$. Khi đó $b = 1$, và có một dạng rút gọn.

Định lý nói rằng $n^2 + n + 11$ là số nguyên tố với $0 \leq n \leq 9$, $n^2 + n + 17$ với $0 \leq n \leq 15$, và $n^2 + n + 41$ với $0 \leq n \leq 39$.
:::

::: solution exr:qfld-composition
Cho $s = (b_1 + b_2)/2$. Các số $b_1, b_2, d$ có cùng tính chẵn lẻ, nên $s$ và $(b_1b_2 + d)/2$ là số nguyên. Iđêan $\mathfrak{a}_1\mathfrak{a}_2$ được sinh trên $\mathbb{Z}$ bởi bốn tích
$$ a_1a_2, \quad \frac{a_1b_2 + a_1\sqrt d}{2}, \quad \frac{a_2b_1 + a_2\sqrt d}{2}, \quad \frac{\frac{b_1b_2 + d}{2} + s\sqrt d}{2} . $$
Theo @prop:idfn-quadratic-ideals, iđêan này là $c\bigl(\mathbb{Z}A + \mathbb{Z}\frac{B + \sqrt d}{2}\bigr)$ với các số nguyên $c, A \geq 1$ và $B$. Các hệ số của $\frac{\sqrt d}{2}$ trong các phần tử của nó là các bội của $c$. Theo danh sách trên, chúng là các bội của $\gcd(a_1, a_2, s) = e$. Vậy $c = e$. Chuẩn là $e^2A = \operatorname{N}\mathfrak{a}_1\operatorname{N}\mathfrak{a}_2 = a_1a_2$, nên $A = a_1a_2/e^2$.

Ta tổ hợp ba tích cuối với các hệ số $u$, $v$, $w$ và được phần tử
$$ \frac12\Bigl(ua_1b_2 + va_2b_1 + w\frac{b_1b_2 + d}{2}\Bigr) + e\frac{\sqrt d}{2} $$
của iđêan. Các phần tử có hệ số $e$ là $e\frac{B + \sqrt d}{2} + eAk$ với $k \in \mathbb{Z}$. Phép so sánh cho đồng dư đối với $B$ modulo $2A$. Theo @ex:qfld-form-of-ideal, dạng của iđêan là $[A, B, (B^2 - d)/(4A)]$, vì nhân tử $e > 0$ có chuẩn dương và không làm đổi lớp hẹp.
:::

::: solution exr:qfld-order-two
Lớp $C$ của $[a, b, c]$ có $C^2 = 1$ khi và chỉ khi $C = C^{-1}$, tức là $[a, b, c] \sim [a, -b, c]$. Nếu $b = 0$ thì hai dạng bằng nhau. Nếu $a = b$ thì phép dịch với $k = -1$ đưa $[a, a, c]$ tới $[a, -a, c]$. Nếu $a = c$ thì phép đổi chỗ đưa $[a, b, a]$ tới $[a, -b, a]$.

Ngược lại, giả sử không điều kiện nào trong ba điều kiện đúng. Một dạng rút gọn với $\lvert b \rvert = a$ có $b = a$, nên $0 < \lvert b \rvert < a < c$. Khi đó $[a, -b, c]$ cũng là rút gọn, và nó là một dạng khác. Theo @thm:qfld-reduced, hai dạng không tương đương.
:::

::: solution exr:qfld-negative-unit
Ở đây $d = p$ và $t = 1$, nên theo @thm:qfld-genus chỉ có một lớp lưỡng nghĩa, là phần tử đơn vị. Iđêan $(\sqrt p)$ có bình phương $(p)$ với $\operatorname{N}(p) > 0$, nên lớp hẹp của nó là lưỡng nghĩa. Do đó $(\sqrt p) = (u\sqrt p)$ với một phần tử khả nghịch $u$ và $\operatorname{N}(u\sqrt p) = -p\operatorname{N}(u) > 0$. Vậy $\operatorname{N}(u) = -1$. Vì $u = \pm\varepsilon^k$, ta được $\operatorname{N}(\varepsilon) = -1$, và $h^+(p) = h(p)$ theo @prop:qfld-narrow. Một nhóm không có phần tử cấp $2$ có cấp lẻ, nên $h(p)$ là lẻ.
:::

::: solution exr:qfld-principal-genus
Ta có $-56 = (-7) \cdot 8$, và theo @ex:qfld-genus-56 giống chính gồm các lớp của $x^2 + 14y^2$ và $2x^2 + 7y^2$. Dạng thứ hai nhận các giá trị $2$ và $7$. Với một số nguyên tố $p \nmid 56$, @cor:qfld-genus-primes cho điều kiện $\chi_{-7}(p) = \chi_8(p) = 1$. Điều này có nghĩa là $p \equiv 1, 2, 4 \pmod 7$ và $p \equiv 1, 7 \pmod 8$. Định lý phần dư Trung Hoa cho sáu thặng dư $1, 9, 25$ (ứng với $1$ modulo $8$) và $15, 23, 39$ (ứng với $7$ modulo $8$).
:::

::: solution exr:qfld-5460
Theo @prop:idfn-class-bound, mọi lớp chứa một iđêan của $\mathcal{O}_K$ có chuẩn nhiều nhất là $\sqrt{1820} < 43$. Iđêan này là một tích của các iđêan nguyên tố có chuẩn nhiều nhất là $42$. Vậy các nguyên tố này sinh ra nhóm lớp.

Các số nguyên tố $2, 3, 5, 7, 13$ rẽ nhánh, và các iđêan của chúng có bình phương $(p)$. Các thặng dư của $d$ modulo $11, 17, 19, 23, 29, 31, 41$ là $7, 14, 12, 14, 21, 27, 34$. Không số nào trong đó là một bình phương, nên các số nguyên tố này quán tính và các iđêan của chúng là iđêan chính. Số nguyên tố còn lại là $37$. Vì $4^2 + 5460 = 4 \cdot 37 \cdot 37$, có dạng $[37, 4, 37]$, và nó ứng với một iđêan nguyên tố trên $37$. Nó là rút gọn với $a = c$, nên theo @exr:qfld-order-two lớp của nó có cấp nhiều nhất là $2$. Iđêan liên hợp có lớp nghịch đảo.

Vậy nhóm lớp được sinh bởi các phần tử có cấp nhiều nhất là $2$, và mọi lớp là lưỡng nghĩa. Vì $t = 5$, @thm:qfld-genus cho $h(d) = 2^4 = 16$ và $16$ giống. Vậy mỗi giống có một lớp.
:::

::: solution exr:qfld-real-euclidean
*Các phần 1 và 2.* Trong cả hai trường hợp $\mathcal{O}_K = \mathbb{Z}[\sqrt m]$. Giả sử $K$ là Euclid theo chuẩn. Với $\xi = \frac tm\sqrt m$ có các số nguyên $z, x$ với $\bigl\lvert \operatorname{N}\bigl(z + (x - \frac tm)\sqrt m\bigr) \bigr\rvert < 1$. Ta nhân với $m$ và đặt $X = mx - t$. Khi đó
$$ \lvert X^2 - mz^2 \rvert < m, \qquad X^2 - mz^2 \equiv t^2 \pmod m . $$
Trong phần 1, các số trong lớp của $t^2$ có giá trị tuyệt đối nhỏ hơn $m$ là $t^2 - 5m$ và $t^2 - 6m$. Vậy $X^2 - t^2$ là $m(z^2 - 5)$ hoặc $m(z^2 - 6)$. Modulo $8$ ta có $t^2 \equiv 1$ và $X^2 \equiv 0, 1, 4$, nên vế trái là $7$, $0$ hoặc $3$. Ở vế phải, $z^2 - 5$ là $3$, $4$ hoặc $7$ và $z^2 - 6$ là $2$, $3$ hoặc $6$. Với $m \equiv 3 \pmod 8$, các tích là $1, 4, 5$ và $6, 1, 2$. Với $m \equiv 7 \pmod 8$, chúng là $5, 4, 1$ và $6, 5, 2$. Không tích nào là $0$, $3$ hay $7$. Đây là một mâu thuẫn.

Trong phần 2, các số là $t^2 - 2m$ và $t^2 - 3m$, nên $X^2 - t^2$ là $m(z^2 - 2)$ hoặc $m(z^2 - 3)$. Vế trái lại là $7$, $0$ hoặc $3$ modulo $8$. Vế phải là chẵn, nên nó phải là $0$ modulo $8$. Nhưng $m \equiv 2 \pmod 4$, và cả $z^2 - 2$ lẫn $z^2 - 3$ đều không chia hết cho $4$. Đây là một mâu thuẫn.

*Phần 3.* Một khoảng mở có độ dài lớn hơn $2$ chứa một số nguyên lẻ. Với $m \geq 88$ ta có $\sqrt{6m} - \sqrt{5m} > 2$, và với $m \geq 40$ ta có $\sqrt{3m} - \sqrt{2m} > 2$. Vậy chỉ còn các số $m$ nhỏ. Với $m \equiv 3 \pmod 4$ ta lấy $t = 9$ cho $15$, $t = 11$ cho $23$, $t = 13$ cho $31$, $t = 15$ cho $39, 43$, $t = 17$ cho $51, 55$, $t = 19$ cho $67, 71$, và $t = 21$ cho $79, 83, 87$. Với $m \equiv 2 \pmod 4$ ta lấy $t = 5$ cho $10$, $t = 7$ cho $22$, và $t = 9$ cho $30, 34, 38$. Các số không có nhân tử bình phương còn lại là $3, 7, 11, 19, 35, 47, 59$ và $2, 6, 14, 26$.

Các trường với $m = 14, 26, 35, 47, 59$ cần các lập luận khác. Với các trường còn lại có $m \equiv 2, 3 \pmod 4$, chẳng hạn với $m = 2$ và $3$, người ta chứng tỏ chúng là Euclid theo chuẩn. Với $m = 2$, ước lượng của @exr:qfld-sqrt-three cho $\lvert \operatorname{N}(\xi - \kappa) \rvert \leq \frac12$. Chúng ta không chứng minh danh sách đầy đủ @eq:qfld-euclidean-list. Trong các tài liệu, trường với $m = 97$ nằm trong danh sách suốt mười năm, cho tới khi Barnes và Swinnerton-Dyer loại nó năm 1952 [@lemmermeyer1995].
:::

::: solution exr:qfld-table
Các hàm `Fundamental` và `Reduced` của gói `quadratic` làm việc này. Có $3043$ biệt thức cơ bản. Số lớp $1$ xuất hiện với $9$ biệt thức của @thm:qfld-class-number-one, số lớp $2$ với $18$ biệt thức trong @sec:qfld-euler, và số lớp $3$ với $16$ biệt thức, từ $-23$ tới $-907$. Số lớp lớn nhất là $139$, tại $d = -9239$.
:::

::: solution exr:qfld-lean
```lean
import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.Tactic.Linarith

example (x : ℤ√(-5)) : IsUnit x ↔ x = 1 ∨ x = -1 := by
  rw [← Zsqrtd.norm_eq_one_iff' (by norm_num)]
  constructor
  · intro h
    rw [Zsqrtd.norm_def] at h
    have him : x.im = 0 := by
      by_contra hne
      have : 0 < x.im * x.im := mul_self_pos.mpr hne
      nlinarith [mul_self_nonneg x.re]
    have hre : (x.re - 1) * (x.re + 1) = 0 := by
      rw [him] at h
      linarith
    rcases mul_eq_zero.mp hre with h1 | h1
    · left
      ext
      · simp only [Zsqrtd.re_one]; linarith
      · simpa using him
    · right
      ext
      · simp only [Zsqrtd.re_neg, Zsqrtd.re_one]; linarith
      · simpa using him
  · rintro (rfl | rfl) <;> simp [Zsqrtd.norm_def]
```

Phần tử khả nghịch $x$ có chuẩn $1$, nên $x_1^2 + 5x_2^2 = 1$ với hai tọa độ của nó. Nếu tọa độ thứ hai `x.im` khác $0$ thì bình phương của nó ít nhất là $1$ và tổng ít nhất là $5$. Vậy nó bằng $0$, và $(x_1 - 1)(x_1 + 1) = 0$.
:::
