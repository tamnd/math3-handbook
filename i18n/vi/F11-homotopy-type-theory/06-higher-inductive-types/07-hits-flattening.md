---
title: "Bổ đề làm phẳng"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/07-hits-flattening.md
source_hash: "046bdd25"
translator: agent
reviewed_by: ""
---

Một họ trên một đối tích thớ được cho bằng đệ quy đi vào một vũ trụ. Trên hai phía, đó là một họ kiểu, và dọc theo mỗi đường glue, đó là một tương đương giữa các thớ. Mục này tính không gian toàn phần của một họ như thế. Kết quả lại là một đối tích thớ, dựng từ các thớ. Kết quả này là **bổ đề làm phẳng** (flattening lemma). Ta chứng minh nó bằng tính chất phổ dụng phụ thuộc của @thm:hits-pushout-universal và phép so sánh của @cor:hits-yoneda-data.

Cố định một span $B \xleftarrow{f} A \xrightarrow{g} C$ gồm các kiểu trong $\mathcal{U}_i$. Dữ liệu cho một họ trên đối tích thớ của nó là hai họ kiểu và một họ tương đương:
$$ P_B : B \to \mathcal{U}_i, \qquad P_C : C \to \mathcal{U}_i, \qquad e_a : P_B(f(a)) \simeq P_C(g(a)) \ \text{ với } a : A. $$
Vũ trụ $\mathcal{U}_i$ là một kiểu của $\mathcal{U}_{i+1}$, nên đệ quy đi vào nó là hợp lệ. Đặt
$$ P := \mathrm{rec}_{\sqcup}\bigl(P_B, P_C, \lambda a.\, \mathrm{ua}(e_a)\bigr) : B \sqcup^A C \to \mathcal{U}_i. $$
Khi đó $P(\mathrm{inl}(b)) \equiv P_B(b)$ và $P(\mathrm{inr}(c)) \equiv P_C(c)$ theo các quy tắc trên các điểm. Quy tắc trên các đường là đường $\pi(a) := \beta'_{\sqcup}(a) : \mathrm{ap}_P(\mathrm{glue}(a)) = \mathrm{ua}(e_a)$.

Phép vận chuyển trong $P$ dọc theo $\mathrm{glue}(a)$ là $e_a$, nhưng điều này chỉ đúng nhờ một đường. Với $u : P_B(f(a))$, có ba đường
$$ \begin{aligned} \mathrm{transport}^P(\mathrm{glue}(a), u) &= \mathrm{transport}^{X \mapsto X}(\mathrm{ap}_P(\mathrm{glue}(a)), u) \\ &= \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e_a), u) = e_a(u). \end{aligned} $$
Đường thứ nhất là phần 3 của @prop:pths-transport-laws. Đường thứ hai là $\mathrm{ap}$ của hàm $q \mapsto \mathrm{transport}^{X \mapsto X}(q, u)$ trên $\pi(a)$. Đường thứ ba là phần 1 của @lem:uafe-transport-ua. Gọi $\tau_a(u)$ là đường nối của ba đường này.

Các thớ tạo thành một span thứ hai, gọi là *span toàn phần*:
$$ \sum_{b : B} P_B(b) \ \xleftarrow{\ \tilde f\ } \ \sum_{a : A} P_B(f(a)) \ \xrightarrow{\ \tilde g\ } \ \sum_{c : C} P_C(c), $$
với $\tilde f((a, u)) := (f(a), u)$ và $\tilde g((a, u)) := (g(a), e_a(u))$. Gọi $Q$ là đối tích thớ của nó. @fig:hits-flattening cho thấy cả hai span. Cả ba kiểu này và $Q$ đều nằm trong $\mathcal{U}_i$.

::: figure fig:hits-flattening {fig=f11-hits-flattening width=0.9}
Bổ đề làm phẳng. Hàng dưới là span và đối tích thớ của nó. Ở phía trên mỗi điểm là một thớ của $P$, và dọc theo một đường glue, tương đương $e_a$ đưa thớ của $f(a)$ tới thớ của $g(a)$. Hàng trên là span toàn phần. Không gian toàn phần của $P$ là đối tích thớ của hàng trên.
:::

Ta cần thêm một điều: các đường nằm trên một đường trong một họ kiểu hàm. Đó là dạng phụ thuộc của phần 4 của @prop:pths-transport-laws.

::: lemma lem:hits-over-functions (Các đường nằm trên một đường trong một họ kiểu hàm) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $P : X \to \mathcal{U}_i$, $Y : \mathcal{U}_i$ và $p : x = x'$ trong $X$. Đặt $R(z) := P(z) \to Y$.

1. Với $\varphi : R(x)$ và $\psi : R(x')$, có một tương đương
$$ L_p : \bigl(\varphi =^R_p \psi\bigr) \simeq \prod_{u : P(x)} \varphi(u) = \psi(\mathrm{transport}^P(p, u)). $$
2. Cho $s : \prod_{z : X} R(z)$, $Z : \mathcal{U}_i$ và $h : Y \to Z$, và đặt $h \circ s := \lambda z.\, h \circ s(z)$. Với $u : P(x)$, có một đường
$$ L_p(\mathrm{apd}_{h \circ s}(p))(u) = \mathrm{ap}_h\bigl(L_p(\mathrm{apd}_s(p))(u)\bigr). $$

Phần 1 dùng tính ngoại diên của hàm.
:::

::: proof
Ta định nghĩa $L_p$ nhờ quy nạp đường có gốc theo $p$. Với $p \equiv \mathrm{refl}_x$, phép vận chuyển là ánh xạ đồng nhất theo quy tắc tính, nên vế trái là $\varphi = \psi$ và vế phải là $\prod_u \varphi(u) = \psi(u)$. Đặt $L_{\mathrm{refl}} := \mathrm{happly}$. Đó là một tương đương theo @thm:uafe-funext. Quy nạp đường có gốc theo $p$, với động cơ “$L_p$ là một tương đương”, chứng minh phần 1.

Phần 2 cũng dùng quy nạp đường có gốc theo $p$. Tại $\mathrm{refl}_x$, ta có $\mathrm{apd}(\mathrm{refl}) \equiv \mathrm{refl}$ và $\mathrm{happly}(\mathrm{refl}) \equiv \lambda u.\, \mathrm{refl}$. Vậy cả hai vế đều tính ra $\mathrm{refl}$, và $\mathrm{refl}$ là đường cần tìm.
:::

::: theorem thm:hits-flattening (Bổ đề làm phẳng) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Với span, $P_B$, $P_C$, $e$ và $P$ như trên, có một tương đương
$$ \sum_{x : B \sqcup^A C} P(x) \ \simeq \ \sum_{b : B} P_B(b) \ \sqcup^{\sum_{a : A} P_B(f(a))} \ \sum_{c : C} P_C(c). $$
Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$, và tính ngoại diên của hàm.
:::

Viết $T$ cho vế trái và $Q$ cho vế phải. Chứng minh có bốn bước.

1. Định nghĩa một kiểu dữ liệu $D(Y)$ với mỗi $Y : \mathcal{U}_i$: đó là một đối nón của span toàn phần đi vào $Y$, viết bằng các hàm đã curry hóa.
2. Chỉ ra $(Q \to Y) \simeq D(Y)$ nhờ phần 2 của @thm:hits-pushout-universal.
3. Chỉ ra $(T \to Y) \simeq D(Y)$ nhờ phép curry hóa, phần 1 của @thm:hits-pushout-universal, @lem:hits-over-functions và $\tau$.
4. Kiểm tra hai điều kiện về tính tự nhiên, và áp dụng @cor:hits-yoneda-data.

::: proof
Bước 1. Với $Y : \mathcal{U}_i$, gọi $D(Y)$ là kiểu của các bộ ba $(\varphi_B, \varphi_C, w)$ với
$$ \begin{aligned} &\varphi_B : \textstyle\prod_{b : B} (P_B(b) \to Y), \qquad \varphi_C : \textstyle\prod_{c : C} (P_C(c) \to Y), \\ &w : \textstyle\prod_{a : A} \prod_{u : P_B(f(a))} \bigl(\varphi_B(f(a))(u) = \varphi_C(g(a))(e_a(u))\bigr). \end{aligned} $$
Với $h : Y \to Z$, đặt $D(h)(\varphi_B, \varphi_C, w) := (\lambda b.\, h \circ \varphi_B(b), \lambda c.\, h \circ \varphi_C(c), \lambda a.\, \lambda u.\, \mathrm{ap}_h(w(a)(u)))$.

Bước 2. Gọi $\kappa$ là ánh xạ đưa một đối nón $(h_1, k_1, G)$ của span toàn phần tới dạng curry hóa của nó $(\lambda b.\, \lambda u.\, h_1((b, u)), \lambda c.\, \lambda v.\, k_1((c, v)), \lambda a.\, \lambda u.\, G((a, u)))$. Kiểu của thành phần thứ ba là đúng theo quy tắc tính. Phần 4 của @prop:uafe-universal biến đổi $h_1$ và $k_1$ qua các tương đương, và phần 4 của @cor:uafe-universal-dependent biến đổi $G$ qua một tương đương. Phần 1 của @prop:eqvt-type-formers, với @thm:eqvt-adjointify, dùng một lần cho $h_1$ và một lần cho $k_1$, cùng với @thm:eqvt-total cho thấy $\kappa$ là một tương đương. Đặt $\alpha'_Y := \kappa \circ \varphi$, với $\varphi$ lấy từ phần 2 của @thm:hits-pushout-universal cho $Q$. Với $t : Q \to Y$, ta được
$$ \alpha'_Y(t) \equiv \bigl(\lambda b.\, \lambda u.\, t(\mathrm{inl}((b, u))), \ \lambda c.\, \lambda v.\, t(\mathrm{inr}((c, v))), \ \lambda a.\, \lambda u.\, \mathrm{ap}_t(\mathrm{glue}((a, u)))\bigr). $$

Bước 3. Với $t : T \to Y$, đặt $s_t := \lambda x.\, \lambda u.\, t((x, u))$, một phần tử của $\prod_x (P(x) \to Y)$. Ánh xạ $t \mapsto s_t$ là một tương đương theo phần 4 của @prop:uafe-universal. Họ $R(x) := P(x) \to Y$ nằm trong $\mathcal{U}_i$. Phần 1 của @thm:hits-pushout-universal, cho họ này, đưa $s_t$ tới bộ ba gồm $s_t \circ \mathrm{inl}$, $s_t \circ \mathrm{inr}$ và $\lambda a.\, \mathrm{apd}_{s_t}(\mathrm{glue}(a))$. Áp dụng $L_{\mathrm{glue}(a)}$ cho thành phần thứ ba. Sau đó nối với $\mathrm{ap}_{\varphi_C(g(a))}(\tau_a(u))$ tại mỗi $u$, trong đó $\varphi_C := s_t \circ \mathrm{inr}$. Việc này biến $\mathrm{transport}^P(\mathrm{glue}(a), u)$ thành $e_a(u)$. Thay đổi thứ nhất là một tương đương tại mỗi $a$, theo phần 1 của @lem:hits-over-functions. Thay đổi thứ hai là một tương đương tại mỗi $a$ và $u$, vì phép nối với đường nghịch đảo là một nghịch đảo của nó, theo các luật của @sec:pths-concatenation. Theo @cor:uafe-pi-fibrewise và @thm:eqvt-total, chúng cho các tương đương giữa các bộ ba. Hợp thành là một tương đương $\alpha_Y : (T \to Y) \simeq D(Y)$, với
$$ \alpha_Y(t) = \bigl(s_t \circ \mathrm{inl}, \ s_t \circ \mathrm{inr}, \ \lambda a.\, \lambda u.\, L_{\mathrm{glue}(a)}(\mathrm{apd}_{s_t}(\mathrm{glue}(a)))(u) \bullet \mathrm{ap}_{s_t(\mathrm{inr}(g(a)))}(\tau_a(u))\bigr). $$

Bước 4. Cho $h : Y \to Z$. Với $t : Q \to Y$, hai thành phần đầu của $\alpha'_Z(h \circ t)$ và của $D(h)(\alpha'_Y(t))$ trùng nhau theo quy tắc tính. Trong thành phần thứ ba, phần 3 của @prop:pths-ap-laws cho $\mathrm{ap}_{h \circ t}(q) = \mathrm{ap}_h(\mathrm{ap}_t(q))$ tại $q := \mathrm{glue}((a, u))$. Tính ngoại diên của hàm theo $a$ và $u$ cùng với @thm:pths-sigma-paths cho một đường $\alpha'_Z(h \circ t) = D(h)(\alpha'_Y(t))$.

Với $t : T \to Y$, ta có $s_{h \circ t} \equiv h \circ s_t$, nên hai thành phần đầu lại trùng nhau theo quy tắc tính. Trong thành phần thứ ba, tại $a$ và $u$, phần 2 của @lem:hits-over-functions xử lý nhân tử thứ nhất. Phần 3 của @prop:pths-ap-laws xử lý nhân tử thứ hai, và phần 1 của @prop:pths-ap-laws gộp hai nhân tử dưới $\mathrm{ap}_h$. Tính ngoại diên của hàm và @thm:pths-sigma-paths cho một đường $\alpha_Z(h \circ t) = D(h)(\alpha_Y(t))$.

Cả $T$ và $Q$ đều nằm trong $\mathcal{U}_i$. Vậy @cor:hits-yoneda-data cho $T \simeq Q$. Tính đơn trị đi vào chứng minh chỉ qua $\mathrm{ua}(e_a)$ và @lem:uafe-transport-ua.
:::

Một bộ đối cân bằng là một đối tích thớ, nên định lý áp dụng được cho nó. Hệ quả tiếp theo viết kết quả theo $\iota$ và $\kappa$ của @def:hits-coequalizer.

::: corollary cor:hits-flattening-coequalizer (Làm phẳng cho một bộ đối cân bằng) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $f, g : E \to A$ là các ánh xạ giữa các kiểu của $\mathcal{U}_i$. Cho $P_A : A \to \mathcal{U}_i$, và cho $e_x : P_A(f(x)) \simeq P_A(g(x))$ với mỗi $x : E$. Khi đó có một họ $P : \mathrm{coeq}(f, g) \to \mathcal{U}_i$ với $P(\iota(a)) \equiv P_A(a)$ và một đường $\mathrm{ap}_P(\kappa(x)) = \mathrm{ua}(e_x)$ với mỗi $x$. Không gian toàn phần của họ này tương đương với $\mathrm{coeq}(\hat f, \hat g)$ của hai ánh xạ
$$ \hat f, \hat g : \sum_{x : E} P_A(f(x)) \to \sum_{a : A} P_A(a), $$
với $\hat f((x, u)) := (f(x), u)$ và $\hat g((x, u)) := (g(x), e_x(u))$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$, và tính ngoại diên của hàm.
:::

::: proof
Áp dụng cách dựng ở trên cho span của @def:hits-coequalizer. Lấy $P_B := P_A$ và $P_C(x) := P_A(g(x))$. Ở phía trên $\mathrm{inl}(x)$ lấy tương đương $e_x$, và ở phía trên $\mathrm{inr}(x)$ lấy ánh xạ đồng nhất của $P_A(g(x))$. Ta được $P$ với $P(\iota(a)) \equiv P_A(a)$. Các phần 1 và 2 của @prop:pths-ap-laws cùng với $\beta'_{\sqcup}$ cho
$$ \mathrm{ap}_P(\kappa(x)) = \mathrm{ua}(e_x) \bullet \mathrm{ua}(\mathrm{id})^{-1} = \mathrm{ua}(e_x). $$
Đường thứ hai dùng $\mathrm{ua}(\mathrm{id}) = \mathrm{refl}$, phần 1 của @prop:uafe-ua-laws. Gọi $T$ là không gian toàn phần của $P$ và $Q$ là đối tích thớ của span toàn phần. Định lý cho $T \simeq Q$, và các bước 2 và 4 của chứng minh định lý cho các tương đương tự nhiên $\alpha'_Y : (Q \to Y) \simeq D(Y)$.

Theo @cor:uafe-universal-dependent, thành phần $w$ của một bộ ba trong $D(Y)$ là một cặp họ. Vậy $D(Y)$ tương đương với kiểu của các bộ $(h, k, w_l, w_r)$ với $h : \prod_a (P_A(a) \to Y)$, $k : \prod_x (P_A(g(x)) \to Y)$ và các đường
$$ w_l(x)(u) : h(f(x))(u) = k(x)(e_x(u)), \qquad w_r(x)(v) : h(g(x))(v) = k(x)(v). $$
Gọi $D_0(Y)$ là kiểu của các cặp $(h, w_0)$ với $w_0(x)(u) : h(f(x))(u) = h(g(x))(e_x(u))$. Với $t : Y \to Z$, gọi $D_0(t)$ là ánh xạ áp dụng $t$ vào các giá trị của $h$ và $\mathrm{ap}_t$ vào các đường. Định nghĩa $\rho_Y(h, w_0) := (h, \lambda x.\, h(g(x)), w)$, với $w(\mathrm{inl}(x)) := w_0(x)$ và $w(\mathrm{inr}(x)) := \lambda v.\, \mathrm{refl}$.

Ánh xạ $\rho_Y$ là một tương đương. Cố định $h$. Theo $\mathrm{happly}$ của @thm:uafe-funext, @cor:uafe-pi-fibrewise và @thm:eqvt-total, kiểu của các cặp $(k, w_r)$ tương đương với $\sum_k \prod_x (h(g(x)) = k(x))$. Kiểu này co rút được theo phần 2 của @lem:hits-contract-base, nên kiểu của các cặp $(k, w_r)$ co rút được. Mỗi phần tử của nó là một tâm, nên ta lấy $(\lambda x.\, h(g(x)), \lambda x.\, \lambda v.\, \mathrm{refl})$. Sau khi sắp xếp lại các thành phần, phần 1 của @lem:hits-contract-base chèn tâm này vào, và phép chèn là một tương đương. Cùng với @thm:eqvt-total trên $h$, hợp thành này là một tương đương, và nó trùng với $\rho_Y$ sau khi tách $w$. Vậy @prop:eqvt-two-of-three cho thấy $\rho_Y$ là một tương đương.

Ánh xạ $\rho$ là tự nhiên. Cho $t : Y \to Z$ và $d := (h, w_0)$. Hai thành phần đầu của $\rho_Z(D_0(t)(d))$ và của $D(t)(\rho_Y(d))$ trùng nhau theo quy tắc tính. Các thành phần thứ ba trùng nhau tại $\mathrm{inl}(x)$ theo quy tắc tính, và tại $\mathrm{inr}(x)$ vì $\mathrm{ap}_t(\mathrm{refl}) \equiv \mathrm{refl}$. Quy nạp trên $E + E$ cho một đồng luân, rồi tính ngoại diên của hàm và @thm:pths-sigma-paths cho một đường $\rho_Z(D_0(t)(d)) = D(t)(\rho_Y(d))$.

Gọi $c_Y$ là ánh xạ có được bằng cách hợp thành ánh xạ $\chi$ của @prop:hits-coequalizer-universal cho $\mathrm{coeq}(\hat f, \hat g)$ với phép curry hóa. Ánh xạ này đưa $t$ tới cặp gồm $\lambda a.\, \lambda u.\, t(\iota((a, u)))$ và $\lambda x.\, \lambda u.\, \mathrm{ap}_t(\kappa((x, u)))$, một phần tử của $D_0(Y)$. Phép curry hóa là một tương đương theo phần 4 của @prop:uafe-universal và phần 4 của @cor:uafe-universal-dependent, như trong bước 2 của chứng minh định lý. Vậy $c_Y$ là một tương đương. Nó là tự nhiên theo phần 3 của @prop:pths-ap-laws, như trong bước 4.

Đặt $\alpha''_Y := \rho_Y \circ c_Y$, một tương đương $(\mathrm{coeq}(\hat f, \hat g) \to Y) \simeq D(Y)$. Với $t : \mathrm{coeq}(\hat f, \hat g) \to Y$ và $t' : Y \to Z$, có một dãy đường
$$ \rho_Z(c_Z(t' \circ t)) = \rho_Z(D_0(t')(c_Y(t))) = D(t')(\rho_Y(c_Y(t))). $$
Đường thứ nhất là $\mathrm{ap}_{\rho_Z}$ trên tính tự nhiên của $c$, và đường thứ hai là tính tự nhiên của $\rho$. Mọi kiểu ở đây đều nằm trong $\mathcal{U}_i$. Vậy @cor:hits-yoneda-data, với $\alpha''$ và $\alpha'$, cho $\mathrm{coeq}(\hat f, \hat g) \simeq Q$. Cùng với $T \simeq Q$, ta được $T \simeq \mathrm{coeq}(\hat f, \hat g)$.
:::

## Đường tròn

Đường tròn không được định nghĩa như một đối tích thớ, nên định lý như đã phát biểu không áp dụng được cho nó. Chứng minh của định lý thì áp dụng được, với tính chất phổ dụng phụ thuộc của đường tròn thay cho tính chất phổ dụng phụ thuộc của đối tích thớ. Một họ trên $S^1$ là một kiểu $X : \mathcal{U}_i$ với một tương đương $e : X \simeq X$, qua
$$ P_{(X, e)} := \mathrm{rec}_{S^1}(X, \mathrm{ua}(e)) : S^1 \to \mathcal{U}_i. $$
Kết quả là bộ đối cân bằng của $\mathrm{id}_X$ và $e$, tức là đối tích thớ của span
$$ X \xleftarrow{\ [\mathrm{id}_X, e]\ } X + X \xrightarrow{\ \nabla\ } X. $$

::: corollary cor:hits-flattening-circle (Không gian toàn phần của một họ trên đường tròn) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $X : \mathcal{U}_i$ và $e : X \simeq X$. Khi đó $\sum_{z : S^1} P_{(X, e)}(z) \simeq \mathrm{coeq}(\mathrm{id}_X, e)$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$, và tính ngoại diên của hàm.
:::

::: proof
Viết $P := P_{(X, e)}$ và $T$ cho không gian toàn phần của nó. Với $Y : \mathcal{U}_i$, đặt $D(Y) := \sum_{h : X \to Y} \prod_{x : X} (h(x) = h(e(x)))$, và đặt $D(k)(h, w) := (k \circ h, \lambda x.\, \mathrm{ap}_k(w(x)))$ với $k : Y \to Z$.

Ánh xạ $\chi$ của @prop:hits-coequalizer-universal là một tương đương $\alpha'_Y : (\mathrm{coeq}(\mathrm{id}_X, e) \to Y) \simeq D(Y)$. Tính tự nhiên của nó suy ra từ phần 3 của @prop:pths-ap-laws, như trong bước 4 ở trên.

Đường $\beta'_{S^1}(X, \mathrm{ua}(e)) : \mathrm{ap}_P(\mathrm{loop}) = \mathrm{ua}(e)$ của @lem:hits-circle-rec cho một đường $\tau(u) : \mathrm{transport}^P(\mathrm{loop}, u) = e(u)$, theo đúng ba bước như với $\tau_a(u)$. Với $t : T \to Y$, ánh xạ $t \mapsto s_t$, phần 1 của @thm:hits-circle-universal cho $R(z) := P(z) \to Y$, $L_{\mathrm{loop}}$ và phép nối với $\mathrm{ap}_{s_t(\mathrm{base})}(\tau(u))$ cho một tương đương $\alpha_Y : (T \to Y) \simeq D(Y)$. Tính tự nhiên của nó là bước 4 ở trên với $p := \mathrm{loop}$. @cor:hits-yoneda-data kết thúc chứng minh.
:::

::: example ex:hits-two-cycles (Một hoán vị có hai chu trình)
Đặt $X := \mathrm{Fin}(5)$ và gọi $\sigma$ là hoán vị với $0 \mapsto 1 \mapsto 0$ và $2 \mapsto 3 \mapsto 4 \mapsto 2$. Đó là một tương đương, với hoán vị ngược và các đồng luân theo từng trường hợp. Theo @cor:hits-flattening-circle, không gian toàn phần $T$ của $P_{(X, \sigma)}$ là $\mathrm{coeq}(\mathrm{id}, \sigma)$. Một ánh xạ $T \to Y$ là một phần tử của $D(Y)$: năm điểm $y_0, \ldots, y_4$ và năm đường
$$ w_0 : y_0 = y_1, \quad w_1 : y_1 = y_0, \quad w_2 : y_2 = y_3, \quad w_3 : y_3 = y_4, \quad w_4 : y_4 = y_2. $$
Ở đây ta dùng @cor:uafe-universal-dependent và @prop:uafe-universal cho kiểu hữu hạn $\mathrm{Fin}(5)$. Cặp $(y_1, w_0)$ nằm trong một kiểu một điểm có gốc, và kiểu này co rút được theo @prop:eqvt-singleton. Sau khi sắp xếp lại các thành phần, phần 1 của @lem:hits-contract-base đặt tâm $(y_0, \mathrm{refl})$ vào chỗ của cặp này, và khi đó $w_1 : y_0 = y_0$. Làm như vậy với $(y_3, w_2)$ rồi với $(y_4, w_3)$. Kết quả là
$$ D(Y) \ \simeq \ \sum_{y_0 : Y} (y_0 = y_0) \ \times \ \sum_{y_2 : Y} (y_2 = y_2). $$
Bây giờ ta kiểm tra tính tự nhiên. Gọi vế phải là $D'(Y)$, và với $h : Y \to Z$, gọi $D'(h)$ là ánh xạ áp dụng $h$ vào các điểm và $\mathrm{ap}_h$ vào các đường. Gọi $\rho_Y(y_0, p, y_2, q)$ là phần tử của $D(Y)$ với các điểm $y_0, y_0, y_2, y_2, y_2$ và các đường $\mathrm{refl}, p, \mathrm{refl}, \mathrm{refl}, q$, được cho theo từng trường hợp trên $\mathrm{Fin}(5)$. Gọi $v_Y$ là tương đương ở trên từ $D(Y)$ tới kiểu gồm năm điểm và năm đường. Nó lấy giá trị của cả hai thành phần tại $0, \ldots, 4$. Theo quy tắc tính, $v_Y \circ \rho_Y$ đưa $(y_0, p, y_2, q)$ tới các điểm và các đường đã liệt kê. Vậy ánh xạ này đồng luân với hợp thành của các phép chèn tâm ở trên, nên nó là một tương đương theo @lem:eqvt-homotopic-equivalence. Theo @prop:eqvt-two-of-three, $\rho_Y$ là một tương đương. Với tính tự nhiên, ta so sánh $\rho_Z(D'(h)(d))$ và $D(h)(\rho_Y(d))$ sau khi áp dụng $v_Z$. Ở đó cả hai có các điểm và các đường như nhau theo quy tắc tính, vì $\mathrm{ap}_h(\mathrm{refl}) \equiv \mathrm{refl}$. Vậy @thm:eqvt-ap-equivalence cho $v_Z$ đưa ra một đường $\rho_Z(D'(h)(d)) = D(h)(\rho_Y(d))$.

Phần 3 của @prop:uafe-universal và phần 2 của @thm:hits-circle-universal cho một tương đương $c_Y : (S^1 + S^1 \to Y) \simeq D'(Y)$. Tương đương này đưa $t$ tới các điểm $t(\mathrm{inl}(\mathrm{base}))$ và $t(\mathrm{inr}(\mathrm{base}))$ với các vòng $\mathrm{ap}_{t \circ \mathrm{inl}}(\mathrm{loop})$ và $\mathrm{ap}_{t \circ \mathrm{inr}}(\mathrm{loop})$. Nó là tự nhiên theo phần 3 của @prop:pths-ap-laws. Vậy $\rho_Y \circ c_Y$ là tự nhiên, nhờ $\mathrm{ap}_{\rho_Z}$ trên tính tự nhiên của $c$ rồi tính tự nhiên của $\rho$. Với $\mathrm{coeq}(\mathrm{id}, \sigma)$, ánh xạ $\chi$ của @prop:hits-coequalizer-universal là tự nhiên, như trong chứng minh của @cor:hits-flattening-circle. Vậy @cor:hits-yoneda-data cho $\mathrm{coeq}(\mathrm{id}, \sigma) \simeq S^1 + S^1$, và $T \simeq S^1 + S^1$. @exr:hits-cycles hỏi những điểm nào của $T$ được nối với nhau bằng các đường.
:::

Trong @fig:hits-mapping-torus, các chu trình của $\sigma$ trở thành các đường tròn của $T$. Trong hình vẽ, một chu trình độ dài $m$ cho một đường tròn chạy $m$ lần quanh đường tròn đáy.

::: figure fig:hits-mapping-torus {fig=f11-hits-mapping-torus width=0.9}
Không gian toàn phần của $P_{(X, e)}$ với $X := \mathrm{Fin}(5)$ và hoán vị $\sigma$ của @ex:hits-two-cycles. Thớ ở phía trên base là năm điểm. Đi một lượt quanh đường tròn đưa mỗi điểm $x$ tới $\sigma(x)$. Các sợi khép lại thành hai đường tròn, một đường tròn đi qua $0, 1$ và một đường tròn đi qua $2, 3, 4$.
:::

::: check chk:hits-flattening

1. Vì sao việc định nghĩa $P$ nhờ đệ quy đi vào $\mathcal{U}_i$ là hợp lệ, dù $\mathcal{U}_i$ không phải là một kiểu của $\mathcal{U}_i$?
2. Hãy viết ba đường mà đường nối của chúng là $\tau_a(u)$, và nêu tên quy tắc đứng sau mỗi đường.
3. Đặt $X := \mathbf{2}$ và $e := \mathrm{exch}$. Hãy dùng @cor:hits-flattening-circle để mô tả không gian toàn phần của $P_{(\mathbf{2}, \mathrm{exch})}$ như một bộ đối cân bằng.
:::
