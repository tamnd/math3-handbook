---
title: "Một kiểu được biết qua các ánh xạ đi ra từ nó"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/06-hits-yoneda.md
source_hash: "15fbdff6"
translator: agent
reviewed_by: ""
---

Một kiểu quy nạp bậc cao được mô tả bằng các ánh xạ đi ra từ nó. Vì thế, để so sánh hai kiểu như thế, cách tự nhiên là so sánh các ánh xạ đi ra từ chúng. Mục này chứng minh rằng hai kiểu có các ánh xạ đi ra như nhau, theo một cách tôn trọng phép hợp thành, thì tương đương. Đó là một dạng của bổ đề Yoneda trong lý thuyết phạm trù, ở đây cho các hàm giữa các kiểu của một vũ trụ.

::: lemma lem:hits-yoneda (Một kiểu được biết qua các ánh xạ đi ra từ nó) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $X, X' : \mathcal{U}_i$. Với mỗi $Y : \mathcal{U}_i$, cho $e_Y : (X \to Y) \simeq (X' \to Y)$ là một tương đương. Với mọi $Y, Z : \mathcal{U}_i$, $f : X \to Y$ và $h : Y \to Z$, giả sử có một đường
$$ \nu(h, f) : h \circ e_Y(f) = e_Z(h \circ f). $$
Khi đó $X \simeq X'$. Chứng minh không dùng tiên đề nào.
:::

Các đường $\nu(h, f)$ là điều kiện về tính tự nhiên. Đó là một đường cho mỗi $f$ và mỗi $h$, và không cần điều kiện nào trên các đường này. Vũ trụ $\mathcal{U}_i$ mà $Y$ chạy trên đó phải chứa $X$ và $X'$, vì chứng minh lấy $Y := X$ và $Y := X'$.

::: proof
Đặt $r := e_X(\mathrm{id}_X) : X' \to X$. Gọi $e'$ là một nghịch đảo của $e_{X'}$, với $\varepsilon(u) : e_{X'}(e'(u)) = u$, và đặt $s := e'(\mathrm{id}_{X'}) : X \to X'$. Khi đó $\varepsilon(\mathrm{id}_{X'}) : e_{X'}(s) = \mathrm{id}_{X'}$. Ta chỉ ra rằng cả hai hợp thành của $r$ và $s$ đều bằng ánh xạ đồng nhất.

Hợp thành $s \circ r$. Lấy $f := \mathrm{id}_X$ và $h := s$, với $Y := X$ và $Z := X'$. Vì $s \circ \mathrm{id}_X \equiv s$ theo quy tắc η, tính tự nhiên cho
$$ s \circ r \equiv s \circ e_X(\mathrm{id}_X) = e_{X'}(s \circ \mathrm{id}_X) \equiv e_{X'}(s) = \mathrm{id}_{X'}, $$
với các đường $\nu(s, \mathrm{id}_X)$ và $\varepsilon(\mathrm{id}_{X'})$.

Hợp thành $r \circ s$. Lấy $f := s$ và $h := r$, với $Y := X'$ và $Z := X$. Tính tự nhiên cho $\nu(r, s) : r \circ e_{X'}(s) = e_X(r \circ s)$. Vế trái bằng $r \circ \mathrm{id}_{X'} \equiv r \equiv e_X(\mathrm{id}_X)$, nhờ $\mathrm{ap}$ của $u \mapsto r \circ u$ trên $\varepsilon(\mathrm{id}_{X'})$. Vậy ta có một đường $e_X(\mathrm{id}_X) = e_X(r \circ s)$. Vì $e_X$ là một tương đương, $\mathrm{ap}_{e_X}$ là một tương đương theo @thm:eqvt-ap-equivalence, và nghịch đảo của nó cho một đường $\mathrm{id}_X = r \circ s$.

Mỗi đường $q$ giữa các hàm cho đồng luân $\mathrm{happly}(q)$. Vậy $r$ là một nghịch đảo của $s$ kèm hai đồng luân, và $s$ là một tương đương theo phần 2 của @lem:eqvt-biinv-inverse.
:::

Trong các lần dùng dưới đây, $e_Y$ là một hợp thành đi qua một kiểu dữ liệu $D(Y)$, chẳng hạn kiểu các đối nón. Hệ quả tiếp theo kiểm tra tính tự nhiên một lần cho mọi hợp thành như thế.

::: corollary cor:hits-yoneda-data (So sánh qua dữ liệu) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $X, X' : \mathcal{U}_i$. Với mỗi $Y : \mathcal{U}_i$, cho $D(Y)$ là một kiểu, và với mỗi $h : Y \to Z$, cho $D(h) : D(Y) \to D(Z)$ là một hàm. Cho $\alpha_Y : (X \to Y) \simeq D(Y)$ và $\alpha'_Y : (X' \to Y) \simeq D(Y)$ là các tương đương, cùng với các đường
$$ \alpha_Z(h \circ f) = D(h)(\alpha_Y(f)), \qquad \alpha'_Z(h \circ f') = D(h)(\alpha'_Y(f')) $$
với mọi $h : Y \to Z$, $f : X \to Y$ và $f' : X' \to Y$. Khi đó $X \simeq X'$.
:::

::: proof
Gọi $\gamma_Y$ là một nghịch đảo của $\alpha'_Y$, với $\varepsilon_Y : \alpha'_Y \circ \gamma_Y \sim \mathrm{id}$, và đặt $e_Y := \gamma_Y \circ \alpha_Y$. Đó là một tương đương theo @prop:eqvt-two-of-three. Với $f : X \to Y$ và $h : Y \to Z$, có một dãy đường
$$ \begin{aligned} \alpha'_Z(h \circ e_Y(f)) &= D(h)(\alpha'_Y(e_Y(f))) = D(h)(\alpha_Y(f)) \\ &= \alpha_Z(h \circ f) = \alpha'_Z(e_Z(h \circ f)). \end{aligned} $$
Đường thứ nhất là điều kiện về $\alpha'$ với $f' := e_Y(f)$. Đường thứ hai là $\mathrm{ap}_{D(h)}$ trên $\varepsilon_Y(\alpha_Y(f))$. Đường thứ ba là nghịch đảo của điều kiện về $\alpha$. Đường thứ tư là nghịch đảo của $\varepsilon_Z(\alpha_Z(h \circ f))$. Vì $\alpha'_Z$ là một tương đương, @thm:eqvt-ap-equivalence biến dãy này thành một đường $\nu(h, f) : h \circ e_Y(f) = e_Z(h \circ f)$. Bây giờ ta áp dụng được @lem:hits-yoneda.
:::

Hàm $D(h)$ không cần tôn trọng ánh xạ đồng nhất hay hợp thành, và không đường nào giữa các đường đã cho được dùng tới. Trong mỗi lần dùng, ta định nghĩa $D(h)$, đưa ra hai họ đường, và nói rõ quy tắc nào cho mỗi đường.

::: check chk:hits-yoneda

1. Trong chứng minh của @lem:hits-yoneda, hãy viết kiểu của $r$, $s$, $s \circ r$ và $r \circ s$.
2. Vì sao vũ trụ của $Y$ không thể nhỏ hơn một vũ trụ chứa $X$ và $X'$?
3. Đặt $D(Y) := Y \times Y$ và $D(h)(y_1, y_2) := (h(y_1), h(y_2))$. Hãy tìm một kiểu $X$ với một tương đương $(X \to Y) \simeq D(Y)$ thỏa mãn điều kiện của @cor:hits-yoneda-data.
:::
