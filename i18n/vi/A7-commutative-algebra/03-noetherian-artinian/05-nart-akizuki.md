---
title: "Artin nghĩa là Noether có số chiều 0"
source: content/A7-commutative-algebra/03-noetherian-artinian/05-nart-akizuki.md
source_hash: "c128ce37"
translator: agent
reviewed_by: ""
---

Cả hai chiều của định lý chính dựa trên một bổ đề về một xích iđêan có các thương là không gian vectơ. Khi $\dim V = \infty$, một không gian vectơ $V$ trên một trường có một xích không gian con tăng và một xích không gian con giảm không bao giờ dừng. Chọn các vectơ độc lập $v_1, v_2, \dots$, rồi dùng bao tuyến tính của $v_1, \dots, v_n$ và của $v_{n + 1}, v_{n + 2}, \dots$. Khi $\dim V = n$ hữu hạn, $V$ có độ dài $n$ (A6, @prop:flen-vector-space). Vậy một không gian vectơ thỏa một điều kiện dây chuyền nào đó đúng khi số chiều của nó hữu hạn.

::: lemma lem:nart-chain-length (Một tích các iđêan tối đại bằng không)
Cho $A$ là một vành với các iđêan tối đại $\mathfrak{m}_1, \dots, \mathfrak{m}_n$, không nhất thiết phân biệt, sao cho $\mathfrak{m}_1 \mathfrak{m}_2 \cdots \mathfrak{m}_n = 0$. Khi đó $A$ là Noether đúng khi $A$ là Artin, và trong trường hợp đó $A$ có độ dài hữu hạn.
:::

::: proof
Đặt $I_0 = A$ và $I_j = \mathfrak{m}_1 \cdots \mathfrak{m}_j$, khi đó
$$ A = I_0 \supseteq I_1 \supseteq \dots \supseteq I_n = 0 . $$ {#eq:nart-chain}
Thương $V_j = I_{j - 1}/I_j$ là một $A$-môđun bị $\mathfrak{m}_j$ linh hóa, nên nó là một không gian vectơ trên trường $A/\mathfrak{m}_j$. Các $A$-môđun con của nó chính là các không gian con của nó, nên $V_j$ là một $A$-môđun Noether đúng khi nó là một môđun Artin, và đúng khi số chiều của nó hữu hạn. Áp dụng A6, @prop:flen-extension, cho $I_j \subseteq I_{j - 1}$ với $j = n, n - 1, \dots, 1$, ta được: vành $A$ là Noether đúng khi mọi $V_j$ đều Noether. Tương tự, $A$ là Artin đúng khi mọi $V_j$ đều Artin. Vậy hai điều kiện trùng nhau. Một môđun vừa Noether vừa Artin thì có độ dài hữu hạn (A6, @thm:flen-finite-length).
:::

::: lean lem:nart-chain-length
:::

Với $\mathbb{Z}/12$, xích @eq:nart-chain với $\mathfrak{m}_1 = \mathfrak{m}_2 = (2)$ và $\mathfrak{m}_3 = (3)$ chính là @eq:nart-chain-z12 đọc từ trên xuống. Các thương của nó là $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, mỗi thương có số chiều $1$ trên trường của nó. Với $k[x]/(x^3)$, xích là $A \supseteq (x) \supseteq (x^2) \supseteq 0$, một dãy hợp thành có ba thương bằng $k$ (@fig:nart-length).

::: figure fig:nart-length {fig=a7-nart-length width=0.65}
Một dãy hợp thành của $A = k[x]/(x^3)$. Mỗi ô là một iđêan cùng một cơ sở gồm các đơn thức, và mỗi mũi tên bỏ đi một đơn thức. Vậy mỗi thương là một bản sao của $k$, và $\ell(A) = 3$.
:::

::: theorem thm:nart-akizuki (Định lý Akizuki)
Một vành $A$ là Artin đúng khi nó là Noether và mọi iđêan nguyên tố của $A$ đều tối đại. Với $A \neq 0$, điều kiện thứ hai nói rằng $\dim A = 0$.
:::

::: proof
Cho $A$ là Artin. Mọi iđêan nguyên tố đều tối đại theo @prop:nart-primes-maximal. Theo @cor:nart-artinian-radical, có hữu hạn iđêan tối đại với $(\mathfrak{m}_1 \cdots \mathfrak{m}_r)^N = 0$. Đây là một tích của $rN$ iđêan tối đại bằng $0$, nên $A$ là Noether theo @lem:nart-chain-length.

Ngược lại, cho $A \neq 0$ là Noether và mọi iđêan nguyên tố đều tối đại. Theo @sec:prsp-noetherian, $A$ có hữu hạn iđêan nguyên tố tối tiểu $\mathfrak{m}_1, \dots, \mathfrak{m}_r$, và chúng đều tối đại. Theo @prop:prsp-minimal-exist, mọi iđêan tối đại đều chứa một iđêan nguyên tố tối tiểu, nên nó là một trong các $\mathfrak{m}_i$. Với $I = 0$, @eq:prsp-radical-minimal cho $\operatorname{nil}(A) = \mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_r$. Iđêan này lũy linh theo @prop:nart-radical-power, chẳng hạn $\operatorname{nil}(A)^N = 0$. Khi đó $(\mathfrak{m}_1 \cdots \mathfrak{m}_r)^N = 0$, và @lem:nart-chain-length cho thấy $A$ là Artin.
:::

::: lean thm:nart-akizuki
:::

Điều này giữ đúng lời hứa của A4, @sec:noeth-artinian: một vành Artin là vành Noether. Với nửa đầu của chứng minh, ta cũng có thể dẫn định lý Hopkins-Levitzki của A6, định lý này đúng cả cho các vành không giao hoán (A6, @thm:jrad-hopkins-levitzki). Nó cho nhiều hơn: một vành Artin có độ dài hữu hạn như một môđun trên chính nó, và mọi môđun hữu hạn sinh trên nó cũng vậy.

Nửa sau không đúng cho các vành không giao hoán. Đại số Weyl thứ nhất trên $\mathbb{Q}$ là Noether và đơn, nên $(0)$ là iđêan nguyên tố duy nhất của nó và là tối đại, nhưng đại số này không Artin. Nửa sau cũng không đúng nếu thiếu điều kiện Noether. Vành $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ có số chiều $0$ và không Artin.

::: example ex:nart-akizuki-tests (Kiểm tra bằng định lý)
1. Vành $k[x, y]/(x^2, xy)$ là Noether. Các iđêan nguyên tố của nó chứa $x$, nên chúng tương ứng với các iđêan nguyên tố của $k[y]$, và $(x) \subsetneq (x, y)$ là một xích có độ dài $1$. Vậy vành này không Artin. Đây là đường thẳng có điểm nhúng của @ex:prsp-embedded (@exr:nart-embedded).
2. Vành $\mathbb{Z}[x]/(4, x^2)$ là Noether, và các iđêan nguyên tố của nó chứa $2$ và $x$, nên $(2, x)$ là iđêan nguyên tố duy nhất của nó. Vậy vành này là Artin, với $16$ phần tử.
3. Vành $(\mathbb{Z}/12)[x]$ là Noether, và $(2) \subsetneq (2, x)$ là một xích iđêan nguyên tố. Vậy số chiều của nó ít nhất là $1$, và nó không Artin.
:::

::: check chk:nart-akizuki
1. Viết ra xích @eq:nart-chain cho $\mathbb{Z}/360$ và các thương của nó.
2. Vành $\mathbb{Z}_{(p)}/(p^n)$ có là Artin không? Độ dài của nó là bao nhiêu?
3. Bước nào trong chứng minh của @thm:nart-akizuki không đúng cho $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$?
:::
