---
title: Lời giải
source: content/A4-rings/05-polynomial-rings/solutions.md
source_hash: "80ac88b7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pring-polynomials
1. Trong $\mathbb{Z}[x]$ tích là $2 + 9x + 7x^2 + 12x^3$, có bậc $3$. Trong $(\mathbb{Z}/6)[x]$ nó là $2 + 3x + x^2$, có bậc $2$, vì $12 = 0$ và $9 = 3$. Trong $(\mathbb{Z}/3)[x]$ nó là $2 + x^2$, có bậc $2$.
2. $1 + 3x$ là một phần tử khả nghịch: $(1 + 3x)(1 - 3x) = 1 - 9x^2 = 1$ trong $(\mathbb{Z}/9)[x]$.
3. $x^2 - 2$ thuộc hạt nhân, vì $(\sqrt 2)^2 - 2 = 0$. $x - 2$ thì không, vì $\sqrt 2 - 2 \neq 0$.
:::

::: answer chk:pring-division
1. $x^3 + 2x + 5 = (x - 2)(x^2 + 2x + 6) + 17$. Số dư là $f(2) = 8 + 4 + 5 = 17$, đúng như @prop:pring-factor-theorem nói.
2. $3x^3 + x = 3x(x^2 + 1) - 2x = 3x(x^2 + 1) + 2x$, nên $q = 3x$ và $r = 2x$.
3. Các nghiệm là $2$, $4$, $8$ và $10$, vì $4$, $16$, $64$ và $100$ đều bằng $4$ modulo $12$. Khi đó $x^2 - 4 = (x - 2)(x - 10) = (x - 4)(x - 8)$, vì cả hai tích là $x^2 - 12x + 20 = x^2 + 8$ và $x^2 - 12x + 32 = x^2 + 8$ trong $(\mathbb{Z}/12)[x]$, và $8 = -4$.
:::

::: answer chk:pring-several
1. $(x + y)^3 - (x - y)^3 = 6x^2 y + 2y^3$, có bậc toàn phần $3$.
2. Có $10$: $x^3, y^3, z^3$, sáu đơn thức $x^2 y, x^2 z, y^2 x, y^2 z, z^2 x, z^2 y$, và $xyz$.
3. $x^2 + xy = x(x + y)$ thuộc $(x, y)$. $1 + xy$ thì không, vì mọi phần tử của $(x, y)$ có hệ số tự do bằng $0$.
:::

::: answer chk:pring-content
1. $15x^3 - 25x + 10 = 5(3x^3 - 5x + 2)$, và $-8x^2 - 12 = -4(2x^2 + 3)$.
2. Nhân với $9$ để được $6x^2 + 4x - 18 = 2(3x^2 + 2x - 9)$. Vậy $\tfrac23 x^2 + \tfrac49 x - 2 = \tfrac29 (3x^2 + 2x - 9)$.
3. Trong $\mathbb{Q}[x]$ mọi đa thức khác không đều nguyên bản, vì $2$ khả nghịch. Trong $\mathbb{Z}[x]$ nó không nguyên bản, vì nội dung của nó là $2$.
:::

::: answer chk:pring-gauss-lemma
1. Các nội dung là $2$ và $5$, nên nội dung của tích là $10$ theo @prop:pring-content-product.
2. Các nghiệm của $8x^2 + 2x - 3$ là $\tfrac12$ và $-\tfrac34$, nên $\tfrac14(8x^2 + 2x - 3) = (2x - 1)(x + \tfrac34)$. Nhân nhân tử thứ hai với $4$ để khử $\tfrac14$: $8x^2 + 2x - 3 = (2x - 1)(4x + 3)$.
3. Trong $\mathbb{Z}[x]$, $3x + 6 = 3(x + 2)$, và không nhân tử nào khả nghịch, nên nó không bất khả quy. Trong $\mathbb{Q}[x]$ nó có bậc $1$, nên nó bất khả quy.
:::

::: answer chk:pring-ufd
1. $6x^2 - 6 = 2 \cdot 3 \cdot (x - 1)(x + 1)$.
2. $3$ bất khả quy (loại 1 của @prop:pring-irreducibles), và $3x + 1$ cũng vậy (loại 2). $3x = 3 \cdot x$ và $3x + 3 = 3(x + 1)$ thì không.
3. Như một đa thức theo $y$ trên $\mathbb{Q}[x]$, $x - y$ có các hệ số $x$ và $-1$, nên nó nguyên bản. Nó có bậc $1$, nên nó bất khả quy trên $\mathbb{Q}(x)$, và do đó trong $\mathbb{Q}[x][y]$ theo @prop:pring-irreducible-over-fraction-field.
:::

::: answer chk:pring-rational-roots
1. Các ứng viên là $\pm 1$ và $\pm \tfrac12$. Vì $2x^3 + x^2 - 2x - 1 = (2x + 1)(x^2 - 1)$, các nghiệm là $1$, $-1$ và $-\tfrac12$.
2. Đa thức là monic, nên một nghiệm hữu tỉ là một số nguyên chia hết $1$. Các giá trị tại $1$ và $-1$ là $3$ và $-1$, nên không có nghiệm hữu tỉ.
3. $\sqrt[3]{5}$ là một nghiệm của đa thức monic $x^3 - 5$. Một nghiệm hữu tỉ sẽ là một số nguyên chia hết $5$, và không số nào trong $\pm 1$, $\pm 5$ có lập phương bằng $5$.
:::

## Bài tập

::: solution exr:pring-degree-z6
1. $(2x + 1)(3x + 2) = 6x^2 + 7x + 2 = x + 2$, có bậc $1 < 1 + 1$. $(3x^2 + 1)(2x + 3) = 6x^3 + 9x^2 + 2x + 3 = 3x^2 + 2x + 3$, có bậc $2 < 2 + 1$.
2. $(2x)(3x) = 6x^2 = 0$. Ngoài ra $(2x + 2)(3x + 3) = 6(x + 1)^2 = 0$.
3. Công thức $\deg fg = \deg f + \deg g$ cần tích các hệ số cao nhất khác không, nên nó cần một miền nguyên. Trong $\mathbb{Z}/6$, $2 \cdot 3 = 0$.
:::

::: solution exr:pring-divide-monic
1. $x^5 - 3x^3 + 2x + 7 = (x^2 + 2x - 1)(x^3 - 2x^2 + 2x - 6) + 16x + 1$. Tích là $x^5 - 3x^3 - 14x + 6$, và cộng thêm $16x + 1$ cho số bị chia.
2. $x^4 + 1 = (x^2 + 2)(x^2 + 3)$ trong $(\mathbb{Z}/5)[x]$, với số dư $0$. Vậy $x^4 + 1$ khả quy trên $\mathbb{F}_5$, dù nó không có nghiệm ở đó: $a^4 = 1$ với mỗi $a \neq 0$ theo định lý nhỏ Fermat, nên $a^4 + 1 = 2$, và $0^4 + 1 = 1$.
:::

::: solution exr:pring-content-compute
1. $18x^4 - 12x^2 + 30 = 6(3x^4 - 2x^2 + 5)$. $-14x^3 + 21x - 35 = -7(2x^3 - 3x + 5)$, với dấu được chọn sao cho phần nguyên bản có hệ số cao nhất dương. $20x^3 - 30x^2 + 45x = 5(4x^3 - 6x^2 + 9x)$.
2. Nhân với $12$ để được $9x^2 - 6x + 10$, vốn nguyên bản. Vậy $\tfrac34 x^2 - \tfrac12 x + \tfrac56 = \tfrac1{12}(9x^2 - 6x + 10)$.
:::

::: solution exr:pring-rational-roots-find
Với $2x^4 - x^3 - 8x^2 + x + 6$ các ứng viên là $\pm 1, \pm 2, \pm 3, \pm 6, \pm \tfrac12, \pm \tfrac32$. Các nghiệm là $1$, $-1$, $2$ và $-\tfrac32$, và
$$ 2x^4 - x^3 - 8x^2 + x + 6 = (x - 1)(x + 1)(x - 2)(2x + 3) . $$
Với $3x^3 - x^2 + 3x - 1$ các ứng viên là $\pm 1, \pm \tfrac13$, và nghiệm duy nhất là $\tfrac13$. Nhóm các số hạng cho $3x^3 - x^2 + 3x - 1 = (3x - 1)(x^2 + 1)$. Nhân tử $x^2 + 1$ nguyên bản, có bậc $2$ và không có nghiệm hữu tỉ, nên nó bất khả quy. Mọi nhân tử đều nguyên bản có bậc $1$ hoặc bất khả quy trên $\mathbb{Q}$, nên cả hai phân tích đều là phân tích thành các phần tử bất khả quy theo @prop:pring-irreducibles.
:::

::: solution exr:pring-units-z4
1. $(1 + 2x)^2 = 1 + 4x + 4x^2 = 1$, nên $1 + 2x$ là nghịch đảo của chính nó.
2. Viết $f = a_0 + n$ với $n = a_1 x + a_2 x^2$. Mọi hệ số của $n^2$ đều là bội của $4$, nên $n^2 = 0$. Vì $a_0^2 = 1$, $f = a_0(1 + m)$ với $m = a_0 n$ và $m^2 = 0$. Khi đó $(1 + m)(1 - m) = 1$, nên $f$ khả nghịch. Có $2 \cdot 2 \cdot 2 = 8$ đa thức như vậy.
3. @prop:pring-units giả thiết $R$ là một miền nguyên, và $\mathbb{Z}/4$ không phải, vì $2 \cdot 2 = 0$.
:::

::: solution exr:pring-roots-z15
1. Các nghiệm là $1$, $4$, $11$ và $14$, vì $1$, $16$, $121$ và $196$ đều bằng $1$ modulo $15$. Khi đó $x^2 - 1 = (x - 1)(x - 14) = (x - 4)(x - 11)$, vì $x^2 - 15x + 44 = x^2 - 1$ trong $(\mathbb{Z}/15)[x]$.
2. $15 \mid a^2 - 1$ khi và chỉ khi $3 \mid a^2 - 1$ và $5 \mid a^2 - 1$, tức là khi $a \equiv \pm 1 \pmod 3$ và $a \equiv \pm 1 \pmod 5$. Bốn cách chọn dấu cho bốn nghiệm: $1$ ứng với $(1, 1)$, $4$ ứng với $(1, -1)$, $11$ ứng với $(-1, 1)$ và $14$ ứng với $(-1, -1)$.
3. $\mathbb{Z}/15$ không phải một miền nguyên, vì $3 \cdot 5 = 0$.
:::

::: solution exr:pring-content-product
1. $fg = 36x^3 + 78x^2 + 54x + 12$, có nội dung $6 = 2 \cdot 3 = \operatorname{cont}(f) \operatorname{cont}(g)$.
2. Theo @prop:pring-content-product, $\operatorname{cont}(f) \operatorname{cont}(g) \sim \operatorname{cont}(fg)$, vốn là một phần tử khả nghịch. Một ước của một phần tử khả nghịch là phần tử khả nghịch, nên cả hai nội dung đều khả nghịch.
3. Cho $p$ là một phần tử nguyên tố, đặt $m = \deg g$, và cho $i$ là chỉ số nhỏ nhất với $p \nmid a_i$. Hệ số của $x^{i + m}$ trong $fg$ là $\sum_k a_k b_{i + m - k}$. Các số hạng với $k < i$ chia hết cho $p$, các số hạng với $k > i$ bằng $0$, vì $b_j = 0$ với $j > m$, và số hạng với $k = i$ là $a_i b_m = a_i$. Vậy $p$ không chia hết hệ số này.
:::

::: solution exr:pring-x4-plus-1
1. Đa thức là monic, nên một nghiệm hữu tỉ là $\pm 1$, và $(\pm 1)^4 + 1 = 2$.
2. Theo phần 1, không có nhân tử bậc $1$ hoặc $3$. Nếu $x^4 + 1 = GH$ trong $\mathbb{Q}[x]$ với hai nhân tử bậc $2$, phần 1 của @prop:pring-irreducible-over-fraction-field cho $x^4 + 1 = gh$ trong $\mathbb{Z}[x]$ với $\deg g = \deg h = 2$. Tích các hệ số cao nhất bằng $1$, nên chúng cùng bằng $1$ hoặc cùng bằng $-1$. Trong trường hợp thứ hai thay $g$ và $h$ bằng $-g$ và $-h$.
3. Khi đó $bd = 1$, $a + c = 0$, $b + d + ac = 0$ và $ad + bc = 0$. Vậy $b = d = \pm 1$, $c = -a$, và $a^2 = b + d = \pm 2$. Không số nguyên nào có bình phương bằng $2$ hoặc $-2$. Vậy $x^4 + 1$ bất khả quy trong $\mathbb{Q}[x]$, và, vì nó nguyên bản, cũng bất khả quy trong $\mathbb{Z}[x]$.
:::

::: solution exr:pring-two-x
1. Một phần tử $2g + xh$ có hệ số tự do $2g(0)$, là số chẵn. Ngược lại, nếu $f$ có hệ số tự do $2c$, thì $f = 2c + x \cdot \tfrac{f - 2c}{x}$, và $\tfrac{f - 2c}{x}$ thuộc $\mathbb{Z}[x]$.
2. Cho $(2, x) = (d)$. Khi đó $d \mid 2$, nên $\deg d = 0$ và $d \in \{\pm 1, \pm 2\}$. Nếu $d = \pm 1$, thì $1 \in (2, x)$, trái với phần 1. Nếu $d = \pm 2$, thì $2 \mid x$, điều này sai.
3. Ánh xạ $f \mapsto f(0) \bmod 2$ là một đồng cấu từ $\mathbb{Z}[x]$ lên $\mathbb{F}_2$, và theo phần 1 hạt nhân của nó là $(2, x)$. Theo @thm:rquo-first-isomorphism, $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$, một trường, nên $(2, x)$ là tối đại (@thm:rquo-prime-maximal).
:::

::: solution exr:pring-evaluation-kernel
1. Chia cho đa thức monic $x - 3$: $f = (x - 3)q + f(3)$. Vậy $f(3) = 0$ khi và chỉ khi $x - 3$ chia hết $f$, và hạt nhân là $(x - 3)$. Ảnh là $\mathbb{Z}$, không phải một trường.
2. Chia cho $x^2 + 1$: $f = (x^2 + 1)q + a + bx$ với $a, b \in \mathbb{Z}$, và $f(i) = a + bi$. Giá trị này bằng $0$ khi và chỉ khi $a = b = 0$, nên hạt nhân là $(x^2 + 1)$. Ảnh là $\mathbb{Z}[i]$, không phải một trường, vì $2$ không có nghịch đảo.
3. Chia cho $x^2 - 2$: $f(\sqrt 2) = a + b\sqrt 2$ với $a, b \in \mathbb{Q}$. Nếu $b \neq 0$, thì $\sqrt 2 = -a/b$ là số hữu tỉ, điều này sai. Vậy $f(\sqrt 2) = 0$ khi và chỉ khi $a = b = 0$, và hạt nhân là $(x^2 - 2)$. Ảnh $\{a + b\sqrt 2\}$ là một trường, vì $x^2 - 2$ bất khả quy trên $\mathbb{Q}$, nên hạt nhân là tối đại (@cor:ufd-polynomial-field).
:::

::: solution exr:pring-gauss-proof
Hệ số của $x^{i + j}$ trong $fg$ là $\sum_k a_k b_{i + j - k}$. Với $k < i$, $p \mid a_k$. Với $k > i$, chỉ số $i + j - k$ nhỏ hơn $j$, nên $p \mid b_{i + j - k}$. Số hạng còn lại là $a_i b_j$, và $p \nmid a_i b_j$ theo bổ đề Euclid, vì $p$ nguyên tố. Vậy $p$ không chia hết tổng. Chứng minh dùng tính chất $p$ là một phần tử nguyên tố. Chứng minh trong @sec:pring-gauss-lemma dùng cùng tính chất đó dưới dạng $\mathbb{Z}/(p)$ là một miền nguyên. Lập luận trên chính là chứng minh rằng $(\mathbb{Z}/(p))[x]$ là một miền nguyên, đọc với các hạng tử thấp nhất thay cho các hạng tử cao nhất.
:::

::: solution exr:pring-ufd-proof
1. Bổ đề Gauss xuất hiện ở ba chỗ. @prop:pring-content-product chỉ ra rằng một hằng số nguyên tố là nguyên tố trong $\mathbb{Z}[x]$. @lem:pring-divides-primitive đưa một phép chia trong $\mathbb{Q}[x]$ xuống $\mathbb{Z}[x]$. @prop:pring-irreducible-over-fraction-field cho tương ứng giữa các phần tử bất khả quy có bậc dương của $\mathbb{Z}[x]$ và các phần tử bất khả quy của $\mathbb{Q}[x]$. Sự tồn tại của các phân tích chỉ dùng bậc và nội dung.
2. Như một đa thức theo $y$ trên $R = F[x]$, $y^2 - x^3$ là monic, nên nguyên bản. Nó có bậc $2$ theo $y$, nên nó chỉ khả quy trên $K = F(x)$ nếu nó có một nghiệm $r$ trong $K$. Theo @cor:pring-rational-roots, $r \in F[x]$, và $r^2 = x^3$ cho $2 \deg r = 3$, điều này không thể xảy ra. Vậy $y^2 - x^3$ bất khả quy trên $K$, và trong $F[x][y]$ theo @prop:pring-irreducible-over-fraction-field.
3. $x^3 y - x y^3 = xy(x^2 - y^2) = x \cdot y \cdot (x - y)(x + y)$. Mỗi nhân tử có bậc toàn phần $1$, nên trong một phân tích của nó, một nhân tử có bậc toàn phần $0$, tức là một hằng số khác không, vốn khả nghịch. Vậy mỗi nhân tử bất khả quy.
:::

::: solution exr:pring-pid-field
1. Ánh xạ $f \mapsto f(0)$ là một đồng cấu từ $R[x]$ lên $R$. Phép chia cho đa thức monic $x$ cho $f = xq + f(0)$, nên hạt nhân của nó là $(x)$, và @thm:rquo-first-isomorphism cho $R[x]/(x) \cong R$.
2. Vì $R$ là một miền nguyên, $(x)$ là một iđêan nguyên tố (@thm:rquo-prime-maximal), nên $x$ là một phần tử nguyên tố (@prop:ufd-prime-ideal), và do đó bất khả quy. Trong một PID, @prop:ufd-pid-irreducible-maximal nói rằng $(x)$ là tối đại. Vậy $R \cong R[x]/(x)$ là một trường.
3. Nếu $R$ là một trường, $R[x]$ là một PID theo @cor:ufd-polynomial-field. Phần 2 cho chiều ngược lại.
4. Lấy $(a, x)$. Cho $(a, x) = (d)$. Khi đó $d \mid a$, nên $\deg d = 0$ và $d \in R$. Ngoài ra $d \mid x$, nên $x = d h$, và so sánh các hệ số cao nhất chỉ ra rằng $d$ khả nghịch. Vậy $1 \in (a, x)$, chẳng hạn $1 = ag + xh$. Các hệ số tự do cho $1 = a g(0)$, nên $a$ khả nghịch, trái với cách chọn $a$.
:::

::: solution exr:pring-nilpotent-units
1. Cho $a^N = 0$. Khi đó $(1 + a)(1 - a + a^2 - \cdots + (-a)^{N - 1}) = 1 - (-a)^N = 1$.
2. Trong một vành giao hoán, tổng của các phần tử lũy linh là lũy linh: nếu $u^s = 0$ và $v^t = 0$, mọi số hạng của $(u + v)^{s + t}$ theo định lý nhị thức đều chứa $u^s$ hoặc $v^t$. Vậy $h = a_1 x + \dots + a_n x^n$ lũy linh trong $R[x]$. Khi đó $f = a_0(1 + a_0^{-1} h)$, và $a_0^{-1} h$ lũy linh, nên $f$ khả nghịch theo phần 1.
3. Cho $g = b_0 + \dots + b_m x^m$ với $fg = 1$, và cho $n \geq 1$. Các hệ số tự do cho $a_0 b_0 = 1$. Với $0 \leq r \leq m$, hệ số của $x^{n + m - r}$ trong $fg$ bằng $0$, vì $n + m - r \geq n \geq 1$:
$$ a_n b_{m - r} + a_{n - 1} b_{m - r + 1} + \dots + a_{n - r} b_m = 0 , $$
với $a_k = 0$ khi $k < 0$. Nhân với $a_n^r$. Theo quy nạp mỗi số hạng $a_n^r b_{m - s}$ với $s < r$ bằng $a_n^{r - s - 1} (a_n^{s + 1} b_{m - s}) = 0$. Vậy $a_n^{r + 1} b_{m - r} = 0$. Với $r = m$ đây là $a_n^{m + 1} b_0 = 0$, và $b_0$ khả nghịch, nên $a_n^{m + 1} = 0$. Khi đó $f - a_n x^n$ là một phần tử khả nghịch cộng một phần tử lũy linh, nên khả nghịch, có bậc nhỏ hơn $n$. Theo quy nạp theo $n$, các hệ số $a_1, \dots, a_{n - 1}$ của nó lũy linh.
4. Trong $\mathbb{Z}/4$ các phần tử khả nghịch là $1$ và $3$, và các phần tử lũy linh là $0$ và $2$. Điều này cho các phần tử khả nghịch của @exr:pring-units-z4.
:::

::: solution exr:pring-gauss-art42
1. Cho $f$ và $g$ monic trong $\mathbb{Q}[x]$ với $fg \in \mathbb{Z}[x]$. Viết $f = c f_1$ và $g = d g_1$ với $c, d \in \mathbb{Q}$ và $f_1$, $g_1$ nguyên bản trong $\mathbb{Z}[x]$ (@prop:pring-content-fraction). Khi đó $fg = cd \, f_1 g_1$, và $f_1 g_1$ nguyên bản theo @thm:pring-gauss-lemma. Ngoài ra $fg$ là monic, nên nó nguyên bản. Tính duy nhất trong @prop:pring-content-fraction cho $cd = \pm 1$. Cho $\alpha$ và $\beta$ là các hệ số cao nhất của $f_1$ và $g_1$. Khi đó $c \alpha = 1$ và $d \beta = 1$, nên $\alpha \beta = \pm 1$. Khi đó cả hai đều bằng $\pm 1$, nên $c = \pm 1$ và $d = \pm 1$, và $f = \pm f_1$ và $g = \pm g_1$ thuộc $\mathbb{Z}[x]$.
2. Cho $f$ monic trong $\mathbb{Z}[x]$ với $f = GH$ trong $\mathbb{Q}[x]$. Chia $G$ cho hệ số cao nhất của nó và nhân $H$ với hệ số đó, sao cho $G$ và $H$ là monic. Khẳng định của Gauss cho $G, H \in \mathbb{Z}[x]$. Đây là phần 1 của @prop:pring-irreducible-over-fraction-field với $f$ monic, và phần 2 suy ra từ nó như trong bài. Với một $f$ nguyên bản không monic, khẳng định của Gauss không áp dụng trực tiếp được, và cần đến nội dung.
3. Một cách khái quát, Gauss lấy một số nguyên tố $p$ chia hết một mẫu số, và các lũy thừa cao nhất của $p$ trong các mẫu số của mỗi nhân tử. Sau đó ông tìm một hệ số của tích mà mẫu số của nó giữ lại tích của hai lũy thừa này. Sau khi khử mẫu, đây là lập luận chỉ số nhỏ nhất của @exr:pring-gauss-proof.
:::

::: solution exr:pring-lagrange
1. Gauss chia đồng dư cho $x - a$ với một nghiệm $a$, và chỉ ra rằng mỗi nghiệm khác $b$ là một nghiệm của thương, vì $(b - a) q(b) \equiv 0$ và $p \nmid b - a$ cho $p \mid q(b)$. Đây là chứng minh của @thm:pring-roots, với miền nguyên $\mathbb{F}_p$ được viết bằng đồng dư.
2. Chia @eq:pring-fermat-product cho $x$: $x^{p - 1} - 1 = \prod_{a \neq 0} (x - a)$ trong $\mathbb{F}_p[x]$. Các hệ số tự do cho $-1 = (-1)^{p - 1} (p - 1)!$. Với $p$ lẻ, $(-1)^{p - 1} = 1$, nên $(p - 1)! \equiv -1 \pmod p$. Với $p = 2$, $1! = 1 \equiv -1 \pmod 2$.
3. Đa thức $x^2 - 1$ có bốn nghiệm $1, 3, 5, 7$ modulo $8$ và bốn nghiệm $1, 4, 11, 14$ modulo $15$. Bước bị hỏng là phép giản ước: modulo $8$, $(3 - 1)(3 + 1) = 8 \equiv 0$, nhưng cả $2$ lẫn $4$ đều khác $0$.
:::

::: solution exr:pring-content-compute-go
1. Dựng các cặp bằng `New` với các hệ số ngẫu nhiên, nhân bằng `Mul`, và so sánh `Content` của tích với tích của hai nội dung. Bài kiểm thử `TestGaussLemma` của gói làm việc này, và phép kiểm tra đúng trong mọi trường hợp.
2. Trong một lần chạy với 200000 đa thức cho mỗi $N$, tỉ lệ các đa thức nguyên bản xấp xỉ $0.958$ với $N = 10$, $0.963$ với $N = 100$ và $0.964$ với $N = 1000$. Với $N$ nhỏ các hệ số thường nhỏ hơn và có chung một nhân tử, và tỉ lệ tiến tới giới hạn khi $N$ tăng.
3. Các nghiệm là $\tfrac{k + 1}{k}$ với $k = 1, \dots, 8$, tức là $\tfrac98, \tfrac87, \dots, \tfrac32, 2$. Ở đây $a_0 = 9!$ có $160$ ước dương và $a_8 = 8!$ có $96$ ước dương, nên phép tìm kiếm thử nhiều nhất $2 \cdot 160 \cdot 96 = 30720$ phân số, và ít hơn sau phép kiểm tra ước chung lớn nhất.
:::
