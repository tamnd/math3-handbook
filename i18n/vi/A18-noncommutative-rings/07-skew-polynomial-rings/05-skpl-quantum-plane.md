---
title: "Mặt phẳng lượng tử"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/05-skpl-quantum-plane.md
source_hash: "2da39e9e"
translator: agent
reviewed_by: ""
---

Mặt phẳng lượng tử có một quy tắc duy nhất $y x = q x y$. Tâm của nó là $k$ khi $q$ không là căn của đơn vị, và tâm lớn khi $q$ là một căn của đơn vị. Hình xuyến lượng tử cho thấy cùng sự phân chia này đối với tính đơn.

## Vành và cơ sở của nó

Trong mục này, $k$ là một trường và $q \in k$ với $q \neq 0$. Phần tử $q$ là một căn của đơn vị nếu $q^l = 1$ với một số nguyên $l \geq 1$ nào đó. Số $l$ nhỏ nhất như vậy là cấp của $q$ trong nhóm $k^\times$ các phần tử khả nghịch của $k$, và ta gọi nó là cấp của $q$.

::: definition def:skpl-quantum-plane (Mặt phẳng lượng tử) {lean="none: Mathlib has no quantum plane"}
Cho $k$ là một trường và $q \in k$ với $q \neq 0$. Cho $\sigma$ là tự đẳng cấu của $k[x]$ trên $k$ với $\sigma(x) = q x$, nên $\sigma(f)(x) = f(q x)$. **Mặt phẳng lượng tử** là $k_q[x, y] = k[x][y; \sigma]$.
:::

Vậy $y f(x) = f(q x) \, y$, và nói riêng $y x = q x y$. Nghịch đảo của $\sigma$ là $f(x) \mapsto f(q^{-1} x)$. Các phần tử $x^i y^j$ với $i, j \geq 0$ tạo thành một cơ sở của $k_q[x, y]$ trên $k$, vì các $y^j$ tạo thành một cơ sở trên $k[x]$. Bằng quy nạp, $y^b x^a = q^{ab} x^a y^b$, và do đó
$$ (x^a y^b)(x^c y^d) = q^{bc} \, x^{a+c} y^{b+d} . $$ {#eq:skpl-plane-product}
@fig:skpl-lattice biểu diễn một số mũ như vậy của $q$ bằng số các ô vuông. Theo @prop:skpl-domain, vành $k_q[x, y]$ là một miền, và theo @thm:skpl-hilbert, nó là Noether trái và Noether phải. Với $q = 1$, nó là vành đa thức $k[x, y]$.

Mặt phẳng lượng tử là $k\langle x, y \rangle / (y x - q x y)$. Thật vậy, có một đồng cấu toàn ánh từ đại số tự do lên $k_q[x, y]$, và đồng cấu này biến $y x - q x y$ thành $0$. Trong vành thương, mỗi từ là một bội của một $x^i y^j$ nào đó, nhờ các bước $y x \to q x y$, và ảnh của các $x^i y^j$ này độc lập tuyến tính. Vậy ánh xạ từ vành thương là một đẳng cấu.

## Tâm

::: proposition prop:skpl-centre (Tâm của mặt phẳng lượng tử) {lean="none: Mathlib has no quantum plane"}
Cho $k$ là một trường, $q \in k$ với $q \neq 0$, và cho $Z$ là tâm của $k_q[x, y]$.

1. Nếu $q$ không là căn của đơn vị, thì $Z = k$.
2. Nếu $q$ có cấp $l$, thì $Z = k[x^l, y^l]$, đại số con sinh bởi $x^l$ và $y^l$. Nó là một vành đa thức theo $x^l$ và $y^l$.
:::

::: proof
Một phần tử giao hoán với mọi phần tử của $k_q[x, y]$ khi và chỉ khi nó giao hoán với $x$ và $y$, vì $k$ thuộc tâm và $x, y$ sinh ra vành. Cho $f = \sum c_{ij} x^i y^j$. Theo @eq:skpl-plane-product,
$$ x f - f x = \sum c_{ij} (1 - q^j) \, x^{i+1} y^j , \qquad y f - f y = \sum c_{ij} (q^i - 1) \, x^i y^{j+1} . $$
Các đơn thức ở vế phải là các phần tử cơ sở phân biệt. Vậy $f \in Z$ khi và chỉ khi $c_{ij} = 0$ với mọi $(i, j)$ mà $q^i \neq 1$ hoặc $q^j \neq 1$. Do đó $Z$ là không gian sinh bởi các $x^i y^j$ với $q^i = q^j = 1$.

1. Nếu $q$ không là căn của đơn vị, thì $q^i = 1$ chỉ với $i = 0$, nên $Z = k$.
2. Nếu $q$ có cấp $l$, thì $q^i = 1$ khi và chỉ khi $l$ chia hết $i$. Vậy $Z$ là không gian sinh bởi các $x^{l a} y^{l b} = (x^l)^a (y^l)^b$. Đây là các phần tử cơ sở phân biệt, nên chúng độc lập tuyến tính, và $Z$ là một vành đa thức theo $x^l$ và $y^l$.
:::

Với $l = 1$, tức là $q = 1$, công thức cho $Z = k[x, y]$, toàn bộ vành. Trường hợp này bao gồm cả $q = -1$ trong đặc số $2$. @fig:skpl-centre vẽ các đơn thức thuộc tâm với $l = 3$.

::: figure fig:skpl-centre {fig=a18-skpl-centre width=0.7}
Các đơn thức $x^i y^j$ với $0 \leq i, j \leq 6$, cho $q$ có cấp $3$. Các điểm tô đặc là các đơn thức thuộc tâm.
:::

## Hình xuyến lượng tử

::: definition def:skpl-quantum-torus (Hình xuyến lượng tử) {lean="none: Mathlib has no quantum torus"}
Cho $k$ là một trường và $q \in k$ với $q \neq 0$. **Hình xuyến lượng tử** $k_q[x^{\pm 1}, y^{\pm 1}]$ là $k$-không gian vectơ có cơ sở $x^a y^b$, $a, b \in \mathbb{Z}$, với tích @eq:skpl-plane-product cho mọi $a, b, c, d \in \mathbb{Z}$.
:::

Tích này có tính kết hợp. Cả hai cách nhân $(x^a y^b)(x^c y^d)(x^m y^n)$ đều cho $q^{bc + bm + dm} x^{a+c+m} y^{b+d+n}$. Phần tử đơn vị là $x^0 y^0$, và mặt phẳng lượng tử là vành con được sinh tuyến tính bởi các $x^a y^b$ với $a, b \geq 0$. Phần tử $x^a y^b$ khả nghịch, với nghịch đảo $q^{ab} x^{-a} y^{-b}$. Phép liên hợp bởi $x$ và bởi $y$ nhân mỗi đơn thức với một lũy thừa của $q$:
$$ x \, (x^a y^b) \, x^{-1} = q^{-b} x^a y^b , \qquad y \, (x^a y^b) \, y^{-1} = q^{a} x^a y^b . $$ {#eq:skpl-torus-weights}
Với đẳng thức thứ nhất, $x \cdot x^a y^b = x^{a+1} y^b$, và $(x^{a+1} y^b) x^{-1} = q^{-b} x^a y^b$ theo @eq:skpl-plane-product. Đẳng thức thứ hai được chứng minh bằng cùng phép tính. @fig:skpl-torus vẽ các trọng số này.

::: figure fig:skpl-torus {fig=a18-skpl-torus width=0.8}
Phép liên hợp bởi $x$ nhân $x^a y^b$ với $q^{-b}$, trọng số của hàng chứa nó, và phép liên hợp bởi $y$ nhân $x^a y^b$ với $q^{a}$, trọng số của cột chứa nó.
:::

::: theorem thm:skpl-torus-simple (Tính đơn của hình xuyến lượng tử) {lean="none: Mathlib has no quantum torus"}
Cho $k$ là một trường và $q \in k$ với $q \neq 0$. Hình xuyến lượng tử $T = k_q[x^{\pm 1}, y^{\pm 1}]$ là một vành đơn khi và chỉ khi $q$ không là căn của đơn vị.
:::

::: proof
*Nếu $q$ không là căn của đơn vị.* Ta có $T \neq 0$. Cho $I \neq 0$ là một iđêan của $T$, và cho $f \in I$ là một phần tử khác không có ít số hạng nhất. Viết $f = \sum c_{ab} x^a y^b$, và cố định một số hạng với $c_{a_0 b_0} \neq 0$. Theo @eq:skpl-torus-weights,
$$ f - q^{b_0} \, x f x^{-1} = \sum c_{ab} \bigl( 1 - q^{b_0 - b} \bigr) x^a y^b \in I . $$
Số hạng ứng với $(a_0, b_0)$ bằng $0$, nên phần tử này có ít số hạng hơn $f$, và nó bằng $0$. Vậy $q^{b_0 - b} = 1$, và $b = b_0$, với mọi số hạng của $f$. Tương tự, $f - q^{-a_0} y f y^{-1} = \sum c_{ab} (1 - q^{a - a_0}) x^a y^b$ cho $a = a_0$. Vậy $f = c_{a_0 b_0} x^{a_0} y^{b_0}$ là một phần tử khả nghịch, và $I = T$.

*Nếu $q$ có cấp $l$.* Cho $z = 1 - x^l$. Phần tử này giao hoán với $x$, và $y x^l y^{-1} = q^l x^l = x^l$ theo @eq:skpl-torus-weights. Vậy $z$ giao hoán với $x$, $y$ và các nghịch đảo của chúng, nên $z$ thuộc tâm. Do đó $T z$ là một iđêan, và nó khác $0$ vì $z \neq 0$. Ta chỉ ra rằng $z$ không khả nghịch, từ đó $T z \neq T$.

Cho $e_0, \dots, e_{l-1}$ là cơ sở chuẩn của $k^l$, với các chỉ số lấy theo môđun $l$. Cho $X, Y \in M_l(k)$ tác động bởi $X e_i = q^{-i} e_i$ và $Y e_i = e_{i+1}$. Cả hai đều khả nghịch. Khi đó $Y X e_i = q^{-i} e_{i+1}$ và $q X Y e_i = q \cdot q^{-(i+1)} e_{i+1}$. Hai vế này bằng nhau, kể cả với $i = l - 1$, vì $q^{-l} = 1$. Vậy $Y X = q X Y$, tức là $Y X Y^{-1} = q X$. Phép liên hợp bởi $Y$ là một tự đẳng cấu vành, nên $Y X^c Y^{-1} = q^c X^c$ với $c \in \mathbb{Z}$. Áp dụng điều này $b$ lần, hoặc áp dụng nghịch đảo của nó, ta được $Y^b X^c = q^{bc} X^c Y^b$ với $b, c \in \mathbb{Z}$. Vậy ánh xạ tuyến tính $\varphi : T \to M_l(k)$ với $\varphi(x^a y^b) = X^a Y^b$ thỏa mãn
$$ \begin{aligned} \varphi(x^a y^b) \, \varphi(x^c y^d) &= X^a Y^b X^c Y^d = q^{bc} X^{a+c} Y^{b+d} \\ &= \varphi\bigl( (x^a y^b)(x^c y^d) \bigr) . \end{aligned} $$
Nó là một đồng cấu vành, với $\varphi(1) = 1$. Ngoài ra $X^l = 1$, vì $q^{-il} = 1$, nên $\varphi(z) = 0$. Nếu $z u = 1$ với một $u \in T$ nào đó, thì $0 = \varphi(z) \varphi(u) = 1$ trong $M_l(k)$. Điều này sai, vì $l \geq 1$. Vậy $z$ không khả nghịch.
:::

Các phần tử khả nghịch của $T$ là các phần tử $c x^a y^b$ với $c \neq 0$ (@exr:skpl-torus-units). Điều này cho một chứng minh thứ hai rằng $z$ không khả nghịch.

::: check chk:skpl-quantum-plane

1. Với $q = -1$ trong đặc số $\neq 2$, liệt kê các đơn thức $x^i y^j$ thuộc tâm với $i + j \leq 4$.
2. $x$ có khả nghịch trong mặt phẳng lượng tử không?
:::
