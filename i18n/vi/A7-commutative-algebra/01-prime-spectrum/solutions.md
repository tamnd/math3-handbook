---
title: "Lời giải"
source: content/A7-commutative-algebra/01-prime-spectrum/solutions.md
source_hash: "f22c73ac"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prsp-opening
1. Vì $60 = 2^2 \cdot 3 \cdot 5$, nó triệt tiêu tại $(2)$, $(3)$ và $(5)$. Giá trị của nó tại $(7)$ là $60 \bmod 7 = 4 \in \mathbb{F}_7$.
2. Theo môđun $13$, $x^2 + 1$ có các nghiệm $5$ và $8$, vì $25 = 26 - 1$ và $64 = 65 - 1$. Các điểm là $(13, x - 5)$ và $(13, x - 8)$.
3. Có. $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$ là một trường, nên $(x^2 + 1)$ là một điểm đóng với trường thặng dư $\mathbb{C}$. Trong $\mathbb{C}[x]$, $x^2 + 1 = (x - i)(x + i)$, nên iđêan này không nguyên tố và không phải là một điểm.
:::

::: answer chk:prsp-radical
1. Vì $100 = 2^2 \cdot 5^2$, các iđêan nguyên tố là $(2)$ và $(5)$, và căn lũy linh là $(10)$. Phần tử $10$ khác không và $10^2 = 0$.
2. $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$ là một trường, nên $(x^2 + 1)$ là nguyên tố và do đó là iđêan căn. Iđêan $(x^2 - 2x + 1) = ((x - 1)^2)$ không phải iđêan căn: nó chứa $(x - 1)^2$ nhưng không chứa $x - 1$. Căn của nó là $(x - 1)$.
3. Nếu $f^n = 0$, thì $f^n \in \mathfrak{p}$, nên $f \in \mathfrak{p}$ vì $\mathfrak{p}$ là nguyên tố.
:::

::: answer chk:prsp-zariski
1. $V(x^2 - 1) = \{(x - 1), (x + 1)\}$, và $D(x^2 - 1)$ là $\operatorname{Spec}\mathbb{C}[x]$ bỏ đi hai điểm này.
2. Cả hai đều không. Một tập mở khác rỗng là vô hạn, nên $\{(0)\}$ không mở. Phần bù của tập các iđêan nguyên tố khác không là $\{(0)\}$, tập này không đóng.
3. Một iđêan nguyên tố chứa $f^2$ đúng khi nó chứa $f$.
4. $(5, x - 2) \cap \mathbb{Z} = (5)$ và $(x^2 + 1) \cap \mathbb{Z} = (0)$.
:::

::: answer chk:prsp-correspondence
1. Theo @thm:prsp-correspondence, bao đóng là $V(x - y)$, tập các iđêan nguyên tố chứa $x - y$. Nó chứa $(x - 1, y - 1)$, vì $x - y = (x - 1) - (y - 1)$.
2. Iđêan $I(\{(2), (5)\}) = (2) \cap (5) = (10)$.
3. Vì $30 = 2 \cdot 3 \cdot 5$, vành này là $\mathbb{F}_2 \times \mathbb{F}_3 \times \mathbb{F}_5$, với $2^3 = 8$ phần tử lũy đẳng: $0, 1, 6, 10, 15, 16, 21, 25$. Phổ có ba điểm đóng và rời rạc, nên cả $8$ tập con đều vừa mở vừa đóng.
:::

::: answer chk:prsp-irreducible
1. Không. Nó là hợp của các điểm đóng $\{(2)\}$ và $\{(3)\}$, và đây là các thành phần của nó.
2. Căn của $(x^2 y, x y^3)$ là $(xy)$, nên các iđêan nguyên tố tối tiểu là $(x)$ và $(y)$.
3. Điểm tổng quát là $(y - x^2)$, iđêan này nguyên tố vì $\mathbb{C}[x, y]/(y - x^2) \cong \mathbb{C}[x]$. Một điểm đóng trên nó là $(x - 1, y - 1)$.
:::

::: answer chk:prsp-noetherian
1. Vì $x^2 y - y = y(x - 1)(x + 1)$, các thành phần là $V(y)$, $V(x - 1)$ và $V(x + 1)$. Trong đặc số $2$, $x - 1 = x + 1$, và chỉ có hai thành phần.
2. Vì $360 = 2^3 \cdot 3^2 \cdot 5$, các iđêan nguyên tố tối tiểu là $(2)$, $(3)$ và $(5)$. Giao của chúng là $(30)$, và $30^3 = 0$ trong $\mathbb{Z}/360$, nên đó là căn lũy linh.
3. Có. Một không gian hữu hạn có hữu hạn tập đóng, nên mọi xích giảm các tập đóng đều dừng.
:::

::: answer chk:prsp-dimension
1. Mọi iđêan nguyên tố của $\mathbb{Z}/n$ đều tối đại, nên $\dim\mathbb{Z}/n = 0$. Phổ của $\mathbb{Z} \times \mathbb{Z}$ là hai bản sao của $\operatorname{Spec}\mathbb{Z}$ đặt cạnh nhau, nên $\dim(\mathbb{Z} \times \mathbb{Z}) = 1$.
2. Xích $(0) \subsetneq (3) \subsetneq (3, x^2 + 1)$ kết thúc ở đó, nên độ cao ít nhất là $2$. Theo @prop:prsp-dim-zx nó nhiều nhất là $2$, nên nó bằng $2$.
3. $(0) \subsetneq (xy - z) \subsetneq (x, z) \subsetneq (x, y, z)$. Ở đây $(xy - z)$ nguyên tố vì vành thương là $k[x, y]$, và $xy - z \in (x, z)$.
:::

::: solution exr:prsp-primes-zn
Theo @alg:prsp-primes-zn, các iđêan nguyên tố của $\mathbb{Z}/12$ là $(2)$ và $(3)$, và của $\mathbb{Z}/30$ là $(2)$, $(3)$ và $(5)$. Mỗi vành thương là một trường, nên tất cả đều tối đại. Trong $\mathbb{Z}/12$, phần tử $7$ có giá trị $1 \in \mathbb{F}_2$ và $1 \in \mathbb{F}_3$. Trong $\mathbb{Z}/30$ nó có các giá trị $1 \in \mathbb{F}_2$, $1 \in \mathbb{F}_3$ và $2 \in \mathbb{F}_5$.
:::

::: solution exr:prsp-nilradical-examples
Vì $72 = 2^3 \cdot 3^2$, căn lũy linh của $\mathbb{Z}/72$ là $(6)$, gồm $12$ phần tử $0, 6, 12, \dots, 66$. Thật vậy $6^3 = 216 = 3 \cdot 72$.

Trong $k[x]$, $x^3 - x^2 = x^2(x - 1)$. Các iđêan nguyên tố của $k[x]$ chứa nó là $(x)$ và $(x - 1)$, nên vành thương có hai iđêan nguyên tố $(\bar{x})$ và $(\bar{x} - 1)$. Căn lũy linh là giao của chúng, tức là ảnh của $(x^2 - x)$. Thật vậy $(x^2 - x)^2$ là một bội của $x^2(x - 1)$.
:::

::: solution exr:prsp-field-product
Iđêan nguyên tố duy nhất của một trường là $(0)$, nên $\operatorname{Spec} k$ là một điểm, và điểm đó đóng. Theo @eq:prsp-spec-product, các iđêan nguyên tố của $k \times k$ là $k \times 0$ và $0 \times k$. Cả hai đều tối đại, nên cả hai điểm đều đóng. Phần bù của mỗi điểm là điểm còn lại, nên mỗi điểm cũng mở, và tôpô là rời rạc.
:::

::: solution exr:prsp-spec-z-topology
Các tập đóng của $\operatorname{Spec}\mathbb{Z}$ là $V(0)$, toàn bộ không gian, và các tập hữu hạn $V(n)$ gồm các ước nguyên tố của $n \neq 0$.

1. $(0) \in V(I)$ đúng khi $I = 0$. Vậy mọi tập mở khác rỗng đều chứa $(0)$, và hai tập như vậy giao nhau tại đó.
2. Nếu $V(n)$ chứa vô hạn iđêan nguyên tố, thì $n$ có vô hạn ước nguyên tố, nên $n = 0$. Vậy tập đóng duy nhất chứa tập đã cho là toàn bộ không gian.
3. Các tập đóng của tập con này là các tập con hữu hạn của nó và chính nó, tức là tôpô đối hữu hạn. Nó tựa compact: trong một phủ mở, một thành viên khác rỗng chỉ bỏ sót hữu hạn điểm, và hữu hạn thành viên nữa phủ các điểm đó. Hai tập mở khác rỗng là đối hữu hạn trong một tập vô hạn, nên chúng giao nhau, và không có hai điểm nào có các tập mở rời nhau bao quanh chúng.
:::

::: solution exr:prsp-closed-sets
1. Mọi iđêan nguyên tố đều chứa $0$, và không iđêan nguyên tố nào chứa $1$.
2. Một iđêan nguyên tố $\mathfrak{p}$ chứa $\sum_j I_j$ đúng khi nó chứa mọi $I_j$, vì tổng là iđêan nhỏ nhất chứa tất cả chúng.
3. Vì $II' \subseteq I \cap I' \subseteq I$ và tương tự với $I'$, quy tắc 4 cho $V(I) \cup V(I') \subseteq V(I \cap I') \subseteq V(II')$. Chiều ngược lại là lập luận sau @prop:prsp-closed-sets.
4. Nếu $I \subseteq I' \subseteq \mathfrak{p}$, thì $I \subseteq \mathfrak{p}$.
:::

::: solution exr:prsp-idempotents
Vì $e(1 - e) = 0$, mọi iđêan nguyên tố chứa đúng một trong hai phần tử $e$ và $1 - e$, nên $V(1 - e) = D(e)$ vừa mở vừa đóng.

1. Phần tử $u = e(1 - e')$ thỏa mãn $u^2 = e^2(1 - e')^2 = u$. Cho $\mathfrak{p}$ là một iđêan nguyên tố. Nếu $\mathfrak{p} \in D(e) = D(e')$, thì $e' \notin \mathfrak{p}$, nên $1 - e' \in \mathfrak{p}$ và $u \in \mathfrak{p}$. Ngược lại thì $e \in \mathfrak{p}$ và lại có $u \in \mathfrak{p}$. Theo @thm:prsp-nilradical, $u$ lũy linh, và $u = u^n = 0$. Vậy $e = ee'$. Theo tính đối xứng $e' = e'e$, nên $e = e'$.
2. Cho $W = V(J)$ vừa mở vừa đóng, với phần bù $V(I)$. Khi đó $V(I + J) = V(I) \cap V(J) = \emptyset$, nên $I + J$ không nằm trong iđêan tối đại nào, và $I + J = A$ (A4, @prop:rquo-maximal-exists). Ngoài ra $V(IJ) = V(I) \cup V(J)$ là toàn bộ không gian, nên $IJ$ nằm trong mọi iđêan nguyên tố, và $IJ \subseteq \operatorname{nil}(A)$.
3. Vì $ab \in IJ$, nó lũy linh. Một iđêan nguyên tố chứa $a^n$ và $b^n$ thì chứa $a$ và $b$, do đó chứa $a + b = 1$. Vậy $(a^n) + (b^n) = A$. Tích của chúng là $((ab)^n) = 0$, nên theo định lý phần dư Trung Hoa (A4, @thm:rcrt-crt), ánh xạ $A \to A/(a^n) \times A/(b^n)$ là một đẳng cấu. Cho $e$ là phần tử ứng với $(0, 1)$. Khi đó $e^2 = e$, $e \in (a^n) \subseteq I$ và $1 - e \in (b^n) \subseteq J$. Nếu $\mathfrak{p} \in V(J)$, thì $1 - e \in J \subseteq \mathfrak{p}$. Nếu $1 - e \in \mathfrak{p}$, thì $e \notin \mathfrak{p}$, nên $I \not\subseteq \mathfrak{p}$ và $\mathfrak{p} \in V(J)$. Vậy $V(1 - e) = W$.

Các bước 1 và 3 cho tính đơn ánh và tính toàn ánh. Các tập $\emptyset$ và $\operatorname{Spec} A$ đến từ $e = 0$ và $e = 1$, hai phần tử này khác nhau khi $A \neq 0$. Vậy đây là các tập vừa mở vừa đóng duy nhất đúng khi $0$ và $1$ là các phần tử lũy đẳng duy nhất.
:::

::: solution exr:prsp-dual-numbers
Các iđêan nguyên tố của $k[x]$ chứa $x^2$ là các iđêan chứa $x$, nên $\operatorname{Spec} k[x]/(x^2)$ chỉ gồm một điểm $(\bar{x})$. $\operatorname{Spec} k$ cũng vậy, và hai không gian một điểm thì đồng phôi. Hai vành khác nhau, vì chỉ một trong hai có phần tử lũy linh khác không.

Với một vành $A$, @prop:prsp-functorial biến $\operatorname{Spec} A/\operatorname{nil}(A)$ đồng phôi lên $V(\operatorname{nil}(A))$. Theo @thm:prsp-nilradical, mọi iđêan nguyên tố đều chứa $\operatorname{nil}(A)$, nên tập đóng này là toàn bộ $\operatorname{Spec} A$.
:::

::: solution exr:prsp-real-line
1. Ảnh của $\operatorname{ev}_z$ là $\mathbb{R}$ nếu $z$ thực, và là $\mathbb{C}$ trong trường hợp còn lại, vì $1$ và $z$ sinh ra $\mathbb{C}$. Dù thế nào nó cũng là một trường, nên hạt nhân là tối đại. Với $z$ thực, hạt nhân là $(x - z)$. Với $z \notin \mathbb{R}$, đa thức $(x - z)(x - \bar{z}) = x^2 - 2\operatorname{Re}(z)\,x + \lvert z \rvert^2$ có hệ số thực và nằm trong hạt nhân. Nó không có nghiệm thực, nên nó bất khả quy và sinh ra một iđêan tối đại, chính là hạt nhân.
2. Một điểm đóng là một iđêan tối đại $(p)$ với $p$ bất khả quy, vì $\mathbb{R}[x]$ là một miền iđêan chính. Theo định lý cơ bản của đại số, $p$ có một nghiệm $z \in \mathbb{C}$. Khi đó $(p) \subseteq \ker\operatorname{ev}_z$, và hạt nhân là iđêan thực sự, nên chúng bằng nhau.
3. Với $f \in \mathbb{R}[x]$, $f(\bar{z}) = \overline{f(z)}$, nên $\operatorname{ev}_z$ và $\operatorname{ev}_{\bar{z}}$ có cùng hạt nhân. Ngược lại, nếu các hạt nhân trùng nhau, phần tử sinh ở phần 1 triệt tiêu tại $w$. Các nghiệm duy nhất của nó là $z$ và $\bar{z}$.
:::

::: solution exr:prsp-nil-polynomial
Căn lũy linh của $A[x]$ là một iđêan, và mỗi số hạng $a_i x^i$ với $a_i$ lũy linh đều lũy linh. Vậy mọi đa thức có các hệ số lũy linh đều lũy linh.

Ngược lại, cho $f \in A[x]$ lũy linh, và cho $\mathfrak{p}$ là một iđêan nguyên tố của $A$. Ảnh của $f$ trong $(A/\mathfrak{p})[x]$ là lũy linh. Vành này là một miền nguyên, nên ảnh đó bằng $0$, và mọi hệ số của $f$ đều nằm trong $\mathfrak{p}$. Điều này đúng với mọi $\mathfrak{p}$, nên theo @thm:prsp-nilradical mọi hệ số đều lũy linh.
:::

::: solution exr:prsp-basic-open
1. $D(f) \subseteq D(g)$ đúng khi $V(g) \subseteq V(f)$, tức là khi mọi iđêan nguyên tố chứa $g$ đều chứa $f$. Theo @cor:prsp-radical-primes, điều này nói rằng $f \in \operatorname{rad}((g))$.
2. Các tập mở cơ bản tạo thành một cơ sở, nên chỉ cần xét một phủ $D(f) \subseteq \bigcup_j D(g_j)$ bằng các tập mở cơ bản. Cho $J$ là iđêan sinh bởi các $g_j$. Khi đó $V(J) \subseteq V(f)$, nên $f \in \operatorname{rad}(J)$ theo @cor:prsp-radical-primes. Vậy $f^n = \sum_{j \in F} a_j g_j$ với một tập hữu hạn $F$. Như trong phần 1, $D(f) \subseteq \bigcup_{j \in F} D(g_j)$.
:::

::: solution exr:prsp-correspondence
Phần 2. Tập $V(I(Y))$ là đóng. Nó chứa $Y$, vì mỗi $\mathfrak{p} \in Y$ chứa $I(Y)$. Cho $V(J)$ là một tập đóng chứa $Y$. Khi đó $J \subseteq \mathfrak{p}$ với mọi $\mathfrak{p} \in Y$, nên $J \subseteq I(Y)$ và $V(I(Y)) \subseteq V(J)$. Vậy $V(I(Y))$ là tập đóng nhỏ nhất chứa $Y$.

Phần 3. Iđêan $I(Y)$ là iđêan căn, theo nhận xét sau @eq:prsp-ideal-of-set. Với một iđêan căn $I$, phần 1 cho $I(V(I)) = \operatorname{rad}(I) = I$. Với một tập đóng $Y$, phần 2 cho $V(I(Y)) = \overline{Y} = Y$. Vậy hai ánh xạ là nghịch đảo của nhau. Cả hai đều đảo ngược bao hàm, theo quy tắc 4 của @prop:prsp-closed-sets và nhận xét sau @eq:prsp-ideal-of-set.
:::

::: solution exr:prsp-dim-zx
1. Mọi phần tử khác không của $P$ đều có bậc dương, vì $P \cap \mathbb{Z} = 0$. Cho $f \in P$ là một phần tử khác không có bậc nhỏ nhất $d \ge 1$. Viết $f = c f_0$ với $c$ là nội dung và $f_0$ nguyên bản (A4, @def:pring-primitive). Vì $c \notin P$, ta có $f_0 \in P$, nên ta có thể lấy $f$ nguyên bản. Nếu $f = gh$, một nhân tử nằm trong $P$, chẳng hạn $g$. Khi đó $\deg g \ge d$, nên $h$ là một hằng số chia hết nội dung $1$, và $h = \pm 1$. Vậy $f$ bất khả quy. Bây giờ cho $g \in P$. Chia trong $\mathbb{Q}[x]$: $g = qf + r$ với $\deg r < d$. Với một số nguyên khác không $m$ sao cho $mq, mr \in \mathbb{Z}[x]$, phần tử $mr = mg - (mq)f \in P$ có bậc nhỏ hơn $d$, nên $r = 0$. Viết $q = (a/b)q_0$ với $q_0$ nguyên bản, $b > 0$ và $\gcd(a, b) = 1$. Khi đó $bg = a q_0 f$. Theo bổ đề Gauss (A4, @thm:pring-gauss-lemma), $q_0 f$ nguyên bản. Vế phải có nội dung $\lvert a \rvert$, và $b$ chia hết nó, nên $b = 1$ và $P = (f)$.
2. Cho $P' \supsetneq (f)$ là nguyên tố, và lấy $g \in P'$ với $g \notin (f)$. Lập luận của phần 1 cho thấy $f$ không chia hết $g$ trong $\mathbb{Q}[x]$. Vì $f$ bất khả quy trong $\mathbb{Q}[x]$ (A4, @prop:pring-irreducible-over-fraction-field), $f$ và $g$ không có nhân tử chung ở đó. Vậy $uf + vg = 1$ với các $u, v \in \mathbb{Q}[x]$ nào đó. Nhân với một số nguyên khác không $d$ khử các mẫu số của $u$ và $v$. Khi đó $d \in P'$, nên $P' \cap \mathbb{Z}$ là một iđêan nguyên tố khác không $(p)$.
3. Các iđêan nguyên tố chứa $p$ tương ứng với các iđêan nguyên tố của $\mathbb{Z}[x]/(p) \cong \mathbb{F}_p[x]$. Đó là $(0)$ và các iđêan $(\bar{g})$ với $\bar{g}$ monic và bất khả quy. Nghịch ảnh ngược của chúng là $(p)$ và $(p, g)$ với một phần tử nâng monic $g$.
4. Với một iđêan nguyên tố $P$, $P \cap \mathbb{Z}$ là $0$ hoặc $(p)$. Các phần 1 và 3 cho bốn loại. Cùng với các phần 1 và 2, chứng minh của @prop:prsp-dim-zx cho thấy $\dim\mathbb{Z}[x] = 2$.
:::

::: solution exr:prsp-reduced-dim-zero
1. Tập $S = \{s f^n : s \notin \mathfrak{p}, n \ge 0\}$ đóng với phép nhân và chứa $1$. Giả sử $0 \notin S$. Chứng minh của @thm:prsp-nilradical, với $S$ thay cho các lũy thừa của $f$, cho một iđêan nguyên tố $\mathfrak{q}$ với $\mathfrak{q} \cap S = \emptyset$. Vì $A \setminus \mathfrak{p} \subseteq S$, ta có $\mathfrak{q} \subseteq \mathfrak{p}$, và $f \in \mathfrak{p} \setminus \mathfrak{q}$. Xích có độ dài $1$ này mâu thuẫn với $\dim A = 0$. Vậy $s f^n = 0$ với một $s \notin \mathfrak{p}$ nào đó, và $n \ge 1$ vì $s \neq 0$. Khi đó $(sf)^n = s^{n - 1} \cdot s f^n = 0$. Vì $A$ rút gọn, $sf = 0$.
2. Cho $\mathfrak{p} \in V(f)$, và lấy $s$ như trong phần 1. Khi đó $\mathfrak{p} \in D(s)$. Với mọi $\mathfrak{q} \in D(s)$, $sf = 0 \in \mathfrak{q}$ và $s \notin \mathfrak{q}$, nên $f \in \mathfrak{q}$. Vậy $D(s) \subseteq V(f)$, và $V(f)$ là mở. Vậy $D(f)$ là đóng.
3. Theo @prop:prsp-idempotents, $D(f) = V(1 - e) = D(e)$ với một phần tử lũy đẳng $e$. Theo @exr:prsp-basic-open, $e = e^n \in (f)$ với một $n$ nào đó, và $f^m = ae$ với các $m$ và $a$ nào đó. Khi đó $(f(1 - e))^m = ae(1 - e)^m = 0$, nên $f(1 - e) = 0$ và $f = fe \in (e)$. Vậy $(f) = (e)$.
:::

::: solution exr:prsp-localization-image
1. Cho $Q$ là một iđêan nguyên tố của $\mathbb{Z}_{(p)}$. Mỗi mẫu số $b$ là khả nghịch, nên $a/b \in Q$ đúng khi $a \in Q$. Vậy $Q$ được sinh bởi $Q \cap \mathbb{Z}$, một iđêan nguyên tố của $\mathbb{Z}$. Một số nguyên tố $q \neq p$ là khả nghịch trong $\mathbb{Z}_{(p)}$, nên $Q \cap \mathbb{Z}$ là $0$ hoặc $(p)$, và $Q$ là $(0)$ hoặc $p\mathbb{Z}_{(p)}$. Cả hai đều nguyên tố, vì $\mathbb{Z}_{(p)} \subseteq \mathbb{Q}$ là một miền nguyên và mọi phần tử nằm ngoài $p\mathbb{Z}_{(p)}$ đều khả nghịch.
2. Ánh xạ gửi $Q$ đến $Q \cap \mathbb{Z}$. Vậy $(0) \mapsto (0)$, và $p\mathbb{Z}_{(p)} \mapsto (p)$, vì $p \mid ab$ và $p \nmid b$ cho $p \mid a$.
3. Tập này chứa $(0)$, mà bao đóng của nó là toàn bộ không gian, nên tập không đóng. Phần bù của nó vô hạn và không chứa $(0)$, nên phần bù cũng không đóng, và tập không mở.
:::

::: solution exr:prsp-hochster
Không gian này tựa compact theo @prop:prsp-quasi-compact, và $T_0$ theo Mục 1.8.

Mỗi $D(f)$ tựa compact theo @exr:prsp-basic-open, và các tập này tạo thành một cơ sở. Một tập mở tựa compact là một hợp của các tập mở cơ bản, nên nó là một hợp hữu hạn $D(f_1) \cup \dots \cup D(f_m)$. Với hai tập như vậy, theo @eq:prsp-basic-meet,
$$ \Bigl(\bigcup_i D(f_i)\Bigr) \cap \Bigl(\bigcup_j D(g_j)\Bigr) = \bigcup_{i, j} D(f_i g_j) , $$
là một hợp hữu hạn các tập tựa compact, do đó tựa compact. Các điểm tổng quát tồn tại và duy nhất theo @thm:prsp-irreducible.
:::

::: solution exr:prsp-krull-transfinite
Sắp thứ tự tốt $A$ thành $(a_\alpha)_{\alpha < \kappa}$ với một số thứ tự $\kappa$. Đặt $I_0 = I$. Đặt $I_{\alpha + 1} = I_\alpha + (a_\alpha)$ nếu iđêan này là thực sự, và $I_{\alpha + 1} = I_\alpha$ trong trường hợp còn lại. Với một số thứ tự giới hạn $\lambda$, đặt $I_\lambda = \bigcup_{\alpha < \lambda} I_\alpha$. Theo quy nạp, mỗi $I_\alpha$ là một iđêan thực sự. Tại một giới hạn, nó là hợp của một xích các iđêan không chứa $1$. Vậy $M = I_\kappa$ là một iđêan thực sự chứa $I$.

Cho $a \notin M$, chẳng hạn $a = a_\alpha$. Khi đó $a_\alpha \notin I_{\alpha + 1}$, nên $I_\alpha + (a_\alpha) = A$ theo cách xây dựng. Vì $I_\alpha \subseteq M$, ta có $M + (a) = A$. Vậy không có iđêan thực sự nào lớn thực sự hơn $M$, và $M$ là tối đại.
:::

::: solution exr:prsp-compute-65
Một iđêan nguyên tố $P$ chứa $65$ giao $\mathbb{Z}$ theo $(5)$ hoặc $(13)$. Vậy $P$ nằm trong thớ trên $5$ hoặc trên $13$ và chứa $x^2 + 1$. Chương trình gọi `PrimesZn(65)`, rồi chạy `FibreZx` (@alg:prsp-fibre-zx) trên $x^2 + 1$ với mỗi số nguyên tố, như phép kiểm thử `TestCompute65` làm. Nó in ra các nhân tử $x + 2$ và $x + 3$ với $p = 5$, và $x + 5$ và $x + 8$ với $p = 13$. Vậy các điểm là $(5, x + 2)$, $(5, x + 3)$, $(13, x + 5)$ và $(13, x + 8)$. Mỗi vành thương là $\mathbb{F}_5$ hoặc $\mathbb{F}_{13}$, nên cả bốn đều tối đại. Theo định lý phần dư Trung Hoa, $\mathbb{Z}[x]/(65, x^2 + 1) \cong \mathbb{F}_5 \times \mathbb{F}_5 \times \mathbb{F}_{13} \times \mathbb{F}_{13}$.
:::

::: solution exr:prsp-lean
```lean
import Mathlib

example (R : Type*) [CommRing R] :
    nilradical R = sInf {J : Ideal R | J.IsPrime} := by
  exact nilradical_eq_sInf R
```

Hạng thức `nilradical_eq_sInf R` chính là @thm:prsp-nilradical trong Mathlib.
:::
