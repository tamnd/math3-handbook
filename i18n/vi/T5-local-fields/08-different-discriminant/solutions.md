---
title: "Lời giải"
source: content/T5-local-fields/08-different-discriminant/solutions.md
source_hash: "3a438482"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ldif-opening
1. Biệt thức $-108 = -2^2 \cdot 3^3$ có các ước nguyên tố $2$ và $3$. Khi $p = 2$, đa thức $x^3 - 2$ là đa thức Eisenstein và cho số mũ $2$. Khi $p = 3$, ta dùng $(x + 2)^3 - 2 = x^3 + 6x^2 + 12x + 6$. Đây là đa thức Eisenstein có cùng biệt thức, nên số mũ là $3$. Vậy trường này có biệt thức $-108$.
2. Biệt thức của trường chỉ chia hết cho lũy thừa bậc nhất của $3$, còn $-27m^2$ chia hết cho $3^3$ nhưng không chia hết cho lũy thừa nào cao hơn của $3$.
3. Biệt thức của $x^2 + 5$ là $-20$. Tại $5$, đa thức này là đa thức Eisenstein, với số mũ $1$. Tại $2$, đa thức $(x + 1)^2 + 5 = x^2 + 2x + 6$ là đa thức Eisenstein, với số mũ $2$. Vậy các phần địa phương là $2^2$ và $5$.
:::

::: answer chk:ldif-different
1. Đặt $\omega = \frac{1 + \sqrt5}2$. Khi đó $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(\omega) = 1$ và $\operatorname{Tr}(\omega^2) = \operatorname{Tr}(\omega + 1) = 3$. Định thức là $2 \cdot 3 - 1 = 5$, một phần tử khả nghịch. Do đó $\mathfrak{d}_{L/K} = \mathbb{Z}_2$, và $\mathfrak{D}_{L/K} = \mathcal{O}_L$.
2. Đặt $L = \mathbb{Q}_2(\sqrt5)$, trường này không phân nhánh. Phần tử đơn trị hóa $\sqrt3 - 1$ của $M$ có đa thức tối tiểu $x^2 + 2x - 2$ trên $L$, nên $1, \sqrt3$ là một cơ sở của $\mathcal{O}_M$ trên $\mathcal{O}_L$. Như trong @ex:ldif-two-fields, ta được $d(M/L) = 2$. Do đó $d(M/\mathbb{Q}_2) = 2 + 1 \cdot 0 = 2$.
3. Không. Theo quy tắc 3 với $m = 0$, vết của $\mathcal{O}_L$ là $\pi^r\mathcal{O}_K$ với $r = \lfloor d/e \rfloor \geq 1$.
:::

::: answer chk:ldif-derivative
1. Đa thức $x^3 - 5$ là đa thức Eisenstein, và đạo hàm $3\Pi^2$ có định giá $2$. Do đó $d = 2$.
2. Ta có $\mathcal{O}_L = \mathbb{Z}_p[\zeta]$, và các phần tử liên hợp của $\zeta$ là các $\zeta^a$ với $1 \leq a \leq p - 1$. Khi $a \neq 1$, hiệu $\zeta - \zeta^a = \zeta(1 - \zeta^{a - 1})$ có định giá $1$. Có $p - 2$ hiệu như vậy.
3. Đó là đa thức $x^2 + x + 1$, với nghiệm $\zeta_3$. Đạo hàm là $2\zeta_3 + 1 = \sqrt{-3}$, một phần tử khả nghịch, và mở rộng này không phân nhánh. Với $x^2 + 3$, đạo hàm là $2\sqrt{-3}$, có định giá $1$.
:::

::: answer chk:ldif-hilbert
1. Tổng bắt đầu từ $G_0$. Do đó $d = 1 + 1 = 2$. Nhóm $G_{-1}$ không được tính. Tháp mở rộng cũng cho $2$.
2. Các nhóm $G_0 = \dots = G_t$ có cấp $p$, và $G_{t + 1} = 1$. Do đó $d = (p - 1)(t + 1)$.
3. Ở đây $L = \mathbb{Q}_3(\zeta_9)$ và $H = \{\pm1\}$. Mở rộng $L/M$ phân nhánh hiền với $e = 2$, nên $d(L/M) = 1$, và $d(M/\mathbb{Q}_3) = \frac{9 - 1}2 = 4$.
:::

::: answer chk:ldif-exponent
1. Các hạng tử nhỏ nhất lần lượt là $4$ ứng với $i = 1$, $4 + 2 = 6$ ứng với $i = 3$, và $8 + 3 = 11$ ứng với $i = 4$. Do đó $d$ lần lượt bằng $4$, $6$ và $11$.
2. Các hạng tử ứng với $i = 1, 2, 4, 5$ là $6v(a_i) + i - 1$, hạng tử ứng với $i = 3$ ít nhất là $12 + 2$, và hạng tử ứng với $i = 6$ là $6 + 5 = 11$. Vậy các số mũ là $6$, $7$, $9$, $10$ và $11$.
3. Theo @thm:ldif-exponent, $d$ bằng $2$ hoặc $3$, vì $v_L(2) = 2$. Số mũ của biệt thức là $f \cdot d$. Vậy các lũy thừa có thể là $2^6$ và $2^9$. Cả hai đều xuất hiện, khi ta thêm $\sqrt3$ hoặc thêm $\sqrt2$ vào mở rộng không phân nhánh bậc $3$.
:::

::: answer chk:ldif-local-global
1. Trên $2$ có một chỗ với $e = 2$, $f = 2$ và $d = 2$, theo @chk:ldif-hilbert với $\sqrt{-1}$ thay cho $\sqrt3$. Chỗ này cho $2^4$. Trong $\mathbb{Q}_5$, số $-1$ là một bình phương, nên trên $5$ có hai chỗ với bổ sung đầy đủ $\mathbb{Q}_5(\sqrt5)$, mỗi chỗ có $f = 1$ và $d = 1$. Hai chỗ này cho $5^2$. Trường này có hai cặp phép nhúng phức, nên biệt thức là $2^4 \cdot 5^2 = 400$.
2. Ta có $-104 = -2^3 \cdot 13$. Theo @thm:nrmd-index, các số mũ trong $d_E$ cũng lẻ. Do đó $13$ có số mũ $1$. Số mũ của $2$ là $1$ hoặc $3$. Khi đó $2$ phân nhánh, và không thể có $e = 3$, vì trường hợp này cho số mũ $2$. Do đó có một chỗ với $e = 2$. Chỗ này phân nhánh hoang dã, nên $d \geq 2$. Vậy số mũ là $3$, và $d_E = -104$.
3. Theo bổ đề Hensel, $h = (x - c)q(x)$ trên $\mathbb{Z}_p$, trong đó $q(x) \equiv (x - 1)^2$, và $\operatorname{Res}(x - c, q)$ là một phần tử khả nghịch. Do đó $v_p(\operatorname{disc}q) = 1$. Vậy $q(x)$ ứng với một mở rộng bậc hai phân nhánh. Có một chỗ với $e = 2$ và một chỗ với $e = f = 1$.
:::

::: answer chk:ldif-pure
1. Ta có $2^6 = 64 \equiv 15 \pmod{49}$, nên $s = 7$. Dấu là $(-1)^3$, và $d_E = -7^7 \cdot 2^6$. Với $\sqrt[5]{10}$, ta có $5 \mid m$, nên $s = 9$ và $d_E = 5^9 \cdot 2^4$.
2. Các nghiệm của $m^4 \equiv 1 \pmod{25}$ là $\pm1$ và $\pm7$. Do đó $m = 7, 18, 24$.
3. Ta so sánh $\pm p^pm^{p - 1}$ với @eq:ldif-pure. Với một ước nguyên tố $q \neq p$ của $m$, các số mũ bằng nhau khi và chỉ khi $v_q(m) = 1$. Khi $p \mid m$, các số mũ của $p$ là $p + (p - 1)v_p(m)$ và $2p - 1$, nên điều kiện vẫn là $v_p(m) = 1$. Khi $p \nmid m$, ta cần $m^{p - 1} \not\equiv 1 \pmod{p^2}$. Vậy $m$ phải không có nhân tử bình phương, và điều kiện cuối cùng này phải đúng nếu $p \nmid m$.
:::

::: answer chk:ldif-finite
1. Cận là $2^{2 \cdot 2 - 1} = 8$. Các trường là $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt2)$ và $\mathbb{Q}(\sqrt{-2})$, với các biệt thức $-4$, $8$ và $-8$.
2. Ta có $D = 4 \cdot 729 - 27 \cdot 36 = 1944 = 2^3 \cdot 3^5$. Khi $p = 2$, ta có $h(x) \equiv x(x + 1)^2$, và $D = 4 \cdot 486$ với $D' = 486$ chẵn, nên $s_2 = 3$. Khi $p = 3$, đa thức đã là đa thức Eisenstein. Hạng tử ứng với $i = 1$ là $3 \cdot 2 = 6$, và hạng tử ứng với $i = 3$ là $3 + 2 = 5$. Do đó $s_3 = 5$ và $d_E = 1944$.
3. Số nguyên tố $5$ phân nhánh hiền, vì $e \leq 3$. Do đó số mũ bằng $2$ khi $e = 3$ và bằng $1$ khi $e = 2$. Theo @eq:geon-lower, $\lvert d_E \rvert \geq (\frac\pi4)^2 \cdot \frac{81}4 > 12$, và điều này loại $\pm5$. Theo @thm:nrmd-stickelberger, $d_E$ đồng dư với $0$ hoặc $1$ modulo $4$, còn $-25 \equiv 3$. Số $25$ là một bình phương, nên nó phải ứng với một trường bậc ba cyclic trong đó $5$ phân nhánh hoàn toàn. Khi đó $3$ là ước của $5 - 1$ theo @cor:lrmg-structure, và điều này vô lý. Vậy không có trường nào như vậy.
:::

## Bài tập

::: solution exr:ldif-quartic-five
Đa thức $x^4 - 5$ là đa thức Eisenstein, và đạo hàm $4\Pi^3$ có định giá $3$. Mở rộng này phân nhánh hiền, nên @thm:ldif-exponent cũng cho $e - 1 = 3$. Do đó $\mathfrak{D} = \Pi^3\mathcal{O}_L$ và $\mathfrak{d} = 5^3\mathbb{Z}_5$. Trong trường hợp tổng quát, $n\Pi^{n - 1}$ có định giá $n - 1$, vì $n$ là một phần tử khả nghịch. Do đó $\mathfrak{d} = p^{n - 1}\mathbb{Z}_p$.
:::

::: solution exr:ldif-quadratic
*$p$ lẻ.* Nếu $p \mid m$ thì $x^2 - m$ là đa thức Eisenstein trên $\mathbb{Z}_p$. Mở rộng phân nhánh hiền với $e = 2$, và số mũ là $1$. Nếu $p \nmid m$ thì biệt thức $4m$ của đa thức là một phần tử khả nghịch, và số mũ là $0$.

*$p = 2$.* Khi $m \equiv 1 \pmod 4$, đa thức $x^2 - x - \frac{m - 1}4$ có biệt thức lẻ $m$, nên số mũ là $0$. Khi $m \equiv 3 \pmod 4$, đa thức $(x + 1)^2 - m = x^2 + 2x + 1 - m$ là đa thức Eisenstein. Các hạng tử trong @eq:ldif-eisenstein là $2$ và $3$, nên số mũ là $2$. Khi $m$ chẵn, đa thức $x^2 - m$ là đa thức Eisenstein, chỉ có hạng tử $3$, và số mũ là $3$.

Vậy $\lvert d_E \rvert$ bằng $\lvert m \rvert$ khi $m \equiv 1 \pmod 4$ và bằng $4\lvert m \rvert$ khi $m \equiv 3$. Khi $m$ chẵn, nó bằng $8 \cdot \frac{\lvert m \rvert}2 = 4\lvert m \rvert$. Dấu của $d_E$ là dấu của $m$, vì trường này có một cặp phép nhúng phức khi và chỉ khi $m < 0$. Đây là kết quả của T2.
:::

::: solution exr:ldif-zeta-sixteen
Theo @thm:lunr-cyclotomic, $\mathcal{O}_L = \mathbb{Z}_2[\zeta]$. Đạo hàm $8\zeta^7$ có định giá $v_L(8) = 3 \cdot 8 = 24$.

Theo @prop:lrmg-cyclotomic, $\lvert G_i \rvert$ bằng $8$ khi $i = 0, 1$, bằng $4$ khi $i = 2, 3$, bằng $2$ khi $4 \leq i \leq 7$, và bằng $1$ sau đó. Do đó $d = 2 \cdot 7 + 2 \cdot 3 + 4 \cdot 1 = 24$.
:::

::: solution exr:ldif-cbrt-twelve
Đặt $h(x) = x^3 - 12$. Trên $\mathbb{Q}_2$, đa giác Newton có đúng một cạnh, với hệ số góc $-\frac23$. Do đó $e = 3$, mở rộng phân nhánh hiền, và số mũ là $2$. Trên $\mathbb{Q}_3$, đa thức là đa thức Eisenstein, và chỉ có hạng tử $3 + 2 = 5$. Không có số nguyên tố nào khác là ước của $\operatorname{disc}h = -27 \cdot 144 = -2^4 \cdot 3^5$. Do đó $d_E = -2^2 \cdot 3^5 = -972$. Thương là $4$, nên chỉ số là $2$. Phần tử nguyên còn thiếu là $\frac12\sqrt[3]{12}^{\,2} = \sqrt[3]{18}$.
:::

::: solution exr:ldif-quadratic-eisenstein
Hạng tử ứng với $i = 1$ là $2v_2(a)$, và hạng tử ứng với $i = 2$ là $v_L(2) + 1 = 3$. Do đó $d = \min(2v_2(a), 3)$. Số này bằng $2$ khi $v_2(a) = 1$ và bằng $3$ khi $v_2(a) \geq 2$, kể cả khi $a = 0$.

Bốn trường $\mathbb{Q}_2(\sqrt c)$ với $c$ chẵn có các đa thức $x^2 - c$, nên chúng thuộc trường hợp thứ hai. Các trường $\mathbb{Q}_2(\sqrt3)$ và $\mathbb{Q}_2(\sqrt7)$ có các đa thức $x^2 + 2x - 2$ và $x^2 + 2x - 6$, nên thuộc trường hợp thứ nhất. Mọi đa thức Eisenstein của cùng một trường đều thuộc cùng một trường hợp, vì $d$ chỉ phụ thuộc vào trường.
:::

::: solution exr:ldif-trace
Theo quy tắc 3 của @prop:ldif-rules với $m = 0$, vết của $\mathcal{O}_L$ là $\pi^r\mathcal{O}_K$ với $r = \lfloor \frac{d(L/K)}e \rfloor$. Với một mở rộng phân nhánh hiền, $d(L/K) = e - 1$, nên $r = 0$. Với một mở rộng phân nhánh hoang dã, $d(L/K) \geq e$, nên $r \geq 1$.
:::

::: solution exr:ldif-composite
1. Gọi $\mathfrak{P}$ là một iđêan nguyên tố của $E$ nằm trên $p$, và gọi $F_1$ và $F_2$ là các bổ sung đầy đủ của $E_1$ và $E_2$ tại các iđêan nguyên tố nằm dưới $\mathfrak{P}$. Trường $F_1F_2$ đầy đủ, chứa $E$ và nằm trong $E_\mathfrak{P}$. Do đó $E_\mathfrak{P} = F_1F_2$. Ta có thể giả sử $p \nmid d_2$. Khi đó $F_2/\mathbb{Q}_p$ không phân nhánh, và $E_\mathfrak{P}/F_1$ không phân nhánh theo phần 2 của @prop:lunr-composite. Do đó $d(E_\mathfrak{P}/F_1) = 0$ và $e(E_\mathfrak{P}/F_1) = 1$, và theo quy tắc cho tháp mở rộng, ta có $d(E_\mathfrak{P}/\mathbb{Q}_p) = d(F_1/\mathbb{Q}_p)$. Ở vế phải, số mũ của $\mathfrak{P}$ là $1 \cdot d(F_1/\mathbb{Q}_p) + e(E_\mathfrak{P}/F_2) \cdot 0$. Hai số này bằng nhau.
2. Ta lấy chuẩn hai vế. Theo @thm:ramk-different-norm, chuẩn của $\mathfrak{D}_{E/\mathbb{Q}}$ là $\lvert d_E \rvert$. Với một iđêan $\mathfrak{a}$ của $\mathcal{O}_{E_1}$, chuẩn của $\mathfrak{a}\mathcal{O}_E$ là lũy thừa của chuẩn của $\mathfrak{a}$ với số mũ $[E : E_1]$. Với một iđêan nguyên tố, đây là công thức $\sum ef = [E : E_1]$.
3. Trường $\mathbb{Q}(\zeta_3)$ có biệt thức $-3$, và $\mathbb{Q}(\zeta_5)$ có biệt thức $5^3$. Trường hợp thành có bậc $8$. Do đó $\lvert d_E \rvert = 3^4 \cdot (5^3)^2 = 3^4 \cdot 5^6 = 1265625$. Có bốn cặp phép nhúng phức, nên dấu là $+$.
:::

::: solution exr:ldif-fifth-roots
Ta dùng @thm:ldif-pure với $p = 5$. Dấu là $+$. Modulo $25$, lũy thừa bậc bốn của $2, 3, 4, 6, 7, 8, 9$ lần lượt là $16, 6, 6, 21, 1, 21, 11$. Do đó chỉ khi $m = 7$ ta mới có $s = 3$, và $s = 9$ khi $m = 5$ và $m = 10$.

| $m$ | biệt thức | $m$ | biệt thức |
| --- | --- | --- | --- |
| $2, 4, 8$ | $5^5 \cdot 2^4 = 50000$ | $6$ | $5^5 \cdot 6^4 = 4050000$ |
| $3, 9$ | $5^5 \cdot 3^4 = 253125$ | $7$ | $5^3 \cdot 7^4 = 300125$ |
| $5$ | $5^9 = 1953125$ | $10$ | $5^9 \cdot 2^4 = 31250000$ |

Vì $\sqrt[5]4 = \sqrt[5]2^{\,2}$ và $\sqrt[5]8 = \sqrt[5]2^{\,3}$, ba trường đầu tiên bằng nhau, và hai trường ứng với $3$ và $9$ cũng bằng nhau. Các trường còn lại khác nhau, vì biệt thức của chúng khác nhau.
:::

::: solution exr:ldif-outside-two
1. Theo @thm:geon-ramified-prime, $\lvert d_E \rvert > 1$ khi $n \geq 2$. Do đó có một số nguyên tố là ước của $d_E$, và số đó phân nhánh.
2. Theo @exr:ldif-quadratic, không có số nguyên tố lẻ nào là ước của $m$. Do đó $m = -1, 2, -2$, với các biệt thức $-4$, $8$ và $-8$.
3. Giả sử $E$ là một trường bậc ba không phân nhánh bên ngoài $2$. Nếu iđêan nguyên tố nằm trên $2$ có $e = 3$ thì số mũ của $2$ trong $d_E$ là $2$. Nếu có một chỗ với $e = 2$ thì $f = 1$, và $d \leq 2 - 1 + 2 = 3$. Chỗ còn lại là $\mathbb{Q}_2$. Do đó $\lvert d_E \rvert \leq 8$ trong mọi trường hợp. Nhưng khi $n = 3$, ta có $r_2 \leq 1$, và @eq:geon-lower cho $\lvert d_E \rvert \geq (\frac\pi4)^2(\frac{27}6)^2 > 12$.
:::

::: solution exr:ldif-upper-cyclotomic
Cấp của $G^v$ là $p^{n - 1}(p - 1)$ khi $-1 < v \leq 0$, và là $p^{n - m}$ khi $m - 1 < v \leq m$ với $1 \leq m \leq n$. Sau đó cấp bằng $1$. Do đó tích phân bằng
$$ 1 - \frac1{p^{n - 1}(p - 1)} + \sum_{m = 1}^n \Bigl( 1 - \frac1{p^{n - m}} \Bigr) = n + 1 - \frac1{p^{n - 1}(p - 1)} - \frac{p^n - 1}{p^{n - 1}(p - 1)} = n + 1 - \frac p{p - 1} . $$
Số này bằng $n - \frac1{p - 1}$. Ta nhân với $e = p^{n - 1}(p - 1)$. Khi $p^n = 9$, ta được $3 \cdot (4 - 1) = 9$, và khi $p^n = 16$, ta được $8 \cdot 3 = 24$.
:::

::: solution exr:ldif-bound-reached
1. Gọi $\Pi$ là một nghiệm của $x^e - \pi$ và đặt $L = K(\Pi)$. Trong @eq:ldif-eisenstein, chỉ có hạng tử ứng với $i = e$ là hữu hạn, và nó bằng $v_L(e) + e - 1$.
2. Đặt $n = p^c$ và $E = \mathbb{Q}(\sqrt[n]p)$. Biệt thức của $x^n - p$ là $\pm n^np^{n - 1}$, một lũy thừa của $p$ nếu không kể dấu. Do đó $E$ không phân nhánh bên ngoài $p$. Đa thức này là đa thức Eisenstein, nên có một chỗ nằm trên $p$, với $d = n - 1 + n \cdot c$ theo phần 1. Số này bằng $n(1 + c) - 1$, và $c = \log_pn$.
3. Theo @thm:ldif-exponent, số mũ lớn nhất với bậc $n$ là $n(1 + v_p(n)) - 1$. Nó bằng cận khi và chỉ khi $v_p(n) = \lfloor \log_pn \rfloor$. Gọi $c$ là số này. Khi đó $p^c \mid n$ và $n < p^{c + 1}$. Vậy đây là các số $n = ap^c$ với $1 \leq a < p$ và $c \geq 0$.
:::

::: solution exr:ldif-degree-p
1. Khi $1 \leq i < p$, số $i$ là một phần tử khả nghịch, nên hạng tử ứng với $i$ là $p\,v_p(a_i) + i - 1$ với $v_p(a_i) \geq 1$. Hạng tử ứng với $i = p$ là $2p - 1$. Các hạng tử nhỏ hơn $2p - 1$ là các hạng tử với $v_p(a_i) = 1$. Do đó $d \in \{p, p + 1, \dots, 2p - 1\}$. Mọi số này đều xuất hiện: $x^p + px^i + p$ cho $p + i - 1$ với $1 \leq i \leq p - 1$, và $x^p - p$ cho $2p - 1$.
2. Một mở rộng Galois bậc $p$ là mở rộng cyclic. Nếu nó phân nhánh hoàn toàn thì nó có một điểm nhảy $t \geq 1$, và $d = (p - 1)(t + 1)$. Giả sử $p$ lẻ. Khi $t \geq 2$, ta có $d \geq 3(p - 1) \geq 2p$, và số này quá lớn. Do đó $t = 1$ và $d = 2p - 2$. Số này xuất hiện với trường bậc $p$ nằm trong $\mathbb{Q}_p(\zeta_{p^2})$. Khi $p = 2$, mọi mở rộng bậc hai đều là mở rộng Galois, và $d$ bằng $2$ hoặc $3$.
:::

::: solution exr:ldif-s3
Trường $E = \mathbb{Q}(\zeta_3, \sqrt[3]m)$ có bậc $6$ và có ba cặp phép nhúng phức, nên $d_E < 0$. Một số nguyên tố không phải là ước của $3m$ thì không phải là ước của biệt thức của $x^3 - m$ và của $x^2 + x + 1$. Do đó số nguyên tố này không phân nhánh.

*$q \mid m$, $q \neq 3$.* Bổ sung đầy đủ của $E$ là trường hợp thành của $\mathbb{Q}_q(\sqrt[3]m)$, một trường phân nhánh hoàn toàn bậc $3$, và trường không phân nhánh $\mathbb{Q}_q(\zeta_3)$. Do đó $e = 3$, và chỗ này phân nhánh hiền với $d = 2$. Mọi chỗ nằm trên $q$ có cùng các số $e$, $f$, $d$, và tổng các số $ef$ bằng $6$. Do đó tổng các số $f \cdot d$ là $\frac63 \cdot 2 = 4$.

*$q = 3$.* Đặt $M = \mathbb{Q}_3(\sqrt[3]m)$. Nếu $m \not\equiv \pm1 \pmod 9$ thì $M$ có bậc $3$, và theo chứng minh của @thm:ldif-pure, $d(M/\mathbb{Q}_3)$ bằng $5$ khi $3 \mid m$ và bằng $3$ trong trường hợp còn lại. Bổ sung đầy đủ $L = M(\zeta_3)$ chứa $\mathbb{Q}_3(\zeta_3)$ với $e = 2$, nên $e(L/\mathbb{Q}_3) = 6$, và chỉ có một chỗ. Mở rộng $L/M$ phân nhánh hiền với $e = 2$. Theo quy tắc cho tháp mở rộng, $d(L/\mathbb{Q}_3) = 1 + 2d(M/\mathbb{Q}_3)$, và số này bằng $11$ hoặc $7$. Nếu $m \equiv \pm1 \pmod 9$ thì $m$ là một lập phương trong $\mathbb{Q}_3$. Mọi bổ sung đầy đủ đều là $\mathbb{Q}_3(\zeta_3)$ với $d = 1$ và $f = 1$. Có ba bổ sung đầy đủ như vậy, nên $a = 3$.

Khi $m = 2$, ta được $-3^7 \cdot 2^4$, như trong @ex:ldif-sextic.
:::

::: solution exr:ldif-noether
1. Theo @thm:lunr-tame, $L = K(\Pi)$ với một phần tử đơn trị hóa $\Pi$ sao cho $\Pi^e = \pi' \in K$. Có một phần tử sinh $\sigma$ của $G$ với $\sigma(\Pi) = \zeta\Pi$, trong đó $\zeta \in K$ có cấp $e$. Đặt $y = 1 + \Pi + \dots + \Pi^{e - 1}$. Khi đó
$$ \sigma^i(y) = \sum_{j = 0}^{e - 1} \zeta^{ij}\Pi^j \quad \text{với } 0 \leq i < e . $$
Các $\Pi^j$ là một cơ sở của $\mathcal{O}_L$. Do đó ta phải chứng tỏ rằng định thức của $A = (\zeta^{ij})$ là một phần tử khả nghịch. Đặt $B = (\zeta^{-jk})$. Phần tử ở vị trí $(i, k)$ của $AB$ là $\sum_j \zeta^{(i - k)j}$. Nó bằng $e$ khi $i = k$ và bằng $0$ khi $i \neq k$. Do đó $\det A \cdot \det B = e^e$. Đây là một phần tử khả nghịch, vì $L/K$ phân nhánh hiền, và cả hai thừa số đều thuộc $\mathcal{O}_K$.
2. Ta viết $1 = \sum_\sigma a_\sigma\sigma(y)$ với $a_\sigma \in \mathcal{O}_K$. Khi ta áp dụng $\tau \in G$, vế trái không thay đổi. Vì các hệ số là duy nhất, mọi $a_\sigma$ đều bằng cùng một phần tử $a$. Do đó $1 = a\operatorname{Tr}_{L/K}(y)$, và vết của $y$ là một phần tử khả nghịch. Vậy $\operatorname{Tr}_{L/K}(\mathcal{O}_L) = \mathcal{O}_K$, và $L/K$ phân nhánh hiền theo @exr:ldif-trace.
:::

::: solution exr:ldif-index
1. Biệt thức của $g(X)$ là $\det(\operatorname{Tr}(x^{i + j}))$ với $0 \leq i, j < n$. Theo một cơ sở $w_1, \dots, w_n$ của $\mathcal{O}_L$, ma trận này là $MTM^{\mathsf T}$ với $T = (\operatorname{Tr}(w_iw_j))$. Do đó $\operatorname{disc}g = (\det M)^2\det T$, và $\det T$ sinh ra $\mathfrak{d}_{L/K}$.
2. Biệt thức của $x^2 - 5$ là $20$, với định giá $2$, và $\mathbb{Q}_2(\sqrt5)$ không phân nhánh. Do đó $j = 1$. Phần tử còn thiếu là $\frac{1 + \sqrt5}2$. Biệt thức của $x^3 - 12$ có định giá $4$, và trường có số mũ $2$. Do đó ta lại có $j = 1$. Phần tử còn thiếu là $\frac12\sqrt[3]{12}^{\,2}$. Định giá của nó là $\frac43 - 1 = \frac13$.
:::

::: solution exr:ldif-conductors
1. Nhóm $G^v$ chỉ thay đổi tại các điểm nhảy trên, và ngay tại điểm nhảy nó vẫn là nhóm lớn hơn. Do đó $v(\chi)$ là một điểm nhảy hoặc là $-1$. Các điểm nhảy của một mở rộng abel là số nguyên theo @thm:lrmg-hasse-arf.
2. Cấp của $G^v$ là $p^2$ khi $-1 < v \leq v_1$ và là $p$ khi $v_1 < v \leq v_2$. Do đó
$$ d(L/K) = p^2v_K(\mathfrak{D}_{L/K}) = (p^2 - 1)(v_1 + 1) + (p^2 - p)(v_2 - v_1) . $$
Trong $p^2$ đồng cấu, có một đồng cấu tầm thường. Có $p - 1$ đồng cấu không tầm thường nhưng có hạn chế tầm thường trên nhóm con cấp $p$, và chúng có $c(\chi) = v_1 + 1$. Còn lại $p^2 - p$ đồng cấu, và chúng có $c(\chi) = v_2 + 1$. Tổng là $(p - 1)(v_1 + 1) + (p^2 - p)(v_2 + 1)$. Nếu ta viết $v_2 + 1 = (v_1 + 1) + (v_2 - v_1)$ thì tổng này bằng số ở trên.
3. Theo phần 1 của @prop:ldif-rules, $v_K(\mathfrak{d}_{L/K}) = f \cdot d(L/K) = \lvert G \rvert \cdot v_K(\mathfrak{D}_{L/K})$. Do đó, theo @eq:ldif-upper,
$$ v_K(\mathfrak{d}_{L/K}) = \int_{-1}^\infty \Bigl( \lvert G \rvert - \frac{\lvert G \rvert}{\lvert G^v \rvert} \Bigr) dv . $$
Số $\lvert G/G^v \rvert$ bằng số các $\chi \in \hat G$ tầm thường trên $G^v$. Do đó hàm dưới dấu tích phân là số các $\chi$ không tầm thường trên $G^v$. Khi $v > -1$, đây là các $\chi \neq 1$ với $v \leq v(\chi)$. Mỗi $\chi$ như vậy đóng góp $v(\chi) + 1 = c(\chi)$ vào tích phân.
4. Nhóm này có cấp $6$, với $\lvert G^0 \rvert = 6$ và $\lvert G^1 \rvert = 3$. Đồng cấu $\chi$ tầm thường có $c = 0$. Trong các đồng cấu không tầm thường, có một $\chi$ tầm thường trên $G^1$, với $v(\chi) = 0$ và $c(\chi) = 1$. Bốn đồng cấu còn lại có $v(\chi) = 1$ và $c(\chi) = 2$. Tổng là $1 + 8 = 9$.
:::

::: solution exr:ldif-compute-cubic
Một đa thức bậc ba trên $\mathbb{Z}$ có hệ số cao nhất 1 là bất khả quy trên $\mathbb{Q}$ nếu không có ước nào của $d$ là nghiệm. Trong $198$ đa thức có $159$ đa thức bất khả quy. Với $132$ đa thức trong số đó, $\operatorname{disc}h = d_E$, và $\mathbb{Z}[x]/(h)$ là vành các số nguyên. Với $27$ đa thức còn lại, thương $\operatorname{disc}h/d_E$ là một bình phương $j^2$ với $j$ là chỉ số. Chỉ số này bằng $2$ với $21$ đa thức, bằng $3$ với $4$ đa thức, và mỗi giá trị $4$ và $5$ xuất hiện một lần.

Có $114$ biệt thức khác nhau. Các biệt thức với $\lvert d_E \rvert \leq 100$ là
$$ -23, \quad -31, \quad -44, \quad 49, \quad -59, \quad -76, \quad 81, \quad -83, \quad -87 . $$
Tất cả đều đồng dư với $0$ hoặc $1$ modulo $4$, đúng như định lý Stickelberger khẳng định. Các bình phương $49$ và $81$ ứng với các trường cyclic, nằm trong $\mathbb{Q}(\zeta_7)$ và $\mathbb{Q}(\zeta_9)$.
:::

::: solution exr:ldif-lean-gaussian
```lean
import Mathlib.RingTheory.DedekindDomain.Different
import Mathlib.NumberTheory.NumberField.Basic
import Mathlib.Tactic.LinearCombination

open Polynomial NumberField

theorem two_mem_different (L : Type*) [Field L] [NumberField L] (x : 𝓞 L)
    (hx : Algebra.adjoin ℚ {(x : L)} = ⊤) (hm : minpoly ℤ x = X ^ 2 + 1) :
    (2 : 𝓞 L) ∈ differentIdeal ℤ (𝓞 L) := by
  have h := aeval_derivative_mem_differentIdeal ℤ ℚ L x hx
  have hr : x ^ 2 + 1 = 0 := by
    have := minpoly.aeval ℤ x
    rw [hm] at this
    simpa using this
  have hd : derivative (X ^ 2 + 1 : ℤ[X]) = X + X := by simp [two_mul]
  rw [hm, hd, map_add, aeval_X, ← two_mul] at h
  have h3 := Ideal.mul_mem_left _ (-x) h
  have h4 : -x * (2 * x) = 2 := by linear_combination (-2) * hr
  rwa [h4] at h3
```

Đạo hàm của $X^2 + 1$ là $2X$, nên định lý của Mathlib cho biết $2x$ thuộc iđêan sai phân. Một iđêan chứa mọi bội của các phần tử của nó, và $-x \cdot 2x = 2$ vì $x^2 = -1$.
:::
