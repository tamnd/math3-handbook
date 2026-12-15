---
title: Lời giải
source: content/T1-elementary-number-theory/03-quadratic-residues/solutions.md
source_hash: "5aec61c1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qres-squares
1. Modulo 11: 1, 3, 4, 5, 9. Modulo 19: 1, 4, 5, 6, 7, 9, 11, 16, 17.
2. Các thặng dư là các lũy thừa bậc chẵn của 3, nên 9 và 13 là thặng dư, còn 3 và 10 là phi thặng dư.
3. $10 = 2 \cdot 5$ là tích của một thặng dư và một phi thặng dư, nên nó là phi thặng dư. $25 = 5^2$ là thặng dư.
:::

::: answer chk:qres-euler
1. $2^3 = 8 \equiv 1$, $3^3 = 27 \equiv -1$ và $6^3 = 216 \equiv -1$ modulo 7. Vậy $\left(\frac{6}{7}\right) = -1 = 1 \cdot (-1)$.
2. $\left(\frac{10}{13}\right) = (-1)(-1) = 1$. Thật vậy $6^2 = 36 \equiv 10$.
3. $\left(\frac{50}{13}\right) = \left(\frac{2}{13}\right)\left(\frac{5}{13}\right)^2 = -1$. $\left(\frac{-36}{17}\right) = \left(\frac{-1}{17}\right) = (-1)^8 = 1$.
:::

::: answer chk:qres-minus-one-two
1. $-1$ là số chính phương modulo 37 và 73, các số nguyên tố $\equiv 1 \pmod 4$. 2 là số chính phương modulo 73 và 79, các số nguyên tố $\equiv \pm 1 \pmod 8$.
2. Các giá trị là 3, 6, 9, 1, 4. Hai trong số đó, 6 và 9, vượt quá $11/2$, nên $\mu = 2$ và $\left(\frac{3}{11}\right) = 1$. Thật vậy $5^2 = 25 \equiv 3$.
3. $8! = 40320 \equiv 13 \pmod{17}$, và $13^2 = 169 \equiv -1$.
:::

::: answer chk:qres-roots
1. $23 \equiv 3 \pmod 4$, nên $x = 3^{6} = 729 \equiv 16$. Thật vậy $16^2 = 256 \equiv 3$. Nghiệm còn lại là 7.
2. $16 = 2^4 \cdot 1$, nên $s = 4$ và $q = 1$. Nhiều nhất là $s - 1 = 3$ vòng.
3. Nếu $z$ là thặng dư thì $c = z^q$ có $c^{2^{s-1}} = z^{(p-1)/2} \equiv 1$, nên cấp của $c$ nhỏ hơn $2^s$. Các lũy thừa của nó không thể khử một sai số $t$ có cấp $2^{s-1}$.
:::

::: answer chk:qres-mod-n
1. $D = 9 - 4 = 5 \equiv 4^2$, nên có hai nghiệm: $2x + 3 \equiv \pm 4$ cho $x \equiv 6$ và $x \equiv 2$.
2. 17 và 25, là các số $\equiv 1 \pmod 8$. 21 thì không.
3. $120 = 8 \cdot 3 \cdot 5$, nên có $4 \cdot 2 \cdot 2 = 16$ nghiệm.
:::

::: answer chk:qres-sums
1. Các số hạng với $x = 0, \dots, 6$ là $1, 1, -1, -1, -1, -1, 1$, có tổng $-1$.
2. $11 \equiv 3 \pmod 4$, nên có $11 + 1 = 12$ nghiệm.
3. $n_{23} = 5$, vì 2, 3 và 4 là thặng dư, và $5 < \sqrt{23} + 1 \approx 5.8$. $n_{41} = 3$, thấp hơn nhiều so với $\sqrt{41} + 1 \approx 7.4$.
:::

## Bài tập

::: solution exr:qres-list
Modulo 11: 1, 3, 4, 5, 9. Modulo 19: 1, 4, 5, 6, 7, 9, 11, 16, 17. Modulo 23: 1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18. Các danh sách có 5, 9 và 11 phần tử. $-1$ là $10$, $18$ và $22$, và không số nào trong đó nằm trong danh sách tương ứng, vì cả ba số nguyên tố đều $\equiv 3 \pmod 4$.
:::

::: solution exr:qres-euler-compute
$3^8 \equiv -1 \pmod{17}$, $5^9 \equiv 1 \pmod{19}$, $6^{11} \equiv 1 \pmod{23}$ và $(-2)^6 = 64 \equiv -1 \pmod{13}$. Vậy các ký hiệu là $-1$, $1$, $1$ và $-1$.
:::

::: solution exr:qres-solve-11
$x = 5^3 = 125 \equiv 4$, và $4^2 = 16 \equiv 5$. Các nghiệm là 4 và 7. Vì $7^5 \equiv -1 \pmod{11}$ nên 7 là phi thặng dư.
:::

::: solution exr:qres-gauss-count
Với $a = 3$, các giá trị $3, 6, 9, 12, 2, 5$ có hai giá trị lớn hơn $6.5$, nên $\mu = 2$ và $\left(\frac{3}{13}\right) = 1$. Với $a = 7$, các giá trị $7, 1, 8, 2, 9, 3$ có ba giá trị lớn hơn $6.5$, nên $\mu = 3$ và $\left(\frac{7}{13}\right) = -1$.
:::

::: solution exr:qres-three-table
Các số nguyên tố đó là 11, 13, 23, 37 và 47, đều $\equiv \pm 1 \pmod{12}$. Các số nguyên tố 5, 7, 17, 19, 29, 31, 41 và 43 là $\equiv \pm 5 \pmod{12}$ và cho $-1$.
:::

::: solution exr:qres-8k7
$P = p_1 \cdots p_r$ lẻ, nên $P^2 \equiv 1$ và $N \equiv 7 \pmod 8$. Nếu $q \mid N$ thì $q$ lẻ và $P^2 \equiv 2 \pmod q$, nên $q \equiv \pm 1 \pmod 8$ theo @thm:qres-supplements. Nếu mọi $q \equiv 1 \pmod 8$ thì $N \equiv 1$, vô lý. Một số nguyên tố $q \equiv 7$ chia hết $N$ không phải là một $p_i$, vì khi đó $q \mid 2$. Bắt đầu với $p_1 = 7$ và lặp lại.
:::

::: solution exr:qres-product
Gọi $g$ là một căn nguyên thủy. Các thặng dư là $g^{2j}$ với $0 \leq j < (p - 1)/2$, có tích $g^{m}$, $m = (p - 1)(p - 3)/4$. Vì $g^{(p-1)/2} \equiv -1$ nên tích này là $(-1)^{(p-3)/2} = (-1)^{(p+1)/2}$. Theo định lý Wilson, tích các phi thặng dư là $-1/(-1)^{(p+1)/2} = (-1)^{(p-1)/2}$. Với $p = 7$: $1 \cdot 2 \cdot 4 \equiv 1$ và $3 \cdot 5 \cdot 6 \equiv -1$. Với $p = 13$: $1 \cdot 3 \cdot 4 \cdot 9 \cdot 10 \cdot 12 \equiv -1$ và $2 \cdot 5 \cdot 6 \cdot 7 \cdot 8 \cdot 11 \equiv 1$.
:::

::: solution exr:qres-lift-7
Modulo 7: $x \equiv \pm 3$. Đặt $x = 3 + 7t$: $9 + 42t \equiv 2 \pmod{49}$ cho $1 + 6t \equiv 0 \pmod 7$, nên $t = 1$ và $x = 10$. Đặt $x = 10 + 49u$: $100 + 980u \equiv 2 \pmod{343}$ cho $2 + 20u \equiv 0 \pmod 7$, nên $u = 2$ và $x = 108$. Các nghiệm là $\pm 10$ modulo 49 và $108$, $235$ modulo 343.
:::

::: solution exr:qres-quadratic-congruence
$D = 9 - 32 = -23 \equiv 3 \equiv 4^2 \pmod{13}$. Khi đó $4x + 3 \equiv \pm 4$, nên $x \equiv 1/4 \equiv 10$ hoặc $x \equiv -7/4 \equiv 8$. Với $x^2 \equiv 49 \pmod{120}$: $49 \equiv 1 \pmod 8$ cho 4 nghiệm, và 49 là thặng dư modulo 3 và 5, nên có $4 \cdot 2 \cdot 2 = 16$ nghiệm.
:::

::: solution exr:qres-three-by-gauss
Với $1 \leq k \leq (p - 1)/2$ ta có $3k < 3p/2$. Nếu $3k > p$ thì số dư $3k - p$ nhỏ hơn $p/2$. Vậy $\mu$ đếm các $k$ với $p/2 < 3k < p$, tức là $p/6 < k < p/3$, và có $\lfloor p/3 \rfloor - \lfloor p/6 \rfloor$ số như vậy. Với $p = 12m + r$, $\mu \equiv \lfloor r/3 \rfloor - \lfloor r/6 \rfloor \pmod 2$. Giá trị này là 0, 1, 1, 2 với $r = 1, 5, 7, 11$.
:::

::: solution exr:qres-minus-three
1. Nếu $x$ có cấp 3 thì $x^3 - 1 = (x - 1)(x^2 + x + 1) \equiv 0$ và $x \not\equiv 1$, nên $(2x + 1)^2 \equiv -3$. Nếu $y^2 \equiv -3$, đặt $x = (y - 1)/2$; khi đó $x^2 + x + 1 \equiv 0$, và $x \not\equiv 1$ vì $p \neq 3$.
2. Một phần tử khả nghịch cấp 3 tồn tại khi và chỉ khi $3 \mid p - 1$ (@prop:ord-count-of-order-d), tức là khi $p \equiv 1 \pmod 6$.
3. Cho $p_i \equiv 1 \pmod 6$. $N$ lẻ và không chia hết cho 3, và mỗi số nguyên tố $q \mid N$ có $\left(\frac{-3}{q}\right) = 1$, nên $q \equiv 1 \pmod 6$. Không $p_i$ nào chia hết $N$.
:::

::: solution exr:qres-consecutive
Với $1 \leq a \leq p - 2$, tích $\frac14\bigl(1 + \left(\frac{a}{p}\right)\bigr)\bigl(1 + \left(\frac{a+1}{p}\right)\bigr)$ bằng 1 khi cả hai đều là thặng dư và bằng 0 trong các trường hợp còn lại. Khai triển rồi lấy tổng. $\sum_{a=1}^{p-2} \left(\frac{a}{p}\right) = -\left(\frac{-1}{p}\right)$ và $\sum_{a=1}^{p-2} \left(\frac{a+1}{p}\right) = -1$. Vì $4a(a + 1) = (2a + 1)^2 - 1$ nên @prop:qres-quadratic-sum cho $\sum_{a=0}^{p-1} \left(\frac{a(a+1)}{p}\right) = -1$, và các số hạng $a = 0$ và $a = p - 1$ bằng 0. Số cần đếm là $\bigl(p - 2 - \left(\frac{-1}{p}\right) - 1 - 1\bigr)/4$.
:::

::: solution exr:qres-five-mod-eight
$\bigl(a^{(p-1)/4}\bigr)^2 = a^{(p-1)/2} \equiv 1$, nên $a^{(p-1)/4} \equiv \pm 1$. Nếu bằng $+1$: $x^2 = a^{(p+3)/4} = a \cdot a^{(p-1)/4} \equiv a$. Nếu bằng $-1$: $x^2 = 4a^2 (4a)^{(p-5)/4} = a (4a)^{(p-1)/4} = a \cdot 2^{(p-1)/2} a^{(p-1)/4} \equiv a (-1)(-1)$. Với $a = 10$, $p = 13$: $10^3 \equiv -1$, nên $x = 20 \cdot 40 \equiv 7$, và $7^2 = 49 \equiv 10$.
:::

::: solution exr:qres-mod-n-count
Theo @prop:qres-mod-n-count với $d = 1$, số nghiệm là $N_2 \cdot 2^r$, trong đó $r$ là số ước nguyên tố lẻ của $n$. Số này bằng 2 khi và chỉ khi $N_2 = 1$ và $r = 1$ ($n = p^k$ hoặc $2p^k$), hoặc $N_2 = 2$ và $r = 0$ ($n = 4$). Đây chính là các môđun lớn hơn 2 có căn nguyên thủy: một nhóm cyclic cấp chẵn có đúng hai phần tử thỏa $x^2 = 1$.
:::

::: solution exr:qres-gauss-two
1. Nếu $x^2 \equiv 2$ thì $(p - x)^2$ cũng vậy, và một trong hai số $x$, $p - x$ là lẻ. Khi đó $x \geq 3$, và $0 < x^2 - 2 < p^2$.
2. $x$ lẻ, nên $pm = x^2 - 2 \equiv 7 \pmod 8$. Với $p \equiv 3$ điều này cho $m \equiv 5$, và với $p \equiv 5$ nó cho $m \equiv 3$. Một tích các số nguyên tố $\equiv \pm 1 \pmod 8$ là $\equiv \pm 1$, nên $m$ có một ước nguyên tố $q \equiv \pm 3$, và $q \leq m < p$.
3. $q \mid x^2 - 2$, nên 2 là thặng dư modulo $q$, và $q$ là một số nguyên tố nhỏ hơn thuộc loại bị loại trừ.
:::

::: solution exr:qres-burgess
1. Một số như vậy là tích của các số nguyên tố nhỏ hơn $n_p$, vốn là thặng dư, nên nó là thặng dư theo @prop:qres-multiplicative.
2. Có 15343 số như vậy, tính cả 1. Con số này xấp xỉ 8.4% của 183395 thặng dư, nên phần lớn các thặng dư có một ước nguyên tố lớn hơn 41.
3. Mọi $n \leq x < p$ không có ước nguyên tố trong $(x^{1/u}, x]$ đều là thặng dư, nên số phi thặng dư không vượt quá $x$ nhiều nhất là xấp xỉ $x \ln u$. Tổng ít nhất là $x - 2x \ln u$. Lấy $x = p^{1/2} (\ln p)^2$: khi đó $(1 - 2\ln u) x > \sqrt p \ln p$ với $p$ đủ lớn, mâu thuẫn với bất đẳng thức. Vậy $n_p \leq x^{1/u}$, và chọn $u$ gần $\sqrt e$ cho mọi số mũ lớn hơn $1/(2\sqrt e)$.
:::

::: solution exr:qres-least-nonresidue-compute
Giá trị lớn nhất là $n_p = 43$ tại $p = 366791$. Các kỷ lục, viết dưới dạng $n_p$ tại $p$, là 2 tại 3, 3 tại 7, 5 tại 23, 7 tại 71, 11 tại 311 và 13 tại 479. Tiếp theo là 17 tại 1559, 19 tại 5711, 23 tại 10559, 29 tại 18191, 31 tại 31391 và 43 tại 366791. Trong 78497 số nguyên tố lẻ, có 39276 số có $n_p = 2$, chiếm tỉ lệ xấp xỉ 0.5003. Giá trị trung bình của $n_p$ xấp xỉ 3.65. Với $p = 366791$, $\sqrt p + 1 \approx 606.6$ và $2 (\ln p)^2 \approx 328$, cả hai đều lớn hơn 43 rất nhiều.
:::
