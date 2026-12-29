---
title: "Kiểu co rút được"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/03-eqvt-contractible.md
source_hash: "132f6a57"
translator: agent
reviewed_by: ""
---

Một không gian co rút được là một không gian có thể co lại thành một điểm, chẳng hạn chữ Y. F7 đã đưa ra định nghĩa cho các kiểu (@def:idty-contractible). Một kiểu $A$ là co rút được khi ta cho một phần tử của
$$\mathrm{isContr}(A) := \sum_{c : A} \prod_{x : A} (c = x).$$
Phần tử $c$ là *tâm*, và họ $K : \prod_{x : A} (c = x)$ là *phép co rút*. Mục này đưa ra những kiểu co rút được đầu tiên và ba cách tạo ra những kiểu mới.

## Những ví dụ đầu tiên

Kiểu $\mathbf{1}$ là co rút được. Tâm là $\star$. Phép co rút phải là một phần tử của $\prod_{x : \mathbf{1}} (\star = x)$, và hàm khử của $\mathbf{1}$ cho phần tử đó với động cơ $x \mapsto (\star = x)$ và trường hợp $\mathrm{refl}_\star$, như trong @exr:mltt-unit-eliminator.

Kiểu $\mathbf{0}$ không co rút được, vì một tâm sẽ là một phần tử của $\mathbf{0}$. Kiểu $\mathbf{2}$ cũng không co rút được. Cho $(c, K)$ là một tâm và một phép co rút. Khi đó $K(0_{\mathbf{2}})^{-1} \bullet K(1_{\mathbf{2}})$ là một đường $0_{\mathbf{2}} = 1_{\mathbf{2}}$, và @prop:mltt-true-false biến nó thành một phần tử của $\mathbf{0}$. Vậy ta có một ánh xạ $\mathrm{isContr}(\mathbf{2}) \to \mathbf{0}$.

Cũng bước này dùng được trong mỗi kiểu co rút được. Với $x, y : A$, đường $K(x)^{-1} \bullet K(y)$ đi từ $x$ tới $y$. Vậy một kiểu co rút được là một mệnh đề theo nghĩa của @def:idty-contractible: giữa hai phần tử bất kỳ của nó có một đường.

Đến lượt mình, các đường của một kiểu co rút được cũng tạo thành những kiểu co rút được. Cho $(c, K)$ là một tâm và một phép co rút của $A$, và cho $x, y : A$. Đường $K(x)^{-1} \bullet K(y)$ là một tâm của $x = y$. Để có phép co rút, ta cần $K(x)^{-1} \bullet K(y) = p$ với mỗi $p : x = y$. Nhờ quy nạp đường có gốc theo $p$, ta lấy $y \equiv x$ và $p \equiv \mathrm{refl}_x$, và luật nghịch đảo $K(x)^{-1} \bullet K(x) = \mathrm{refl}$ của @def:pths-concatenation cho điều cần chứng minh. Chẳng hạn, kiểu $\star = \star$ trong $\mathbf{1}$ là co rút được.

## Đường có một đầu mút tự do

Cố định $a : A$. Một đường từ $a$ tới $a$ không nhất thiết là $\mathrm{refl}_a$, và các Chương 6 và 8 dựng một kiểu có một vòng khác $\mathrm{refl}$. Nhưng nếu điểm cuối của đường được tự do di chuyển, thì mỗi đường đều có thể kéo lùi về $\mathrm{refl}_a$, như @fig:eqvt-singleton cho thấy. Kiểu của các đường có một đầu mút tự do là **kiểu một điểm có gốc** $a$,
$$\mathrm{singl}(a) := \sum_{x : A} (a = x).$$
Các phần tử của nó là các cặp $(x, p)$ gồm một điểm cuối $x$ và một đường $p : a = x$.

::: figure fig:eqvt-singleton {fig=f11-eqvt-singleton width=0.7}
Các đường từ một điểm cố định $a$ tới các điểm cuối tự do $x_1$, $x_2$ và $x_3$, và một vòng $\ell$ tại $a$. Các mũi tên cho thấy mỗi điểm cuối lùi về $a$ dọc theo chính đường của nó. Cuối cùng, mỗi cặp $(x_i, p_i)$ trở thành $(a, \mathrm{refl}_a)$, và cặp $(a, \ell)$, với điểm cuối đi một lượt quanh vòng, cũng vậy.
:::

::: proposition prop:eqvt-singleton (Kiểu một điểm có gốc là co rút được) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $a : A$. Khi đó $\mathrm{singl}(a)$ là co rút được, với tâm $(a, \mathrm{refl}_a)$ và một phép co rút $K$ sao cho $K((a, \mathrm{refl}_a)) \equiv \mathrm{refl}$.
:::

::: proof
Ta cần $K : \prod_{w : \mathrm{singl}(a)} ((a, \mathrm{refl}_a) = w)$. Theo quy tắc khử của các kiểu Σ, chỉ cần cho $K((x, p))$ với $x : A$ và $p : a = x$. Ta dùng quy nạp đường có gốc (@thm:mltt-based-induction) với động cơ $C(x, p) := ((a, \mathrm{refl}_a) = (x, p))$ và trường hợp $\mathrm{refl}_{(a, \mathrm{refl}_a)} : C(a, \mathrm{refl}_a)$. Quy tắc tính của quy nạp đường có gốc cho $K((a, \mathrm{refl}_a)) \equiv \mathrm{refl}$. Đây là đường $h(a, x, p)$ của @eq:mltt-h, với quy nạp có gốc thay cho J.
:::

Chứng minh không nói rằng $p = \mathrm{refl}_a$. Nó di chuyển cả cặp $(x, p)$, cùng với điểm cuối của cặp đó. Một vòng $\ell : a = a$ cho phần tử $(a, \ell)$, và đường $\mathrm{ap}_{\mathrm{pr}_1}(K((a, \ell)))$ bằng $\ell$, nhờ quy nạp đường có gốc theo đường nằm trong cặp. Nói chung nó không phải là $\mathrm{refl}_a$.

## Cái co rút

Các đường kết thúc tại $a$ tạo thành kiểu $\sum_{x : A} (x = a)$. Ánh xạ $p \mapsto p^{-1}$ đưa chúng tới các đường xuất phát từ $a$, và cũng ánh xạ ấy đưa chúng trở lại. Đi rồi về cho $(p^{-1})^{-1}$, và đó là $p$, sai khác một đường. Ta muốn chuyển tính co rút được dọc theo một cặp ánh xạ như thế.

Một kiểu $A$ là một *cái co rút* của một kiểu $B$ khi ta cho các ánh xạ $s : A \to B$, $r : B \to A$ và một đồng luân $H : r \circ s \sim \mathrm{id}_A$.

::: proposition prop:eqvt-retract-contractible (Cái co rút của kiểu co rút được) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $A$ là một cái co rút của $B$ qua $(s, r, H)$, và cho $(c, K)$ là một tâm và một phép co rút của $B$. Khi đó $A$ là co rút được, với tâm $r(c)$ và phép co rút
$$x \mapsto \mathrm{ap}_r(K(s(x))) \bullet H(x).$$
:::

::: proof
Với $x : A$, ta có $K(s(x)) : c = s(x)$ trong $B$, nên $\mathrm{ap}_r(K(s(x))) : r(c) = r(s(x))$. Tiếp theo, $H(x) : r(s(x)) = x$. Hợp thành của chúng là một đường $r(c) = x$, đúng như phép co rút đòi hỏi.
:::

Với các đường kết thúc tại $a$, đặt $s((x, p)) := (x, p^{-1})$ và $r((x, q)) := (x, q^{-1})$. Luật $(p^{-1})^{-1} = p$ của @def:pths-concatenation cho một đường $e_p$, và $\mathrm{ap}$ của $t \mapsto (x, t)$ trên $e_p$ là một đường $(x, (p^{-1})^{-1}) = (x, p)$. Đây là đồng luân $H$. Vậy $\sum_{x : A} (x = a)$ là co rút được, với tâm $(a, \mathrm{refl}_a^{-1}) \equiv (a, \mathrm{refl}_a)$.

Mệnh đề này cũng chuyển tính co rút được dọc theo một tương đương. Cho $f : A \to B$ là khả nghịch hai phía với một nghịch đảo trái $(g, \eta)$, và cho $B$ là co rút được. Khi đó $A$ là một cái co rút của $B$ qua $(f, g, \eta)$, nên $A$ là co rút được. Ta chỉ dùng nghịch đảo trái.

## Tổng trên một kiểu co rút được

Tích của hai kiểu co rút được là co rút được: cặp gồm hai tâm là một tâm, và một đường trong một tích là một cặp đường. Điều này cũng đúng cho một họ trên một kiểu co rút được, với phép vận chuyển ở thành phần thứ hai.

::: proposition prop:eqvt-sigma-contractible (Tổng của các kiểu co rút được) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $A$ là co rút được với tâm $a_0$ và phép co rút $K$. Cho $B : A \to \mathcal{U}$, và với mỗi $x : A$ cho $(c_x, k_x)$ là một tâm và một phép co rút của $B(x)$. Khi đó $\sum_{x : A} B(x)$ là co rút được, với tâm $(a_0, c_{a_0})$.
:::

::: proof
Viết $b_0 := c_{a_0}$. Cho $(x, u) : \sum_{x : A} B(x)$. Ta cần một đường $(a_0, b_0) = (x, u)$, và theo @thm:pths-sigma-paths chỉ cần cho một cặp gồm một đường $p : a_0 = x$ và một đường $\mathrm{transport}^B(p, b_0) = u$ trong $B(x)$. Lấy $p := K(x)$. Hai phần tử $\mathrm{transport}^B(p, b_0)$ và $u$ nằm trong kiểu co rút được $B(x)$, nên đường
$$k_x(\mathrm{transport}^B(p, b_0))^{-1} \bullet k_x(u)$$
nối chúng, như trong những ví dụ đầu tiên. Ánh xạ $\mathrm{pair}^=$ của @thm:pths-sigma-paths biến cặp này thành đường ta cần.
:::

::: check chk:eqvt-contractible

1. Hãy cho một tâm và một phép co rút của $\mathbf{1} \times \mathbf{1}$.
2. Trong chứng minh của @prop:eqvt-singleton, vì sao ta không thể dùng quy nạp đường có gốc cho một vòng $p : a = a$ có điểm cuối cố định?
3. Cho $f : A \to B$ có một nghịch đảo phải $(h, \varepsilon)$, và cho $A$ là co rút được. Hãy dùng @prop:eqvt-retract-contractible để chỉ ra rằng $B$ là co rút được.
:::
