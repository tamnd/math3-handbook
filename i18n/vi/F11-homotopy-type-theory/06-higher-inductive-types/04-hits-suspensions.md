---
title: "Phép treo và mặt cầu"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/04-hits-suspensions.md
source_hash: "f7f04357"
translator: agent
reviewed_by: ""
---

Phép treo của một kiểu có hai cực và, với mỗi điểm của kiểu đó, một kinh tuyến từ cực bắc tới cực nam. Đó là đối tích thớ của hai bản sao của $\mathbf{1}$ dọc theo kiểu đó. Lấy phép treo nhiều lần, bắt đầu từ $\mathbf{2}$, ta được các mặt cầu. Mục này chứng minh rằng phép treo của $\mathbf{2}$ là đường tròn, và rằng các ánh xạ bảo toàn điểm gốc đi ra từ một phép treo chính là các ánh xạ bảo toàn điểm gốc đi vào một không gian vòng.

## Phép treo

::: definition def:hits-suspension (Phép treo) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $A : \mathcal{U}_i$. **Phép treo** của $A$ là đối tích thớ $\Sigma A := \mathbf{1} \sqcup^A \mathbf{1}$ của span $\mathbf{1} \leftarrow A \rightarrow \mathbf{1}$, một kiểu của $\mathcal{U}_i$. Hai cực của nó là $\mathrm{N} := \mathrm{inl}(\star)$ và $\mathrm{S} := \mathrm{inr}(\star)$, và các kinh tuyến của nó là các đường $\mathrm{merid}(a) := \mathrm{glue}(a) : \mathrm{N} = \mathrm{S}$. Ta lấy $\mathrm{N}$ làm điểm gốc của $\Sigma A$.
:::

Từ đây dấu $\Sigma$ có hai cách dùng. Phép treo $\Sigma A$ không có biến sau dấu này. Một kiểu các cặp luôn có biến của nó, như trong $\Sigma(x : A)\, B(x)$ hoặc $\sum_{x : A} B(x)$. Trong một công thức có cả hai cách dùng, ta đặt kiểu các cặp trong ngoặc. @fig:hits-suspension vẽ một phép treo.

::: figure fig:hits-suspension {fig=f11-hits-suspension width=0.7}
Phép treo của một kiểu $A$ với ba điểm được đánh dấu $a_1$, $a_2$ và $a_3$. Cực bắc $\mathrm{N}$ ở trên cùng và cực nam $\mathrm{S}$ ở dưới cùng. Mỗi điểm $a_k$ cho một kinh tuyến $\mathrm{merid}(a_k)$ từ $\mathrm{N}$ tới $\mathrm{S}$. Hai kinh tuyến $\mathrm{merid}(a_1)$ và $\mathrm{merid}(a_2)$ tạo thành vòng $\mathrm{merid}(a_1) \bullet \mathrm{merid}(a_2)^{-1}$ tại $\mathrm{N}$.
:::

::: proposition prop:hits-suspension-maps (Các ánh xạ đi ra từ một phép treo) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $A : \mathcal{U}_i$, $P : \Sigma A \to \mathcal{U}_j$ và $Y : \mathcal{U}_j$.

1. Ánh xạ $s \mapsto (s(\mathrm{N}), s(\mathrm{S}), \lambda a.\, \mathrm{apd}_s(\mathrm{merid}(a)))$ là một tương đương
$$ \prod_{x : \Sigma A} P(x) \ \simeq \ \sum_{n : P(\mathrm{N})} \sum_{s : P(\mathrm{S})} \prod_{a : A} \bigl( n =^P_{\mathrm{merid}(a)} s \bigr). $$
2. Ánh xạ $t \mapsto (t(\mathrm{N}), t(\mathrm{S}), \lambda a.\, \mathrm{ap}_t(\mathrm{merid}(a)))$ là một tương đương
$$ (\Sigma A \to Y) \ \simeq \ \sum_{n : Y} \sum_{s : Y} \bigl( A \to (n = s) \bigr). $$

Cả hai phần dùng tính ngoại diên của hàm, có được từ tiên đề cho $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Phần 2. Theo phần 2 của @thm:hits-pushout-universal, ánh xạ $t \mapsto (t \circ \mathrm{inl}, t \circ \mathrm{inr}, \lambda a.\, \mathrm{ap}_t(\mathrm{merid}(a)))$ là một tương đương tới $\mathrm{cocone}(Y)$. Theo phần 2 của @prop:uafe-universal, các ánh xạ $\mathbf{1} \to Y$ là các điểm của $Y$, qua $h \mapsto h(\star)$. Họ của thành phần thứ ba phụ thuộc vào $h$ và $k$ chỉ qua $h(\star)$ và $k(\star)$, vì $A \to \mathbf{1}$ là ánh xạ hằng. Vậy phần 1 của @prop:eqvt-type-formers, dùng cho $h$ rồi cho $k$ với dữ liệu nửa liên hợp của @thm:eqvt-adjointify, biến $\mathrm{cocone}(Y)$ thành kiểu ở vế phải. Hợp thành chính là ánh xạ trong phát biểu.

Phần 1 được chứng minh theo cách đó, với phần 1 của @thm:hits-pushout-universal, và với @cor:uafe-universal-dependent cho các lát cắt trên $\mathbf{1}$.
:::

::: example ex:hits-suspension-small (Phép treo của 0 và của 1)
Với $A := \mathbf{0}$, phép treo có hai cực và không có kinh tuyến nào. Một ánh xạ đi ra từ $\Sigma \mathbf{0}$ là một cặp điểm, vì $\mathbf{0} \to (n = s)$ co rút được. Vậy các ánh xạ đi ra từ $\Sigma \mathbf{0}$ cũng là các ánh xạ đi ra từ $\mathbf{2}$, và @exr:hits-suspension-small chứng minh $\Sigma \mathbf{0} \simeq \mathbf{2}$. Với $A := \mathbf{1}$, có một kinh tuyến, và một ánh xạ đi ra là một đường $n = s$ cùng với hai đầu của nó. @exr:hits-suspension-small chứng minh rằng $\Sigma \mathbf{1}$ co rút được.
:::

## Đường tròn là một phép treo

::: theorem thm:hits-circle-suspension (Đường tròn là phép treo của 2) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Có một tương đương $\varphi : S^1 \simeq \Sigma \mathbf{2}$ với $\varphi(\mathrm{base}) \equiv \mathrm{N}$ và một đường $\mathrm{ap}_\varphi(\mathrm{loop}) = \mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1}$. Chứng minh không dùng tiên đề nào.
:::

::: proof
Đặt $\varphi := \mathrm{rec}_{S^1}(\mathrm{N}, \mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1})$, theo @lem:hits-circle-rec. Ánh xạ này đưa $\mathrm{base}$ tới $\mathrm{N}$, và đưa $\mathrm{loop}$ tới vòng $\mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1}$, sai khác đường $\beta'_{S^1}$. Định nghĩa $\psi : \Sigma \mathbf{2} \to S^1$ nhờ đệ quy trên đối tích thớ, với $\mathrm{N} \mapsto \mathrm{base}$, $\mathrm{S} \mapsto \mathrm{base}$ và các đường $m(0_{\mathbf{2}}) := \mathrm{loop}$ và $m(1_{\mathbf{2}}) := \mathrm{refl}_{\mathrm{base}}$. Vậy $\mathrm{ap}_\psi(\mathrm{merid}(t)) = m(t)$ nhờ đường $\beta'_{\sqcup}(t)$. Ta đưa ra hai đồng luân.

Thứ nhất, $\psi(\varphi(x)) = x$, nhờ quy nạp trên đường tròn trong họ $x \mapsto \psi(\varphi(x)) = x$. Ở phía trên $\mathrm{base}$, cả hai vế là $\mathrm{base}$, và ta lấy $\mathrm{refl}$. Ở phía trên $\mathrm{loop}$, ta cần $\mathrm{transport}(\mathrm{loop}, \mathrm{refl}) = \mathrm{refl}$. Theo phần 1 của @thm:pths-transport-paths, vế trái bằng $\mathrm{ap}_{\psi \circ \varphi}(\mathrm{loop})^{-1} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{loop})$. Các phần 3, 1 và 2 của @prop:pths-ap-laws, cùng với $\beta'_{S^1}$ và $\beta'_{\sqcup}$, cho các đường
$$ \mathrm{ap}_{\psi \circ \varphi}(\mathrm{loop}) = \mathrm{ap}_\psi(\mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1}) = \mathrm{loop} \bullet \mathrm{refl}^{-1} \equiv \mathrm{loop}. $$
Với phần 4 của @prop:pths-ap-laws, vế trái trở thành $\mathrm{loop}^{-1} \bullet \mathrm{loop}$, và đường này bằng $\mathrm{refl}$.

Thứ hai, $\varphi(\psi(y)) = y$, nhờ quy nạp trên $\Sigma \mathbf{2}$ trong họ $y \mapsto \varphi(\psi(y)) = y$. Ở phía trên $\mathrm{N}$ ta lấy $\mathrm{refl}_{\mathrm{N}}$. Ở phía trên $\mathrm{S}$ ta có $\varphi(\psi(\mathrm{S})) \equiv \mathrm{N}$, và ta lấy $\mathrm{merid}(1_{\mathbf{2}}) : \mathrm{N} = \mathrm{S}$. Ở phía trên $\mathrm{merid}(t)$, theo phần 1 của @thm:pths-transport-paths và phần 4 của @prop:pths-ap-laws, ta cần một đường
$$ \mathrm{ap}_{\varphi \circ \psi}(\mathrm{merid}(t))^{-1} \bullet \mathrm{merid}(t) = \mathrm{merid}(1_{\mathbf{2}}). $$
Ta dùng quy nạp theo $t : \mathbf{2}$. Với $t \equiv 0_{\mathbf{2}}$, phần 3 của @prop:pths-ap-laws, $\beta'_{\sqcup}$ và $\beta'_{S^1}$ cho $\mathrm{ap}_{\varphi \circ \psi}(\mathrm{merid}(0_{\mathbf{2}})) = \mathrm{ap}_\varphi(\mathrm{loop}) = \mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1}$. Nghịch đảo của nó là $\mathrm{merid}(1_{\mathbf{2}}) \bullet \mathrm{merid}(0_{\mathbf{2}})^{-1}$, theo @exr:pths-inverse-concat và luật $(q^{-1})^{-1} = q$. Khi đó vế trái là $\mathrm{merid}(1_{\mathbf{2}}) \bullet \mathrm{merid}(0_{\mathbf{2}})^{-1} \bullet \mathrm{merid}(0_{\mathbf{2}})$, và đường này bằng $\mathrm{merid}(1_{\mathbf{2}})$ theo luật kết hợp và các luật nghịch đảo. Với $t \equiv 1_{\mathbf{2}}$, ta được $\mathrm{ap}_{\varphi \circ \psi}(\mathrm{merid}(1_{\mathbf{2}})) = \mathrm{ap}_\varphi(\mathrm{refl}) \equiv \mathrm{refl}$. Vậy vế trái là $\mathrm{refl} \bullet \mathrm{merid}(1_{\mathbf{2}})$, bằng $\mathrm{merid}(1_{\mathbf{2}})$ nhờ $\mathrm{lu}$.

Vậy $\psi$ là một nghịch đảo của $\varphi$ kèm hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse kết thúc chứng minh. Không bước nào dùng tính ngoại diên của hàm, vì các đồng luân là các họ đường, không phải các đường giữa các hàm.
:::

@ex:hits-two-poles đã tìm thấy hai điểm và hai đường trong $\Sigma \mathbf{2}$. Định lý nói rằng chúng tạo thành một vòng, là ảnh của $\mathrm{loop}$.

## Các mặt cầu

::: definition def:hits-spheres (Mặt cầu) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
**Kiểu mặt cầu** $S^n$, với $n \ge 0$, là một kiểu có điểm gốc của $\mathcal{U}_0$, được cho bằng đệ quy theo $n$:

1. $S^0 := \mathbf{2}$, với điểm gốc $0_{\mathbf{2}}$;
2. $S^1$ là đường tròn của @def:hits-circle, với điểm gốc $\mathrm{base}$;
3. $S^{n+1} := \Sigma S^n$ với $n \ge 1$, và điểm gốc là $\mathrm{N}$.
:::

Một quy tắc chung $S^{n+1} := \Sigma S^n$ cho mọi $n$ sẽ làm cho $S^1$ là kiểu $\Sigma \mathbf{2}$, và tên $S^1$ sẽ có hai nghĩa. Ta giữ $S^1$ cho đường tròn. @thm:hits-circle-suspension cho $S^1 \simeq \Sigma S^0$ như một tương đương bảo toàn điểm gốc, vì $\varphi(\mathrm{base}) \equiv \mathrm{N}$. Vậy quy tắc $S^{n+1} \simeq \Sigma S^n$ đúng với mọi $n \ge 0$: theo phán đoán khi $n \ge 1$, và theo định lý khi $n = 0$. Trong mọi phát biểu về sau, $S^1$ là đường tròn. @fig:hits-sphere-tower vẽ $S^0$, $S^1$ và $S^2$.

## Các ánh xạ đi vào một không gian vòng

Một ánh xạ bảo toàn điểm gốc $\Sigma A \to B$ đưa hai cực tới các điểm của $B$, và đưa mỗi kinh tuyến tới một đường giữa hai điểm đó. Nếu ta dời cả hai cực về điểm gốc $b_0$, mỗi kinh tuyến trở thành một vòng tại $b_0$. Định lý tiếp theo làm cho điều này chính xác. Với một kiểu có điểm gốc $(A, a_0)$, đặt
$$ \sigma(a) := \mathrm{merid}(a) \bullet \mathrm{merid}(a_0)^{-1} : \mathrm{N} = \mathrm{N}. $$
Ta viết $X \to_\bullet Y$ cho kiểu của các ánh xạ bảo toàn điểm gốc của @def:pths-pointed.

::: theorem thm:hits-suspension-loops (Phép treo và các vòng) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $(A, a_0)$ là một kiểu có điểm gốc của $\mathcal{U}_i$ và $(B, b_0)$ là một kiểu có điểm gốc của $\mathcal{U}_j$.

1. Ánh xạ $\Psi(g, g_0) := (\mathrm{rec}_{\sqcup}(b_0, b_0, g), \mathrm{refl}_{b_0})$ là một tương đương
$$ \bigl( A \to_\bullet \Omega(B, b_0) \bigr) \ \simeq \ \bigl( \Sigma A \to_\bullet (B, b_0) \bigr). $$
Thành phần thứ nhất của nghịch đảo của nó đưa $(f, f_0)$ tới một hàm bằng $\Omega(f) \circ \sigma$, tức là hàm $a \mapsto f_0^{-1} \bullet \mathrm{ap}_f(\sigma(a)) \bullet f_0$.
2. Với mỗi $n \ge 0$, có một tương đương $(S^n \to_\bullet (B, b_0)) \simeq \Omega^n(B, b_0)$ giữa kiểu của các ánh xạ bảo toàn điểm gốc và kiểu nền của $\Omega^n(B, b_0)$.

Cả hai phần dùng tính ngoại diên của hàm, có được từ tiên đề cho $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Phần 1. Ta so sánh $\Psi$ với một dãy tương đương, đọc từ vế trái của phát biểu tới vế phải.

Bước 1. Vế trái là $\sum_{g : A \to (b_0 = b_0)} (g(a_0) = \mathrm{refl}_{b_0})$. Kiểu $\sum_{s : B} (b_0 = s)$ là một kiểu một điểm có gốc, co rút được với tâm $(b_0, \mathrm{refl})$ theo @prop:eqvt-singleton. Với $(s, q)$ trong kiểu này, đặt $R(s, q) := \sum_{g : A \to (b_0 = s)} (g(a_0) = q)$. Khi đó $R(b_0, \mathrm{refl})$ là vế trái, và phần 1 của @lem:hits-contract-base cho một tương đương $(g, g_0) \mapsto ((b_0, \mathrm{refl}), (g, g_0))$ tới $\sum_{(s, q)} R(s, q)$.

Bước 2. Sắp xếp lại kiểu này thành $\sum_{s : B} \sum_{g : A \to (b_0 = s)} \sum_{q : b_0 = s} (g(a_0) = q)$. Với mỗi $s$ và $g$, hai thành phần cuối tạo thành một kiểu một điểm có gốc. Phép chiếu thứ nhất của một kiểu Σ có các thớ co rút được là một tương đương, theo @prop:eqvt-fibre-projection và phần 2 của @thm:eqvt-contractible-fibres. Vậy ta được tương đương $(s, g, q, r) \mapsto (s, g)$ tới $\sum_{s : B} (A \to (b_0 = s))$.

Bước 3. Kiểu $\sum_{n : B} (n = b_0)$ co rút được với tâm $(b_0, \mathrm{refl})$. Thật vậy, phép lấy nghịch đảo của một đường là một tương đương $(n = b_0) \simeq (b_0 = n)$ với mỗi $n$. Do đó theo @thm:eqvt-total, kiểu này tương đương với một kiểu một điểm có gốc. Như trong bước 1, việc chèn tâm là một tương đương $(s, g) \mapsto ((b_0, \mathrm{refl}), (s, g))$ tới $\sum_{(n, p)} \sum_{s : B} (A \to (n = s))$.

Bước 4. Sắp xếp lại thành $T := \sum_{n} \sum_{s} \sum_{m : A \to (n = s)} (n = b_0)$. Ánh xạ $E(f, f_0) := (f(\mathrm{N}), f(\mathrm{S}), \lambda a.\, \mathrm{ap}_f(\mathrm{merid}(a)), f_0)$ từ vế phải $\sum_{f : \Sigma A \to B} (f(\mathrm{N}) = b_0)$ tới $T$ là một tương đương, theo phần 2 của @prop:hits-suspension-maps và phần 1 của @prop:eqvt-type-formers.

Theo dõi $(g, g_0)$ qua các bước 1 tới 3 và phép sắp xếp lại, ta được lần lượt $((b_0, \mathrm{refl}), (g, g_0))$, rồi $(b_0, g)$, rồi $((b_0, \mathrm{refl}), (b_0, g))$, và cuối cùng là $(b_0, b_0, g, \mathrm{refl})$ trong $T$. Mặt khác, $E(\Psi(g, g_0)) \equiv (b_0, b_0, \lambda a.\, \mathrm{ap}_{\mathrm{rec}_{\sqcup}(b_0, b_0, g)}(\mathrm{merid}(a)), \mathrm{refl})$, và các đường $\beta'_{\sqcup}(a)$ cùng với tính ngoại diên của hàm nối bộ này với $(b_0, b_0, g, \mathrm{refl})$. Vậy $E \circ \Psi$ đồng luân với một hợp thành của các tương đương, nên nó là một tương đương theo @lem:eqvt-homotopic-equivalence. Vì $E$ là một tương đương, @prop:eqvt-two-of-three cho thấy $\Psi$ là một tương đương.

Bây giờ là công thức. Đặt $F(f, f_0) := \lambda a.\, f_0^{-1} \bullet \mathrm{ap}_f(\sigma(a)) \bullet f_0$. Với $(f, f_0) := \Psi(g, g_0)$, ta có $f_0 \equiv \mathrm{refl}$, nên $F(f, f_0)(a) \equiv \mathrm{refl} \bullet \mathrm{ap}_f(\sigma(a))$. Nhờ $\mathrm{lu}$, các phần 1 và 2 của @prop:pths-ap-laws và các đường $\beta'_{\sqcup}$, đường này bằng $g(a) \bullet g(a_0)^{-1}$. Nhờ $g_0 : g(a_0) = \mathrm{refl}$, nó bằng $g(a) \bullet \mathrm{refl}^{-1} \equiv g(a)$. Vậy $F(\Psi(g, g_0)) = g$ theo tính ngoại diên của hàm. Gọi $\Psi'$ là một nghịch đảo của $\Psi$. Khi đó $F(f, f_0) = F(\Psi(\Psi'(f, f_0)))$ nhờ đồng luân $\Psi \circ \Psi' \sim \mathrm{id}$, và hàm này bằng thành phần thứ nhất của $\Psi'(f, f_0)$.

Phần 2. Ta dùng quy nạp theo $n$, cho mọi kiểu có điểm gốc $(B, b_0)$ cùng một lúc. Với $n = 0$, một ánh xạ bảo toàn điểm gốc $S^0 \to_\bullet (B, b_0)$ là một ánh xạ $f : \mathbf{2} \to B$ với $f(0_{\mathbf{2}}) = b_0$. Một ánh xạ $f$ đi ra từ $\mathbf{2}$ được cho bởi cặp $(f(0_{\mathbf{2}}), f(1_{\mathbf{2}}))$, nhờ quy nạp trên $\mathbf{2}$ và tính ngoại diên của hàm. Vậy kiểu này tương đương với $\sum_{x : B} \sum_{y : B} (x = b_0)$. Co rút $(x, p)$ như trong bước 3. Kết quả là $B$, kiểu nền của $\Omega^0(B, b_0)$.

Với $n = 1$, phần 2 của @thm:hits-circle-universal và phần 1 của @prop:eqvt-type-formers cho thấy kiểu của các ánh xạ bảo toàn điểm gốc $S^1 \to_\bullet (B, b_0)$ tương đương với $\sum_{a : B} \sum_{p : a = a} (a = b_0)$. Sắp xếp lại và co rút $(a, q)$ với $q : a = b_0$, như trong bước 3. Kết quả là $b_0 = b_0$, chính là kiểu của $\Omega(B, b_0) \equiv \Omega^1(B, b_0)$.

Với $n \ge 1$, giả sử phát biểu đúng cho $n$ và mọi kiểu có điểm gốc. Khi đó
$$ \begin{aligned} \bigl( S^{n+1} \to_\bullet (B, b_0) \bigr) &\equiv \bigl( \Sigma S^n \to_\bullet (B, b_0) \bigr) \simeq \bigl( S^n \to_\bullet \Omega(B, b_0) \bigr) \\ &\simeq \Omega^n(\Omega(B, b_0)) \equiv \Omega^{n+1}(B, b_0). \end{aligned} $$
Bước thứ nhất là phần 1 với $A := S^n$, bước thứ hai là giả thiết quy nạp cho kiểu có điểm gốc $\Omega(B, b_0)$, và bước cuối là @def:pths-loops.
:::

Định nghĩa $\Omega^{n+1}(A, a) := \Omega^n(\Omega(A, a))$ của @def:pths-loops hợp với phép quy nạp này. Thứ tự kia cũng đúng: có một đường $\Omega^n(\Omega X) = \Omega(\Omega^n X)$ trong $\mathcal{U}_\bullet$ với mỗi kiểu có điểm gốc $X$. Với $n = 0$, cả hai vế là $\Omega X$, và $\mathrm{refl}$ là đường cần tìm. Ở bước quy nạp, $\Omega^{n+1}(\Omega X) \equiv \Omega^n(\Omega(\Omega X))$, giả thiết quy nạp cho kiểu có điểm gốc $\Omega X$ cho một đường tới $\Omega(\Omega^n(\Omega X))$, và $\Omega^n(\Omega X) \equiv \Omega^{n+1} X$. Vậy phần 2 cũng cho biết rằng, với $n \ge 1$, kiểu của các ánh xạ bảo toàn điểm gốc $S^n \to_\bullet X$ là kiểu của $\Omega(\Omega^{n-1} X)$. Chương 8 tính $\Omega(S^1, \mathrm{base})$ trong Mục 8.4.

::: check chk:hits-suspensions

1. Hãy viết ảnh của $\mathrm{merid}(a)$ dưới ánh xạ $\Sigma A \to \mathbf{1}$, và viết dữ liệu của ánh xạ này trong phần 2 của @prop:hits-suspension-maps.
2. Trong chứng minh của @thm:hits-circle-suspension, vì sao trường hợp $t \equiv 1_{\mathbf{2}}$ cần $\mathrm{lu}$, còn trường hợp $t \equiv 0_{\mathbf{2}}$ cần luật kết hợp?
3. Cho $(f, f_0) : \Sigma A \to_\bullet (B, b_0)$ với $f_0 \equiv \mathrm{refl}$. Hãy tính vòng mà @thm:hits-suspension-loops cho tại $a_0$, sai khác các đường.
:::
