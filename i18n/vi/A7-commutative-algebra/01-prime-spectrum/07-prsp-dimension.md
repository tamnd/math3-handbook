---
title: "Chiều Krull"
source: content/A7-commutative-algebra/01-prime-spectrum/07-prsp-dimension.md
source_hash: "a3f43387"
translator: agent
reviewed_by: ""
---

Một điểm nằm trên một đường cong, và một đường cong nằm trên một mặt. Trong @fig:prsp-opening điểm đóng $(2, x)$ nằm trên thớ $V(2)$, thớ này nằm trong toàn bộ mặt $V(0)$. Theo @thm:prsp-irreducible các tập đóng bất khả quy này là các iđêan nguyên tố $(2, x) \supsetneq (2) \supsetneq (0)$. Đếm số bước trong các xích như vậy cho ta một số chiều với mọi vành.

::: definition def:prsp-chain (Xích iđêan nguyên tố)
Một **xích iđêan nguyên tố** có độ dài $n$ trong một vành $A$ là một dãy $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_n$ gồm các iđêan nguyên tố của $A$.
:::

::: lean def:prsp-chain
:::

Độ dài đếm các bao hàm thực sự, không đếm các iđêan nguyên tố. Một iđêan nguyên tố đơn lẻ là một xích có độ dài $0$.

::: definition def:prsp-krull-dimension (Chiều Krull)
Ta gọi **chiều Krull** $\dim A$ của một vành khác không $A$ là cận trên đúng của độ dài các xích iđêan nguyên tố của $A$. Nó là một số $0, 1, 2, \dots$ hoặc $\infty$. Với vành không, ta đặt $\dim 0 = -\infty$.
:::

::: lean def:prsp-krull-dimension
:::

::: definition def:prsp-height (Độ cao của một iđêan nguyên tố)
Ta gọi **độ cao của iđêan nguyên tố** $\mathfrak{p}$ của $A$ là cận trên đúng $\operatorname{ht}(\mathfrak{p})$ của độ dài các xích iđêan nguyên tố $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_n = \mathfrak{p}$ kết thúc tại $\mathfrak{p}$.
:::

::: lean def:prsp-height
:::

Vành không không có xích nào, và cận trên đúng của tập rỗng là $-\infty$. Độ cao của $\mathfrak{p}$ nhìn xuống từ $\mathfrak{p}$, và các iđêan nguyên tố tối tiểu là các iđêan nguyên tố có độ cao $0$. Chương 2 cho thấy $\operatorname{ht}(\mathfrak{p})$ là số chiều của một vành chỉ nhìn thấy các iđêan nguyên tố nằm trong $\mathfrak{p}$, đó là địa phương hóa tại $\mathfrak{p}$.

::: example ex:prsp-dim-small (Các vành có số chiều 0 và 1)
Một trường có đúng một iđêan nguyên tố $(0)$, nên số chiều của nó là $0$. Vành $k[x]/(x^2)$ có một iđêan nguyên tố, nên số chiều của nó cũng là $0$. Vành $\mathbb{Z}/12$ có các iđêan nguyên tố $(2)$ và $(3)$, và không iđêan nào chứa iđêan kia, nên $\dim\mathbb{Z}/12 = 0$. Một vành có số chiều $0$ là một vành trong đó mọi iđêan nguyên tố đều tối đại.

Cho $A$ là một miền iđêan chính không phải là trường, như $\mathbb{Z}$ hoặc $k[x]$. Một iđêan nguyên tố khác không có dạng $(p)$ với $p$ bất khả quy, và nó là tối đại (A4, @prop:ufd-pid-irreducible-maximal). Vậy mọi xích đều có dạng $(0) \subsetneq (p)$ hoặc ngắn hơn. Một phần tử khác không và không khả nghịch nằm trong một iđêan tối đại, iđêan này khác $(0)$, nên một xích như vậy tồn tại và $\dim A = 1$. Ở đây $\operatorname{ht}(0) = 0$ và $\operatorname{ht}(p) = 1$.
:::

Theo @thm:prsp-irreducible, một xích iđêan nguyên tố $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_n$ cũng chính là một xích $V(\mathfrak{p}_0) \supsetneq \dots \supsetneq V(\mathfrak{p}_n)$ gồm các tập đóng bất khả quy. Vậy $\dim A$ là cận trên đúng của độ dài các xích tập con đóng bất khả quy của $\operatorname{Spec} A$. Định nghĩa này có nghĩa với mọi không gian tôpô. Mathlib phát biểu nó là `topologicalKrullDim` và chứng minh rằng nó bằng `ringKrullDim` đối với một phổ. Với $\operatorname{Spec}\mathbb{Z}$, các xích dài nhất là $\operatorname{Spec}\mathbb{Z} \supsetneq \{(p)\}$, có độ dài $1$, nên $\operatorname{Spec}\mathbb{Z}$ là một đường cong.

::: proposition prop:prsp-dim-zx (Số chiều của $\mathbb{Z}[x]$)
$\dim\mathbb{Z}[x] = 2$.
:::

::: proof
Xích $(0) \subsetneq (2) \subsetneq (2, x)$ có độ dài $2$. Ở đây $(2)$ là nguyên tố vì $\mathbb{Z}[x]/(2) \cong \mathbb{F}_2[x]$ là một miền nguyên, và $(2, x)$ là tối đại vì $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$. Các bao hàm là thực sự, vì $x \notin (2)$ và $2 \neq 0$. Vậy $\dim\mathbb{Z}[x] \ge 2$.

Với chặn theo chiều ngược lại, ta dùng hai sự kiện mà @exr:prsp-dim-zx chứng minh. Thứ nhất, một iđêan nguyên tố khác không $P$ với $P \cap \mathbb{Z} = 0$ có dạng $(f)$ với một $f$ bất khả quy có bậc dương. Thứ hai, mọi iđêan nguyên tố lớn thực sự hơn một $(f)$ như vậy đều chứa một số nguyên tố. Cho $P_0 \subsetneq \dots \subsetneq P_n$ là một xích. Các iđêan $P_i \cap \mathbb{Z}$ là các iđêan nguyên tố của $\mathbb{Z}$ tăng theo $i$, nên vài iđêan đầu bằng $0$ và các iđêan còn lại là cùng một iđêan $(p)$. Theo sự kiện thứ hai, có nhiều nhất hai iđêan nguyên tố của xích giao $\mathbb{Z}$ theo $0$, cụ thể là $(0)$ và một $(f)$. Các iđêan nguyên tố với $P_i \cap \mathbb{Z} = (p)$ nằm trong $V(p) \cong \operatorname{Spec}\mathbb{F}_p[x]$, có số chiều $1$, nên có nhiều nhất hai iđêan như vậy. Nếu có hai, iđêan nhỏ hơn là $(p)$, điểm tổng quát của thớ. Vậy một xích có độ dài $3$ sẽ là $(0) \subsetneq (f) \subsetneq (p) \subsetneq P_3$. Khi đó $p$ chia hết $f$, điều không thể xảy ra với một $f$ bất khả quy có bậc dương. Vậy $n \le 2$.
:::

::: lean prop:prsp-dim-zx
:::

Cùng phép đếm đó cho thấy ba loại điểm là gì. Các điểm đóng $(p, f)$ có độ cao $2$, các iđêan nguyên tố $(p)$ và $(f)$ có độ cao $1$, và $(0)$ có độ cao $0$. @fig:prsp-chain cho thấy xích trong chứng minh như một mặt, một đường cong và một điểm.

::: figure fig:prsp-chain {fig=a7-prsp-chain width=0.9}
Xích $(0) \subsetneq (2) \subsetneq (2, x)$ trong $\operatorname{Spec}\mathbb{Z}[x]$, được đọc như các tập đóng: toàn bộ mặt $V(0)$, thớ $V(2)$ trên $2$, và điểm đóng $V(2, x)$. Một xích iđêan nguyên tố có độ dài $2$ là một xích tập đóng bất khả quy có độ dài $2$.
:::

::: proposition prop:prsp-height-dim (Độ cao và số chiều)
Với mọi iđêan nguyên tố $\mathfrak{p}$ của một vành $A$,
$$ \operatorname{ht}(\mathfrak{p}) + \dim A/\mathfrak{p} \le \dim A . $$ {#eq:prsp-height-dim}
:::

::: proof
Lấy một xích $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r = \mathfrak{p}$ trong $A$ và một xích $\mathfrak{q}_0 \subsetneq \dots \subsetneq \mathfrak{q}_s$ trong $A/\mathfrak{p}$. Theo định lý tương ứng, các $\mathfrak{q}_i$ là $\mathfrak{p}'_i/\mathfrak{p}$ với các iđêan nguyên tố $\mathfrak{p} \subseteq \mathfrak{p}'_0 \subsetneq \dots \subsetneq \mathfrak{p}'_s$ của $A$. Khi đó $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r \subseteq \mathfrak{p}'_0 \subsetneq \dots \subsetneq \mathfrak{p}'_s$, và bỏ $\mathfrak{p}'_0$ nếu nó bằng $\mathfrak{p}$ thì còn lại một xích có độ dài ít nhất $r + s$. Vậy $r + s \le \dim A$, và lấy cận trên đúng theo cả hai xích ta được @eq:prsp-height-dim.
:::

::: lean prop:prsp-height-dim
:::

Bất đẳng thức có thể chặt. Cho $A = k[x] \times k$. Theo @eq:prsp-spec-product, $\operatorname{Spec} A$ là một đường thẳng cùng với một điểm nữa, iđêan nguyên tố $\mathfrak{p} = k[x] \times 0$. Khi đó $\dim A = 1$, trong khi $\operatorname{ht}(\mathfrak{p}) = 0$ và $\dim A/\mathfrak{p} = \dim k = 0$. Với các miền nguyên kiểu hữu hạn trên một trường, Chương 6 cho thấy đẳng thức xảy ra.

## Vành đa thức

Trong $k[x_1, \dots, x_n]$, xích
$$ (0) \subsetneq (x_1) \subsetneq (x_1, x_2) \subsetneq \dots \subsetneq (x_1, \dots, x_n) $$ {#eq:prsp-poly-chain}
có độ dài $n$. Mỗi iđêan đều nguyên tố, vì thương theo $(x_1, \dots, x_i)$ là $k[x_{i + 1}, \dots, x_n]$, một miền nguyên. Các bao hàm là thực sự, vì $x_{i + 1} \notin (x_1, \dots, x_i)$, như việc đặt $x_1 = \dots = x_i = 0$ cho thấy. Vậy $\dim k[x_1, \dots, x_n] \ge n$. Chương 6 chứng minh đẳng thức. Vành $k[x_1, x_2, \dots]$ theo vô hạn biến chứa xích @eq:prsp-poly-chain với mọi $n$, nên số chiều của nó là $\infty$, mặc dù nó là một miền nguyên.

Chương 7 cho thấy mọi iđêan nguyên tố của một vành Noether đều có độ cao hữu hạn, và nó nêu ví dụ của Nagata về một vành Noether có số chiều vô hạn.

::: check chk:prsp-dimension
1. Tìm $\dim\mathbb{Z}/n$ với $n \ge 2$, và $\dim(\mathbb{Z} \times \mathbb{Z})$.
2. Tìm độ cao của $(3, x^2 + 1)$ trong $\mathbb{Z}[x]$ bằng một xích có độ dài $2$ kết thúc tại đó.
3. Tìm một xích có độ dài $3$ trong $k[x, y, z]$ bắt đầu tại $(0)$ và đi qua $(xy - z)$.
:::
