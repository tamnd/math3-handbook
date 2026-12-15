---
title: Lời giải
source: content/T1-elementary-number-theory/09-diophantine/solutions.md
source_hash: "59b03da4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dio-methods
1. Chia cho 3 ta được $3x + 5y = 7$. Một nghiệm là $(-1, 2)$, nên mọi nghiệm là $(x, y) = (-1 + 5t, 2 - 3t)$ với $t \in \mathbb{Z}$.
2. Viết $(x - y)(x + y) = 24$ với hai thừa số cùng tính chẵn lẻ, nên cả hai đều chẵn. Các cặp $(2, 12)$ và $(4, 6)$ cho $(x, y) = (7, 5)$ và $(5, 1)$.
3. Modulo 3 phương trình trở thành $x^2 \equiv 2$, nhưng các số chính phương modulo 3 là 0 và 1.
:::

::: answer chk:dio-pythagoras
1. $2mn = 20$ và $m^2 - n^2 = 21$ cho $(m, n) = (5, 2)$, và $m^2 + n^2 = 29$.
2. $(3, 4, 5)$, $(5, 12, 13)$, $(15, 8, 17)$, $(7, 24, 25)$, $(21, 20, 29)$, $(35, 12, 37)$ và $(9, 40, 41)$.
3. Đường thẳng qua $(-1, 0)$ và $(x, y)$ có hệ số góc $t = y/(x + 1) = (12/13)/(18/13) = 2/3$.
:::

::: answer chk:dio-descent
1. Nhân khai triển: $\sqrt 2 (p - q) = 2q - p$ tương đương với $\sqrt 2 p + p = 2q + \sqrt 2 q$, tức là $p(\sqrt 2 + 1) = q(2 + \sqrt 2) = q\sqrt 2(\sqrt 2 + 1)$. Điều này đúng vì $p = q\sqrt 2$.
2. $(24/5)^2 + (35/12)^2 = (82944 + 30625)/3600 = 113569/3600 = (337/60)^2$, và diện tích là $\frac12 \cdot \frac{24}{5} \cdot \frac{35}{12} = 7$.
3. Mọi $n \geq 3$ đều chia hết cho 4 hoặc cho một số nguyên tố lẻ $p$. Trong trường hợp thứ nhất, @prop:dio-flt4 áp dụng được. Trong trường hợp thứ hai, một nghiệm ứng với $n$ cho một nghiệm $(x^{n/p}, y^{n/p}, z^{n/p})$ ứng với $p$.
:::

::: answer chk:dio-conics
1. Đặt $x = 1 + s$, $y = 1 + ts$. Khi đó $(1 + s)^2 + (1 + ts)^2 = 2$ cho $s\bigl((1 + t^2)s + 2 + 2t\bigr) = 0$, nên $s = -(2 + 2t)/(1 + t^2)$. Với $t = 0$ ta được $(-1, 1)$, và với $t = 2$ ta được $(-1/5, -7/5)$.
2. Không. Ở đây $-ab = -1$ phải là số chính phương modulo 7, nhưng nó không phải, vì $7 \equiv 3 \pmod 4$.
3. Nếu chúng cùng dấu, $ax^2 + by^2 + cz^2$ là tổng của các số hạng cùng một dấu, và tổng này chỉ bằng không khi $x = y = z = 0$.
:::

::: answer chk:dio-cubic
1. $(1 + \sqrt{-2})^3 = (1 - 6) + (3 - 2)\sqrt{-2} = -5 + \sqrt{-2}$. Vậy $y = -5$, và $x = N(1 + \sqrt{-2}) = 3$: thật vậy $25 = 27 - 2$.
2. Nếu $x$ chẵn, thì $x^3 + 7 \equiv 3 \pmod 4$, nhưng các số chính phương là 0 hoặc 1 modulo 4.
3. Một số lẻ là tích của các số nguyên tố lẻ. Nếu tất cả chúng đều $\equiv 1 \pmod 4$, thì tích sẽ $\equiv 1 \pmod 4$.
:::

::: answer chk:dio-flt
1. Nếu $x^6 + y^6 = z^6$, thì $(x^2)^3 + (y^2)^3 = (z^2)^3$.
2. Vì $1 + \zeta + \zeta^2 = 0$ và $\zeta^3 = 1$, ta có $x^3 + y^3 = (x + y)(x + \zeta y)(x + \zeta^2 y)$.
3. Các bội của 4: $n = 4, 8, 12, 16, 20$.
:::

## Bài tập

::: solution exr:dio-factor
$(x - y)(x + y) = 45$ với $x - y < x + y$ và cả hai đều lẻ. Các cặp $(1, 45)$, $(3, 15)$, $(5, 9)$ cho $(23, 22)$, $(9, 6)$ và $(7, 2)$.

Phương trình thứ hai là $(x - 3)(y - 2) = 6$. Nếu cả hai thừa số đều âm thì cần $y - 2 \leq -3$, nên $y < 0$. Các cặp dương $(1, 6)$, $(2, 3)$, $(3, 2)$, $(6, 1)$ cho $(4, 8)$, $(5, 5)$, $(6, 4)$ và $(9, 3)$.
:::

::: solution exr:dio-leg
Viết $144 = (c - b)(c + b)$ với cả hai thừa số đều chẵn và $c - b < 12$. Các giá trị $c - b = 2, 4, 6, 8$ cho $(12, 35, 37)$, $(12, 16, 20)$, $(12, 9, 15)$ và $(12, 5, 13)$.

Với 15, $225 = (c - b)(c + b)$ với $c - b \in \{1, 3, 5, 9\}$ cho $(15, 112, 113)$, $(15, 36, 39)$, $(15, 20, 25)$ và $(15, 8, 17)$. Chỉ bộ đầu tiên và bộ cuối cùng là nguyên thủy.
:::

::: solution exr:dio-4n3
Các số chính phương modulo 4 là 0 và 1, nên $x^2 + y^2 \in \{0, 1, 2\}$ modulo 4. Các số chính phương modulo 8 là 0, 1 và 4, và không có ba số nào trong chúng có tổng đồng dư với $7 \pmod 8$.
:::

::: solution exr:dio-cubes-mod-9
Modulo 9 mọi lập phương đều là $0$, $1$ hoặc $-1$: nếu $x = 3k \pm 1$, thì $x^3 = 27k^3 \pm 27k^2 + 9k \pm 1$. Tổng của ba giá trị như vậy nằm giữa $-3$ và $3$, và không giá trị nào trong số đó $\equiv \pm 4 \pmod 9$.
:::

::: solution exr:dio-hyp-leg
Theo @thm:dio-pythagorean, $c - b = (m - n)^2 = 1$, nên $m = n + 1$. Các bộ ba là $(2n + 1, 2n^2 + 2n, 2n^2 + 2n + 1)$ với $n \geq 1$, chẳng hạn $(3, 4, 5)$, $(5, 12, 13)$ và $(7, 24, 25)$.

Nếu $c - a = 2$, thì $b^2 = (c - a)(c + a) = 4(a + 1)$. Vậy $b = 2t$, $a = t^2 - 1$ và $c = t^2 + 1$ với $t \geq 2$. Nếu $t$ lẻ, cả ba số đều chẵn. Nếu $t$ chẵn, $a$ và $c$ lẻ và $\gcd(a, c)$ chia hết 2, nên bộ ba là nguyên thủy. Chẳng hạn $t = 4$ cho $(15, 8, 17)$.
:::

::: solution exr:dio-sum-cube
$(a + bi)^3 = (a^3 - 3ab^2) + (3a^2 b - b^3)i$, và lấy chuẩn ta được $x^2 + y^2 = (a^2 + b^2)^3$ với $x = a^3 - 3ab^2$, $y = 3a^2 b - b^3$. Lấy $b = 1$ và $a \geq 2$ chẵn. Khi đó $x = a(a^2 - 3) > 0$ và $y = 3a^2 - 1 > 0$. Một số nguyên tố chia hết $x$ và $y$ thì không chia hết $a$, vì $y \equiv -1 \pmod a$. Vậy nó chia hết $3(a^2 - 3) - (3a^2 - 1) = -8$, nhưng $y$ lẻ. Vậy $\gcd(x, y) = 1$. Với $a = 2$ và $a = 4$ ta được $2^2 + 11^2 = 5^3$ và $52^2 + 47^2 = 17^3$.
:::

::: solution exr:dio-ellipse-points
Đường thẳng $y = t(x + 1)$ cắt elip tại các điểm thỏa mãn $(x + 1)\bigl((x - 1) + 3t^2(x + 1)\bigr) = 0$. Vậy các điểm hữu tỉ là $(-1, 0)$ và
$$
\left( \frac{1 - 3t^2}{1 + 3t^2}, \frac{2t}{1 + 3t^2} \right), \qquad t \in \mathbb{Q} .
$$
Đường thẳng đứng $x = -1$ là tiếp tuyến và không cho điểm mới nào. Với $t = 1$ điểm đó là $(-1/2, 1/2)$, và $1/4 + 3/4 = 1$.
:::

::: solution exr:dio-congruent
$3^2 + 4^2 = 5^2$ và diện tích là 6. $(3/2)^2 + (20/3)^2 = 1681/36 = (41/6)^2$ và diện tích là 5. Tam giác thứ ba có trong @chk:dio-descent.

Nếu một tam giác vuông có các cạnh hữu tỉ có diện tích $n$, thì nhân các cạnh của nó với một số hữu tỉ $k$ cho một tam giác có diện tích $nk^2$. Nhân với $1/k$ thì quay lại. Vậy $n$ và $nk^2$ hoặc cùng là số đồng dư, hoặc cùng không phải. Các số 1, 4 và 9 là số chính phương, nên theo @thm:dio-right-triangle chúng không phải là số đồng dư.
:::

::: solution exr:dio-legendre-apply
Với $x^2 + y^2 - 13z^2$ các điều kiện modulo 1 là hiển nhiên, và $-1 \equiv 5^2 \pmod{13}$. Vậy có nghiệm: $(2, 3, 1)$.

Với $x^2 + y^2 - 7z^2$, $-1$ không phải là số chính phương modulo 7, nên không có nghiệm khác không (@chk:dio-conics).

Với $x^2 + 2y^2 - 11z^2$ ta cần $11$ là số chính phương modulo 2, và điều này thỏa mãn, và $-2 \equiv 9 = 3^2 \pmod{11}$. Một nghiệm là $(3, 1, 1)$.
:::

::: solution exr:dio-rational-slope
Đường thẳng $y = t(x + 1)$ cho $(x + 1)\bigl((x - 1) - 2t^2(x + 1)\bigr) = 0$. Vậy các điểm hữu tỉ là $(-1, 0)$ và
$$
x = \frac{1 + 2t^2}{1 - 2t^2}, \qquad y = \frac{2t}{1 - 2t^2},
$$
trong đó $1 - 2t^2 \neq 0$ với mọi $t$ hữu tỉ. Với $t = p/q$ chúng là $x = (q^2 + 2p^2)/(q^2 - 2p^2)$ và $y = 2pq/(q^2 - 2p^2)$, là các số nguyên khi $q^2 - 2p^2 = \pm 1$. Với $t = 2/3$, $q^2 - 2p^2 = 1$ và điểm đó là $(17, 12)$. Với $t = 5/7$, $q^2 - 2p^2 = -1$ và điểm đó là $(-99, -70)$.
:::

::: solution exr:dio-three-z
Cho $(x, y, z)$ là một nghiệm khác $(0, 0, 0)$. Khi đó $z \neq 0$, vì $x^2 + y^2 = 0$ buộc $x = y = 0$. Modulo 3, $x^2 + y^2 \equiv 0$. Các số chính phương modulo 3 là 0 và 1, nên $3 \mid x$ và $3 \mid y$. Khi đó $9 \mid 3z^2$, nên $3 \mid z$, và $(x/3, y/3, z/3)$ là một nghiệm có $|z| > 0$ nhỏ hơn. Theo @prop:dio-descent với $h = |z|$, không có nghiệm như vậy.
:::

::: solution exr:dio-cube-plus-one
Viết phương trình thành $x^3 = y^2 + 1$. Nếu $y$ lẻ, thì $x$ chẵn và $8 \mid x^3$, nhưng $y^2 + 1 \equiv 2 \pmod 4$. Vậy $y$ chẵn. Trong $\mathbb{Z}[i]$, $(y + i)(y - i) = x^3$. Một ước chung thì chia hết $2i = -i(1 + i)^2$. Nếu $1 + i$ chia hết $y + i$, thì 2 sẽ chia hết chuẩn $y^2 + 1$, vốn là số lẻ. Vậy hai thừa số nguyên tố cùng nhau, và $y + i$ bằng một đơn vị nhân với một lập phương. Các đơn vị $\pm 1$, $\pm i$ đều là lập phương, nên $y + i = (a + bi)^3$. Hệ số của $i$ cho $b(3a^2 - b^2) = 1$. Nếu $b = 1$, thì $3a^2 = 2$, điều này không thể xảy ra. Nếu $b = -1$, thì $a = 0$, nên $y = a^3 - 3ab^2 = 0$ và $x = 1$.
:::

::: solution exr:dio-berggren
1. Thay vào: $B(a, -b, c) = (a - 2b + 2c, 2a - b + 2c, 2a - 2b + 3c) = A(a, b, c)$, và tương tự với $C$. Khai triển $B(a', b', c')$ ta được $(a, b, c)$.
2. Khai triển ta được $a'^2 + b'^2 - c'^2 = a^2 + b^2 - c^2 = 0$. Vì $c < a + b$, ta có $c' = 3c - 2(a + b) < c$. Vì $(a + b)^2 = c^2 + 2ab \leq 2c^2$, ta có $a + b \leq \sqrt 2 c < \frac32 c$, nên $c' > 0$.
3. $a' \equiv a \pmod 2$, nên $a'$ lẻ. Các ánh xạ có ánh xạ ngược với hệ số nguyên, nên $\gcd(a', b', c') = \gcd(a, b, c) = 1$. Nếu $b' = 0$, thì $|a'| = c' = 1$, và $B(\pm 1, 0, 1)$ là $(3, 4, 5)$ hoặc $(1, 0, 1)$, cả hai đều bị loại. Nếu $a' < 0$ và $b' < 0$, thì $|a'| + |b'| = 4c - 3(a + b)$. Vì $a'^2 + b'^2 = c'^2$, số này ít nhất bằng $c' = 3c - 2(a + b)$, từ đó $c \geq a + b$, mâu thuẫn.
4. Theo phần 3, $(a, b, c)$ là $B(a', b', c')$, $A(a', -b', c')$ hoặc $C(-a', b', c')$, tùy theo dấu của $a'$ và $b'$. Bộ cha có các thành phần dương, thành phần đầu tiên lẻ, và cạnh huyền nhỏ hơn. Lặp lại, ta đi đến một bộ ba không có bộ cha, và bộ đó chỉ có thể là $(3, 4, 5)$. Vậy mọi bộ ba đều nằm trong cây. Bộ cha và ánh xạ được xác định bởi dấu của $a'$ và $b'$, nên đường đi từ $(3, 4, 5)$ là duy nhất và mỗi bộ ba xuất hiện một lần.
:::

::: solution exr:dio-sqrt-minus-two
Phép chia có trong @sec:dio-cubic: $N(\rho) \leq \frac34 N(\beta) < N(\beta)$. Vậy thuật toán Euclid dừng, và số dư khác không cuối cùng $\delta$ là một ước chung lớn nhất với $\delta = \mu\alpha + \nu\beta$. Nếu một phần tử nguyên tố $\pi$ chia hết $\alpha\beta$ nhưng không chia hết $\alpha$, thì $1 = \mu\alpha + \nu\pi$ sai khác một đơn vị, và $\pi$ chia hết $\beta = \mu\alpha\beta + \nu\pi\beta$. Tính phân tích duy nhất suy ra như với $\mathbb{Z}$, bằng quy nạp theo chuẩn. Cuối cùng, nếu $\alpha\beta = \gamma^3$ với $\alpha$, $\beta$ nguyên tố cùng nhau, thì mỗi nhân tử nguyên tố của $\gamma$ chỉ chia hết một trong hai số $\alpha$, $\beta$, nên số mũ của mỗi nhân tử nguyên tố trong $\alpha$ là bội của 3. Do đó $\alpha = \pm \kappa^3$ với một $\kappa$ nào đó, và $\pm 1 = (\pm 1)^3$.
:::

::: solution exr:dio-catalan
Mihăilescu chứng minh rằng $x^a - y^b = 1$ với các số nguyên $x, y, a, b \geq 2$ chỉ có một nghiệm là $3^2 - 2^3 = 1$. Nếu $b = 2$, phương trình là $x^a = y^2 + 1$, được Lebesgue giải trong $\mathbb{Z}[i]$ như trong @exr:dio-cube-plus-one. Nếu $a = 2$, phương trình là $x^2 = y^b + 1$, phân tích thành $(x - 1)(x + 1) = y^b$ và được giải quyết năm 1965. Với hai số mũ nguyên tố lẻ $p$ và $q$, Mihăilescu làm việc trong trường chia đường tròn của các căn bậc $p$ của đơn vị. Ông dùng định lý Stickelberger về nhóm lớp của trường này và trước hết chứng minh rằng $p^{q - 1} \equiv 1 \pmod{q^2}$ và $q^{p - 1} \equiv 1 \pmod{p^2}$ [@mihailescu2004].
:::

::: solution exr:dio-wiles
Wiles chứng minh rằng mọi đường cong elliptic nửa ổn định trên $\mathbb{Q}$ đều là modular [@wiles1995]. Nếu $a^p + b^p = c^p$ với $p \geq 5$ nguyên tố, thì đường cong Frey $y^2 = x(x - a^p)(x + b^p)$ là nửa ổn định sau khi chọn dấu và thứ tự thích hợp. Ribet chứng minh rằng đường cong này không thể là modular, nên không có nghiệm như vậy. Chứng minh của Wiles so sánh một vành biến dạng của các biểu diễn Galois với một vành Hecke. Một bước của phép so sánh này có một lỗ hổng. Bài báo của Taylor và Wiles chứng minh rằng các vành Hecke có tính chất đại số cần thiết, và điều này lấp lỗ hổng đó [@taylorwiles1995].
:::

::: solution exr:dio-mordell-table
Với $|x| \leq 10^4$ danh sách rỗng với 42 trong số 100 giá trị của $k$. Nhiều điểm nhất thuộc về $k = 17$: mười sáu điểm, với $x = -2, -1, 2, 4, 8, 43, 52, 5234$ và cả hai dấu của $y$. Giá trị $x$ lớn nhất là $8158$, với $k = 24$: $8158^3 + 24 = 736844^2$. Phép tìm kiếm không thể chứng tỏ rằng các danh sách rỗng là đầy đủ.
:::
