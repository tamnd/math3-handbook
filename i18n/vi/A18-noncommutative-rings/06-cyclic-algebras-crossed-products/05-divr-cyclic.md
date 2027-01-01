---
title: "Đại số cyclic"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/05-divr-cyclic.md
source_hash: "e8bac603"
translator: agent
reviewed_by: ""
---

Khi $G$ là nhóm cyclic, một tích chéo có một phần tử sinh $u$ với $u^n = b$ nằm trong trường cơ sở. Các chuẩn từ $K$ quyết định khi nào tích chéo đó là một đại số ma trận, và chúng cho một phép thử có thể chỉ ra rằng tích chéo đó là một đại số chia.

## Định nghĩa

::: definition def:divr-cyclic-algebra (Đại số cyclic) {lean="none: Mathlib has no cyclic algebra (K/F, sigma, b)"}
Cho $K$ là một trường, $\sigma$ là một tự đẳng cấu cấp $n$ của $K$, $G = \{1, \sigma, \dots, \sigma^{n-1}\}$, $F = K^G$, và $b \in F^\times$. **Đại số cyclic** $(K/F, \sigma, b)$ là tích chéo $(K, G, c_b)$ với hệ nhân tử @eq:divr-cyclic-factor-set. Đại số này có cơ sở $1, u, \dots, u^{n-1}$ trên $K$, và
$$ u a = \sigma(a) u \quad (a \in K), \qquad u^n = b . $$ {#eq:divr-cyclic-rules}
:::

Theo @sec:divr-factor-sets, các quy tắc này đúng, và theo @thm:divr-crossed-product, đại số này là đại số đơn tâm trên $F$ có số chiều $n^2$. Với $n = 1$, ta có $K = F$ và $(F/F, 1, b) = F$; ở đây ta đặt $u = b$, chứ không đặt $u = u_1$. Chương 2 cho một cách nhìn thứ hai. Phép nhân @eq:oreq-skew-product xác định một vành $K[t; \sigma]$ cho mọi trường $K$ có một tự đẳng cấu $\sigma$, bằng cùng một chứng minh. Trong vành này, phần tử $t^n - b$ giao hoán với $t$ và với $K$, vì $\sigma^n = 1$, nên iđêan trái mà phần tử này sinh ra là iđêan hai phía. Phép chia cho đa thức monic $t^n - b$, như trong phần 1 của @prop:oreq-one-sided, chỉ ra rằng vành thương có cơ sở $1, t, \dots, t^{n-1}$ trên $K$. Vậy $(K/F, \sigma, b) \cong K[t; \sigma] / (t^n - b)$, trong đó $u$ là lớp của $t$.

::: example ex:divr-hamilton (Các quaternion là một đại số cyclic)
Cho $\sigma$ là phép liên hợp phức trên $\mathbb{C}$. Tự đẳng cấu này có cấp $2$, và trường cố định của nó là $\mathbb{R}$. Đại số $(\mathbb{C}/\mathbb{R}, \sigma, -1)$ có cơ sở $1, i, u, iu$ trên $\mathbb{R}$, với $u^2 = -1$ và $u i = -i u$. Vậy đại số này là $\mathbb{H}$, với $u = j$ và $iu = k$.
:::

Mọi tích chéo cho một nhóm cyclic đều là một đại số cyclic.

::: lemma lem:divr-cyclic-crossed (Tích chéo cho nhóm cyclic) {lean="none: Mathlib has no crossed product algebras"}
Cho $G$ là nhóm cyclic cấp $n$ với phần tử sinh $\sigma$, và cho $c$ là một hệ nhân tử cho $G$. Khi đó $(K, G, c) \cong (K/F, \sigma, b)$ với một $b \in F^\times$ nào đó.
:::

::: proof
Cho $A = (K, G, c)$ và $u = u_\sigma$; theo bước 3 của chứng minh @thm:divr-crossed-product, $u$ là một phần tử khả nghịch. Với $a \in K$, ta có $u^i a u^{-i} = \sigma^i(a)$, nên $u^n a u^{-n} = a$, và $b = u^n$ nằm trong $C_A(K) = K$. Khi đó $u b = b u$ và $u b = \sigma(b) u$ cho $\sigma(b) = b$, nên $b \in F$, và $b \neq 0$ vì $u$ khả nghịch. Lập luận về hệ thức ngắn nhất trong chứng minh của @prop:divr-crossed-converse, với $u^i$ thay cho $u_\sigma$, chỉ ra rằng $1, u, \dots, u^{n-1}$ độc lập trên $K$. Vậy chúng tạo thành một cơ sở, và $\sum_i a_i u^i \mapsto \sum_i a_i u^i$ là một đẳng cấu từ $(K/F, \sigma, b)$ lên $A$.
:::

## Các lũy thừa của $c u$

Với $c \in K$, các quy tắc @eq:divr-cyclic-rules đưa mỗi $u$ sang bên phải, như trong @ex:divr-opening-powers. Quy nạp theo $k$ cho
$$ (c u)^k = c \, \sigma(c) \cdots \sigma^{k-1}(c) \, u^k , \qquad \text{nên} \qquad (c u)^n = N(c) \, b . $$ {#eq:divr-cu-power}
Nếu $c \neq 0$, thì $u' = c u$ thỏa $u' a = \sigma(a) u'$, và $1, u', \dots, u'^{n-1}$ lại là một cơ sở trên $K$. Vậy
$$ (K/F, \sigma, b) \cong (K/F, \sigma, b \, N(c)) \qquad (c \in K^\times) . $$ {#eq:divr-change-b}
Điều quan trọng là lớp của $b$ theo môđulô nhóm $N(K^\times)$ các chuẩn. @exr:divr-norm-change viết ra đẳng cấu này.

## Tiêu chuẩn về chuẩn

::: theorem thm:divr-norm-criterion (Tiêu chuẩn về chuẩn) {lean="none: Mathlib has no cyclic algebras"}
Cho $A = (K/F, \sigma, b)$, trong đó $\sigma$ có cấp $n$.

1. $A \cong M_n(F)$ khi và chỉ khi $b$ là một chuẩn $N(c)$ với $c \in K^\times$.
2. Nếu không phần tử nào trong $b, b^2, \dots, b^{n-1}$ là chuẩn, thì $A$ là một đại số chia.
3. Nếu $n$ là số nguyên tố, thì $A$ là một đại số chia khi và chỉ khi $b$ không phải là chuẩn.
:::

::: proof
*Phần 1, nửa thứ nhất.* Cho $b = N(c)$. Theo @eq:divr-change-b với $c^{-1}$, ta có $A \cong (K/F, \sigma, 1)$. Hệ nhân tử $c_1$ là hằng số $1$, nên $A \cong M_n(F)$ theo @prop:divr-split.

*Một môđun đơn.* Đại số $A$ là đơn và hữu hạn chiều, nên nó là Artin trái, và theo định lý Wedderburn (A6, @thm:artw-wedderburn), $A \cong M_r(D)$ với một vành chia $D$. Đẳng cấu này đưa tâm $F$ của $A$ lên tâm của $M_r(D)$, và tâm này gồm các ma trận vô hướng có các phần tử nằm trong tâm của $D$. Vậy $D$ là một đại số trên $F$. Cho $d = \dim_F D$. Khi đó $n^2 = r^2 d$. Cho $V = D^r$, không gian các cột, một môđun trái trên $M_r(D)$ và do đó trên $A$. Khi đó $\dim_F V = r d = n^2 / r$. Vì $K \subseteq A$, môđun $V$ là một không gian vectơ trên $K$, và theo công thức tháp, số chiều của nó là
$$ m = \dim_K V = \frac{\dim_F V}{[K : F]} = \frac{n}{r} . $$
Vậy $m = n$ khi và chỉ khi $r = 1$, tức là khi $A$ là một đại số chia. Và $m = 1$ khi và chỉ khi $r = n$ và $d = 1$, tức là khi $A \cong M_n(F)$; ở đây tính duy nhất của $r$ trong định lý đó cho một chiều.

*Ma trận của $u$.* Cho $v_1, \dots, v_m$ là một cơ sở của $V$ trên $K$, và cho $U \in M_m(K)$ là ma trận với $u v_j = \sum_i U_{ij} v_i$. Với $x = \sum_j x_j v_j$, $x_j \in K$, quy tắc $u x_j = \sigma(x_j) u$ cho
$$ u x = \sum_j \sigma(x_j) \, u v_j = \sum_i \Bigl( \sum_j U_{ij} \, \sigma(x_j) \Bigr) v_i . $$
Vậy trong tọa độ, $u$ tác động như $x \mapsto U \sigma(x)$, trong đó $\sigma$ tác động lên từng thành phần. Quy nạp theo $k$ cho thấy phần tử $u^k$ tác động như $x \mapsto U \sigma(U) \cdots \sigma^{k-1}(U) \, \sigma^k(x)$. Với $k = n$, ta có $\sigma^n = 1$ và $u^n = b$, nên
$$ U \, \sigma(U) \, \sigma^2(U) \cdots \sigma^{n-1}(U) = b \, I_m . $$ {#eq:divr-semilinear}
Định thức là một đa thức theo các phần tử của ma trận (A1, @thm:det-formula), nên $\det \sigma(U) = \sigma(\det U)$. Theo quy tắc tích (A1, @thm:det-product), phần tử $\delta = \det U$ thỏa $\delta \, \sigma(\delta) \cdots \sigma^{n-1}(\delta) = b^m$, tức là
$$ N(\delta) = b^m . $$
Vậy $b^m$ là một chuẩn.

*Phần 1, nửa thứ hai.* Nếu $A \cong M_n(F)$, thì $m = 1$, và $b = N(\delta)$ là một chuẩn.

*Phần 2.* Ta có $1 \leq m \leq n$, và $b^m$ là một chuẩn. Nếu không phần tử nào trong $b, \dots, b^{n-1}$ là chuẩn, thì $m = n$, và $A$ là một đại số chia.

*Phần 3.* Cho $n$ là số nguyên tố và $b$ không phải là chuẩn. Giả sử $b^i = N(a)$ với $1 \leq i < n$. Vì $i$ nguyên tố cùng nhau với $n$, có các số nguyên $s, t$ với $s i + t n = 1$. Vì $N(b) = b^n$ với $b \in F$, ta có
$$ b = (b^i)^s (b^n)^t = N(a)^s \, N(b)^t = N(a^s b^t) , $$
điều này sai. Vậy không $b^i$ nào với $1 \leq i < n$ là chuẩn, và $A$ là một đại số chia theo phần 2. Ngược lại, nếu $b$ là một chuẩn, thì $A \cong M_n(F)$ theo phần 1, và đại số này không phải là đại số chia vì $n \geq 2$.
:::

Chứng minh cho ta thêm một chút: $m = n / r$ là ước của $n$. Vậy nếu $A$ không phải là một đại số chia, thì $b^m$ là một chuẩn với một ước $m < n$ nào đó của $n$. Thứ tự của tích trong @eq:divr-semilinear là quan trọng. Các phép kiểm tra Go của chương này tính $U$ trong các cơ sở ngẫu nhiên của $V = A$ với $n = 3$. Chúng xác nhận @eq:divr-semilinear, và cho thấy tích theo thứ tự ngược lại không bằng $b I$.

@fig:divr-criterion cho thấy các lũy thừa của $b$ theo môđulô các chuẩn. Vì $b^n = N(b)$, các lớp của $1, b, b^2, \dots$ trong $F^\times / N(K^\times)$ lặp lại với một chu kỳ là ước của $n$.

::: figure fig:divr-criterion {fig=a18-divr-criterion width=0.9}
Các lũy thừa $b^0, \dots, b^8$ với $n = 4$, với một chấm tô đặc tại mỗi lũy thừa là chuẩn. Nhãn $e$ của một hàng là số $k \geq 1$ nhỏ nhất sao cho $b^k$ là một chuẩn. Ở hàng trên, $b^2$ là một chuẩn, nên chu kỳ là $2$ và phần 2 của @thm:divr-norm-criterion không áp dụng được. Ở hàng dưới, $b^4 = N(b)$ là lũy thừa đầu tiên là chuẩn, và đại số là một đại số chia.
:::

::: example ex:divr-gaussian (Hai đại số trên $\mathbb{Q}(i)$)
Cho $K = \mathbb{Q}(i)$ và $\sigma$ là phép liên hợp phức, nên $F = \mathbb{Q}$ và $N(x + yi) = x^2 + y^2$. Số $3$ không phải là tổng của hai bình phương hữu tỉ (@exr:divr-three-squares). Vì $n = 2$ là số nguyên tố, $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, 3)$ là một đại số chia theo phần 3. Mặt khác, $5 = 1^2 + 2^2 = N(1 + 2i)$, nên $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, 5) \cong M_2(\mathbb{Q})$ theo phần 1. Theo cùng cách đó, $N(z) \geq 0$ với $z \in \mathbb{C}$, nên $-1$ không phải là một chuẩn từ $\mathbb{C}$, và $\mathbb{H}$ là một đại số chia.
:::

::: check chk:divr-cyclic

1. Chỉ ra rằng $(K/F, \sigma, 1) \cong M_n(F)$ với mọi $K$ và mọi $\sigma$.
2. Chỉ ra rằng $(K/F, \sigma, b) \cong (K/F, \sigma, b f^n)$ với $f \in F^\times$.
3. $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, 2)$ có phải là một đại số chia không?
:::
