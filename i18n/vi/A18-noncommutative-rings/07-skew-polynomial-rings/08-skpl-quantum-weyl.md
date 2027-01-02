---
title: "Đại số Weyl lượng tử"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/08-skpl-quantum-weyl.md
source_hash: "c73436b2"
translator: agent
reviewed_by: ""
---

Đại số Weyl lượng tử biến dạng quy tắc $\partial x - x \partial = 1$ thành $y x - q x y = 1$. Với $q \neq 0, 1$, nó có một phần tử chuẩn tắc sinh ra một iđêan thực sự, nên đại số này không là vành đơn.

## Vành

Cho $k$ là một trường và $q \in k$. Cho $\sigma$ là tự đồng cấu của $k[x]$ trên $k$ với $\sigma(x) = q x$. Với $q = 0$, nó biến $f$ thành hằng số $f(0)$. Cho $\delta : k[x] \to k[x]$ là ánh xạ $k$-tuyến tính với $\delta(1) = 0$ và $\delta(x^n) = [n]_q \, x^{n-1}$ với $n \geq 1$, trong đó $[n]_q = 1 + q + \dots + q^{n-1}$ như trong @sec:skpl-binomial. Với $q = 1$, đây là $d/dx$. Quy tắc @eq:skpl-twisted-leibniz đúng với $r = x^m$ và $u = x^n$, vì
$$ \sigma(x^m) \, \delta(x^n) + \delta(x^m) \, x^n = \bigl( q^m [n]_q + [m]_q \bigr) x^{m+n-1} = [m + n]_q \, x^{m+n-1} . $$
Với $m = 0$ hoặc $n = 0$, quy tắc đúng vì $\delta(1) = 0$. Cả hai vế của @eq:skpl-twisted-leibniz đều $k$-tuyến tính theo $r$ và theo $u$, nên $\delta$ là một $\sigma$-đạo hàm.

::: definition def:skpl-quantum-weyl-algebra (Đại số Weyl lượng tử) {lean="none: Mathlib has no quantum Weyl algebra"}
Cho $k$ là một trường và $q \in k$. **Đại số Weyl lượng tử** là $A_1^q(k) = k[x][y; \sigma, \delta]$, với $\sigma(x) = q x$ và $\delta$ như trên.
:::

Trong $A_1^q(k)$, ta có $y x = \sigma(x) y + \delta(x) = q x y + 1$, nên $y x - q x y = 1$. Các $x^i y^j$ tạo thành một cơ sở trên $k$. Với $q = 1$, vành này là $A_1(k)$ theo @ex:skpl-weyl, với $y = \partial$. Với $q \neq 0$, ánh xạ $\sigma$ là một tự đẳng cấu, và $A_1^q(k)$ là một miền Noether theo @prop:skpl-domain và @thm:skpl-hilbert.

## Một phần tử chuẩn tắc

Một phần tử $z$ của một vành $S$ là chuẩn tắc nếu $S z = z S$. Khi đó $S z$ là một iđêan hai phía.

::: proposition prop:skpl-quantum-weyl (Đại số Weyl lượng tử không đơn) {lean="none: Mathlib has no quantum Weyl algebra"}
Cho $k$ là một trường, $q \in k$ với $q \neq 0$ và $q \neq 1$, và cho $S = A_1^q(k)$. Cho $z = y x - x y$.

1. $z = 1 + (q - 1) x y$.
2. $y z = q z y$ và $z x = q x z$. Vậy $z$ là chuẩn tắc.
3. Iđêan $S z$ khác $0$ và khác $S$, và $S / S z \cong k[x, x^{-1}]$, trong đó lớp của $y$ được biến thành $\bigl( (1 - q) x \bigr)^{-1}$.

Vậy $S$ không là một vành đơn.
:::

::: proof

1. Từ $y x = q x y + 1$, ta được $y x - x y = (q - 1) x y + 1$.

2. Với $y x = q x y + 1$,
$$ \begin{aligned} z x &= x + (q - 1) \, x (y x) = x + (q - 1) x + q (q - 1) x^2 y \\ &= q x \bigl( 1 + (q - 1) x y \bigr) = q x z . \end{aligned} $$
Tương tự,
$$ \begin{aligned} y z &= y + (q - 1) (y x) y = y + (q - 1) y + q (q - 1) x y^2 \\ &= q \bigl( 1 + (q - 1) x y \bigr) y = q z y . \end{aligned} $$
Cho $F$ là tập các $s \in S$ với $s z \in z S$. Tập này đóng với phép cộng và phép nhân: nếu $s z = z s'$ và $t z = z t'$, thì $s t z = s z t' = z s' t'$. Nó chứa $k$, và nó chứa $x$ và $y$, vì $x z = z \, q^{-1} x$ và $y z = z \, q y$. Ở đây ta dùng $q \neq 0$. Vậy $F = S$ và $S z \subseteq z S$. Tương tự, $z x = q x z$ và $z y = q^{-1} y z$ cho $z S \subseteq S z$.

3. Cho $u = (1 - q)^{-1} x^{-1} \in k[x, x^{-1}]$; ở đây ta dùng $q \neq 1$. Ta áp dụng phần 2 của @prop:skpl-existence cho phép nhúng $\varphi : k[x] \to k[x, x^{-1}]$ và $u$. Vành $k[x]$ được sinh bởi $k$ và $x$, nên theo nhận xét sau @prop:skpl-existence, chỉ cần kiểm tra $u r = \sigma(r) u + \delta(r)$ với $r \in k$ và $r = x$. Với $r \in k$, cả hai vế đều bằng $r u$. Với $r = x$, ta có $\sigma(x) \, u + \delta(x) = q (1 - q)^{-1} + 1 = (1 - q)^{-1} = u x$. Vậy có một đồng cấu vành $\psi : S \to k[x, x^{-1}]$ với $\psi(x) = x$ và $\psi(y) = u$. Nó là toàn ánh, vì $x^{-1} = (1 - q) \psi(y)$. Ngoài ra $\psi(z) = 1 + (q - 1) x u = 1 - 1 = 0$, nên $S z \subseteq \ker \psi$.

Ngược lại, $x y \equiv (1 - q)^{-1}$ theo môđun $S z$, theo phần 1. Vì $S z$ là một iđêan hai phía, $x^i y^j \equiv (1 - q)^{-1} x^{i-1} y^{j-1}$ với $i, j \geq 1$. Vậy mọi phần tử của $S$ đồng dư theo môđun $S z$ với một tổ hợp $\sum_{i \geq 0} a_i x^i + \sum_{j \geq 1} b_j y^j$. Ảnh của tổ hợp này qua $\psi$ là $\sum_i a_i x^i + \sum_j b_j (1 - q)^{-j} x^{-j}$. Nếu ảnh này bằng $0$, thì mọi $a_i$ và $b_j$ đều bằng $0$. Vậy $\ker \psi = S z$, và $S / S z \cong k[x, x^{-1}]$. Vành này khác $0$, nên $S z \neq S$. Cuối cùng $z \neq 0$, vì hệ số của $x^0 y^0$ trong $z$ là $1$.
:::

Với $q = 1$, ta có $z = 1$, và $A_1(k)$ là đơn trong đặc số $0$. Với $q = 0$, quy tắc là $y x = 1$, và $z = 1 - x y$ thỏa mãn $z x = 0$. Khi đó, nếu $z y = s z$ với $s \in S$, thì ta được $0 \neq z = z y x = s z x = 0$. Do đó $z y \notin S z$, và $z$ không chuẩn tắc. @exr:skpl-matrix-units nghiên cứu vành này.

::: check chk:skpl-quantum-weyl

1. Tính $\delta(x^3)$ với $q = -1$.
2. Với $q = -1$, kiểm tra $z x = - x z$ trực tiếp từ $z = 1 - 2 x y$.
3. Qua ánh xạ $\psi$ của chứng minh, ảnh của $y x$ là gì?
:::
