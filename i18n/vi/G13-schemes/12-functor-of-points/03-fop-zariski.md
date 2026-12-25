---
title: "Bó Zariski"
source: content/G13-schemes/12-functor-of-points/03-fop-zariski.md
source_hash: "88ddfe3c"
translator: agent
reviewed_by: ""
---

## Các điểm dán được với nhau

Cho $F$ là một hàm tử phản biến từ các $S$-lược đồ đến các tập hợp. Với một cấu xạ $g : T' \to T$ và $\xi \in F(T)$, ta viết $g^\ast\xi \in F(T')$ cho ảnh của $\xi$, và viết $\xi|_{T'}$ nếu $g$ là phép bao hàm của một lược đồ con mở. Những $F$ nào có dạng $h_X$? Có một điều kiện dễ thấy. Các cấu xạ dán được với nhau, nên các phần tử của $F(T)$ cũng phải dán được với nhau (@fig:fop-sheaf).

::: definition def:fop-sheaf (Bó Zariski)
Hàm tử $F$ là một **bó Zariski** nếu điều sau đúng với mỗi $S$-lược đồ $T$ và mỗi phủ mở $T = \bigcup_i T_i$. Với mọi họ $\xi_i \in F(T_i)$ thỏa mãn $\xi_i|_{T_i \cap T_j} = \xi_j|_{T_i \cap T_j}$ với mọi $i, j$, tồn tại đúng một $\xi \in F(T)$ sao cho $\xi|_{T_i} = \xi_i$ với mọi $i$.

Một hàm tử hiệp biến $G$ trên các $k$-đại số là một *bó Zariski* nếu điều sau đúng với mọi $a_1, \dots, a_r$ sinh ra iđêan đơn vị của một $k$-đại số $A$. Ánh xạ $G(A) \to \prod_i G(A_{a_i})$ là đơn ánh. Ảnh của nó là tập các họ có $\xi_i = \xi_j$ trong $G(A_{a_ia_j})$ với mọi $i, j$.
:::

::: lean def:fop-sheaf
:::

Vậy $F$ là một bó trên mỗi lược đồ $T$, và các bó này tương thích với nhau. Với lược đồ rỗng và phủ rỗng, điều kiện nói rằng $F(\varnothing)$ có một phần tử. Với vành không ta lấy $r = 0$.

::: figure fig:fop-sheaf {fig=g13-fop-sheaf width=0.95}
Các phần tử của $F$ trên ba tập mở của $T$, trùng nhau trên các phần giao. Các mảnh được vẽ ở những độ cao khác nhau để dễ phân biệt. Nếu $F$ là một bó Zariski thì chúng là các thu hẹp của đúng một phần tử trên $T$.
:::

::: proposition prop:fop-sheaf (Các điểm dán được với nhau) {lean="none: thư viện này chỉ có phần 1 cho các lược đồ trên vành số nguyên, chưa có phần 2"}
1. Với một $S$-lược đồ $X$, hàm tử $h_X$ là một bó Zariski. Nếu $S = \operatorname{Spec} k$ thì $A \mapsto X(A)$ là một bó Zariski trên các $k$-đại số.
2. Cho $u : F \to G$ là một phép biến đổi tự nhiên giữa các bó Zariski trên các $S$-lược đồ. Nếu $u$ là song ánh trên $T$ với mọi lược đồ afin $T$ thì nó là song ánh với mọi $T$.
:::

::: proof
1. Khẳng định thứ nhất là @prop:lrs-glue-morphisms: các cấu xạ $T_i \to X$ dán lại thành đúng một cấu xạ $T \to X$, và nó tôn trọng các cấu xạ đến $S$. Với khẳng định thứ hai, lấy $T = \operatorname{Spec} A$ và $T_i = D(a_i)$. Các tập này phủ $T$ khi và chỉ khi các $a_i$ sinh ra iđêan đơn vị, và $D(a_i) \cap D(a_j) = D(a_ia_j)$.
2. *Đơn ánh.* Cho $\xi, \xi' \in F(T)$ có cùng một ảnh. Trên mỗi tập mở afin của $T$ chúng bằng nhau, và các tập này phủ $T$. Vậy $\xi = \xi'$. *Toàn ánh.* Cho $\eta \in G(T)$. Với mỗi tập mở afin $V \subseteq T$ có đúng một $\xi_V \in F(V)$ với $u(\xi_V) = \eta|_V$. Nhờ tính duy nhất, $\xi_V|_W = \xi_W$ với $W \subseteq V$ afin. Các tập mở afin $W \subseteq V \cap V'$ phủ $V \cap V'$, nên $\xi_V$ và $\xi_{V'}$ trùng nhau ở đó. Do đó các $\xi_V$ dán lại thành một $\xi \in F(T)$ nào đó. Các phần tử $u(\xi)$ và $\eta$ trùng nhau trên mỗi $V$, nên chúng bằng nhau.
:::

Theo lập luận của phần 2, một đẳng cấu giữa các bó Zariski trên các lược đồ afin mở rộng được lên mọi $S$-lược đồ. Vậy một bó như vậy được xác định bởi các giá trị của nó trên các lược đồ afin, cùng với các ánh xạ giữa chúng. Ta có thể định nghĩa một hàm tử trên mọi lược đồ mà vẫn tính toán với các vành.

::: example ex:fop-not-sheaf (Các vectơ sai khác phần tử khả nghịch không dán được)
Với một lược đồ $T$, xét các cặp $(a, b)$ trong $\Gamma(T, \mathcal{O}_T)^2$ sao cho tại mỗi điểm của $T$ ít nhất một trong hai phần tử $a, b$ khả nghịch. Gọi $P(T)$ là tập các cặp này, sai khác phép nhân với các phần tử khả nghịch của $\Gamma(T, \mathcal{O}_T)$. Nó trông giống đường thẳng xạ ảnh. Cho $B = \mathbb{Z}[\sqrt{-5}]$, $w = 1 + \sqrt{-5}$ và $\bar{w} = 1 - \sqrt{-5}$. Theo @exr:schm-class-group, lớp của $(2, w)$ trên $D(2)$ và lớp của $(\bar{w}, 3)$ trên $D(3)$ trùng nhau trên $D(6)$, và không có phần tử nào của $P(\operatorname{Spec} B)$ thu hẹp thành cả hai lớp. Vậy $P$ không phải là một bó Zariski, và nó không phải là hàm tử của một lược đồ.
:::

## Các mảnh mở

Điều kiện thứ hai nói rằng $F$ được phủ bởi các hàm tử của các lược đồ. Muốn vậy ta cần các hàm tử con mở, mà không cần biết trước một không gian nào.

::: definition def:fop-open-subfunctor (Hàm tử con mở) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một *hàm tử con* $F' \subseteq F$ cho một tập con $F'(T) \subseteq F(T)$ với mỗi $T$, sao cho $g^\ast$ gửi $F'(T)$ vào $F'(T')$ với mỗi $g : T' \to T$. Nó là một **hàm tử con mở** nếu với mỗi $T$ và mỗi $\xi \in F(T)$ có một tập mở $T_\xi \subseteq T$ với tính chất sau: với mỗi $S$-cấu xạ $g : T' \to T$
$$ g^\ast\xi \in F'(T') \iff g(T') \subseteq T_\xi . $$ {#eq:fop-open-subfunctor}
Các hàm tử con mở $F_i$ *phủ* $F$ nếu với mỗi $T$ và $\xi \in F(T)$, các tập mở ứng với các $F_i$ phủ $T$.
:::

Vậy $T_\xi$ là tập mở lớn nhất mà trên đó $\xi$ nằm trong $F'$, và nó cũng là phép thử cho mọi cấu xạ đến $T$. Với $F = h_X$ và một lược đồ con mở $U \subseteq X$, hàm tử $h_U$ là một hàm tử con mở. Ở đây $\xi$ là một cấu xạ $T \to X$, và $T_\xi = \xi^{-1}(U)$.

::: lemma lem:fop-field-test (Các trường kiểm tra một phủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho các $F_i$ là các hàm tử con mở của $F$. Chúng phủ $F$ khi và chỉ khi $F(K) = \bigcup_i F_i(K)$ với mỗi trường $K$ có một cấu xạ $\operatorname{Spec} K \to S$.
:::

::: proof
Giả sử điều kiện về các trường đúng. Cho $\xi \in F(T)$ và $t \in T$. Kéo lùi của $\xi$ theo $\operatorname{Spec}\kappa(t) \to T$ (@prop:schm-points) nằm trong $F_i(\kappa(t))$ với một $i$ nào đó. Theo @eq:fop-open-subfunctor, điểm $t$ nằm trong tập mở của $F_i$. Ngược lại, nếu các $F_i$ phủ $F$, hãy lấy $T = \operatorname{Spec} K$. Nó có một điểm, nên một trong các tập mở là $T$.
:::

Điều này không mâu thuẫn với @pit:fop-fields. Các $F_i$ là mở, và chỉ khi đó các trường mới quyết định được.

## Định lý

Như trong F6, ta gọi $F$ là [[representable-functor|biểu diễn được]] nếu có một $S$-lược đồ $X$ sao cho nó đẳng cấu với $h_X$. Một cách tương đương, có một phần tử phổ dụng $\xi \in F(X)$: với mỗi $T$ và $\eta \in F(T)$ có đúng một $g : T \to X$ với $g^\ast\xi = \eta$ (@prop:yon-universal). Trong @fig:fop-open-cover bạn thấy chứng minh của định lý tiếp theo.

::: theorem thm:fop-representable (Các hàm tử có một phủ gồm các lược đồ) {lean="none: thư viện này chỉ có kết quả cho các lược đồ trên vành số nguyên, chưa có cho cơ sở tổng quát"}
Cho $F$ là một bó Zariski trên các $S$-lược đồ, và cho $F_i$ ($i \in I$) là các hàm tử con mở phủ $F$. Nếu mỗi $F_i$ được biểu diễn bởi một $S$-lược đồ $X_i$ thì $F$ được biểu diễn bởi một $S$-lược đồ $X$. Các $X_i$ là các lược đồ con mở của $X$ và phủ $X$, còn $X_i \cap X_j$ biểu diễn hàm tử con $F_i \cap F_j$.
:::

::: figure fig:fop-open-cover {fig=g13-fop-open-cover width=0.95}
Hai nửa của chứng minh. Trái: các mảnh $X_i$ được dán dọc theo các tập mở $U_{ij}$ biểu diễn $F_i \cap F_j$. Phải: một phần tử $\eta$ trên $T$ cắt $T$ thành các tập mở $T_i$, và mỗi tập đó có một cấu xạ đến $X_i$.
:::

::: proof
*Dữ liệu dán.* Cho $\xi_i \in F_i(X_i)$ là phổ dụng, và gọi $U_{ij} \subseteq X_i$ là tập mở ứng với $\xi_i$ và hàm tử con mở $F_j$. Các cấu xạ $g : T \to X_i$ tương ứng với các phần tử $g^\ast\xi_i$ của $F_i(T)$. Theo @eq:fop-open-subfunctor, các cấu xạ có $g(T) \subseteq U_{ij}$ tương ứng với $F_i(T) \cap F_j(T)$. Vậy $U_{ij}$ cùng với $\xi_i|_{U_{ij}}$ biểu diễn $F_i \cap F_j$, và $U_{ji}$ cùng với $\xi_j|_{U_{ji}}$ cũng vậy. Nhờ tính duy nhất (@thm:yon-unique) có đúng một đẳng cấu
$$ \varphi_{ij} : U_{ij} \to U_{ji} \quad\text{với}\quad \varphi_{ij}^\ast\xi_j = \xi_i|_{U_{ij}} . $$ {#eq:fop-transition}
Một cấu xạ $g : T \to U_{ij}$ có ảnh nằm trong $U_{il}$ khi và chỉ khi $g^\ast\xi_i = (\varphi_{ij} \circ g)^\ast\xi_j$ nằm trong $F_l(T)$, tức là khi và chỉ khi $\varphi_{ij} \circ g$ có ảnh nằm trong $U_{jl}$. Vậy $\varphi_{ij}$ gửi $U_{ij} \cap U_{il}$ lên $U_{ji} \cap U_{jl}$. Trên tập này, cả $\varphi_{jl} \circ \varphi_{ij}$ và $\varphi_{il}$ đều kéo lùi $\xi_l$ thành $\xi_i$, và một cấu xạ đến $X_l$ được xác định bởi điều này. Vậy chúng bằng nhau. Ngoài ra $\varphi_{ii}$ là cấu xạ đồng nhất của $U_{ii} = X_i$. Theo @thm:schm-glue, các $X_i$ dán lại thành một lược đồ $X$, với $X_i \cap X_j = U_{ij}$ trong $X$, và các cấu xạ $X_i \to S$ cũng dán được với nhau.

*Từ phần tử đến cấu xạ.* Cho $\eta \in F(T)$, và gọi $T_i \subseteq T$ là tập mở ứng với $\eta$ và $F_i$. Các $T_i$ phủ $T$. Có đúng một $g_i : T_i \to X_i$ với $g_i^\ast\xi_i = \eta|_{T_i}$. Trên $T_i \cap T_j$, cấu xạ $g_i$ có ảnh nằm trong $U_{ij}$, và cả $\varphi_{ij} \circ g_i$ và $g_j$ đều kéo lùi $\xi_j$ thành $\eta$. Vậy chúng bằng nhau, và $g_i$ và $g_j$ trùng nhau khi xem như các cấu xạ đến $X$. Chúng dán lại thành một cấu xạ $\Psi(\eta) : T \to X$. Với $T' \to T$, nghịch ảnh của các $T_i$ là các tập mở của kéo lùi của $\eta$, nên $\Psi$ là tự nhiên theo $T$.

*Nghịch ảnh của $X_i$.* Cho $g = \Psi(\eta)$ và $t \in T$ với $g(t) \in X_i$, và cho $t \in T_j$. Khi đó $g_j(t) \in U_{ji}$, nên kéo lùi của $\xi_j$ lên $\operatorname{Spec}\kappa(t)$ nằm trong $F_i$. Nó cũng là kéo lùi của $\eta$. Vậy $t \in T_i$, và $g^{-1}(X_i) = T_i$.

*Phép biến đổi $\Psi$ là song ánh.* Cho $g : T \to X$ là một cấu xạ bất kỳ, đặt $T_i = g^{-1}(X_i)$, và gọi $g_i : T_i \to X_i$ là thu hẹp. Ta khẳng định rằng
$$ \Psi(\eta) = g \iff \eta|_{T_i} = g_i^\ast\xi_i \ \text{ với mọi } i . $$ {#eq:fop-glue-element}
Nếu $\Psi(\eta) = g$ thì các tập mở của $\eta$ là các $T_i$ theo bước vừa rồi, và vế phải là định nghĩa của $\Psi(\eta)$. Nếu vế phải đúng thì $\eta|_{T_i} \in F_i(T_i)$. Vậy $T_i$ nằm trong tập mở của $\eta$ và $F_i$, và ở đó $\Psi(\eta)$ là cấu xạ đến $X_i$ kéo lùi $\xi_i$ thành $\eta$. Đó là $g_i$.

Các phần tử $g_i^\ast\xi_i$ trùng nhau trên các phần giao. Ở đó $g_j = \varphi_{ij} \circ g_i$, nên $g_j^\ast\xi_j = g_i^\ast\varphi_{ij}^\ast\xi_j = g_i^\ast\xi_i$ theo @eq:fop-transition. Vì $F$ là một bó Zariski, có đúng một $\eta$ như trong @eq:fop-glue-element. Vậy $\Psi : F \to h_X$ là một đẳng cấu.
:::

Tính chất bó chỉ xuất hiện trong những dòng cuối. Không có nó, ta vẫn được một lược đồ $X$ và một ánh xạ $\Psi$. Với hàm tử $P$ của @ex:fop-not-sheaf, các điều kiện “$a$ khả nghịch” và “$b$ khả nghịch” cho hai hàm tử con mở phủ $P$. Mỗi hàm tử con được biểu diễn bởi $\mathbb{A}^1$, với tọa độ $b/a$ hoặc $a/b$. Lược đồ thu được khi dán là $\mathbb{P}^1$, nhưng $\Psi : P(\operatorname{Spec} B) \to \mathbb{P}^1(B)$ không phải là toàn ánh.

::: corollary cor:fop-local-base (Biểu diễn được trên các mảnh của đáy) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F$ là một bó Zariski trên các $S$-lược đồ và $S = \bigcup_i S_i$ là một phủ mở. Nếu thu hẹp của $F$ lên các $S_i$-lược đồ là biểu diễn được với mỗi $i$ thì $F$ là biểu diễn được.
:::

::: proof
Đặt $F_i(T) = F(T)$ nếu $T \to S$ có ảnh nằm trong $S_i$, và $F_i(T) = \varnothing$ trong trường hợp còn lại. Với $\xi \in F(T)$, tập mở của $F_i$ là nghịch ảnh của $S_i$ trong $T$. Vậy các $F_i$ là các hàm tử con mở phủ $F$. Một $S_i$-lược đồ biểu diễn thu hẹp của $F$ cũng biểu diễn $F_i$ khi xem như một $S$-lược đồ. Bây giờ dùng @thm:fop-representable.
:::

::: check chk:fop-zariski
1. Gọi $F(T)$ là tập các ánh xạ hằng từ không gian $T$ đến $\{ 0, 1 \}$. Phủ nào cho thấy $F$ không phải là một bó Zariski?
2. Cho $F = \mathbb{A}^1$ và gọi $F'(T)$ là tập các phần tử khả nghịch trong $\Gamma(T, \mathcal{O}_T)$. Tập $T_\xi$ là gì với $\xi \in \Gamma(T, \mathcal{O}_T)$?
3. Cho $F'' \subseteq \mathbb{A}^1$ là hàm tử con với $F''(T) = \{ 0 \}$. Chứng tỏ rằng $F'(K) \cup F''(K) = F(K)$ với mỗi trường $K$. Vì sao $F'$ và $F''$ không phủ $F$?
:::
