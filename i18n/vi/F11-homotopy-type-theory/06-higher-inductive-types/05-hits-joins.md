---
title: "Phép nối, tổng nêm và đối thớ"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/05-hits-joins.md
source_hash: "5940501f"
translator: agent
reviewed_by: ""
---

Ba cách dựng nữa của tô pô là các đối tích thớ. Phép nối hai kiểu nối mỗi điểm của kiểu thứ nhất với mỗi điểm của kiểu thứ hai bằng một đường. Tổng nêm của hai kiểu có điểm gốc dán chúng tại các điểm gốc. Đối thớ của một ánh xạ thu ảnh của ánh xạ đó về một điểm. Với mỗi cách dựng, ta cho span và các ánh xạ đi ra. Sau đó ta chứng minh rằng phép nối với $\mathbf{2}$ là phép treo.

## Ba đối tích thớ

::: definition def:hits-join-wedge-cofiber (Phép nối, tổng nêm và đối thớ) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $A, B : \mathcal{U}_i$.

1. **Phép nối** (join) $A * B$ là đối tích thớ của $A \xleftarrow{\mathrm{pr}_1} A \times B \xrightarrow{\mathrm{pr}_2} B$. Nó có các điểm $\mathrm{inl}(a)$ và $\mathrm{inr}(b)$, và một đường $\mathrm{glue}(a, b) : \mathrm{inl}(a) = \mathrm{inr}(b)$ với mỗi $a$ và $b$.
2. Cho $(A, a_0)$ và $(B, b_0)$ là các kiểu có điểm gốc. **Tổng nêm** $A \vee B$ của chúng là đối tích thớ của $A \leftarrow \mathbf{1} \rightarrow B$, với các ánh xạ $\star \mapsto a_0$ và $\star \mapsto b_0$. Điểm gốc của nó là $\mathrm{inl}(a_0)$, và $\mathrm{glue}(\star) : \mathrm{inl}(a_0) = \mathrm{inr}(b_0)$.
3. Cho $f : A \to B$. **Đối thớ** $C_f$ là đối tích thớ của $\mathbf{1} \leftarrow A \xrightarrow{f} B$. Nó có điểm $\mathrm{inl}(\star)$, các điểm $\mathrm{inr}(b)$ và một đường $\mathrm{glue}(a) : \mathrm{inl}(\star) = \mathrm{inr}(f(a))$ với mỗi $a$.
:::

Cả ba là các kiểu của $\mathcal{U}_i$ theo @def:hits-pushout. Trong đối thớ, điểm $\mathrm{inl}(\star)$ là đỉnh của một hình nón trên $A$, và hình nón này được dán vào $B$ dọc theo $f$. Vậy $C_f$ là nón ánh xạ của tô pô.

::: proposition prop:hits-joins-maps (Các ánh xạ đi ra từ phép nối, tổng nêm và đối thớ) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $Y : \mathcal{U}_j$. Các ánh xạ sau là tương đương, và mỗi phần dùng tính ngoại diên của hàm, có được từ tiên đề cho $\mathcal{U}_{\max(i, j)}$.

1. Ánh xạ $t \mapsto (t \circ \mathrm{inl}, t \circ \mathrm{inr}, \lambda a.\, \lambda b.\, \mathrm{ap}_t(\mathrm{glue}(a, b)))$ từ $A * B \to Y$ tới
$$ \sum_{h : A \to Y} \ \sum_{k : B \to Y} \ \prod_{a : A} \prod_{b : B} \bigl( h(a) = k(b) \bigr). $$
2. Ánh xạ $t \mapsto (t \circ \mathrm{inl}, t \circ \mathrm{inr}, \mathrm{ap}_t(\mathrm{glue}(\star)))$ từ $A \vee B \to Y$ tới
$$ \sum_{h : A \to Y} \ \sum_{k : B \to Y} \bigl( h(a_0) = k(b_0) \bigr). $$
3. Ánh xạ $t \mapsto (t(\mathrm{inl}(\star)), t \circ \mathrm{inr}, \lambda a.\, \mathrm{ap}_t(\mathrm{glue}(a)))$ từ $C_f \to Y$ tới
$$ \sum_{y : Y} \ \sum_{k : B \to Y} \ \prod_{a : A} \bigl( y = k(f(a)) \bigr). $$
:::

::: proof
Mỗi ánh xạ có được bằng cách hợp thành ánh xạ $\varphi$ của phần 2 của @thm:hits-pushout-universal với một tương đương giữa các kiểu đối nón. Trong phần 1, tương đương đó là phép curry hóa (currying), $\prod_{z : A \times B} Q(z) \simeq \prod_{a : A} \prod_{b : B} Q((a, b))$, theo @cor:uafe-universal-dependent. Trong phần 2, đó là tương đương $\prod_{z : \mathbf{1}} Q(z) \simeq Q(\star)$ của cùng hệ quả ấy. Trong phần 3, đó là $h \mapsto h(\star)$ trên thành phần thứ nhất, với phần 2 của @prop:uafe-universal và phần 1 của @prop:eqvt-type-formers, như trong chứng minh của @prop:hits-suspension-maps.
:::

Các ánh xạ bảo toàn điểm gốc đi ra từ một tổng nêm là các cặp ánh xạ bảo toàn điểm gốc (@exr:hits-wedge-maps), và đối thớ của $A \to \mathbf{1}$ là phép treo (@exr:hits-cofiber-unit).

::: example ex:hits-join-fin (Phép nối của Fin 2 và Fin 3)
Phép nối $\mathrm{Fin}(2) * \mathrm{Fin}(3)$ có năm điểm $\mathrm{inl}(0)$, $\mathrm{inl}(1)$, $\mathrm{inr}(0)$, $\mathrm{inr}(1)$ và $\mathrm{inr}(2)$. Nó có sáu đường $\mathrm{glue}(i, j)$, mỗi cặp cho một đường từ $\mathrm{inl}(i)$ tới $\mathrm{inr}(j)$. @fig:hits-join vẽ các dữ liệu này như một đồ thị với 5 đỉnh và 6 cạnh, đồ thị hai phía đầy đủ $K_{2, 3}$. Vòng
$$ \mathrm{glue}(0, 0) \bullet \mathrm{glue}(1, 0)^{-1} \bullet \mathrm{glue}(1, 1) \bullet \mathrm{glue}(0, 1)^{-1} $$
tại $\mathrm{inl}(0)$ đi một lượt quanh một hình vuông của đồ thị. Một đồ thị liên thông với 5 đỉnh và 6 cạnh có $6 - 5 + 1 = 2$ chu trình độc lập. Phép đếm này nói về hình vẽ. Nó không phải là một định lý về kiểu. Chương 8 phát triển các công cụ để tính các vòng của một kiểu như thế, và @exr:hits-join-graph đếm các chu trình cho $\mathrm{Fin}(m) * \mathrm{Fin}(n)$ bằng chương trình của chương này.
:::

::: figure fig:hits-join {fig=f11-hits-join width=0.8}
Phép nối $\mathrm{Fin}(2) * \mathrm{Fin}(3)$ được vẽ như một đồ thị. Hai điểm $\mathrm{inl}(0)$ và $\mathrm{inl}(1)$ ở bên trái, và ba điểm $\mathrm{inr}(0)$, $\mathrm{inr}(1)$ và $\mathrm{inr}(2)$ ở bên phải. Mỗi đường trong sáu đường $\mathrm{glue}(i, j)$ là một cạnh từ $\mathrm{inl}(i)$ tới $\mathrm{inr}(j)$. Hình vuông đi qua $\mathrm{inl}(0)$, $\mathrm{inr}(0)$, $\mathrm{inl}(1)$ và $\mathrm{inr}(1)$ được đánh dấu.
:::

## Phép nối với 2

Phép nối $\mathbf{2} * A$ có hai điểm $\mathrm{inl}(0_{\mathbf{2}})$ và $\mathrm{inl}(1_{\mathbf{2}})$ ở một phía, và mỗi điểm $\mathrm{inr}(a)$ được nối với cả hai điểm đó. Một đường qua $\mathrm{inr}(a)$ đi từ $\mathrm{inl}(0_{\mathbf{2}})$ tới $\mathrm{inl}(1_{\mathbf{2}})$, giống như một kinh tuyến đi từ $\mathrm{N}$ tới $\mathrm{S}$.

::: proposition prop:hits-join-two (Phép nối với 2 là phép treo) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $A : \mathcal{U}_i$. Có một tương đương $\alpha : \Sigma A \simeq \mathbf{2} * A$ với $\alpha(\mathrm{N}) \equiv \mathrm{inl}(0_{\mathbf{2}})$, $\alpha(\mathrm{S}) \equiv \mathrm{inl}(1_{\mathbf{2}})$ và các đường
$$ \mathrm{ap}_\alpha(\mathrm{merid}(a)) = \mathrm{glue}(0_{\mathbf{2}}, a) \bullet \mathrm{glue}(1_{\mathbf{2}}, a)^{-1}. $$
Chứng minh không dùng tiên đề nào.
:::

::: proof
Định nghĩa $\alpha$ nhờ đệ quy trên $\Sigma A$, với $\mathrm{N} \mapsto \mathrm{inl}(0_{\mathbf{2}})$, $\mathrm{S} \mapsto \mathrm{inl}(1_{\mathbf{2}})$ và các đường ở vế phải của phát biểu. Các đường $\beta'_{\sqcup}$ cho các đẳng thức trên $\mathrm{merid}(a)$. Định nghĩa $\beta$ nhờ đệ quy trên $\mathbf{2} * A$. Ánh xạ này đưa $\mathrm{inl}(t)$ tới $\mathrm{N}$ khi $t \equiv 0_{\mathbf{2}}$ và tới $\mathrm{S}$ khi $t \equiv 1_{\mathbf{2}}$, nhờ quy nạp theo $t$. Nó đưa $\mathrm{inr}(a)$ tới $\mathrm{N}$. Trên $\mathrm{glue}(t, a)$, nó lấy đường $G(0_{\mathbf{2}}, a) := \mathrm{refl}_{\mathrm{N}}$ hoặc $G(1_{\mathbf{2}}, a) := \mathrm{merid}(a)^{-1}$, nhờ quy nạp theo $t$. Ta đưa ra hai đồng luân. Mỗi đồng luân dùng dạng của phép quy nạp cho các đồng luân đã nêu sau @prop:hits-cocone-paths trong @sec:hits-pushouts.

Thứ nhất, $\beta(\alpha(x)) = x$ với $x : \Sigma A$. Trên $\mathrm{N}$ và trên $\mathrm{S}$, hai vế trùng nhau theo phán đoán, và ta lấy $\mathrm{refl}$. Trên $\mathrm{merid}(a)$, ta cần một đường $\mathrm{ap}_{\beta \circ \alpha}(\mathrm{merid}(a)) \bullet \mathrm{refl} = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{merid}(a))$. Theo các phần 1 tới 3 của @prop:pths-ap-laws và các đường $\beta'_{\sqcup}$ cho $\alpha$ và $\beta$,
$$ \mathrm{ap}_{\beta \circ \alpha}(\mathrm{merid}(a)) = \mathrm{refl} \bullet (\mathrm{merid}(a)^{-1})^{-1}, $$
và $\mathrm{lu}$ cùng với luật $(q^{-1})^{-1} = q$ đưa nó về $\mathrm{merid}(a)$. Phần 4 của @prop:pths-ap-laws và $\mathrm{lu}$ cũng đưa vế phải về $\mathrm{merid}(a)$.

Thứ hai, $\alpha(\beta(y)) = y$ với $y : \mathbf{2} * A$. Trên $\mathrm{inl}(t)$ ta dùng quy nạp theo $t$: trong cả hai trường hợp, hai vế trùng nhau theo phán đoán, và đường $H(t)$ là $\mathrm{refl}$. Trên $\mathrm{inr}(a)$, vế trái là $\alpha(\mathrm{N}) \equiv \mathrm{inl}(0_{\mathbf{2}})$, và ta lấy $K(a) := \mathrm{glue}(0_{\mathbf{2}}, a)$. Trên $\mathrm{glue}(t, a)$, ta cần một đường
$$ \mathrm{ap}_{\alpha \circ \beta}(\mathrm{glue}(t, a)) \bullet \mathrm{glue}(0_{\mathbf{2}}, a) = H(t) \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{glue}(t, a)), $$
và ta dùng quy nạp theo $t$. Với $t \equiv 0_{\mathbf{2}}$, nhân tử thứ nhất bằng $\mathrm{ap}_\alpha(\mathrm{refl}) \equiv \mathrm{refl}$, và cả hai vế bằng $\mathrm{glue}(0_{\mathbf{2}}, a)$ nhờ $\mathrm{lu}$ và phần 4 của @prop:pths-ap-laws. Với $t \equiv 1_{\mathbf{2}}$, nhân tử thứ nhất bằng $\mathrm{ap}_\alpha(\mathrm{merid}(a))^{-1}$, và đường này bằng $\mathrm{glue}(1_{\mathbf{2}}, a) \bullet \mathrm{glue}(0_{\mathbf{2}}, a)^{-1}$ theo @exr:pths-inverse-concat. Vậy vế trái bằng $\mathrm{glue}(1_{\mathbf{2}}, a)$ theo luật kết hợp và các luật nghịch đảo, và vế phải cũng vậy.

Phần 2 của @lem:eqvt-biinv-inverse kết thúc chứng minh.
:::

Chứng minh này theo mẫu của @thm:hits-circle-suspension. Một điểm đi tới một cực nhờ $\mathrm{refl}$, và đường còn lại mang kinh tuyến. Cùng với @thm:hits-circle-suspension, ta được $S^1 \simeq \Sigma \mathbf{2} \simeq \mathbf{2} * \mathbf{2}$: đường tròn cũng là phép nối của hai bản sao của $\mathbf{2}$, một hình vuông với bốn đỉnh và bốn cạnh.

::: check chk:hits-joins

1. Hãy liệt kê các điểm và các đường của $\mathbf{2} * \mathbf{2}$, và vẽ chúng như một đồ thị.
2. Hãy viết kiểu các đối nón của tổng nêm $A \vee B$ trước khi dùng @cor:uafe-universal-dependent.
3. Đối thớ của $\mathrm{id}_A$ có những điểm và những đường nào? Hãy đoán xem nó có co rút được không.
:::
