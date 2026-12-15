---
title: Lời giải
source: content/T1-elementary-number-theory/08-pell/solutions.md
source_hash: "63b95dad"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pell-history
1. $y = 1$ cho $7$ và $y = 2$ cho $25 = 5^2$, nên $(5, 2)$ là nghiệm dương nhỏ nhất.
2. $x^2 - 4y^2 = (x - 2y)(x + 2y) = 1$ buộc $x - 2y = x + 2y = \pm 1$, nên $y = 0$.
3. $|17/12 - \sqrt 2| = 1/(12(17 + 12\sqrt 2)) < 1/(12 \cdot 33) = 1/396$. Giá trị thực vào khoảng $0.00245$.
:::

::: answer chk:pell-composition
1. $(2 \cdot 2 + 3 \cdot 1 \cdot 1, 2 \cdot 1 + 1 \cdot 2) = (7, 4)$, và $49 - 3 \cdot 16 = 1$.
2. $(3 + 2\sqrt 2)^{-1} = 3 - 2\sqrt 2$, và $(3 + 2\sqrt 2)^3 = (17 + 12\sqrt 2)(3 + 2\sqrt 2) = 99 + 70\sqrt 2$.
3. $(1 + 2, 1 + 1) = (3, 2)$. Chuẩn bằng $(-1)(-1) = 1$, nên nó là một nghiệm của $x^2 - 2y^2 = 1$.
:::

::: answer chk:pell-from-cf
1. Chu kỳ có độ dài 4, và các phân số hội tụ là $2/1$, $3/1$, $5/2$, $8/3$. Vậy $(x_1, y_1) = (p_3, q_3) = (8, 3)$.
2. Các phân số hội tụ $p_n/q_n$ với $n + 1$ là bội của 5 cho nghiệm ứng với $\pm 1$: $n = 4, 14, 24, \dots$ cho $-1$ và $n = 9, 19, \dots$ cho $+1$. Các phân số đầu tiên là $18/5$ và $649/180$.
3. Với $x^2 - d y^2 = 2$ sai số bằng $2/(y(x + y\sqrt d))$, và tiêu chuẩn Legendre cần $x + y\sqrt d > 4y$. Vì $x > y\sqrt d$, điều này đúng với $d \geq 5$ nhưng có thể sai với $d = 2$ (với $d = 3$ phương trình hoàn toàn không có nghiệm): nghiệm $(2, 1)$ của $x^2 - 2y^2 = 2$ không phải là một phân số hội tụ của $\sqrt 2$.
:::

::: answer chk:pell-all
1. Với $u_{n+1} = 4u_n - u_{n-1}$: $(2, 1)$, $(7, 4)$, $(26, 15)$, $(97, 56)$.
2. Có, $9 - 8 = 1$, và $-3 + 2\sqrt 2 = -(3 - 2\sqrt 2) = -\varepsilon^{-1}$.
3. $y_0 = 0$ và $y_{n+1} = 2x_n + 3y_n$, nên bằng quy nạp mỗi $y_n$ đều chẵn.
:::

::: answer chk:pell-chakravala
1. Các bộ ba là $(4, 1, 3)$, $(7, 2, -3)$, $(18, 5, -1)$, $(137, 38, -3)$, $(256, 71, 3)$, $(649, 180, 1)$, với $m = 2, 4, 4, 2, 4$. Tức là 5 bước.
2. Từ $(41, 5, 6)$ ta cần $6 \mid 41 + 5m$, nên $5m \equiv 1$ và $m \equiv 5 \pmod 6$. Các ứng viên $5$ và $11$ cho $|m^2 - 67| = 42$ và $54$, nên $m = 5$, và $k' = -42/6 = -7$.
3. Lớp của $m$ là $-a b^{-1}$ modulo $|k|$, điều này đòi hỏi $b$ khả nghịch modulo $k$. Chứng minh rằng $k \mid m^2 - d$ cũng giản ước $b^2$.
:::

::: answer chk:pell-general
1. Modulo 7 phương trình trở thành $x^2 \equiv -1$, điều này không thể xảy ra vì $7 \equiv 3 \pmod 4$. Ngoài ra $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$ có chu kỳ chẵn.
2. $\sqrt{17} = [4; \overline{8}]$ có chu kỳ độ dài 1, và $(4, 1)$ cho $16 - 17 = -1$.
3. $\varepsilon = 2 + \sqrt 3$ và $|N| = 2$ cho $|v| \leq (3 + \sqrt 3)\sqrt 2/(2\sqrt 3) \approx 1.93$, nên $|v| \leq 1$.
:::

::: answer chk:pell-cattle
1. $\frac56 \cdot 1602 + 891 = 1335 + 891 = 2226$, $\frac{9}{20} \cdot 1580 + 891 = 711 + 891 = 1602$, và $\frac{13}{42} \cdot 2226 + 891 = 689 + 891 = 1580$.
2. $T = n(n+1)/2$ cho $8T + 1 = (2n + 1)^2$. Ngược lại, nếu $8T + 1 = h^2$, thì $h$ lẻ, $h = 2n + 1$, và $T = n(n+1)/2$.
3. $600 \cdot 7766 + 9 \cdot 7766 = 4659600 + 69894 = 4729494$.
:::

## Bài tập

::: solution exr:pell-small
$(3, 2)$, $(2, 1)$, $(9, 4)$, $(5, 2)$, $(8, 3)$. Các chu kỳ là $\sqrt 2 = [1; \overline 2]$, $\sqrt 3 = [1; \overline{1, 2}]$, $\sqrt 5 = [2; \overline 4]$, $\sqrt 6 = [2; \overline{2, 4}]$ và $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$. Với $k = 1$ lẻ, đáp án là $p_1/q_1$, tức là $3/2$ và $9/4$; với $k = 2$ đáp án là $p_1/q_1$, tức là $2/1$ và $5/2$; với $k = 4$ đáp án là $p_3/q_3 = 8/3$.
:::

::: solution exr:pell-next
Với $d = 2$, nhân với $3 + 2\sqrt 2$: $(17, 12)$, $(99, 70)$, $(577, 408)$. Với $d = 5$, nhân với $9 + 4\sqrt 5$, tức là $(x, y) \mapsto (9x + 20y, 4x + 9y)$: $(161, 72)$, $(2889, 1292)$, $(51841, 23184)$.
:::

::: solution exr:pell-identity
Cả hai vế đều khai triển thành $x^2u^2 + d^2y^2v^2 - d x^2 v^2 - d y^2 u^2$, vì các số hạng chéo $2dxyuv$ triệt tiêu nhau ở vế phải. Hợp thành $(9, 4)$ với chính nó cho $(81 + 80, 72) = (161, 72)$. Hợp thành $(2, 1)$ với chính nó cho $(4 + 5, 4) = (9, 4)$, có chuẩn $(-1)^2 = 1$: đó là nghiệm cơ bản.
:::

::: solution exr:pell-13-29
Với $d = 13$ các phân số hội tụ là $3/1, 4/1, 7/2, 11/3, 18/5$, và $18^2 - 13 \cdot 5^2 = -1$. Bình phương lên, $(18 + 5\sqrt{13})^2 = 649 + 180\sqrt{13}$. Với $d = 29$ các phân số hội tụ là $5/1, 11/2, 16/3, 27/5, 70/13$, và $70^2 - 29 \cdot 13^2 = -1$. Bình phương lên, $(70 + 13\sqrt{29})^2 = 9801 + 1820\sqrt{29}$. Trong cả hai trường hợp $k = 5$ lẻ, nên @thm:pell-negative áp dụng được.
:::

::: solution exr:pell-near-isosceles
$a^2 + (a + 1)^2 = c^2$ tức là $2a^2 + 2a + 1 = c^2$. Nhân với 2: $(2a + 1)^2 + 1 = 2c^2$. Ngược lại, mỗi nghiệm dương $(X, c)$ của $X^2 - 2c^2 = -1$ có $X$ lẻ, nên $a = (X - 1)/2$. Theo @exr:pell-group các nghiệm này là các lũy thừa lẻ của $1 + \sqrt 2$: $(1, 1)$, $(7, 5)$, $(41, 29)$, $(239, 169)$, $(1393, 985)$. Bỏ qua $a = 0$, các tam giác là $(3, 4, 5)$, $(20, 21, 29)$, $(119, 120, 169)$, $(696, 697, 985)$.
:::

::: solution exr:pell-recurrence-3
Nghiệm cơ bản là $(2, 1)$, nên $2x_1 = 4$ trong @prop:pell-recurrence. Vì $y_{n+1} = 4y_n - y_{n-1} \equiv y_{n-1} \pmod 2$ và $y_0 = 0$, $y_1 = 1$, ta được $y_n \equiv n \pmod 2$.
:::

::: solution exr:pell-no-negative
Mỗi ước nguyên tố $p \equiv 3 \pmod 4$ của $d$ loại trừ $x^2 \equiv -1 \pmod p$, theo @thm:qres-supplements. Điều này giải quyết $3$, $6 = 2 \cdot 3$, $7$, $11$, $12$ và $21 = 3 \cdot 7$. Với $34 = 2 \cdot 17$, không đồng dư thức nào modulo một ước nguyên tố giúp được, vì $x^2 \equiv -1$ giải được modulo 2 và 17. Chu kỳ $\sqrt{34} = [5; \overline{1, 4, 1, 10}]$ có độ dài chẵn 4, nên theo @thm:pell-negative phương trình không có nghiệm.
:::

::: solution exr:pell-brahmagupta-two
Hợp thành $(a, b)$ với chính nó: $(a^2 + d b^2)^2 - d(2ab)^2 = (-2)^2 = 4$. Ở đây $d b^2 = a^2 + 2$, nên $a^2 + d b^2 = 2(a^2 + 1)$. Chia cho $2^2$ ta được $(a^2 + 1)^2 - d(ab)^2 = 1$. Với $a^2 - d b^2 = 2$ các bước tương tự cho $(a^2 - 1)^2 - d(ab)^2 = 1$. Với $d = 83$: $(82, 9)$, và $6724 - 83 \cdot 81 = 1$. Với $d = 67$: $(221^2 + 1, 221 \cdot 27) = (48842, 5967)$, chính là nghiệm cơ bản.
:::

::: solution exr:pell-classes-3
Ở đây $\varepsilon = 2 + \sqrt 3$ và $|v| \leq 1$ theo @chk:pell-general. Với $v = \pm 1$ ta cần $x^2 = 1$, còn $v = 0$ không cho nghiệm nào. Trong các số $\pm 1 \pm \sqrt 3$, chỉ có $1 + \sqrt 3 \approx 2.73$ nằm trong cửa sổ $[\sqrt 2, \varepsilon\sqrt 2) \approx [1.41, 5.28)$. Vậy có một lớp, và các nghiệm là $\pm(1 + \sqrt 3)\varepsilon^n$. Với $N = 6$ cận là $|v| \leq 3$; chỉ $v = \pm 1$ cho một số chính phương $x^2 = 9$, và chỉ $3 + \sqrt 3$ nằm trong cửa sổ. Vậy lại có một lớp, đó là lớp của $3 + \sqrt 3$.
:::

::: solution exr:pell-prime-negative
Nếu $x_1$ chẵn, thì $y_1$ lẻ và $x_1^2 - p y_1^2 \equiv -1 \pmod 4$; nếu cả hai đều lẻ, biểu thức này sẽ $\equiv 0$. Vậy $x_1$ lẻ và $y_1 = 2y$ chẵn. Các thừa số $(x_1 - 1)/2$ và $(x_1 + 1)/2$ nguyên tố cùng nhau và có tích bằng $p y^2$. Vậy một trong hai số là $s^2$ và số kia là $p t^2$, với $st = y$. Nếu $x_1 + 1 = 2s^2$ và $x_1 - 1 = 2pt^2$, thì $s^2 - pt^2 = 1$ với $0 < t < y_1$, trái với tính nhỏ nhất. Vậy $x_1 - 1 = 2s^2$ và $x_1 + 1 = 2pt^2$, và trừ hai đẳng thức ta được $s^2 - pt^2 = -1$.
:::

::: solution exr:pell-chakravala-start
Đặt $r = \lfloor \sqrt d \rfloor$. Nếu $a = r$, thì $d - r^2 \leq (r + 1)^2 - d$ cho $2(d - r^2) \leq 2r + 1$, nên $|k| = d - r^2 \leq r < \sqrt d$. Nếu $a = r + 1$, thì $2((r + 1)^2 - d) < 2r + 1$ cho $|k| \leq r < \sqrt d$. Với khẳng định thứ hai, một số nguyên tố chia hết $b'$ và $k' = a'^2 - d b'^2$ thì chia hết $a'$, trái với $\gcd(a', b') = 1$.
:::

::: solution exr:pell-square-triangular
Theo @ex:pell-triangular, $u_n = m_n^2$ trong đó $X_n + m_n\sqrt 8 = \varepsilon^n$ với $\varepsilon = 3 + \sqrt 8$. Vậy $m_n = (\varepsilon^n - \varepsilon^{-n})/(2\sqrt 8)$ và $u_n = (s_n - 2)/32$ với $s_n = \varepsilon^{2n} + \varepsilon^{-2n}$. Vì $\varepsilon^2 + \varepsilon^{-2} = 34$, cùng lập luận như trong @prop:pell-recurrence cho $s_{n+1} = 34 s_n - s_{n-1}$. Khi đó
$$
u_{n+1} = \frac{34 s_n - s_{n-1} - 2}{32} = 34 u_n - u_{n-1} + \frac{68 - 2 - 2}{32} = 34 u_n - u_{n-1} + 2 .
$$
Kiểm tra: $34 \cdot 36 - 1 + 2 = 1225$ và $34 \cdot 1225 - 36 + 2 = 41616$.
:::

::: solution exr:pell-group
Với $N(\alpha) = -1$ ta có $\alpha' = -1/\alpha$, và như trong @lem:pell-sizes, $\alpha > 1$ khi và chỉ khi $x, y > 0$. Theo @thm:pell-from-cf chu kỳ $k$ lẻ, và nghiệm dương nhỏ nhất ứng với $\pm 1$ là $(p_{k-1}, q_{k-1})$, có chuẩn $-1$; vậy nó là $\eta$. Cho $\alpha > 0$ có chuẩn $\pm 1$, và chọn $n$ với $\eta^n \leq \alpha < \eta^{n+1}$. Khi đó $\beta = \alpha\eta^{-n}$ có chuẩn $\pm 1$ và $1 \leq \beta < \eta$, nên $\beta = 1$. Chuẩn của $\pm\eta^n$ là $(-1)^n$.
:::

::: solution exr:pell-cattle
Ba phương trình cho bò đực có không gian nghiệm hữu tỉ một chiều, sinh bởi $(2226, 1602, 1580, 891)$, và các thành phần của vectơ này không có ước chung. Khi đó bốn phương trình cho bò cái cho $(w, x, y, z) = (m/4657)(7206360, 4893246, 3515820, 5439213)$. Vì 4657 là số nguyên tố và không chia hết số nào trong bốn số đó, $4657 \mid m$. Cách suy ra $h^2 - D t^2 = 1$ có trong @sec:pell-cattle. Số gia súc tăng theo $t$, nên nghiệm nhỏ nhất có $t$ dương nhỏ nhất, tức là nghiệm cơ bản. Các nghiệm $u^n = X_n + Y_n \sqrt{D_0}$ với $9314 \mid Y_n$ lập thành một nhóm con của nhóm $\{u^n\}$, và chúng chính là các nghiệm của phương trình ứng với $D$. Vậy chúng là các lũy thừa của $u^{n_0}$ với $n_0$ nhỏ nhất như vậy, và nghiệm cơ bản ứng với $D$ là $u^{n_0}$. Lenstra giải thích rằng $n_0$ chia hết $(4657 + 1)/2 = 2329 = 17 \cdot 137$, và thử các ước cho thấy $n_0 = 2329$.
:::

::: solution exr:pell-williams
Cách của Amthor làm việc với số nhỏ hơn nhiều là $D_0$: một chu kỳ gồm 92 số hạng cho $u$, và $u^{2329}$ cần 11 phép bình phương và 4 phép nhân. Trọn chu kỳ của $\sqrt D$ có 203254 số hạng, và mỗi phân số hội tụ gần cuối chu kỳ có khoảng 100000 chữ số, nên chạy hết chu kỳ nghĩa là hàng trăm nghìn bước trên những số khổng lồ. Một số nguyên có 206545 chữ số thập phân có khoảng $206545 \log_2 10 \approx 686100$ bit, nên nó cần khoảng 19060 từ 36 bit.
:::

::: solution exr:pell-table
Nghiệm cơ bản lớn nhất với $d \leq 1000$ nằm ở $d = 661$, với $x_1 = 16421658242965910275055840472270471049$, có 38 chữ số. Trong 969 số không chính phương $d \leq 1000$, có 152 số có chu kỳ lẻ. Phương pháp chakravala cần ít bước hơn (@fig:pell-chakravala), nhưng mỗi bước tốn một phép tính nghịch đảo modulo; hãy so sánh thời gian trên máy của bạn.
:::
