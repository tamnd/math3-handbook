---
title: "Đồ thị Paley"
source: content/D3-graph-theory/11-strongly-regular/04-srg-paley.md
source_hash: "d8c22a67"
translator: agent
reviewed_by: ""
---

Các đồ thị hội nghị của @def:srg-conference-graph có trị riêng vô tỉ, nên điều kiện nguyên không giới hạn chúng. Lý thuyết số cho một đồ thị như vậy với mỗi số nguyên tố $p$ có $p \equiv 1 \pmod 4$. Ta làm việc với các thặng dư $0, 1, \dots, p - 1$ modulo $p$ (@def:congruence). Một thặng dư khác 0 $x$ là một [số chính phương modulo p]{.idx} nếu $x \equiv y^2 \pmod p$ với một $y$ nào đó.

::: proposition prop:srg-squares-mod-p (Các số chính phương modulo một số nguyên tố)
Cho $p$ là một số nguyên tố lẻ. Khi đó:

1. đúng $(p - 1)/2$ trong $p - 1$ thặng dư khác 0 là số chính phương;
2. tích của hai số chính phương là số chính phương, tích của một số chính phương và một số không chính phương là số không chính phương, và tích của hai số không chính phương là số chính phương;
3. nếu $p \equiv 1 \pmod 4$, thì $-1$ là số chính phương.
:::

::: proof
1. Nếu $x^2 \equiv y^2$, thì $p$ chia hết $(x - y)(x + y)$, nên $x \equiv y$ hoặc $x \equiv -y$ theo @thm:euclid-lemma. Vì $p$ lẻ, $y \not\equiv -y$ với $y \not\equiv 0$. Vậy mỗi số chính phương có đúng hai căn bậc hai trong các thặng dư khác 0, và có $(p - 1)/2$ số chính phương.
2. Một tích các số chính phương là bình phương của tích các căn. Cho $q = y^2$ là một số chính phương khác 0, với $y'$ là nghịch đảo của $y$ (@prop:inverse-mod-n). Nếu $qt$ là một số chính phương $z^2$, thì $t = (y'z)^2$ là số chính phương. Vậy một số chính phương nhân với một số không chính phương là số không chính phương. Cố định một số không chính phương $t$. Ánh xạ $x \mapsto tx$ là đơn ánh, nên nó biến $(p - 1)/2$ số chính phương thành $(p - 1)/2$ số không chính phương. Vậy mọi số không chính phương có dạng $tq$ với $q$ là số chính phương, và $(tq)(tq') = t^2qq'$ là số chính phương.
3. Ghép mỗi $x$ trong $1, \dots, p - 1$ với $-x$. Khi đó $(p - 1)! \equiv (-1)^{(p - 1)/2}\, m^2$ với $m = ((p - 1)/2)!$. Số mũ $(p - 1)/2$ chẵn. Định lý Wilson (@exr:pc-wilson) cho $(p - 1)! \equiv -1$, nên $-1 \equiv m^2$.
:::

::: lean prop:srg-squares-mod-p
:::

Với $p = 13$ các số chính phương là $1, 4, 9, 3, 12, 10$, bình phương của $1, \dots, 6$. Với $p \equiv 3 \pmod 4$, $-1$ không phải là số chính phương (@exr:srg-minus-one).

::: definition def:srg-paley-graph (Đồ thị Paley)
Cho $p$ là một số nguyên tố với $p \equiv 1 \pmod 4$. **Đồ thị Paley** $P(p)$ có các thặng dư modulo $p$ làm các đỉnh, và $x$ và $y$ kề nhau khi $x - y$ là một số chính phương khác 0.
:::

::: lean def:srg-paley-graph
:::

Vì $-1$ là số chính phương, $y - x = (-1)(x - y)$ là số chính phương đúng khi $x - y$ là số chính phương, và quy tắc này đối xứng. Mỗi đỉnh có $(p - 1)/2$ đỉnh kề. Đồ thị $P(5)$ là $C_5$, vì các số chính phương modulo 5 là $1$ và $4$. @fig:srg-paley cho thấy $P(13)$.

::: figure fig:srg-paley {fig=d3-srg-paley width=0.85}
Đồ thị Paley $P(13)$. Mỗi đỉnh $x$ kề với $x \pm 1$, $x \pm 3$ và $x \pm 4$. (a) Hai đỉnh kề nhau 0 và 1 có $a = 2$ đỉnh kề chung là 4 và 10. (b) Hai đỉnh không kề nhau 0 và 2 có $c = 3$ đỉnh kề chung là 1, 3 và 12.
:::

::: proposition prop:srg-paley-self-complementary (Đồ thị Paley tự bù)
Cho $t$ là một số không chính phương modulo $p$. Ánh xạ $x \mapsto tx$ là một đẳng cấu từ $P(p)$ tới phần bù của nó.
:::

::: proof
Ánh xạ này là đơn ánh, vì $t$ có nghịch đảo. Với $x \ne y$, $tx - ty = t(x - y)$ là số không chính phương đúng khi $x - y$ là số chính phương, theo @prop:srg-squares-mod-p. Vậy các đỉnh kề nhau đi tới các đỉnh không kề nhau, và các đỉnh không kề nhau đi tới các đỉnh kề nhau.
:::

::: lean prop:srg-paley-self-complementary
:::

::: theorem thm:srg-paley (Đồ thị Paley là chính quy mạnh) {lean="none: needs quadratic character sums over ZMod p; the proof is long"}
Cho $p$ là một số nguyên tố với $p \equiv 1 \pmod 4$. Đồ thị Paley $P(p)$ là một đồ thị hội nghị, với các tham số
$$ \Big(p, \ \frac{p - 1}{2}, \ \frac{p - 5}{4}, \ \frac{p - 1}{4}\Big) . $$
:::

::: proof
Hai loại ánh xạ là tự đẳng cấu của $P(p)$: các phép tịnh tiến $x \mapsto x + b$, giữ nguyên mọi hiệu, và các ánh xạ $x \mapsto qx$ với $q$ là một số chính phương khác 0, nhân mỗi hiệu với một số chính phương. Cho $\{x, y\}$ là một cạnh. Phép tịnh tiến theo $-x$ biến nó thành $\{0, y - x\}$, và phép nhân với nghịch đảo của số chính phương $y - x$, cũng là một số chính phương, biến cạnh này thành $\{0, 1\}$. Một tự đẳng cấu giữ nguyên số đỉnh kề chung, nên mọi cặp kề nhau có số đỉnh kề chung bằng của $\{0, 1\}$. Cố định một số không chính phương $t$. Tương tự, mọi cặp không kề nhau đi tới $\{0, t\}$, vì thương của hai số không chính phương là số chính phương. Vậy $P(p)$ là chính quy mạnh, với $k = (p - 1)/2$ và một $a$ và $c$ nào đó.

Vì $p - 2k = 1$, @prop:srg-complement cho phần bù các tham số $(p, k, c - 1, a + 1)$. Theo @prop:srg-paley-self-complementary phần bù có cùng các tham số với $P(p)$, nên $c = a + 1$. @eq:srg-relation trở thành $k(k - a - 1) = kc$, nên $c = k - a - 1$. Khi đó $a + 1 = k - a - 1$, điều này cho $a = (k - 2)/2 = (p - 5)/4$ và $c = (p - 1)/4$.
:::

Với $p = 13$ đây là $(13, 6, 2, 3)$, như @fig:srg-paley cho thấy. Định nghĩa dùng được trên mọi trường hữu hạn có $q \equiv 1 \pmod 4$ phần tử. Với $q = 9$ nó cho đồ thị Paley $P(9)$ với các tham số $(9, 4, 1, 2)$, chính là đồ thị quân xe của bàn cờ $3 \times 3$. Chứng minh không đếm một tam giác nào. Tính đối xứng làm cho các số đếm không đổi, và ánh xạ tự bù xác định giá trị của chúng. Với $p \equiv 3 \pmod 4$ cùng quy tắc đó cho một giải đấu, với một cung từ $x$ tới $y$ khi $y - x$ là số chính phương (@exr:srg-paley-tournament).

::: check chk:srg-paley
1. Liệt kê các số chính phương modulo 17, và cho các tham số của $P(17)$.
2. Tìm một số không chính phương $t$ modulo 13, và kiểm tra rằng $x \mapsto tx$ biến cạnh $\{0, 1\}$ của $P(13)$ thành một cặp không phải là cạnh.
3. Chứng minh của @prop:srg-squares-mod-p cho số $m$ nào với $m^2 \equiv -1 \pmod{13}$?
:::
