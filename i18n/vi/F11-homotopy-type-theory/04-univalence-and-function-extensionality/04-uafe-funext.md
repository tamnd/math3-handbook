---
title: "Tính ngoại diên của hàm"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/04-uafe-funext.md
source_hash: "879efbdd"
translator: agent
reviewed_by: ""
---

Hai hàm có cùng giá trị tại mỗi điểm thì bằng nhau. Trong lý thuyết tập hợp, điều này có ngay, vì một hàm là tập hợp các cặp của nó. Trong lý thuyết kiểu của Chương 1, đây không phải là một quy tắc: một đường $f = g$ cho một đồng luân $f \sim g$, nhưng không quy tắc nào đi ngược lại. Mục này suy ra chiều ngược lại từ tính đơn trị. F7 đã phát biểu kết quả mà không chứng minh (@thm:idty-ua-funext), và các Chương 1 đến 3 chỉ dùng nó như một giả thiết được nêu tên.

## Các chứng minh được dùng những gì

Ta không được giả thiết điều mà ta muốn chứng minh. Mọi kết quả cho đến hết @thm:uafe-funext đều được chứng minh từ những điều sau đây, và không dùng gì khác:

- từ Chương 1: các kiểu và các quy tắc của chương đó, với các quy tắc phán đoán β và η cho hàm, @thm:mltt-based-induction, @prop:mltt-sigma-eta, @prop:mltt-true-false và ánh xạ chọn @thm:mltt-choice-map;
- từ F7: kiểu đồng nhất với J, phép vận chuyển và $\mathrm{ap}$, các luật grupoit (@thm:idty-groupoid), các tương đương của @def:idty-equivalence và ánh xạ $\mathrm{idtoeqv}$ của @def:idty-univalence;
- từ Chương 2, với các chứng minh bằng quy nạp đường: các đồng luân (@def:pths-homotopy), các không gian vòng (@def:pths-loops), các luật của $\mathrm{ap}$ (@prop:pths-ap-laws) và các luật của phép vận chuyển (@prop:pths-transport-laws);
- cũng từ Chương 2: các luật grupoit của @sec:pths-concatenation và tính tự nhiên (@prop:pths-naturality, @cor:pths-homotopy-id);
- từ Chương 3: @lem:eqvt-biinv-inverse, @prop:eqvt-singleton, @prop:eqvt-retract-contractible, @thm:eqvt-adjointify, @thm:eqvt-contractible-fibres, @thm:eqvt-total và @thm:eqvt-fundamental-identity, cùng với @lem:eqvt-fibre-paths, @lem:eqvt-fibres-agree và @lem:eqvt-homotopic-equivalence mà các chứng minh của chúng trích dẫn;
- tiên đề và @thm:uafe-equivalence-induction của chương này.

Không điều nào trong số này cần tính ngoại diên của hàm. Những kết quả của các Chương 1 đến 3 cần đến nó thì nêu nó thành một giả thiết (@sec:mltt-axioms), còn các kết quả trong danh sách thì không. Quy nạp tương đương chỉ dùng tiên đề và các Chương 1 đến 3. Các ví dụ của @sec:uafe-univalence còn dùng phép đổi chỗ của @ex:eqvt-swap và hợp thành của @prop:eqvt-two-of-three, và hai kết quả này không cần gì thêm. Ở chỗ nào một chứng minh dưới đây cần một đường giữa các hàm, nó lấy đường đó từ quy tắc η hoặc từ $\mathrm{refl}$, không bao giờ từ một đồng luân.

Cho $A : \mathcal{U}_i$ và $P : A \to \mathcal{U}_j$. Khi đó $\prod_{x : A} P(x)$ và $\sum_{x : A} P(x)$ là các kiểu của $\mathcal{U}_m$ với $m := \max(i, j)$, nhờ tính tích lũy (@sec:mltt-universes). Ta dùng tính đơn trị cho $\mathcal{U}_m$, và nói rõ điều đó ở mỗi bước. Với $f, g : \prod_{x : A} P(x)$, @def:pths-homotopy biến một đường thành một đồng luân. Ta đặt tên cho ánh xạ này:

$$ \mathrm{happly} : (f = g) \to (f \sim g), \qquad \mathrm{happly}(h) := \lambda x.\, \mathrm{ap}_{\mathrm{ev}_x}(h), $$

với $\mathrm{ev}_x(k) := k(x)$. Vì $\mathrm{ap}$ tính được trên $\mathrm{refl}$, ta có $\mathrm{happly}(\mathrm{refl}_f) \equiv \lambda x.\, \mathrm{refl}_{f(x)}$.

## Hợp thành với một tương đương

::: lemma lem:uafe-postcompose (Hợp thành với một tương đương áp dụng sau) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Cho $A, B : \mathcal{U}_i$, $X : \mathcal{U}_j$ và $e : A \simeq B$. Khi đó ánh xạ
$$ e \circ - : (X \to A) \to (X \to B), \qquad h \mapsto \lambda x.\, e(h(x)), $$
là một tương đương. Chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

::: proof
Ta dùng @thm:uafe-equivalence-induction cho cặp $(B, e)$, với họ $P(B, e) := \mathrm{biinv}(e \circ -)$. Họ này nằm trong $\mathcal{U}_{\max(i, j)}$, và định lý cho phép dùng một họ trong một vũ trụ bất kỳ. Vậy ta cần một phần tử của $P(A, \mathrm{id}_A)$. Ở đây $\mathrm{id}_A(h(x)) \equiv (\lambda y.\, y)(h(x)) \equiv h(x)$ theo β, và $\lambda x.\, h(x) \equiv h$ theo η. Do đó $\mathrm{id}_A \circ - \equiv \lambda h.\, h$, và
$$ \bigl((\lambda h.\, h, \lambda h.\, \mathrm{refl}_h), (\lambda h.\, h, \lambda h.\, \mathrm{refl}_h)\bigr) : \mathrm{biinv}(\mathrm{id}_A \circ -) $$
là phần tử ta cần. Các đồng luân của nó là các đường $\mathrm{refl}_h$, nên không có đường nào giữa các hàm được giả thiết.
:::

## Tích của các kiểu co rút được

::: theorem thm:uafe-weak-funext (Tính ngoại diên yếu của hàm) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Cho $A : \mathcal{U}_i$ và $P : A \to \mathcal{U}_j$, và giả sử mỗi $P(x)$ co rút được. Khi đó $\prod_{x : A} P(x)$ co rút được.
:::

Phát biểu này là **tính ngoại diên yếu của hàm**. Tích của các kiểu một điểm cũng chỉ có một điểm. Kế hoạch của chứng minh có bốn dòng.

1. Phép chiếu $\mathrm{pr}_1 : \sum_{x : A} P(x) \to A$ là một tương đương.
2. Vậy ánh xạ $\alpha : (A \to \sum_{x : A} P(x)) \to (A \to A)$, tức là hợp thành với phép chiếu này áp dụng sau, là một tương đương.
3. Vậy thớ của $\alpha$ trên $\mathrm{id}_A$ co rút được.
4. Tích $\prod_{x : A} P(x)$ là một cái co rút của thớ này, nên nó co rút được.

::: proof
Gọi $(c_x, k_x)$ là tâm và phép co rút đã cho của $P(x)$, với $k_x(u) : c_x = u$. Viết $\Sigma P := \sum_{x : A} P(x)$.

Dòng 1. Đặt $s(x) := (x, c_x)$. Khi đó $\mathrm{pr}_1(s(x)) \equiv x$ theo quy tắc tính của $\mathrm{pr}_1$, nên $x \mapsto \mathrm{refl}_x$ là một đồng luân $\mathrm{pr}_1 \circ s \sim \mathrm{id}_A$. Với đồng luân kia, ta dùng quy nạp Σ: tại $(x, u)$ ta cần $s(\mathrm{pr}_1(x, u)) \equiv (x, c_x) = (x, u)$, và $\mathrm{ap}_{v \mapsto (x, v)}(k_x(u))$ là một đường như thế. Phần 2 của @lem:eqvt-biinv-inverse cho một phần tử của $\mathrm{biinv}(\mathrm{pr}_1)$.

Dòng 2. Cả $\Sigma P$ và $A$ đều là các kiểu của $\mathcal{U}_m$. @lem:uafe-postcompose, với $X := A$ và với tiên đề cho $\mathcal{U}_m$, chỉ ra rằng $\alpha := \mathrm{pr}_1 \circ -$ là một tương đương. Ở đây $\alpha(g) \equiv \lambda x.\, \mathrm{pr}_1(g(x))$.

Dòng 3. Phần 1 của @lem:eqvt-biinv-inverse cho một nghịch đảo của $\alpha$ kèm hai đồng luân. @thm:eqvt-adjointify biến nó thành dữ liệu nửa liên hợp, và phần 1 của @thm:eqvt-contractible-fibres chỉ ra rằng mỗi thớ của $\alpha$ co rút được. Nói riêng,
$$ F := \mathrm{fib}_\alpha(\mathrm{id}_A) \equiv \sum_{g : A \to \Sigma P} \bigl(\alpha(g) = \mathrm{id}_A\bigr) $$
co rút được.

Dòng 4. Định nghĩa $\varphi : \prod_{x : A} P(x) \to F$ là $\varphi(f) := (\lambda x.\, (x, f(x)), \mathrm{refl}_{\mathrm{id}_A})$. Định nghĩa này có kiểu đúng, vì $\alpha(\lambda x.\, (x, f(x))) \equiv \lambda x.\, \mathrm{pr}_1((x, f(x))) \equiv \lambda x.\, x \equiv \mathrm{id}_A$ theo β và quy tắc của $\mathrm{pr}_1$. Định nghĩa $\psi : F \to \prod_{x : A} P(x)$ là
$$ \psi(g, p) := \lambda x.\, \mathrm{transport}^P\bigl(\mathrm{happly}(p)(x), \mathrm{pr}_2(g(x))\bigr). $$
Định nghĩa này có kiểu đúng: $\mathrm{happly}(p)(x) : \mathrm{pr}_1(g(x)) = x$ theo β, và $\mathrm{pr}_2(g(x)) : P(\mathrm{pr}_1(g(x)))$. Bây giờ ta tính $\psi(\varphi(f))$. Trước hết $\mathrm{happly}(\mathrm{refl}_{\mathrm{id}_A})(x) \equiv \mathrm{refl}_x$, vì $\mathrm{ap}$ tính được trên $\mathrm{refl}$. Tiếp theo $\mathrm{pr}_2((x, f(x))) \equiv f(x)$, và phép vận chuyển dọc theo $\mathrm{refl}_x$ tính được. Vậy $\psi(\varphi(f)) \equiv \lambda x.\, f(x) \equiv f$ theo η, và $\mathrm{refl}_f$ là một đường $\psi(\varphi(f)) = f$. Do đó $\prod_{x : A} P(x)$ là một cái co rút của $F$, với lát cắt $\varphi$ và phép rút $\psi$. Theo @prop:eqvt-retract-contractible, tích này co rút được.
:::

Chứng minh không lần nào so sánh hai hàm theo các giá trị của chúng. Các đường giữa các hàm mà chứng minh dựng nên đều là $\mathrm{refl}$, và các phán đoán β và η làm phần còn lại. @fig:uafe-funext cho thấy cái co rút của dòng 4.

::: figure fig:uafe-funext {fig=f11-uafe-funext width=0.85}
Cái co rút trong chứng minh của @thm:uafe-weak-funext. Một hàm phụ thuộc $f$ đi tới đồ thị $x \mapsto (x, f(x))$ của nó, và đồ thị này nằm trên ánh xạ đồng nhất của $A$. Một điểm $(g, p)$ của thớ đi ngược lại nhờ phép vận chuyển các thành phần thứ hai dọc theo các đường $\mathrm{pr}_1(g(x)) = x$. Hợp thành đi từ tích tới chính nó là ánh xạ đồng nhất theo phép tính.
:::

## Tính ngoại diên của hàm

::: theorem thm:uafe-funext (Tính ngoại diên của hàm) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Cho $A : \mathcal{U}_i$, $P : A \to \mathcal{U}_j$ và $f, g : \prod_{x : A} P(x)$. Khi đó $\mathrm{happly} : (f = g) \to (f \sim g)$ là một tương đương. Chứng minh dùng tiên đề cho $\mathcal{U}_{\max(i, j)}$.
:::

Kế hoạch: cố định $f$ và để $g$ thay đổi. Các ánh xạ $\mathrm{happly}$ tạo thành một họ trên $g$, và họ này đưa $\mathrm{refl}_f$ tới $\lambda x.\, \mathrm{refl}_{f(x)}$. Theo định lý cơ bản, chỉ cần chỉ ra rằng kiểu của mọi cặp $(g, H)$ với $H : f \sim g$ co rút được. Ánh xạ chọn biến kiểu này thành một tích của các kiểu một điểm có gốc.

::: proof
Ta làm việc trong $\mathcal{U}_m$, $m := \max(i, j)$, và áp dụng các kết quả của Chương 3 với $\mathcal{U}_m$ làm vũ trụ của chúng. Kiểu đáy là $\prod_{x : A} P(x)$ với điểm $f$, và họ là $B(g) := f \sim g$ với $b := \lambda x.\, \mathrm{refl}_{f(x)}$. Họ các ánh xạ $\mathrm{happly}$ đưa $\mathrm{refl}_f$ tới $b$ theo phán đoán, nên $\mathrm{refl}_b$ là đường mà định lý đòi hỏi. Theo chiều từ phát biểu 2 suy ra phát biểu 1 của @thm:eqvt-fundamental-identity, chỉ cần chứng minh rằng
$$ T := \sum_{g : \prod_{x : A} P(x)} \prod_{x : A} \bigl(f(x) = g(x)\bigr) $$
co rút được. Áp dụng @thm:mltt-choice-map với $B(x) := P(x)$ và $R(x, u) := (f(x) = u)$. Định lý này cho các ánh xạ
$$ \mathrm{back} : T \to \prod_{x : A} \sum_{u : P(x)} \bigl(f(x) = u\bigr), \qquad \mathrm{ac} : \prod_{x : A} \sum_{u : P(x)} \bigl(f(x) = u\bigr) \to T, $$
và một đường $\mathrm{ac}(\mathrm{back}(w)) = w$ với mỗi $w : T$. Vậy $T$ là một cái co rút của tích, với lát cắt $\mathrm{back}$ và phép rút $\mathrm{ac}$. Mỗi nhân tử $\sum_{u : P(x)} (f(x) = u)$ là $\mathrm{singl}(f(x))$, co rút được theo @prop:eqvt-singleton và nằm trong $\mathcal{U}_j$. Theo @thm:uafe-weak-funext, với tiên đề cho $\mathcal{U}_m$, tích co rút được. Theo @prop:eqvt-retract-contractible, $T$ co rút được.
:::

Chứng minh chỉ dùng một nửa của ánh xạ chọn, nửa có sẵn một đường, tức là $\mathrm{ac}(\mathrm{back}(w)) = w$. Trước định lý này, nửa kia chỉ cho một đồng luân, và @sec:uafe-universal biến đồng luân đó thành một đường.

Nghịch đảo của $\mathrm{happly}$ do phần 1 của @lem:eqvt-biinv-inverse đưa ra được gọi là
$$ \mathrm{funext} : (f \sim g) \to (f = g), $$
với các đường $\mathrm{happly}(\mathrm{funext}(H)) = H$ và $\mathrm{funext}(\mathrm{happly}(h)) = h$. Vậy giả thiết được nêu tên của các Chương 1 đến 3 nay đã được chứng minh. Nói riêng, phần 3 của @prop:eqvt-type-formers cho một tương đương.

::: corollary cor:uafe-precompose (Hợp thành với một tương đương áp dụng trước) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $e : A \to A'$ là một tương đương và $B : A' \to \mathcal{U}$. Khi đó $\Phi(s) := s \circ e$ là một tương đương từ $\prod_{y : A'} B(y)$ tới $\prod_{x : A} B(e(x))$.
:::

::: proof
@lem:eqvt-biinv-inverse và @thm:eqvt-adjointify cho dữ liệu nửa liên hợp của $e$. Phần 3 của @prop:eqvt-type-formers cho $\Psi$ và, tại mỗi điểm, các đường $\Psi(\Phi(s))(y) = s(y)$ và $\Phi(\Psi(t))(x) = t(x)$. @thm:uafe-funext biến chúng thành các đường $\Psi(\Phi(s)) = s$ và $\Phi(\Psi(t)) = t$. Vậy $\Psi$ là một nghịch đảo kèm hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(\Phi)$.
:::

Cùng phương pháp đó thay đổi họ bên trong một tích, theo từng thớ.

::: corollary cor:uafe-pi-fibrewise (Một tích của các tương đương) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $P, Q : A \to \mathcal{U}$, và cho $e_x : P(x) \simeq Q(x)$ với mỗi $x : A$. Khi đó $\Phi(f) := \lambda x.\, e_x(f(x))$ là một tương đương từ $\prod_{x : A} P(x)$ tới $\prod_{x : A} Q(x)$.
:::

::: proof
Với mỗi $x$, phần 1 của @lem:eqvt-biinv-inverse cho một nghịch đảo $(g_x, \eta_x, \varepsilon_x)$ của $e_x$ kèm hai đồng luân. Đặt $\Psi(k) := \lambda x.\, g_x(k(x))$. Với $f : \prod_{x : A} P(x)$ và $x : A$, ta có $\Psi(\Phi(f))(x) \equiv g_x(e_x(f(x)))$ theo β, và $\eta_x(f(x))$ là một đường từ đó tới $f(x)$. Tương tự, $\Phi(\Psi(k))(x) \equiv e_x(g_x(k(x)))$, và $\varepsilon_x(k(x))$ là một đường tới $k(x)$. @thm:uafe-funext biến cả hai họ đường tại mỗi điểm này thành các đường $\Psi(\Phi(f)) = f$ và $\Phi(\Psi(k)) = k$. Phần 2 của @lem:eqvt-biinv-inverse kết thúc chứng minh.
:::

::: example ex:uafe-double (Hai chương trình nhân đôi)
Định nghĩa phép nhân trên $\mathbb{N}$ bằng đệ quy theo đối số thứ hai, $m \cdot 0 := 0$ và $m \cdot \mathrm{succ}(n) := m \cdot n + m$, và đặt $2 := \mathrm{succ}(\mathrm{succ}(0))$. Cho $d(n) := n + n$ và $t(n) := 2 \cdot n$. Các quy tắc không tính $\lambda n.\, n + n$ thành $\lambda n.\, 2 \cdot n$, vì cả hai thân hàm đều chờ biến $n$. Ta dùng quy nạp theo $n$ để dựng $H : d \sim t$.

Trước hết là một bổ đề, $L(m, n) : \mathrm{succ}(m) + n = \mathrm{succ}(m + n)$, được dựng bằng quy nạp theo $n$. Tại $0$, cả hai vế đều được tính thành $\mathrm{succ}(m)$, và $L(m, 0) := \mathrm{refl}$. Tại $\mathrm{succ}(n)$, vế trái được tính thành $\mathrm{succ}(\mathrm{succ}(m) + n)$ và vế phải thành $\mathrm{succ}(\mathrm{succ}(m + n))$, và $L(m, \mathrm{succ}(n)) := \mathrm{ap}_{\mathrm{succ}}(L(m, n))$.

Bây giờ $d(0) \equiv 0 \equiv t(0)$, và $H(0) := \mathrm{refl}_0$. Phép cộng tính theo đối số thứ hai của nó, nên
$$ t(\mathrm{succ}(n)) \equiv 2 \cdot n + 2 \equiv \mathrm{succ}(\mathrm{succ}(2 \cdot n)), \qquad d(\mathrm{succ}(n)) \equiv \mathrm{succ}(\mathrm{succ}(n) + n). $$
Đặt $H(\mathrm{succ}(n)) := \mathrm{ap}_{\mathrm{succ}}(L(n, n)) \bullet \mathrm{ap}_{\mathrm{succ} \circ \mathrm{succ}}(H(n))$. Đường thứ nhất đi tới $\mathrm{succ}(\mathrm{succ}(n + n))$, và đường thứ hai đi tiếp tới $\mathrm{succ}(\mathrm{succ}(2 \cdot n))$. Vậy $\mathrm{funext}(H) : d = t$. Trước mục này, ta chỉ có các đường $H(n)$ tại từng điểm.
:::

::: check chk:uafe-funext

1. Trong dòng 4 của chứng minh của @thm:uafe-weak-funext, những quy tắc nào làm cho $\psi(\varphi(f)) \equiv f$ là một phán đoán?
2. Vì sao chứng minh của @lem:uafe-postcompose không cần một đường giữa các hàm?
3. Cho $A : \mathcal{U}_0$ và $P : A \to \mathcal{U}_2$. @thm:uafe-funext dùng tiên đề của vũ trụ nào cho các hàm trong $\prod_{x : A} P(x)$?
:::
