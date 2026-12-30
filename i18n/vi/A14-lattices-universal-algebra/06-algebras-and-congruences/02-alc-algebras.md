---
title: "Đại số"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/02-alc-algebras.md
source_hash: "f01f35a8"
translator: agent
reviewed_by: ""
---

Một đại số là một tập cùng với các phép toán. Ngôn ngữ của F2 cho biết có những phép toán nào và mỗi phép toán có bao nhiêu đối số.

::: definition def:alc-algebra (Đại số) {lean="none: Mathlib has FirstOrder.Language.Structure at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Một *ngôn ngữ đại số* là một [[first-order-language|ngôn ngữ bậc nhất]] $\mathcal{L}$ không có ký hiệu quan hệ (@def:fol-language). Một **đại số tổng quát** của $\mathcal{L}$, hay gọi tắt là một *đại số*, là một [[first-order-structure|cấu trúc]] $A$ của $\mathcal{L}$ (@def:fol-structure). Vậy $A$ là một tập khác rỗng cùng với một phép toán $F^A \colon A^n \to A$ cho mỗi ký hiệu hàm $F$ có số ngôi $n$. Nó cũng có một phần tử $c^A$ cho mỗi ký hiệu hằng $c$.
:::

Ta xem một hằng là một phép toán có $0$ đối số, và ta nói "một ký hiệu phép toán $n$-ngôi $F$" cho cả hai loại. Ta dùng một chữ $A$ cho cả đại số và tập của nó, và ta bỏ chỉ số trên trong $F^A$ khi chỉ có một đại số đang được xét. Ngôn ngữ rỗng được phép, và các đại số của nó là các tập khác rỗng.

::: example ex:alc-algebras (Các đại số)
1. Một nhóm là một đại số $(G, \cdot, {}^{-1}, 1)$ thỏa mãn các tiên đề nhóm. Một vành là một đại số $(R, +, \cdot, -, 0, 1)$.
2. Một dàn là một đại số $(L, \vee, \wedge)$, và một đại số Boole là một đại số $(B, \vee, \wedge, {}', 0, 1)$ (@def:bool-algebra). F2 đòi hỏi $0 \ne 1$, nhưng như trong @sec:stn-recall, đại số có một phần tử cũng được tính.
3. Một môđun $M$ trên một vành $R$ là một đại số $(M, +, -, 0, (r \cdot)_{r \in R})$, với một phép toán một ngôi $x \mapsto rx$ cho mỗi vô hướng $r$. Ngôn ngữ là vô hạn khi $R$ vô hạn.
4. Một tựa nhóm là một đại số $(Q, \cdot, \backslash, /)$ với ba phép toán hai ngôi và các luật $x \backslash (x y) = y$, $x (x \backslash y) = y$, $(x y)/y = x$ và $(x/y) y = x$. Mỗi nhóm là một tựa nhóm, với $x \backslash y = x^{-1} y$ và $x/y = x y^{-1}$.
:::

Việc chọn ngôn ngữ là quan trọng. Một nhóm chỉ với phép nhân cũng là một đại số. Các đại số con của nó, được định nghĩa ngay sau đây, không nhất thiết chứa phần tử trung hòa: trong $(\mathbb{Z}, +)$, tập $\{1, 2, 3, \dots\}$ đóng với phép toán và không chứa $0$.

::: definition def:alc-subalgebra (Đại số con) {lean="none: Mathlib has FirstOrder.Language.Substructure, which may be empty, at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $A$ là một đại số. Một *tập con đóng* của $A$ là một tập con $B \subseteq A$ thỏa mãn $F(b_1, \dots, b_n) \in B$ với mỗi ký hiệu phép toán $n$-ngôi $F$ và mọi $b_1, \dots, b_n \in B$. Một *đại số con* là một tập con đóng khác rỗng cùng với các phép toán thu hẹp, tức là một [[first-order-substructure|cấu trúc con]] (@def:fol-substructure). Với $X \subseteq A$, tập con đóng *sinh bởi* $X$ là giao $\operatorname{Sg}^A(X)$ của mọi tập con đóng chứa $X$.
:::

Một tập con đóng chứa mỗi hằng, vì một hằng là một giá trị không có đối số. Vậy tập rỗng là một tập con đóng khi và chỉ khi ngôn ngữ không có ký hiệu hằng. Giao của các tập con đóng là một tập con đóng, nên $\operatorname{Sg}^A(X)$ là tập con đóng nhỏ nhất chứa $X$.

::: proposition prop:alc-sg-algebraic (Các tập con đóng tạo thành một dàn đại số) {lean="none: Mathlib has FirstOrder.Language.Substructure.closure and a complete lattice of substructures at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $A$ là một đại số. Khi đó $\operatorname{Sg}^A$ là một toán tử bao đóng đại số trên $A$ (@def:ltc-algebraic-closure). Các tập con đóng của $A$, sắp thứ tự theo quan hệ bao hàm, tạo thành một dàn đại số. Các phần tử compact của nó là các $\operatorname{Sg}^A(X)$ với $X$ hữu hạn.
:::

::: proof
Các tập con đóng tạo thành một hệ tập đóng trên $A$ (@def:ltc-closure-system), và $\operatorname{Sg}^A$ là toán tử bao đóng của hệ này (@thm:ltc-closure-correspondence). Với $Y \subseteq A$, cho $E(Y)$ là hợp của $Y$ và tập mọi giá trị $F(y_1, \dots, y_n)$ với $F$ là một ký hiệu phép toán và $y_1, \dots, y_n \in Y$. Cố định $X$ và đặt $X_0 = X$ và $X_{k+1} = E(X_k)$. Khi đó $X_0 \subseteq X_1 \subseteq \cdots$. Cho $U$ là hợp của các $X_k$.

Trước hết, $U = \operatorname{Sg}^A(X)$. Mỗi $X_k$ nằm trong mỗi tập con đóng chứa $X$, bằng quy nạp theo $k$. Vậy $U \subseteq \operatorname{Sg}^A(X)$. Cho $y_1, \dots, y_n \in U$. Các tập $X_k$ tăng dần, nên mọi $y_i$ nằm trong cùng một $X_k$, và $F(y_1, \dots, y_n) \in X_{k+1} \subseteq U$. Vậy $U$ là một tập con đóng chứa $X$, và $\operatorname{Sg}^A(X) \subseteq U$.

Tiếp theo, với mỗi $Y \subseteq A$ đặt $Y_0 = Y$ và $Y_{k+1} = E(Y_k)$. Khi đó $Y_k \subseteq Y_{k+1}$, vì $Z \subseteq E(Z)$ với mỗi $Z$. Ngoài ra $E$ bảo toàn quan hệ bao hàm, nên $Y \subseteq Z$ cho $Y_k \subseteq Z_k$ bằng quy nạp theo $k$. Phần thứ nhất, với $Y$ ở chỗ của $X$, cho $Y_k \subseteq \operatorname{Sg}^A(Y)$.

Ta chứng minh rằng mỗi phần tử $z$ của $X_k$ nằm trong $Y_k$ với ít nhất một tập hữu hạn $Y \subseteq X$. Với $k = 0$, lấy $Y = \{z\}$. Cho $z \in X_{k+1}$. Nếu $z \in X_k$, khẳng định với $k$ và $Y_k \subseteq Y_{k+1}$ cho một tập $Y$. Nếu không, $z = F(y_1, \dots, y_n)$ với mọi $y_i \in X_k$. Nếu $n = 0$, thì $z$ là một hằng, và $Y = \varnothing$ thỏa mãn, vì $z \in E(Y_0) = Y_1 \subseteq Y_{k+1}$. Nếu $n \ge 1$, khẳng định với $k$ cho các tập hữu hạn $Y^i \subseteq X$ thỏa mãn $y_i \in (Y^i)_k$. Đặt $Y = Y^1 \cup \dots \cup Y^n$. Khi đó $(Y^i)_k \subseteq Y_k$, vì $Y^i \subseteq Y$, và do đó $z \in E(Y_k) = Y_{k+1}$.

Vậy mỗi phần tử của $\operatorname{Sg}^A(X)$ nằm trong $\operatorname{Sg}^A(Y)$ với một tập hữu hạn $Y \subseteq X$. Mỗi $\operatorname{Sg}^A(Y)$ như thế nằm trong $\operatorname{Sg}^A(X)$. Vậy $\operatorname{Sg}^A(X)$ là hợp của các $\operatorname{Sg}^A(Y)$ với $Y \subseteq X$ hữu hạn. Đây là @eq:ltc-algebraic, và @thm:ltc-algebraic-lattice cho phần còn lại.
:::

Trong $N_5$, với $0 < a < b < 1$ và phần tử bên cạnh $c$, tập $\{a, c\}$ sinh ra $\{0, a, c, 1\}$. Thật vậy, $a \wedge c = 0$ và $a \vee c = 1$, và bốn phần tử này đóng với cả hai phép toán.

::: check chk:alc-algebras

1. Hãy tìm $\operatorname{Sg}(\{2\})$ trong $(\mathbb{Z}, +)$ và trong $(\mathbb{Z}, +, -, 0)$.
2. Tập $\{0, c, 1\}$ có phải là một tập con đóng của $N_5$ không? Tập $\{a, c\}$ thì sao?
:::
