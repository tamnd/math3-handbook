---
title: "Lời giải"
source: content/A18-noncommutative-rings/04-goldie-theorem/solutions.md
source_hash: "19596943"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gold-opening

1. Mẫu số chung nhỏ nhất của $1/2$, $2/3$ và $1/4$ là $12$. Vậy $n = 12$, và $B$ có các hàng $(6, 8)$ và $(0, 3)$.
2. Không. Định thức của nó là $2 \cdot 2 - 4 \cdot 1 = 0$. Ma trận phụ hợp, với các hàng $(2, -4)$ và $(-1, 2)$, là một phần tử khác không của linh hóa tử trái, theo @eq:gold-adjugate.
3. Với $X \in M_2(\mathbb{Z})$, tích $X E_{11}$ có cột đầu là cột đầu của $X$ và có cột thứ hai bằng $0$. Vậy $\ell(E_{11})$ là tập các ma trận có cột đầu bằng $0$. Tương tự, $E_{11} X$ có hàng đầu là hàng đầu của $X$ và có hàng thứ hai bằng không, nên $r(E_{11})$ là tập các ma trận có hàng đầu bằng $0$.
:::

::: answer chk:gold-essential

1. Có: một nhóm con khác không $m\mathbb{Z}$ chứa $6m \neq 0$. Không: $(\mathbb{Z} \oplus 0) \cap (0 \oplus \mathbb{Z}) = 0$.
2. Mỗi nhóm con khác không của $\mathbb{Z}/9$ chứa nhóm con $\{0, 3, 6\}$, nên hai nhóm con khác không luôn có giao khác không. Trong $\mathbb{Z}/10$, các nhóm con $\{0, 5\}$ và $\{0, 2, 4, 6, 8\}$ chỉ giao nhau tại $0$.
3. Cả hai nhóm con chỉ giao $N$ tại $0$, vì $(1, 0)$ và $(1, -1)$ không phải là bội của $(1, 1)$. Cho $C' \supseteq \mathbb{Z}(1, -1)$ lớn hơn. Nó chứa một $(a, b)$ không phải là bội của $(1, -1)$, nên $a + b \neq 0$. Khi đó $C'$ chứa $2(a, b) - (a - b)(1, -1) = (a + b)(1, 1)$, một phần tử khác không của $N$. Vậy $\mathbb{Z}(1, -1)$ tối đại. Với $\mathbb{Z}(1, 0)$, hãy dùng $(a, b) + (b - a)(1, 0) = b(1, 1)$, với $b \neq 0$. Không: $N \oplus \mathbb{Z}(1, -1)$ là tập các $(x, y)$ với $x + y$ chẵn, có chỉ số $2$.
:::

::: answer chk:gold-uniform-dimension

1. $\mathbb{Z}/12 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/3$, và $\mathbb{Z}$ là đều. Vậy chiều đều là $1 + 1 + 1 = 3$.
2. Chẳng hạn $2\mathbb{Z} \oplus \mathbb{Z}$. Nó cốt yếu theo @prop:gold-dimension-rules[1], vì chiều đều của nó bằng $2 = \operatorname{u.dim} \mathbb{Z}^2$.
3. Có: với $u, v \in \mathbb{Q}$ khác không, có các số nguyên khác không $m, n$ với $mu = nv$, nên hai nhóm con khác không luôn có giao khác không. Không: $\mathbb{Q}(1, 0) \cap \mathbb{Q}(0, 1) = 0$.
:::

::: answer chk:gold-annihilators

1. Linh hóa tử của $a$ là nhóm con sinh bởi $12/\gcd(a, 12)$. Một nhóm con của $\mathbb{Z}/12$ cốt yếu khi và chỉ khi nó chứa $2\mathbb{Z}/12$, tổng của hai nhóm con có cấp nguyên tố $\{0, 6\}$ và $\{0, 4, 8\}$. Vậy $\ell(a)$ cốt yếu khi và chỉ khi $\gcd(a, 12) \in \{6, 12\}$, và $\operatorname{Sing}(\mathbb{Z}/12) = \{0, 6\}$.
2. Nếu $X$ có các hàng $(x, y)$ và $(z, w)$, thì $XA$ có các hàng $(x, x)$ và $(z, z)$. Vậy $\ell(A)$ là tập các ma trận có cột đầu bằng $0$. Nó bằng $L_W$ với $W = \mathbb{Z}(0, 1)$, có hạng $1$, nên nó không cốt yếu, theo @ex:gold-left-ideals-m2z.
3. Trong một miền, $\ell(X) = R$ khi $X \subseteq \{0\}$, và $\ell(X) = 0$ trong trường hợp còn lại. Chỉ có hai linh hóa tử trái, nên mọi dây chuyền của chúng dừng.
:::

::: answer chk:gold-regular

1. Vì $(2, 2) - 2(1, 3) = (0, -4)$, nhóm con $W$ có cơ sở $(1, 3)$ và $(0, 4)$. Ma trận $c$ có các hàng này nằm trong $L_W$, và $\det c = 4 \neq 0$, nên $c$ chính quy.
2. $\mathbb{Z}/4$ không nửa nguyên tố: iđêan $\{0, 2\}$ có bình phương bằng $0$.
3. Điều kiện $\operatorname{Sing}(R) = 0$, điều kiện này đến từ @prop:gold-singular[3]. Phần đó dùng tính nửa nguyên tố của $R$ và điều kiện dây chuyền trên các linh hóa tử trái.
:::

::: answer chk:gold-goldie

1. $3 + g \mapsto (4, 2)$, cả hai tọa độ khác không, nên nó chính quy. $2 + 2g \mapsto (4, 0)$, và $(2 + 2g)(1 - g) = 0$, nên nó không chính quy.
2. $1 + 2g \mapsto (3, -1)$, có nghịch đảo $(1/3, -1)$. Giải $u + v = 1/3$ và $u - v = -1$: $u = -1/3$ và $v = 2/3$. Kiểm tra: $(1 + 2g)(-1/3 + (2/3)g) = -1/3 + 4/3 = 1$.
3. Dây chuyền $QA \subseteq QAs^{-1} \subseteq QAs^{-2} \subseteq \cdots$ các iđêan trái của $Q$ dừng vì $Q$ là Noether trái. $Q$ là nửa đơn, nên nó có độ dài hữu hạn.
:::

::: answer chk:gold-rank

1. $Q(M_3(\mathbb{Z})) = M_3(\mathbb{Q})$ có độ dài $3$, nên hạng Goldie là $3$. $Q(\mathbb{Z} \times \mathbb{Z}) = \mathbb{Q} \times \mathbb{Q}$ có độ dài $2$, nên hạng Goldie là $2$.
2. Các iđêan nguyên tố tối tiểu là $P_1 = 0 \times \mathbb{Z}$ và $P_2 = \mathbb{Z} \times 0$, hạt nhân của hai phép chiếu vào $\mathbb{Q}$. Khi đó $R/P_i \cong \mathbb{Z}$, $Q(R/P_i) = \mathbb{Q}$, và $Q(R) = \mathbb{Q} \times \mathbb{Q}$, đúng như mệnh đề nói.
3. Nó chỉ ra rằng ánh xạ đơn ánh $x \mapsto xd$ từ $Q_i$ vào $Q_i$ là toàn ánh. Một ánh xạ đơn ánh giữa hai môđun có cùng độ dài hữu hạn là toàn ánh, theo A6, @thm:flen-length-additive.
:::

::: answer chk:gold-applications

1. Ma trận $2I$ chính quy trong $M_2(\mathbb{Z})$, và $2I \cdot m = 0$ với mọi $m \in M$. Vậy $T(M) = M$.
2. $R/P \cong M_2(\mathbb{F}_3)$ là vành đơn Artin, nên nó là vành các thương của chính nó. Vậy $n = 2$ và $D = \mathbb{F}_3$.
3. Chứng minh của @prop:gold-torsion chỉ dùng điều kiện Ore trái cho $C$. Nó không hề dùng tính nửa nguyên tố hay tính Goldie trái của $R$.
:::

::: solution exr:gold-domain-ideals
Cho $I \neq 0$ là một iđêan và $J \neq 0$ là một môđun con của $R$, tức là cũng là một iđêan. Lấy $a \in I$ và $b \in J$ khác không. Khi đó $ab \neq 0$, vì $R$ là một miền, và $ab \in I \cap J$. Vậy $I \cap J \neq 0$, và $I \subseteq_e R$.
:::

::: solution exr:gold-udim-zn
Các nhóm con của $\mathbb{Z}$ là các $m\mathbb{Z}$, và $m\mathbb{Z} \cap m'\mathbb{Z}$ chứa $mm'$. Vậy $\mathbb{Z}$ là đều, và mỗi bản sao $\mathbb{Z} e_i$ cũng vậy. Tổng $\mathbb{Z} e_1 \oplus \cdots \oplus \mathbb{Z} e_n$ của chúng là toàn bộ $\mathbb{Z}^n$, và $\mathbb{Z}^n$ cốt yếu trong chính nó. Theo @thm:gold-uniform-dimension, $\operatorname{u.dim} \mathbb{Z}^n = n$.
:::

::: solution exr:gold-small-groups
Các nhóm con của $\mathbb{Z}/8$ là $0$, $\{0, 4\}$, $\{0, 2, 4, 6\}$ và $\mathbb{Z}/8$. Mỗi nhóm con khác không chứa $4$, nên ba nhóm con khác không là cốt yếu, và $\mathbb{Z}/8$ là đều.

Các nhóm con của $\mathbb{Z}/6$ là $0$, $\{0, 3\}$, $\{0, 2, 4\}$ và $\mathbb{Z}/6$. Hai nhóm con ở giữa chỉ giao nhau tại $0$. Vậy không nhóm con nào trong hai nhóm con đó cốt yếu, chỉ $\mathbb{Z}/6$ là cốt yếu, và $\mathbb{Z}/6$ không đều.
:::

::: solution exr:gold-commutative-domain
Cho $R$ là một miền giao hoán. Theo @exr:gold-domain-ideals, hai iđêan khác không luôn có giao khác không, nên $R$ là đều và $\operatorname{u.dim} R = 1$. Với một tập con $X$, $\ell(X) = R$ khi $X \subseteq \{0\}$, và $\ell(X) = 0$ trong trường hợp còn lại. Vậy chỉ có hai linh hóa tử trái, và điều kiện dây chuyền được thỏa. Do đó $R$ là Goldie.

Vành $\mathbb{Z}[x_1, x_2, \ldots]$ là một miền, vì mỗi tích của hai phần tử của nó nằm trong một vành $\mathbb{Z}[x_1, \ldots, x_n]$ nào đó, và vành này là một miền. Vậy nó là Goldie. Các iđêan $(x_1) \subsetneq (x_1, x_2) \subsetneq (x_1, x_2, x_3) \subsetneq \cdots$ tạo thành một dây chuyền không bao giờ dừng: phép đặt $x_1 = \cdots = x_n = 0$ triệt tiêu iđêan thứ $n$ nhưng không triệt tiêu $x_{n+1}$. Vậy vành này không Noether.
:::

::: solution exr:gold-udim-additive
Cho $U_1 \oplus \cdots \oplus U_m \subseteq_e M$ và $V_1 \oplus \cdots \oplus V_n \subseteq_e N$ với các môđun con đều $U_i$ và $V_j$. Theo @prop:gold-essential-rules[4], tổng $E$ của mọi $U_i$ và $V_j$ cốt yếu trong $M \oplus N$.

Chứng minh của @thm:gold-uniform-dimension[3] chỉ dùng một tổng trực tiếp cốt yếu của các môđun con đều, và không dùng giả thiết rằng không có tổng trực tiếp vô hạn nào. Áp dụng cho $E$, nó chỉ ra rằng mỗi tổng trực tiếp các môđun con khác không của $M \oplus N$ có không quá $m + n$ số hạng. Vậy $M \oplus N$ không chứa tổng trực tiếp vô hạn nào, và khẳng định cuối của @thm:gold-uniform-dimension cho $\operatorname{u.dim}(M \oplus N) = m + n$.
:::

::: solution exr:gold-semisimple-length
Theo A6, @thm:ssm-equivalent, $M = \bigoplus_{i \in I} S_i$ với các $S_i$ đơn. Một môđun đơn là đều, vì môđun con khác không duy nhất của nó là chính nó.

Nếu $I$ hữu hạn và có $n$ phần tử, thì $0 \subset S_1 \subset S_1 \oplus S_2 \subset \cdots$ là một dãy hợp thành có độ dài $n$, nên $M$ có độ dài $n$. Tổng của các $S_i$ là $M$, và $M$ cốt yếu trong $M$. Vậy $\operatorname{u.dim} M = n$.

Nếu $I$ vô hạn, thì $M$ không có độ dài hữu hạn, và một họ đếm được các $S_i$ tạo thành một tổng trực tiếp vô hạn. Vậy $\operatorname{u.dim} M = \infty$.
:::

::: solution exr:gold-domain-ore
Trong một miền, $\ell(X)$ bằng $R$ hoặc bằng $0$, nên điều kiện dây chuyền trên các linh hóa tử trái luôn được thỏa. Vậy $R$ là Goldie trái khi và chỉ khi $\operatorname{u.dim} R < \infty$.

Nếu $R$ là một miền Ore trái, thì hai iđêan trái khác không $L, L'$ luôn có giao khác không: lấy $a \in L$ và $b \in L'$ khác không, khi đó $0 \neq Ra \cap Rb \subseteq L \cap L'$. Vậy $R$ là đều, với $\operatorname{u.dim} R = 1$, và $R$ là Goldie trái.

Ngược lại, cho $a, b \neq 0$ với $Ra \cap Rb = 0$. Cho $r_0 b + r_1 ba + \cdots + r_k b a^k = 0$. Khi đó $r_0 b = -(r_1 b + \cdots + r_k b a^{k-1}) a$ nằm trong $Rb \cap Ra = 0$, nên $r_0 = 0$. Giản ước thừa số $a$ ở bên phải, điều này được phép trong một miền. Quy nạp theo $k$, mọi $r_i$ bằng $0$. Vậy các iđêan trái khác không $R b a^i$ tạo thành một tổng trực tiếp vô hạn, và $R$ không Goldie trái.
:::

::: solution exr:gold-free-algebra
Đại số tự do $R = k\langle a, b \rangle$ là một miền với $Ra \cap Rb = 0$, theo @eq:oreq-free-no-multiple. Theo phần cuối của @exr:gold-domain-ore, các iđêan trái $R b a^i$ tạo thành một tổng trực tiếp vô hạn. Vậy $\operatorname{u.dim} R = \infty$, và $R$ không Goldie trái.
:::

::: solution exr:gold-commutative-primes
Nếu $R = 0$, thì không có iđêan nguyên tố nào. Cho $R \neq 0$. Theo @thm:gold-goldie, $Q(R)$ là nửa đơn và giao hoán. Theo A6, @thm:artw-artin-wedderburn, nó là một tích của các vành $M_{n_i}(D_i)$, và mỗi vành đó giao hoán, nên $n_i = 1$ và $D_i$ là một trường. Vậy $Q(R) = K_1 \times \cdots \times K_r$ với các trường $K_i$. Theo @prop:gold-minimal-primes[1], các iđêan nguyên tố tối tiểu của $R$ là $r$ iđêan đôi một khác nhau $P_1, \ldots, P_r$.
:::

::: solution exr:gold-matrices
Nếu $R = 0$, thì $M_n(R) = 0$ và không có gì phải chứng minh. Cho $R \neq 0$. Đặt $Q = Q(R)$, $S = M_n(R)$ và $S' = M_n(Q)$. Theo @prop:prsr-matrices, $S$ là nửa nguyên tố. Theo A6, @thm:artw-artin-wedderburn, $Q$ là một tích của các vành $M_{k_i}(D_i)$, nên $S'$ là một tích của các vành $M_{n k_i}(D_i)$ và là nửa đơn. Vậy $S'$ có độ dài hữu hạn, chẳng hạn $N$, theo A6, @cor:ssm-ring-finite, và nó là Noether trái. Theo @prop:gold-goldie-rings[2] và [3], $S$ có điều kiện dây chuyền trên các linh hóa tử trái.

Cho $L_1, \ldots, L_m$ là các iđêan trái khác không của $S$ có tổng trực tiếp. Cho $x_j \in S' L_j$ với $x_1 + \cdots + x_m = 0$. Mỗi $x_j$ là một tổng hữu hạn các tích $q y$ với $q \in S'$ và $y \in L_j$. Theo @prop:oreq-common-denominator[1], mọi phần tử của mọi ma trận $q$ này có một mẫu số chung $s$. Vậy $q = (sI)^{-1} A$ với $A \in S$, và $x_j = (sI)^{-1} z_j$ với $z_j \in L_j$. Khi đó $z_1 + \cdots + z_m = 0$, nên mọi $z_j = 0$ và mọi $x_j = 0$.

Vậy các iđêan trái $S' L_j \supseteq L_j$ của $S'$ khác không và có tổng trực tiếp. Các tổng riêng của chúng tạo thành một dây chuyền có độ dài $m$, nên $m \leq N$. Do đó $S$ không chứa tổng trực tiếp vô hạn nào của các iđêan trái khác không, và $S$ là Goldie trái.
:::

::: solution exr:gold-c3
Cho $R = \mathbb{Z}[C_3]$ và cho $\pi$ là ánh xạ đã cho. Nó là một đồng cấu vành, vì $g \mapsto (1, \omega)$ và $(1, \omega)^3 = 1$. Cho $\pi(a + bg + cg^2) = 0$. Với $\omega^2 = -1 - \omega$, tọa độ thứ hai là $(a - c) + (b - c)\omega$, và $\omega \notin \mathbb{Q}$. Vậy $a = b = c$, và khi đó $3a = 0$. Vậy $\pi$ là đơn ánh, và $R$ là giao hoán, Noether và nửa nguyên tố.

Cho $x \in R$. Nếu cả hai tọa độ của $\pi(x)$ khác không, thì $\pi(x)$ là một phần tử khả nghịch của $\mathbb{Q} \times \mathbb{Q}(\omega)$, nên $x$ chính quy. Nếu tọa độ thứ nhất bằng $0$, thì $x(1 + g + g^2) = 0$, vì $1 + g + g^2 \mapsto (3, 0)$. Nếu tọa độ thứ hai bằng $0$, thì $x(1 - g) = 0$, vì $1 - g \mapsto (0, 1 - \omega)$. Vậy $x$ chính quy khi và chỉ khi cả hai tọa độ khác không.

Cùng ánh xạ đó trên $\mathbb{Q}[C_3]$ là đơn ánh, theo cùng lập luận. Cả hai vế có số chiều $3$ trên $\mathbb{Q}$, nên nó là toàn ánh. Cho $z \in \mathbb{Q} \times \mathbb{Q}(\omega)$. Khi đó $z = \pi(y)$ với $y \in \mathbb{Q}[C_3]$, và $y = m^{-1} y'$ với $y' \in R$ và một số nguyên $m \geq 1$, số này chính quy trong $R$. Vậy $z = \pi(m)^{-1} \pi(y')$. Theo @def:oreq-left-fractions và @thm:oreq-localization, $Q(R) = \mathbb{Q} \times \mathbb{Q}(\omega)$.
:::

::: solution exr:gold-compute
Cho $u, v$ là một cơ sở của $W$. Khi đó $\det(u, v) = \pm d$. Các hàng của $c \in L_W$ là $\alpha u + \beta v$ và $\gamma u + \delta v$ với các số nguyên $\alpha, \beta, \gamma, \delta$, nên $\det c = (\alpha\delta - \beta\gamma) \det(u, v)$, một bội của $d$. Theo @sec:gold-opening, $c$ chính quy khi và chỉ khi $\det c \neq 0$. Ma trận có các hàng $u$ và $v$ chính quy, với định thức $\pm d$.

Trong `examples/A18/goldie`, hàm `HermiteForm` trả về cơ sở $(p, q), (0, t)$ của $W$ với $p, t > 0$ và $0 \leq q < t$, nên $pt = d$. Phương thức `RegularElement` trả về ma trận có các hàng này. Phép thử lấy ngẫu nhiên hai hoặc ba phần tử sinh, và bỏ qua chúng khi chúng sinh ra một nhóm con có hạng $1$. Với $200$ nhóm con, phép thử kiểm tra rằng ma trận nằm trong $L_W$ và định thức của nó bằng $d$, ước chung lớn nhất của các định thức con cấp $2$ của các phần tử sinh.
:::

::: solution exr:gold-nonsingular
Ta không dùng tính nửa nguyên tố của $R$. Cho $A = \ell(X) \subseteq B = \ell(Y)$ với $A \subseteq_e B$. Ta chỉ ra rằng $A = B$. Gọi $C$ là một phần bù của $B$, theo @prop:gold-complement. Khi đó $A \oplus C \subseteq_e B \oplus C \subseteq_e R$, theo @prop:gold-essential-rules[4], nên $E = A \oplus C \subseteq_e R$ theo phần 1 của cùng mệnh đề.

Cho $b \in B$ và $x \in X$. Theo @prop:gold-essential-rules[3], $K = \{ s : sb \in E \}$ là cốt yếu. Với $s \in K$, viết $sb = a + c'$ với $a \in A$ và $c' \in C$. Khi đó $c' = sb - a \in B \cap C = 0$, nên $sb \in A$ và $sbx = 0$. Vậy $K \subseteq \ell(bx)$, và $bx \in \operatorname{Sing}(R) = 0$. Điều này đúng với mọi $x \in X$, nên $b \in \ell(X) = A$.

Bây giờ cho $\ell(X_1) \subsetneq \ell(X_2) \subsetneq \cdots$ là một dây chuyền không bao giờ dừng. Với mỗi $i$, $\ell(X_i)$ không cốt yếu trong $\ell(X_{i+1})$, nên có một iđêan trái khác không $K_i \subseteq \ell(X_{i+1})$ với $K_i \cap \ell(X_i) = 0$. Cho $k_1 + \cdots + k_j = 0$ với $k_i \in K_i$. Khi đó $k_1, \ldots, k_{j-1} \in \ell(X_j)$, nên $k_j \in K_j \cap \ell(X_j) = 0$. Quy nạp, mọi $k_i = 0$. Vậy các $K_i$ tạo thành một tổng trực tiếp vô hạn, trái với $\operatorname{u.dim} R < \infty$.
:::

::: solution exr:gold-ideal-regular
Một vành nguyên tố là khác không và nửa nguyên tố. Ta chỉ ra rằng $I \subseteq_e R$. Cho $L$ là một iđêan trái với $L \cap I = 0$. Khi đó $IL \subseteq I \cap L = 0$, nên $I (LR) = 0$. Hai iđêan $I \neq 0$ và $LR$ có tích bằng $0$, nên $LR = 0$, và $L = 0$ vì $1 \in R$. Bây giờ @thm:gold-regular-element cho một phần tử chính quy trong $I$.
:::

::: solution exr:gold-triangular
Viết $(a, b, c)$ cho ma trận có các hàng $(a, b)$ và $(0, c)$. Khi đó $(a, b, c)(x, y, z) = (ax, ay + bz, cz)$.

Phía phải. Các tập $N_1 = \{ (0, b, 0) \}$ và $N_2 = \{ (a, b, 0) \}$ là các iđêan phải, và $0 \subset N_1 \subset N_2 \subset T$. Trong $N_1$, ta có $(0, b, 0)(x, y, z) = (0, bz, 0)$ với $z \in \mathbb{R}$, nên $N_1 \cong \mathbb{R}$ trên $\mathbb{R}$ là đơn. Trên $N_2 / N_1 \cong \mathbb{Q}$, phần tử $(x, y, z)$ tác động bằng $x \in \mathbb{Q}$, nên môđun này đơn. Trên $T / N_2 \cong \mathbb{R}$, nó tác động bằng $z \in \mathbb{R}$, nên môđun này đơn. Vậy $T_T$ có độ dài $3$, và $T$ là Noether phải theo A6, @thm:flen-finite-length.

Phía trái. Với một $\mathbb{Q}$-không gian con $V$ của $\mathbb{R}$, tập $L_V = \{ (0, b, 0) : b \in V \}$ là một iđêan trái, vì $(x, y, z)(0, b, 0) = (0, xb, 0)$ với $x \in \mathbb{Q}$. Mỗi $\mathbb{Q}^n$ đếm được còn $\mathbb{R}$ thì không, nên $\mathbb{R}$ có vô hạn số $b_1, b_2, \ldots$ độc lập tuyến tính trên $\mathbb{Q}$. Các iđêan trái $L_{\mathbb{Q} b_i}$ tạo thành một tổng trực tiếp vô hạn. Vậy $T$ không Goldie trái.
:::

::: solution exr:gold-injective
Vành $R$ khác không và nửa nguyên tố, nên @thm:gold-goldie áp dụng được. Viết $C$ cho tập các phần tử chính quy của nó.

Tính cốt yếu. Cho $M \neq 0$ là một $R$-môđun con của $Q$, và $0 \neq q \in M$. Viết $q = s^{-1} r$ với $s \in C$. Khi đó $sq = r$ nằm trong $M \cap R$, và $r \neq 0$ vì $s$ khả nghịch. Vậy $M \cap R \neq 0$.

Tính nội xạ. Ta dùng tiêu chuẩn Baer, A6, @thm:injf-baer. Cho $I$ là một iđêan trái và $f \colon I \to Q$ là một đồng cấu. Gọi $C'$ là một phần bù của $I$, theo @prop:gold-complement, và mở rộng $f$ bằng $0$ trên $C'$ thành $g \colon E = I \oplus C' \to Q$. Khi đó $E \subseteq_e R$, nên $E$ chứa một $c \in C$ nào đó, theo @thm:gold-regular-element.

Cho $x \in E$. Viết $x c^{-1} = s^{-1} r$ với $s \in C$ và $r \in R$, để $sx = rc$. Vì $c \in E$, ta cũng có $rc \in E$, và $s g(x) = g(sx) = g(rc) = r g(c)$. Vậy $g(x) = s^{-1} r g(c) = x c^{-1} g(c)$. Đặt $q_0 = c^{-1} g(c)$. Khi đó $x \mapsto x q_0$ là một đồng cấu $R \to Q$ mở rộng $f$. Vậy $Q$ là nội xạ.

Chứng minh không hề dùng tính nguyên tố của $R$, nên kết quả đúng với mọi vành nửa nguyên tố Goldie trái $R \neq 0$. Lesieur và Croisot chứng minh trường hợp nguyên tố, là Théorème 12 trong bài báo của họ.
:::

::: solution exr:gold-lean
```lean
example {R M : Type*} [Ring R] [AddCommGroup M] [Module R M]
    (N E : Submodule R M)
    (hNE : ∀ L : Submodule R M, L ≤ E → L ≠ ⊥ → N ⊓ L ≠ ⊥)
    (hE : ∀ L : Submodule R M, L ≠ ⊥ → E ⊓ L ≠ ⊥) :
    ∀ L : Submodule R M, L ≠ ⊥ → N ⊓ L ≠ ⊥ := by
  intro L hL
  have h2 : N ⊓ (E ⊓ L) ≠ ⊥ := hNE (E ⊓ L) inf_le_left (hE L hL)
  intro h
  apply h2
  rw [eq_bot_iff] at h ⊢
  exact le_trans (inf_le_inf_left N inf_le_right) h
```

Chứng minh này chính là chứng minh của @prop:gold-essential-rules[1]. Môđun con $E \cap L$ khác $0$ và nằm trong $E$, nên $N \cap (E \cap L) \neq 0$. Môđun con này nằm trong $N \cap L$, nên $N \cap L \neq 0$.
:::
