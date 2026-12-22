---
title: "Không gian Noether"
source: content/A7-commutative-algebra/01-prime-spectrum/06-prsp-noetherian.md
source_hash: "8863f6d4"
translator: agent
reviewed_by: ""
---

Một vành Noether không có xích iđêan tăng thực sự vô hạn nào (A4, @def:noeth-noetherian-ring). Các tập đóng đảo ngược bao hàm, nên trên phổ điều này trở thành một điều kiện về các xích giảm của các tập đóng.

::: definition def:prsp-noetherian-space (Không gian tôpô Noether)
Một không gian tôpô $X$ được gọi là một **không gian tôpô Noether** nếu mọi xích giảm $F_1 \supseteq F_2 \supseteq \dots$ gồm các tập con đóng của $X$ đều dừng, tức là $F_n = F_{n + 1} = \dots$ với một $n$ nào đó.
:::

::: lean def:prsp-noetherian-space
:::

Như với vành, $X$ là Noether đúng khi mọi tập khác rỗng gồm các tập con đóng đều có một phần tử tối tiểu. Mọi tập con của một không gian Noether đều là Noether, vì một xích giảm các tập đóng $Y \cap F_n$ của $Y$ cho xích giảm $\overline{Y \cap F_n}$ trong $X$, và $Y \cap \overline{Y \cap F_n} = Y \cap F_n$.

::: proposition prop:prsp-noetherian-space (Phổ của một vành Noether)
Nếu $A$ là một vành Noether, thì $\operatorname{Spec} A$ là một không gian tôpô Noether.
:::

::: proof
Cho $Z_1 \supseteq Z_2 \supseteq \dots$ là các tập con đóng của $\operatorname{Spec} A$. Theo @thm:prsp-correspondence, $I(Z_1) \subseteq I(Z_2) \subseteq \dots$ là một xích iđêan tăng. Nó dừng, vì $A$ là Noether, và $Z_n = V(I(Z_n))$ vì $Z_n$ đóng. Vậy xích các $Z_n$ cũng dừng.
:::

::: lean prop:prsp-noetherian-space
:::

Chứng minh chỉ dùng các xích tăng gồm các iđêan căn, nên chiều ngược lại sai. Cho $A = k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$. Mọi iđêan nguyên tố đều chứa mỗi $x_i$, vì $x_i^2 = 0$, nên $\operatorname{Spec} A$ chỉ gồm một điểm $(x_1, x_2, \dots)$ và là Noether. Nhưng xích $(x_1) \subsetneq (x_1, x_2) \subsetneq \dots$ không bao giờ dừng, vì việc đặt $x_1 = \dots = x_n = 0$ cho thấy $x_{n + 1} \notin (x_1, \dots, x_n)$.

::: theorem thm:prsp-components (Một không gian Noether có hữu hạn thành phần)
Cho $X$ là một không gian tôpô Noether. Khi đó $X$ là một hợp $Z_1 \cup \dots \cup Z_r$ của hữu hạn tập con đóng bất khả quy. Nếu không có $Z_i$ nào nằm trong một $Z_j$ khác, thì $Z_1, \dots, Z_r$ chính là các thành phần bất khả quy của $X$.
:::

::: proof
Sự tồn tại là lập luận của A4, @prop:noeth-components, bằng quy nạp Noether. Gọi $\mathcal{S}$ là tập các tập con đóng của $X$ không phải là hợp hữu hạn của các tập đóng bất khả quy. Giả sử $\mathcal{S}$ khác rỗng, và cho $F$ là một phần tử tối tiểu. Khi đó $F \neq \emptyset$, vì $\emptyset$ là hợp rỗng. Và $F$ không bất khả quy, nên $F = F_1 \cup F_2$ với các tập đóng $F_1, F_2$ nhỏ hơn $F$. Theo tính tối tiểu, chúng không thuộc $\mathcal{S}$, nên chúng là các hợp hữu hạn của các tập đóng bất khả quy, và $F$ cũng vậy. Điều này mâu thuẫn với $F \in \mathcal{S}$.

Bỏ các tập lặp lại, rồi bỏ mỗi $Z_i$ nằm thực sự trong một tập khác. Cho $Z$ là một thành phần. Khi đó $Z = (Z \cap Z_1) \cup \dots \cup (Z \cap Z_r)$, một hợp của các tập con đóng của $Z$. Vì $Z$ bất khả quy, $Z \subseteq Z_i$ với một $i$ nào đó, và $Z = Z_i$ vì $Z$ là một thành phần. Ngược lại, $Z_i$ nằm trong một thành phần nào đó, mà theo điều vừa chứng minh là một $Z_j$ nào đó. Khi đó $Z_i \subseteq Z_j$ cho $i = j$, nên $Z_i$ là một thành phần.
:::

::: lean thm:prsp-components
:::

Cùng với @cor:prsp-minimal-components và @prop:prsp-noetherian-space, điều này cho một khẳng định về vành. Cho $A$ là một vành Noether và $I$ là một iđêan. Các thành phần của $V(I)$ ứng với các iđêan nguyên tố tối tiểu trên $I$, và $V(I)$ là Noether vì là một tập con của $\operatorname{Spec} A$. Vậy $I$ có hữu hạn iđêan nguyên tố tối tiểu $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ trên nó. Đặc biệt $A$ có hữu hạn iđêan nguyên tố tối tiểu. Theo @prop:prsp-minimal-exist, mọi iđêan nguyên tố chứa $I$ đều chứa một trong các $\mathfrak{p}_i$, nên @cor:prsp-radical-primes cho
$$ \operatorname{rad}(I) = \mathfrak{p}_1 \cap \dots \cap \mathfrak{p}_r . $$ {#eq:prsp-radical-minimal}

Với $I = (12)$ trong $\mathbb{Z}$, điều này là $\operatorname{rad}(12) = (2) \cap (3)$. Với $I = (xy, xz)$ trong $k[x, y, z]$, nó là $(x) \cap (y, z)$. Không có điều kiện Noether thì có thể có vô hạn iđêan nguyên tố tối tiểu. Trong $\mathbb{F}_2^{\mathbb{N}}$, tích của đếm được bản sao của $\mathbb{F}_2$, mọi phần tử đều lũy đẳng. Vậy một iđêan nguyên tố $\mathfrak{p}$ cho một miền nguyên trong đó mọi phần tử đều lũy đẳng, tức là $\mathbb{F}_2$. Do đó mọi iđêan nguyên tố đều tối đại, và cũng tối tiểu. Hạt nhân của các phép chiếu cho vô hạn iđêan như vậy.

## Mối liên hệ với đa tạp

A4 đã chứng minh rằng mọi đa tạp afin trong $F^n$ là một hợp hữu hạn của các đa tạp bất khả quy (A4, @prop:noeth-components). Điểm $a \in F^n$ cho iđêan tối đại $(x_1 - a_1, \dots, x_n - a_n)$, iđêan này nằm trong $V(I)$ đúng khi mọi $f \in I$ có $f(a) = 0$. Chương 6 chứng minh định lý không điểm Hilbert. Với $F$ đóng đại số, nó nói rằng các iđêan này là tất cả các iđêan tối đại. Khi đó đa tạp là tập các điểm đóng của $V(I)$, và hai cách phân tích khớp với nhau.

Điều kiện Noether cho tính tựa compact với mọi tập con, chứ không chỉ với toàn bộ không gian.

::: example ex:prsp-noetherian-compact (Tập mở của phổ Noether)
Cho $X$ là Noether, $Y \subseteq X$, và $Y \subseteq \bigcup_j U_j$ với các $U_j$ mở. Phần bù của các hợp hữu hạn các $U_j$ tạo thành một tập khác rỗng gồm các tập đóng, nên có một hợp hữu hạn $U$ là tối đại trong số chúng. Khi đó $U_j \subseteq U$ với mỗi $j$, vì nếu không thì $U \cup U_j$ sẽ lớn hơn, nên $Y \subseteq U$. Do đó mọi tập con của $X$ đều tựa compact. Với một vành không Noether thì điều này sai. Trong $\operatorname{Spec} k[x_1, x_2, \dots]$, tập mở $U = D(x_1) \cup D(x_2) \cup \dots$ không tựa compact. Điểm $(x_1, \dots, x_n)$ nằm trong $D(x_{n + 1}) \subseteq U$, nhưng không nằm trong $D(x_1) \cup \dots \cup D(x_n)$.
:::

::: check chk:prsp-noetherian
1. Tìm các thành phần bất khả quy của $\operatorname{Spec} k[x, y]/(x^2 y - y)$.
2. Tìm các iđêan nguyên tố tối tiểu của $\mathbb{Z}/360$, và kiểm tra rằng giao của chúng là căn lũy linh.
3. Mọi không gian tôpô hữu hạn có phải đều là Noether không?
:::
