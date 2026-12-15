---
title: "Lời giải"
source: content/S17-functions-and-graphs/09-rational-roots/solutions.md
source_hash: "a47c3a90"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rrt-integer
1. Một nghiệm nguyên là ước của 6, nên nó là một trong các số $\pm 1$, $\pm 2$, $\pm 3$ và $\pm 6$. Các giá trị tại $-1$, 2 và 3 là $-1 - 4 - 1 + 6 = 0$, $8 - 16 + 2 + 6 = 0$ và $27 - 36 + 3 + 6 = 0$. Vậy các nghiệm là $-1$, 2 và 3, và không có nghiệm nào khác, vì bậc là 3. Thật ra $x^3 - 4x^2 + x + 6 = (x + 1)(x - 2)(x - 3)$.
2. Không. Một nghiệm nguyên là ước của hạng tử tự do $-10$, và 4 không phải là ước của $-10$.
3. Một nghiệm nguyên là một trong các số $\pm 1$ và $\pm 3$. Các giá trị là $f(1) = 3$, $f(-1) = 3$, $f(3) = 27$ và $f(-3) = -21$. Không giá trị nào bằng 0.
:::

::: answer chk:rrt-theorem
1. Tử số là ước của 2 và mẫu số là ước của 3, nên các nghiệm khả dĩ là $\pm 1$, $\pm 2$, $\pm\frac{1}{3}$ và $\pm\frac{2}{3}$. Giá trị tại $\frac{1}{3}$ là $\frac{3}{27} - \frac{1}{9} + 2 - 2 = 0$. Nhóm các hạng tử cho $3x^3 - x^2 + 6x - 2 = x^2(3x - 1) + 2(3x - 1) = (3x - 1)\left(x^2 + 2\right)$. Nhân tử $x^2 + 2$ không có nghiệm, nên $\frac{1}{3}$ là nghiệm hữu tỉ duy nhất.
2. Tử số là ước của 10 và mẫu số là ước của 6. Vậy $\frac{5}{3}$ và $\frac{5}{6}$ có thể là nghiệm. Phân số $\frac{2}{5}$ thì không, vì 5 không phải là ước của 6, và $\frac{1}{4}$ cũng không, vì 4 không phải là ước của 6.
3. Đa thức là monic, nên theo @cor:rrt-monic một nghiệm hữu tỉ là $\pm 1$. Nhưng $f(1) = 1 + 3 + 7 - 1 = 10$ và $f(-1) = 1 + 3 - 7 - 1 = -4$.
:::

::: answer chk:rrt-search
1. Các nghiệm khả dĩ là $\pm 1$, $\pm 2$, $\pm\frac{1}{3}$ và $\pm\frac{2}{3}$. Giá trị tại $-1$ là $-3 - 4 + 5 + 2 = 0$. Chia cho $x + 1$ bằng sơ đồ Horner cho $3, -7, 2, 0$, và $3x^2 - 7x + 2 = (3x - 1)(x - 2)$. Vậy $3x^3 - 4x^2 - 5x + 2 = (x + 1)(3x - 1)(x - 2)$, với các nghiệm $-1$, $\frac{1}{3}$ và 2.
2. Không hệ số nào âm, nên theo @prop:rrt-positive (a) không có nghiệm dương.
3. Các nghiệm khả dĩ là $\pm 1$ và $\pm 2$, với các giá trị $f(1) = -1$, $f(-1) = 5$, $f(2) = 2$ và $f(-2) = 2$. Không có nghiệm hữu tỉ, nên theo @prop:rrt-cubic-factor không có tích như vậy.
:::

::: answer chk:rrt-irrational
1. $\sqrt{12}$ là vô tỉ, vì $9 < 12 < 16$. $\sqrt[3]{27} = 3$ là hữu tỉ. $\sqrt[3]{30}$ là vô tỉ, vì $27 < 30 < 64$. $\sqrt[4]{16} = 2$ là hữu tỉ.
2. Từ $x - 1 = \sqrt{3}$ ta được $(x - 1)^2 = 3$, nên $1 + \sqrt{3}$ là một nghiệm của $x^2 - 2x - 2$. Cách thứ nhất: các nghiệm khả dĩ là $\pm 1$ và $\pm 2$, với các giá trị $-3$, 1, $-2$ và 6, nên không có nghiệm hữu tỉ. Cách thứ hai: $\sqrt{3}$ là vô tỉ theo @thm:rrt-roots, và theo @prop:rrt-sum-rational tổng của nó với 1 là vô tỉ.
3. $\sqrt{3} \cdot \sqrt{12} = \sqrt{36} = 6$ là hữu tỉ. Nhưng $\sqrt{3} + \sqrt{12} = \sqrt{3} + 2\sqrt{3} = 3\sqrt{3}$ là vô tỉ theo @prop:rrt-sum-rational.
:::

::: answer chk:rrt-cubics
1. $(t + 1)^3 - 3(t + 1)^2 + 4(t + 1) - 2 = t^3 + t$. Nghiệm thực duy nhất của nó là $t = 0$, vì $t^3 + t = t\left(t^2 + 1\right)$. Vậy $x = 1$ là một nghiệm, và là nghiệm thực duy nhất.
2. $D = 2^2 + (-2)^3 = -4 < 0$, nên định lý không áp dụng được. Các nghiệm khả dĩ là $\pm 1$, $\pm 2$ và $\pm 4$, và $8 - 12 + 4 = 0$, nên 2 là một nghiệm.
3. $\left(1 + \sqrt{2}\right)^3 = 1 + 3\sqrt{2} + 6 + 2\sqrt{2} = 7 + 5\sqrt{2}$, và tương tự $\left(1 - \sqrt{2}\right)^3 = 7 - 5\sqrt{2}$. Ở đây $D = 49 + 1 = 50$ và $\sqrt{50} = 5\sqrt{2}$. Vậy công thức cho $\left(1 + \sqrt{2}\right) + \left(1 - \sqrt{2}\right) = 2$. Thử lại: $8 + 6 - 14 = 0$.
:::

## Bài tập

::: solution exr:rrt-integer-candidates
(a) Các nghiệm khả dĩ là $\pm 1$, $\pm 2$, $\pm 3$ và $\pm 6$. Các giá trị tại 1, 3 và $-2$ là $1 - 2 - 5 + 6 = 0$, $27 - 18 - 15 + 6 = 0$ và $-8 - 8 + 10 + 6 = 0$. Vậy các nghiệm là 1, 3 và $-2$, và đa thức bằng $(x - 1)(x - 3)(x + 2)$.

(b) Các nghiệm khả dĩ là $\pm 1$, $\pm 2$ và $\pm 4$. Các giá trị tại 1, 2 và $-2$ bằng 0. Vậy các nghiệm là 1, 2 và $-2$. Nhóm các hạng tử xác nhận điều này: $x^2(x - 1) - 4(x - 1) = (x - 1)(x - 2)(x + 2)$.
:::

::: solution exr:rrt-list
(a) Các nghiệm khả dĩ là $\pm 1$, $\pm 3$, $\pm\frac{1}{2}$ và $\pm\frac{3}{2}$. Không giá trị nào trong tám giá trị bằng 0. Chẳng hạn, $f(1) = 4$ và $f\left(-\frac{3}{2}\right) = -\frac{9}{4}$. Không có nghiệm hữu tỉ.

(b) Các nghiệm khả dĩ là $\pm 1$, $\pm 2$, $\pm\frac{1}{3}$ và $\pm\frac{2}{3}$. Các nghiệm là $-2$ và $\frac{1}{3}$, và $3x^2 + 5x - 2 = (x + 2)(3x - 1)$.

(c) Các nghiệm khả dĩ là $\pm 1$, $\pm\frac{1}{2}$ và $\pm\frac{1}{4}$. Một nghiệm phải thỏa mãn $x^3 = \frac{1}{4}$. Lập phương của các nghiệm khả dĩ là $\pm 1$, $\pm\frac{1}{8}$ và $\pm\frac{1}{64}$, nên không có nghiệm hữu tỉ.
:::

::: solution exr:rrt-check-root
(a) $3 \cdot \frac{8}{27} - 2 \cdot \frac{4}{9} + 3 \cdot \frac{2}{3} - 2 = \frac{8}{9} - \frac{8}{9} + 2 - 2 = 0$. Nhóm các hạng tử cho $x^2(3x - 2) + (3x - 2) = (3x - 2)\left(x^2 + 1\right)$.

(b) Phân số $\frac{3}{2}$ là tối giản, và mẫu số 2 của nó không phải là ước của hệ số cao nhất 3.
:::

::: solution exr:rrt-factor
Các nghiệm khả dĩ là $\pm 1$, $\pm 2$ và $\pm\frac{1}{2}$. Giá trị tại 2 là $16 - 12 - 6 + 2 = 0$. Chia cho $x - 2$ bằng sơ đồ Horner cho $2, 1, -1, 0$, và $2x^2 + x - 1 = (2x - 1)(x + 1)$. Vậy $2x^3 - 3x^2 - 3x + 2 = (x - 2)(x + 1)(2x - 1)$.
:::

::: solution exr:rrt-no-rational
(a) Đa thức là monic, nên các nghiệm khả dĩ duy nhất là $\pm 1$. Các giá trị là $f(1) = 3$ và $f(-1) = -1$.

(b) $f(-1) = -1 < 0$ và $f(0) = 1 > 0$. Đồ thị không bị đứt quãng, nên nó cắt trục $x$ giữa $-1$ và 0. Theo (a), nghiệm này là vô tỉ.
:::

::: solution exr:rrt-sqrt-irrational
Số $\sqrt{5}$ là một nghiệm của đa thức monic $x^2 - 5$. Theo @cor:rrt-monic, một nghiệm hữu tỉ là một trong các số $\pm 1$ và $\pm 5$. Bình phương của chúng là 1 và 25, không phải 5. Vậy $\sqrt{5}$ là vô tỉ. Tương tự, $\sqrt[3]{3}$ là một nghiệm của $x^3 - 3$, có các nghiệm khả dĩ là $\pm 1$ và $\pm 3$. Lập phương của chúng là $\pm 1$ và $\pm 27$, không phải 3.
:::

::: solution exr:rrt-solve-cubic
Các nghiệm khả dĩ là $\pm 1$, $\pm 3$, $\pm\frac{1}{2}$ và $\pm\frac{3}{2}$. Giá trị tại $-1$ là $-2 - 5 + 4 + 3 = 0$. Chia cho $x + 1$ bằng sơ đồ Horner cho $2, -7, 3, 0$, và $2x^2 - 7x + 3 = (2x - 1)(x - 3)$. Các nghiệm là $-1$, $\frac{1}{2}$ và 3.
:::

::: solution exr:rrt-quartic
Đa thức là monic, nên các nghiệm khả dĩ là các ước của 6. Giá trị tại 1 là $1 + 1 - 7 - 1 + 6 = 0$, và sơ đồ Horner cho thương $g(x) = x^3 + 2x^2 - 5x - 6$. Ở đây $g(1) = -8$, nhưng $g(-1) = -1 + 2 + 5 - 6 = 0$. Chia cho $x + 1$ cho $x^2 + x - 6 = (x + 3)(x - 2)$. Vậy
$$ x^4 + x^3 - 7x^2 - x + 6 = (x - 1)(x + 1)(x - 2)(x + 3), $$
với các nghiệm 1, $-1$, 2 và $-3$.
:::

::: solution exr:rrt-mixed
Các nghiệm khả dĩ là $\pm 1$ và $\pm 3$. Các giá trị tại $\pm 1$ là $1 - 4 + 3 = 0$, và các giá trị tại $\pm 3$ là $81 - 36 + 3 = 48$. Với $y = x^2$, đa thức là $y^2 - 4y + 3 = (y - 1)(y - 3)$. Vậy $x^4 - 4x^2 + 3 = (x - 1)(x + 1)\left(x^2 - 3\right)$. Các nghiệm thực là $\pm 1$, là số hữu tỉ, và $\pm\sqrt{3}$, là số vô tỉ theo @thm:rrt-roots.
:::

::: solution exr:rrt-fractions-coeff
Nhân với 2: đa thức $2x^3 + x^2 - 5x + 2$ có cùng các nghiệm. Các nghiệm khả dĩ của nó là $\pm 1$, $\pm 2$ và $\pm\frac{1}{2}$. Giá trị tại 1 là $2 + 1 - 5 + 2 = 0$. Sơ đồ Horner cho $2, 3, -2, 0$, và $2x^2 + 3x - 2 = (2x - 1)(x + 2)$. Các nghiệm là 1, $\frac{1}{2}$ và $-2$.
:::

::: solution exr:rrt-parameter
Đa thức là monic, nên một nghiệm hữu tỉ là một số nguyên là ước của 2: một trong các số $\pm 1$ và $\pm 2$. Tại 1 giá trị là $3 + k$, tại $-1$ là $1 - k$, tại 2 là $10 + 2k$, và tại $-2$ là $-6 - 2k$. Các giá trị này bằng 0 khi $k = -3$, $k = 1$, $k = -5$ và $k = -3$. Vậy $k \in \{-5, -3, 1\}$, với nghiệm 2 khi $k = -5$, các nghiệm 1 và $-2$ khi $k = -3$, và nghiệm $-1$ khi $k = 1$.
:::

::: solution exr:rrt-depress
(a) $(t - 1)^3 + 3(t - 1)^2 - 2 = \left(t^3 - 3t^2 + 3t - 1\right) + \left(3t^2 - 6t + 3\right) - 2 = t^3 - 3t$.

(b) $t^3 - 3t = t\left(t^2 - 3\right)$ có các nghiệm 0 và $\pm\sqrt{3}$. Với $x = t - 1$, các nghiệm là $-1$ và $-1 \pm \sqrt{3}$.
:::

::: solution exr:rrt-irrational-sum
(a) $\left(1 + \sqrt{2}\right)^2 - 2\left(1 + \sqrt{2}\right) - 1 = 3 + 2\sqrt{2} - 2 - 2\sqrt{2} - 1 = 0$.

(b) Các nghiệm khả dĩ của đa thức monic $x^2 - 2x - 1$ là $\pm 1$, với các giá trị $-2$ và 2. Vậy không có nghiệm hữu tỉ, và $1 + \sqrt{2}$ là vô tỉ. Cách thứ hai: $\sqrt{2}$ là vô tỉ, và theo @prop:rrt-sum-rational tổng của $\sqrt{2}$ và số hữu tỉ 1 là vô tỉ.
:::

::: solution exr:rrt-cardano-clean
Ở đây $\frac{q}{2} = -13$ và $\frac{p}{3} = 3$, nên $D = 169 + 27 = 196$ và $\sqrt{D} = 14$. Công thức cho
$$ t_0 = \sqrt[3]{13 + 14} + \sqrt[3]{13 - 14} = \sqrt[3]{27} + \sqrt[3]{-1} = 3 - 1 = 2. $$
Thử lại: $8 + 18 - 26 = 0$. Vì $D > 0$, theo @prop:rrt-one-root 2 là nghiệm thực duy nhất. Kiểm tra trực tiếp: $t^3 + 9t - 26 = (t - 2)\left(t^2 + 2t + 13\right)$, và đa thức bậc hai có biệt thức $4 - 52 < 0$.
:::

::: solution exr:rrt-parity
(a) Viết $f(x) = \sum a_kx^k$. Khi đó $f(a) - f(b) = \sum a_k\left(a^k - b^k\right)$. Theo gợi ý, mỗi hiệu $a^k - b^k$ bằng $a - b$ nhân với một số nguyên. Vậy $a - b$ là ước của tổng.

(b) Cho $r$ là một số nguyên. Nếu $r$ chẵn, thì $r - 0$ chẵn, và theo (a) nó là ước của $f(r) - f(0)$. Vậy $f(r) - f(0)$ chẵn, và $f(r)$ lẻ giống như $f(0)$. Nếu $r$ lẻ, thì $r - 1$ chẵn, và tương tự $f(r)$ lẻ giống như $f(1)$. Một số lẻ khác 0, nên $r$ không phải là một nghiệm.

(c) $f(0) = 7$ và $f(1) = 11$ đều lẻ. Theo (b) không có nghiệm nguyên.
:::

::: hint exr:rrt-cardano-sum
Đặt $u = \sqrt[3]{2 + \sqrt{5}}$ và $v = \sqrt[3]{2 - \sqrt{5}}$. Khi đó $u^3 + v^3 = 4$ và $uv = \sqrt[3]{4 - 5} = -1$. Với $t = u + v$ ta được $t^3 = u^3 + v^3 + 3uv\,t = 4 - 3t$, nên $t$ là một nghiệm của $t^3 + 3t - 4$. Đa thức này bằng $(t - 1)\left(t^2 + t + 4\right)$, và đa thức bậc hai không có nghiệm thực, vì $1 - 16 < 0$. Vậy $t = 1$.
:::

::: hint exr:rrt-monic-trick
(a) $4f(x) = 8x^3 + 4x^2 + 4x - 4 = (2x)^3 + (2x)^2 + 2(2x) - 4$.

(b) Đa thức theo $y$ là monic, nên một nghiệm hữu tỉ là ước của 4. Giá trị tại $y = 1$ là $1 + 1 + 2 - 4 = 0$, và $y^3 + y^2 + 2y - 4 = (y - 1)\left(y^2 + 2y + 4\right)$, trong đó đa thức bậc hai không có nghiệm thực. Vậy $y = 1$, và $x = \frac{1}{2}$ là nghiệm hữu tỉ duy nhất của $f$. Thật vậy, $f(x) = (2x - 1)\left(x^2 + x + 1\right)$.

(c) Với $f(x) = a_nx^n + \cdots + a_0$, hãy nhân với $a_n^{n-1}$. Hạng tử $a_kx^k$ trở thành $a_ka_n^{n-1-k}\,(a_nx)^k$, và hạng tử cao nhất trở thành $(a_nx)^n$. Vậy với $y = a_nx$ ta được một đa thức monic theo $y$ với hệ số nguyên. Các nghiệm hữu tỉ của nó là số nguyên, và các nghiệm hữu tỉ của $f$ là các số nguyên này chia cho $a_n$.
:::

::: hint exr:rrt-negative-d
(a) Nghiệm 4 và thương $x^2 + 4x + 1$ cho các nghiệm 4 và $-2 \pm \sqrt{3}$, như trong @ex:rrt-negative-d.

(b) $(2 + i)^3 = 8 + 12i + 6i^2 + i^3 = 8 + 12i - 6 - i = 2 + 11i$. Đổi $i$ thành $-i$ cho đẳng thức thứ hai.

(c) Ở đây $-\frac{q}{2} = 2$, nên công thức cho $\sqrt[3]{2 + 11i} + \sqrt[3]{2 - 11i}$. Theo (b) ta có thể lấy $(2 + i) + (2 - i) = 4$, chính là nghiệm hữu tỉ.
:::

::: hint exr:rrt-sum-sqrt
Đặt $\alpha = \sqrt{2} + \sqrt{5}$. Khi đó $\alpha^2 = 7 + 2\sqrt{10}$, nên $\left(\alpha^2 - 7\right)^2 = 40$, và $\alpha$ là một nghiệm của $x^4 - 14x^2 + 9$. Các nghiệm khả dĩ là $\pm 1$, $\pm 3$ và $\pm 9$, với các giá trị $-4$, $-36$ và 5436. Vậy không có nghiệm hữu tỉ, và $\alpha$ là vô tỉ.
:::

::: solution exr:rrt-theodorus
(a) Với mọi $n$ từ 2 đến 17 trừ 4, 9 và 16, tức là với $n = 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17$.

(b) Theo @thm:rrt-roots, $\sqrt{n}$ hoặc là một số nguyên, hoặc là vô tỉ. Nó là một số nguyên khi và chỉ khi $n$ là một số chính phương. Các số chính phương duy nhất từ 2 đến 17 là 4, 9 và 16.

(c) Giả sử $\sqrt{3} = \frac{p}{q}$ với các số tự nhiên $p$ và $q$ nguyên tố cùng nhau. Khi đó $p^2 = 3q^2$, nên số nguyên tố 3 là ước của $p \cdot p$, và theo @prop:prm-euclid nó là ước của $p$. Viết $p = 3k$. Khi đó $9k^2 = 3q^2$, nên $q^2 = 3k^2$, và tương tự 3 là ước của $q$. Vậy 3 là một ước chung của $p$ và $q$, mâu thuẫn.

(d) Từ $p^2 = 4q^2$ ta được $p = 2k$ và rồi $q^2 = k^2$, và không có gì buộc $q$ phải chẵn. Thật vậy, $\sqrt{4} = \frac{2}{1}$.
:::
