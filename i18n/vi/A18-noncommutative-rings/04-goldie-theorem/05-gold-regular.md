---
title: "Phần tử chính quy"
source: content/A18-noncommutative-rings/04-goldie-theorem/05-gold-regular.md
source_hash: "78134a1f"
translator: agent
reviewed_by: ""
---

Trong một vành nửa nguyên tố Goldie trái, ta dễ nhận ra các phần tử chính quy: chỉ cần $\ell(c) = 0$. Hơn nữa, mỗi iđêan trái cốt yếu chứa một phần tử chính quy. Hai sự kiện này là cốt lõi của định lý Goldie.

## Một phía là đủ

::: proposition prop:gold-left-regular (Phần tử chính quy trái) {lean="none: Mathlib has no essential submodules"}
Cho $R$ là một vành nửa nguyên tố Goldie trái, và cho $c \in R$ với $\ell(c) = 0$. Khi đó $Rc \subseteq_e R$ và $r(c) = 0$. Vậy $c$ chính quy.
:::

::: proof
Ánh xạ $f \colon R \to R$, $f(x) = xc$, là một đồng cấu môđun trái, và nó đơn ánh vì $\ell(c) = 0$. Vì $\operatorname{u.dim} R < \infty$, ảnh $Rc$ của nó cốt yếu theo @prop:gold-dimension-rules[2]. Bây giờ cho $cy = 0$ với $y \in R$. Khi đó $(xc)y = 0$ với mọi $x$, nên $Rc \subseteq \ell(y)$, và $\ell(y)$ cốt yếu. Do đó $y \in \operatorname{Sing}(R)$, và $\operatorname{Sing}(R) = 0$ theo @prop:gold-singular[3]. Vậy $y = 0$.
:::

Chứng minh dùng chiều đều hữu hạn để có $Rc \subseteq_e R$, và dùng tính nửa nguyên tố cùng điều kiện dây chuyền để có $\operatorname{Sing}(R) = 0$.

## Phần tử chính quy trong iđêan trái cốt yếu

::: theorem thm:gold-regular-element (Phần tử chính quy trong iđêan trái cốt yếu) {lean="none: Mathlib has no uniform dimension"}
Cho $R \neq 0$ là một vành nửa nguyên tố Goldie trái, và cho $E$ là một iđêan trái cốt yếu của $R$. Khi đó $E$ chứa một phần tử chính quy.
:::

Chứng minh có bốn bước.

1. Một iđêan trái khác không thì không phải là nil, theo @lem:prsr-utumi, nên nó chứa một $a \neq 0$ với $\ell(a) = \ell(a^2)$.
2. Chọn các phần tử như vậy $a_1, a_2, \ldots$, mỗi phần tử nằm trong $E$ và trong các linh hóa tử trái của những phần tử trước nó.
3. Tổng của các $R a_j$ là tổng trực tiếp, nên có không quá $\operatorname{u.dim} R$ phần tử như vậy.
4. Khi việc chọn dừng, $c = a_1 + \cdots + a_m$ có $\ell(c) = 0$, và @prop:gold-left-regular kết thúc chứng minh.

@fig:gold-regular vẽ các iđêan trái của Bước 2.

::: proof
Bước 1. Cho $L \neq 0$ là một iđêan trái. Vành $R$ là nửa nguyên tố, và nó có điều kiện dây chuyền trên các $\ell(a)$, vì nó là Goldie trái. Vậy $L$ không nil theo @lem:prsr-utumi[2], và có $b \in L$ không lũy linh. Dây chuyền $\ell(b) \subseteq \ell(b^2) \subseteq \cdots$ dừng, nên có $k \geq 1$ với $\ell(b^j) = \ell(b^k)$ với mọi $j \geq k$, và đặc biệt $\ell(b^k) = \ell(b^{2k})$. Đặt $a = b^k$. Khi đó $a \in L$, $a \neq 0$ và $\ell(a) = \ell(a^2)$. Một phần tử như vậy thỏa
$$ R a \cap \ell(a) = 0 . $$ {#eq:gold-ra-meets}
Thật vậy, nếu $ra \in \ell(a)$, thì $r a^2 = 0$, nên $r \in \ell(a^2) = \ell(a)$ và $ra = 0$.

Bước 2. Vì $R \neq 0$ và $E \subseteq_e R$, ta có $E \neq 0$. Theo Bước 1, chọn $a_1 \in E$ với $a_1 \neq 0$ và $\ell(a_1) = \ell(a_1^2)$. Khi đã chọn được $a_1, \ldots, a_j$, đặt
$$ K_j = E \cap \ell(a_1) \cap \cdots \cap \ell(a_j) . $$
Đây là một iđêan trái. Nếu $K_j \neq 0$, Bước 1 cho $a_{j+1} \in K_j$ với $a_{j+1} \neq 0$ và $\ell(a_{j+1}) = \ell(a_{j+1}^2)$. Nếu $K_j = 0$, ta dừng. Vì $a_i \in \ell(a_h)$ với $h < i$, ta có
$$ a_i a_h = 0 \quad \text{với } h < i . $$ {#eq:gold-later-kills}

Bước 3. Ta chỉ ra rằng tổng $R a_1 + \cdots + R a_j$ là tổng trực tiếp. Cho $r_1 a_1 + \cdots + r_j a_j = 0$, và giả sử có một $r_i a_i \neq 0$. Gọi $h$ là chỉ số nhỏ nhất như vậy. Nhân bên phải với $a_h$. Các số hạng với $i < h$ bằng $0$, và các số hạng với $i > h$ triệt tiêu theo @eq:gold-later-kills. Vậy $r_h a_h a_h = 0$, tức là $r_h a_h \in R a_h \cap \ell(a_h)$, và giao này bằng $0$ theo @eq:gold-ra-meets. Điều này trái với cách chọn $h$. Vậy tổng là tổng trực tiếp, với $j$ số hạng khác không. Theo @thm:gold-uniform-dimension[3], $j \leq \operatorname{u.dim} R$. Vậy việc chọn dừng tại một $m \leq \operatorname{u.dim} R$ nào đó, với $K_m = 0$. Quá trình chọn không quá $m$ lần.

Bước 4. Đặt $c = a_1 + \cdots + a_m \in E$, và cho $sc = 0$. Khi đó $s a_1 + \cdots + s a_m = 0$ với $s a_i \in R a_i$. Tổng là tổng trực tiếp, nên $s a_i = 0$ với mỗi $i$, và $s \in \ell(a_1) \cap \cdots \cap \ell(a_m)$. Do đó $\ell(c) \cap E \subseteq K_m = 0$. Vì $E$ cốt yếu, $\ell(c) = 0$. Theo @prop:gold-left-regular, $c$ chính quy.
:::

::: figure fig:gold-regular {fig=a18-gold-regular width=0.85}
Các lần chọn trong chứng minh của @thm:gold-regular-element với $m = 3$. Mỗi $a_{j+1}$ nằm trong $K_j = E \cap \ell(a_1) \cap \cdots \cap \ell(a_j)$ nhưng không nằm trong $K_{j+1}$, theo @eq:gold-ra-meets. Quá trình dừng tại $K_3 = 0$, và $c = a_1 + a_2 + a_3$.
:::

Vành cần phải là nửa nguyên tố. Trong $\mathbb{Z}/4$, một vành Noether trái nhưng không nửa nguyên tố, iđêan trái $\{0, 2\}$ là cốt yếu, nhưng $2$ không chính quy. Ngược lại, nếu $\operatorname{u.dim} R < \infty$, thì một iđêan trái không cốt yếu không bao giờ chứa một phần tử chính quy $c$, vì $Rc$ cốt yếu theo @prop:gold-dimension-rules[2]. Không có chiều hữu hạn thì điều này sai. Trong $k\langle a, b \rangle$, phần tử chính quy $a$ nằm trong $Ra$, và $Ra$ không cốt yếu, vì $Ra \cap Rb = 0$ với $R = k\langle a, b \rangle$.

## Một ví dụ trong các ma trận nguyên

::: example ex:gold-regular-m2z (Một phần tử chính quy trong một iđêan trái cốt yếu)
Cho $R = M_2(\mathbb{Z})$, và cho $E = L_W$ với một nhóm con $W$ có hạng $2$ của $\mathbb{Z}^2$. Iđêan trái này cốt yếu theo @ex:gold-left-ideals-m2z. Theo A6, @thm:pidm-hermite, $W$ có một cơ sở $(p, q), (0, t)$ với $p, t > 0$. Chạy chứng minh với
$$ a_1 = \begin{bmatrix} p & q \\ 0 & 0 \end{bmatrix} , \qquad a_2 = \begin{bmatrix} 0 & 0 \\ 0 & t \end{bmatrix} . $$
Khi đó $a_1^2 = p a_1$, và $X a_1 = 0$ khi và chỉ khi cột đầu của $X$ bằng $0$. Vậy $\ell(a_1) = \ell(a_1^2)$, và $K_1$ là tập các ma trận có cột đầu bằng $0$ và có các hàng nằm trong $W$. Đó là $L_{W'}$ với $W' = \mathbb{Z}(0, t)$, và $a_2 \in K_1$. Tương tự, $a_2^2 = t a_2$, và $\ell(a_2)$ là tập các ma trận có cột thứ hai bằng $0$. Vậy $K_2 = 0$, và quá trình dừng tại $m = 2 = \operatorname{u.dim} R$.

Phần tử $c = a_1 + a_2$ có các hàng $(p, q)$ và $(0, t)$. Nó nằm trong $L_W$, và $\det c = pt \neq 0$, nên $c$ chính quy. Chẳng hạn, $W = \mathbb{Z}(2, 1) + \mathbb{Z}(0, 3)$ cho $c$ với $\det c = 6$. Chương trình của chương này, trong `examples/A18/goldie`, kiểm tra điều đó với 200 nhóm con ngẫu nhiên $W$.
:::

::: check chk:gold-regular

1. Cho $W$ là nhóm con sinh bởi $(2, 2)$ và $(1, 3)$. Tìm một phần tử chính quy trong $L_W$.
2. Trong $\mathbb{Z}/4$, iđêan trái $\{0, 2\}$ là cốt yếu. Giả thiết nào của @thm:gold-regular-element không thỏa?
3. Trong chứng minh của @prop:gold-left-regular, giả thiết nào cho $r(c) = 0$?
:::
