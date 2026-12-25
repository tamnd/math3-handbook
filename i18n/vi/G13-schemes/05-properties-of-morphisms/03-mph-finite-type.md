---
title: "Kiểu hữu hạn"
source: content/G13-schemes/05-properties-of-morphisms/03-mph-finite-type.md
source_hash: "1999c3d3"
translator: agent
reviewed_by: ""
---

## Hữu hạn phần tử sinh, hữu hạn hệ thức

Vành $\mathbb{Z}[1/2]$ được sinh trên $\mathbb{Z}$ bởi một phần tử, còn $\mathbb{Q}$ không được sinh bởi hữu hạn phần tử. Cho $A$ là một vành. Một $A$-đại số $B$ là *hữu hạn sinh*, hay *có kiểu hữu hạn*, nếu có một toàn ánh $A[x_1, \dots, x_n] \to B$ của các $A$-đại số. Nó *có trình bày hữu hạn* nếu có một toàn ánh như vậy với hạt nhân là một iđêan hữu hạn sinh. Khi đó $B \cong A[x_1, \dots, x_n]/(f_1, \dots, f_r)$, một vành mà bạn có thể viết ra bằng hữu hạn ký hiệu.

Với một vành Noether $A$, hai khái niệm trùng nhau, vì $A[x_1, \dots, x_n]$ là Noether. Nói chung chúng khác nhau. Cho $A = k[x_1, x_2, \dots]$ và $B = A/(x_1, x_2, \dots) = k$. Khi đó $B$ được sinh mà không cần phần tử nào, nhưng hạt nhân của $A \to B$ không hữu hạn sinh. Một cách chọn khác các phần tử sinh có thể cho một hạt nhân hữu hạn sinh không? Mệnh đề tiếp theo nói là không.

::: proposition prop:mph-presentation (Cách chọn các phần tử sinh không quan trọng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $B$ là một $A$-đại số có trình bày hữu hạn, và cho $\varphi : A[y_1, \dots, y_m] \to B$ là một toàn ánh bất kỳ của các $A$-đại số. Khi đó $\ker\varphi$ là một iđêan hữu hạn sinh.
:::

::: proof
Cho $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$, và viết $\bar{x}_i$ cho lớp của $x_i$. Chọn các đa thức $P_i \in A[y_1, \dots, y_m]$ với $\varphi(P_i) = \bar{x}_i$, và $Q_j \in A[x_1, \dots, x_n]$ với $Q_j(\bar{x}) = \varphi(y_j)$. Gọi $J'$ là iđêan của $A[y_1, \dots, y_m]$ sinh bởi hữu hạn phần tử
$$ f_l(P_1, \dots, P_n) , \qquad y_j - Q_j(P_1, \dots, P_n) . $$ {#eq:mph-presentation}
Khi đó $\varphi$ gửi chúng đến $f_l(\bar{x}) = 0$ và $\varphi(y_j) - Q_j(\bar{x}) = 0$. Vậy $J' \subseteq \ker\varphi$.

Theo loại hệ thức thứ nhất, $\bar{x}_i \mapsto P_i$ xác định một đồng cấu $\psi : B \to A[y_1, \dots, y_m]/J'$. Hợp thành $\psi \circ \varphi$ gửi $y_j$ đến $Q_j(P_1, \dots, P_n)$, và đây là lớp của $y_j$ theo loại hệ thức thứ hai. Vậy $\psi \circ \varphi$ là ánh xạ thương. Do đó mỗi phần tử của $\ker\varphi$ nằm trong $J'$.
:::

::: lemma lem:mph-algebra-pieces (Kiểu hữu hạn trên các mảnh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A \to B$ là một đồng cấu vành.

1. Nếu $B$ có kiểu hữu hạn trên $A$ và $C$ có kiểu hữu hạn trên $B$ thì $C$ có kiểu hữu hạn trên $A$. Với mỗi $A \to A'$, vành $B \otimes_A A'$ có kiểu hữu hạn trên $A'$. Vành $A_a$ có kiểu hữu hạn trên $A$.
2. Cho $b_1, \dots, b_n$ sinh ra iđêan $B$. Nếu mọi $B_{b_i}$ đều có kiểu hữu hạn trên $A$ thì $B$ cũng vậy.

Cả hai phần vẫn đúng khi thay “có kiểu hữu hạn” bằng “có trình bày hữu hạn”.
:::

::: proof
1. Gộp các phần tử sinh của $B$ và của $C$ lại, và cũng gộp các hệ thức. Một phép đổi cơ sở có cùng các phần tử sinh, và các hệ thức là ảnh của các hệ thức cũ. Còn $A_a = A[x]/(ax - 1)$ theo @prop:lclz-away-quotient.
2. *Kiểu hữu hạn.* Viết $1 = \sum_i c_i b_i$. Vành $B_{b_i}$ có hữu hạn phần tử sinh, và ta có thể lấy chúng có dạng $x/b_i^N$ với $x \in B$. Gọi $B'$ là đại số con của $B$ sinh bởi mọi phần tử $x$ này, các $b_i$ và các $c_i$. Khi đó $B'_{b_i} \to B_{b_i}$ là một đẳng cấu với mỗi $i$, và các $b_i$ sinh ra iđêan $B'$. Vậy $B'$-môđun $B/B'$ trở thành $0$ sau khi làm cho từng $b_i$ khả nghịch, và $B/B' = 0$.

   *Trình bày hữu hạn.* Theo phần thứ nhất có một toàn ánh $\varphi : P = A[y_1, \dots, y_m] \to B$. Gọi $J$ là hạt nhân của nó, và chọn $\beta_i, \gamma_i \in P$ với $\varphi(\beta_i) = b_i$ và $\varphi(\gamma_i) = c_i$. Khi đó $h = 1 - \sum_i \gamma_i\beta_i$ nằm trong $J$. Vành $P_{\beta_i}$ là một thương của một vành đa thức có $m + 1$ biến. Vậy theo @prop:mph-presentation hạt nhân $J_{\beta_i}$ của $P_{\beta_i} \to B_{b_i}$ là hữu hạn sinh. Cho $J' \subseteq J$ là iđêan sinh bởi $h$ và bởi hữu hạn phần tử của $J$ sinh ra mọi $J_{\beta_i}$. Trong $P/J'$ ta có $\sum_i \gamma_i\beta_i = 1$. Khi ta làm cho từng $\beta_i$ khả nghịch, $P/J'$-môđun $J/J'$ trở thành $0$. Vậy $J = J'$.
:::

## Định nghĩa

::: definition def:mph-finite-type (Cấu xạ kiểu hữu hạn và cấu xạ trình bày hữu hạn)
Cho $f : X \to Y$ là một cấu xạ giữa các lược đồ. Nó *có kiểu hữu hạn địa phương* nếu $\mathcal{O}_X(U)$ là một $\mathcal{O}_Y(V)$-đại số kiểu hữu hạn với mọi tập mở afin $V \subseteq Y$ và $U \subseteq f^{-1}(V)$. Nó là một **cấu xạ kiểu hữu hạn** nếu nó còn là tựa compact.

Nó *có trình bày hữu hạn địa phương* nếu các đại số này có trình bày hữu hạn. Nó là một **cấu xạ trình bày hữu hạn** nếu nó còn là tựa compact và tựa tách.
:::

::: lean def:mph-finite-type
:::

::: proposition prop:mph-finite-type-test (Một cặp phủ là đủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $Y = \bigcup_i V_i$ là một phủ mở afin, và với mỗi $i$ cho $f^{-1}(V_i) = \bigcup_j U_{ij}$ là một phủ mở afin. Nếu mỗi $\mathcal{O}_X(U_{ij})$ có kiểu hữu hạn trên $\mathcal{O}_Y(V_i)$ thì $f$ có kiểu hữu hạn địa phương. Điều tương tự đúng cho trình bày hữu hạn.
:::

::: proof
Cho $V \subseteq Y$ và $U \subseteq f^{-1}(V)$ là afin và mở, và cho $x \in U$. Chọn $i$ và $j$ với $x \in U_{ij}$. Theo phần 3 của @prop:schm-basis có một tập $V'$ chứa $f(x)$ là tập mở cơ bản của $V$ và của $V_i$. Cũng theo mệnh đề đó có một tập $W$ chứa $x$ là tập mở cơ bản của $U$ và của $U_{ij}$. Đặt $U' = W \cap f^{-1}(V')$. Nghịch ảnh của $V'$ trong $U$ và trong $U_{ij}$ là một tập mở cơ bản, nên $U'$ là một tập mở cơ bản của cả hai. Theo phần 1 của @lem:mph-algebra-pieces, $\mathcal{O}_X(U')$ có kiểu hữu hạn trên $\mathcal{O}_Y(V_i)$. Phép đổi cơ sở dọc theo $\mathcal{O}_Y(V_i) \to \mathcal{O}_Y(V')$ không làm thay đổi $\mathcal{O}_X(U')$, vì $V'$ là một tập mở cơ bản của $V_i$. Vậy $\mathcal{O}_X(U')$ có kiểu hữu hạn trên $\mathcal{O}_Y(V')$, rồi trên $\mathcal{O}_Y(V)$. Hữu hạn tập trong số các tập $U'$ phủ $U$. Bây giờ ta dùng phần 2 của @lem:mph-algebra-pieces.
:::

Vậy một cấu xạ $\operatorname{Spec} B \to \operatorname{Spec} A$ có kiểu hữu hạn khi và chỉ khi $B$ là một $A$-đại số hữu hạn sinh. Với $Y = \operatorname{Spec} k$, mệnh đề cho một tiêu chuẩn về các $k$-lược đồ. Một lược đồ như vậy có kiểu hữu hạn trên $k$ khi và chỉ khi nó là một hợp hữu hạn của các tập mở afin với các $k$-đại số hữu hạn sinh. Đây là nghĩa của các từ này trong @sec:schm-varieties.

::: proposition prop:mph-finite-type-permanence (Các quy tắc cho kiểu hữu hạn)
1. Các tính chất “có kiểu hữu hạn địa phương”, “có kiểu hữu hạn”, và các tính chất tương ứng với “trình bày”, mang tính địa phương trên đích. Chúng được bảo toàn khi lấy hợp thành và khi đổi cơ sở.
2. Các phép nhúng mở có trình bày hữu hạn địa phương. Các phép nhúng đóng có kiểu hữu hạn.
3. Cho $f : X \to Y$ và $g : Y \to S$ là các cấu xạ. Nếu $g \circ f$ có kiểu hữu hạn địa phương thì $f$ có kiểu hữu hạn địa phương.
4. Cho $Y$ là Noether địa phương và $f : X \to Y$ có kiểu hữu hạn địa phương. Khi đó $X$ là Noether địa phương, và $f$ có trình bày hữu hạn địa phương. Nếu $Y$ là Noether và $f$ có kiểu hữu hạn thì $X$ là Noether.
:::

::: proof
1. Lấy các phủ afin, rồi dùng @prop:mph-finite-type-test, phần 1 của @lem:mph-algebra-pieces và @prop:mph-permanence. Với phép đổi cơ sở sang $S'$, lấy các tập mở afin $U \times_V T$ của @thm:fpr-existence.
2. Với một phép nhúng mở, nghịch ảnh của một tập mở afin $V$ được phủ bởi các tập mở cơ bản $V_a$ của $V$, và $\mathcal{O}_Y(V)_a = \mathcal{O}_Y(V)[x]/(ax - 1)$ có trình bày hữu hạn. Một phép nhúng đóng là $\operatorname{Spec} A/I \to \operatorname{Spec} A$ trên các mảnh afin, và nó là afin.
3. Lấy các tập mở afin $W \subseteq S$, $V \subseteq g^{-1}(W)$ và $U \subseteq f^{-1}(V)$. Nếu hữu hạn phần tử sinh ra $\mathcal{O}_X(U)$ trên $\mathcal{O}_S(W)$ thì chúng sinh ra nó trên $\mathcal{O}_Y(V)$.
4. Một đại số hữu hạn sinh trên một vành Noether là Noether và có trình bày hữu hạn. Nếu $Y$ là Noether thì nó là một hợp hữu hạn của các tập mở afin $V_i$, và $f^{-1}(V_i)$ là tựa compact. Vậy $X$ là một hợp hữu hạn của các phổ của các vành Noether.
:::

::: lean prop:mph-finite-type-permanence
:::

Theo phần 3 và phần 4, mỗi $S$-cấu xạ giữa các lược đồ kiểu hữu hạn trên một lược đồ Noether $S$ đều có kiểu hữu hạn.

::: example ex:mph-finite-type (Có kiểu hữu hạn và không)
1. Các cấu xạ $\mathbb{A}^n_S \to S$ và $\mathbb{P}^n_S \to S$ có kiểu hữu hạn. Vậy $Z \to S$ có kiểu hữu hạn với mỗi lược đồ con đóng $Z$ của $\mathbb{P}^n_S$.
2. Cấu xạ $\operatorname{Spec}\mathbb{Z}[x]/(2x - 1) \to \operatorname{Spec}\mathbb{Z}$ có kiểu hữu hạn, và $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$ thì không. Vậy thớ tổng quát của một lược đồ $X$ kiểu hữu hạn trên $\mathbb{Z}$ có kiểu hữu hạn trên $\mathbb{Q}$, nhưng nó có kiểu hữu hạn trên $\mathbb{Z}$ chỉ khi nó rỗng. Trường thặng dư của một điểm đóng của thớ tổng quát chứa $\mathbb{Q}$, và một trường hữu hạn sinh như một vành thì hữu hạn (@prop:nlst-z-residue).
3. Hợp rời của vô hạn bản sao của $\operatorname{Spec} k$ có kiểu hữu hạn địa phương trên $k$ nhưng không có kiểu hữu hạn.
:::

## Định lý Chevalley

Ta trở lại với các ảnh. Trong một không gian Noether $X$, một [[constructible-set|tập xây dựng được]] là một hợp hữu hạn của các tập đóng địa phương $U \cap Z$. Đây là @def:vdim-constructible, mà G7 phát biểu cho không gian của một đa tạp. Các hợp hữu hạn, các giao hữu hạn và các phần bù của những tập như vậy là xây dựng được: phần bù của $U \cap Z$ là $(X \setminus U) \cup (X \setminus Z)$.

Các cấu xạ kiểu hữu hạn giữa các lược đồ Noether biến các tập xây dựng được thành các tập xây dựng được. Đây là **định lý Chevalley về ảnh**. Công cụ chính là một bổ đề về các đại số. Trên một tập mở nhỏ của cơ sở, một đại số kiểu hữu hạn là một mở rộng hữu hạn của một vành đa thức.

::: lemma lem:mph-generic-structure (Cấu trúc trên một tập mở nhỏ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ là một miền nguyên với trường các thương $K$, và cho $B$ là một $A$-đại số kiểu hữu hạn.

1. Nếu $B \otimes_A K = 0$ thì có một phần tử khác không $a \in A$ với $B_a = 0$.
2. Nếu $B \otimes_A K \ne 0$ thì có một phần tử khác không $a \in A$ và các phần tử $t_1, \dots, t_e \in B_a$ độc lập đại số trên $A_a$, sao cho $B_a$ là một đại số hữu hạn trên $A_a[t_1, \dots, t_e]$. Nói riêng, $\operatorname{Spec} B_a \to \operatorname{Spec} A_a$ là toàn ánh.
:::

::: proof
Một phần tử của $B$ được gửi đến $0$ trong $B_K = B \otimes_A K$ khi và chỉ khi một phần tử khác không của $A$ triệt tiêu nó. Nếu $B_K = 0$ thì một $a \ne 0$ nào đó triệt tiêu $1 \in B$, và $B_a = 0$. Đây là phần 1.

Cho $B_K \ne 0$. Theo @prop:nlst-finite-field-normalization có các phần tử $t_1, \dots, t_e \in B_K$ độc lập đại số trên $K$ sao cho $B_K$ hữu hạn trên $K[t_1, \dots, t_e]$. Ta có thể nhân mỗi $t_i$ với một phần tử khác không của $A$. Vậy ta giả sử rằng $t_i$ là ảnh của một phần tử của $B$, mà ta cũng gọi là $t_i$. Cho $b_1, \dots, b_m$ sinh ra $B$ trên $A$. Mỗi $b_j$ thỏa mãn một phương trình monic trên $K[t_1, \dots, t_e]$ trong $B_K$. Chỉ có hữu hạn hệ số trong $K$ xuất hiện. Vậy với một phần tử khác không $a \in A$ nào đó, tất cả chúng nằm trong $A_a$. Sau khi nhân $a$ với một phần tử khác không nữa, các phương trình đúng trong $B_a$ chứ không chỉ trong $B_K$. Vậy $B_a$ được sinh bởi hữu hạn phần tử nguyên trên $A_a[t_1, \dots, t_e]$, và nó là hữu hạn. Các $t_i$ độc lập đại số trên $A_a$, vì chúng độc lập đại số trên $K$ trong $B_K$.

*Toàn ánh.* Một iđêan nguyên tố $\mathfrak{p}$ của $A_a$ là nghịch ảnh của iđêan nguyên tố $\mathfrak{p}A_a[t_1, \dots, t_e]$ của vành đa thức. Iđêan nguyên tố này là nghịch ảnh của một iđêan nguyên tố của $B_a$ theo @thm:intx-lying-over.
:::

::: theorem thm:mph-chevalley (Định lý Chevalley về ảnh)
Cho $Y$ là một lược đồ Noether và $f : X \to Y$ là một cấu xạ kiểu hữu hạn. Nếu $C \subseteq X$ là xây dựng được thì $f(C)$ là xây dựng được trong $Y$. Nói riêng, $f(X)$ là xây dựng được.
:::

::: proof
*Bước 1. Chỉ cần xét $f(X)$ với các lược đồ afin.* Tập $C$ là một hợp hữu hạn của các tập $U \cap Z$. Cho mỗi $U \cap Z$ cấu trúc của một lược đồ con đóng rút gọn của $U$ (@prop:fpr-reduced). Lược đồ $X$ là Noether, nên $U \cap Z \to X$ là một cấu xạ kiểu hữu hạn. Vậy ta có thể thay $X$ bằng $U \cap Z$ và giả sử $C = X$. Phủ $Y$ bằng hữu hạn tập mở afin $V$, và phủ mỗi $f^{-1}(V)$ bằng hữu hạn tập mở afin $U$. Một tập con của $V$ xây dựng được trong $V$ thì xây dựng được trong $Y$. Vậy cho $Y = \operatorname{Spec} A$ và $X = \operatorname{Spec} B$.

*Bước 2. Xuống một bước.* Cho $Z$ là một tập con đóng bất khả quy của $Y$. Ta chứng tỏ rằng $Z$ có một tập con mở khác rỗng $W$ với $W \subseteq f(X)$ hoặc $W \cap f(X) = \varnothing$. Cho $Z = V(\mathfrak{p})$, nên $A/\mathfrak{p}$ là một miền nguyên, và $f^{-1}(Z)$ là tập các iđêan nguyên tố của $B/\mathfrak{p}B$. Áp dụng @lem:mph-generic-structure cho đại số $B/\mathfrak{p}B$ trên $A/\mathfrak{p}$. Ta được một phần tử khác không $a \in A/\mathfrak{p}$. Với $W = D(a) \subseteq Z$, hoặc không điểm nào của $W$ nằm trong ảnh, hoặc mọi điểm của nó nằm trong ảnh.

*Bước 3. Quy nạp Noether.* Giả sử rằng $f(X)$ không xây dựng được. Trong số các tập con đóng $Z$ của $Y$ mà $f(X) \cap Z$ không xây dựng được có một tập tối tiểu, vì $Y$ là một không gian Noether. Tập rỗng là xây dựng được, nên $Z \ne \varnothing$. Nếu $Z = Z_1 \cup Z_2$ với các tập đóng nhỏ hơn thì $f(X) \cap Z$ là hợp của hai tập xây dựng được. Vậy $Z$ là bất khả quy. Lấy $W$ từ Bước 2. Khi đó
$$ f(X) \cap Z = \big( f(X) \cap W \big) \cup \big( f(X) \cap (Z \setminus W) \big) . $$ {#eq:mph-chevalley}
Tập thứ nhất là $W$ hoặc $\varnothing$. Tập thứ hai là xây dựng được, vì $Z \setminus W$ là một tập đóng nhỏ hơn. Vậy $f(X) \cap Z$ là xây dựng được, mâu thuẫn.
:::

::: lean thm:mph-chevalley
:::

Trong @fig:mph-chevalley ta theo dõi chứng minh này cho ánh xạ của @sec:mph-opening.

::: figure fig:mph-chevalley {fig=g13-mph-chevalley width=0.95}
Chứng minh cho $(x, y) \mapsto (x, xy)$. Mỗi bước xét tập đóng $Z$ còn lại, và quyết định trên một phần mở $W$ của $Z$. Bước 1: $Z$ là mặt phẳng, và $W = D(u)$ nằm trong ảnh. Bước 2: $Z$ là đường thẳng $u = 0$, và $W$, đường thẳng bỏ đi gốc tọa độ, không nằm trong ảnh. Bước 3: $Z$ là gốc tọa độ, và nó nằm trong ảnh.
:::

Các quyết định đến từ @lem:mph-generic-structure. Đầu tiên $k[x, y]_u = k[u, v]_u$, với $e = 0$. Sau đó $v$ triệt tiêu đại số $k[x, y]/(x) = k[y]$ trên $k[v]$, vì nó được gửi đến $xy = 0$. Cuối cùng, $k[y]$ trên $k$ có $e = 1$.

Chứng minh này mang tính kiến thiết, trừ việc chọn một $Z$ tối tiểu. Trong @sec:mph-computing nó trở thành một thuật toán.

::: corollary cor:mph-generic-image (Ảnh ở gần điểm tổng quát) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $Y$ là một lược đồ Noether bất khả quy với điểm tổng quát $\eta$, và cho $f : X \to Y$ có kiểu hữu hạn.

1. Nếu thớ tổng quát $X_\eta$ không rỗng thì $f(X)$ chứa một tập mở khác rỗng của $Y$.
2. Nếu $X_\eta = \varnothing$ thì có một tập mở khác rỗng $V$ của $Y$ với $f^{-1}(V) = \varnothing$.
:::

::: proof
Cho $C$ là một tập xây dựng được của $Y$ chứa $\eta$. Khi đó $\eta \in U \cap Z \subseteq C$ với một tập mở $U$ và một tập đóng $Z$. Vậy $Z = Y$, và $C$ chứa tập mở khác rỗng $U$. Với phần 1 lấy $C = f(X)$, và với phần 2 lấy phần bù của $f(X)$.
:::

Thớ tổng quát là một lược đồ trên một trường, nhưng nó quyết định điều xảy ra trên một tập mở. Với $Y = \operatorname{Spec}\mathbb{Z}$, điều này nói về một hệ phương trình đa thức với hệ số nguyên. Nếu hệ có một nghiệm trong một trường nào đó có đặc số $0$ thì nó có nghiệm trong các trường có đặc số $p$ với hầu hết mọi $p$. Nếu nó không có nghiệm nào trong đặc số $0$ thì nó chỉ có nghiệm với hữu hạn $p$.

::: pitfall pit:mph-not-finite-type (Cần kiểu hữu hạn)
Với $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$, thớ tổng quát không rỗng, nhưng ảnh không chứa tập mở khác rỗng nào. Mọi điều kiện khác của @cor:mph-generic-image đều đúng. Bước nào của chứng minh không còn đúng? Trong @lem:mph-generic-structure, một phần tử $a$ phải khử mẫu số của mọi phần tử sinh, và ở đây có vô hạn phần tử sinh.
:::

Định lý này có một dạng không dùng đến từ “Noether”. Ảnh của một tập xây dựng được qua một cấu xạ trình bày hữu hạn là xây dựng được, với một định nghĩa thích hợp của các tập xây dựng được [@grothendieck1964, Theorem 1.8.4].

::: check chk:mph-finite-type
1. Những $\mathbb{Z}$-đại số nào sau đây có kiểu hữu hạn: $\mathbb{Z}[1/10]$, $\mathbb{Z}_{(5)}$, $\mathbb{Z}[\sqrt{2}]$, $\mathbb{F}_2(t)$?
2. Phép bao hàm $U \to Y$ trong phần 2 của @ex:mph-quasi-compact có trình bày hữu hạn địa phương không? Nó có kiểu hữu hạn không?
3. Theo các bước của chứng minh của @thm:mph-chevalley cho cấu xạ $\operatorname{Spec}\mathbb{Z}[x]/(6x - 3) \to \operatorname{Spec}\mathbb{Z}$.
4. Hãy nêu một tập xây dựng được của $\mathbb{A}^1_k$ không mở cũng không đóng, hoặc chứng tỏ rằng không có tập nào như vậy.
:::
