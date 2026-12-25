---
title: "Phép nhúng"
source: content/G13-schemes/04-fibre-products/06-fpr-immersions.md
source_hash: "dc3636be"
translator: agent
reviewed_by: ""
---

## Phép nhúng mở và phép nhúng đóng

Một tập con mở của một lược đồ là một lược đồ chỉ theo một cách. Một tập con đóng thì khác: trên điểm $x = 0$ của một đường thẳng có các vành $k[x]/(x)$, $k[x]/(x^2)$, $k[x]/(x^3)$, v.v. Vậy một phần đóng của một lược đồ cần có một bó các hàm trong dữ liệu của nó. Trong cuốn sách này, “phép nhúng” dịch từ tiếng Anh *immersion*.

::: definition def:fpr-immersions (Các phép nhúng)
Cho $i : Z \to X$ là một cấu xạ giữa các lược đồ.

1. Ta gọi $i$ là một **phép nhúng mở các lược đồ** nếu nó là một đẳng cấu từ $Z$ lên một lược đồ con mở của $X$.
2. Ta gọi $i$ là một **phép nhúng đóng các lược đồ** nếu $i(Z)$ là đóng trong $X$, ánh xạ $i : Z \to i(Z)$ là một phép đồng phôi, và đồng cấu giữa các bó $\mathcal{O}_X \to i_*\mathcal{O}_Z$ là toàn ánh.
3. Ta gọi $i$ là một **phép nhúng các lược đồ** nếu nó là hợp thành của một phép nhúng đóng $Z \to U$ rồi một phép nhúng mở $U \to X$.

Một **lược đồ con đóng** của $X$ là một phép nhúng đóng $i : Z \to X$. Hai phép nhúng đóng $i$ và $i'$ cho cùng một lược đồ con đóng nếu $i' = i \circ u$ với một đẳng cấu $u$.
:::

::: lean def:fpr-immersions
:::

Một đồng cấu giữa các bó là toàn ánh khi nó là toàn ánh trên mọi thớ của bó. Cho $i : Z \to i(Z)$ là một phép đồng phôi lên một tập đóng. Thớ của bó $i_*\mathcal{O}_Z$ tại $x = i(z)$ là $\mathcal{O}_{Z, z}$, và tại một điểm nằm ngoài $i(Z)$ nó là $0$. Vậy phần thứ ba của điều kiện 2 nói rằng $\mathcal{O}_{X, i(z)} \to \mathcal{O}_{Z, z}$ là toàn ánh với mỗi $z \in Z$. Nói riêng, $z$ và $i(z)$ có cùng trường thặng dư.

Các điều kiện của một phép nhúng mở hoặc đóng có thể được kiểm tra trên các tập của một phủ mở của $X$. Nếu $X = \bigcup_j U_j$ và mỗi $i^{-1}(U_j) \to U_j$ là một phép nhúng đóng thì $i$ cũng vậy. Điều này đúng vì “đóng”, “phép đồng phôi lên ảnh” và điều kiện trên các thớ của bó đều là địa phương trên $X$.

::: pitfall pit:fpr-surjective-sheaf (Toàn ánh trên các thớ của bó)
Một phép nhúng đóng không nhất thiết là toàn ánh trên các hàm toàn cục. Cho $Z$ là hợp của hai điểm đóng $0$ và $\infty$ của $\mathbb{P}^1_k$, với $\mathcal{O}(Z) = k \times k$. Các hàm toàn cục trên $\mathbb{P}^1_k$ chỉ là các hằng số, nên $k \to k \times k$ không phải là toàn ánh. Với $X$ là afin, định lý tiếp theo loại trừ điều này.
:::

## Các lược đồ con đóng của một lược đồ afin

::: theorem thm:fpr-closed-affine (Các lược đồ con đóng của một lược đồ afin) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X = \operatorname{Spec} A$.

1. Với mỗi iđêan $I$ của $A$, cấu xạ $\operatorname{Spec} A/I \to X$ là một phép nhúng đóng có ảnh là $V(I)$.
2. Cho $i : Z \to X$ là một phép nhúng đóng. Khi đó $Z$ là afin, và $A \to \Gamma(Z, \mathcal{O}_Z)$ là toàn ánh. Gọi $I$ là hạt nhân của nó, ta có $Z = \operatorname{Spec} A/I$ như các lược đồ con đóng.
3. Vậy $I \mapsto \operatorname{Spec} A/I$ là một song ánh từ các iđêan của $A$ đến các lược đồ con đóng của $X$. Cấu xạ $\operatorname{Spec} A/J \to X$ phân tích qua $\operatorname{Spec} A/I$ khi và chỉ khi $I \subseteq J$.
:::

Iđêan $I = A$ ứng với lược đồ rỗng, và $I = (0)$ ứng với $X$.

::: proof
1. Theo phần 1 của @prop:aff-closed, ánh xạ này là một phép đồng phôi lên tập đóng $V(I)$. Đồng cấu trên các thớ của bó tại một iđêan nguyên tố $\mathfrak{p} \in V(I)$ là $A_{\mathfrak{p}} \to A_{\mathfrak{p}}/IA_{\mathfrak{p}}$, và nó là toàn ánh.
2. Đặt $B = \Gamma(Z, \mathcal{O}_Z)$, và cho $\varphi : A \to B$ là đồng cấu của $i$. Ta có $i^{-1}(D(g)) = Z_{\varphi(g)}$ với $g \in A$ theo @eq:aff-preimage.

   *Các mảnh afin có dạng $Z_{\varphi(g)}$.* Cho $x \in X$. Ta tìm $g \in A$ với $x \in D(g)$ và $Z_{\varphi(g)}$ là afin. Nếu $x \notin i(Z)$ thì có một tập mở cơ bản $D(g)$ chứa $x$ mà không cắt tập đóng $i(Z)$. Khi đó $Z_{\varphi(g)} = \varnothing$, và đây là lược đồ afin của vành không. Nếu $x = i(z)$, ta lấy một lân cận mở afin $W$ của $z$ trong $Z$. Vì $i$ là một phép đồng phôi lên ảnh của nó, ta có $i(W) = i(Z) \cap O$ với một tập mở $O$ của $X$. Lấy $g$ với $x \in D(g) \subseteq O$. Khi đó $Z_{\varphi(g)} = i^{-1}(D(g)) \subseteq W$. Vậy $Z_{\varphi(g)}$ là tập mở cơ bản của hàm $\varphi(g)|_W$ trong lược đồ afin $W$, và nó là afin.

   *Lược đồ $Z$ là afin.* Các tập $D(g)$ của bước thứ nhất phủ $X$, và $X$ là tựa compact (@prop:prsp-quasi-compact). Vậy hữu hạn tập trong số đó, $D(g_1), \dots, D(g_n)$, phủ $X$. Khi đó $g_1, \dots, g_n$ sinh ra iđêan $A$. Các phần tử $\varphi(g_1), \dots, \varphi(g_n)$ sinh ra iđêan $B$, vì $\varphi$ gửi một phương trình $1 = \sum_j c_jg_j$ đến một phương trình như vậy trong $B$. Các tập $Z_{\varphi(g_j)}$ là afin. Theo @thm:schm-affine-criterion lược đồ $Z$ là afin, nên $Z = \operatorname{Spec} B$.

   *Đồng cấu $\varphi$ là toàn ánh.* Theo @prop:lclz-exact-local chỉ cần $A_{\mathfrak{p}} \to B_{\mathfrak{p}} = B \otimes_A A_{\mathfrak{p}}$ là toàn ánh với mỗi iđêan nguyên tố $\mathfrak{p}$ của $A$. Các iđêan nguyên tố của $B_{\mathfrak{p}}$ là các iđêan nguyên tố $\mathfrak{q}'$ của $B$ với $\varphi^{-1}(\mathfrak{q}') \subseteq \mathfrak{p}$. Điều kiện này nói rằng $\mathfrak{p}$ nằm trong bao đóng của điểm $i(\mathfrak{q}')$. Nếu $\mathfrak{p} \notin i(Z)$ thì không có $\mathfrak{q}'$ nào như vậy, vì $i(Z)$ là đóng. Vậy $B_{\mathfrak{p}} = 0$. Nếu $\mathfrak{p} = i(\mathfrak{q})$ thì $\mathfrak{q}$ nằm trong bao đóng của $\mathfrak{q}'$, vì $i$ là một phép đồng phôi lên $i(Z)$. Vậy $\mathfrak{q}' \subseteq \mathfrak{q}$. Do đó $B_{\mathfrak{p}}$ là một vành địa phương trong đó các phần tử của $B \setminus \mathfrak{q}$ khả nghịch, và $B_{\mathfrak{p}} = B_{\mathfrak{q}}$. Đồng cấu $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ là đồng cấu của $i$ trên các thớ của bó, và nó là toàn ánh.

   Vậy $\varphi$ cho một đẳng cấu $A/I \to B$, và $\operatorname{Spec} B \to \operatorname{Spec} A/I$ là một đẳng cấu trên $X$.
3. Theo phần 2, mỗi lược đồ con đóng đến từ một iđêan. Phần 4 của @prop:aff-closed là khẳng định về việc phân tích qua. Nếu $I$ và $J$ cho cùng một lược đồ con đóng thì $I \subseteq J$ và $J \subseteq I$.
:::

@fig:fpr-closed cho thấy các lược đồ con đóng của một đường thẳng. Với một đường thẳng trên một trường $k$, các iđêan khác $(0)$ là các iđêan $(F)$ với $F$ monic. Vậy các lược đồ con đóng không phải là cả đường thẳng là các tập hữu hạn gồm các điểm đóng, với một bội tại mỗi điểm. Với nhiều biến thì có nhiều khả năng hơn: các iđêan $(x, y^2)$ và $(x^2, xy, y^2)$ của $k[x, y]$ có cùng tập không điểm với $(x, y)$.

::: figure fig:fpr-closed {fig=g13-fpr-closed width=0.95}
Các lược đồ con đóng của đường thẳng $\operatorname{Spec} k[x]$ và các iđêan của chúng. Một iđêan lớn hơn cho một lược đồ con nhỏ hơn. Một hình tròn quanh một điểm biểu thị một bội.
:::

::: corollary cor:fpr-closed-pieces (Các lược đồ con đóng trên các mảnh afin) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $i : Z \to X$ là một phép nhúng đóng và $U = \operatorname{Spec} A$ là một tập mở afin của $X$. Khi đó $i^{-1}(U) = \operatorname{Spec} A/I$ với một iđêan $I$ của $A$. Nói riêng, $i^{-1}(U)$ là afin. Một cấu xạ $g : T \to X$ phân tích qua $i$ theo nhiều nhất một cách.
:::

::: proof
Thu hẹp $i^{-1}(U) \to U$ là một phép nhúng đóng, và @thm:fpr-closed-affine áp dụng được. Với câu cuối, cho $h, h' : T \to Z$ với $i \circ h = i \circ h' = g$. Trên $g^{-1}(U)$ chúng bằng nhau theo phần 3 của @prop:aff-closed, và các tập $g^{-1}(U)$ phủ $T$.
:::

## Hợp thành và phép đổi cơ sở

::: proposition prop:fpr-immersions (Các phép nhúng qua hợp thành và phép đổi cơ sở)
1. Hợp thành của hai phép nhúng đóng là một phép nhúng đóng. Phép đổi cơ sở của một phép nhúng đóng là một phép nhúng đóng.
2. Điều tương tự đúng với các phép nhúng mở và với các phép nhúng.
3. Hợp thành của một phép nhúng mở rồi một phép nhúng đóng là một phép nhúng.
:::

::: proof
1. *Hợp thành.* Với $Z \to Y \to X$ và một tập mở afin $\operatorname{Spec} A$ của $X$, các nghịch ảnh trong $Y$ và $Z$ là $\operatorname{Spec} A/I$ và $\operatorname{Spec} A/J$ với $I \subseteq J$. Vậy hợp thành là một phép nhúng đóng trên các tập của một phủ afin của $X$.

   *Phép đổi cơ sở.* Cho $i : Z \to X$ là một phép nhúng đóng và $g : X' \to X$. Lấy các tập mở afin $U = \operatorname{Spec} A$ của $X$ và $U' = \operatorname{Spec} A'$ của $X'$ với $g(U') \subseteq U$. Cho $i^{-1}(U) = \operatorname{Spec} A/I$. Theo @lem:fpr-open và @lem:fpr-affine, nghịch ảnh của $U'$ trong $Z \times_X X'$ là phổ của $A/I \otimes_A A' = A'/IA'$. Vậy nó là một lược đồ con đóng của $U'$. Các tập $U'$ phủ $X'$.
2. Với các phép nhúng mở, khẳng định về hợp thành là rõ từ định nghĩa, và khẳng định về phép đổi cơ sở nằm trong @ex:fpr-open-intersection. Một phép nhúng $Z \to U \to X$ có phép đổi cơ sở $Z' \to g^{-1}(U) \to X'$, hợp thành của một phép nhúng đóng rồi một phép nhúng mở. Với hợp thành của các phép nhúng, ta cần phần 3.
3. Cho $V \to Z$ là một phép nhúng mở và $Z \to X$ là một phép nhúng đóng. Vì $Z$ mang tôpô con cảm sinh từ $X$, nên có một tập mở $O \subseteq X$ với $V = Z \cap O$. Khi đó $V \to O$ là phép đổi cơ sở của $Z \to X$ sang $O$, nên nó là một phép nhúng đóng. Theo sau nó là phép nhúng mở $O \to X$.

*Phần 2, hợp thành của các phép nhúng.* Cho $Y \to V \to Z \to U \to X$ lần lượt là đóng, mở, đóng và mở. Theo phần 3 ta có thể thay $V \to Z \to U$ bằng $V \to O \to U$, đóng rồi mở. Bây giờ $Y \to V \to O$ là một phép nhúng đóng và $O \to U \to X$ là một phép nhúng mở.
:::

::: lean prop:fpr-immersions
:::

Thứ tự trong định nghĩa của một phép nhúng là quan trọng. Theo phần 3, thứ tự kia cũng cho các phép nhúng. Nhưng không phải mỗi phép nhúng đều là hợp thành của một phép nhúng mở rồi một phép nhúng đóng. Stacks project có một phản ví dụ, với một $Z$ không rút gọn trong một lược đồ $X$ không phải là Noether [@stacksproject2026, Tag 01QW]. Trong @sec:fpr-reduced ta thấy rằng hai thứ tự cho cùng kết quả khi $Z$ là rút gọn.

## Phép giao

::: definition def:fpr-intersection (Giao của các lược đồ con đóng) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $Z$ và $Z'$ là các lược đồ con đóng của $X$. **Giao theo nghĩa lược đồ** của chúng là $Z \cap Z' = Z \times_X Z'$.
:::

Theo @prop:fpr-immersions, các cấu xạ $Z \times_X Z' \to Z' \to X$ làm cho nó thành một lược đồ con đóng của $X$. Một cấu xạ đến $X$ phân tích qua $Z \cap Z'$ khi và chỉ khi nó phân tích qua $Z$ và qua $Z'$. Theo @prop:fpr-points, tập nền của nó là giao của hai tập. Trên các mảnh afin nó được cho bởi tổng của hai iđêan (@exr:fpr-sum-ideals).

::: example ex:fpr-conic-lines (Một conic và các đường thẳng qua một điểm)
Cho $k$ là một trường. Conic $Q$ có phương trình $x^2 = yz$ và đường thẳng $L_c$ có phương trình $y = cz$, $c \in k$, là các lược đồ con đóng của $\mathbb{P}^2_k$. Trên mỗi mảnh trong ba mảnh afin, một tọa độ bằng $1$, và phương trình sinh ra một iđêan. Trên một phần giao, hai phương trình như vậy sai khác một phần tử khả nghịch, nên ở đó các iđêan trùng nhau. Các mảnh dán lại thành một lược đồ con đóng, như trong chứng minh của @lem:fpr-ideals ở mục tiếp theo. Trên mảnh $z = 1$, chúng có các iđêan $(y - x^2)$ và $(y - c)$. Một điểm có $z = 0$ nằm trên cả hai thì có $x^2 = 0$ và $y = 0$, nên không có điểm nào như vậy. Do đó
$$ Q \cap L_c = \operatorname{Spec} k[x]/(x^2 - c) . $$ {#eq:fpr-conic-line}
Mọi đường thẳng $L_c$ đi qua điểm $(1 : 0 : 0)$, và điểm này không nằm trên $Q$. Với $k = \mathbb{R}$ và $c > 0$ giao có hai điểm, còn với $c < 0$ nó là một điểm với trường thặng dư $\mathbb{C}$. Đường thẳng $L_0$ là một tiếp tuyến, và $Q \cap L_0 = \operatorname{Spec} k[x]/(x^2)$ ghi lại điều này (@fig:fpr-nonreduced-intersection). Vành trong @eq:fpr-conic-line có số chiều $2$ trong mọi trường hợp. Đây là số $2 \cdot 1$ của định lý Bézout, không cần một quy tắc riêng cho các tiếp tuyến.
:::

::: figure fig:fpr-nonreduced-intersection {fig=g13-fpr-nonreduced-intersection width=0.95}
Conic $y = x^2$ trong mảnh $z = 1$ với các đường thẳng $y = 1$, $y = 0$ và $y = -1$. Các giao là hai điểm, một điểm kép, và một điểm với trường thặng dư $\mathbb{C}$ mà hình vẽ các điểm thực không cho thấy.
:::

::: check chk:fpr-immersions
1. Những lược đồ con đóng nào của $\operatorname{Spec}\mathbb{Z}$ có tập nền $\{(2), (3)\}$?
2. Cấu xạ $\operatorname{Spec} k[x, 1/x] \to \operatorname{Spec} k[x]$ là một phép nhúng đóng, một phép nhúng mở hay không phải loại nào trong hai loại?
3. Cho $i$ vừa là một phép nhúng đóng vừa là một phép nhúng mở. Bạn có thể nói gì về ảnh của nó?
4. Tìm giao của các đường cong $y = x^3$ và $y = 0$ trong $\mathbb{A}^2_k$. Nó có bao nhiêu điểm, và vành của nó có số chiều bao nhiêu trên $k$?
:::
