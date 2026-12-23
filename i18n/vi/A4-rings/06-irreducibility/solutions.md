---
title: Lời giải
source: content/A4-rings/06-irreducibility/solutions.md
source_hash: "a0481cef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:irrt-small-degree
1. Các ứng viên là $\pm 1$ và $\pm 3$, và $f(-1) = -1 - 2 + 3 = 0$. Vậy $x^3 + 2x + 3 = (x + 1)(x^2 - x + 3)$ khả quy trên $\mathbb{Q}$, và cùng phân tích đó đúng trên $\mathbb{F}_5$.
2. Một đa thức bậc hai monic bất khả quy khi nó không có nghiệm. Trên $\mathbb{F}_3$ đó là $x^2 + 1$, $x^2 + x + 2$ và $x^2 + 2x + 2$.
3. Một nghiệm hữu tỉ phải là một số nguyên chia hết 2, và $(\pm 1)^4 + 2$ và $(\pm 2)^4 + 2$ khác 0. Phép kiểm tra nghiệm không chứng minh được gì với bậc 4, vì $x^4 + 2$ có thể là tích của hai đa thức bậc hai. Nó không phải như vậy, vì nó là một đa thức Eisenstein tại 2 (@sec:irrt-eisenstein).
4. Trên $\mathbb{F}_2$: $x^3 + 1 = (x + 1)(x^2 + x + 1)$, và đa thức bậc hai không có nghiệm. Trên $\mathbb{F}_3$: $x^3 + 1 = (x + 1)^3$, nhờ ánh xạ Frobenius.
:::

::: answer chk:irrt-mod-p
1. Modulo 2: $\overline{f} = x + 1$. Modulo 3: $\overline{f} = x^2$. Modulo 5: $\overline{f} = x^3 + 4x^2 + 2x + 4$. Bậc chỉ được giữ nguyên modulo 5, vì 2 và 3 chia hết 6.
2. Modulo 2 đa thức trở thành $x^3 + x^2 + 1$, nhận giá trị 1 tại 0 và tại 1. Vậy nó không có nghiệm và bất khả quy trên $\mathbb{F}_2$ (@thm:irrt-degree-three). Đa thức ban đầu là monic, nên @thm:irrt-mod-p áp dụng được.
3. Có. Số nguyên tố thứ nhất chỉ cho phép một nhân tử bậc 3, và số nguyên tố thứ hai chỉ cho phép các bậc 1 và 5. Không bậc nào giữa 1 và 5 nằm trong cả hai tập.
4. Số nguyên tố 2 chia hết hệ số cao nhất 2, nên rút gọn $x + 1$ có bậc nhỏ hơn, và định lý không áp dụng được.
:::

::: answer chk:irrt-eisenstein
1. $x^4 - 6x + 3$ tại 3. $x^4 + 4x^2 + 8$ không tại số nguyên tố nào: chỉ có 2 chia hết cả 4 và 8, và $4 \mid 8$. $5x^3 + 7x + 14$ tại 7. $x^3 + 9x + 18$ không tại số nguyên tố nào: chỉ có 3 chia hết 9 và 18, và $9 \mid 18$.
2. $f(x + a) = x^2 + (2a + 1)x + a^2 + a + 2$. Với $a = 3$ đa thức này là $x^2 + 7x + 14$, một đa thức Eisenstein tại 7.
3. Nó là một đa thức Eisenstein tại 2, và cũng tại 3.
4. $\Phi_3(x + 1) = (x + 1)^2 + (x + 1) + 1 = x^2 + 3x + 3$. Số nguyên tố 3 chia hết 3 và 3, không chia hết 1, và $9 \nmid 3$.
:::

::: answer chk:irrt-finite-fields
1. $N_3(2) = (9 - 3)/2 = 3$ và $N_5(2) = (25 - 5)/2 = 10$. Trên $\mathbb{F}_3$ ba đa thức đó là $x^2 + 1$, $x^2 + x + 2$ và $x^2 + 2x + 2$.
2. $64 = N_2(1) + 2N_2(2) + 3N_2(3) + 6N_2(6) = 2 + 2 + 6 + 6N_2(6)$, nên $N_2(6) = 9$.
3. $x^4 - x = x(x^3 - 1) = x(x + 1)(x^2 + x + 1)$. Đây là các đa thức monic bất khả quy bậc 1 và 2 trên $\mathbb{F}_2$, mỗi đa thức một lần.
4. Đa thức bậc ba $x^3 - x + 1$ nhận giá trị 1 tại 0, 1 và 2, nên nó bất khả quy bậc 3. Bậc của nó không chia hết 2, nên nó không phải nhân tử của $x^9 - x$ (@prop:irrt-frobenius-product).
:::

::: answer chk:irrt-x4-plus-1
1. Modulo 11, các bình phương là $1, 3, 4, 5, 9$. Vậy $-1 \equiv 10$ và $2$ không chính phương, và $-2 \equiv 9 = 3^2$. Với $c = 3$: $x^4 + 1 \equiv (x^2 + 3x - 1)(x^2 - 3x - 1)$.
2. Các nghiệm là các phần tử cấp 8 trong $\mathbb{F}_{41}^\times$: $3, 14, 27, 38$. Chẳng hạn $3^4 = 81 \equiv -1$.
3. Chỉ modulo 2. Phép chia cho $x^4 + 1 = (x^2 + 1)(x^2 - 1) + 2$, nên $x^2 + 1$ chia hết $x^4 + 1$ modulo $p$ chỉ khi $p \mid 2$. Modulo 2 cả hai đều là lũy thừa của $x + 1$.
4. $x^4 + 64 = (x^2 + 8)^2 - 16x^2 = (x^2 + 4x + 8)(x^2 - 4x + 8)$. Cùng bước đó cho $x^4 + 1 = (x^2 + 1)^2 - 2x^2$, và $2x^2$ không phải bình phương của một đa thức trên $\mathbb{Q}$.
:::

::: answer chk:irrt-factoring
1. $f = (x + 1)^3$ và $Df = 3x^2 + 2x + 1 = x^2 + 1 = (x + 1)^2$. Vậy $\gcd(f, Df) = (x + 1)^2$, và nhân tử lặp là $x + 1$.
2. Ước chung lớn nhất chính là $x^4 + 1$, vì $x^4 + 1$ chia hết $x^9 - x$ (nó bằng $(x^2 + x + 2)(x^2 + 2x + 2)$). Vậy mọi nhân tử của nó có bậc 1 hoặc 2. Nó không có nghiệm modulo 3, nên có hai nhân tử bậc 2.
3. $B = 1 + 5/2 = 7/2$, nên $\lvert b_0 \rvert \leq 7/2$, tức là $\lvert b_0 \rvert \leq 3$. Quả thật $x - 1$ là một nhân tử.
4. Các hệ số của một nhân tử nằm giữa $-\text{cận}$ và $\text{cận}$. Đó là $2 \cdot \text{cận} + 1$ số nguyên, và chúng có các số dư phân biệt modulo $p^k$ chỉ khi $p^k$ lớn hơn hai lần cận.
:::

## Bài tập

::: solution exr:irrt-cubic
1. Một nghiệm hữu tỉ là một số nguyên chia hết 7: $\pm 1$ hoặc $\pm 7$. Các giá trị là $f(1) = 6$, $f(-1) = 8$, $f(7) = 336$ và $f(-7) = -322$. Vậy $f$ không có nghiệm hữu tỉ, và nó bất khả quy theo @thm:irrt-degree-three.
2. Modulo 5, $f \equiv x^3 + 3x + 2$, với các giá trị $2, 1, 1, 3, 3$ tại $0, 1, 2, 3, 4$. Không có nghiệm, nên rút gọn bất khả quy, và @thm:irrt-mod-p áp dụng được.
3. Modulo 2, $f \equiv x^3 + 1$ có nghiệm 1. Modulo 3, $f \equiv x^3 + x + 1$ có nghiệm 1. Một đa thức bậc ba có nghiệm modulo $p$ thì khả quy modulo $p$, nên định lý không cho gì.
:::

::: solution exr:irrt-eisenstein-check
Số nguyên tố 5 chia hết các hệ số thấp $0, 0, 0, 15, 10$, không chia hết $3$, và $25 \nmid 10$. Tại 2 hệ số 15 là số lẻ, và tại 3 số nguyên tố chia hết hệ số cao nhất và không chia hết 10. Nội dung là $\gcd(3, 15, 10) = 1$, nên đa thức nguyên bản, và nó bất khả quy trong $\mathbb{Z}[x]$ theo @thm:irrt-eisenstein.
:::

::: solution exr:irrt-f2-quartic
1. $f(0) = f(1) = 1$, nên không có nghiệm. Đa thức bậc hai bất khả quy duy nhất là $q = x^2 + x + 1$, và $x^4 + x + 1 = (x^2 + x)q + 1$. Vậy $q \nmid f$, và $f$ bất khả quy.
2. $x^4 + x^2 + 1 = (x^2 + x + 1)^2$, vì bình phương của $x^2 + x + 1$ bằng $x^4 + x^2 + 1$ nhờ ánh xạ Frobenius.
3. $x^4 + x^3 + x + 1 = x^3(x + 1) + (x + 1) = (x + 1)(x^3 + 1) = (x + 1)^2 (x^2 + x + 1)$.
:::

::: solution exr:irrt-x4-plus-1-q
Một nghiệm hữu tỉ phải là $\pm 1$, và $(\pm 1)^4 + 1 = 2$. Một phân tích trên $\mathbb{Q}$ thành hai đa thức bậc hai cho một phân tích trên $\mathbb{Z}$ theo @prop:pring-irreducible-over-fraction-field, và ta có thể lấy cả hai nhân tử monic, sau khi đổi dấu. So sánh các hệ số trong $(x^2 + ax + b)(x^2 + cx + d)$ cho $a + c = 0$, $b + d + ac = 0$, $ad + bc = 0$ và $bd = 1$. Vậy $c = -a$ và $a(d - b) = 0$. Nếu $a = 0$, thì $b + d = 0$ và $bd = 1$, nên $b^2 = -1$, điều không thể. Nếu $a \neq 0$, thì $b = d = \pm 1$ và $a^2 = b + d = \pm 2$, cũng không thể.
:::

::: solution exr:irrt-artin-schreier-root
Với $c \in \mathbb{F}_p$ ta có $c^p = c$ (@cor:idom-fermat), nên $c^p - c - a = -a \neq 0$. Với $p = 2$ và $a = 1$ đa thức là $x^2 - x - 1 = x^2 + x + 1$. Với $p = 3$ và $a = 1$ nó là $x^3 - x - 1$. Cả hai có bậc không quá 3 và không có nghiệm, nên chúng bất khả quy theo @thm:irrt-degree-three.
:::

::: solution exr:irrt-cubics-f3
Một đa thức bậc ba $x^3 + ax^2 + bx + c$ cần $c \neq 0$, và không có nghiệm tại 1 hay 2. Phép tìm kiếm cho tám đa thức bậc ba
$$ \begin{gathered} x^3 + 2x + 1, \; x^3 + 2x + 2, \; x^3 + x^2 + 2, \; x^3 + x^2 + x + 2, \\ x^3 + x^2 + 2x + 1, \; x^3 + 2x^2 + 1, \; x^3 + 2x^2 + x + 1, \; x^3 + 2x^2 + 2x + 2 . \end{gathered} $$
Công thức cho $N_3(3) = (27 - 3)/3 = 8$. Theo @prop:irrt-frobenius-product, $x^{27} - x$ là tích của ba đa thức bậc 1, có tích bằng $x^3 - x$, và tám đa thức bậc ba. Các bậc khớp nhau: $3 + 8 \cdot 3 = 27$.
:::

::: solution exr:irrt-quintic
1. Một nghiệm hữu tỉ là một số nguyên chia hết 12. Các giá trị tại $\pm 1, \pm 2, \pm 3, \pm 4, \pm 6, \pm 12$ đều khác không; chẳng hạn $f(1) = 8$, $f(-1) = 16$, $f(2) = 34$ và $f(-2) = -10$, và với $\lvert x \rvert \geq 3$ số hạng $x^5$ lớn hơn $\lvert 5x - 12 \rvert$.
2. Một số nguyên tố $p$ như vậy phải chia hết 5 và 12, và không số nguyên tố nào chia hết cả hai.
3. Modulo 3, $f \equiv x^5 + x = x(x^4 + 1) = x(x^2 + x + 2)(x^2 + 2x + 2)$. Các bậc $1, 2, 2$ cho phép một nhân tử ở mọi bậc từ 1 đến 4.
4. `FactorDegrees(f, 7)` trả về `[5]`, nên $\overline{f}$ bất khả quy trên $\mathbb{F}_7$, và $f$ bất khả quy trên $\mathbb{Q}$ theo @thm:irrt-mod-p. Các bài kiểm thử của gói kiểm tra điều này, cùng với các bậc modulo các số nguyên tố khác dưới 50.
:::

::: solution exr:irrt-phi9
1. Đặt $u = (x + 1)^3 = x^3 + 3x^2 + 3x + 1$. Khi đó $\Phi_9(x + 1) = u^2 + u + 1 = x^6 + 6x^5 + 15x^4 + 21x^3 + 18x^2 + 9x + 3$. Số nguyên tố 3 chia hết mọi hệ số trừ hệ số đầu tiên, và $9 \nmid 3$.
2. Các căn nguyên thủy bậc $p^k$ của đơn vị là các nghiệm của $x^{p^k} - 1$ không phải nghiệm của $x^{p^{k-1}} - 1$. Vậy $\Phi_{p^k} = (x^{p^k} - 1)/(x^{p^{k-1}} - 1)$, và với $y = x^{p^{k-1}}$ biểu thức này là $(y^p - 1)/(y - 1) = \Phi_p(y)$. Modulo $p$, ánh xạ Frobenius cho $\Phi_p(x^{p^{k-1}}) \equiv \Phi_p(x)^{p^{k-1}} \equiv (x - 1)^{(p-1)p^{k-1}}$, vì $\Phi_p(x) \equiv (x - 1)^{p - 1}$. Vậy $\Phi_{p^k}(x + 1) \equiv x^{\varphi(p^k)}$.
3. $\Phi_{p^k}(1) = \Phi_p(1) = p$. Vậy $\Phi_{p^k}(x + 1)$ là monic, các hệ số khác của nó chia hết cho $p$ theo phần 2, và hệ số tự do của nó bằng $p$. Nó là một đa thức Eisenstein tại $p$, và @prop:irrt-shift hoàn tất chứng minh.
:::

::: solution exr:irrt-non-monic-mod-p
1. Modulo 2 đa thức trở thành $x^3 + x + 1$, không có nghiệm, và 2 không chia hết 5. Nội dung bằng 1. Vậy @thm:irrt-mod-p áp dụng được.
2. $3x^2 + 7x + 2 = (3x + 1)(x + 2)$. Modulo 3 nó trở thành $x + 2$, một đa thức bất khả quy. Nhưng 3 chia hết hệ số cao nhất, và nhân tử $3x + 1$ đã trở thành phần tử khả nghịch 1.
3. Cho $f = gh$ với $\deg g, \deg h \geq 1$. Khi đó $\overline{f} = \overline{g} \, \overline{h}$, và tổng các bậc giảm đi 1. Vì $\overline{f}$ bất khả quy, một nhân tử, chẳng hạn $\overline{g}$, là một hằng số khác không. Vậy $\deg g$ đã giảm xuống 0, giảm không quá 1, và $\deg g = 1$.
:::

::: solution exr:irrt-degree-patterns
1. Modulo 2 một nhân tử có bậc 3 hoặc 4, và modulo 3 nó có bậc 1 hoặc 6. Không bậc nào nằm trong cả hai tập.
2. Các tổng của các phần của $1, 2, 4$ là $1, 2, 3, 4, 5, 6$, nên số nguyên tố 5 không loại trừ gì. Với số nguyên tố 2, một nhân tử bậc 3 hoặc 4 vẫn có thể có, tức là một phân tích thành một đa thức bậc ba và một đa thức bậc bốn.
3. Chẳng hạn, các bậc $1, 3$ modulo một số nguyên tố và $2, 2$ modulo một số nguyên tố khác. Số thứ nhất cho phép các bậc 1 và 3, số thứ hai chỉ cho phép bậc 2.
:::

::: solution exr:irrt-eisenstein-domain
1. Cho $f$ nguyên bản với $\pi \mid a_i$ khi $i < n$, $\pi \nmid a_n$ và $\pi^2 \nmid a_0$. Khi đó $f$ bất khả quy trong $R[x]$ và trong $K[x]$. Chứng minh của @thm:irrt-eisenstein dùng được với $D = R/(\pi)$, một miền nguyên vì $\pi$ nguyên tố. Nếu $f = gh$ với các bậc $m, k \geq 1$, thì $\overline{g} \, \overline{h} = \overline{a_n} x^n$ trong $D[x]$. Cho $D \subseteq L$ là trường các thương của nó. Trong $L[x]$ tính phân tích duy nhất cho $\overline{g} = u x^m$ và $\overline{h} = v x^k$. Vậy $\pi$ chia hết $g(0)$ và $h(0)$, và $\pi^2 \mid a_0$, mâu thuẫn. Trên $K$ dùng @prop:pring-irreducible-over-fraction-field.
2. Trong $(F[y])[x]$ đa thức $x^n - y$ là monic, và phần tử nguyên tố $y$ của $F[y]$ chia hết hệ số tự do $-y$ đúng một lần. Vậy nó là một đa thức Eisenstein tại $y$.
3. Trong $(\mathbb{Q}[y])[x]$, $x^2 + y^2 - 1 = x^2 + (y - 1)(y + 1)$. Phần tử $y - 1$ nguyên tố, nó chia hết các hệ số $0$ và $(y - 1)(y + 1)$, và $(y - 1)^2$ không chia hết $(y - 1)(y + 1)$, vì $y + 1$ không chia hết cho $y - 1$.
:::

::: solution exr:irrt-count-formula
1. Áp dụng công thức nghịch đảo Möbius cho $g(n) = p^n$ và $h(d) = d N_p(d)$, hai hàm thỏa $g(n) = \sum_{d \mid n} h(d)$ theo @thm:irrt-count.
2. $N_2(12) = (2^{12} - 2^6 - 2^4 + 2^2)/12 = (4096 - 64 - 16 + 4)/12 = 335$. $N_3(6) = (3^6 - 3^3 - 3^2 + 3)/6 = 696/6 = 116$.
3. Tổng bằng $n N_p(n)$. Với một số nguyên tố $n = \ell$ nó bằng $p^\ell - p$, và tính chia hết cho $\ell$ chính là định lý nhỏ Fermat.
:::

::: solution exr:irrt-biquadratic
1. Một nghiệm hữu tỉ phải là $\pm 1$, và $f(\pm 1) = -8$. Giả sử $f = (x^2 + ax + b)(x^2 + cx + d)$ trên $\mathbb{Z}$. Khi đó $c = -a$, $a(d - b) = 0$, $bd = 1$ và $b + d - a^2 = -10$. Nếu $a = 0$, thì $b + d = -10$ với $bd = 1$, không thể. Nếu $a \neq 0$, thì $b = d = \pm 1$ và $a^2 = 10 \pm 2$, tức là 8 hoặc 12, không phải số chính phương.
2. Khai triển: mỗi biểu thức đều bằng $x^4 - 10x^2 + 1$.
3. Modulo 2, $f \equiv (x + 1)^4$. Modulo 3, $f \equiv (x^2 + 1)^2$. Với $p \geq 5$, theo @lem:irrt-squares một trong các số $2$, $3$ và $6$ là một bình phương. Nếu $2 = b^2$, thì $8 = (2b)^2$ và $f = (x^2 - 2bx - 1)(x^2 + 2bx - 1)$. Nếu $3 = c^2$, thì $12 = (2c)^2$ và $f = (x^2 - 2cx + 1)(x^2 + 2cx + 1)$. Nếu $6 = d^2$, thì $24 = (2d)^2$ và $f = (x^2 - 5 - 2d)(x^2 - 5 + 2d)$. Các bài kiểm thử của gói xác nhận rằng $f$ không có rút gọn bất khả quy modulo các số nguyên tố dưới 100.
:::

::: solution exr:irrt-artin-schreier
1. $(\alpha + c)^p - (\alpha + c) - a = \alpha^p + c - \alpha - c - a = 0$, nhờ ánh xạ Frobenius và $c^p = c$. $p$ nghiệm $\alpha + c$ phân biệt, nên $f$ là tích các $x - \alpha - c$ (@thm:pring-roots).
2. Trong $K[x]$, $g$ là tích của $k$ trong các nhân tử đó, $g = \prod_{c \in S} (x - \alpha - c)$ với $\lvert S \rvert = k$, theo tính phân tích duy nhất. Hệ số của $x^{k-1}$ là $-(k\alpha + \sum_{c \in S} c)$, và nó nằm trong $\mathbb{F}_p$. Vì $1 \leq k < p$, phần tử $k$ khả nghịch trong $\mathbb{F}_p$, nên $\alpha \in \mathbb{F}_p$.
3. Khi đó $\alpha$ là một nghiệm của $f$ trong $\mathbb{F}_p$, điều mà @exr:irrt-artin-schreier-root loại trừ. Vậy $f$ bất khả quy. Với $p = 5$ và $a = 1$ đây là $x^5 - x - 1$ modulo 5.
:::

::: solution exr:irrt-schonemann
1. $f(x + a) = x^n + pF(x + a)$. Đa thức $F(x + a)$ có bậc nhỏ hơn $n$, nên hệ số cao nhất bằng 1, mọi hệ số khác chia hết cho $p$, và hệ số tự do là $pF(a)$, không chia hết cho $p^2$. Ngược lại, một đa thức Eisenstein monic có dạng $x^n + pF$ với $F = (f - x^n)/p$, và $p \nmid F(0) = a_0/p$.
2. Giả sử $f = gh$ với $g$ và $h$ monic có bậc dương. Modulo $p$, $\overline{g} \, \overline{h} = \overline{\varphi}^n$, nên theo tính phân tích duy nhất $\overline{g} = \overline{\varphi}^s$ và $\overline{h} = \overline{\varphi}^t$ với $s + t = n$ và $s, t \geq 1$. Vậy $g = \varphi^s + pG$ và $h = \varphi^t + pH$ với các $G, H \in \mathbb{Z}[x]$ nào đó. Khi đó
$$ f = \varphi^n + p(G\varphi^t + H\varphi^s) + p^2 GH , $$
nên $F = G\varphi^t + H\varphi^s + pGH$. Modulo $p$, $\overline{F} = \overline{G} \, \overline{\varphi}^t + \overline{H} \, \overline{\varphi}^s$ chia hết cho $\overline{\varphi}$. Đây là một mâu thuẫn.
3. $x^2 + 1$ không có nghiệm modulo 3, nên nó bất khả quy ở đó, và $F = x$ không chia hết cho $x^2 + 1$ modulo 3. Vậy $(x^2 + 1)^2 + 3x = x^4 + 2x^2 + 3x + 1$ bất khả quy trên $\mathbb{Q}$. Không phép dịch nào biến nó thành một đa thức Eisenstein tại 3, vì modulo 3 nó không phải lũy thừa của một đa thức bậc 1.
:::

::: solution exr:irrt-lemniscate
1. Chuẩn của $2 + i$ là số nguyên tố 5, nên $2 + i$ là một số nguyên tố Gauss. Đa thức $x^n - (2 + i)$ là monic, $2 + i$ chia hết mọi hệ số thấp hơn, và $(2 + i)^2$ không chia hết $2 + i$. Theo @exr:irrt-eisenstein-domain nó bất khả quy trên trường các thương $\mathbb{Q}(i)$.
2. $x^4 + 1 = (x^2 - i)(x^2 + i)$. Trên $\mathbb{Z}[i]$ ta có $2 = -i(1 + i)^2$, nên $(1 + i)^2$ chia hết hệ số tự do 2, và điều kiện thứ ba không thỏa tại $1 + i$. Điều này phù hợp với phân tích trên.
3. Số nguyên 3 là một số nguyên tố Gauss, vì $3 \equiv 3 \pmod 4$. Nó chia hết hệ số tự do $-3$ đúng một lần, và $9 \nmid 3$ trong $\mathbb{Z}[i]$, vì $3/9$ không phải số nguyên Gauss. Vậy $x^2 - 3$ bất khả quy trên $\mathbb{Q}(i)$.
:::

::: solution exr:irrt-count-compute
1. Hai hàm cho cùng kết quả trong mọi trường hợp. Các giá trị với $p = 2$ tiếp tục là $N_2(13) = 630$, $N_2(14) = 1161$, $N_2(15) = 2182$ và $N_2(16) = 4080$. Với $p = 3$ các giá trị là $3, 3, 8, 18, 48, 116, 312, 810, 2184$.
2. Tỉ số $n N_p(n)/p^n$ tiến tới 1, và với $p = 2$, $n = 16$ nó bằng $4080 \cdot 16/65536 \approx 0.996$. Nó nằm giữa $1 - p^{\lfloor n/2 \rfloor + 1 - n}$ và $1$, như @cor:irrt-exists nói.
3. Hàm này kiểm tra mọi $p^n$ đa thức monic bậc $n$. Một đa thức khả quy thường có một nhân tử nhỏ và dừng sớm. Mỗi đa thức trong khoảng $p^n/n$ đa thức bất khả quy bị chia cho mọi đa thức monic bậc không quá $n/2$, có khoảng $2p^{n/2}$ đa thức như vậy với $p = 2$. Vậy thời gian tăng xấp xỉ như $p^{3n/2}/n$. Từ $n = 16$ đến $n = 24$ với $p = 2$, thời gian tăng lên vài nghìn lần, và danh sách $2^{24}$ đa thức cũng cần nhiều bộ nhớ.
:::
