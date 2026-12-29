---
title: "Đối tích thớ"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/03-hits-pushouts.md
source_hash: "6ef140ed"
translator: agent
reviewed_by: ""
---

Một đối tích thớ dán hai kiểu dọc theo một kiểu thứ ba. Đó là dạng cho các kiểu của trụ ánh xạ kép trong tô pô: lấy $B$ và $C$, và nối $f(a)$ với $g(a)$ bằng một đường cho mỗi $a : A$. Mục này phát biểu các quy tắc của nó, chứng minh tính chất phổ dụng của nó ở hai dạng, và chỉ ra rằng đối tích thớ chỉ phụ thuộc vào span, sai khác một tương đương. Phần cuối định nghĩa bộ đối cân bằng của hai ánh xạ như một đối tích thớ. Trước hết là hai công cụ về các kiểu Σ.

## Hai công cụ về các kiểu Σ

Việc sắp xếp lại các thành phần của một kiểu Σ lặp là một tương đương. Chẳng hạn, $(x, (y, z)) \mapsto (y, (x, z))$ đưa $\sum_{x : A} \sum_{y : B} C(x, y)$ tới $\sum_{y : B} \sum_{x : A} C(x, y)$, và cũng công thức đó cho ánh xạ theo chiều ngược lại. Hai hợp thành đồng luân với ánh xạ đồng nhất, nhờ quy nạp trên các cặp. Ta dùng các bước như thế mà không gọi tên.

::: lemma lem:hits-contract-base (Tổng trên một đáy co rút được) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
1. Cho $X$ là một kiểu co rút được với tâm $x_0$, và cho $R : X \to \mathcal{U}$. Khi đó ánh xạ $r \mapsto (x_0, r)$ là một tương đương $R(x_0) \simeq \sum_{x : X} R(x)$.
2. Cho $Y : E \to \mathcal{U}$ và $u : \prod_{e : E} Y(e)$. Khi đó kiểu $\sum_{k : \prod_{e : E} Y(e)} \prod_{e : E} (u(e) = k(e))$ co rút được, với tâm $(u, \lambda e.\, \mathrm{refl}_{u(e)})$. Phần này dùng tính ngoại diên của hàm.
:::

::: proof
Phần 1. Gọi $K$ là phép co rút, vậy $K(x) : x_0 = x$. Đặt $K'(x) := K(x_0)^{-1} \bullet K(x)$. Khi đó $K'(x) : x_0 = x$, và luật nghịch đảo cho một đường $\omega : K'(x_0) = \mathrm{refl}_{x_0}$. Định nghĩa $\theta(x, r) := \mathrm{transport}^R(K'(x)^{-1}, r)$, một ánh xạ từ kiểu Σ tới $R(x_0)$. Với $r : R(x_0)$, ta có $\theta(x_0, r) = \mathrm{transport}^R(\mathrm{refl}^{-1}, r) \equiv r$, nhờ $\mathrm{ap}$ của hàm $q \mapsto \mathrm{transport}^R(q^{-1}, r)$ trên $\omega$. Với $(x, r)$ trong kiểu Σ, đường $K'(x)$ và luật thứ hai của @prop:pths-transport-laws cho một cặp đường, và @thm:pths-sigma-paths biến nó thành một đường $(x_0, \theta(x, r)) = (x, r)$. Vậy $\theta$ là một nghịch đảo kèm hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse kết thúc chứng minh.

Phần 2. Theo @prop:uafe-choice, kiểu này tương đương với $\prod_{e : E} \sum_{y : Y(e)} (u(e) = y)$. Mỗi nhân tử là một kiểu một điểm có gốc, và nó co rút được theo @prop:eqvt-singleton. Theo @thm:uafe-weak-funext, tích này co rút được. Một kiểu tương đương với một kiểu co rút được là một cái co rút của kiểu đó, nên nó co rút được theo @prop:eqvt-retract-contractible. Trong một kiểu co rút được, mỗi phần tử $x_0$ đều là một tâm: nếu $K$ là một phép co rút thì $x \mapsto K(x_0)^{-1} \bullet K(x)$ là một họ đường $x_0 = x$. Vậy ta có thể lấy $(u, \lambda e.\, \mathrm{refl}_{u(e)})$ làm tâm.
:::

## Các quy tắc

Một *span* là một biểu đồ $B \xleftarrow{f} A \xrightarrow{g} C$ gồm các kiểu và các ánh xạ. Mục 1.7 đã viết nó với các chữ cái khác. Ở đây $A$ là kiểu mà ta dán dọc theo nó.

::: definition def:hits-pushout (Đối tích thớ) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $A, B, C : \mathcal{U}_i$, $f : A \to B$ và $g : A \to C$. **Đối tích thớ đồng luân** (homotopy pushout) của span này là một kiểu $B \sqcup^A C$ của $\mathcal{U}_i$ với các quy tắc sau.

1. Các hàm tạo: các điểm $\mathrm{inl}(b)$ với $b : B$ và $\mathrm{inr}(c)$ với $c : C$, và một đường $\mathrm{glue}(a) : \mathrm{inl}(f(a)) = \mathrm{inr}(g(a))$ với mỗi $a : A$.
2. Quy nạp: cho $P : B \sqcup^A C \to \mathcal{U}_j$ với một vũ trụ $\mathcal{U}_j$ bất kỳ. Cho $h : \prod_{b : B} P(\mathrm{inl}(b))$ và $k : \prod_{c : C} P(\mathrm{inr}(c))$, và cho $G(a) : h(f(a)) =^P_{\mathrm{glue}(a)} k(g(a))$ với mỗi $a : A$. Khi đó có một hàm $\mathrm{ind}_{\sqcup}(h, k, G) : \prod_{x : B \sqcup^A C} P(x)$.
3. Tính toán: đặt $s := \mathrm{ind}_{\sqcup}(h, k, G)$. Ta có $s(\mathrm{inl}(b)) \equiv h(b)$ và $s(\mathrm{inr}(c)) \equiv k(c)$ theo phán đoán, và có một đường $\beta_{\sqcup}(a) : \mathrm{apd}_s(\mathrm{glue}(a)) = G(a)$ với mỗi $a$.
:::

Ta gọi gọn kiểu này là đối tích thớ. Khi cần chỉ rõ các ánh xạ, ta viết $B \sqcup^A_{f, g} C$. @fig:hits-pushout vẽ nó. Cũng như với đường tròn, họ hằng $P(x) := Y$ cho quy tắc về các ánh xạ đi vào $Y$. Một *đối nón* dưới span với đỉnh $Y$ là một phần tử của
$$ \mathrm{cocone}(Y) := \sum_{h : B \to Y} \sum_{k : C \to Y} \prod_{a : A} \bigl(h(f(a)) = k(g(a))\bigr). $$
Với mỗi đối nón $(h, k, G)$, có một ánh xạ $\mathrm{rec}_{\sqcup}(h, k, G) : B \sqcup^A C \to Y$ đưa $\mathrm{inl}(b)$ tới $h(b)$ và $\mathrm{inr}(c)$ tới $k(c)$ theo phán đoán, cùng với một đường $\beta'_{\sqcup}(a) : \mathrm{ap}_{\mathrm{rec}_{\sqcup}(h, k, G)}(\mathrm{glue}(a)) = G(a)$. Chứng minh là chứng minh của @lem:hits-circle-rec, với $c_{\mathrm{glue}(a)}$ thay cho $c_{\mathrm{loop}}$.

::: figure fig:hits-pushout {fig=f11-hits-pushout width=0.85}
Đối tích thớ của $B \xleftarrow{f} A \xrightarrow{g} C$. Kiểu $B$ ở bên trái và kiểu $C$ ở bên phải. Với mỗi $a$ trong $A$, đường $\mathrm{glue}(a)$ đi từ $\mathrm{inl}(f(a))$ tới $\mathrm{inr}(g(a))$. Các đường này cùng nhau tạo thành một ống trên $A$, gắn hai kiểu với nhau.
:::

## Tính chất phổ dụng

::: theorem thm:hits-pushout-universal (Các ánh xạ đi ra từ một đối tích thớ) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $A, B, C : \mathcal{U}_i$ với $f : A \to B$ và $g : A \to C$. Cho $P : B \sqcup^A C \to \mathcal{U}_j$ và $Y : \mathcal{U}_j$.

1. Ánh xạ $\Phi(s) := (s \circ \mathrm{inl}, s \circ \mathrm{inr}, \lambda a.\, \mathrm{apd}_s(\mathrm{glue}(a)))$ là một tương đương từ $\prod_{x : B \sqcup^A C} P(x)$ tới
$$ \sum_{h : \prod_{b : B} P(\mathrm{inl}(b))} \ \sum_{k : \prod_{c : C} P(\mathrm{inr}(c))} \ \prod_{a : A} \Bigl( h(f(a)) =^P_{\mathrm{glue}(a)} k(g(a)) \Bigr). $$
2. Ánh xạ $\varphi(t) := (t \circ \mathrm{inl}, t \circ \mathrm{inr}, \lambda a.\, \mathrm{ap}_t(\mathrm{glue}(a)))$ là một tương đương $(B \sqcup^A C \to Y) \simeq \mathrm{cocone}(Y)$, và $\mathrm{rec}_{\sqcup}$ đồng luân với nghịch đảo của nó.

Cả hai phần dùng tính ngoại diên của hàm, có được từ tiên đề cho $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Phần 1. Đặt $\Psi(h, k, G) := \mathrm{ind}_{\sqcup}(h, k, G)$. Theo các quy tắc trên các điểm và quy tắc η của các hàm, $\Phi(\Psi(h, k, G)) \equiv (h, k, \lambda a.\, \mathrm{apd}_{\Psi(h, k, G)}(\mathrm{glue}(a)))$. Tính ngoại diên của hàm biến họ $\beta_{\sqcup}$ thành một đường từ thành phần thứ ba tới $G$, và @thm:pths-sigma-paths cho một đường $\Phi(\Psi(h, k, G)) = (h, k, G)$.

Cho $s$ là một lát cắt và đặt $s' := \Psi(\Phi(s))$. Ta chứng minh $s'(x) = s(x)$ nhờ quy nạp trong họ $Q(x) := (s'(x) = s(x))$. Trên $\mathrm{inl}(b)$ và trên $\mathrm{inr}(c)$, hai vế trùng nhau theo phán đoán, và ta lấy $\mathrm{refl}$. Ở phía trên $\mathrm{glue}(a)$, ta cần một đường $\mathrm{transport}^Q(\mathrm{glue}(a), \mathrm{refl}) = \mathrm{refl}$. @lem:hits-transport-sections đưa vế trái về $\mathrm{apd}_{s'}(\mathrm{glue}(a))^{-1} \bullet \mathrm{apd}_s(\mathrm{glue}(a))$. Đường $\beta_{\sqcup}(a)$ ứng với $s'$ là một đường $\mathrm{apd}_{s'}(\mathrm{glue}(a)) = \mathrm{apd}_s(\mathrm{glue}(a))$, và luật nghịch đảo kết thúc bước này. Vậy ta có một đồng luân $s' \sim s$, và @thm:uafe-funext cho $s' = s$. Phần 2 của @lem:eqvt-biinv-inverse kết thúc phần 1.

Phần 2. Lấy họ hằng $P(x) := Y$. Với $h : B \to Y$ và $k : C \to Y$, gọi $\zeta_{h, k}$ là ánh xạ đưa $G : \prod_{a : A} (h(f(a)) = k(g(a)))$ tới họ $a \mapsto c_{\mathrm{glue}(a)}(h(f(a))) \bullet G(a)$. Mỗi phép nối với một đường cố định là một tương đương, như trong chứng minh của @thm:hits-circle-universal. Vậy theo @cor:uafe-pi-fibrewise, $\zeta_{h, k}$ là một tương đương, và theo phần 1 của @thm:eqvt-total, ánh xạ $\mathrm{tot}(\zeta)$ trên các kiểu Σ là một tương đương. Họ các đường $\delta_t(\mathrm{glue}(a))$ và tính ngoại diên của hàm cho một đồng luân $\Phi \sim \mathrm{tot}(\zeta) \circ \varphi$. Như trong phần 2 của @thm:hits-circle-universal, @lem:eqvt-homotopic-equivalence và @prop:eqvt-two-of-three cho thấy $\varphi$ là một tương đương. Cuối cùng, các đường $\beta'_{\sqcup}(a)$ và tính ngoại diên của hàm cho $\varphi(\mathrm{rec}_{\sqcup}(h, k, G)) = (h, k, G)$, nên $\mathrm{rec}_{\sqcup}$ đồng luân với nghịch đảo của $\varphi$.
:::

Phần 2 nói rằng cho một ánh xạ đi ra từ một đối tích thớ cũng là cho một đối nón. Để so sánh hai ánh xạ đi ra, ta cần các đường trong $\mathrm{cocone}(Y)$.

::: proposition prop:hits-cocone-paths (Các đường giữa các đối nón) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $(h, k, G)$ và $(h', k', G')$ là các đối nón với đỉnh $Y$. Kiểu $(h, k, G) = (h', k', G')$ tương đương với
$$ \sum_{H : h \sim h'} \ \sum_{K : k \sim k'} \ \prod_{a : A} \Bigl( G(a) \bullet K(g(a)) = H(f(a)) \bullet G'(a) \Bigr). $$
Tương đương này đưa $\mathrm{refl}$ tới bộ ba gồm $\lambda b.\, \mathrm{refl}$, $\lambda c.\, \mathrm{refl}$ và $\lambda a.\, \mathrm{lu}_{G(a)}^{-1}$. Chứng minh dùng tính ngoại diên của hàm.
:::

::: proof
Gọi kiểu được viết riêng một dòng ở trên là $R(h', k', G')$. Khi đó $R(h, k, G)$ chứa bộ ba trong phát biểu, vì $G(a) \bullet \mathrm{refl} \equiv G(a)$. Theo @thm:eqvt-fundamental-identity, từ phát biểu 2 suy ra phát biểu 1, chỉ cần chứng minh rằng kiểu của mọi $((h', k', G'), r)$ với $r : R(h', k', G')$ co rút được. Sắp xếp lại các thành phần của nó:
$$ \sum_{(h', H)} \ \sum_{(k', K)} \ \sum_{G'} \ \prod_{a : A} \bigl( G(a) \bullet K(g(a)) = H(f(a)) \bullet G'(a) \bigr), $$
trong đó $(h', H)$ chạy trên $\sum_{h'} (h \sim h')$ và $(k', K)$ chạy trên $\sum_{k'} (k \sim k')$. Theo phần 2 của @lem:hits-contract-base, hai kiểu này co rút được, với các tâm $(h, \lambda b.\, \mathrm{refl})$ và $(k, \lambda c.\, \mathrm{refl})$. Theo phần 1 của bổ đề đó, dùng hai lần, kiểu trên tương đương với
$$ \sum_{G'} \ \prod_{a : A} \bigl( G(a) = \mathrm{refl} \bullet G'(a) \bigr). $$
Với mỗi $a$, phép nối với $\mathrm{lu}_{G'(a)}$ là một tương đương. Vậy theo @cor:uafe-pi-fibrewise và @thm:eqvt-total, kiểu này tương đương với $\sum_{G'} \prod_{a : A} (G(a) = G'(a))$. Kiểu sau co rút được theo phần 2 của @lem:hits-contract-base. Một kiểu tương đương với một kiểu co rút được thì co rút được.
:::

Cùng với phần 2 của @thm:hits-pushout-universal và @thm:eqvt-ap-equivalence, mệnh đề này cho một tiêu chuẩn để hai ánh xạ $t, t'$ đi ra từ một đối tích thớ bằng nhau. Chỉ cần đưa ra $H(b) : t(\mathrm{inl}(b)) = t'(\mathrm{inl}(b))$, $K(c) : t(\mathrm{inr}(c)) = t'(\mathrm{inr}(c))$ và, với mỗi $a$, một đường $\mathrm{ap}_t(\mathrm{glue}(a)) \bullet K(g(a)) = H(f(a)) \bullet \mathrm{ap}_{t'}(\mathrm{glue}(a))$. Một đồng luân $t \sim t'$ cần cùng dữ liệu đó. Lý do như sau. Theo quy nạp, một đồng luân được cho bởi $H$, $K$ và các đường nằm trên $\mathrm{glue}(a)$ trong họ $x \mapsto t(x) = t'(x)$. Theo phần 1 của @thm:pths-transport-paths, một đường như thế nằm trên $\mathrm{glue}(a)$ là một đường $\mathrm{ap}_t(\mathrm{glue}(a))^{-1} \bullet H(f(a)) \bullet \mathrm{ap}_{t'}(\mathrm{glue}(a)) = K(g(a))$, và các luật nghịch đảo biến nó thành hình vuông ở trên. Các chứng minh sau dùng dạng này của phép quy nạp cho các đồng luân.

::: example ex:hits-two-poles (Hai đường từ cực này tới cực kia)
Lấy $A := \mathbf{2}$ và $B := C := \mathbf{1}$, với các ánh xạ duy nhất $\mathbf{2} \to \mathbf{1}$. Đối tích thớ $\mathbf{1} \sqcup^{\mathbf{2}} \mathbf{1}$ có hai điểm $n := \mathrm{inl}(\star)$ và $s := \mathrm{inr}(\star)$, và hai đường $\mathrm{glue}(0_{\mathbf{2}}), \mathrm{glue}(1_{\mathbf{2}}) : n = s$. Vậy đó là chiếc nhẫn được dán từ hai chiếc que của @sec:hits-opening. Đường nối $\mathrm{glue}(1_{\mathbf{2}}) \bullet \mathrm{glue}(0_{\mathbf{2}})^{-1}$ là một vòng tại $n$. Một ánh xạ $h : \mathbf{1} \to Y$ là một điểm của $Y$ theo phần 2 của @prop:uafe-universal, và một họ đường trên $\mathbf{2}$ là một cặp đường. Vậy định lý cho
$$ (\mathbf{1} \sqcup^{\mathbf{2}} \mathbf{1} \to Y) \ \simeq \ \sum_{y_1 : Y} \sum_{y_2 : Y} \bigl( (y_1 = y_2) \times (y_1 = y_2) \bigr). $$
Một ánh xạ đi ra là hai điểm với hai đường giữa chúng. @thm:hits-circle-suspension chỉ ra rằng kiểu này là đường tròn, sai khác một tương đương.
:::

## Các span tương đương

Một tương đương giữa các span, từ $B \xleftarrow{f} A \xrightarrow{g} C$ tới $B' \xleftarrow{f'} A' \xrightarrow{g'} C'$, gồm ba tương đương $\alpha : A \simeq A'$, $\beta : B \simeq B'$ và $\gamma : C \simeq C'$, và hai đồng luân
$$ H : \prod_{a : A} \beta(f(a)) = f'(\alpha(a)), \qquad K : \prod_{a : A} \gamma(g(a)) = g'(\alpha(a)). $$
Hai đồng luân này nói rằng hai hình vuông của biểu đồ giao hoán, sai khác các đường.

::: proposition prop:hits-pushout-equivalence (Các span tương đương có các đối tích thớ tương đương) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $(\alpha, \beta, \gamma, H, K)$ là một tương đương giữa hai span của $\mathcal{U}_i$. Khi đó có một tương đương $B \sqcup^A_{f, g} C \simeq B' \sqcup^{A'}_{f', g'} C'$. Chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

::: proof
Ta cố định span thứ nhất và chứng minh phát biểu cho mọi span thứ hai, nhờ ba lần quy nạp tương đương và hai lần quy nạp trên các đồng luân.

Gọi $M(A', \alpha)$ là kiểu của các hàm nhận $B', \beta, C', \gamma, f', g', H, K$ như trên và cho một tương đương giữa hai đối tích thớ. Đó là một kiểu của $\mathcal{U}_{i+1}$, vì nó lượng hóa trên $B', C' : \mathcal{U}_i$. Theo @thm:uafe-equivalence-induction cho $A : \mathcal{U}_i$, với động cơ $M$ trong $\mathcal{U}_{i+1}$, chỉ cần đưa ra một phần tử của $M(A, \mathrm{id}_A)$. Cũng như vậy, quy nạp tương đương theo $\beta$ rồi theo $\gamma$ đưa bài toán về trường hợp $\beta := \mathrm{id}_B$ và $\gamma := \mathrm{id}_C$. Mỗi lần dùng đều cần tiên đề cho $\mathcal{U}_i$.

Bây giờ $\mathrm{id}_B(f(a)) \equiv f(a)$ và $f'(\mathrm{id}_A(a)) \equiv f'(a)$. Vậy $H$ là một đồng luân $f \sim f'$ giữa hai ánh xạ $A \to B$, và $K$ là một đồng luân $g \sim g'$. Kiểu $\sum_{f' : A \to B} (f \sim f')$ co rút được theo phần 2 của @lem:hits-contract-base, với tâm $(f, \lambda a.\, \mathrm{refl})$. Vậy phát biểu 3 của @thm:eqvt-fundamental-identity cho ta phép quy nạp trên cặp $(f', H)$: chỉ cần xét $f' :\equiv f$ và $H :\equiv \lambda a.\, \mathrm{refl}$. Với $(g', K)$ cũng vậy. Trong trường hợp cuối cùng này, hai span là một, và ánh xạ đồng nhất của $B \sqcup^A_{f, g} C$ là tương đương cần tìm.
:::

Chứng minh này cho một tương đương, nhưng ta chỉ biết các giá trị của nó sai khác các đường. Khi công thức là quan trọng, ta cho ánh xạ bằng đệ quy, như trong @sec:hits-join-spheres.

## Bộ đối cân bằng

Cho $f, g : E \to A$. Bộ đối cân bằng của chúng thêm vào $A$ một đường từ $f(e)$ tới $g(e)$ với mỗi $e : E$. Nó là một đối tích thớ. Gọi $[f, g] : E + E \to A$ là ánh xạ với $[f, g](\mathrm{inl}(e)) := f(e)$ và $[f, g](\mathrm{inr}(e)) := g(e)$, và gọi $\nabla : E + E \to E$ là ánh xạ gập (fold map), với $\nabla(\mathrm{inl}(e)) := e$ và $\nabla(\mathrm{inr}(e)) := e$.

::: definition def:hits-coequalizer (Bộ đối cân bằng) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Bộ đối cân bằng của $f, g : E \to A$ là đối tích thớ của span
$$ A \xleftarrow{[f, g]} E + E \xrightarrow{\nabla} E. $$
Ta viết nó là $\mathrm{coeq}(f, g)$, đặt $\iota := \mathrm{inl} : A \to \mathrm{coeq}(f, g)$, và đặt $\kappa(e) := \mathrm{glue}(\mathrm{inl}(e)) \bullet \mathrm{glue}(\mathrm{inr}(e))^{-1}$, một đường $\iota(f(e)) = \iota(g(e))$.
:::

::: proposition prop:hits-coequalizer-universal (Các ánh xạ đi ra từ một bộ đối cân bằng) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Với $Y : \mathcal{U}_j$, ánh xạ $t \mapsto (t \circ \iota, \lambda e.\, \mathrm{ap}_t(\kappa(e)))$ là một tương đương
$$ (\mathrm{coeq}(f, g) \to Y) \ \simeq \ \sum_{h : A \to Y} \prod_{e : E} \bigl( h(f(e)) = h(g(e)) \bigr). $$
:::

::: proof
Gọi ánh xạ này là $\chi$ và vế phải là $D_0(Y)$. Định nghĩa $\rho : D_0(Y) \to \mathrm{cocone}(Y)$ bởi $\rho(h, w) := (h, h \circ g, G_w)$, trong đó $G_w(\mathrm{inl}(e)) := w(e)$ và $G_w(\mathrm{inr}(e)) := \mathrm{refl}_{h(g(e))}$. Ta chứng minh rằng $\rho$ là một tương đương và $\rho \circ \chi$ đồng luân với ánh xạ $\varphi$ của phần 2 của @thm:hits-pushout-universal. Khi đó @lem:eqvt-homotopic-equivalence và @prop:eqvt-two-of-three cho thấy $\chi$ là một tương đương.

Trước hết là $\rho$. Theo @cor:uafe-universal-dependent, một họ đường trên $E + E$ là một cặp gồm hai họ trên $E$. Vậy $\mathrm{cocone}(Y)$ tương đương với kiểu của các bộ $(h, k, w, v)$ với $w : \prod_e (h(f(e)) = k(e))$ và $v : \prod_e (h(g(e)) = k(e))$. Qua tương đương này, $\rho(h, w)$ được đưa tới $(h, h \circ g, w, \lambda e.\, \mathrm{refl})$. Với $h$ cố định, các cặp $(k, v)$ tạo thành một kiểu co rút được với tâm $(h \circ g, \lambda e.\, \mathrm{refl})$, theo phần 2 của @lem:hits-contract-base. Vậy phần 1 của bổ đề đó nói rằng việc chèn tâm này là một tương đương, và cùng với @thm:eqvt-total trên $h$, ánh xạ $\rho$ là một tương đương.

Tiếp theo là đồng luân. Cho $t : \mathrm{coeq}(f, g) \to Y$. Ta so sánh $\rho(\chi(t)) = (t \circ \iota, t \circ \iota \circ g, G)$ với $\varphi(t) = (t \circ \iota, t \circ \mathrm{inr}, \lambda z.\, \mathrm{ap}_t(\mathrm{glue}(z)))$ nhờ @prop:hits-cocone-paths. Lấy $H(a) := \mathrm{refl}$ và $K(e) := \mathrm{ap}_t(\mathrm{glue}(\mathrm{inr}(e)))$. Tại $z \equiv \mathrm{inr}(e)$, hình vuông đòi hỏi $\mathrm{refl} \bullet K(e) = \mathrm{refl} \bullet K(e)$, và $\mathrm{refl}$ là một đường như thế. Tại $z \equiv \mathrm{inl}(e)$, hình vuông đòi hỏi
$$ \mathrm{ap}_t(\kappa(e)) \bullet \mathrm{ap}_t(\mathrm{glue}(\mathrm{inr}(e))) = \mathrm{refl} \bullet \mathrm{ap}_t(\mathrm{glue}(\mathrm{inl}(e))). $$
Các phần 1 và 2 của @prop:pths-ap-laws, luật nghịch đảo và $\mathrm{lu}$ cho đường này.
:::

Vậy một ánh xạ đi ra từ $\mathrm{coeq}(f, g)$ là một ánh xạ $h$ đi ra từ $A$ cùng với một đường $h(f(e)) = h(g(e))$ với mỗi $e$. @sec:hits-flattening dùng bộ đối cân bằng của $\mathrm{id}_X$ và một tương đương $X \simeq X$.

::: corollary cor:hits-coequalizer-induction (Quy nạp trên một bộ đối cân bằng) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $P : \mathrm{coeq}(f, g) \to \mathcal{U}_j$, cho $b : \prod_{a : A} P(\iota(a))$, và cho $\ell(e) : b(f(e)) =^P_{\kappa(e)} b(g(e))$ với mỗi $e : E$. Khi đó có một lát cắt $s$ của $P$ với $s(\iota(a)) \equiv b(a)$.
:::

::: proof
Với $e : E$, viết $p := \mathrm{glue}(\mathrm{inl}(e))$ và $q := \mathrm{glue}(\mathrm{inr}(e))$. Khi đó $p : \iota(f(e)) = \mathrm{inr}(e)$, $q : \iota(g(e)) = \mathrm{inr}(e)$ và $\kappa(e) \equiv p \bullet q^{-1}$. Ta dùng quy nạp trên đối tích thớ. Trên $\mathrm{inl}(a)$ ta lấy $b(a)$, và trên $\mathrm{inr}(e)$ ta lấy $\mathrm{transport}^P(q, b(g(e)))$. Ta cho họ đường trên $E + E$ theo từng trường hợp. Ở phía trên $q$, ta cần một đường $\mathrm{transport}^P(q, b(g(e))) = \mathrm{transport}^P(q, b(g(e)))$, và ta lấy $\mathrm{refl}$.

Ở phía trên $p$, ta cần một đường $\mathrm{transport}^P(p, b(f(e))) = \mathrm{transport}^P(q, b(g(e)))$. Các luật grupoit cho một đường $p = \kappa(e) \bullet q$, vì $p \bullet q^{-1} \bullet q = p$. Áp dụng $\mathrm{ap}$ của hàm $r \mapsto \mathrm{transport}^P(r, b(f(e)))$ cho đường này. Ta được một đường từ vế trái tới $\mathrm{transport}^P(\kappa(e) \bullet q, b(f(e)))$. Phần 1 của @prop:pths-transport-laws nối hạng thức này với $\mathrm{transport}^P(q, \mathrm{transport}^P(\kappa(e), b(f(e))))$. Cuối cùng, $\mathrm{ap}$ của $\mathrm{transport}^P(q, -)$ trên $\ell(e)$ cho một đường tới vế phải. Lát cắt $s$ có được từ phép quy nạp đưa $\iota(a) \equiv \mathrm{inl}(a)$ tới $b(a)$ theo phán đoán.
:::

::: check chk:hits-pushouts

1. Hãy viết kiểu của các đối nón cho span $\mathbf{1} \leftarrow A \rightarrow \mathbf{1}$, và rút gọn nó nhờ @prop:uafe-universal.
2. Trong @prop:hits-cocone-paths, vì sao hình vuông là $G(a) \bullet K(g(a)) = H(f(a)) \bullet G'(a)$, chứ không phải $G(a) = G'(a)$?
3. Đặt $E := \mathbf{1}$ và cho $f, g : \mathbf{1} \to A$ chọn các điểm $a_1$ và $a_2$. Một ánh xạ đi ra từ $\mathrm{coeq}(f, g)$ gồm những gì?
:::
