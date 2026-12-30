---
title: "Linh hóa tử và iđêan suy biến"
source: content/A18-noncommutative-rings/04-goldie-theorem/04-gold-annihilators.md
source_hash: "44924b83"
translator: agent
reviewed_by: ""
---

Hai điều kiện của Goldie trên một vành là chiều đều hữu hạn và một điều kiện dây chuyền trên các linh hóa tử trái. Dưới điều kiện dây chuyền đó, một iđêan trái $\ell(a)$ chỉ cốt yếu khi $a$ lũy linh.

## Vành Goldie trái

Một iđêan trái có dạng $\ell(X)$ là **linh hóa tử trái của một tập**, cụ thể là của tập $X \subseteq R$. Ta gọi gọn nó là một linh hóa tử trái, và gọi $r(X)$ là một linh hóa tử phải. Nếu $X \subseteq Y$, thì $\ell(Y) \subseteq \ell(X)$ và $r(Y) \subseteq r(X)$. Mỗi $x \in X$ thỏa $\ell(X) x = 0$, nên $X \subseteq r(\ell(X))$. Tương tự, $X \subseteq \ell(r(X))$.

::: definition def:gold-goldie (Vành Goldie trái) {lean="none: Mathlib has no uniform dimension"}
Một vành $R$ là một **vành Goldie** trái, hay $R$ là Goldie trái, khi nó thỏa hai điều kiện dưới đây.

1. $\operatorname{u.dim} R < \infty$, khi xem $R$ là môđun trái trên chính nó.
2. Mọi dây chuyền $\ell(X_1) \subseteq \ell(X_2) \subseteq \cdots$ các linh hóa tử trái đều dừng.

Vành $R$ là Goldie phải khi vành đối $R^{\mathrm{op}}$ (A6, @def:lmod-opposite-ring) là Goldie trái, và một **vành Goldie** là một vành vừa Goldie trái vừa Goldie phải.
:::

Điều kiện 2 là điều kiện dây chuyền tăng trên các linh hóa tử trái. Theo lập luận của A4, @thm:noeth-equivalent, điều kiện này nói rằng mọi tập khác rỗng các linh hóa tử trái có một phần tử tối đại. Các iđêan trái của $R^{\mathrm{op}}$ là các iđêan phải của $R$, và các linh hóa tử trái của $R^{\mathrm{op}}$ là các linh hóa tử phải của $R$.

::: proposition prop:gold-goldie-rings (Các vành Goldie trái đến từ đâu) {lean="none: Mathlib has no uniform dimension"}
Cho $R$ là một vành.

1. Với mọi tập con $X$ của $R$, $\ell(r(\ell(X))) = \ell(X)$.
2. Nếu $R$ là một vành con của một vành $S$, và $S$ có điều kiện dây chuyền tăng trên các linh hóa tử trái, thì $R$ cũng có điều kiện đó.
3. Một vành Noether trái là Goldie trái.
:::

::: proof
1. Từ $X \subseteq r(\ell(X))$, ta được $\ell(r(\ell(X))) \subseteq \ell(X)$. Quy tắc $Y \subseteq \ell(r(Y))$ với $Y = \ell(X)$ cho $\ell(X) \subseteq \ell(r(\ell(X)))$.
2. Viết $\ell_R$ và $r_R$ cho các linh hóa tử trong $R$, và $\ell_S$ cho các linh hóa tử trái trong $S$. Cho $\ell_R(X_1) \subseteq \ell_R(X_2) \subseteq \cdots$ với $X_i \subseteq R$, và đặt $Y_i = r_R(\ell_R(X_i))$. Khi đó $Y_1 \supseteq Y_2 \supseteq \cdots$, nên $\ell_S(Y_1) \subseteq \ell_S(Y_2) \subseteq \cdots$ là một dây chuyền các linh hóa tử trái của $S$, và dây chuyền này dừng. Theo phần 1, $\ell_R(X_i) = \ell_R(Y_i) = R \cap \ell_S(Y_i)$. Vậy dây chuyền các $\ell_R(X_i)$ cũng dừng.
3. Cho $R$ là Noether trái. Các linh hóa tử trái là các iđêan trái, nên các dây chuyền của chúng dừng. Giả sử $L_1 \oplus L_2 \oplus \cdots$ là một tổng trực tiếp vô hạn của các iđêan trái khác không. Vì $L_{k+1} \neq 0$ và $L_{k+1} \cap (L_1 \oplus \cdots \oplus L_k) = 0$, dây chuyền $L_1 \subset L_1 \oplus L_2 \subset \cdots$ không bao giờ dừng, mâu thuẫn. Vậy $\operatorname{u.dim} R < \infty$.
:::

Vậy $M_2(\mathbb{Z})$, đại số Weyl $A_1(k)$ và mọi vành Artin trái (A6, @thm:jrad-hopkins-levitzki) là Goldie trái. Mệnh đề đảo của phần 3 sai.

::: example ex:gold-goldie-triangular (Goldie trái nhưng không Noether trái)
Gọi $R$ là vành các ma trận có các hàng $(a, b)$ và $(0, c)$, với $a \in \mathbb{Z}$ và $b, c \in \mathbb{Q}$. Theo A6, @prop:flen-left-not-right, $R$ không Noether trái. Nhưng $R$ là Goldie trái.

Nó là một vành con của $M_2(\mathbb{Q})$, một vành Noether trái. Vậy $R$ có điều kiện dây chuyền trên các linh hóa tử trái, theo @prop:gold-goldie-rings[2] và [3]. Về chiều đều, gọi $L_1$ là iđêan trái gồm các ma trận có $b = c = 0$, và $L_2$ là iđêan trái gồm các ma trận có $a = 0$. Khi đó $R = L_1 \oplus L_2$. Nhân bên trái với ma trận có các hàng $(x, y)$ và $(0, z)$ biến $a \in L_1$ thành $xa$, và biến $(b, c) \in L_2$ thành $(xb + yc, zc)$.

Vậy $L_1$ là một bản sao của $\mathbb{Z}$, và $\mathbb{Z}$ là đều. Trong $L_2$, các ma trận có $c = 0$ tạo thành một iđêan trái $N$. Các iđêan trái của $N$ là các nhóm con của $\mathbb{Q}$, và hai nhóm con khác không luôn có giao khác không, vì với $u, v \in \mathbb{Q}$ khác không, có các số nguyên khác không $m, n$ với $mu = nv$. Vậy $N$ là đều. Nếu $(b, c) \in L_2$ và $c \neq 0$, thì nhân bên trái với ma trận đơn vị cơ sở $E_{12}$ biến $(b, c)$ thành $(c, 0)$, một phần tử khác không của $N$. Vậy $N \subseteq_e L_2$, môđun $L_2$ là đều, và $\operatorname{u.dim} R = 2$.
:::

Thay $\mathbb{Z}$ và $\mathbb{Q}$ bằng $\mathbb{Q}$ và $\mathbb{R}$. Khi đó @exr:gold-triangular chỉ ra rằng vành mới là Noether phải nhưng không Goldie trái.

## Iđêan suy biến

Với một vành $R$, đặt
$$ \operatorname{Sing}(R) = \{ a \in R : \ell(a) \subseteq_e R \} . $$ {#eq:gold-singular}
Ta gọi $\operatorname{Sing}(R)$ là **iđêan suy biến** trái (left singular ideal) của $R$. Phần 1 dưới đây chỉ ra rằng nó là một iđêan.

::: proposition prop:gold-singular (Iđêan suy biến) {lean="none: Mathlib has no essential submodules"}
Cho $R$ là một vành.

1. $\operatorname{Sing}(R)$ là một iđêan của $R$.
2. Nếu mọi dây chuyền $\ell(a_1) \subseteq \ell(a_2) \subseteq \cdots$ với $a_i \in R$ đều dừng, thì mọi phần tử của $\operatorname{Sing}(R)$ lũy linh.
3. Nếu $R$ là nửa nguyên tố và có điều kiện dây chuyền của phần 2, thì $\operatorname{Sing}(R) = 0$.
:::

Điều kiện dây chuyền của phần 2 là điều kiện dây chuyền trên các $\ell(a)$ của Chương 3. Nó chỉ nói về linh hóa tử trái của từng phần tử, nên mọi vành Goldie trái có điều kiện này.

::: proof
1. Ta có $\ell(0) = R$, nên $0 \in \operatorname{Sing}(R)$, và $\ell(-a) = \ell(a)$. Cho $a, b \in \operatorname{Sing}(R)$ và $r \in R$. Nếu $sa = 0$ và $sb = 0$, thì $s(a + b) = 0$, nên $\ell(a) \cap \ell(b) \subseteq \ell(a + b)$. Giao này cốt yếu theo @prop:gold-essential-rules[2], và một iđêan trái chứa một iđêan trái cốt yếu thì cốt yếu. Vậy $a + b \in \operatorname{Sing}(R)$. Tiếp theo, $sa = 0$ cho $sar = 0$, nên $\ell(a) \subseteq \ell(ar)$, và $ar \in \operatorname{Sing}(R)$. Cuối cùng, $\ell(ra) = \{ s \in R : sr \in \ell(a) \}$, và iđêan trái này cốt yếu theo @prop:gold-essential-rules[3]. Vậy $ra \in \operatorname{Sing}(R)$.

2. Cho $a \in \operatorname{Sing}(R)$. Nếu $s a^j = 0$, thì $s a^{j+1} = 0$, nên $\ell(a) \subseteq \ell(a^2) \subseteq \cdots$. Theo giả thiết, có $k \geq 1$ với $\ell(a^k) = \ell(a^{k+1})$. Giả sử $a^k \neq 0$. Khi đó $R a^k$ là một iđêan trái khác không, nên nó giao iđêan trái cốt yếu $\ell(a)$ tại một phần tử khác không $r a^k$. Từ $r a^k \in \ell(a)$, ta được $r a^{k+1} = 0$, nên $r \in \ell(a^{k+1}) = \ell(a^k)$ và $r a^k = 0$. Điều này mâu thuẫn, nên $a^k = 0$.

3. Theo các phần 1 và 2, $\operatorname{Sing}(R)$ là một iđêan nil. Vậy nó là một iđêan trái nil và một iđêan phải nil, và @lem:prsr-utumi[2] buộc nó bằng $0$.
:::

Phần 3 cần bổ đề Utumi. Một vành nửa nguyên tố không có iđêan lũy linh khác không nào (@prop:prsr-semiprime), nhưng một iđêan nil không nhất thiết lũy linh (@ex:prsr-nil-not-nilpotent).

::: example ex:gold-singular-z16 (Một iđêan suy biến khác không)
Cho $R = \mathbb{Z}/16$ và $a = 2$. Khi đó $\ell(a^k)$ là tập các lớp dư $x$ với $16 \mid 2^k x$. @fig:gold-singular vẽ dây chuyền $\ell(2) \subset \ell(4) \subset \ell(8) \subset \ell(16) = R$. Dây chuyền dừng tại $k = 4$, khi $a^4 = 0$, như trong chứng minh phần 2. Mỗi nhóm con khác không của $\mathbb{Z}/16$ chứa $8$, nên $R$ là đều, và một iđêan trái cốt yếu khi và chỉ khi nó khác $0$. Do đó $\operatorname{Sing}(R) = \{ x : \ell(x) \neq 0 \} = 2\mathbb{Z}/16$, tập các phần tử lũy linh. Vành $R$ không nửa nguyên tố, vì $8^2 = 0$.

Trong $M_2(\mathbb{Z})$, một vành nguyên tố và Noether trái, phần 3 cho $\operatorname{Sing} = 0$. Kiểm tra trực tiếp: nếu $A \neq 0$ và $\det A = 0$, thì $\ell(A) = L_W$, với $W$ là nhóm các hàng $v$ thỏa $vA = 0$. Nhóm này có hạng $1$, nên $\ell(A)$ không cốt yếu theo @ex:gold-left-ideals-m2z.
:::

::: figure fig:gold-singular {fig=a18-gold-singular width=0.9}
Dây chuyền các linh hóa tử trái $\ell(2^k)$ trong $\mathbb{Z}/16$. Hàng $k$ đánh dấu các lớp dư $x$ với $2^k x = 0$. Các hàng lớn dần cho đến khi $\ell(16) = R$, và $2$ nằm trong $\operatorname{Sing}(\mathbb{Z}/16)$.
:::

::: check chk:gold-annihilators

1. Tìm $\operatorname{Sing}(\mathbb{Z}/12)$.
2. Cho $A \in M_2(\mathbb{Z})$ có các hàng $(1, 1)$ và $(0, 0)$. Tìm $\ell(A)$. Nó có cốt yếu không?
3. Vì sao một miền giao hoán thỏa điều kiện 2 của @def:gold-goldie?
:::
