---
title: "Tương đẳng"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/04-alc-congruences.md
source_hash: "3f912612"
translator: agent
reviewed_by: ""
---

Trong mục này, $A$ là một đại số của một ngôn ngữ $\mathcal{L}$. Ta viết các tương đẳng là $\theta$, $\varphi$ và $\psi$, và $\Delta_A$ là quan hệ bằng nhau trên $A$.

::: definition def:alc-congruence (Tương đẳng) {lean="none: Mathlib has Con for types with a multiplication at commit fc4f59e577f, and FirstOrder.Language.Prestructure for a setoid on a general structure; the tie waits for Math3/A14/Ch06Congruences.lean"}
Một **tương đẳng của đại số** $A$ là một [[equivalence-relation|quan hệ tương đương]] $\theta$ trên $A$ sao cho từ $a_1 \mathrel{\theta} b_1, \dots, a_n \mathrel{\theta} b_n$ suy ra
$$ F(a_1, \dots, a_n) \mathrel{\theta} F(b_1, \dots, b_n) $$ {#eq:alc-compatible}
với mỗi ký hiệu phép toán $n$-ngôi $F$. Tập các tương đẳng của $A$ là $\operatorname{Con} A$, sắp thứ tự theo quan hệ bao hàm. Tập này chứa $\Delta_A$ và $\nabla_A = A^2$.
:::

Hạt nhân của một đồng cấu $h \colon A \to B$ là một tương đẳng. Nó là một quan hệ tương đương, và $h(a_i) = h(b_i)$ với mọi $i$ cho $h(F(a_1, \dots, a_n)) = h(F(b_1, \dots, b_n))$ theo @eq:alc-hom.

Với một ký hiệu phép toán $n$-ngôi $F$ có $n \ge 1$, một vị trí $j$ và các phần tử $e_1, \dots, e_n$, ánh xạ $x \mapsto F(e_1, \dots, e_{j-1}, x, e_{j+1}, \dots, e_n)$ là một *phép tịnh tiến cơ bản* của $A$.

::: lemma lem:alc-one-place (Mỗi lần một vị trí) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Một quan hệ tương đương $\theta$ trên $A$ là một tương đẳng khi và chỉ khi, với mỗi phép tịnh tiến cơ bản $s$, từ $a \mathrel{\theta} b$ suy ra $s(a) \mathrel{\theta} s(b)$.
:::

::: proof
Nếu $\theta$ là một tương đẳng, áp dụng @eq:alc-compatible với $e_i \mathrel{\theta} e_i$ ở các vị trí khác $j$. Ngược lại, cho $a_i \mathrel{\theta} b_i$ với mọi $i$. Thay đổi mỗi lần một đối số:
$$ F(a_1, a_2, \dots, a_n) \mathrel{\theta} F(b_1, a_2, \dots, a_n) \mathrel{\theta} \cdots \mathrel{\theta} F(b_1, \dots, b_n) . $$
Mỗi bước là một phép tịnh tiến cơ bản, và tính bắc cầu cho @eq:alc-compatible. Với một hằng, @eq:alc-compatible nói rằng $c \mathrel{\theta} c$.
:::

::: definition def:alc-quotient (Đại số thương) {lean="none: Mathlib has Con.Quotient and FirstOrder.Language.quotientStructure at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $\theta \in \operatorname{Con} A$. Viết $a/\theta$ cho lớp của $a$ (F1 viết $[a]$). **Đại số thương** $A/\theta$ là [[quotient-set|tập thương]] cùng với các phép toán
$$ F^{A/\theta}(a_1/\theta, \dots, a_n/\theta) = F^A(a_1, \dots, a_n)/\theta . $$
*Ánh xạ tự nhiên* $\nu_\theta \colon A \to A/\theta$ biến $a$ thành $a/\theta$.
:::

Các phép toán được định nghĩa tốt theo @eq:alc-compatible và @prop:well-defined-quotient-map. Định nghĩa nói rằng $\nu_\theta$ là một đồng cấu. Nó là toàn ánh, và hạt nhân của nó là $\theta$. Vậy các tương đẳng của $A$ chính là các hạt nhân của các đồng cấu đi ra từ $A$.

## Nhóm, vành và dàn

Cho $G$ là một nhóm và $\theta \in \operatorname{Con} G$. Khi đó $a \mathrel{\theta} b$ khi và chỉ khi $a^{-1} b \mathrel{\theta} 1$: nhân bên trái với $a^{-1}$, và nhân trở lại bên trái với $a$. Vậy lớp $1/\theta$ xác định $\theta$. Ngoài ra $\theta \subseteq \varphi$ khi và chỉ khi $1/\theta \subseteq 1/\varphi$. @exr:alc-group-class chỉ ra rằng các lớp $1/\theta$ chính là các nhóm con chuẩn tắc (@def:hom-normal). Với các vành, ta cho chứng minh đầy đủ.

::: proposition prop:alc-rings-ideals (Tương đẳng của một vành) {lean="none: Mathlib has RingCon and Ideal.Quotient.mk at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $R$ là một vành và $\theta \in \operatorname{Con} R$. Khi đó $0/\theta$ là một iđêan, và $a \mathrel{\theta} b$ khi và chỉ khi $a - b \in 0/\theta$. Với một iđêan $I$, quan hệ $\theta_I = \{ (a, b) : a - b \in I \}$ là một tương đẳng thỏa mãn $0/\theta_I = I$. Vậy $\theta \mapsto 0/\theta$ là một song ánh từ $\operatorname{Con} R$ lên tập các iđêan của $R$, và $\theta \subseteq \varphi$ khi và chỉ khi $0/\theta \subseteq 0/\varphi$.
:::

::: proof
Cho $I = 0/\theta$. Nếu $a \mathrel{\theta} b$, cộng $-b$ vào cả hai vế: $a - b \mathrel{\theta} 0$. Nếu $a - b \mathrel{\theta} 0$, cộng $b$: $a \mathrel{\theta} b$. Cho $a, b \in I$ và $r \in R$. Khi đó $a + b \mathrel{\theta} 0 + 0 = 0$, $-a \mathrel{\theta} -0 = 0$, $ra \mathrel{\theta} r0 = 0$ và $ar \mathrel{\theta} 0$. Vậy $I$ là một iđêan (@def:rng-ideal).

Cho $I$ là một iđêan. Khi đó $\theta_I$ có tính phản xạ vì $0 \in I$, đối xứng vì $-I = I$, và bắc cầu vì $I + I \subseteq I$. Cho $a - a' \in I$ và $b - b' \in I$. Khi đó $(a + b) - (a' + b')$ và $(-a) - (-a')$ nằm trong $I$, và phần tử sau cũng vậy:
$$ ab - a'b' = a(b - b') + (a - a')b' . $$
Các hằng $0$ và $1$ không cần kiểm tra gì. Vậy $\theta_I$ là một tương đẳng, và $0/\theta_I = I$. Phần thứ nhất cho $\theta = \theta_{0/\theta}$, nên hai ánh xạ là ngược của nhau. Cả hai đều bảo toàn quan hệ bao hàm.
:::

Cùng chứng minh đó, với $rx$ ở chỗ của các tích, cho tương ứng giữa các tương đẳng của một môđun và các môđun con của nó.

::: example ex:alc-z-congruences (Các số nguyên như một vành và như một nhóm)
Các iđêan của $\mathbb{Z}$ là các nhóm con $n\mathbb{Z}$ với $n \ge 0$ (@thm:cos-subgroups-of-z), vì $r \cdot nk = n(rk)$. Theo @prop:alc-rings-ideals, các tương đẳng của vành $\mathbb{Z}$ là các quan hệ $a \equiv b \pmod n$.

Nhóm $(\mathbb{Z}, +, -, 0)$ có cùng các tương đẳng đó, theo @exr:alc-group-class, vì các nhóm con của nó là cùng các tập $n\mathbb{Z}$.

Trong vị nhóm $(\mathbb{N}, +)$, vốn không phải là một nhóm, lớp của $0$ không xác định $\theta$. Đặt $a \mathrel{\theta} b$ khi $a = b$ hoặc $a, b \ge 5$. Nếu $a, b \ge 5$, thì $a + c, b + c \ge 5$, nên $\theta$ là một tương đẳng. Lớp chứa $0$ của $\theta$ là $\{0\}$, giống như với $\Delta_{\mathbb{N}}$.
:::

Giao của các tương đẳng là một tương đẳng, vì mỗi điều kiện của @def:alc-congruence vẫn đúng khi lấy giao. Vậy $\operatorname{Con} A$ là một hệ tập đóng trên $A^2$ (@def:ltc-closure-system), và là một dàn đầy đủ có phép giao là giao của các tập (@thm:ltc-closure-correspondence).

::: definition def:alc-cg (Tương đẳng sinh bởi một tập) {lean="none: Mathlib has conGen for types with a multiplication at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Với $X \subseteq A^2$, tương đẳng *sinh bởi* $X$ là tương đẳng nhỏ nhất $\operatorname{Cg}^A(X)$ chứa $X$. **Tương đẳng chính** của $a, b \in A$ là $\operatorname{Cg}^A(a, b) = \operatorname{Cg}^A(\{(a, b)\})$.
:::

Với các dàn, có hai sự kiện giúp giảm bớt công việc.

::: proposition prop:alc-lattice-classes (Các lớp trong một dàn) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $L$ là một dàn và $\theta \in \operatorname{Con} L$.

1. Mỗi lớp của $\theta$ là một dàn con lồi: nếu $x \mathrel{\theta} z$ và $x \le y \le z$, thì $y \mathrel{\theta} x$.
2. $a \mathrel{\theta} b$ khi và chỉ khi $a \wedge b \mathrel{\theta} a \vee b$.
:::

::: proof
(1) Ở đây $y = y \vee x \mathrel{\theta} y \vee z = z$, nên $y \mathrel{\theta} z \mathrel{\theta} x$. (2) Nếu $a \mathrel{\theta} b$, thì $a \vee b \mathrel{\theta} a \vee a = a$, và theo đối ngẫu $a \wedge b \mathrel{\theta} a$. Vậy $a \wedge b \mathrel{\theta} a \mathrel{\theta} a \vee b$. Ngược lại, $a$ và $b$ nằm giữa $a \wedge b$ và $a \vee b$, nên (1) đặt chúng vào cùng một lớp.
:::

Cho $C$ là một xích. Mỗi phân hoạch của $C$ thành các khoảng là hạt nhân của ánh xạ lên xích các khối của nó. Ánh xạ này bảo toàn thứ tự, nên nó bảo toàn phần tử lớn nhất và phần tử nhỏ nhất của mỗi cặp. Theo (1), các tương đẳng của $C$ chính là các phân hoạch của nó thành các khoảng. Xích có $n$ phần tử có $2^{n-1}$ tương đẳng: chọn những cặp phần tử kề nhau nào nằm trong cùng một lớp.

::: example ex:alc-n5-congruences (Năm tương đẳng của N5)
Cho $N_5$ có $0 < a < b < 1$ và $c$, với $a \wedge c = b \wedge c = 0$ và $a \vee c = b \vee c = 1$. Một ánh xạ từ $N_5$ bảo toàn thứ tự là một đồng cấu dàn nếu nó bảo toàn $x \vee c$ và $x \wedge c$ với $x = a, b$. Các cặp khác so sánh được với nhau. Ba ánh xạ sau thỏa mãn kiểm tra này:
$$ \alpha = \ker\,(N_5 \to \mathbf{2} \times \mathbf{2}), \quad \beta = \ker\,(N_5 \to \mathbf{2}), \quad \gamma = \ker\,(N_5 \to \mathbf{2}) . $$
Ánh xạ thứ nhất biến $0 \mapsto (0,0)$, $a, b \mapsto (1,0)$, $c \mapsto (0,1)$ và $1 \mapsto (1,1)$. Ánh xạ thứ hai biến $0, a, b$ thành $0$, và ánh xạ thứ ba biến $0, c$ thành $0$. Vậy các lớp là $\{a, b\}, \{0\}, \{c\}, \{1\}$ với $\alpha$, rồi $\{0, a, b\}, \{c, 1\}$ với $\beta$, và $\{0, c\}, \{a, b, 1\}$ với $\gamma$. @fig:alc-quotient cho thấy $\alpha$ và đại số thương của nó.

Theo @prop:alc-lattice-classes, mỗi $\theta \ne \Delta$ chứa một cặp $x < y$. Ta tìm $\operatorname{Cg}(x, y)$ với tám cặp như thế. Mỗi dòng áp dụng phép hội hoặc phép giao với một phần tử cho các cặp trong $\operatorname{Cg}(x, y)$. Khi các cặp tìm được cho các lớp của một tương đẳng đã nêu ở trên, tương đẳng đó là $\operatorname{Cg}(x, y)$:

- $\operatorname{Cg}(a, b) = \alpha$, vì $\alpha$ chỉ gộp $a$ và $b$ vào một lớp;
- $(0, a) \vee c = (c, 1)$ và sau đó $(c, 1) \wedge b = (0, b)$, nên $\operatorname{Cg}(0, a) = \beta$;
- $(0, b) \wedge a = (0, a)$ và $(c, 1) \wedge b = (0, b)$, nên $\operatorname{Cg}(0, b) = \operatorname{Cg}(c, 1) = \beta$;
- $(0, c) \vee a = (a, 1)$ và $(0, c) \vee b = (b, 1)$, nên $\operatorname{Cg}(0, c) = \gamma$;
- $(a, 1) \wedge c = (0, c) = (b, 1) \wedge c$, nên $\operatorname{Cg}(a, 1) = \operatorname{Cg}(b, 1) = \gamma$;
- $\operatorname{Cg}(0, 1) = \nabla$, theo tính lồi.

Một tương đẳng là hội của các tương đẳng chính của các cặp của nó. Vậy mỗi $\theta \ne \Delta$ là hội của một số tương đẳng trong $\alpha$, $\beta$, $\gamma$ và $\nabla$. Bốn tương đẳng này đóng với phép hội. Thật vậy, $\alpha \subseteq \beta$ và $\alpha \subseteq \gamma$, nên $\alpha \vee \beta = \beta$ và $\alpha \vee \gamma = \gamma$. Ngoài ra $\beta \vee \gamma$ chứa $(0, a)$ và $(a, 1)$, nên nó chứa $(0, 1)$ và bằng $\nabla$ theo tính lồi. Cuối cùng, $\beta \cap \gamma$ có các lớp của $\alpha$. Vậy $\operatorname{Con} N_5 = \{\Delta, \alpha, \beta, \gamma, \nabla\}$, với $\Delta < \alpha < \beta, \gamma < \nabla$ (@fig:alc-n5-congruences).

Iđêan $\{0\}$ của dàn là lớp của $0$ với cả $\Delta$ và $\alpha$. Iđêan $\{0, a\}$ không là lớp của tương đẳng nào. Vậy các iđêan và các tương đẳng của một dàn không tương ứng với nhau.
:::

::: figure fig:alc-quotient {fig=a14-alc-quotient width=0.7}
Tương đẳng $\alpha$ của $N_5$ gộp $a$ và $b$ vào một lớp (bên trái). Đại số thương $N_5/\alpha$ của nó là $\mathbf{2} \times \mathbf{2}$ (bên phải). Ánh xạ tự nhiên biến mỗi phần tử thành lớp của nó.
:::

::: figure fig:alc-n5-congruences {fig=a14-alc-n5-congruences width=0.95}
Năm tương đẳng của $N_5$, với các lớp được tô màu: $\Delta$, $\alpha$, $\beta$, $\gamma$ và $\nabla$. Ô cuối cùng cho thấy dàn $\operatorname{Con} N_5$.
:::

## Mô tả của Mal'cev

Các xích ảnh qua đa thức cho mỗi tương đẳng chính.

::: definition def:alc-polynomial (Đa thức một ngôi) {lean="none: Mathlib has FirstOrder.Language.Term.realize at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $t(x, y_1, \dots, y_k)$ là một hạng thức của $\mathcal{L}$ (@def:fol-term) và $c_1, \dots, c_k \in A$. Ánh xạ $p(x) = t^A(x, c_1, \dots, c_k)$ là một **đa thức một ngôi** của $A$.
:::

Trong một dàn, $(x \vee c) \wedge d$ là một đa thức một ngôi. Các phép tịnh tiến cơ bản, các ánh xạ hằng và ánh xạ đồng nhất là các đa thức một ngôi. Hợp thành của hai đa thức một ngôi lại là một đa thức một ngôi: thế hạng thức này vào hạng thức kia.

::: lemma lem:alc-polynomial (Đa thức tương thích với tương đẳng) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $\theta \in \operatorname{Con} A$ và $a \mathrel{\theta} b$. Khi đó $p(a) \mathrel{\theta} p(b)$ với mỗi đa thức một ngôi $p$.
:::

::: proof
Bằng quy nạp theo hạng thức $t$, với @prop:fol-term-value cho các giá trị của nó. Với $t = x$, khẳng định là $a \mathrel{\theta} b$. Với $t = y_j$, khẳng định là $c_j \mathrel{\theta} c_j$. Với $t = F(t_1, \dots, t_n)$, khẳng định suy ra từ các khẳng định cho các $t_i$ và @eq:alc-compatible.
:::

::: proposition prop:alc-principal (Mô tả của Mal'cev) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $a, b, c, d \in A$. Khi đó $(c, d) \in \operatorname{Cg}^A(a, b)$ khi và chỉ khi có các phần tử $c = z_0, z_1, \dots, z_m = d$ và các đa thức một ngôi $p_1, \dots, p_m$ thỏa mãn
$$ \{ z_{i-1}, z_i \} = \{ p_i(a), p_i(b) \} \quad \text{với } 1 \le i \le m . $$ {#eq:alc-malcev}
:::

::: proof
Cho $\rho$ là tập các cặp $(c, d)$ được nối bởi một xích như thế. Mỗi bước của một xích nằm trong $\operatorname{Cg}(a, b)$ theo @lem:alc-polynomial, nên $\rho \subseteq \operatorname{Cg}(a, b)$ theo tính bắc cầu. Với bao hàm thức kia, ta chứng minh rằng $\rho$ là một tương đẳng chứa $(a, b)$.

Xích $a, b$ với $p_1(x) = x$ cho $(a, b) \in \rho$. Xích với $m = 0$ cho $(c, c) \in \rho$. Đảo ngược một xích cho tính đối xứng, và ghép hai xích nối đuôi nhau cho tính bắc cầu. Vậy $\rho$ là một quan hệ tương đương. Cho $s$ là một phép tịnh tiến cơ bản và $(c, d) \in \rho$, với một xích như trong @eq:alc-malcev. Khi đó $s(z_0), \dots, s(z_m)$ là một xích từ $s(c)$ đến $s(d)$, với các đa thức một ngôi $s \circ p_i$. Vậy $(s(c), s(d)) \in \rho$. Theo @lem:alc-one-place, $\rho$ là một tương đẳng.
:::

Burris và Sankappanavar chứng minh mô tả này bằng các hạng thức và một danh sách tham số [@burrissankappanavar1981, Chapter V, Lemma 3.1, p. 221].

::: example ex:alc-cg-chain (Các tương đẳng chính của xích 5)
Cho $\mathbf{5}$ là dàn $0 < 1 < 2 < 3 < 4$. Với $i \le j$, đa thức $p(x) = (x \vee i) \wedge j$ có $p(0) = i$ và $p(4) = j$. Vậy mỗi $(i, j)$ nằm trong $\operatorname{Cg}(0, 4)$ nhờ một xích có một bước, và $\operatorname{Cg}(0, 4) = \nabla$.

Tiếp theo, $\operatorname{Cg}(1, 3)$ chứa $(1, 2)$, với $p(x) = x \wedge 2$, và $(2, 3)$, với $p(x) = x \vee 2$. Phân hoạch $\{0\}, \{1, 2, 3\}, \{4\}$ là một phân hoạch thành các khoảng, nên nó là một tương đẳng. Vậy nó là $\operatorname{Cg}(1, 3)$. @fig:alc-malcev-chain cho thấy một xích trong trường hợp tổng quát, và bước đi từ $(0, 4)$ đến $(1, 3)$.
:::

::: figure fig:alc-malcev-chain {fig=a14-alc-malcev-chain width=0.85}
Bên trái: một xích Mal'cev từ $c$ đến $d$. Mỗi bước là ảnh $\{p_i(a), p_i(b)\}$ của cặp $\{a, b\}$ qua một đa thức một ngôi. Bên phải: trong xích $\mathbf{5}$, đa thức $(x \vee 1) \wedge 3$ biến $0$ và $4$ thành $1$ và $3$.
:::

::: check chk:alc-congruences

1. Đặt $a \mathrel{\theta} b$ trên $\mathbb{Z}$ khi $a = b$ hoặc cả $a$ và $b$ đều lẻ. $\theta$ có phải là một tương đẳng của $(\mathbb{Z}, +)$ không?
2. Hãy liệt kê bốn tương đẳng của xích $\mathbf{3}$, và tìm $\operatorname{Cg}(0, 2)$.
:::
