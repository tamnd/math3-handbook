---
title: "Căn Jacobson và tích trực tiếp con"
source: content/A18-noncommutative-rings/05-primitive-rings-density/05-prmt-semiprimitive.md
source_hash: "c9b5e7cd"
translator: agent
reviewed_by: ""
---

Căn Jacobson là giao của các iđêan nguyên thủy. Vì vậy, một vành có căn bằng không nằm trong một tích các vành nguyên thủy trái và phép chiếu của nó lên mỗi nhân tử là toàn ánh.

::: definition def:prmt-semiprimitive (Vành nửa nguyên thủy) {lean="none: Mathlib has Ring.jacobson for ideals but no name for rings with zero radical"}
Một vành $R$ là một **vành nửa nguyên thủy** khi [[jacobson-radical|căn Jacobson]] của nó bằng không, $J(R) = 0$.
:::

Cho $(R_i)_{i \in I}$ là một họ vành. Một vành con $S$ của tích $\prod_i R_i$ là một tích trực tiếp con của các $R_i$ khi mỗi phép chiếu $S \to R_i$ là toàn ánh. Một vành $R$ đẳng cấu với một tích trực tiếp con của các $R_i$ khi và chỉ khi có một đồng cấu đơn ánh $R \to \prod_i R_i$ mà mọi thành phần $R \to R_i$ đều là toàn ánh.

::: proposition prop:prmt-radical (Căn Jacobson và các iđêan nguyên thủy) {lean="none: Mathlib has Ring.jacobson but no primitive ideals of noncommutative rings"}
Cho $R$ là một vành.

1. $J(R)$ là giao của các iđêan nguyên thủy của $R$.
2. $R$ là nửa nguyên thủy khi và chỉ khi $R$ đẳng cấu với một tích trực tiếp con của các vành nguyên thủy trái.
3. Nếu $R$ là nửa nguyên thủy, thì $R$ là nửa nguyên tố.
:::

::: proof
1. Theo A6, @thm:jrad-characterizations, điều kiện 2, $J(R)$ là giao của các iđêan $\operatorname{Ann}(S)$ với $S$ chạy trên mọi $R$-môđun trái đơn. Các iđêan này chính là các iđêan nguyên thủy.

2. Cho $J(R) = 0$. Với mỗi iđêan nguyên thủy $P$, vành $R/P$ là nguyên thủy trái (@sec:prmt-primitive). Ánh xạ $r \mapsto (r + P)_P$ từ $R$ vào $\prod_P R/P$ có các thành phần là toàn ánh, và hạt nhân của nó là giao của mọi $P$, bằng $0$ theo phần 1. Ngược lại, cho $f : R \to \prod_i R_i$ là một đơn ánh có các thành phần $f_i$ là toàn ánh, với các vành $R_i$ nguyên thủy trái. Khi đó $R/\ker f_i \cong R_i$ là nguyên thủy trái, nên $\ker f_i$ là một iđêan nguyên thủy. Theo phần 1, $J(R) \subseteq \bigcap_i \ker f_i = \ker f = 0$.

3. Một iđêan lũy linh là nil, nên nó nằm trong $J(R)$ theo A6, @prop:jrad-nil-in-radical. Vậy một vành nửa nguyên thủy không có iđêan lũy linh khác không nào, và nó là nửa nguyên tố theo @prop:prsr-semiprime.
:::

Vì vậy, nếu một khẳng định truyền được xuống các vành con và lên các tích, và đúng trong mọi vành nguyên thủy trái, thì nó đúng trong mọi vành nửa nguyên thủy. Định lý của @sec:prmt-commutativity dùng điều này.

::: example ex:prmt-integers (Các số nguyên trong tích của các trường Z/p)
Các iđêan nguyên thủy của $\mathbb{Z}$ là các iđêan $p\mathbb{Z}$ với các số nguyên tố $p$ (@sec:prmt-primitive). Giao của chúng là $0$, vì một số nguyên khác không chỉ có hữu hạn ước nguyên tố. Vậy $J(\mathbb{Z}) = 0$, và $n \mapsto (n \bmod p)_p$ nhúng $\mathbb{Z}$ vào tích của các trường $\mathbb{Z}/p$, với các thành phần là toàn ánh. Không tập hữu hạn các số nguyên tố nào là đủ: với các số nguyên tố $2$ và $3$, các số nguyên $n$ và $n + 6$ có cùng một ảnh, như @fig:prmt-subdirect cho thấy.
:::

::: figure fig:prmt-subdirect {fig=a18-prmt-subdirect width=0.8}
Các số nguyên $0, \dots, 29$ được xếp theo thặng dư của chúng modulo $2$ (cột) và modulo $3$ (hàng). Mọi ô của $\mathbb{Z}/2 \times \mathbb{Z}/3$ đều có số rơi vào, nên cả hai phép chiếu là toàn ánh. Mỗi ô chứa năm số nguyên, hiệu của chúng là các bội của $6$. Khi dùng mọi số nguyên tố, mỗi ô của tích chứa nhiều nhất một số nguyên.
:::

Năm lớp vành của chương này và của Chương 3 liên hệ với nhau như trong @fig:prmt-implications. Một vành đơn là nguyên thủy trái, và một vành nguyên thủy trái là nguyên tố, theo @prop:prmt-basic. Một vành nguyên thủy trái là nửa nguyên thủy, vì $0$ là một iđêan nguyên thủy. Một vành nguyên tố là nửa nguyên tố theo định nghĩa, và một vành nửa nguyên thủy là nửa nguyên tố theo @prop:prmt-radical.

::: figure fig:prmt-implications {fig=a18-prmt-implications width=0.9}
Các phép kéo theo giữa năm lớp vành, mỗi lớp được ghi bằng điều kiện của nó trên $R$. Hàng trên là vành đơn, với $\mathcal{I}(R)$ là tập các iđêan của $R$, rồi vành nguyên thủy trái, với một môđun đơn trung thành $V$, rồi vành nguyên tố. Hàng dưới là vành nửa nguyên thủy và vành nửa nguyên tố, với căn nguyên tố $\operatorname{Nil}_*(R)$ của Chương 3. Mỗi mũi tên là một định lý của chương này hoặc của Chương 3. Bên cạnh mỗi mũi tên là một vành cho thấy chiều ngược lại sai. Vành $\operatorname{End}_k(V)$ ứng với một không gian $V$ có số chiều đếm được.
:::

Không có chiều ngược lại nào đúng.

1. $\mathbb{Z}$ là nguyên tố và nửa nguyên thủy, nhưng nó không nguyên thủy trái.
2. Vành $\mathbb{Z}_{(p)}$ các phân số $a/b$ với $p \nmid b$ là một miền, nên nó là nguyên tố và nửa nguyên tố. Căn Jacobson của nó là $p\mathbb{Z}_{(p)} \neq 0$ (@ex:prsr-local), nên nó không nửa nguyên thủy.
3. $\mathbb{Z}/6$ có các iđêan nguyên thủy $2\mathbb{Z}/6$ và $3\mathbb{Z}/6$ với giao bằng $0$, nên nó là nửa nguyên thủy. Nó không nguyên tố, vì $2 \cdot 3 = 0$.
4. $\operatorname{End}_k(V)$ với một không gian $V$ có số chiều đếm được là nguyên thủy trái nhưng không phải là vành đơn (@sec:prmt-examples).

::: check chk:prmt-semiprimitive

1. Tìm $J(\mathbb{Z}/12)$ dưới dạng giao của các iđêan nguyên thủy.
2. $\mathbb{Q}[t]$ có phải là vành nửa nguyên thủy không?
3. Một vành con của một vành nửa nguyên thủy có nửa nguyên thủy không? Thử với vành con $\mathbb{Z}_{(p)}$ của $\mathbb{Q}$.
:::
