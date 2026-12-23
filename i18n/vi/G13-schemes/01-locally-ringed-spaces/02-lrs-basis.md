---
title: "Bó trên một cơ sở"
source: content/G13-schemes/01-locally-ringed-spaces/02-lrs-basis.md
source_hash: "bc06a3cd"
translator: agent
reviewed_by: ""
---

## Bó với giá trị là các vành

Một tiền bó $\mathcal{F}$ trên một không gian tôpô $X$ có một tập $\mathcal{F}(U)$ gồm các *lát cắt* với mỗi tập mở $U$, và các ánh xạ thu hẹp $s \mapsto s|_V$ với $V \subseteq U$. Nó là một bó nếu mọi họ lát cắt trên các tập của một phủ mở, trùng nhau trên các phần giao, đều đến từ đúng một lát cắt trên hợp (@def:shv-sheaf). Ta cũng viết $\Gamma(U, \mathcal{F})$ cho $\mathcal{F}(U)$.

Trong một *bó nhóm abel*, mỗi $\mathcal{F}(U)$ là một nhóm abel. Trong một *bó vành*, nó là một vành giao hoán có $1$. Khi đó các ánh xạ thu hẹp là các đồng cấu, và các cấu xạ gồm các đồng cấu. Một phát biểu không nói rõ các giá trị thuộc loại nào thì đúng cho cả ba loại.

Tập rỗng có phủ không gồm tập nào cả. Vậy điều kiện bó nói rằng $\mathcal{F}(\varnothing)$ có đúng một phần tử. Với một bó vành, đó là vành không, trong đó $0 = 1$.

Thớ $\mathcal{F}_x$ gồm các mầm tại $x$ (@def:shv-stalk), và ta viết $s_x$ cho mầm của một lát cắt $s$. Trong tiếng Anh, thớ này của một bó là *stalk*, còn thớ của một cấu xạ, sẽ gặp ở các chương sau, là *fibre*. Các thớ của một bó vành là các vành. Một lát cắt bằng $0$ khi mọi mầm của nó bằng $0$ (@prop:shv-germs-equal), và một cấu xạ các bó là một đẳng cấu khi và chỉ khi nó là song ánh trên mỗi thớ (@thm:shv-stalks-iso).

## Định nghĩa trên một cơ sở

Trong Chương 2 ta sẽ biết các hàm trên một số tập mở của phổ của một vành $A$: trên $D(f)$ chúng là các phân thức $a/f^n$. Với các tập mở khác thì không có công thức như vậy. Các tập $D(f)$ tạo thành một cơ sở, và $D(f) \cap D(g) = D(fg)$.

::: definition def:lrs-basis-sheaf (Bó trên một cơ sở) {lean="none: định nghĩa dùng các bó trên một cơ sở cùng với sự mở rộng của chúng lên mọi tập mở, mà thư viện này chưa phát biểu"}
Cho $\mathcal{B}$ là một [[topological-space|cơ sở]] của tôpô của $X$, đóng đối với các giao hữu hạn: nếu $U, V \in \mathcal{B}$ thì $U \cap V \in \mathcal{B}$. Một **bó trên một cơ sở** $\mathcal{B}$ gồm một tập $\mathcal{F}(U)$ với mỗi $U \in \mathcal{B}$, cùng với một ánh xạ thu hẹp $\mathcal{F}(U) \to \mathcal{F}(V)$ với mỗi bao hàm $V \subseteq U$ giữa các phần tử của $\mathcal{B}$. Phép thu hẹp lên chính $U$ là ánh xạ đồng nhất, hợp thành của các phép thu hẹp là phép thu hẹp, và điều kiện sau được thỏa mãn.

Cho một phủ bất kỳ $U = \bigcup_i U_i$ trong đó $U, U_i \in \mathcal{B}$, và một họ bất kỳ $s_i \in \mathcal{F}(U_i)$ với $s_i|_{U_i \cap U_j} = s_j|_{U_i \cap U_j}$ với mọi $i, j$. Khi đó có đúng một $s \in \mathcal{F}(U)$ sao cho $s|_{U_i} = s_i$ với mọi $i$.

Các tập $\mathcal{F}(U)$ có thể là các nhóm abel hay các vành. Nếu các ánh xạ thu hẹp khi đó là các đồng cấu thì ta nói đến một bó nhóm abel hay một bó vành trên cơ sở đó.
:::

Bản thân không gian $X$ không nhất thiết thuộc $\mathcal{B}$. Tập rỗng thuộc $\mathcal{B}$ ngay khi cơ sở có hai phần tử rời nhau, và khi đó $\mathcal{F}(\varnothing)$ có một phần tử.

::: example ex:lrs-interval-basis (Các hằng trên các khoảng)
Cho $\mathcal{B}$ gồm tập rỗng và các khoảng mở bị chặn của $X = \mathbb{R}$, và cho $A$ là một tập. Đặt $\mathcal{F}(I) = A$ với mỗi khoảng $I \ne \varnothing$, lấy ánh xạ đồng nhất làm ánh xạ thu hẹp, và cho $\mathcal{F}(\varnothing)$ là một điểm. Đây là một bó trên $\mathcal{B}$. Thật vậy, cho các khoảng khác rỗng $I_i$ phủ $I$, với các phần tử $a_i \in A$ sao cho $a_i = a_j$ nếu $I_i$ và $I_j$ giao nhau. Với một chỉ số cố định $l$, hợp của các $I_i$ có $a_i = a_l$ và hợp của các khoảng còn lại là hai tập mở rời nhau. Vì $I$ liên thông nên hợp thứ hai là rỗng.

Một lát cắt trên $W = (0, 1) \cup (2, 3)$ phải gồm một phần tử cho mỗi khoảng, nên ở đó ta muốn có giá trị $A \times A$. Bó trên $X$ có các giá trị này là bó hằng $\underline{A}$ (@def:shv-constant).
:::

## Mở rộng lên mọi tập mở

Một lát cắt trên $W$ sẽ là một họ lát cắt trên các tập cơ sở nằm trong $W$ và khớp với nhau, như trong @fig:lrs-basis.

::: figure fig:lrs-basis {fig=g13-lrs-basis width=0.9}
Một tập mở $W$ là hợp của ba tập cơ sở. Một lát cắt trên $W$ là một họ lát cắt $s_i$ trên các tập cơ sở. Trên mỗi phần giao, vốn cũng là một tập cơ sở, các thu hẹp bằng nhau.
:::

::: theorem thm:lrs-basis (Một bó trên một cơ sở mở rộng thành đúng một bó) {lean="none: phát biểu dùng các bó trên một cơ sở, mà thư viện này chưa phát biểu"}
Cho $\mathcal{F}$ là một bó tập hợp, bó nhóm abel hay bó vành trên một cơ sở $\mathcal{B}$ của $X$ đóng đối với các giao hữu hạn.

1. Có một bó $\mathcal{F}'$ trên $X$ và các đẳng cấu $\iota_U : \mathcal{F}(U) \to \mathcal{F}'(U)$ với $U \in \mathcal{B}$, giao hoán với các ánh xạ thu hẹp.
2. Thớ $\mathcal{F}'_x$ là đối giới hạn của các $\mathcal{F}(U)$ trên các $U \in \mathcal{B}$ với $x \in U$.
3. Cho $\mathcal{G}$ là một bó trên $X$, và cho $\alpha_U : \mathcal{F}(U) \to \mathcal{G}(U)$ với $U \in \mathcal{B}$ là các ánh xạ (là các đồng cấu, đối với nhóm hay vành) giao hoán với các ánh xạ thu hẹp. Khi đó có đúng một cấu xạ $\varphi : \mathcal{F}' \to \mathcal{G}$ sao cho $\varphi_U \circ \iota_U = \alpha_U$ với mỗi $U \in \mathcal{B}$.
4. Cặp $(\mathcal{F}', \iota)$ là duy nhất, sai khác một đẳng cấu duy nhất.
:::

::: proof
*Cách dựng.* Với một tập mở $W$, gọi $\mathcal{F}'(W)$ là tập mọi họ $(s_U)$, với một $s_U \in \mathcal{F}(U)$ cho mỗi $U \in \mathcal{B}$ có $U \subseteq W$, sao cho $s_U|_V = s_V$ mỗi khi $V \subseteq U$. Với $W' \subseteq W$, ánh xạ thu hẹp giữ lại các thành phần có $U \subseteq W'$. Đối với nhóm abel hay vành, $\mathcal{F}'(W)$ là một nhóm con hay một vành con của một tích.

*Các giá trị trên cơ sở.* Cho $W \in \mathcal{B}$ và $\iota_W(s) = (s|_U)_{U \subseteq W}$. Một họ tương thích được xác định bởi thành phần của nó tại $U = W$, và thành phần này có thể là một phần tử bất kỳ của $\mathcal{F}(W)$. Vậy $\iota_W$ là song ánh, và nó giao hoán với các phép thu hẹp.

*Điều kiện bó.* Cho $W = \bigcup_i W_i$ là một phủ mở, và cho $\sigma_i \in \mathcal{F}'(W_i)$ là các họ trùng nhau trên mọi $W_i \cap W_j$. Ta gọi $V \in \mathcal{B}$ là *nhỏ* nếu $V \subseteq W_i$ với một $i$ nào đó. Với một tập nhỏ $V$, gọi $t_V$ là thành phần của $\sigma_i$ tại $V$. Nếu ta cũng có $V \subseteq W_j$ thì $\sigma_j$ có cùng thành phần tại $V$, vì $V \subseteq W_i \cap W_j$. Vậy $t_V$ không phụ thuộc vào $i$, và $t_V|_{V'} = t_{V'}$ với $V' \subseteq V$.

Cho $U \in \mathcal{B}$ với $U \subseteq W$. Mỗi $x \in U$ thuộc một phần tử của $\mathcal{B}$ nằm trong một tập mở $U \cap W_i$ nào đó. Do đó các tập nhỏ $V \subseteq U$ phủ $U$. Với hai tập nhỏ như vậy, $V \cap V'$ là một tập nhỏ trong $\mathcal{B}$, và cả $t_V$ lẫn $t_{V'}$ đều thu hẹp thành $t_{V \cap V'}$. Vì $\mathcal{F}$ là một bó trên $\mathcal{B}$ nên có đúng một $s_U \in \mathcal{F}(U)$ sao cho $s_U|_V = t_V$ với mọi tập nhỏ $V \subseteq U$.

Với $U' \subseteq U$ trong $\mathcal{B}$, lát cắt $s_U|_{U'}$ thu hẹp thành $t_V$ với mỗi tập nhỏ $V \subseteq U'$, nên nó là $s_{U'}$. Do đó $s = (s_U)$ thuộc $\mathcal{F}'(W)$. Nếu $U \subseteq W_i$ thì $U$ là tập nhỏ và $s_U = t_U$, nên $s|_{W_i} = \sigma_i$. Một lát cắt bất kỳ có các thu hẹp này cũng có các thành phần thu hẹp thành các $t_V$, nên nó bằng $s$. Lập luận này bao gồm cả trường hợp $W = \varnothing$ với phủ rỗng, vì $\mathcal{F}(\varnothing)$ có một phần tử nếu $\varnothing \in \mathcal{B}$.

*Các thớ.* Mỗi tập mở quanh $x$ chứa một $U \in \mathcal{B}$ quanh $x$. Vậy mỗi mầm tại $x$ đến từ một lát cắt trên một $U$ như vậy. Nếu hai lát cắt trên $U$ và $V$ trong $\mathcal{B}$ có cùng mầm thì chúng trùng nhau trên một phần tử của $\mathcal{B}$ quanh $x$ nằm trong $U \cap V$. Đây chính là cách mô tả đối giới hạn trong @prop:lim-filtered-set.

*Các cấu xạ.* Cho $s \in \mathcal{F}'(W)$ với các thành phần $s_U$. Các lát cắt $\alpha_U(s_U) \in \mathcal{G}(U)$ với $U \in \mathcal{B}$, $U \subseteq W$, trùng nhau trên các phần giao, vì các phần giao này thuộc $\mathcal{B}$. Các tập $U$ phủ $W$. Vậy có đúng một $\varphi_W(s) \in \mathcal{G}(W)$ thu hẹp thành chúng, và mọi cấu xạ có tính chất cần tìm đều phải có giá trị này. Với $W \in \mathcal{B}$, lát cắt $\alpha_W(s_W)$ có các thu hẹp này, nên $\varphi_W \circ \iota_W = \alpha_W$. Các lát cắt của $\mathcal{G}$ có cùng các thu hẹp lên các tập cơ sở thì bằng nhau. Vậy các ánh xạ $\varphi_W$ giao hoán với các phép thu hẹp, và chúng là các đồng cấu khi các $\alpha_U$ là các đồng cấu.

*Tính duy nhất.* Cho $(\mathcal{F}'', \iota'')$ là một cặp khác như trong phần 1. Đoạn vừa rồi chỉ dùng việc $\mathcal{F}'$ là một bó với các giá trị $\mathcal{F}(U)$ trên cơ sở. Vậy phần 3 cho các cấu xạ $\mathcal{F}' \to \mathcal{F}''$ và $\mathcal{F}'' \to \mathcal{F}'$ tôn trọng các đẳng cấu $\iota$. Hai cấu xạ hợp thành cũng tôn trọng chúng, nên theo tính duy nhất trong phần 3, đó là các cấu xạ đồng nhất.
:::

Từ đây trở đi ta cũng viết $\mathcal{F}$ cho bó đã mở rộng. Trong @exr:lrs-basis-morphisms ta xét một cơ sở không nhất thiết đóng đối với các phép giao, và @exr:lrs-basis-stalks so sánh phép mở rộng này với phép bó hóa.

::: example ex:lrs-two-point (Không gian hai điểm với một điểm mở)
Cho $X = \{s, \eta\}$ với các tập mở $\varnothing$, $\{\eta\}$ và $X$. Điểm $\eta$ là mở. Điểm $s$ là đóng, và lân cận mở duy nhất của nó là $X$. Các tập $X$ và $\{\eta\}$ tạo thành một cơ sở đóng đối với các phép giao. Mỗi phủ của một trong hai tập này bởi các phần tử của cơ sở chứa chính tập đó, nên điều kiện của @def:lrs-basis-sheaf luôn đúng. Do đó một bó vành trên $X$ cũng chính là một đồng cấu vành
$$ \mathcal{F}(X) = R \longrightarrow K = \mathcal{F}(\{\eta\}) . $$
Các thớ là $\mathcal{F}_s = R$ và $\mathcal{F}_\eta = K$. (F6 làm điều này cho các tập hợp trong @prop:shv-sierpinski.)

Lấy một [[discrete-valuation-ring|vành định giá rời rạc]] $R$ với trường các thương $K$. Ví dụ, lấy $\mathbb{Z}_{(p)}$ trong $\mathbb{Q}$, hoặc vành mọi phân thức $g/h$ trong $K = k(t)$ với $h(0) \ne 0$. Trong trường hợp thứ hai, hãy nghĩ đến $s$ như điểm $0$, và đến $\eta$ như một lân cận rất nhỏ của $0$ đã bỏ đi $0$. Một hàm hữu tỉ là một lát cắt trên $\{\eta\}$, và nó mở rộng được qua $s$ khi nó không có cực điểm tại $0$.
:::

## Phủ gồm hữu hạn tập

Trong Chương 2, mỗi phủ của một tập mở cơ bản $D(f)$ có một phủ con hữu hạn (@exr:prsp-basic-open).

::: proposition prop:lrs-finite-covers (Các phủ hữu hạn là đủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathcal{B}$ là một cơ sở đóng đối với các giao hữu hạn. Giả sử mỗi phủ của một phần tử của $\mathcal{B}$ bởi các phần tử của $\mathcal{B}$ có một phủ con hữu hạn. Nếu một quy tắc $\mathcal{F}$ với các ánh xạ thu hẹp thỏa mãn điều kiện của @def:lrs-basis-sheaf với mọi phủ hữu hạn thì nó là một bó trên $\mathcal{B}$.
:::

::: proof
Cho $U = \bigcup_{i \in I} U_i$ là một phủ trong $\mathcal{B}$, với các lát cắt $s_i$ trùng nhau trên các phần giao. Chọn một tập hữu hạn $J \subseteq I$ sao cho các $U_j$ với $j \in J$ phủ $U$. Có đúng một $s \in \mathcal{F}(U)$ sao cho $s|_{U_j} = s_j$ với mọi $j \in J$. Ta phải chứng tỏ rằng $s|_{U_i} = s_i$ với mỗi $i \in I$. Các tập $U_i \cap U_j$ với $j \in J$ là một phủ hữu hạn của $U_i$ trong $\mathcal{B}$, và trên chúng $s$ thu hẹp thành $s_j|_{U_i \cap U_j} = s_i|_{U_i \cap U_j}$. Vậy $s|_{U_i}$ và $s_i$ có cùng các thu hẹp lên các tập của một phủ hữu hạn, nên chúng bằng nhau.
:::

::: check chk:lrs-basis
1. Trong chứng minh của @thm:lrs-basis, hãy tìm hai chỗ dùng việc $\mathcal{B}$ đóng đối với các phép giao.
2. Cho $\mathcal{F}$ là bó của @ex:lrs-interval-basis với $A = \mathbb{Z}$, và cho $W$ là tập các số thực không phải là số nguyên. Khi đó $\mathcal{F}(W)$ là gì?
3. Trên không gian của @ex:lrs-two-point, với những đồng cấu vành $R \to K$ nào thì bó là một bó hằng $\underline{A}$?
4. Vành $\mathcal{F}(X)$ của một bó vành có thể là vành không khi $X \ne \varnothing$ hay không? Khi đó các thớ là gì?
:::
