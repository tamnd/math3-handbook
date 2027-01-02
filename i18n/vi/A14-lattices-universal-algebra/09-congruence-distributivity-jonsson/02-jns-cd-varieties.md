---
title: "Các đa tạp có tương đẳng phân phối và các hạng thức Jónsson"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/02-jns-cd-varieties.md
source_hash: "d3def094"
translator: agent
reviewed_by: ""
---

Như trong Chương 8, $x$, $y$ và $z$ là các biến phân biệt. Ta đọc một hạng thức $t \in T(\{x, y, z\})$ như một hạng thức theo ba biến, theo thứ tự này. Với một đại số $A$ và $a, b, c \in A$, ta viết $t(a, b, c)$ thay cho $t^A(a, b, c)$. Các giao trong $\operatorname{Con} A$ là các giao của tập hợp, theo @thm:alc-con-algebraic (1).

::: definition def:jns-cd-variety (Đa tạp có tương đẳng phân phối) {lean="none: Mathlib has DistribLattice at commit fc4f59e577f, but no congruence lattice of an algebra; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Một đại số $A$ *có tương đẳng phân phối* khi $\operatorname{Con} A$ là một dàn phân phối (@def:mdi-distributive). Một đa tạp $\mathcal{V}$ là một **đa tạp có tương đẳng phân phối** khi mỗi thành viên của $\mathcal{V}$ có tương đẳng phân phối.
:::

Trong mọi dàn, $x \wedge (y \vee z) \geq (x \wedge y) \vee (x \wedge z)$, vì cả hai số hạng của hội đều nằm dưới $x$ và dưới $y \vee z$. Vậy $A$ có tương đẳng phân phối khi và chỉ khi
$$ \theta \cap (\varphi \vee \psi) \subseteq (\theta \cap \varphi) \vee (\theta \cap \psi) \qquad\text{với mọi } \theta, \varphi, \psi \in \operatorname{Con} A . $$ {#eq:jns-cd-inclusion}

::: example ex:jns-groups (Nhóm không có tương đẳng phân phối)
Cho $V = \{1, u, v, uv\}$ là nhóm bốn Klein. Theo @exr:alc-group-class, $\operatorname{Con} V$ đẳng cấu với dàn các nhóm con chuẩn tắc của $V$. Vì $V$ là nhóm abel, đó là tất cả các nhóm con của nó, và chúng lập thành $M_3$ (@ex:mdi-klein). Vậy $\operatorname{Con} V$ không phân phối, và cả các nhóm lẫn các nhóm abel đều không lập thành một đa tạp có tương đẳng phân phối. Điều tương tự đúng cho vành: @exr:jns-rings-not-cd cho một vành mà các iđêan của nó chứa một bản sao của $M_3$.
:::

## Hạng thức đa số

::: definition def:jns-majority-term (Hạng thức đa số) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Một hạng thức $m \in T(\{x, y, z\})$ là một **hạng thức đa số** cho một lớp $\mathcal{K}$ khi
$$ \mathcal{K} \models m(x, x, y) \approx x, \qquad \mathcal{K} \models m(x, y, x) \approx x, \qquad \mathcal{K} \models m(y, x, x) \approx x . $$ {#eq:jns-majority}
Một phép toán ba ngôi trên một tập là một *phép toán đa số* khi nó thỏa mãn ba phương trình này với mọi phần tử.
:::

Vậy $m$ trả về giá trị xuất hiện ít nhất hai lần trong các đối số của nó. Theo @lem:hsp-renaming, tên của các biến không quan trọng.

::: proposition prop:jns-majority-cd (Hạng thức đa số cho tính phân phối) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
1. Một đa tạp có một hạng thức đa số thì có tương đẳng phân phối.
2. Trung vị $m = (x \wedge y) \vee (y \wedge z) \vee (z \wedge x)$ là một hạng thức đa số cho các dàn.
3. Các dàn lập thành một đa tạp có tương đẳng phân phối, và các đại số Boole cũng vậy.
:::

::: proof
(1) Cho $m$ là một hạng thức đa số cho $\mathcal{V}$, và cho $A \in \mathcal{V}$ và $\theta, \varphi, \psi \in \operatorname{Con} A$. Ta chứng minh @eq:jns-cd-inclusion. Cho $(a, c) \in \theta \cap (\varphi \vee \psi)$. Theo @eq:alc-join, có một xích $a = b_0, b_1, \dots, b_k = c$ trong đó mỗi bước $(b_{j-1}, b_j)$ nằm trong $\varphi$ hoặc trong $\psi$. Đặt $e_j = m(a, b_j, c)$. Khi đó $c \mathrel{\theta} a$ và @prop:hsp-term-preserved (2) cho
$$ e_j = m(a, b_j, c) \mathrel{\theta} m(a, b_j, a) = a . $$
Vậy mọi $e_j$ nằm trong lớp của $a$ đối với $\theta$, và $e_{j-1} \mathrel{\theta} e_j$. Các phần tử $e_{j-1} = m(a, b_{j-1}, c)$ và $e_j = m(a, b_j, c)$ chỉ khác nhau ở đối số giữa, nên $e_{j-1} \mathrel{\varphi} e_j$ khi $b_{j-1} \mathrel{\varphi} b_j$, và $e_{j-1} \mathrel{\psi} e_j$ khi $b_{j-1} \mathrel{\psi} b_j$. Do đó mỗi bước từ $e_{j-1}$ đến $e_j$ nằm trong $\theta \cap \varphi$ hoặc trong $\theta \cap \psi$. Cuối cùng, $e_0 = m(a, a, c) = a$ và $e_k = m(a, c, c) = c$. Vậy $(a, c) \in (\theta \cap \varphi) \vee (\theta \cap \psi)$.

(2) Trong mỗi dàn, tính lũy đẳng, tính giao hoán và tính hấp thụ cho
$$ m(x, x, y) = x \vee (x \wedge y) = x, \quad m(x, y, x) = (x \wedge y) \vee x = x, \quad m(y, x, x) = (y \wedge x) \vee x = x . $$

(3) Theo (2) và (1), các dàn lập thành một đa tạp có tương đẳng phân phối. Một đại số Boole là một dàn có thêm các phép toán, nên $m$ cũng là một hạng thức đa số cho các đại số Boole.
:::

Burris và Sankappanavar chứng minh phần (1) theo cùng cách, và họ dùng trung vị đối ngẫu $(x \vee y) \wedge (x \vee z) \wedge (y \vee z)$ cho dàn [@burrissankappanavar1981, Chapter II, Theorem 12.3, p. 79]. @exr:jns-median-majority so sánh hai trung vị này.

## Các hạng thức Jónsson

Một hạng thức đa số là một hạng thức với ba đồng nhất thức. Jónsson tìm ra một xích các hạng thức làm cùng công việc đó cho mọi đa tạp có tương đẳng phân phối.

::: definition def:jns-jonsson-terms (Các hạng thức Jónsson) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $n \geq 1$. Các hạng thức $t_0, t_1, \dots, t_n \in T(\{x, y, z\})$ là **các hạng thức Jónsson** cho một lớp $\mathcal{K}$ khi $\mathcal{K}$ thỏa mãn các đồng nhất thức sau:
$$ \begin{aligned} & t_0 \approx x, \quad t_n \approx z, \quad t_i(x, y, x) \approx x \ (0 \leq i \leq n), \\ & t_i(x, x, y) \approx t_{i+1}(x, x, y) \ (i < n \text{ chẵn}), \quad t_i(x, y, y) \approx t_{i+1}(x, y, y) \ (i < n \text{ lẻ}) . \end{aligned} $$ {#eq:jns-jonsson-identities}
:::

Nếu $m$ là một hạng thức đa số, thì $x$, $m$, $z$ là các hạng thức Jónsson với $n = 2$. Thật vậy, các đồng nhất thức cho $i = 0$ và $i = 1$ là $x \approx m(x, x, y)$ và $m(x, y, y) \approx y$. Đồng nhất thức $t_i(x, y, x) \approx x$ là một phần của @eq:jns-majority khi $i = 1$, và nó hiển nhiên khi $i = 0, 2$.

Với đại số tự do $F = F_{\mathcal{V}}(\{x, y, z\})$ của một đa tạp $\mathcal{V}$, đặt
$$ \eta_{xy} = \operatorname{Cg}^F(\bar{x}, \bar{y}), \qquad \eta_{xz} = \operatorname{Cg}^F(\bar{x}, \bar{z}), \qquad \eta_{yz} = \operatorname{Cg}^F(\bar{y}, \bar{z}) . $$

Kế hoạch của chứng minh tiếp theo đi theo định lý Mal'cev. Tính phân phối trong $F$ đặt $(\bar{x}, \bar{z})$ vào hội của $\eta_{xz} \cap \eta_{xy}$ và $\eta_{xz} \cap \eta_{yz}$. Một xích cho hội này đi qua các lớp của các hạng thức $t_0, \dots, t_n$. Mỗi bước của xích cho một đồng nhất thức của @eq:jns-jonsson-identities theo @lem:mlc-substitution. Ngược lại, các đồng nhất thức chuyển một xích cho $\varphi \vee \psi$ vào $\theta$, từng bước một, như trong @prop:jns-majority-cd.

::: theorem thm:jns-jonsson-terms (Định lý Jónsson về các hạng thức) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $\mathcal{V}$ là một đa tạp và $F = F_{\mathcal{V}}(\{x, y, z\})$. Các khẳng định sau tương đương:

(a) $\mathcal{V}$ có tương đẳng phân phối;

(b) $(\bar{x}, \bar{z}) \in (\eta_{xz} \cap \eta_{xy}) \vee (\eta_{xz} \cap \eta_{yz})$ trong $\operatorname{Con} F$;

(c) $\mathcal{V}$ có các hạng thức Jónsson.
:::

::: proof
(a) $\Rightarrow$ (b). Theo @thm:hsp-free-universal (1), $F \in \mathsf{SP}(\mathcal{V}) = \mathcal{V}$, nên $\operatorname{Con} F$ phân phối. Ta có $\bar{x} \mathrel{\eta_{xy}} \bar{y} \mathrel{\eta_{yz}} \bar{z}$, nên $(\bar{x}, \bar{z}) \in \eta_{xz} \cap (\eta_{xy} \vee \eta_{yz})$. Áp dụng @eq:mdi-d1 trong $\operatorname{Con} F$.

(b) $\Rightarrow$ (c). Đặt $\xi = \eta_{xz} \cap \eta_{xy}$ và $\zeta = \eta_{xz} \cap \eta_{yz}$. Theo @eq:alc-join, có một xích từ $\bar{x}$ đến $\bar{z}$ trong đó mỗi bước nằm trong $\xi$ hoặc trong $\zeta$. Hai bước liên tiếp trong cùng một quan hệ gộp lại thành một bước, theo tính bắc cầu. Một phần tử lặp lại thêm một bước trong quan hệ nào cũng được, vì $\xi$ và $\zeta$ phản xạ. Vậy có một xích $\bar{x} = w_0, w_1, \dots, w_n = \bar{z}$ với $n \geq 1$ trong đó $(w_i, w_{i+1}) \in \xi$ với $i$ chẵn và $(w_i, w_{i+1}) \in \zeta$ với $i$ lẻ. Mỗi phần tử của $F$ là lớp của một hạng thức, nên $w_i = \bar{t}_i$ với ít nhất một $t_i \in T(\{x, y, z\})$. Lấy $t_0 = x$ và $t_n = z$.

Ta đọc ra các đồng nhất thức từ xích bằng @lem:mlc-substitution. Cho $i < n$ chẵn. Khi đó $(\bar{t}_i, \bar{t}_{i+1}) \in \xi \subseteq \eta_{xy}$. Đồng cấu biến $x, y, z$ thành $x, x, z$ đồng nhất $x$ với $y$, nên $\mathcal{V} \models t_i(x, x, z) \approx t_{i+1}(x, x, z)$. Cho $i < n$ lẻ. Khi đó $(\bar{t}_i, \bar{t}_{i+1}) \in \zeta \subseteq \eta_{yz}$, và đồng cấu biến $x, y, z$ thành $x, z, z$ cho $\mathcal{V} \models t_i(x, z, z) \approx t_{i+1}(x, z, z)$. Đổi tên $z$ thành $y$ trong cả hai đồng nhất thức theo @lem:hsp-renaming. Cuối cùng, mỗi bước của xích nằm trong $\eta_{xz}$, nên $(\bar{x}, \bar{t}_i) \in \eta_{xz}$ với mỗi $i$. Đồng cấu biến $x, y, z$ thành $x, y, x$ cho $\mathcal{V} \models x \approx t_i(x, y, x)$.

(c) $\Rightarrow$ (a). Cho $t_0, \dots, t_n$ là các hạng thức Jónsson cho $\mathcal{V}$. Cho $A \in \mathcal{V}$, cho $\theta, \varphi, \psi \in \operatorname{Con} A$, và đặt $\rho = (\theta \cap \varphi) \vee (\theta \cap \psi)$. Ta chứng minh @eq:jns-cd-inclusion. Cho $(a, c) \in \theta \cap (\varphi \vee \psi)$, với một xích $a = b_0, \dots, b_k = c$ như trong @eq:alc-join. Cố định $i$. Như trong chứng minh của @prop:jns-majority-cd,
$$ t_i(a, b_j, c) \mathrel{\theta} t_i(a, b_j, a) = a \qquad (0 \leq j \leq k) , $$
và mỗi cặp phần tử liên tiếp $t_i(a, b_{j-1}, c)$, $t_i(a, b_j, c)$ nằm trong $\theta \cap \varphi$ hoặc trong $\theta \cap \psi$. Vậy $(t_i(a, a, c), t_i(a, c, c)) \in \rho$ với mỗi $i$.

Bằng quy nạp theo $i$, ta chứng minh rằng $a \mathrel{\rho} t_i(a, a, c)$ và $a \mathrel{\rho} t_i(a, c, c)$. @fig:jns-jonsson-chain minh họa phép quy nạp này. Với $i = 0$, cả hai phần tử đều là $a$, vì $t_0 \approx x$. Cho $i < n$ chẵn. Khi đó $t_{i+1}(a, a, c) = t_i(a, a, c) \mathrel{\rho} a$, và $t_{i+1}(a, c, c) \mathrel{\rho} t_{i+1}(a, a, c)$ theo đoạn trước. Với $i$ lẻ, lập luận giống như vậy với hai phần tử đổi chỗ cho nhau. Với $i = n$, ta được $a \mathrel{\rho} t_n(a, a, c) = c$, vì $t_n \approx z$.
:::

::: figure fig:jns-jonsson-chain {fig=a14-jns-jonsson-chain width=0.85}
Xích trong chứng minh của @thm:jns-jonsson-terms (c) $\Rightarrow$ (a), với $n = 4$. Hàng trên chứa các phần tử $t_i(a, a, c)$ và hàng dưới chứa các phần tử $t_i(a, c, c)$. Mỗi bước thẳng đứng nằm trong $\rho$. Các đẳng thức $t_i(a, a, c) = t_{i+1}(a, a, c)$ với $i$ chẵn nối các điểm của hàng trên, và các đẳng thức $t_i(a, c, c) = t_{i+1}(a, c, c)$ với $i$ lẻ nối các điểm của hàng dưới.
:::

Jónsson chứng minh định lý này trong bài báo năm 1967 của ông về các đại số có dàn tương đẳng phân phối [@jonsson1967, Theorem 2.1, p. 111]. Burris và Sankappanavar cho cùng chứng minh đó [@burrissankappanavar1981, Chapter II, Theorem 12.6, pp. 80-81]. Định lý là một điều kiện Mal'cev theo nghĩa của @def:mlc-condition: số $n$ các hạng thức tăng lên khi các đồng nhất thức yếu đi. Đại số tự do của các dàn trên ba phần tử sinh có tương đẳng phân phối, và xích trong nó có $n = 2$, qua trung vị.

::: check chk:jns-cd-varieties

1. Viết ra các đồng nhất thức của @eq:jns-jonsson-identities với $n = 3$.
2. Mọi đại số có hai phần tử có dàn tương đẳng phân phối không? Từ đó có suy ra $\mathsf{V}(A)$ có tương đẳng phân phối với mọi đại số $A$ có hai phần tử không?
:::
