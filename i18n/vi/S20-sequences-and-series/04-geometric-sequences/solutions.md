---
title: Lời giải
source: content/S20-sequences-and-series/04-geometric-sequences/solutions.md
source_hash: "86d184a3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gsq-same-factor
1. (a) Là cấp số nhân, $r = 5$. (b) Không phải cấp số nhân: các tỉ số $4$ và $\frac94$ khác nhau. (c) Là cấp số nhân: $\frac{a_{n+1}}{a_n} = \frac{1}{-4}$, nên $r = -\frac14$.
2. $48, -24, 12, -6, 3$.
3. Không. Quy tắc $a_n = n^2 - n + 2$ cũng bắt đầu bằng $2, 4, 8$, và số hạng tiếp theo của nó là 14.
4. $a_n^2 = a_n \cdot a_n$ có công bội $3 \cdot 3 = 9$. Thương của dãy hằng 1 (công bội 1) cho $a_n$ có công bội $\frac13$.
:::

::: answer chk:gsq-nth-term
1. $r = 2$, nên $a_6 = \frac14 \cdot 2^5 = 8$.
2. $r^2 = \frac{10}{40} = \frac14$, nên $r = \frac12$ hoặc $r = -\frac12$. Khi đó $a_1 = \frac{40}{r^3}$ bằng $320$ hoặc $-320$.
3. Khi đó cần có $r^2 = \frac{-20}{5} = -4$, nhưng không có số thực nào có bình phương âm.
4. $a_n = 1.1^{n-1} > 100$ khi $n - 1 > \frac{2}{\log 1.1} \approx 48.3$, nên số hạng đầu tiên như vậy là $a_{50} \approx 106.7$.
:::

::: answer chk:gsq-ratio-sign
1. $a_1 = -6 < 0$ và $r = 2 > 1$, nên dãy số giảm: $-6, -12, -24, \dots$.
2. Các số hạng của $a_n$ đổi dấu sau mỗi bước và độ lớn của chúng vượt qua mọi mức. Các số hạng của $b_n$ đổi dấu sau mỗi bước và độ lớn của chúng gần 0 bao nhiêu tùy ý.
3. $n > \frac{\log 0.01}{\log 0.95} \approx 89.8$, nên từ $n = 90$ trở đi.
4. $r = \frac34$ và $a_{100} = 4 \cdot 0.75^{99} \approx 1.7 \cdot 10^{-12}$, nhỏ hơn 0,0001 rất nhiều.
:::

::: answer chk:gsq-middle
1. $x = \sqrt{3 \cdot 27} = 9$.
2. Không: $x^2 = -100$ vô nghiệm. Có: $x^2 = 100$ cho $-5, 10, -20$ với $r = -2$ và $-5, -10, -20$ với $r = 2$.
3. $2 + 9 = 4 + 7 = 1 + 10$, nên cả hai tích đều bằng 50, theo @prop:gsq-pairs.
4. $r^3 = \frac{40}{5} = 8$, nên $r = 2$, và hai số đó là 10 và 20.
:::

::: answer chk:gsq-uses
1. A3 cách A0 ba lần chia đôi, nên diện tích của nó là $\frac18 \text{ m}^2$. Các cạnh của nó là $2^{-7/4} \approx 0.297$ m và $2^{-5/4} \approx 0.420$ m, tức là 297 nhân 420 mm.
2. $2^{k/12} = 2^{1/3}$ cho $k = 4$ nửa cung.
3. $50\,000 \cdot 1.02^n$. Đó là một cấp số nhân với công bội 1,02.
4. Lan có $1000 + 50 \cdot 40 = 3000$, và Minh có $1000 \cdot 1.05^{40} \approx 7039.99$.
:::

## Bài tập

::: solution exr:gsq-which
(a) Là cấp số nhân, $r = 3$. (b) Không phải cấp số nhân: các tỉ số $\frac12$ và $\frac23$ khác nhau. (c) Là cấp số nhân, $r = -\frac12$. (d) Không phải cấp số nhân: các tỉ số $8$ và $\frac{27}{8}$ khác nhau. (e) $3^{2n} = 9^n$, là cấp số nhân với $r = 9$.
:::

::: solution exr:gsq-terms
(a) $3, 6, 12, 24, 48$ và $a_{10} = 3 \cdot 2^9 = 1536$. (b) $1000, -100, 10, -1, 0.1$ và $a_{10} = 1000 \cdot (-0.1)^9 = -0.000001$.
:::

::: solution exr:gsq-from-two
$r^3 = \frac{162}{6} = 27$, nên $r = 3$, $a_1 = \frac63 = 2$ và $a_7 = 2 \cdot 3^6 = 1458$.
:::

::: solution exr:gsq-is-term
$a_n = 8 \cdot \left(\frac12\right)^{n-1} = 2^{4-n}$. Vì $\frac{1}{1024} = 2^{-10}$, ta được $4 - n = -10$, nên đó là số hạng thứ 14. Số $\frac34$ không phải là một lũy thừa của 2, nên nó không phải là một số hạng.
:::

::: solution exr:gsq-mean
(a) $\sqrt{2 \cdot 50} = 10$, và $2, 10, 50$ có tỉ số 5 ở cả hai bước. (b) $r^3 = \frac{192}{3} = 64$, nên $r = 4$, và hai số đó là 12 và 48.
:::

::: solution exr:gsq-paper
Từ A1 đến A5 có 4 lần chia đôi, nên một tờ A1 cho $2^4 = 16$ tờ A5. Mỗi bước chia cạnh dài cho $\sqrt2$, nên tỉ số là $\left(\sqrt2\right)^4 = 4$.
:::

::: solution exr:gsq-even-gap
$r^4 = \frac{80}{5} = 16$, nên $r = 2$ hoặc $r = -2$, và $a_1 = \frac{5}{r}$. Các dãy số là $2.5, 5, 10, 20, 40, \dots$ và $-2.5, 5, -10, 20, -40, \dots$.
:::

::: solution exr:gsq-medicine
Lượng thuốc là $400 \cdot 0.85^n$ mg. Ta cần $0.85^n < 0.125$. Lôgarit của 0,85 là số âm, nên $n > \frac{\log 0.125}{\log 0.85} \approx 12.8$. Sau 13 giờ, còn lại khoảng 48,4 mg. Sau 12 giờ, còn lại khoảng 56,9 mg.
:::

::: solution exr:gsq-ball
Sau lần nảy thứ 5, nó lên cao $3 \cdot 0.6^5 \approx 0.233$ m. Ta cần $3 \cdot 0.6^k < 0.05$, nên $k > \frac{\log(1/60)}{\log 0.6} \approx 8.02$. Sau lần nảy thứ 8, nó vẫn lên cao khoảng 5,04 cm, và sau lần nảy thứ 9 thì khoảng 3,02 cm. Vậy đáp số là lần nảy thứ 9.
:::

::: solution exr:gsq-three-terms
Theo @prop:gsq-middle, $(x + 6)^2 = x(x + 18)$, nên $x^2 + 12x + 36 = x^2 + 18x$ và $x = 6$. Dãy số là $6, 12, 24$ với $r = 2$.
:::

::: solution exr:gsq-arith-geo
Ba số là $4 - d$, 4, $4 + d$. Khi đó $5 - d$, 6, $10 + d$ là cấp số nhân, nên $36 = (5 - d)(10 + d)$, tức là $d^2 + 5d - 14 = 0$, với $d = 2$ hoặc $d = -7$. Các bộ ba là $2, 4, 6$ (cho $3, 6, 12$) và $11, 4, -3$ (cho $12, 6, 3$).
:::

::: solution exr:gsq-product
Gọi $P$ là tích. Viết tích theo thứ tự xuôi và ngược rồi nhân lại: $P^2 = (a_1 a_n)(a_2 a_{n-1}) \cdots (a_n a_1)$. Theo @prop:gsq-pairs, mỗi ngoặc bằng $a_1 a_n$, nên $P^2 = (a_1 a_n)^n$. Các số hạng đều dương, nên $P = (a_1 a_n)^{n/2}$. Kiểm tra: $(2 \cdot 162)^{5/2} = 18^5 = 1\,889\,568 = 2 \cdot 6 \cdot 18 \cdot 54 \cdot 162$.
:::

::: solution exr:gsq-right-triangle
Cạnh dài nhất $ar^2$ là cạnh huyền, nên $a^2 + a^2 r^2 = a^2 r^4$, và $r^4 - r^2 - 1 = 0$. Đây là một phương trình bậc hai đối với $r^2$, có nghiệm dương $r^2 = \frac{1 + \sqrt5}{2}$. Vậy $r = \sqrt{\frac{1 + \sqrt5}{2}} \approx 1.272$. Số $\frac{1 + \sqrt5}{2}$ sẽ xuất hiện lại ở Chương 7.
:::

::: hint exr:gsq-whole-ratio
Gợi ý. (a) Bắt đầu với $2^4 = 16$. (b) Viết $r = \frac{p}{q}$ ở dạng tối giản với $q \ge 2$. Khi đó $a_n = \frac{a_1 p^{n-1}}{q^{n-1}}$, nên $q^{n-1}$ là ước của $a_1$ với mọi $n$.
:::

::: hint exr:gsq-primes
Gợi ý. Nếu $p, q, s$ là các số nguyên tố liên tiếp như vậy thì $q^2 = ps$. Số nguyên tố $q$ là ước của $ps$, nên nó là ước của $p$ hoặc của $s$.
:::

::: hint exr:gsq-two-three-five
Gợi ý. Nếu $2 = a_k$, $3 = a_l$ và $5 = a_m$ thì $\frac32 = r^{l-k}$ và $\frac52 = r^{m-k}$. Nâng chúng lên các lũy thừa thích hợp để được một phương trình $\left(\frac32\right)^{u} = \left(\frac52\right)^{v}$ với các số nguyên $u, v \ne 0$, rồi so sánh các thừa số 3 và 5.
:::
