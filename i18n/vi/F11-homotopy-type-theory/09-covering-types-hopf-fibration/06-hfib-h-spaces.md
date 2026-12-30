---
title: "H-không gian"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/06-hfib-h-spaces.md
source_hash: "01ea7248"
translator: agent
reviewed_by: ""
---

Phép dựng Hopf trong @sec:hfib-hopf-construction cần một phép nhân trên thớ. Phép nhân này không nhất thiết có tính kết hợp, và cũng không nhất thiết có nghịch đảo. Nó cần một phần tử đơn vị ở cả hai bên và các phép tịnh tiến là tương đương. Mục này định nghĩa một phép nhân như thế và chỉ ra rằng đường tròn có một phép nhân như thế.

::: definition def:hfib-h-space (H-không gian) {lean="none: Mathlib has HSpace for topological spaces, with a continuous product and homotopies; a type with paths as here has no counterpart in Lean, where Eq is a Prop"}
Một **H-không gian** là một kiểu có điểm gốc $(A, e)$ với một ánh xạ $\mu : A \times A \to A$ và hai đồng luân
$$ l : \prod_{a : A} \mu(e, a) = a, \qquad r : \prod_{a : A} \mu(a, e) = a . $$
Ta gọi $\mu$ là phép nhân và $e$ là phần tử đơn vị. Với $a : A$, phép tịnh tiến trái là $\mu(a, -) : A \to A$ và phép tịnh tiến phải là $\mu(-, a) : A \to A$.
:::

Đây là định nghĩa ở Mục 8.5 của cuốn sách năm 2013 [@hottbook2013]. Không có luật nào về tính kết hợp hay về nghịch đảo, và không có điều kiện nào liên hệ $l(e)$ với $r(e)$. Sau đây là ba ví dụ.

1. Kiểu $\mathbf{2}$ với phép hoặc loại trừ (xor) và phần tử đơn vị $0_{\mathbf{2}}$ là một H-không gian. Mỗi phép tịnh tiến là ánh xạ đồng nhất hoặc phép đổi chỗ, nên nó là một tương đương.
2. Kiểu $\mathbf{2}$ với phép toán “và” (and) và phần tử đơn vị $1_{\mathbf{2}}$ là một H-không gian. Phép tịnh tiến bởi $0_{\mathbf{2}}$ là một ánh xạ hằng, nên nó không phải là một tương đương (@exr:hfib-and).
3. Với mỗi kiểu có điểm gốc $A$, không gian vòng $\Omega(A)$ với phép nối là một H-không gian (@exr:hfib-loop-h-space).

Trong hai ví dụ đầu, $\mathbf{2}$ không phải là $0$-liên thông. Mệnh đề tiếp theo chỉ ra rằng vấn đề của ví dụ thứ hai không thể xảy ra với một kiểu $0$-liên thông.

::: proposition prop:hfib-translations (Các phép tịnh tiến là tương đương) {lean="none: univalence is false in Lean, and the proof needs connected types and propositions with paths as data"}
Cho $(A, e, \mu, l, r)$ là một H-không gian, và cho $A$ là $0$-liên thông. Khi đó với mỗi $a : A$, các ánh xạ $\mu(a, -)$ và $\mu(-, a)$ là các tương đương. Chứng minh dùng các tiên đề đơn trị cho vũ trụ $\mathcal{U}_i$ của $A$ và cho $\mathcal{U}_{i+1}$.
:::

::: proof
Ta chứng minh khẳng định cho $\mu(a, -)$. Chứng minh cho $\mu(-, a)$ cũng như vậy, với $r$ thay cho $l$.

Đặt $P(a) := \mathrm{biinv}(\mu(a, -))$. Mỗi $P(a)$ là một mệnh đề: nếu $x, y : P(a)$ thì $P(a)$ co rút được theo phần 2 của @thm:uafe-equivalence-property, nên $x = y$. Ánh xạ $\hat e : \mathbf{1} \to A$ là $(-1)$-liên thông theo @prop:trnc-point-connected với $n = 0$. Phần 1 của @thm:trnc-connected-induction với $n = -1$ cho biết phép thu hẹp
$$ \prod_{a : A} P(a) \to \prod_{t : \mathbf{1}} P(\hat e(t)) $$
là một tương đương. Vậy chỉ cần đưa ra một phần tử của $P(\hat e(\star)) \equiv P(e)$. Đồng luân $l$ đi từ $\mu(e, -)$ tới ánh xạ đồng nhất, và ánh xạ đồng nhất là một tương đương. Vậy $\mu(e, -)$ là một tương đương theo @lem:eqvt-homotopic-equivalence.
:::

Chứng minh chỉ dùng việc $P(e)$ có một phần tử. Vậy kết luận đúng cho mỗi họ mệnh đề trên một kiểu $0$-liên thông có một phần tử trên điểm gốc. Bước 5 của @thm:hfib-coverings đã dùng cách lập luận này, và @exr:hfib-two-torsors dùng lại nó.

::: proposition prop:hfib-circle-h-space (Đường tròn là một H-không gian) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Có một ánh xạ $\mu : S^1 \times S^1 \to S^1$ với $\mu(\mathrm{base}, y) \equiv y$ và một đồng luân $r : \prod_x \mu(x, \mathrm{base}) = x$. Vậy $(S^1, \mathrm{base}, \mu, \lambda y.\, \mathrm{refl}_y, r)$ là một H-không gian, và các phép tịnh tiến của nó là tương đương. Phép dựng $\mu$ và $r$ dùng tính ngoại diên của hàm, có được từ tiên đề cho $\mathcal{U}_0$. Khẳng định cuối dùng các tiên đề đơn trị cho $\mathcal{U}_0$ và $\mathcal{U}_1$.
:::

::: proof
Kế hoạch của chứng minh có ba bước. Trước hết ta dựng một vòng $\ell(x) : x = x$ tại mỗi điểm $x$ của đường tròn, với $\ell(\mathrm{base}) \equiv \mathrm{loop}$. Sau đó ta cho $\mathrm{loop}$ tác động lên biến thứ hai bằng $\ell$. Cuối cùng ta kiểm tra $r$ trên $\mathrm{loop}$.

Bước 1 (quy nạp trên đường tròn). Đặt $Q(x) := (x = x)$. Phần 4 của @thm:pths-transport-paths cho $\mathrm{transport}^Q(\mathrm{loop}, \mathrm{loop}) = (\mathrm{loop}^{-1} \bullet \mathrm{loop}) \bullet \mathrm{loop}$. Các luật grupoit cho một đường từ vế phải tới $\mathrm{loop}$. Vậy ta có $w : \mathrm{loop} =^Q_{\mathrm{loop}} \mathrm{loop}$, và ta đặt $\ell := \mathrm{ind}_{S^1}(\mathrm{loop}, w)$ theo @def:hits-circle. Khi đó $\ell(\mathrm{base}) \equiv \mathrm{loop}$.

Bước 2 (đệ quy trên đường tròn). Theo @thm:uafe-funext, có một đường $\mathrm{funext}(\ell) : \mathrm{id}_{S^1} = \mathrm{id}_{S^1}$ với $\mathrm{happly}(\mathrm{funext}(\ell)) = \ell$. Đặt $m := \mathrm{rec}_{S^1}(\mathrm{id}_{S^1}, \mathrm{funext}(\ell)) : S^1 \to (S^1 \to S^1)$ theo @lem:hits-circle-rec, và $\mu(x, y) := m(x)(y)$. Khi đó $m(\mathrm{base}) \equiv \mathrm{id}_{S^1}$, nên $\mu(\mathrm{base}, y) \equiv y$.

Bước 3 (quy nạp trên đường tròn). Đặt $R(x) := (\mu(x, \mathrm{base}) = x)$. Đặt $r(\mathrm{base}) := \mathrm{refl}_{\mathrm{base}}$. Trên $\mathrm{loop}$, ta cần một đường $\mathrm{transport}^R(\mathrm{loop}, \mathrm{refl}) = \mathrm{refl}$. Đặt $g(x) := \mu(x, \mathrm{base})$, nên $g = \mathrm{ev}_{\mathrm{base}} \circ m$. Phần 1 của @thm:pths-transport-paths cho
$$ \mathrm{transport}^R(\mathrm{loop}, \mathrm{refl}) = \mathrm{ap}_g(\mathrm{loop})^{-1} \bullet \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) . $$
Theo @prop:pths-ap-laws, $\mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) = \mathrm{loop}$ và $\mathrm{ap}_g(\mathrm{loop}) = \mathrm{ap}_{\mathrm{ev}_{\mathrm{base}}}(\mathrm{ap}_m(\mathrm{loop}))$. Đường $\beta'_{S^1}$ của @lem:hits-circle-rec biến vế phải của đẳng thức thứ hai thành $\mathrm{ap}_{\mathrm{ev}_{\mathrm{base}}}(\mathrm{funext}(\ell))$. Đó là $\mathrm{happly}(\mathrm{funext}(\ell))(\mathrm{base})$ theo định nghĩa của $\mathrm{happly}$, nên nó bằng $\ell(\mathrm{base}) \equiv \mathrm{loop}$. Bây giờ vế phải của công thức trên là $\mathrm{loop}^{-1} \bullet \mathrm{refl} \bullet \mathrm{loop}$, và nó bằng $\mathrm{refl}$ theo các luật grupoit. Quy nạp trên đường tròn cho $r$.

Đường tròn là $0$-liên thông theo @cor:trnc-spheres. Vậy các phép tịnh tiến của nó là tương đương theo @prop:hfib-translations.
:::

::: example ex:hfib-circle-product (Phép nhân trên base và loop)
Trên các điểm, $\mu(\mathrm{base}, \mathrm{base}) \equiv \mathrm{base}$. Ánh xạ $\mu(\mathrm{base}, -)$ là ánh xạ đồng nhất theo một phán đoán, nên nó đưa $\mathrm{loop}$ tới $\mathrm{loop}$, chỉ sai khác một đường. Bước 3 ở trên chỉ ra $\mathrm{ap}_{\mu(-, \mathrm{base})}(\mathrm{loop}) = \mathrm{loop}$. Bây giờ cho cả hai biến thay đổi, và đặt $s(x) := \mu(x, x)$. Với $t : x = y$, quy nạp đường cho
$$ \mathrm{ap}_s(t) = \mathrm{ap}_{\mu(-, x)}(t) \bullet \mathrm{ap}_{\mu(y, -)}(t) , $$
vì cả hai vế đều là $\mathrm{refl}$ khi $t \equiv \mathrm{refl}$. Với $t \equiv \mathrm{loop}$, đó là $\mathrm{ap}_s(\mathrm{loop}) = \mathrm{loop} \bullet \mathrm{loop}$. Vậy $s$ quấn đường tròn hai vòng quanh chính nó, giống như $z \mapsto z^2$ trên các số phức đơn vị.
:::

Hãy so sánh với đường tròn tôpô, tức là các số phức đơn vị với phép nhân của chúng: ở đó $\mu(x, -)$ quay đường tròn đi một góc bằng góc của $x$. Trong kiểu đường tròn, $\ell$ đóng vai trò của một vòng quay trọn tại mỗi điểm, và $\mu(x, -)$ được dựng từ nó nhờ đệ quy trên đường tròn.

::: check chk:hfib-h-spaces

1. Trong H-không gian $(\mathbf{2}, \text{and}, 1_{\mathbf{2}})$, ánh xạ $\mu(0_{\mathbf{2}}, -)$ là gì?
2. Vì sao $P(a)$ phải là một họ mệnh đề trong chứng minh của @prop:hfib-translations?
3. Với phép nhân của @prop:hfib-circle-h-space, $\mu(\mathrm{base}, \mathrm{base})$ là gì, và theo quy tắc nào?
:::
