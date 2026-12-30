---
title: "Dàn tương đẳng"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/06-alc-congruence-lattices.md
source_hash: "258e4d0a"
translator: agent
reviewed_by: ""
---

Các quan hệ tương đương trên một tập $A$ lập thành một hệ tập đóng trên $A^2$, nên chúng lập thành một dàn đầy đủ $\operatorname{Eq}(A)$ có phép giao là giao của các tập. Với các quan hệ $\theta$ và $\varphi$, ta viết $\theta \circ \varphi$ cho tập các cặp $(a, c)$ thỏa mãn $a \mathrel{\theta} b \mathrel{\varphi} c$ với ít nhất một $b$, trước hết là $\theta$ và sau đó là $\varphi$. Hội của một họ $(\theta_i)_{i \in I}$ trong $\operatorname{Eq}(A)$ là tập các cặp được nối bởi các xích hữu hạn
$$ a = z_0 \mathrel{\theta_{i_1}} z_1 \mathrel{\theta_{i_2}} z_2 \cdots \mathrel{\theta_{i_k}} z_k = b . $$ {#eq:alc-join}
Tập này là một quan hệ tương đương, và nó nằm trong mỗi quan hệ tương đương chứa mọi $\theta_i$. Chương 1 cho lập luận này với các phân hoạch (@ex:ltc-partitions) và với hai quan hệ (@exr:ltc-equivalence-relations).

**Dàn tương đẳng** của một đại số $A$ là $\operatorname{Con} A$, sắp thứ tự theo quan hệ bao hàm. @fig:alc-con-lattices cho thấy năm trường hợp nhỏ.

Trong ô của $M_3$, dàn $\operatorname{Con} M_3$ là $\{\Delta, \nabla\}$, như @exr:alc-m3 yêu cầu bạn chứng minh. Vậy các đại số thương của $M_3$ là $M_3/\Delta \cong M_3$ và dàn $M_3/\nabla$ có một phần tử.

::: theorem thm:alc-con-algebraic (Dàn tương đẳng là dàn đại số) {lean="none: Mathlib has the complete lattice of Con M for types with a multiplication at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $A$ là một đại số.

1. $\operatorname{Con} A$ là một dàn con đầy đủ của $\operatorname{Eq}(A)$. Phép giao của nó là giao của các tập, và các xích của @eq:alc-join cho phép hội của nó.
2. $\operatorname{Cg}^A$ là một toán tử bao đóng đại số trên $A^2$, và $\operatorname{Con} A$ là một dàn đại số.
3. Các phần tử compact của $\operatorname{Con} A$ là các $\operatorname{Cg}^A(X)$ với $X$ hữu hạn. Mỗi phần tử như thế là hội của hữu hạn tương đẳng chính.
:::

::: proof
(1) Phép giao là giao của các tập theo @sec:alc-congruences. Cho $\theta_i \in \operatorname{Con} A$, và cho $\rho$ là hội của chúng trong $\operatorname{Eq}(A)$. Cho $s$ là một phép tịnh tiến cơ bản và $(a, b) \in \rho$, với một xích như trong @eq:alc-join. Khi đó $s(z_0), \dots, s(z_k)$ là một xích từ $s(a)$ đến $s(b)$, vì $z_{j-1} \mathrel{\theta_{i_j}} z_j$ cho $s(z_{j-1}) \mathrel{\theta_{i_j}} s(z_j)$. Theo @lem:alc-one-place, $\rho$ là một tương đẳng. Nó là quan hệ tương đương nhỏ nhất chứa mọi $\theta_i$, nên nó cũng là hội của chúng trong $\operatorname{Con} A$.

(2) Toán tử bao đóng của hệ tập đóng $\operatorname{Con} A$ là $\operatorname{Cg}^A$. Cố định $X \subseteq A^2$, và cho $U$ là hợp của các $\operatorname{Cg}(Y)$ với $Y \subseteq X$ hữu hạn. Với $Y$ và $Y'$ hữu hạn, cả $\operatorname{Cg}(Y)$ và $\operatorname{Cg}(Y')$ đều nằm trong $\operatorname{Cg}(Y \cup Y')$. Vậy hữu hạn cặp bất kỳ của $U$ nằm trong cùng một $\operatorname{Cg}(Y)$. $U$ có tính phản xạ, vì $\Delta_A \subseteq \operatorname{Cg}(\varnothing) \subseteq U$. Nó có tính đối xứng, vì mỗi cặp của $U$ nằm trong một $\operatorname{Cg}(Y)$ đối xứng. Nó có tính bắc cầu, vì $(a, b)$ và $(b, c)$ trong $U$ nằm trong cùng một $\operatorname{Cg}(Y)$, và tập này khi đó chứa $(a, c)$. Nó tương thích với các phép toán, vì $(a_1, b_1), \dots, (a_n, b_n)$ trong $U$ nằm trong cùng một $\operatorname{Cg}(Y)$, và tập này khi đó chứa cặp của @eq:alc-compatible. Vậy $U$ là một tương đẳng. Nó chứa $X$ và nằm trong $\operatorname{Cg}(X)$. Vậy $U = \operatorname{Cg}(X)$, và đây là @eq:ltc-algebraic. Bây giờ @thm:ltc-algebraic-lattice nói rằng $\operatorname{Con} A$ là dàn đại số, với các phần tử compact như trong (3).

(3) Với $X$ hữu hạn, cả $\operatorname{Cg}(X)$ và $\bigvee_{(a, b) \in X} \operatorname{Cg}(a, b)$ đều là tương đẳng nhỏ nhất chứa $X$.
:::

Mỗi dàn đại số đều xuất hiện theo cách này.

::: theorem thm:alc-gratzer-schmidt (Grätzer và Schmidt) {lean="none: Mathlib has no form of this theorem at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Với mỗi dàn đại số $L$, có một đại số $A$ thỏa mãn $L \cong \operatorname{Con} A$.
:::

Đây là **định lý Grätzer-Schmidt**. Burris và Sankappanavar phát biểu định lý này và ghi công cho Grätzer và Schmidt vào năm 1963 [@burrissankappanavar1981, Chapter II, Section 5, p. 39]. Sách này không chứng minh định lý đó.

Định lý không đưa ra cận nào cho số phần tử của $A$, kể cả khi $L$ hữu hạn.

::: remark rem:alc-flrp (Bài toán biểu diễn dàn hữu hạn)
Mỗi dàn hữu hạn có đẳng cấu với $\operatorname{Con} A$ của ít nhất một đại số hữu hạn $A$ không? Đây là **bài toán biểu diễn dàn hữu hạn**. Ngày 29 tháng 12 năm 2026, sách này không tìm thấy bài báo nào đã được phản biện giải quyết bài toán này. Một bản thảo của OpenAI ngày 24 tháng 9 năm 2026 khẳng định rằng câu trả lời là không [@openai2026flrp]. Bản thảo này chưa được phản biện. Không có chứng minh nào trong sách này dùng khẳng định đó hoặc phủ định của nó.
:::

Định lý tiếp theo chuyển bài toán vào lý thuyết nhóm hữu hạn. Với các nhóm con $H \subseteq K$ của một nhóm, các nhóm con nằm giữa $H$ và $K$ lập thành một khoảng của dàn các nhóm con (@def:cos-subgroup-lattice).

::: theorem thm:alc-palfy-pudlak (Pálfy và Pudlák) {lean="none: Mathlib has no form of this theorem at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Các khẳng định sau là tương đương:

1. mỗi dàn hữu hạn đẳng cấu với $\operatorname{Con} A$ của ít nhất một đại số hữu hạn $A$;
2. mỗi dàn hữu hạn đẳng cấu với một khoảng trong dàn các nhóm con của một nhóm hữu hạn nào đó.
:::

DeMeo phát biểu định lý này và ghi công cho Pálfy và Pudlák vào năm 1980 [@demeo2012, Theorem 5.2.1, p. 40]. Sách này không chứng minh định lý đó.

::: figure fig:alc-con-lattices {fig=a14-alc-con-lattices width=0.95}
Dàn tương đẳng của năm dàn nhỏ: $\operatorname{Con} \mathbf{2} \cong \mathbf{2}$, $\operatorname{Con} \mathbf{3} \cong \mathbf{2} \times \mathbf{2}$, $\operatorname{Con}(\mathbf{2} \times \mathbf{2}) \cong \mathbf{2} \times \mathbf{2}$, $\operatorname{Con} N_5$ có năm phần tử, và $\operatorname{Con} M_3 \cong \mathbf{2}$.
:::

::: check chk:alc-congruence-lattices

1. Trong $\operatorname{Eq}(\{1, 2, 3, 4\})$, hãy tìm hội của các quan hệ có các lớp $\{1, 2\}, \{3\}, \{4\}$ và $\{1\}, \{2, 3\}, \{4\}$.
2. $\operatorname{Con} N_5$ có phân phối không? Nó có môđula không?
:::
