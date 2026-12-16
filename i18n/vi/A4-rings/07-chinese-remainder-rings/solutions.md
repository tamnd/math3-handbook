---
title: Lời giải
source: content/A4-rings/07-chinese-remainder-rings/solutions.md
source_hash: "a0214575"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rcrt-coprime
1. $22 = 15 + 7$ và $15 = 2 \cdot 7 + 1$, nên $1 = 15 - 2(22 - 15) = 3 \cdot 15 - 2 \cdot 22$. Lấy $a = 45$ và $b = -44$.
2. $x^2 + 1 = (x + 1)(x - 1) + 2$, và $2$ là phần tử khả nghịch của $\mathbb{Q}$, nên $(x^2 + 1)$ và $(x + 1)$ nguyên tố cùng nhau. Vì $x + 1$ chia hết $x^2 - 1$, tổng $(x^2 - 1) + (x + 1)$ là $(x + 1)$, không phải $\mathbb{Q}[x]$. Hai iđêan này không nguyên tố cùng nhau.
3. Với $10\mathbb{Z}$ và $15\mathbb{Z}$: $IJ = 150\mathbb{Z}$ và $I \cap J = 30\mathbb{Z}$. Với $10\mathbb{Z}$ và $21\mathbb{Z}$, vốn nguyên tố cùng nhau: $IJ = I \cap J = 210\mathbb{Z}$.
:::

::: answer chk:rcrt-theorem
1. $M = 36$. $M_1 = 9 \equiv 1 \pmod 4$, nên $e_1 = 9$. $M_2 = 4$ có nghịch đảo $7$ modulo $9$, nên $e_2 = 28$. Khi đó $x = 3 \cdot 9 + 7 \cdot 28 = 223 \equiv 7 \pmod{36}$. Kiểm tra: $7 \equiv 3 \pmod 4$.
2. $f = 5 e_1 + e_2 = \tfrac52 (x + 1) + \tfrac12 (1 - x) = 2x + 3$. Khi đó $f(1) = 5$ và $f(-1) = 1$.
3. $6 \cdot 10 \cdot 15 = 900 = 30 \cdot 30$. Modulo $2$ các thừa số $6$ và $10$ bằng $0$, modulo $3$ các thừa số $6$ và $15$ bằng $0$, và modulo $5$ các thừa số $10$ và $15$ bằng $0$. Vậy tích nằm trong $2\mathbb{Z} \cap 3\mathbb{Z} \cap 5\mathbb{Z} = 30\mathbb{Z}$. Các số $15$, $10$, $6$ là các $e_i$ cho các môđun $2$, $3$, $5$, và $e_i e_j = 0$ với $i \neq j$.
:::

::: answer chk:rcrt-products
1. $\mathbb{Z}^\times = \{\pm 1\}$ và $(\mathbb{Z}/4)^\times = \{1, 3\}$, nên các phần tử khả nghịch là $(1, 1)$, $(1, 3)$, $(-1, 1)$, $(-1, 3)$. Cả hai nhân tử chỉ có các phần tử lũy đẳng $0$ và $1$, nên các phần tử lũy đẳng là $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$.
2. Một trường có các iđêan $0$ và toàn bộ trường. Vậy các iđêan là $0 \times 0$, $\mathbb{Q} \times 0$, $0 \times \mathbb{Q}$ và $\mathbb{Q} \times \mathbb{Q}$. Các iđêan tối đại là $\mathbb{Q} \times 0$ và $0 \times \mathbb{Q}$.
3. $5^2 = 25 \equiv 5$, nên $e = 5$ thỏa mãn, và $1 - e = -4 = 6$. Khi đó $5 \cdot \mathbb{Z}/10 = \{0, 5\}$, với phần tử đơn vị $5$, là $\mathbb{Z}/2$, và $6 \cdot \mathbb{Z}/10 = \{0, 2, 4, 6, 8\}$, với phần tử đơn vị $6$, là $\mathbb{Z}/5$.
:::

::: answer chk:rcrt-interpolation
1. Đặt $f = ax^2 + bx + c$. Khi đó $c = 1$, $a - b + 1 = 4$ và $a + b + 1 = 0$, nên $a = 1$, $b = -2$ và $f = x^2 - 2x + 1 = (x - 1)^2$.
2. $f$ triệt tiêu tại $2$ và $3$, nên $f = c(x - 2)(x - 3)$. Khi đó $f(1) = 2c = 1$ cho $c = 3$, và $f = 3x^2 - 15x + 18 = 3x^2 + 3$ trên $\mathbb{F}_5$.
3. $f \equiv 1 + 2x \pmod{x^2}$, nên $f = 1 + 2x + cx^2$. Khi đó $f(1) = 3 + c = 0$, và $f = 1 + 2x - 3x^2$.
:::

::: answer chk:rcrt-computing
1. Các số dư là $123 \cdot 45 \equiv 4 \cdot 3 \equiv 5 \pmod 7$, $\equiv 2 \cdot 1 = 2 \pmod{11}$ và $\equiv 6 \cdot 6 \equiv 10 \pmod{13}$. Số dựng lại được là $530$. Nhưng $123 \cdot 45 = 5535 > 1001$, nên $M$ quá nhỏ, và $530 = 5535 - 5 \cdot 1001$. Một số nguyên tố thứ tư $17$ cho $M = 17017$, như vậy là đủ.
2. Tích có tối đa $200$ chữ số. Một số nguyên tố giữa $9000$ và $10^4$ có hơn $3.95$ chữ số, và $51 \cdot 3.95 > 201$. Vậy $51$ số nguyên tố như vậy là đủ. Năm mươi số nguyên tố nhỏ hơn $10^4$ không phải lúc nào cũng đủ, vì tích của chúng nhỏ hơn $10^{200}$, và tích của hai số có thể lớn hơn.
3. $18$ đồng dư với $3$ modulo $5$ và với $4$ modulo $7$. Trong khoảng từ $-17.5$ đến $17.5$ đó là $18 - 35 = -17$.
:::

::: answer chk:rcrt-zn
1. $45 = 9 \cdot 5$, nên $(\mathbb{Z}/45)^\times \cong (\mathbb{Z}/9)^\times \times (\mathbb{Z}/5)^\times \cong \mathbb{Z}/6 \times \mathbb{Z}/4$, và $\varphi(45) = 24$.
2. $36 = 4 \cdot 9$ có hai ước nguyên tố, nên có $4$ phần tử lũy đẳng: $0$, $1$, $9$ (bằng $1$ modulo $4$ và $0$ modulo $9$) và $28$ (bằng $0$ modulo $4$ và $1$ modulo $9$).
3. $24 = 8 \cdot 3$, nên có $4 \cdot 2 = 8$ căn. Chúng là $1, 5, 7, 11, 13, 17, 19, 23$, tất cả các phần tử khả nghịch của $\mathbb{Z}/24$.
:::

## Bài tập

::: solution exr:rcrt-system
1. $M = 180$. $M_1 = 45 \equiv 1 \pmod 4$, nên $e_1 = 45$. $M_2 = 20 \equiv 2 \pmod 9$, với nghịch đảo $5$, nên $e_2 = 100$. $M_3 = 36 \equiv 1 \pmod 5$, nên $e_3 = 36$. Khi đó $x = 45 + 200 + 108 = 353 \equiv 173 \pmod{180}$. Kiểm tra: $173 = 43 \cdot 4 + 1 = 19 \cdot 9 + 2 = 34 \cdot 5 + 3$.
2. Đồng dư $x \equiv 5 \pmod 6$ là cặp $x \equiv 1 \pmod 2$ và $x \equiv 2 \pmod 3$. Đồng dư đầu suy ra từ $x \equiv 3 \pmod 4$. Vậy hệ là $x \equiv 3 \pmod 4$, $x \equiv 2 \pmod 3$, với các môđun nguyên tố cùng nhau, và các nghiệm của nó là $x \equiv 11 \pmod{12}$.
3. $x \equiv 1 \pmod 4$ làm $x$ lẻ, còn $x \equiv 2 \pmod 6$ làm $x$ chẵn.
:::

::: solution exr:rcrt-idempotents-z12
1. Các bình phương của $0, 1, \dots, 11$ modulo $12$ là $0, 1, 4, 9, 4, 1, 0, 1, 4, 9, 4, 1$. Vậy $x^2 = x$ với $x = 0, 1, 4, 9$.
2. $12 = 4 \cdot 3$ có hai ước nguyên tố, nên có $2^2 = 4$ phần tử lũy đẳng. $4$ bằng $0$ modulo $4$ và $1$ modulo $3$, còn $9$ bằng $1$ modulo $4$ và $0$ modulo $3$.
3. $4 \cdot \mathbb{Z}/12 = \{0, 4, 8\}$ có phần tử đơn vị $4$, vì $4 \cdot 4 = 16 = 4$ và $4 \cdot 8 = 32 = 8$. Nó là $\mathbb{Z}/3$. Và $9 \cdot \mathbb{Z}/12 = \{0, 3, 6, 9\}$ có phần tử đơn vị $9$, vì $9 \cdot 3 = 27 = 3$, $9 \cdot 6 = 54 = 6$ và $9 \cdot 9 = 81 = 9$. Nó là nhóm cyclic cấp $4$ với phép cộng, sinh bởi $9$, nên nó là $\mathbb{Z}/4$. Điều này cho $\mathbb{Z}/12 \cong \mathbb{Z}/3 \times \mathbb{Z}/4$.
:::

::: solution exr:rcrt-three-values
1. Với các nút $-1$, $1$, $2$:
   $$ l_0 = \frac{(x - 1)(x - 2)}{6}, \qquad l_1 = -\frac{(x + 1)(x - 2)}{2}, \qquad l_2 = \frac{(x + 1)(x - 1)}{3} . $$
   Vậy $f = 2 l_0 + 5 l_2 = \frac13 (x^2 - 3x + 2) + \frac53 (x^2 - 1) = 2x^2 - x - 1$. Kiểm tra: $f(2) = 8 - 2 - 1 = 5$.
2. Đặt $f = ax^2 + bx + c$. Khi đó $c = 1$, $a + b = 1$ và $4a + 2b = 3$. Vậy $2a = 3 - 2 = 1$, $a = 4$ và $b = -3 = 4$. Vậy $f = 4x^2 + 4x + 1 = (2x + 1)^2$, và $f(2) = 25 = 4$ trong $\mathbb{F}_7$.
:::

::: solution exr:rcrt-x-and-x-minus-1
1. $x - (x - 1) = 1$. Tích của chúng là $(x(x - 1)) = (x^2 - x)$.
2. Phép lấy giá trị tại $0$ cho $\mathbb{Z}[x]/(x) \cong \mathbb{Z}$, và phép lấy giá trị tại $1$ cho $\mathbb{Z}[x]/(x - 1) \cong \mathbb{Z}$ (@prop:pring-factor-theorem). @thm:rcrt-crt cho đẳng cấu.
3. Từ $1 = x + (1 - x)$ với $x \in (x)$ và $1 - x \in (x - 1)$, phần tử cho iđêan $(x)$ là $e_1 = 1 - x$, với các giá trị $(1, 0)$, và phần tử cho $(x - 1)$ là $e_2 = x$, với các giá trị $(0, 1)$. Modulo $x^2 - x$ ta có $x^2 \equiv x$, và $(1 - x)^2 = 1 - 2x + x^2 \equiv 1 - x$.
4. $f(2) - f(0)$ là một tổng các số hạng $a_j 2^j$ với $j \geq 1$, nên nó chẵn. Vậy $(0, 1)$ không phải một cặp $(f(0), f(2))$. Các iđêan $(x)$ và $(x - 2)$ không nguyên tố cùng nhau (@ex:rcrt-coprime-poly).
:::

::: solution exr:rcrt-product-intersection
1. $(I \cap J)(I + J)$ được sinh bởi các tích $c(a + b)$ với $c \in I \cap J$, $a \in I$ và $b \in J$. Ở đây $ca = ac$ nằm trong $IJ$, vì $c \in J$, và $cb$ nằm trong $IJ$, vì $c \in I$.
2. Nếu $I + J = R$, thì $I \cap J = (I \cap J)R \subseteq IJ \subseteq I \cap J$.
3. $IJ = (x^2, xy)$ và $I \cap J = (x)$, vì $(x) \subseteq (x, y)$. Mọi số hạng của một phần tử của $(x^2, xy)$ có bậc toàn phần ít nhất $2$, nên $x \notin IJ$. Ở đây $I + J = (x, y)$ không phải toàn bộ vành.
:::

::: solution exr:rcrt-gaussian-5
1. Theo @prop:ufd-gaussian-mod-p, $\mathbb{Z}[i]/(5) \cong \mathbb{F}_5[x]/(x^2 + 1)$. Trong $\mathbb{F}_5$, $x^2 + 1 = x^2 - 4 = (x - 2)(x + 2)$. Hai nhân tử nguyên tố cùng nhau, vì $(x + 2) - (x - 2) = 4$ là phần tử khả nghịch. Vậy $\mathbb{F}_5[x]/(x^2 + 1) \cong \mathbb{F}_5 \times \mathbb{F}_5$, qua $f \mapsto (f(2), f(-2))$, với $i$ được biến thành $(2, -2)$.
2. Phần tử có các giá trị $(1, 0)$ là $(x + 2)/4 = 4(x + 2) = 4x + 3$, tức là $3 + 4i$. Thật vậy $(3 + 4i)^2 = -7 + 24i \equiv 3 + 4i \pmod 5$. Phần tử kia là $1 - (3 + 4i) \equiv 3 + i$, và $(3 + i)^2 = 8 + 6i \equiv 3 + i$.
3. $\mathbb{Z}[i]/(3) \cong \mathbb{F}_3[x]/(x^2 + 1)$. Đa thức $x^2 + 1$ có các giá trị $1, 2, 2$ tại $0, 1, 2$, nên nó không có nghiệm và bất khả quy trên $\mathbb{F}_3$. Thương là một trường có $9$ phần tử. Một trường chỉ có các phần tử lũy đẳng $0$ và $1$, nên theo @prop:rcrt-idempotent-split nó không phải tích của hai vành khác không.
:::

::: solution exr:rcrt-hermite-one
1. $f = 2 - (x - 1) + 2(x - 1)^2 = 2x^2 - 5x + 5$, vì $c_2 = f''(1)/2 = 2$.
2. $f \equiv 1 \pmod{x^2}$ có nghĩa là $f(0) = 1$ và $f'(0) = 0$, nên $f = 1 + cx^2$. Khi đó $f(1) = 1 + c = 0$, và $f = 1 - x^2$.
3. Với một điểm $a$ có bội $m$, đa thức $f$ duy nhất có bậc nhỏ hơn $m$ là lớp của $f$ modulo $(x - a)^m$, tức là $\sum_{j < m} \frac{f^{(j)}(a)}{j!} (x - a)^j$. Đây là công thức Taylor tại $a$, cắt sau số hạng bậc $m - 1$.
:::

::: solution exr:rcrt-roots-105
1. $e_1 = 70$, $e_2 = 21$, $e_3 = 15$, như trong @ex:rcrt-sunzi.
2. Các tổng $\pm 70 \pm 21 \pm 15$ modulo $105$ là
   $$ 1, \ 76, \ 64, \ 34, \ 71, \ 41, \ 29, \ 104 $$
   với các dấu $+++$, $++-$, $+-+$, $+--$, $-++$, $-+-$, $--+$, $---$. Chẳng hạn $29^2 = 841 = 8 \cdot 105 + 1$.
3. $\gcd(28, 105) = 7$, $\gcd(33, 105) = 3$, $\gcd(40, 105) = 5$, $\gcd(63, 105) = 21$, $\gcd(70, 105) = 35$, $\gcd(75, 105) = 15$, với $u = 29, 34, 41, 64, 71, 76$. Mỗi số là tích của các số nguyên tố $p$ với $u \equiv 1 \pmod p$.
:::

::: solution exr:rcrt-crt-induction
1. Cho $a + b = 1$ với $a \in I$, $b \in J$. Cặp $(r + I, s + J)$ là ảnh của $rb + sa$, vì $b \equiv 1$ và $a \equiv 0$ modulo $I$, còn $b \equiv 0$ và $a \equiv 1$ modulo $J$. Hạt nhân là $I \cap J = IJ$ theo @prop:rcrt-product-inter.
2. $I_k$ nguyên tố cùng nhau với mỗi $I_1, \dots, I_{k-1}$, nên nó nguyên tố cùng nhau với tích $J$ của chúng theo @lem:rcrt-coprime-product. Trường hợp $k = 2$ cho $R/JI_k \cong R/J \times R/I_k$.
3. Theo giả thiết quy nạp $R/J \cong R/I_1 \times \dots \times R/I_{k-1}$. Kết hợp hai đẳng cấu. Cả hai biến lớp của $r$ thành các lớp của $r$ tại mỗi vị trí, nên kết quả là ánh xạ của @eq:rcrt-map.
:::

::: solution exr:rcrt-split-direct
1. $re + se = (r + s)e$ và $(re)(se) = (rs)e^2 = (rs)e$, nên $Re$ đóng. Nó chứa $0 = 0e$ và $-re = (-r)e$. Với mọi $re$, $e \cdot re = re^2 = re$, nên $e$ là phần tử đơn vị của nó. Các tiên đề vành đúng vì chúng đúng trong $R$.
2. Ánh xạ bảo toàn tổng. Nó bảo toàn tích, vì $(rs)e = (re)(se)$ và $(rs)(1 - e) = (r(1 - e))(s(1 - e))$, và nó biến $1$ thành $(e, 1 - e)$, phần tử đơn vị. Nếu $re = 0$ và $r(1 - e) = 0$, thì $r = re + r(1 - e) = 0$. Về tính toàn ánh, $ae + b(1 - e)$ được biến thành $(ae, b(1 - e))$, vì $e(1 - e) = 0$.
3. Trong một miền nguyên, $e(1 - e) = 0$ cho $e = 0$ hoặc $e = 1$. Một tích $R \times S$ của hai vành khác không có phần tử lũy đẳng $(1, 0)$, không bằng $0$ cũng không bằng $1$.
4. $(e + f)^2 = e^2 + 2ef + f^2 = e + f$.
:::

::: solution exr:rcrt-x4-minus-1
1. $x^4 - 1 = (x - 1)(x + 1)(x - i)(x + i)$, bốn nhân tử bậc nhất nguyên tố cùng nhau, nên vành là $\mathbb{C}^4$, với $16$ phần tử lũy đẳng.
2. $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, và $x^2 + 1$ bất khả quy trên $\mathbb{R}$. Ba nhân tử đôi một nguyên tố cùng nhau, nên vành là $\mathbb{R} \times \mathbb{R} \times \mathbb{C}$, với $8$ phần tử lũy đẳng.
3. Trên $\mathbb{F}_5$ các phần tử $1, 2, 3, 4$ là nghiệm, nên $x^4 - 1 = (x - 1)(x - 2)(x - 3)(x - 4)$ và vành là $\mathbb{F}_5^4$, với $16$ phần tử lũy đẳng. Trên $\mathbb{F}_3$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$ với $x^2 + 1$ bất khả quy, nên vành là $\mathbb{F}_3 \times \mathbb{F}_3 \times \mathbb{F}_3[x]/(x^2 + 1)$, một tích các trường có $3$, $3$ và $9$ phần tử, với $8$ phần tử lũy đẳng.
:::

::: solution exr:rcrt-needs-coprime
1. Nếu $r$ được biến thành $(1, 0)$, thì $1 - r \in I$ và $r \in J$, nên $1 = (1 - r) + r \in I + J$. Ngược lại, nếu $I + J = R$ thì ánh xạ là toàn ánh theo @thm:rcrt-crt.
2. Nếu $\gcd(m, n) = 1$ thì đây là @cor:rcrt-f1. Nếu $\gcd(m, n) = d > 1$, thì $\operatorname{lcm}(m, n) = mn/d < mn$ được biến thành $(0, 0)$ nhưng khác $0$ trong $\mathbb{Z}/mn$. Vậy ánh xạ không đơn ánh, và vì hai vế đều có $mn$ phần tử, nó cũng không toàn ánh.
3. Một phần tử có ảnh $(1, 0)$ sẽ là một bội $xg$ của $x$ bằng $1$ modulo $2$. Hệ số tự do của nó là $0$, trong khi một đa thức bằng $1$ modulo $2$ có hệ số tự do lẻ.
:::

::: solution exr:rcrt-sunzi
1. $70 = 2 \cdot 35$ với $2 \cdot 35 \equiv 1 \pmod 3$, $21 = 1 \cdot 21$ với $21 \equiv 1 \pmod 5$, và $15 = 1 \cdot 15$ với $15 \equiv 1 \pmod 7$. Mỗi số bằng $0$ modulo hai môđun còn lại. Modulo $105$: $70^2 = 4900 = 46 \cdot 105 + 70$, $21^2 = 441 = 4 \cdot 105 + 21$ và $15^2 = 225 = 2 \cdot 105 + 15$.
2. $2 \cdot 70 + 3 \cdot 21 + 2 \cdot 15 = 233$, và $233 - 2 \cdot 105 = 23$. Kiểm tra: $23 = 7 \cdot 3 + 2 = 4 \cdot 5 + 3 = 3 \cdot 7 + 2$.
3. $M = 180$. Các số là $45$ cho môđun $4$ (vì $45 \equiv 1 \pmod 4$), $36$ cho $5$ (vì $36 \equiv 1 \pmod 5$) và $100$ cho $9$ (vì $100 \equiv 1 \pmod 9$). Mỗi số bằng $0$ modulo hai môđun còn lại.
:::

::: solution exr:rcrt-qin
1. Một nghiệm thỏa mãn $x \equiv a$ và $x \equiv b$ modulo $\gcd(12, 18) = 6$, nên $a \equiv b \pmod 6$. Ngược lại, cho $a \equiv b \pmod 6$, và cho $x$ là nghiệm của $x \equiv a \pmod 4$, $x \equiv b \pmod 9$, hệ này có nghiệm theo @cor:rcrt-f1. Khi đó $x \equiv b \equiv a \pmod 3$, nên $x \equiv a \pmod{12}$. Và $x \equiv a \equiv b \pmod 2$, nên $x \equiv b \pmod{18}$.
2. Một nghiệm của hệ thứ nhất thỏa mãn $x \equiv a \pmod 4$ và $x \equiv b \pmod 9$, và phần 1 cho chiều ngược lại. Với $a = 5$, $b = 11$: $x \equiv 1 \pmod 4$ và $x \equiv 2 \pmod 9$ cho $x \equiv 29 \pmod{36}$. Kiểm tra: $29 \equiv 5 \pmod{12}$ và $29 \equiv 11 \pmod{18}$.
3. Với mỗi số nguyên tố $p$ chia hết một $m_i$ nào đó, cho $p^e$ là lũy thừa lớn nhất của $p$ chia hết một trong các môđun, và chọn một $i$ với $p^e \mid m_i$. Cho $n_i$ là tích của các lũy thừa nguyên tố được giao cho $i$. Khi đó $n_i \mid m_i$, các $n_i$ đôi một nguyên tố cùng nhau, và tích của chúng là $\operatorname{lcm}(m_1, \dots, m_k)$. Nếu hệ giải được, nó có cùng các nghiệm với $x \equiv a_i \pmod{n_i}$, theo lập luận của phần 1 cho mỗi số nguyên tố.
:::

::: solution exr:rcrt-garner
1. Modulo $m_1$ mọi số hạng trừ $v_1$ đều bằng $0$, nên $v_1 = a_1 \bmod m_1$. Modulo $m_2$ chỉ còn lại $v_1 + v_2 m_1$, nên $v_2 m_1 \equiv a_2 - v_1$, và $v_2 = (a_2 - v_1) c \bmod m_2$.
2. $v_i = (a_i - s_i) c_i \bmod m_i$, trong đó $s_i = v_1 + v_2 m_1 + \dots + v_{i-1} m_1 \cdots m_{i-2}$ và $c_i$ là nghịch đảo của $m_1 \cdots m_{i-1}$ modulo $m_i$. Tính $s_i \bmod m_i$ bằng quy tắc Horner, $s = v_{i-1}$, rồi $s = s \cdot m_{i-2} + v_{i-2}$, và cứ thế, với mỗi bước lấy modulo $m_i$. Mọi số trong đó đều nhỏ hơn $m_i$, hoặc là tích của hai số như vậy. Các hằng số $c_i$ chỉ phụ thuộc vào các môđun và có thể tính một lần.
3. $v_1 = 2$. $v_2 = (3 - 2) \cdot 2 \bmod 5 = 2$, vì $3^{-1} = 2$ modulo $5$, nên $x \equiv 2 + 2 \cdot 3 = 8 \pmod{15}$. $v_3 = (2 - 8) \cdot 1 \bmod 7 = 1$, vì $15 \equiv 1 \pmod 7$. Vậy $x = 8 + 1 \cdot 15 = 23$.
4. Các chữ số tốn khoảng $k^2/2$ phép toán trên các từ đơn. Tổng cuối cùng tốn khoảng $k^2/2$ phép toán trên từ, với các tích của một số dài với một từ đơn. @alg:rcrt-integers cũng cần một bội của $k^2$ phép toán trên từ, nhưng với các phép chia dài $M / m_i$ và các tích dài $u_i M_i$. Vậy các số đếm cùng bậc, và phương pháp Garner có hằng số nhỏ hơn và không cần phép chia dài.
:::

::: solution exr:rcrt-multiply-go
1. Tích nhỏ hơn $10^{2000}$, nên $M$ phải có hơn $2000$ chữ số. $214$ số nguyên tố lớn nhất nhỏ hơn $2^{31}$ có tích $1998$ chữ số, quá nhỏ, còn $215$ số lớn nhất có tích $2007$ chữ số. Vậy cần $215$ số nguyên tố. `Primes(215, 1<<31)` tìm ra chúng.
2. Trong một lần chạy với $50$ cặp ngẫu nhiên, mọi kết quả đều khớp với tích của `math/big`. Phép thử `TestMulModular` của gói làm điều tương tự với $5$ cặp và $220$ số nguyên tố.
3. Với $100$ số nguyên tố, kết quả bằng $ab \bmod M$, điều mà `Mod` của `math/big` xác nhận.
4. Trong một lần chạy trên một máy chủ, `MulModular` mất khoảng $5$ mili giây cho mỗi cặp, còn tích của `math/big` khoảng $5$ micro giây. Phương pháp chậm hơn khoảng $1000$ lần cho một tích. Mỗi bước trong $215$ bước dựng lại làm việc với các số dài khoảng $215$ từ, trong khi `math/big` nhân trực tiếp hai số dài khoảng $52$ từ. Như @sec:rcrt-computing đã nói, phương pháp có lợi khi nhiều công việc được làm trên các số dư trước một lần dựng lại.
:::
