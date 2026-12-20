---
title: Lời giải
source: content/A6-modules/12-jacobson-radical/solutions.md
source_hash: "fce4321c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jrad-radical
1. Các iđêan tối đại là $(2)$ và $(3)$, nên $J(\mathbb{Z}/12) = (2) \cap (3) = (6) = \{0, 6\}$.
2. Đặt $x = -12$. Khi đó $x^2 = 144 = 0$ trong $\mathbb{Z}/72$, nên $(1 - x)^{-1} = 1 + x = -11 = 61$. Kiểm tra: $13 \cdot 61 = 793 = 11 \cdot 72 + 1$.
3. Lấy $r = 1$. Khi đó $1 - r \cdot 3 = -2$ không phải là phần tử khả nghịch của $\mathbb{Z}$.
:::

::: answer chk:jrad-examples
1. Các iđêan tối đại là $(3)$ và $(5)$, nên $J = (15)$. Khi đó $15^2 = 225 = 5 \cdot 45$, nên $J^2 = 0$ và $m = 2$.
2. $J$ là tập các ma trận tam giác trên ngặt, có số chiều $3$, và $J^2 = kE_{13}$, có số chiều $1$.
3. Ở đây $10 = 5 \cdot 2$, nên $q = 5$, $m = 2$ và $J = (g^2 - 1)$. Theo @prop:jrad-group-algebra có năm tầng $J^i/J^{i+1}$, mỗi tầng có số chiều $2$, và $\dim J = 8$.
:::

::: answer chk:jrad-nakayama
1. Có. $J(\mathbb{Z}/9) = (3)$, và theo môđulô $3$ các ảnh là $(0, 1)$ và $(1, 0)$, một cơ sở của $\mathbb{F}_3^2$. Theo @cor:jrad-lift-generators chúng sinh ra môđun.
2. Không. Vành là vành địa phương với $\mathfrak{m} = 3\mathbb{Z}_{(3)}$, và $R/\mathfrak{m}R = \mathbb{F}_3$ có số chiều $1$. Vậy các tập sinh tối tiểu có một phần tử, chẳng hạn $\{2\}$, vì $2$ là phần tử khả nghịch.
3. $x^3 = x \cdot x^2$, nên iđêan là $(x^2)$, và $\{x^2\}$ là một tập sinh tối tiểu.
:::

::: answer chk:jrad-artinian
1. $J = (6)$, $J^2 = (36)$ và $6^3 = 216 = 3 \cdot 72$, nên $k = 3$. Các môđun đơn là $\mathbb{Z}/2$ và $\mathbb{Z}/3$, mỗi môđun ứng với một iđêan tối đại.
2. $L_1$ là ánh xạ đồng nhất, có vết $3 = 0$. $L_g$ và $L_{g^2}$ hoán vị cơ sở $1, g, g^2$ mà không có điểm bất động nào, nên vết của chúng bằng $0$. Do đó mỗi $\operatorname{tr}(L_{ax})$ bằng $0$, trong khi $J$ có số chiều $2$. Phần 2 không đúng, vì $\operatorname{char} k = 3$.
:::

::: answer chk:jrad-hopkins
1. $R/J = \mathbb{Z}/6$ có độ dài $2$, $J/J^2 = (6)/(36)$ có $6$ phần tử và độ dài $2$, và $J^2 = \{0, 36\}$ có độ dài $1$. Vậy $\ell = 5$, số nhân tử nguyên tố của $72 = 2^3 \cdot 3^2$.
2. Các tầng có số chiều $2, 2, 2$, và các môđun đơn có số chiều $1$, vì $R/J \cong \mathbb{F}_3[C_2] \cong \mathbb{F}_3 \times \mathbb{F}_3$. Vậy độ dài là $6$.
3. Không. Nó không phải là môđun Noether (@prop:flen-prufer), mà một môđun có độ dài hữu hạn thì là môđun Noether.
:::

::: answer chk:jrad-idempotents
1. Ở đây $n = 3^2 - 3 = 6$ và $n^2 = 0$ trong $\mathbb{Z}/36$, nên một bước là đủ: $3 \cdot 9 - 2 \cdot 27 = -27 = 9$. Kiểm tra: $81 = 9$ và $9 \equiv 3 \pmod 6$.
2. $a^2 = E_{11} + E_{12}$, nên $a$ là một phần tử lũy đẳng. $T_2(k)a = k(E_{11} + E_{12})$, khác với $kE_{11} = T_2(k)E_{11}$. Chúng đẳng cấu: $y \mapsto ya$ và $z \mapsto zE_{11}$ là hai ánh xạ ngược của nhau, vì $aE_{11} = E_{11}$ và $E_{11}a = a$.
3. Đó là $9\mathbb{Z}/72 \cong \mathbb{Z}/8$, có đỉnh $\mathbb{Z}/2$, và $64\mathbb{Z}/72 = 8\mathbb{Z}/72 \cong \mathbb{Z}/9$, có đỉnh $\mathbb{Z}/3$.
:::

## Bài tập

::: solution exr:jrad-z360
1. $360 = 2^3 \cdot 3^2 \cdot 5$, nên các iđêan tối đại là $(2)$, $(3)$, $(5)$ và $J = (30)$, có $360/30 = 12$ phần tử. $J^2 = (900) = (180) \neq 0$, vì $\gcd(900, 360) = 180$. $30^3 = 27000 = 75 \cdot 360$, nên $J^3 = 0$ và $m = 3$.
2. $R/J \cong \mathbb{Z}/30 \cong \mathbb{F}_2 \times \mathbb{F}_3 \times \mathbb{F}_5$, theo @thm:rcrt-crt.
:::

::: solution exr:jrad-kx3
1. Iđêan tối đại duy nhất là $(x)$, nên $J = (x)$, $J^2 = (x^2)$ và $J^3 = 0$.
2. $x^3 - x = x(x - 1)(x + 1)$. Nếu $\operatorname{char} k \neq 2$, ba nghiệm khác nhau, nên $R \cong k^3$ theo @thm:rcrt-crt và $J = 0$. Nếu $\operatorname{char} k = 2$, thì $x^3 - x = x(x + 1)^2$, các iđêan tối đại là $(x)$ và $(x + 1)$, và $J = (x^2 + x)$. Khi đó $J^2 = (x^2(x + 1)^2) = 0$, và $R/J \cong k \times k$.
:::

::: solution exr:jrad-one-minus
1. $x^2 = 3E_{13}$ và $x^3 = 0$, nên
$$ (1 - x)^{-1} = 1 + x + x^2 = \begin{bmatrix} 1 & 1 & 5 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{bmatrix} . $$
Hàng thứ nhất của $(1 - x)(1 + x + x^2)$ là $(1, 1 - 1, 5 - 3 - 2) = (1, 0, 0)$, hàng thứ hai là $(0, 1, 3 - 3) = (0, 1, 0)$, và hàng thứ ba là $(0, 0, 1)$.
2. $u + x = u(1 + u^{-1}x)$. Vì $u^{-1}$ và $x$ giao hoán, $(u^{-1}x)^m = u^{-m}x^m = 0$ với $m$ đủ lớn. Theo @prop:jrad-unit-criterion, $1 + u^{-1}x$ là phần tử khả nghịch, và do đó $u + x$ cũng vậy.
3. $u + x = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ có định thức $0$. Ở đây $ux = -E_{22}$ và $xu = -E_{11}$, nên $u$ và $x$ không giao hoán.
:::

::: solution exr:jrad-which
Với $\mathbb{Q}[x]$: nếu $f \in J$, thì $1 + xf$ là phần tử khả nghịch theo điều kiện 4 của @thm:jrad-characterizations với $r = -x$. Các phần tử khả nghịch là các hằng số khác không, nên $xf$ là hằng số và $f = 0$. Lập luận tương tự đúng trong $\mathbb{Z}[x]$, với các phần tử khả nghịch là $\pm 1$. Vậy cả hai căn đều bằng $0$. Trong $k[[x]] \times k$ các iđêan tối đại là $(x) \times k$ và $k[[x]] \times 0$, nên $J = (x) \times 0$. $M_2(\mathbb{F}_2)$ là vành đơn theo @thm:artw-matrix-simple, và $J \neq R$, nên $J = 0$.
:::

::: solution exr:jrad-product
1. Một môđun đơn trên $R \times S$ bị triệt tiêu bởi $0 \times S$ hoặc bởi $R \times 0$, vì $(1, 0)$ và $(0, 1)$ là các lũy đẳng tâm có tổng bằng $1$. Vậy các môđun đơn là các $R$-môđun đơn và các $S$-môđun đơn, và theo điều kiện 2 của @thm:jrad-characterizations, $J(R \times S) = J(R) \times J(S)$.
2. $J(\mathbb{Z}/8) = (2)$ và $J(\mathbb{Z}/9) = (3)$. Các cặp trong $(2) \times (3)$ ứng với các lớp môđulô $72$ chia hết cho $2$ và cho $3$, nên $J(\mathbb{Z}/72) = (6)$.
:::

::: solution exr:jrad-matrix
1. Cho $A \in M_n(J(R))$. Phần tử ở góc $1 - a_{11}$ của $1 - A$ là phần tử khả nghịch, nên các phép biến đổi hàng và cột đưa $1 - A$ về một ma trận khối với góc $1 - a_{11}$ và khối dưới $1 - A'$. Các phần tử của $A'$ là $a_{ij} + a_{i1}(1 - a_{11})^{-1}a_{1j}$, nằm trong $J(R)$. Theo quy nạp $1 - A$ là phần tử khả nghịch. Với mỗi $Y$, $YA \in M_n(J(R))$, nên $1 - YA$ là phần tử khả nghịch và $A \in J(M_n(R))$. Ngược lại, cho $X \in J(M_n(R))$, và cho $x = x_{ij}$ là một phần tử của nó. Khi đó $xE_{11} = E_{1i}XE_{j1}$ nằm trong iđêan $J(M_n(R))$. Với $r \in R$, $1 - (rE_{11})(xE_{11}) = \operatorname{diag}(1 - rx, 1, \dots, 1)$ là phần tử khả nghịch. Nghịch đảo của nó có phần tử ở góc $v$ với $v(1 - rx) = (1 - rx)v = 1$. Vậy $x \in J(R)$.
2. $J(M_2(\mathbb{Z}/4)) = M_2(2\mathbb{Z}/4)$ và $J(M_2(k[[x]])) = M_2(xk[[x]])$.
:::

::: solution exr:jrad-semilocal-fractions
1. $a/b$ là phần tử khả nghịch khi và chỉ khi $\gcd(a, 6) = 1$. Vậy các phần tử không khả nghịch là $2R \cup 3R$. Cho $I$ là một iđêan với $a \in I \setminus 2R$ và $a' \in I \setminus 3R$. Nếu $I$ là iđêan thực sự, thì $a \in 3R$ và $a' \in 2R$. Khi quy về một mẫu số lẻ chung, $a + a'$ có tử số nguyên tố cùng nhau với $6$, nên $a + a' \in I$ là phần tử khả nghịch. Do đó một iđêan thực sự nằm trong $2R$ hoặc trong $3R$. Các iđêan này là tối đại, vì $R/2R \cong \mathbb{Z}/2$ và $R/3R \cong \mathbb{Z}/3$. Do đó $J(R) = 2R \cap 3R = 6R$. Ánh xạ $\mathbb{Z} \to R/6R$ là toàn ánh, vì $b$ khả nghịch môđulô $6$, với hạt nhân $6\mathbb{Z}$, nên $R/J(R) \cong \mathbb{Z}/6$.
2. $2$ và $3$ không khả nghịch, trong khi $2 + 3 = 5$ khả nghịch. Vậy các phần tử không khả nghịch không tạo thành một iđêan. $J(\mathbb{Z}) = 0$, trong khi $J(R) \cap \mathbb{Z} = 6\mathbb{Z}$, nên căn của một vành con không nhất thiết là $J(R) \cap \mathbb{Z}$.
:::

::: solution exr:jrad-kxy
1. $\mathfrak{m}/\mathfrak{m}^2$ có cơ sở $x$, $y$ trên $k$, nên theo @prop:jrad-minimal-generators mọi tập sinh tối tiểu có $2$ phần tử. Một iđêan chính sẽ có một phần tử sinh.
2. $x + y^2 \equiv x$ và $y + x^3 \equiv y$ môđulô $\mathfrak{m}^2$, nên ảnh của chúng tạo thành một cơ sở. Theo @cor:jrad-lift-generators chúng sinh ra $\mathfrak{m}$.
3. Tập đó không tối tiểu, vì $x$ và $y$ đã sinh ra rồi. Mỗi hai phần tử trong $x$, $y$, $x + y$ có ảnh độc lập trong $\mathfrak{m}/\mathfrak{m}^2$, nên cả ba tập con có hai phần tử đều sinh ra $\mathfrak{m}$.
:::

::: solution exr:jrad-nakayama-fails
1. Cho $J^k = 0$. Nếu $JM = M$, thì $J^2 M = J(JM) = JM = M$, và theo quy nạp $J^i M = M$ với mỗi $i \geq 1$. Vậy $M = J^k M = 0$. Nếu $R$ là vành Artin trái, thì $J$ lũy linh theo @thm:jrad-artinian-nilpotent.
2. Cho $\mathfrak{m}$ là một iđêan trái tối đại, và $M = R/\mathfrak{m}$, là môđun đơn và được sinh bởi một phần tử. $IM$ là một môđun con, nên nó bằng $0$ hoặc $M$. Nó không bằng $M$, vì $M \neq 0$. Vậy $I \subseteq \operatorname{Ann}(M) \subseteq \mathfrak{m}$. Vì $\mathfrak{m}$ tùy ý, $I \subseteq J(R)$.
:::

::: solution exr:jrad-lift-z
1. Với $5$: $n = 20$ và $n^2 = 0$ trong $\mathbb{Z}/100$, nên một bước cho $3 \cdot 25 - 2 \cdot 125 = -175 = 25$. Với $6$: $3 \cdot 36 - 2 \cdot 216 = -324 = 76$. Khi đó $25 \cdot 76 = 1900 = 0$ và $25 + 76 = 1$. Vì $25 \equiv 1 \pmod 4$ và $25 \equiv 0 \pmod{25}$, phần tử nâng $25$ là phần tử đơn vị của $\mathbb{Z}/4$, và $76$ là phần tử đơn vị của $\mathbb{Z}/25$.
2. $n = 20$, $n^2 = 400 \neq 0$ và $n^4 = 0$ trong $\mathbb{Z}/1000$, nên cần nhiều nhất hai bước. Đó là $5 \mapsto -175 = 825$ và $825 \mapsto 3 \cdot 625 - 2 \cdot 625 = 625$, vì $825^2 = 825^3 = 625$. Bước thứ nhất chưa đủ: $825^2 - 825 = 800$.
:::

::: solution exr:jrad-klein
1. $R' \cong \mathbb{F}_2[a, b]/(a^2, b^2)$, vì $a^2 = 1 + g^2 = 0$ và $b^2 = 0$. Cho $\mathfrak{m}$ là bao tuyến tính của $a$, $b$, $ab$. Khi đó $\mathfrak{m}^2 = \mathbb{F}_2 ab$ và $\mathfrak{m}^3 = 0$, nên $\mathfrak{m} \subseteq J(R')$ theo @prop:jrad-nil-in-radical. Ngoài ra $R'/\mathfrak{m} \cong \mathbb{F}_2$ là một trường, nên $\mathfrak{m}$ là tối đại, $J(R') = \mathfrak{m}$, và $R'$ là vành địa phương.
2. $R \cong \mathbb{F}_2[s]/(s^4)$ với $s = g + 1$, và các iđêan của nó là các $(s^i)$ với $0 \leq i \leq 4$. Tức là $5$ iđêan. Trong $R'$, một phần tử khác không $x = \alpha a + \beta b + \gamma ab$ có $ax = \beta ab$ và $bx = \alpha ab$, nên mỗi iđêan khác không chứa $ab$. Các iđêan là $0$, $\mathbb{F}_2 ab$, ba iđêan $\mathbb{F}_2 v + \mathbb{F}_2 ab$ ứng với các đường thẳng $\mathbb{F}_2 v$ của $\mathfrak{m}/\mathfrak{m}^2 \cong \mathbb{F}_2^2$, rồi $\mathfrak{m}$ và $R'$. Tức là $7$ iđêan, nên $R \not\cong R'$.
:::

::: solution exr:jrad-commutative-artinian
1. $J = J(R)$ lũy linh (@thm:jrad-artinian-nilpotent), và $R/J \cong k_1 \times \dots \times k_r$ với các trường $k_i$ (@thm:jrad-semisimple-quotient, @thm:artw-commutative). Theo @prop:jrad-lift-orthogonal các phần tử đơn vị của các $k_i$ nâng lên thành một hệ đầy đủ các lũy đẳng trực giao $e_i$, và $R \cong Re_1 \times \dots \times Re_r$. Một iđêan tối đại của $Re_i$ là iđêan nguyên tố, nên nó chứa iđêan lũy linh $Je_i$. Vì $Re_i/Je_i \cong k_i$ là một trường, $Je_i$ là iđêan tối đại duy nhất, và $Re_i$ là vành địa phương.
2. Các iđêan tối đại là $(x)$ và $(x - 1)$, nên $J = (x^2 - x)$ và $x$ là một phần tử lũy đẳng môđulô $J$. Ở đây $n = x^2 - x$ có $n^2 = x^2(x - 1)^2 = 0$, nên một bước là đủ. Vì $x^3 = x^2$ trong $R$, bước đó cho $e = 3x^2 - 2x^3 = x^2$. Khi đó $e \equiv 0 \pmod{x^2}$ và $e \equiv 1 \pmod{x - 1}$, nên $R \cong R(1 - e) \times Re \cong k[x]/(x^2) \times k$.
:::

::: solution exr:jrad-lift-conjugate
1. Đặt $d = e - f$. Khi đó $d^2 = e - 2ef + f$ và $d^3 = d^2 d = e - f = d$. Vậy $d(1 - d^2) = 0$. Vì $d \in N$ lũy linh, $1 - d^2$ là phần tử khả nghịch, và $d = 0$.
2. $u = 1 - bE_{12}$ có nghịch đảo $1 + bE_{12}$, và $uE_{11}u^{-1} = E_{11}(1 + bE_{12}) = E_{11} + bE_{12}$, vì $E_{12}E_{11} = 0$.
3. $eu = ef = uf$, vì $e(1 - e) = 0$ và $(1 - f)f = 0$. Môđulô $J(R)$, $u \equiv e^2 + (1 - e)^2 = 1$, nên $u$ là phần tử khả nghịch theo @prop:jrad-unit-criterion. Khi đó $y \mapsto yu$ biến $Re$ thành $Rf$, vì $yeu = yuf$, với ánh xạ ngược $z \mapsto zu^{-1}$, vì $fu^{-1} = u^{-1}e$.
:::

::: solution exr:jrad-triangular-ring
1. Cho $I$ là tập đang xét, và $\pi : T_2(R) \to R \times R$ là ánh xạ lên đường chéo, một đồng cấu vành. Khi đó $I = \pi^{-1}(J(R) \times J(R))$ là một iđêan. Với $X \in I$, $1 - X$ là ma trận tam giác trên với các phần tử đường chéo khả nghịch $u$, $v$, nên nó là phần tử khả nghịch, với nghịch đảo $\begin{bmatrix} u^{-1} & -u^{-1}wv^{-1} \\ 0 & v^{-1} \end{bmatrix}$, trong đó $w$ là phần tử ở góc của $1 - X$. Vì $I$ là một iđêan, $YX \in I$ với mỗi $Y$, nên $1 - YX$ là phần tử khả nghịch. Vậy $I \subseteq J(T_2(R))$ theo điều kiện 4 của @thm:jrad-characterizations. Ngược lại $\pi$ là toàn ánh, nên nó biến $J(T_2(R))$ vào $J(R \times R) = J(R) \times J(R)$, theo @prop:jrad-quotient và @exr:jrad-product.
2. $J(T_2(\mathbb{Z})) = \mathbb{Z}E_{12}$, vì $J(\mathbb{Z}) = 0$. $J(T_2(\mathbb{Z}/4))$ là tập các ma trận có đường chéo trong $2\mathbb{Z}/4$. Tích của $\begin{bmatrix} 2a & b \\ 0 & 2c \end{bmatrix}$ và $\begin{bmatrix} 2a' & b' \\ 0 & 2c' \end{bmatrix}$ là $2(ab' + bc')E_{12}$, nên $J^2 = (2\mathbb{Z}/4)E_{12} \neq 0$. Khi đó $J^3 = J^2 J = 0$, nên $m = 3$.
:::

::: solution exr:jrad-jacobson1945
1. Cả $(x \circ y) \circ z$ và $x \circ (y \circ z)$ đều bằng $x + y + z - xy - xz - yz + xyz$, và $x \circ 0 = 0 \circ x = x$. Ngoài ra $(1 - x)(1 - y) = 1 - x - y + xy = 1 - x \circ y$.
2. $y \circ x = 0$ khi và chỉ khi $(1 - y)(1 - x) = 1$. Vậy $x$ tựa chính quy trái khi và chỉ khi $1 - x$ có nghịch đảo trái, và nghịch đảo đó là $1 - y$. Theo điều kiện 3 của @thm:jrad-characterizations, $J(R)$ là một iđêan trái gồm các phần tử tựa chính quy trái. Nếu $L$ là một iđêan trái như vậy và $x \in L$, thì mỗi $rx \in L$, nên $1 - rx$ có nghịch đảo trái, và $x \in J(R)$.
3. $y \circ x = 0$ nghĩa là $y(x - 1) = x$. Vì $\gcd(x, x - 1) = 1$, điều này đòi hỏi $x - 1 = \pm 1$, nên $x \in \{0, 2\}$, với $y = x$. Một iđêan khác không của $2\mathbb{Z}$ là một nhóm $2m\mathbb{Z}$, nhóm này vô hạn, nên iđêan lớn nhất nằm trong $\{0, 2\}$ là $0$.
:::

::: solution exr:jrad-hopkins1939
1. Mọi tích đều bằng $0$, nên mỗi nhóm con là một iđêan trái. Theo @prop:flen-prufer các iđêan trái thỏa mãn điều kiện dây chuyền giảm nhưng không thỏa mãn điều kiện dây chuyền tăng. Nếu $e$ là một phần tử đơn vị $1$, thì $a = ea = 0$ với mỗi $a$.
2. $R'$ có tính kết hợp, vì cả hai tích của ba phần tử đều có dạng $(mnl, \ \dots)$ với thành phần thứ hai là $mnc + mlb + nla$. Phần tử đơn vị là $(1, 0)$. $N = 0 \times \mathbb{Z}(p^\infty)$ có $(m, a)(0, b) = (0, mb)$ và $N^2 = 0$. Mỗi nhóm con của $\mathbb{Z}(p^\infty)$ đóng với phép lấy bội, nên $0 \times H_0 \subset 0 \times H_1 \subset \cdots$ là một dây chuyền iđêan trái không dừng. Các iđêan trái $2^j\mathbb{Z} \times \mathbb{Z}(p^\infty)$ tạo thành một dây chuyền đi xuống không bao giờ dừng.
3. Theo @thm:jrad-hopkins-levitzki, $R$ là vành Noether trái. Nếu mỗi nhóm con của $I$ là một iđêan trái, thì các nhóm $H_k$ trong $I$ sẽ cho một dây chuyền tăng các iđêan trái không dừng.
:::

::: solution exr:jrad-compute
1. Trên $\mathbb{F}_2$, với $n = 1, \dots, 12$: $[1]$, $[1, 1]$, $[3]$, $[1, 1, 1, 1]$, $[5]$, $[3, 3]$, $[7]$, tám số $1$, $[9]$, $[5, 5]$, $[11]$, $[3, 3, 3, 3]$. Trên $\mathbb{F}_3$, với $n = 1, \dots, 7$: $[1]$, $[2]$, $[1, 1, 1]$, $[4]$, $[5]$, $[2, 2, 2]$, $[7]$. Trên $\mathbb{F}_5$, với $n = 1, \dots, 5$: $[1]$, $[2]$, $[3]$, $[4]$, năm số $1$. Mỗi danh sách có $q$ phần tử bằng $m$, đúng như @prop:jrad-group-algebra khẳng định.
2. Hai tầng nghĩa là $q = 2$, nên $n \equiv 2 \pmod 4$: $n = 2, 6, 10$.
3. $[1, 2, 1]$ cho $\mathbb{F}_2[C_2 \times C_2]$, $[4]$ cho $\mathbb{F}_3[C_2 \times C_2]$, $[5, 1]$ cho $\mathbb{F}_2[S_3]$ và $[2, 2, 2]$ cho $\mathbb{F}_3[S_3]$. Danh sách $[4]$ nghĩa là $J = 0$, vì $3$ không chia hết $4$.
:::

::: solution exr:jrad-lean
Mathlib có kết quả này dưới tên `IsNilpotent.isUnit_one_sub`, cho mọi vành.

```lean
example {R : Type*} [Ring R] {x : R} (hx : IsNilpotent x) : IsUnit (1 - x) :=
  hx.isUnit_one_sub
```
:::
