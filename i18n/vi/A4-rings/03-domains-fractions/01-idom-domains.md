---
title: Miền nguyên
source: content/A4-rings/03-domains-fractions/01-idom-domains.md
source_hash: "4a2ab58c"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}$, nếu $3a = 3b$ thì $a = b$: ta có thể giản ước nhân tử $3$. Trong $\mathbb{Z}/6$ ta không thể, vì $3 \cdot 1 = 3 \cdot 3 = 3 \cdot 5 = 3$. Lý do là ước của không: $3 \cdot 2 = 0$ trong $\mathbb{Z}/6$. Mục này đặt tên cho các vành trong đó luật giản ước đúng.

## Miền nguyên

::: definition def:idom-domain (Miền nguyên)
Một **miền nguyên** là một vành giao hoán $R$ với $1 \neq 0$ và không có ước của không. Tức là với mọi $a$ và $b$ trong $R$, nếu $ab = 0$ thì $a = 0$ hoặc $b = 0$.
:::

::: lean def:idom-domain
:::

Như Chương 2, ta thường nói gọn là miền. Điều kiện $1 \neq 0$ loại trừ vành không, cũng như số $1$ không phải là số nguyên tố. Một cách tương đương, theo @thm:rquo-prime-maximal, một vành giao hoán $R$ là một miền nguyên khi và chỉ khi iđêan $(0)$ của nó là một [[prime-ideal|iđêan nguyên tố]].

::: example ex:idom-domains (Các miền nguyên và các vành không phải miền nguyên)
1. Vành $\mathbb{Z}$ là một miền nguyên: tích của hai số nguyên khác không thì khác không.
2. Mọi trường $F$ đều là một miền nguyên. Nếu $ab = 0$ và $a \neq 0$ thì $b = a^{-1}ab = a^{-1}0 = 0$.
3. Một vành con của một miền nguyên là một miền nguyên. Một ước của không của vành con sẽ là một ước của không của vành lớn hơn. Vậy mọi vành con của một trường đều là một miền nguyên, chẳng hạn $\mathbb{Z}[i]$ trong $\mathbb{C}$ và $\mathbb{Z}[\sqrt 2]$ trong $\mathbb{R}$.
4. Vành $\mathbb{Z}/6$ không phải là một miền nguyên, vì $2 \cdot 3 = 0$. Vành $\mathbb{Z} \times \mathbb{Z}$ không phải là một miền nguyên, vì $(1, 0)(0, 1) = (0, 0)$.
5. Vành $C[0, 1]$ các hàm liên tục không phải là một miền nguyên. Cho $f$ bằng $0$ trên $[0, \tfrac12]$ và $g$ bằng $0$ trên $[\tfrac12, 1]$, với $f(1) = g(0) = 1$, cả hai tuyến tính từng khúc. Khi đó $fg = 0$.
6. Vành ma trận $M_2(\mathbb{R})$ không phải là một miền nguyên. Nó không giao hoán, và nó có các ước của không như $E_{12}E_{12} = 0$.
:::

Các vành đa thức cho một họ lớn các miền nguyên. Cho $R$ là một miền nguyên, và cho $f = a_m x^m + \dots + a_0$ và $g = b_n x^n + \dots + b_0$ là các đa thức khác không trong $R[x]$ với $a_m \neq 0$ và $b_n \neq 0$. Số hạng bậc cao nhất của $fg$ là $a_m b_n x^{m + n}$, và $a_m b_n \neq 0$. Vậy $fg \neq 0$, và
$$ \deg(fg) = \deg f + \deg g . $$
Vậy $R[x]$ là một miền nguyên khi $R$ là một miền nguyên. Nói riêng, $\mathbb{Z}[x]$ và $F[x]$ với một trường $F$ là các miền nguyên. Trên một vành có ước của không, quy tắc về bậc không còn đúng: trong $(\mathbb{Z}/4)[x]$, $(2x + 1)^2 = 4x^2 + 4x + 1 = 1$.

## Luật giản ước

::: proposition prop:idom-cancellation (Luật giản ước)
Cho $R$ là một vành giao hoán với $1 \neq 0$. Khi đó $R$ là một miền nguyên khi và chỉ khi luật giản ước đúng trong $R$: với mọi $a$, $b$ và $c$ trong $R$ với $c \neq 0$, nếu $ac = bc$ thì $a = b$.
:::

::: proof
Cho $R$ là một miền nguyên, và cho $ac = bc$ với $c \neq 0$. Khi đó $(a - b)c = 0$, nên $a - b = 0$, và $a = b$. Ngược lại, giả sử luật giản ước đúng, và cho $ab = 0$ với $a \neq 0$. Khi đó $ba = 0 \cdot a$, và giản ước $a$ cho $b = 0$.
:::

::: lean prop:idom-cancellation
:::

Nói cách khác, $R$ là một miền nguyên khi và chỉ khi ánh xạ $x \mapsto cx$ từ $R$ vào $R$ là đơn ánh với mỗi $c \neq 0$. @fig:idom-cancellation cho thấy ánh xạ này với $c = 3$ trong $\mathbb{Z}/6$ và trong $\mathbb{Z}/7$.

::: figure fig:idom-cancellation {fig=a4-idom-cancellation width=0.85}
Ánh xạ $x \mapsto 3x$, từ hàng trên xuống hàng dưới. Bên trái: trong $\mathbb{Z}/6$ ánh xạ là hai đối một. Các mũi tên từ $1$, $3$ và $5$ đều kết thúc tại $3$, nên không thể giản ước nhân tử $3$, và bốn phần tử ở dưới không nhận mũi tên nào. Bên phải: trong $\mathbb{Z}/7$ ánh xạ là một hoán vị.
:::

::: proposition prop:idom-zn-domain (Khi nào Z/n là một miền nguyên)
Cho $n \geq 2$. Vành $\mathbb{Z}/n$ là một miền nguyên khi và chỉ khi $n$ là số nguyên tố.
:::

::: proof
Nếu $n = ab$ với $1 < a, b < n$ thì $a \neq 0$ và $b \neq 0$ trong $\mathbb{Z}/n$, nhưng $ab = 0$. Vậy $\mathbb{Z}/n$ không phải là một miền nguyên. Cho $n = p$ là số nguyên tố, và cho $ab = 0$ trong $\mathbb{Z}/p$. Khi đó $p$ chia hết số nguyên $ab$, nên $p$ chia hết $a$ hoặc $b$ theo bổ đề Euclid (@thm:euclid-lemma). Vậy $a = 0$ hoặc $b = 0$ trong $\mathbb{Z}/p$.
:::

::: lean prop:idom-zn-domain
:::

Chương 2 đã chứng minh nhiều hơn: $\mathbb{Z}/p$ là một trường (@cor:rquo-zn-field). Định lý tiếp theo giải thích vì sao điều này phải đúng. Một miền nguyên hữu hạn không có chỗ cho các phần tử không có nghịch đảo.

::: theorem thm:idom-finite-domain-field (Một miền nguyên hữu hạn là một trường)
Mọi miền nguyên hữu hạn đều là một trường.
:::

::: proof
Cho $R$ là một miền nguyên hữu hạn, và cho $a \neq 0$ trong $R$. Ánh xạ $x \mapsto ax$ từ $R$ vào $R$ là đơn ánh theo @prop:idom-cancellation. Một đơn ánh từ một tập hữu hạn vào chính nó là toàn ánh. Vậy có một $x$ với $ax = 1$, và cũng có $xa = 1$, vì $R$ giao hoán. Vậy mọi phần tử khác không đều khả nghịch, và $R$ là một trường.
:::

::: lean thm:idom-finite-domain-field
:::

Đây là @exr:rng-finite-domain của Chương 1. Chứng minh không tìm ra nghịch đảo: nó chỉ cho thấy nghịch đảo tồn tại. Trong $\mathbb{Z}/7$ ánh xạ $x \mapsto 3x$ của @fig:idom-cancellation đi tới $1$ tại $x = 5$, nên $3^{-1} = 5$. Từ “hữu hạn” là cần thiết: $\mathbb{Z}$ và $F[x]$ là các miền nguyên vô hạn không phải là trường.

::: example ex:idom-finite-domains (Các miền nguyên hữu hạn)
1. Mọi vành con hữu hạn của một trường đều là một trường. Chẳng hạn, tập $\{0, 1, \alpha, 1 + \alpha\}$ với $\alpha^2 = \alpha + 1$ trong một trường có $1 + 1 = 0$ đóng với phép cộng và phép nhân, nên nó là một trường có bốn phần tử, trường $\mathbb{F}_4$ của @ex:rquo-f4.
2. Cho $P$ là một iđêan nguyên tố của một vành giao hoán hữu hạn $R$. Khi đó $R/P$ là một miền nguyên hữu hạn theo @thm:rquo-prime-maximal, nên nó là một trường, và $P$ tối đại. Vậy trong một vành giao hoán hữu hạn, các iđêan nguyên tố và các iđêan tối đại là như nhau.
3. Vành $\mathbb{Z}[i]/(3)$ có $9$ phần tử. Chương 2 đã đồng nhất nó với trường $\mathbb{F}_9$ (@ex:rquo-f9). @thm:idom-finite-domain-field cho một chứng minh thứ hai rằng nó là một trường, một khi ta biết rằng nó không có ước của không.
:::

## Nghiệm của đa thức

Trong một miền nguyên, một đa thức không có nhiều nghiệm hơn bậc của nó. Trong các vành khác nó có thể có nhiều hơn: trong $\mathbb{Z}/8$, đa thức $x^2 - 1$ có bốn nghiệm $1, 3, 5, 7$, vì $3^2 = 9$, $5^2 = 25$ và $7^2 = 49$ đều bằng $1$ modulo $8$.

::: proposition prop:idom-roots (Nghiệm trong một miền nguyên)
Cho $R$ là một miền nguyên, và cho $f \in R[x]$ là một đa thức khác không bậc $n$. Khi đó $f$ có nhiều nhất $n$ nghiệm trong $R$.
:::

::: proof
Trước hết, với mỗi $r$ trong $R$ có một $q$ trong $R[x]$ với $f(x) = (x - r)q(x) + f(r)$. Thật vậy, $f(x) - f(r)$ là tổng các số hạng $a_k(x^k - r^k)$, và $x^k - r^k = (x - r)(x^{k-1} + x^{k-2}r + \dots + r^{k-1})$. Ta chứng minh khẳng định bằng quy nạp theo $n$. Với $n = 0$, $f$ là một hằng số khác không, không có nghiệm. Cho $n \geq 1$, và cho $r$ là một nghiệm. Khi đó $f = (x - r)q$, và $\deg q = n - 1$ theo quy tắc về bậc. Nếu $s \neq r$ là một nghiệm khác thì $(s - r)q(s) = 0$ với $s - r \neq 0$, nên $q(s) = 0$. Theo giả thiết quy nạp $q$ có nhiều nhất $n - 1$ nghiệm, nên $f$ có nhiều nhất $n$ nghiệm.
:::

::: lean prop:idom-roots
:::

@sec:idom-frobenius dùng điều này để tìm các phần tử mà ánh xạ Frobenius giữ cố định.

::: check chk:idom-domains
1. Những vành nào sau đây là miền nguyên: $\mathbb{Z}/9$, $\mathbb{Z}/11$, $\mathbb{Z}[x]/(x^2)$ và $\mathbb{Q} \times \mathbb{Q}$?
2. Tìm $a$, $b$ và $c \neq 0$ trong $\mathbb{Z}/12$ với $ac = bc$ và $a \neq b$.
3. Dùng ánh xạ $x \mapsto 4x$ để tìm nghịch đảo của $4$ trong $\mathbb{Z}/11$.
4. Tìm các nghiệm của $x^2 + x$ trong $\mathbb{Z}/6$. Vì sao điều này không mâu thuẫn với @prop:idom-roots?
:::
