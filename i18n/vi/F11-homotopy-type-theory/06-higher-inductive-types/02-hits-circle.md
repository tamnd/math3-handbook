---
title: "Đường tròn"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/02-hits-circle.md
source_hash: "c3d20aa6"
translator: agent
reviewed_by: ""
---

Đường tròn là kiểu đơn giản nhất có một đường không phải là $\mathrm{refl}$. Mục 1.7 đã liệt kê các quy tắc của nó trong số các lược đồ quy tắc của cuốn sách. Ở đây ta phát biểu chúng đầy đủ và suy ra quy tắc cho các ánh xạ đi vào một kiểu cố định. Ta chứng minh rằng cho một ánh xạ đi ra từ đường tròn cũng là cho một điểm cùng với một vòng. Sau đó ta chỉ ra rằng vòng của đường tròn không phải là $\mathrm{refl}$.

## Các quy tắc

Một **kiểu quy nạp bậc cao** (higher inductive type) là một kiểu được cho bởi các hàm tạo thuộc hai loại. Một **hàm tạo điểm** (point constructor) cho các phần tử của kiểu, như $0$ và $\mathrm{succ}$ cho các phần tử của $\mathbb{N}$. Một **hàm tạo đường** (path constructor) cho các đường giữa các phần tử của kiểu. Quy tắc quy nạp của một kiểu như thế đi vào được mỗi họ trên kiểu đó, với giá trị trong một vũ trụ bất kỳ. Dữ liệu của nó là một phần tử cho mỗi hàm tạo điểm, và một đường nằm trên mỗi hàm tạo đường. Trên một hàm tạo điểm, nó tính được theo phán đoán, còn trên một hàm tạo đường, nó chỉ tính được sai khác một đường có tên. Ta thêm mỗi kiểu quy nạp bậc cao vào lý thuyết như một quy tắc mới. Không định lý nào dựng nó từ các quy tắc của Chương 1, và @sec:hits-known nêu tên các mô hình trong đó các quy tắc này đúng.

::: definition def:hits-circle (Đường tròn) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
**Kiểu đường tròn** $S^1$, hay gọn là đường tròn, là một kiểu của $\mathcal{U}_0$ với các quy tắc sau.

1. Các hàm tạo: một điểm $\mathrm{base} : S^1$ và một đường $\mathrm{loop} : \mathrm{base} = \mathrm{base}$.
2. Quy nạp: cho $P : S^1 \to \mathcal{U}_j$ với một vũ trụ $\mathcal{U}_j$ bất kỳ, cho $b : P(\mathrm{base})$ và cho $\ell : b =^P_{\mathrm{loop}} b$. Khi đó có một hàm $\mathrm{ind}_{S^1}(b, \ell) : \prod_{x : S^1} P(x)$.
3. Tính toán: $\mathrm{ind}_{S^1}(b, \ell)(\mathrm{base}) \equiv b$ theo phán đoán, và có một đường
$$ \beta_{S^1}(b, \ell) : \mathrm{apd}_{\mathrm{ind}_{S^1}(b, \ell)}(\mathrm{loop}) = \ell. $$
:::

Kiểu của $\beta_{S^1}(b, \ell)$ là đúng, nhờ quy tắc tính thứ nhất. Đặt $s := \mathrm{ind}_{S^1}(b, \ell)$. Khi đó đường $\mathrm{apd}_s(\mathrm{loop})$ của @def:pths-apd có kiểu $\mathrm{transport}^P(\mathrm{loop}, s(\mathrm{base})) = s(\mathrm{base})$, và $s(\mathrm{base}) \equiv b$. Vậy nó nằm trong $b =^P_{\mathrm{loop}} b$, chính là kiểu của $\ell$. Nói bằng lời, một lát cắt của $P$ được cho bởi một điểm ở phía trên $\mathrm{base}$ và một đường nằm trên $\mathrm{loop}$ từ điểm này tới chính nó.

::: pitfall pit:hits-loop-rule (Quy tắc trên loop là một đường)
Một chứng minh có thể thay $\mathrm{ind}_{S^1}(b, \ell)(\mathrm{base})$ bằng $b$ ở bất cứ đâu, vì hai hạng thức là một theo phán đoán. Nó không thể thay $\mathrm{apd}_{\mathrm{ind}_{S^1}(b, \ell)}(\mathrm{loop})$ bằng $\ell$ mà không có thêm một bước. Nó phải dùng đường $\beta_{S^1}(b, \ell)$, chẳng hạn qua phép vận chuyển dọc theo đường này hoặc qua $\mathrm{ap}$ của một hàm. Trong chương này, mỗi bước như thế đều nêu tên đường được dùng. @sec:hits-known cho biết ở đâu quy tắc thứ hai cũng là một phán đoán.
:::

## Các ánh xạ đi vào một kiểu cố định

Quy tắc cho một họ hằng $P(x) := A$ là quy tắc cho các ánh xạ $S^1 \to A$. Một đường nằm trên $\mathrm{loop}$ trong một họ hằng là một đường $\mathrm{transport}^{x \mapsto A}(\mathrm{loop}, a) = a$, và phép vận chuyển trong một họ hằng không làm thay đổi gì, sai khác một đường. Với $q : x = y$ trong một kiểu bất kỳ và $a : A$, đường
$$ c_q(a) : \mathrm{transport}^{z \mapsto A}(q, a) = a $$
được định nghĩa bằng quy nạp đường có gốc theo $q$, với $c_{\mathrm{refl}}(a) := \mathrm{refl}_a$, như trong @exr:pths-transport-const. Khi đó, với một hàm $f$ đi vào $A$, có một đường
$$ \delta_f(q) : \mathrm{apd}_f(q) = c_q(f(x)) \bullet \mathrm{ap}_f(q). $$
Nó được định nghĩa bằng quy nạp đường có gốc theo $q$: với $q \equiv \mathrm{refl}_x$, cả hai vế là $\mathrm{refl}$, vì $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$, và ta đặt $\delta_f(\mathrm{refl}) := \mathrm{refl}$.

::: lemma lem:hits-circle-rec (Đệ quy trên đường tròn) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $A : \mathcal{U}_j$, $a : A$ và $p : a = a$. Có một hàm $\mathrm{rec}_{S^1}(a, p) : S^1 \to A$ với $\mathrm{rec}_{S^1}(a, p)(\mathrm{base}) \equiv a$, và một đường
$$ \beta'_{S^1}(a, p) : \mathrm{ap}_{\mathrm{rec}_{S^1}(a, p)}(\mathrm{loop}) = p. $$
:::

::: proof
Lấy họ hằng $P(x) := A$, điểm $b := a$ và đường $\ell := c_{\mathrm{loop}}(a) \bullet p$ nằm trên $\mathrm{loop}$. Đặt $f := \mathrm{ind}_{S^1}(a, \ell)$ và $\mathrm{rec}_{S^1}(a, p) := f$. Quy tắc tính thứ nhất cho $f(\mathrm{base}) \equiv a$. Đường $\beta_{S^1}(a, \ell)$ và đường $\delta_f(\mathrm{loop})$ cùng nhau cho
$$ c_{\mathrm{loop}}(a) \bullet \mathrm{ap}_f(\mathrm{loop}) = \mathrm{apd}_f(\mathrm{loop}) = c_{\mathrm{loop}}(a) \bullet p. $$
Phần 1 của @prop:pths-cancel giản ước $c_{\mathrm{loop}}(a)$ ở bên trái và cho đường $\beta'_{S^1}(a, p)$.
:::

Vậy một ánh xạ $S^1 \to A$ được cho bởi một điểm $a$ và một vòng $p$ tại $a$. Ánh xạ này đưa $\mathrm{base}$ tới $a$ theo phán đoán, và nó đưa $\mathrm{loop}$ tới $p$, sai khác đường $\beta'_{S^1}(a, p)$. @fig:hits-circle vẽ hai hàm tạo và một ánh xạ như thế.

::: figure fig:hits-circle {fig=f11-hits-circle width=0.85}
Bên trái là đường tròn với hàm tạo điểm $\mathrm{base}$ và hàm tạo đường $\mathrm{loop}$. Bên phải là một kiểu $A$ với một điểm $a$ và một vòng $p$ tại $a$. Ánh xạ $\mathrm{rec}_{S^1}(a, p)$ đưa $\mathrm{base}$ tới $a$ theo phán đoán, và đưa $\mathrm{loop}$ tới $p$, sai khác một đường.
:::

## Tính chất phổ dụng

Hai lát cắt của một họ trùng nhau trên các hàm tạo thì phải trùng nhau ở mọi nơi. Để chứng minh điều này, ta cần phép vận chuyển trong một họ các đường giữa hai lát cắt. @thm:pths-transport-paths xét phép vận chuyển ấy cho hai hàm đi vào một kiểu cố định, và bổ đề tiếp theo xét nó cho các lát cắt.

::: lemma lem:hits-transport-sections (Phép vận chuyển giữa hai lát cắt) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $P : A \to \mathcal{U}$, cho $t, s : \prod_{x : A} P(x)$, cho $p : x = y$ trong $A$ và cho $u : t(x) = s(x)$. Viết $T_p := \mathrm{transport}^P(p, -)$. Khi đó có một đường
$$ \mathrm{transport}^{z \mapsto t(z) = s(z)}(p, u) = \mathrm{apd}_t(p)^{-1} \bullet \mathrm{ap}_{T_p}(u) \bullet \mathrm{apd}_s(p). $$
:::

::: proof
Vế phải có kiểu đúng: $\mathrm{apd}_t(p)^{-1} : t(y) = T_p(t(x))$, tiếp theo $\mathrm{ap}_{T_p}(u) : T_p(t(x)) = T_p(s(x))$, và $\mathrm{apd}_s(p) : T_p(s(x)) = s(y)$. Ta dùng quy nạp đường có gốc theo $p$, với mọi $u$. Với $p \equiv \mathrm{refl}_x$, vế trái là $u$. Ở vế phải, $\mathrm{apd}$ của $\mathrm{refl}$ là $\mathrm{refl}$, $\mathrm{refl}^{-1} \equiv \mathrm{refl}$, và $T_{\mathrm{refl}} \equiv \lambda v.\, v \equiv \mathrm{id}_{P(x)}$. Vậy vế phải là $\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(u) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(u)$. Đường $\mathrm{lu}$ của @sec:pths-concatenation và phần 4 của @prop:pths-ap-laws nối nó với $u$.
:::

Trong một phép nối ba đường, ta bỏ các dấu ngoặc. Chúng gộp về bên trái, và đường $\mathrm{assoc}$ về tính kết hợp của @sec:pths-concatenation cho phép đổi giữa hai cách gộp.

::: theorem thm:hits-circle-universal (Các ánh xạ đi ra từ đường tròn) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $P : S^1 \to \mathcal{U}_j$ và $A : \mathcal{U}_j$.

1. Ánh xạ $\Phi(s) := (s(\mathrm{base}), \mathrm{apd}_s(\mathrm{loop}))$ là một tương đương
$$ \prod_{x : S^1} P(x) \ \simeq \ \sum_{b : P(\mathrm{base})} \bigl(b =^P_{\mathrm{loop}} b\bigr). $$
2. Ánh xạ $\varphi(f) := (f(\mathrm{base}), \mathrm{ap}_f(\mathrm{loop}))$ là một tương đương
$$ (S^1 \to A) \ \simeq \ \sum_{a : A} (a = a), $$
và $(a, p) \mapsto \mathrm{rec}_{S^1}(a, p)$ đồng luân với nghịch đảo của nó.

Cả hai phần dùng tính ngoại diên của hàm, có được từ tiên đề cho $\mathcal{U}_j$.
:::

::: proof
Phần 1. Đặt $\Psi(b, \ell) := \mathrm{ind}_{S^1}(b, \ell)$. Ta đưa ra hai đồng luân rồi dùng phần 2 của @lem:eqvt-biinv-inverse.

Thứ nhất, $\Phi(\Psi(b, \ell)) \equiv (b, \mathrm{apd}_{\Psi(b, \ell)}(\mathrm{loop}))$ theo quy tắc $\Psi(b, \ell)(\mathrm{base}) \equiv b$. Cặp này và cặp $(b, \ell)$ có cùng thành phần thứ nhất. Vì vậy, theo @thm:pths-sigma-paths, đường $\mathrm{pair}^=(\mathrm{refl}_b, \beta_{S^1}(b, \ell))$ nối $\Phi(\Psi(b, \ell))$ với $(b, \ell)$.

Thứ hai, cho $s : \prod_{x : S^1} P(x)$ và đặt $g := \Psi(\Phi(s)) = \mathrm{ind}_{S^1}(s(\mathrm{base}), \mathrm{apd}_s(\mathrm{loop}))$. Ta chứng minh $g(x) = s(x)$ với mọi $x$ nhờ quy nạp trên đường tròn, trong họ $Q(x) := (g(x) = s(x))$ của $\mathcal{U}_j$. Ở phía trên $\mathrm{base}$, ta có $g(\mathrm{base}) \equiv s(\mathrm{base})$, và ta lấy $\mathrm{refl}$. Ở phía trên $\mathrm{loop}$, ta cần một đường $\mathrm{transport}^Q(\mathrm{loop}, \mathrm{refl}) = \mathrm{refl}$. @lem:hits-transport-sections cho
$$ \mathrm{transport}^Q(\mathrm{loop}, \mathrm{refl}) = \mathrm{apd}_g(\mathrm{loop})^{-1} \bullet \mathrm{ap}_{T}(\mathrm{refl}) \bullet \mathrm{apd}_s(\mathrm{loop}), $$
và vế phải là $\mathrm{apd}_g(\mathrm{loop})^{-1} \bullet \mathrm{apd}_s(\mathrm{loop})$ theo phán đoán, vì $\mathrm{ap}$ của $\mathrm{refl}$ là $\mathrm{refl}$. Quy tắc $\beta_{S^1}$ áp dụng cho $g$ là một đường $\mathrm{apd}_g(\mathrm{loop}) = \mathrm{apd}_s(\mathrm{loop})$. Nhờ đường này, vế phải bằng $\mathrm{apd}_s(\mathrm{loop})^{-1} \bullet \mathrm{apd}_s(\mathrm{loop})$, và hạng thức này bằng $\mathrm{refl}$ theo luật nghịch đảo. Quy nạp trên đường tròn cho $H : \prod_{x : S^1} (g(x) = s(x))$. Khi đó @thm:uafe-funext biến $H$ thành một đường $g = s$. Tiên đề mà nó dùng là tiên đề cho $\mathcal{U}_{\max(0, j)} = \mathcal{U}_j$.

Vậy $\Psi$ là một nghịch đảo của $\Phi$ kèm hai đồng luân, và $\Phi$ là một tương đương.

Phần 2. Lấy họ hằng $P(x) := A$. Với $q : a = a$, đặt $\zeta_a(q) := c_{\mathrm{loop}}(a) \bullet q$. Ánh xạ này có nghịch đảo $r \mapsto c_{\mathrm{loop}}(a)^{-1} \bullet r$, với các đồng luân lấy từ luật kết hợp và luật nghịch đảo. Vậy $\zeta_a$ là một tương đương từ $a = a$ tới $a =^P_{\mathrm{loop}} a$, và theo phần 1 của @thm:eqvt-total, ánh xạ $\mathrm{tot}(\zeta)$ trên các kiểu Σ là một tương đương. Với $f : S^1 \to A$, ta có
$$ \mathrm{tot}(\zeta)(\varphi(f)) \equiv (f(\mathrm{base}), c_{\mathrm{loop}}(f(\mathrm{base})) \bullet \mathrm{ap}_f(\mathrm{loop})), $$
và các đường $\mathrm{pair}^=(\mathrm{refl}, \delta_f(\mathrm{loop}))$ cho một đồng luân $\Phi \sim \mathrm{tot}(\zeta) \circ \varphi$. Theo phần 1 và @lem:eqvt-homotopic-equivalence, hợp thành $\mathrm{tot}(\zeta) \circ \varphi$ là một tương đương. Khi đó @prop:eqvt-two-of-three cho thấy $\varphi$ là một tương đương. Gọi $\psi$ là một nghịch đảo của $\varphi$. Đường $\mathrm{pair}^=(\mathrm{refl}_a, \beta'_{S^1}(a, p))$ nối $\varphi(\mathrm{rec}_{S^1}(a, p))$ với $(a, p)$. Áp dụng $\psi$ cho đường này và dùng đồng luân $\psi \circ \varphi \sim \mathrm{id}$. Ta được $\mathrm{rec}_{S^1}(a, p) = \psi(a, p)$.
:::

Phần thứ nhất là dạng mà các mục sau dùng. Phần thứ hai nói rằng cặp gồm một điểm và một vòng xác định một ánh xạ đi ra từ đường tròn, và hai ánh xạ có các cặp bằng nhau thì bằng nhau.

## Vòng này không phải là refl

Không quy tắc nào nói rằng $\mathrm{loop}$ khác $\mathrm{refl}_{\mathrm{base}}$. Ta chứng minh điều này nhờ một ánh xạ đi vào vũ trụ.

::: proposition prop:hits-loop-nontrivial (Vòng này không phải là refl) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Có một hàm $(\mathrm{loop} = \mathrm{refl}_{\mathrm{base}}) \to \mathbf{0}$. Chứng minh dùng tiên đề cho $\mathcal{U}_0$ và phép đệ quy từ $S^1$ vào kiểu $\mathcal{U}_0$ của $\mathcal{U}_1$.
:::

::: proof
Cho $h : \mathrm{loop} = \mathrm{refl}_{\mathrm{base}}$. Vũ trụ $\mathcal{U}_0$ là một kiểu của $\mathcal{U}_1$, với điểm $\mathbf{2}$ và vòng $\mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$ của @ex:uafe-exchange. Đặt $f := \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch})) : S^1 \to \mathcal{U}_0$, theo @lem:hits-circle-rec với $j := 1$. Áp dụng hàm $q \mapsto \mathrm{ap}_f(q)$ cho $h$. Ta được một đường $\mathrm{ap}_f(\mathrm{loop}) = \mathrm{ap}_f(\mathrm{refl}_{\mathrm{base}})$, và $\mathrm{ap}_f(\mathrm{refl}_{\mathrm{base}}) \equiv \mathrm{refl}_{\mathbf{2}}$. Nối nghịch đảo của đường này với $\beta'_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$, ta được một đường $\mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})$. @prop:uafe-universe-not-set biến đường này thành một phần tử của $\mathbf{0}$.
:::

Các bước ấy, với một kiểu $A$, một điểm $a$ và một vòng $p$ bất kỳ, cho nhiều hơn. Nếu $\mathrm{loop} = \mathrm{refl}$ thì $p = \mathrm{refl}_a$ với mọi vòng $p$ trong mọi kiểu. Khi đó hai đường bất kỳ $p, q : x = y$ đều bằng nhau, vì $p \bullet q^{-1}$ là một vòng, và phần 3 của @prop:pths-cancel cùng với các luật nghịch đảo cho $p = q$. Vậy mọi kiểu sẽ là một tập hợp theo nghĩa của Chương 5, trong khi $\mathcal{U}_0$ không phải là một tập hợp. Chương 8 chứng minh nhiều hơn: kiểu $\mathrm{base} = \mathrm{base}$ tương đương với $\mathbb{Z}$, và $\mathrm{loop}$ ứng với $1$.

::: example ex:hits-circle-swap (Đường tròn tác động lên 2 qua phép đổi chỗ)
Đặt $f := \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch})) : S^1 \to \mathcal{U}_0$, như trong chứng minh ở trên. Đây là một họ kiểu trên đường tròn, với thớ $f(\mathrm{base}) \equiv \mathbf{2}$. Ta tính phép vận chuyển dọc theo $\mathrm{loop}$ trong họ này. Họ này là hợp thành của $f$ với họ $X \mapsto X$ trên $\mathcal{U}_0$. Vậy với $x : \mathbf{2}$ có các đường
$$ \begin{aligned} \mathrm{transport}^{f}(\mathrm{loop}, x) &= \mathrm{transport}^{X \mapsto X}(\mathrm{ap}_f(\mathrm{loop}), x) \\ &= \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), x). \end{aligned} $$
Đường thứ nhất là phần 3 của @prop:pths-transport-laws. Đường thứ hai là $\mathrm{ap}$ của hàm $q \mapsto \mathrm{transport}^{X \mapsto X}(q, x)$ trên đường $\beta'_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$. Theo @ex:uafe-exchange, kết quả là $1_{\mathbf{2}}$ khi $x \equiv 0_{\mathbf{2}}$ và là $0_{\mathbf{2}}$ khi $x \equiv 1_{\mathbf{2}}$. Vậy một chuyến đi quanh đường tròn đổi chỗ hai điểm của thớ.

Điều này cho một chứng minh thứ hai của @prop:hits-loop-nontrivial. Nếu $h : \mathrm{loop} = \mathrm{refl}$, thì $\mathrm{ap}$ của $q \mapsto \mathrm{transport}^f(q, 0_{\mathbf{2}})$ trên $h$ cho $\mathrm{transport}^f(\mathrm{loop}, 0_{\mathbf{2}}) = 0_{\mathbf{2}}$. Với các đường ở trên, ta được $1_{\mathbf{2}} = 0_{\mathbf{2}}$, trái với @prop:mltt-true-false. @sec:hits-flattening mô tả không gian toàn phần của họ này như một bộ đối cân bằng.
:::

::: check chk:hits-circle

1. Hãy viết kiểu của $\beta_{S^1}(b, \ell)$ cho họ hằng $P(x) := \mathbf{2}$, với $b := 0_{\mathbf{2}}$ và $\ell := c_{\mathrm{loop}}(0_{\mathbf{2}})$.
2. Đặt $f := \mathrm{rec}_{S^1}(\mathrm{base}, \mathrm{refl}_{\mathrm{base}})$. Dùng @thm:hits-circle-universal để đưa ra một đường từ $f$ tới hàm hằng có giá trị $\mathrm{base}$.
3. Vì sao chứng minh của @prop:hits-loop-nontrivial cần một ánh xạ đi vào một vũ trụ, chứ không phải đi vào $\mathbf{2}$?
:::
