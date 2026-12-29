---
title: "Lời giải"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/solutions.md
source_hash: "d27f0d9e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hits-opening
1. Lấy hai điểm $x, y$ và hai đường $p, q : x = y$. Vòng $p \bullet q^{-1}$ tại $x$ đi một lượt quanh chiếc nhẫn: đi theo chiếc que thứ nhất và trở về theo chiếc que thứ hai.
2. Đó là các vòng $a \bullet b$ và $b \bullet a$. Chúng có cùng các mảnh, theo thứ tự ngược lại.
3. Ta đưa ra một điểm $a : A$ và một vòng $p : a = a$. Khi đó $f(\mathrm{base}) \equiv a$, và $\mathrm{ap}_f(\mathrm{loop})$ phải bằng $p$. Sự bằng nhau này là một đường, không phải là một phán đoán.
:::

::: answer chk:hits-circle
1. Đặt $s := \mathrm{ind}_{S^1}(0_{\mathbf{2}}, c_{\mathrm{loop}}(0_{\mathbf{2}}))$. Khi đó $\beta_{S^1}(0_{\mathbf{2}}, c_{\mathrm{loop}}(0_{\mathbf{2}})) : \mathrm{apd}_s(\mathrm{loop}) = c_{\mathrm{loop}}(0_{\mathbf{2}})$. Cả hai vế đều nằm trong kiểu $\mathrm{transport}^{x \mapsto \mathbf{2}}(\mathrm{loop}, 0_{\mathbf{2}}) = 0_{\mathbf{2}}$.
2. Đặt $k := \lambda x.\, \mathrm{base}$. Khi đó $\varphi(f) \equiv (\mathrm{base}, \mathrm{ap}_f(\mathrm{loop}))$ và $\varphi(k) \equiv (\mathrm{base}, \mathrm{ap}_k(\mathrm{loop}))$. Đường $\beta'_{S^1}(\mathrm{base}, \mathrm{refl})$ và @exr:pths-ap-const nối cả hai thành phần thứ hai với $\mathrm{refl}_{\mathrm{base}}$. Vậy @thm:pths-sigma-paths cho $\varphi(f) = \varphi(k)$. Vì $\varphi$ là một tương đương, @thm:eqvt-ap-equivalence biến đường này thành một đường $f = k$.
3. Trong $\mathbf{2}$, mọi vòng đều bằng $\mathrm{refl}$, vì $\mathbf{2}$ có đẳng thức quyết định được và do đó là một tập hợp theo nghĩa của Chương 5. Một ánh xạ đi vào $\mathbf{2}$ đưa $\mathrm{loop}$ tới một vòng bằng $\mathrm{refl}$, nên nó không phân biệt được $\mathrm{loop}$ với $\mathrm{refl}$. Vũ trụ $\mathcal{U}_0$ có vòng $\mathrm{ua}(\mathrm{exch})$, và vòng này khác $\mathrm{refl}$.
:::

::: answer chk:hits-pushouts
1. Đó là $\sum_{h : \mathbf{1} \to Y} \sum_{k : \mathbf{1} \to Y} \prod_{a : A} (h(\star) = k(\star))$. Phần 2 của @prop:uafe-universal thay $h$ và $k$ bởi các điểm, và cho $\sum_{n : Y} \sum_{s : Y} (A \to (n = s))$. Đây là phần 2 của @prop:hits-suspension-maps.
2. Các đường $G(a) : h(f(a)) = k(g(a))$ và $G'(a) : h'(f(a)) = k'(g(a))$ có các đầu mút khác nhau, nên kiểu $G(a) = G'(a)$ không được định nghĩa. Các đồng luân $H$ và $K$ nối các đầu mút. Cả hai vế của hình vuông là các đường $h(f(a)) = k'(g(a))$.
3. Một ánh xạ $h : A \to Y$ và một đường $h(a_1) = h(a_2)$. Một họ đường trên $\mathbf{1}$ là một đường, theo @cor:uafe-universal-dependent. Vậy $\mathrm{coeq}(f, g)$ thêm vào $A$ một đường từ $a_1$ tới $a_2$.
:::

::: answer chk:hits-suspensions
1. Đặt $t := \mathrm{rec}_{\sqcup}(\lambda u.\, \star, \lambda u.\, \star, \lambda a.\, \mathrm{refl}_\star)$, một ánh xạ $\Sigma A \to \mathbf{1}$. Khi đó $\mathrm{merid}(a)$ được đưa tới $\mathrm{ap}_t(\mathrm{merid}(a)) : \star = \star$, và đường này bằng $\mathrm{refl}_\star$ theo $\beta'_{\sqcup}(a)$. Dữ liệu là $(\star, \star, \lambda a.\, \mathrm{refl}_\star)$. Mỗi ánh xạ $\Sigma A \to \mathbf{1}$ có dữ liệu bằng dữ liệu này, vì $\mathbf{1}$ co rút được và các đường của nó đều bằng $\mathrm{refl}$.
2. Phép nối hai đường được định nghĩa bằng quy nạp theo đường thứ hai, nên $p \bullet \mathrm{refl} \equiv p$, nhưng $\mathrm{refl} \bullet p$ không phải là $p$ theo phán đoán. Với $t \equiv 1_{\mathbf{2}}$, hạng thức $\mathrm{refl}$ đứng ở bên trái, và $\mathrm{lu}$ bỏ nó đi. Với $t \equiv 0_{\mathbf{2}}$, hạng thức $\mathrm{merid}(1_{\mathbf{2}}) \bullet \mathrm{merid}(0_{\mathbf{2}})^{-1} \bullet \mathrm{merid}(0_{\mathbf{2}})$ được gộp về bên trái. Luật nghịch đảo áp dụng cho hai nhân tử cuối, nên trước hết ta gộp lại chúng nhờ tính kết hợp.
3. Vòng đó là $f_0^{-1} \bullet \mathrm{ap}_f(\sigma(a_0)) \bullet f_0 \equiv \mathrm{refl} \bullet \mathrm{ap}_f(\sigma(a_0))$. Luật nghịch đảo cho $\sigma(a_0) = \mathrm{refl}_{\mathrm{N}}$, và $\mathrm{ap}_f$ của $\mathrm{refl}$ là $\mathrm{refl}$. Nhờ $\mathrm{lu}$, vòng này bằng $\mathrm{refl}_{b_0}$, đúng như một ánh xạ bảo toàn điểm gốc đi vào $\Omega(B, b_0)$ cần có.
:::

::: answer chk:hits-joins
1. Các điểm là $\mathrm{inl}(0_{\mathbf{2}})$, $\mathrm{inl}(1_{\mathbf{2}})$, $\mathrm{inr}(0_{\mathbf{2}})$ và $\mathrm{inr}(1_{\mathbf{2}})$. Bốn đường là $\mathrm{glue}(i, j) : \mathrm{inl}(i) = \mathrm{inr}(j)$. Đồ thị là một hình vuông: mỗi đỉnh $\mathrm{inl}$ được nối với cả hai đỉnh $\mathrm{inr}$.
2. Đó là $\sum_{h : A \to Y} \sum_{k : B \to Y} \prod_{z : \mathbf{1}} (h(a_0) = k(b_0))$. Ở đây $h(f(z)) \equiv h(a_0)$, vì $f$ là ánh xạ hằng $\lambda z.\, a_0$.
3. Các điểm là $\mathrm{inl}(\star)$ và $\mathrm{inr}(a)$ với $a : A$. Các đường là $\mathrm{glue}(a) : \mathrm{inl}(\star) = \mathrm{inr}(a)$. Đây là một nón trên $A$, và mỗi điểm được nối với đỉnh nón. Kiểu này co rút được, theo @exr:hits-cofiber-unit.
:::

::: answer chk:hits-yoneda
1. $r : X' \to X$, $s : X \to X'$, $s \circ r : X' \to X'$ và $r \circ s : X \to X$.
2. Chứng minh dùng $e_Y$ với $Y := X$ để có $r := e_X(\mathrm{id}_X)$, và với $Y := X'$ để có $s$. Nếu $Y$ chạy trên một vũ trụ không chứa $X$ và $X'$ thì không thực hiện được hai bước này.
3. Lấy $X := \mathbf{2}$ và $\alpha_Y(f) := (f(0_{\mathbf{2}}), f(1_{\mathbf{2}}))$. Đây là một tương đương: nghịch đảo đưa $(y_1, y_2)$ tới ánh xạ được cho bằng quy nạp trên $\mathbf{2}$, và tính ngoại diên của hàm cho một trong hai đồng luân. Khi đó $\alpha_Z(h \circ f) \equiv (h(f(0_{\mathbf{2}})), h(f(1_{\mathbf{2}}))) \equiv D(h)(\alpha_Y(f))$, nên $\mathrm{refl}$ là đường mà điều kiện đòi hỏi.
:::

::: answer chk:hits-flattening
1. Quy tắc quy nạp của một đối tích thớ dùng được cho các họ trong một vũ trụ $\mathcal{U}_j$ bất kỳ. Một ánh xạ đi vào $\mathcal{U}_i$ là một lát cắt của họ hằng với giá trị $\mathcal{U}_i$, và $\mathcal{U}_i$ là một kiểu của $\mathcal{U}_{i+1}$. Vậy ta dùng quy tắc với $j := i + 1$.
2. Trước hết, $\mathrm{transport}^P(\mathrm{glue}(a), u) = \mathrm{transport}^{X \mapsto X}(\mathrm{ap}_P(\mathrm{glue}(a)), u)$, theo phần 3 của @prop:pths-transport-laws. Tiếp theo là $\mathrm{ap}$ của $q \mapsto \mathrm{transport}^{X \mapsto X}(q, u)$ trên $\pi(a)$, tức là trên quy tắc $\beta'_{\sqcup}(a)$ cho các đường của $P$. Cuối cùng, $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e_a), u) = e_a(u)$, là quy tắc tính của tính đơn trị trong phần 1 của @lem:uafe-transport-ua.
3. Không gian toàn phần tương đương với $\mathrm{coeq}(\mathrm{id}_{\mathbf{2}}, \mathrm{exch})$. Nó có các điểm $\iota(0_{\mathbf{2}})$ và $\iota(1_{\mathbf{2}})$, và các đường $\kappa(0_{\mathbf{2}}) : \iota(0_{\mathbf{2}}) = \iota(1_{\mathbf{2}})$ và $\kappa(1_{\mathbf{2}}) : \iota(1_{\mathbf{2}}) = \iota(0_{\mathbf{2}})$. Vậy nó là một chiếc nhẫn được dán từ hai chiếc que, như trong @ex:hits-two-poles. Trong hình vẽ, nó là một đường tròn chạy hai lượt quanh đường tròn ở đáy.
:::

::: answer chk:hits-join-spheres
1. Quy nạp đường có gốc theo $q : j(x) = y$ cố định đầu $j(x)$, và động cơ phải đúng cho mọi đầu cuối cùng với mọi đường đi tới đó. Khi $y$ cố định, không thể thay $q$ bởi $\mathrm{refl}$, vì $j(x)$ và $y$ là hai hạng thức khác nhau. Phát biểu đúng với mọi $y : V$, nên ta có thể để $y$ thay đổi.
2. Các thành phần là $\mathrm{N} : \Sigma(A * B)$, $\mathrm{S} : \Sigma(A * B)$, $\lambda a.\, \mathrm{merid}(\mathrm{inl}(a)) : A \to (\mathrm{N} = \mathrm{S})$, $\lambda b.\, \mathrm{merid}(\mathrm{inr}(b)) : B \to (\mathrm{N} = \mathrm{S})$, và $\lambda a.\, \lambda b.\, \mathrm{ap}_{\mathrm{merid}}(\mathrm{glue}(a, b))$ có kiểu $\prod_{a : A} \prod_{b : B} (\mathrm{merid}(\mathrm{inl}(a)) = \mathrm{merid}(\mathrm{inr}(b)))$.
3. Bước thứ nhất và bước thứ ba dùng tính đơn trị, qua @prop:hits-pushout-equivalence. Bước thứ nhất đưa $S^1 \simeq \Sigma \mathbf{2}$ vào một phép nối, và bước thứ ba áp dụng $\Sigma$ cho $\Sigma S^1 \simeq \mathbf{2} * S^1$. Mệnh đề đó dùng quy nạp tương đương, và phép quy nạp này cần tiên đề cho $\mathcal{U}_0$. Bước thứ hai chỉ dùng tính ngoại diên của hàm.
:::

::: answer chk:hits-known
1. Đó là quy tắc trên $\mathrm{loop}$, tức là đường $\beta_{S^1}(b, \ell)$ của @def:hits-circle. Trong lý thuyết kiểu lập phương, $\mathrm{apd}_{\mathrm{ind}_{S^1}(b, \ell)}(\mathrm{loop}) \equiv \ell$ đúng theo phán đoán.
2. Đó là một định lý về các không gian tôpô, các điểm và các tập mở. @thm:hits-circle-suspension là một định lý về các kiểu, các ánh xạ và các đường, được chứng minh từ các quy tắc. Một mô hình có thể đọc các kiểu như các không gian, nhưng một điều đúng trong một mô hình không cho một chứng minh từ các quy tắc.
:::

## Bài tập

::: solution exr:hits-circle-double
Đặt $d := \mathrm{rec}_{S^1}(\mathrm{base}, \mathrm{loop} \bullet \mathrm{loop})$, theo @lem:hits-circle-rec. Khi đó $d(\mathrm{base}) \equiv \mathrm{base}$, và $\beta'_{S^1}(\mathrm{base}, \mathrm{loop} \bullet \mathrm{loop}) : \mathrm{ap}_d(\mathrm{loop}) = \mathrm{loop} \bullet \mathrm{loop}$. Bây giờ có các đường
$$ \mathrm{ap}_d(\mathrm{loop}^{-1}) = \mathrm{ap}_d(\mathrm{loop})^{-1} = (\mathrm{loop} \bullet \mathrm{loop})^{-1} = \mathrm{loop}^{-1} \bullet \mathrm{loop}^{-1}. $$
Đường thứ nhất là phần 2 của @prop:pths-ap-laws. Đường thứ hai là $\mathrm{ap}$ của hàm $q \mapsto q^{-1}$ trên $\beta'_{S^1}$. Đường thứ ba là @exr:pths-inverse-concat.
:::

::: solution exr:hits-suspension-small
Kiểu $\Sigma \mathbf{0}$. Định nghĩa $\varphi : \Sigma \mathbf{0} \to \mathbf{2}$ nhờ đệ quy, với $\mathrm{N} \mapsto 0_{\mathbf{2}}$ và $\mathrm{S} \mapsto 1_{\mathbf{2}}$. Họ đường trên $\mathbf{0}$ được cho bởi hàm khử của $\mathbf{0}$. Định nghĩa $\psi : \mathbf{2} \to \Sigma \mathbf{0}$ nhờ quy nạp, với $0_{\mathbf{2}} \mapsto \mathrm{N}$ và $1_{\mathbf{2}} \mapsto \mathrm{S}$. Khi đó $\varphi(\psi(t)) \equiv t$ trong cả hai trường hợp của $t$, nên quy nạp theo $t$ cho một đồng luân với giá trị $\mathrm{refl}$. Với $\psi(\varphi(x)) = x$, ta dùng quy nạp trên $\Sigma \mathbf{0}$. Trên $\mathrm{N}$ và trên $\mathrm{S}$, hai vế trùng nhau theo phán đoán, và ta lấy $\mathrm{refl}$. Các đường nằm trên $\mathrm{merid}(a)$ với $a : \mathbf{0}$ có được từ hàm khử của $\mathbf{0}$. Phần 2 của @lem:eqvt-biinv-inverse cho $\Sigma \mathbf{0} \simeq \mathbf{2}$.

Kiểu $\Sigma \mathbf{1}$. Tâm là $\mathrm{N}$. Ta dựng $K : \prod_{x : \Sigma \mathbf{1}} (\mathrm{N} = x)$ nhờ quy nạp. Đặt $K(\mathrm{N}) := \mathrm{refl}_{\mathrm{N}}$ và $K(\mathrm{S}) := \mathrm{merid}(\star)$. Ở phía trên $\mathrm{merid}(a)$, ta cần một đường $\mathrm{transport}^{x \mapsto \mathrm{N} = x}(\mathrm{merid}(a), \mathrm{refl}) = \mathrm{merid}(\star)$, và nhờ quy nạp theo $a : \mathbf{1}$, ta có thể lấy $a \equiv \star$. Vế trái là $\mathrm{refl} \bullet \mathrm{merid}(\star)$ theo phần 2 của @thm:pths-transport-paths, và $\mathrm{lu}$ đưa nó về $\mathrm{merid}(\star)$.
:::

::: solution exr:hits-pushout-empty
Viết $X$ cho đối tích thớ của $B \leftarrow \mathbf{0} \rightarrow C$. Định nghĩa $\varphi : X \to B + C$ nhờ đệ quy, với $\mathrm{inl}(b) \mapsto \mathrm{inl}(b)$ và $\mathrm{inr}(c) \mapsto \mathrm{inr}(c)$. Họ đường trên $\mathbf{0}$ có được từ hàm khử của $\mathbf{0}$. Định nghĩa $\psi : B + C \to X$ nhờ quy nạp trên tổng, với cùng các công thức đó. Khi đó $\varphi(\psi(z)) \equiv z$ trong cả hai trường hợp của $z$, nên quy nạp theo $z$ cho một đồng luân. Với $\psi(\varphi(x)) = x$, ta dùng quy nạp trên $X$. Trên $\mathrm{inl}(b)$ và trên $\mathrm{inr}(c)$, hai vế trùng nhau theo phán đoán, và ta lấy $\mathrm{refl}$. Các đường nằm trên $\mathrm{glue}(a)$ với $a : \mathbf{0}$ có được từ hàm khử của $\mathbf{0}$. Phần 2 của @lem:eqvt-biinv-inverse kết thúc chứng minh, và chứng minh này không dùng tiên đề nào.
:::

::: solution exr:hits-pushout-identity
Viết $X := B \sqcup^A_{f, \mathrm{id}} A$, một kiểu của $\mathcal{U}_i$. Với $Y : \mathcal{U}_i$, đặt $\rho_Y(t) := t \circ \mathrm{inl}$, một ánh xạ $(X \to Y) \to (B \to Y)$. Trước hết ta chứng minh rằng $\rho_Y$ là một tương đương.

Ánh xạ $\rho_Y$ có được bằng cách nối ánh xạ $\varphi$ của phần 2 trong @thm:hits-pushout-universal với phép chiếu $(h, k, G) \mapsto h$. Ở đây
$$ \mathrm{cocone}(Y) \equiv \sum_{h : B \to Y} \ \sum_{k : A \to Y} \ \prod_{a : A} \bigl( h(f(a)) = k(a) \bigr). $$
Với $h$ cố định, các cặp $(k, G)$ tạo thành một kiểu co rút được, theo phần 2 của @lem:hits-contract-base với $E := A$, họ hằng với giá trị $Y$ và $u := h \circ f$. Phép chiếu thứ nhất của một kiểu Σ có các thớ co rút được là một tương đương, theo @prop:eqvt-fibre-projection và phần 2 của @thm:eqvt-contractible-fibres. Vậy $\rho_Y$ là hợp thành của hai tương đương.

Bây giờ áp dụng @lem:hits-yoneda với $X' := B$ và $e_Y := \rho_Y$. Tính tự nhiên đúng theo phán đoán, vì $h \circ \rho_Y(t) \equiv h \circ t \circ \mathrm{inl} \equiv \rho_Z(h \circ t)$. Trong chứng minh của bổ đề, $r := e_X(\mathrm{id}_X) \equiv \mathrm{inl}$, và $r$ là một nghịch đảo của $s$ kèm hai đồng luân. Vậy $\mathrm{inl}$ có một nghịch đảo kèm hai đồng luân, và nó là một tương đương theo phần 2 của @lem:eqvt-biinv-inverse. Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_i$.
:::

::: solution exr:hits-join-small
Phép nối $A * \mathbf{0}$ là đối tích thớ của $A \leftarrow A \times \mathbf{0} \rightarrow \mathbf{0}$. Định nghĩa $\varphi : A * \mathbf{0} \to A$ nhờ đệ quy, với $\mathrm{inl}(a) \mapsto a$. Các giá trị trên $\mathrm{inr}(z)$ và các đường nằm trên $\mathrm{glue}(a, z)$ có được từ hàm khử của $\mathbf{0}$ tại $z$. Đặt $\psi := \mathrm{inl} : A \to A * \mathbf{0}$. Khi đó $\varphi(\psi(a)) \equiv a$. Với $\psi(\varphi(x)) = x$, ta dùng quy nạp trên phép nối: $\mathrm{refl}$ trên $\mathrm{inl}(a)$, và hàm khử của $\mathbf{0}$ trên $\mathrm{inr}(z)$ và ở phía trên $\mathrm{glue}(a, z)$. Vậy $A * \mathbf{0} \simeq A$.

Phép nối $A * \mathbf{1}$ có tâm $\mathrm{inr}(\star)$. Ta dựng $K : \prod_x (\mathrm{inr}(\star) = x)$ nhờ quy nạp. Đặt $K(\mathrm{inl}(a)) := \mathrm{glue}(a, \star)^{-1}$, và $K(\mathrm{inr}(u)) := \mathrm{refl}$ nhờ quy nạp theo $u : \mathbf{1}$. Ở phía trên $\mathrm{glue}(a, u)$, ta dùng quy nạp theo $u$, và ta cần
$$ \mathrm{transport}^{x \mapsto \mathrm{inr}(\star) = x}(\mathrm{glue}(a, \star), \mathrm{glue}(a, \star)^{-1}) = \mathrm{refl}. $$
Theo phần 2 của @thm:pths-transport-paths, vế trái là $\mathrm{glue}(a, \star)^{-1} \bullet \mathrm{glue}(a, \star)$, và luật nghịch đảo kết thúc chứng minh.
:::

::: solution exr:hits-cofiber-unit
Đối thớ của $!_A$ là đối tích thớ của span $\mathbf{1} \leftarrow A \rightarrow \mathbf{1}$ với ánh xạ $!_A$ ở cả hai bên. Đây là span của @def:hits-suspension, nên $C_{!_A}$ và $\Sigma A$ là cùng một kiểu theo định nghĩa.

Đối thớ của $\mathrm{id}_A$ là $\mathbf{1} \sqcup^A_{!_A, \mathrm{id}} A$. Theo @exr:hits-pushout-identity với $f := !_A$, ánh xạ $\mathrm{inl} : \mathbf{1} \to C_{\mathrm{id}_A}$ là một tương đương. Vậy $C_{\mathrm{id}_A}$ là một cái co rút của kiểu co rút được $\mathbf{1}$, và nó co rút được theo @prop:eqvt-retract-contractible.
:::

::: solution exr:hits-wedge-maps
Vế trái là $\sum_{t : A \vee B \to C} (t(\mathrm{inl}(a_0)) = c_0)$. Phần 2 của @prop:hits-joins-maps đưa $t$ tới $(h, k, G)$ với $h \equiv t \circ \mathrm{inl}$, nên $t(\mathrm{inl}(a_0)) \equiv h(a_0)$. Nhờ phần 1 của @prop:eqvt-type-formers và @thm:eqvt-adjointify, vế trái tương đương với kiểu của các bộ $(h, k, G, h_0)$ với
$$ h : A \to C, \quad k : B \to C, \quad G : h(a_0) = k(b_0), \quad h_0 : h(a_0) = c_0. $$
Vế phải là kiểu của các cặp $((h, h_0), (k, k_0))$ với $k_0 : k(b_0) = c_0$. Định nghĩa
$$ \mu(h, k, G, h_0) := \bigl((h, h_0), (k, G^{-1} \bullet h_0)\bigr), \qquad \nu((h, h_0), (k, k_0)) := (h, k, h_0 \bullet k_0^{-1}, h_0). $$
Khi đó $\nu(\mu(h, k, G, h_0)) \equiv (h, k, h_0 \bullet (G^{-1} \bullet h_0)^{-1}, h_0)$. Theo @exr:pths-inverse-concat, luật $(q^{-1})^{-1} = q$, tính kết hợp và luật nghịch đảo, $h_0 \bullet (G^{-1} \bullet h_0)^{-1} = h_0 \bullet h_0^{-1} \bullet G = G$. Cũng như vậy, $\mu(\nu(\ldots))$ có thành phần cuối là $(h_0 \bullet k_0^{-1})^{-1} \bullet h_0 = k_0 \bullet h_0^{-1} \bullet h_0 = k_0$. Cùng với @thm:pths-sigma-paths, các đường này cho hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse kết thúc chứng minh. Chứng minh dùng tính ngoại diên của hàm, qua @prop:hits-joins-maps.
:::

::: solution exr:hits-interval-funext
1. Kiểu $I$ là đối tích thớ của $\mathbf{1} \leftarrow \mathbf{1} \rightarrow \mathbf{1}$, tức là $\Sigma \mathbf{1}$ theo @def:hits-suspension, với $0 \equiv \mathrm{N}$, $1 \equiv \mathrm{S}$ và $\mathrm{seg} \equiv \mathrm{merid}(\star)$. Nó co rút được theo @exr:hits-suspension-small.
2. Với $x : A$, đặt $k_x := \mathrm{rec}_{\sqcup}(\lambda u.\, f(x), \lambda u.\, g(x), \lambda u.\, H(x)) : I \to B$. Các quy tắc trên các điểm cho $k_x(0) \equiv f(x)$ và $k_x(1) \equiv g(x)$. Đặt $k(i) := \lambda x.\, k_x(i)$, một ánh xạ $I \to (A \to B)$. Khi đó $k(0) \equiv \lambda x.\, f(x) \equiv f$ theo quy tắc η, và $k(1) \equiv g$. Vậy $\mathrm{ap}_k(\mathrm{seg})$ là một đường $f = g$. Phép dựng chỉ dùng các quy tắc của $I$, nên nó không cần tính ngoại diên của hàm và không cần tính đơn trị.

Ảnh của đường này qua $\mathrm{happly}$ là $H$. Thật vậy, $\mathrm{happly}(q)(x) = \mathrm{ap}_{\lambda h.\, h(x)}(q)$ nhờ quy nạp đường theo $q$. Phần 3 của @prop:pths-ap-laws cho $\mathrm{ap}_{\lambda h.\, h(x)}(\mathrm{ap}_k(\mathrm{seg})) = \mathrm{ap}_{k_x}(\mathrm{seg})$, vì hợp thành của $k$ và $\lambda h.\, h(x)$ là $k_x$ theo các phán đoán. Khi đó $\beta'_{\sqcup}(\star)$ cho $H(x)$.
:::

::: solution exr:hits-pushout-cobase
Viết $X := B \sqcup^A C$ trong $\mathcal{U}_i$. Với $Y : \mathcal{U}_i$, ánh xạ $t \mapsto t \circ \mathrm{inr}$ có được bằng cách nối $\varphi$ của phần 2 trong @thm:hits-pushout-universal với phép chiếu $(h, k, G) \mapsto k$, sau một phép đổi thứ tự. Cố định $k : C \to Y$. Thớ là
$$ \sum_{h : B \to Y} \ \prod_{a : A} \bigl( h(f(a)) = k(g(a)) \bigr). $$
Ánh xạ $h \mapsto h \circ f$ là một tương đương $(B \to Y) \simeq (A \to Y)$, theo @cor:uafe-precompose với một họ hằng. Theo phần 1 của @prop:eqvt-type-formers và @thm:eqvt-adjointify, thớ này tương đương với $\sum_{h' : A \to Y} \prod_{a : A} (h'(a) = k(g(a)))$. Phép lấy nghịch đảo của một đường, @cor:uafe-pi-fibrewise và @thm:eqvt-total biến kiểu này thành $\sum_{h'} \prod_{a} (k(g(a)) = h'(a))$. Kiểu mới co rút được theo phần 2 của @lem:hits-contract-base với $u := k \circ g$. Vậy phép chiếu là một tương đương, và $t \mapsto t \circ \mathrm{inr}$ cũng vậy.

Phần còn lại là lập luận của @exr:hits-pushout-identity với $\mathrm{inr}$ thay cho $\mathrm{inl}$. Trong @lem:hits-yoneda với $X' := C$ và $e_Y(t) := t \circ \mathrm{inr}$, tính tự nhiên đúng theo phán đoán, và ánh xạ $r$ của bổ đề là $\mathrm{inr}$. Vậy $\mathrm{inr}$ là một tương đương. Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_i$.
:::

::: solution exr:hits-circle-families
Phần thứ nhất. Theo phần 2 của @thm:hits-circle-universal với $A := \mathcal{U}_i$ và $j := i + 1$, ánh xạ $F \mapsto (F(\mathrm{base}), \mathrm{ap}_F(\mathrm{loop}))$ là một tương đương $(S^1 \to \mathcal{U}_i) \simeq \sum_{X : \mathcal{U}_i} (X = X)$. Tiên đề đơn trị cho $\mathcal{U}_i$ cho thấy $\mathrm{ua}$ là một tương đương $(X \simeq X) \to (X = X)$ với mỗi $X$. Theo phần 1 của @thm:eqvt-total, $\mathrm{tot}(\mathrm{ua})$ là một tương đương $\sum_X (X \simeq X) \simeq \sum_X (X = X)$. Hợp thành của ánh xạ thứ nhất với một nghịch đảo của $\mathrm{tot}(\mathrm{ua})$ là tương đương mà ta cần. Nghịch đảo của nó đưa $(X, e)$ tới một ánh xạ bằng $\mathrm{rec}_{S^1}(X, \mathrm{ua}(e)) \equiv P_{(X, e)}$.

Phần thứ hai. Viết $P := P_{(X, e)}$. Theo phần 1 của @thm:hits-circle-universal, các lát cắt của $P$ tương đương với $\sum_{x : X} (x =^P_{\mathrm{loop}} x)$, tức là với các cặp gồm $x$ và một đường $\mathrm{transport}^P(\mathrm{loop}, x) = x$. Giống như với $\tau_a(u)$ trong @sec:hits-flattening, với $\beta'_{S^1}(X, \mathrm{ua}(e))$ thay cho $\pi(a)$, có một đường $\tau(x) : \mathrm{transport}^P(\mathrm{loop}, x) = e(x)$. Ánh xạ $q \mapsto \tau(x)^{-1} \bullet q$ là một tương đương $(\mathrm{transport}^P(\mathrm{loop}, x) = x) \simeq (e(x) = x)$, với nghịch đảo $q' \mapsto \tau(x) \bullet q'$. Phần 1 của @thm:eqvt-total kết thúc chứng minh. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$ và tính ngoại diên của hàm.
:::

::: solution exr:hits-cycles
Viết $P := P_{(\mathrm{Fin}(5), \sigma)}$ và gọi $\tau(x) : \mathrm{transport}^P(\mathrm{loop}, x) = \sigma(x)$ là đường trong @exr:hits-circle-families.

Cùng một chu trình. Theo @thm:pths-sigma-paths, $\mathrm{pair}^=(\mathrm{loop}, \tau(x))$ là một đường $(\mathrm{base}, x) = (\mathrm{base}, \sigma(x))$ trong $T$. Phép nối các đường cho các đường từ $(\mathrm{base}, 0)$ tới $(\mathrm{base}, 1)$, và từ $(\mathrm{base}, 2)$ tới $(\mathrm{base}, 3)$ và tới $(\mathrm{base}, 4)$. Khi đó phép lấy nghịch đảo và phép nối các đường cho một đường với mọi $x$ và $y$ nằm trong cùng một chu trình.

Hai chu trình khác nhau. Gọi $h : \mathrm{Fin}(5) \to \mathbf{2}$ là ánh xạ đưa $0$ và $1$ tới $0_{\mathbf{2}}$, và đưa $2$, $3$ và $4$ tới $1_{\mathbf{2}}$. Với mỗi phần tử đóng $u$ trong năm phần tử đóng, ta có $h(\sigma(u)) \equiv h(u)$. Đặt $R(z) := P(z) \to \mathbf{2}$. Xét từng trường hợp của $u$, ta có một họ
$$ w(u) := \mathrm{ap}_h(\tau(u))^{-1} : h(u) = h(\mathrm{transport}^P(\mathrm{loop}, u)). $$
Phần 1 của @lem:hits-over-functions biến $w$ thành một đường $\ell := L_{\mathrm{loop}}^{-1}(w) : h =^R_{\mathrm{loop}} h$. Đặt $s := \mathrm{ind}_{S^1}(h, \ell) : \prod_{z : S^1} R(z)$ và $c((z, u)) := s(z)(u)$, một ánh xạ $T \to \mathbf{2}$. Khi đó $c((\mathrm{base}, x)) \equiv h(x)$. Một đường $q : (\mathrm{base}, x) = (\mathrm{base}, y)$ cho $\mathrm{ap}_c(q) : h(x) = h(y)$. Nếu $x \in \{0, 1\}$ và $y \in \{2, 3, 4\}$ thì đây là một đường $0_{\mathbf{2}} = 1_{\mathbf{2}}$, và @prop:mltt-true-false cho một phần tử của $\mathbf{0}$. Với thứ tự ngược lại, trước hết ta lấy nghịch đảo của đường. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$ và tính ngoại diên của hàm.

Chương trình dựng bộ đối cân bằng của $\mathrm{id}$ và một hoán vị thành một đồ thị với $2n$ đỉnh và $2n$ cạnh, và tính các số Betti của đồ thị này. Chương trình đếm các chu trình của hoán vị và các thành phần liên thông của đồ thị có một cạnh từ $x$ tới $p(x)$.

```go file=examples/F11/pushouts/pushouts.go region=torus
// Cycles returns the number of cycles of the permutation p, fixed points included.
func Cycles(p []int) int {
    seen := make([]bool, len(p))
    n := 0
    for i := range p {
        if seen[i] {
            continue
        }
        n++
        for j := i; !seen[j]; j = p[j] {
            seen[j] = true
        }
    }
    return n
}

// TorusComponents returns the number of components of the graph with the vertices {0..n-1} and an edge from x to
// p[x] for each x: the picture of the mapping torus of p, cut at the base point.
func TorusComponents(p []int) int {
    u := NewUnionFind(len(p))
    for x, y := range p {
        u.Union(x, y)
    }
    return u.Classes()
}

// Coequalizer returns the complex of the coequalizer of id and p on Fin(n), the pushout of
// Fin(n) <-[id, p]- Fin(n) + Fin(n) -fold-> Fin(n).
func Coequalizer(p []int) Complex {
    n := len(p)
    left := make([]int, 2*n)
    fold := make([]int, 2*n)
    for x := range n {
        left[x], left[n+x] = x, p[x]
        fold[x], fold[n+x] = x, x
    }
    return Pushout(DiscreteMap(left, n), DiscreteMap(fold, n))
}
```

Phép kiểm thử chọn 1000 hoán vị ngẫu nhiên của nhiều nhất 8 điểm. Với mỗi hoán vị, nó kiểm tra rằng số chu trình, số thành phần liên thông và cả hai số Betti của bộ đối cân bằng trùng nhau.

```go file=examples/F11/pushouts/pushouts_test.go region=cycles
// Exercise exr:hits-cycles: the cycles of a permutation are the components of its mapping torus.
func TestCycles(t *testing.T) {
    sigma := []int{1, 0, 3, 4, 2}
    if Cycles(sigma) != 2 || TorusComponents(sigma) != 2 {
        t.Errorf("the permutation of ex:hits-two-cycles has %d cycles", Cycles(sigma))
    }
    r := rand.New(rand.NewPCG(6, 7))
    for trial := range 1000 {
        n := 1 + r.IntN(8)
        p := r.Perm(n)
        c := Cycles(p)
        b := Betti(Coequalizer(p))
        if TorusComponents(p) != c || !slices.Equal(b, []int{c, c}) {
            t.Fatalf("trial %d: p = %v has %d cycles, components %d, Betti %v", trial, p, c, TorusComponents(p), b)
        }
    }
}
```

Chương trình chỉ đếm trên hình vẽ. Chứng minh ở trên mới là phát biểu trong lý thuyết kiểu.
:::

::: solution exr:hits-join-graph
Các đỉnh là $\mathrm{inl}(i)$ với $i < m$ và $\mathrm{inr}(j)$ với $j < n$, nên có $m + n$ đỉnh. Các cạnh là $\mathrm{glue}(i, j)$, mỗi cặp cho một cạnh, nên có $mn$ cạnh. Đồ thị là đồ thị hai phía đầy đủ $K_{m, n}$. Với $m, n \ge 1$, nó liên thông: mỗi $\mathrm{inl}(i)$ được nối với $\mathrm{inr}(0)$, và mỗi $\mathrm{inr}(j)$ được nối với $\mathrm{inl}(0)$. Một đồ thị liên thông với $V$ đỉnh và $E$ cạnh có $E - V + 1$ chu trình độc lập: một cây khung có $V - 1$ cạnh, và mỗi cạnh khác khép kín một chu trình. Ở đây $mn - m - n + 1 = (m - 1)(n - 1)$.

Chương trình dựng phép nối dưới dạng trụ ánh xạ kép của hai phép chiếu. Quy tắc biên của nó là $\partial(e \times I) = (\partial e) \times I + (-1)^k (g(e) - f(e))$ với một $k$-ô $e$.

```go file=examples/F11/pushouts/pushouts.go region=cylinder
// Pushout returns the double mapping cylinder of B <-f- A -g-> C. Its cells are the cells of B, then the cells of
// C, then a (k+1)-cell e x I for each k-cell e of A, with the boundary (de) x I + (-1)^k (g(e) - f(e)).
func Pushout(f, g Map) Complex {
    a, b, c := f.From, f.To, g.To
    top := max(len(b.Dim), len(c.Dim), len(a.Dim)+1)
    p := Complex{Dim: make([]int, top), Bd: make([][][]int, top)}
    for k := range p.Dim {
        p.Dim[k] = b.dim(k) + c.dim(k) + a.dim(k-1)
    }
    for k := 1; k < top; k++ {
        m := zeros(p.Dim[k], p.Dim[k-1])
        bb, cb := b.bd(k), c.bd(k)
        for i := range b.dim(k) {
            copy(m[i][:b.dim(k-1)], bb[i])
        }
        for i := range c.dim(k) {
            copy(m[b.dim(k)+i][b.dim(k-1):b.dim(k-1)+c.dim(k-1)], cb[i])
        }
        sign := 1
        if (k-1)%2 == 1 {
            sign = -1
        }
        ab, fk, gk := a.bd(k-1), f.at(k-1), g.at(k-1)
        off := b.dim(k-1) + c.dim(k-1)
        for i := range a.dim(k - 1) {
            row := m[b.dim(k)+c.dim(k)+i]
            for j := range a.dim(k - 2) {
                row[off+j] += ab[i][j]
            }
            for j := range b.dim(k - 1) {
                row[j] -= sign * fk[i][j]
            }
            for j := range c.dim(k - 1) {
                row[b.dim(k-1)+j] += sign * gk[i][j]
            }
        }
        p.Bd[k] = m
    }
    return p
}
```

Các số Betti có được từ hạng của các ma trận biên trên trường số hữu tỉ.

```go file=examples/F11/pushouts/pushouts.go region=betti
// Betti returns the rational Betti numbers b_k = dim C_k - rank d_k - rank d_(k+1), with trailing zeros removed.
func Betti(x Complex) []int {
    out := make([]int, len(x.Dim))
    for k := range x.Dim {
        out[k] = x.Dim[k] - Rank(x.bd(k)) - Rank(x.bd(k+1))
    }
    for len(out) > 1 && out[len(out)-1] == 0 {
        out = out[:len(out)-1]
    }
    return out
}
```

```go file=examples/F11/pushouts/pushouts_test.go region=joingraph
// Exercise exr:hits-join-graph: Fin(m) * Fin(n) has m+n vertices, mn edges and (m-1)(n-1) independent cycles.
func TestJoinGraph(t *testing.T) {
    for m := 1; m <= 5; m++ {
        for n := 1; n <= 5; n++ {
            j := Join(Discrete(m), Discrete(n))
            if !slices.Equal(j.Dim, []int{m + n, m * n}) {
                t.Errorf("cells of Fin(%d) * Fin(%d) = %v", m, n, j.Dim)
            }
            want := []int{1, (m - 1) * (n - 1)}
            if (m-1)*(n-1) == 0 {
                want = []int{1}
            }
            if got := Betti(j); !slices.Equal(got, want) {
                t.Errorf("Betti(Fin(%d) * Fin(%d)) = %v, want %v", m, n, got, want)
            }
        }
    }
}
```

Cả 25 trường hợp đều đạt.
:::

::: solution exr:hits-euler
Gọi $a_k$, $b_k$ và $c_k$ là số các $k$-ô của $A$, $B$ và $C$. Trụ ánh xạ kép có các ô của $B$, các ô của $C$, và một $(k + 1)$-ô $e \times (0, 1)$ cho mỗi $k$-ô $e$ của $A$. Vậy nó có $b_k + c_k + a_{k-1}$ ô có số chiều $k$, và
$$ \chi(B \sqcup^A C) = \sum_k (-1)^k (b_k + c_k + a_{k-1}) = \chi(B) + \chi(C) - \chi(A). $$
Với $\Sigma A$, lấy $B := C := \mathbf{1}$: khi đó $\chi(\Sigma A) = 2 - \chi(A)$. Tích của hai ô có số chiều $i$ và $j$ là một ô có số chiều $i + j$, nên $\chi(A \times B) = \chi(A) \chi(B)$. Phép nối là đối tích thớ của $A \leftarrow A \times B \rightarrow B$, nên
$$ \chi(A * B) = \chi(A) + \chi(B) - \chi(A) \chi(B). $$
Với các mặt cầu, $\chi(S^n) = 1 + (-1)^n$, và $2 - \chi(S^n) = 1 - (-1)^n = \chi(S^{n+1})$. Ngoài ra, $\chi(S^1 * S^1) = 0 = \chi(S^3)$. Phép kiểm thử kiểm tra cả hai công thức trên một vài phức tế bào. Các công thức này nói về các phức tế bào hữu hạn. Chúng không chứng minh định lý nào của lý thuyết kiểu.

```go file=examples/F11/pushouts/pushouts_test.go region=euler
// Exercise exr:hits-euler: chi of a homotopy pushout, of a suspension and of a join.
func TestEuler(t *testing.T) {
    spaces := []Complex{Point(), Discrete(2), Discrete(3), circle(), Sphere(2), Join(circle(), Discrete(2))}
    for _, a := range spaces {
        if got, want := Euler(Suspension(a)), 2-Euler(a); got != want {
            t.Errorf("chi(Sigma %v) = %d, want %d", a.Dim, got, want)
        }
        for _, b := range spaces {
            if got, want := Euler(Join(a, b)), Euler(a)+Euler(b)-Euler(a)*Euler(b); got != want {
                t.Errorf("chi(%v * %v) = %d, want %d", a.Dim, b.Dim, got, want)
            }
        }
    }
}
```
:::

::: solution exr:hits-join-assoc
Tính đối xứng. Định nghĩa $s : A * B \to B * A$ nhờ đệ quy, với $\mathrm{inl}(a) \mapsto \mathrm{inr}(a)$, $\mathrm{inr}(b) \mapsto \mathrm{inl}(b)$ và $\mathrm{glue}(a, b) \mapsto \mathrm{glue}(b, a)^{-1}$. Cũng như vậy, định nghĩa $s' : B * A \to A * B$. Với $s' \circ s \sim \mathrm{id}$, ta dùng dạng của phép quy nạp cho các đồng luân đã nêu trong @sec:hits-pushouts, với $\mathrm{refl}$ trên $\mathrm{inl}(a)$ và trên $\mathrm{inr}(b)$. Hình vuông đòi hỏi $\mathrm{ap}_{s' \circ s}(\mathrm{glue}(a, b)) \bullet \mathrm{refl} = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{glue}(a, b))$. Theo các phần 2 và 3 của @prop:pths-ap-laws và các đường $\beta'_{\sqcup}$,
$$ \mathrm{ap}_{s' \circ s}(\mathrm{glue}(a, b)) = \mathrm{ap}_{s'}(\mathrm{glue}(b, a)^{-1}) = (\mathrm{glue}(a, b)^{-1})^{-1} = \mathrm{glue}(a, b). $$
Phần 4 của @prop:pths-ap-laws và $\mathrm{lu}$ cho vế phải. Với hợp thành kia, lập luận giống hệt, chỉ đổi chỗ $A$ và $B$. Vậy $A * B \simeq B * A$, và không dùng tiên đề nào.

Tính kết hợp. Với $Y : \mathcal{U}_i$, gọi $D(Y)$ là kiểu của các bộ $(h_A, h_B, h_C, p, q, r, \theta)$ với $h_A : A \to Y$, $h_B : B \to Y$, $h_C : C \to Y$ và
$$ \begin{aligned} &p : \prod_{a, b} h_A(a) = h_B(b), \quad q : \prod_{b, c} h_B(b) = h_C(c), \quad r : \prod_{a, c} h_A(a) = h_C(c), \\ &\theta : \prod_{a, b, c} p(a, b) \bullet q(b, c) = r(a, c). \end{aligned} $$
Với $t : Y \to Z$, gọi $D(t)$ là ánh xạ áp dụng $t$ vào ba ánh xạ và áp dụng $\mathrm{ap}_t$ vào $p$, $q$ và $r$. Trên $\theta$, nó cho $\mu_t(p, q) \bullet \mathrm{ap}_{\mathrm{ap}_t}(\theta(a, b, c))$, trong đó $\mu_t(p, q) : \mathrm{ap}_t(p) \bullet \mathrm{ap}_t(q) = \mathrm{ap}_t(p \bullet q)$ là nghịch đảo của đường trong phần 1 của @prop:pths-ap-laws. Vì phần 1 được chứng minh bằng quy nạp đường có gốc theo $q$, $\mu_t(p, \mathrm{refl})$ là $\mathrm{refl}$ theo quy tắc tính.

Các ánh xạ đi ra từ $A * (B * C)$. Phần 1 của @prop:hits-joins-maps, dùng hai lần, đưa $t$ tới $h_A$, $h_B$, $h_C$, họ $q$ cho $t \circ \mathrm{inr}$, và họ $G(a)(v) := \mathrm{ap}_t(\mathrm{glue}(a, v))$. Với $a$ cố định, $G(a)$ là một lát cắt của $v \mapsto h_A(a) = t(\mathrm{inr}(v))$. Phần 1 của @thm:hits-pushout-universal biến nó thành $p(a, -)$, $r(a, -)$ và các đường nằm trên $\mathrm{glue}(b, c)$. Cho $j : W \to V$ và $y : V$. Trong họ $z \mapsto y = j(z)$, phần 3 của @prop:pths-transport-laws và phần 2 của @thm:pths-transport-paths cho một đường $T(p', u) : \mathrm{transport}(p', u) = u \bullet \mathrm{ap}_j(p')$. Đường này là $\mathrm{refl}$ tại $p' \equiv \mathrm{refl}$, vì phần 2 là một phán đoán. Với $\delta : \prod_{v : W} (y = j(v))$ và $p' : v = v'$, đặt
$$ \omega'(\delta, p') := T(p', \delta(v))^{-1} \bullet \mathrm{apd}_\delta(p') : \delta(v) \bullet \mathrm{ap}_j(p') = \delta(v'). $$
Phép nối với $T^{-1}$ là một tương đương. Vậy một đường nằm trên $\mathrm{glue}(b, c)$ là một đường $p(a, b) \bullet q(b, c) = r(a, c)$, vì $q(b, c) \equiv \mathrm{ap}_{t \circ \mathrm{inr}}(\mathrm{glue}(b, c))$. Ở đây $j := t \circ \mathrm{inr}$, và $\theta(a, b, c) := \omega'(G(a), \mathrm{glue}(b, c))$. Các dữ liệu còn lại phụ thuộc vào $t \circ \mathrm{inr}$ chỉ qua $h_B$, $h_C$ và $q$. Vậy phần 1 của @prop:eqvt-type-formers, với @thm:eqvt-adjointify, đưa phép thay này qua tổng. Cùng với @cor:uafe-pi-fibrewise, @thm:eqvt-total và @prop:uafe-choice, điều này cho một tương đương tới $D(Y)$.

Các ánh xạ đi ra từ $(A * B) * C$. Cũng như vậy, $t$ cho $h_A$, $h_B$, $p$ và $h_C$, và với mỗi $c$, một lát cắt của $w \mapsto t(\mathrm{inl}(w)) = h_C(c)$. Phần 1 của @lem:hits-glue-square biến nó thành $r(-, c)$, $q(-, c)$ và các đường $p(a, b) = r(a, c) \bullet q(b, c)^{-1}$. Với các đường $e_1 : y_0 = y_1$, $e_2 : y_1 = y_2$ và $e_3 : y_0 = y_2$, định nghĩa
$$ \zeta_{e_2} : (e_1 = e_3 \bullet e_2^{-1}) \simeq (e_1 \bullet e_2 = e_3) $$
nhờ quy nạp đường có gốc theo $e_2$, với $e_3$ tự do. Tại $e_2 \equiv \mathrm{refl}$, cả hai kiểu là $e_1 = e_3$ theo quy tắc tính, và $\zeta_{\mathrm{refl}} := \mathrm{id}$. Vậy các đường ấy tương đương với các đường $p(a, b) \bullet q(b, c) = r(a, c)$, và ta lại được một tương đương tới $D(Y)$.

Phép so sánh. Như trong bước 2 của chứng minh @prop:hits-join-suspension, lấy các bộ
$$ \begin{aligned} d_0 &:= \bigl(\mathrm{inl}, \mathrm{inr} \circ \mathrm{inl}, \mathrm{inr} \circ \mathrm{inr}, \lambda a.\, \lambda b.\, \mathrm{glue}(a, \mathrm{inl}(b)), \ldots\bigr) \ \text{ trong } D(A * (B * C)), \\ d'_0 &:= \bigl(\mathrm{inl} \circ \mathrm{inl}, \mathrm{inl} \circ \mathrm{inr}, \mathrm{inr}, \lambda a.\, \lambda b.\, \mathrm{ap}_{\mathrm{inl}}(\mathrm{glue}(a, b)), \ldots\bigr) \ \text{ trong } D((A * B) * C). \end{aligned} $$
Trong $d_0$, phần còn lại là $q := \lambda b.\, \lambda c.\, \mathrm{ap}_{\mathrm{inr}}(\mathrm{glue}(b, c))$, $r := \lambda a.\, \lambda c.\, \mathrm{glue}(a, \mathrm{inr}(c))$, và $\theta := \omega'(\mathrm{glue}(a, -), \mathrm{glue}(b, c))$ với $j := \mathrm{inr}$. Trong $d'_0$, phần còn lại là $q := \lambda b.\, \lambda c.\, \mathrm{glue}(\mathrm{inr}(b), c)$, $r := \lambda a.\, \lambda c.\, \mathrm{glue}(\mathrm{inl}(a), c)$, và $\theta := \zeta_{q(b, c)}(\omega(\gamma'_c, \mathrm{glue}(a, b)))$ với $\gamma'_c := \lambda w.\, \mathrm{glue}(w, c)$. Đặt $\alpha_Y(t) := D(t)(d_0)$ và $\alpha'_Y(t) := D(t)(d'_0)$.

Còn lại ba điều phải kiểm tra, và mỗi điều lặp lại một bước của chứng minh @prop:hits-join-suspension. Trước hết ta cần hai công cụ. Với $H : u = u'$ và $K : v = v'$, trong đó $u, u' : y_0 = y_1$ và $v, v' : y_1 = y_2$, định nghĩa $\mathrm{hc}(H, K) : u \bullet v = u' \bullet v'$ nhờ quy nạp đường theo $H$ và $K$. Giá trị của nó là $\mathrm{hc}(\mathrm{refl}, \mathrm{refl}) := \mathrm{refl}$. Nếu $v \equiv v' \equiv \mathrm{refl}$ thì $\mathrm{hc}(H, \mathrm{refl})$ có kiểu $u = u'$ của $H$. Trong trường hợp này, quy nạp đường theo $H$, với cả hai đầu mút tự do, cho $\mathrm{hc}(H, \mathrm{refl}) = H$. Với các ánh xạ $t_1 : V \to V'$ và $t_2 : V' \to Y$, viết $\lambda(e) : \mathrm{ap}_{t_2 \circ t_1}(e) = \mathrm{ap}_{t_2}(\mathrm{ap}_{t_1}(e))$ cho nghịch đảo của đường trong phần 3 của @prop:pths-ap-laws. Nó là $\mathrm{refl}$ tại $e \equiv \mathrm{refl}$.

Để cho một đường giữa hai bộ của $D(Y)$ có cùng ba ánh xạ, chỉ cần đưa ra các đồng luân $H : p \sim p'$, $K : q \sim q'$, $M : r \sim r'$ và các đường
$$ \theta(a, b, c) \bullet M(a, c) = \mathrm{hc}(H(a, b), K(b, c)) \bullet \theta'(a, b, c). $$
Lý do như sau. Sau phép currying (phần 4 của @cor:uafe-universal-dependent), phần 2 của @lem:hits-contract-base với $E := A \times B$ cho thấy kiểu của các cặp $(p', H)$ co rút được. Cũng như vậy, các cặp $(q', K)$ và các cặp $(r', M)$ tạo thành các kiểu co rút được. Vậy quy nạp theo các cặp này, như trong chứng minh của @prop:hits-pushout-equivalence, đưa khẳng định về trường hợp mà $H$, $K$ và $M$ là hằng tại $\mathrm{refl}$. Ở đó, các đường là $\theta(a, b, c) = \mathrm{refl} \bullet \theta'(a, b, c)$. Cùng với $\mathrm{lu}$ và tính ngoại diên của hàm, chúng cho $\theta = \theta'$, và do đó cho một đường giữa các bộ.

Thứ nhất, $D(t' \circ t)(d) = D(t')(D(t)(d))$. Ba ánh xạ trùng nhau theo quy tắc tính. Lấy $H := \lambda \circ p$, $K := \lambda \circ q$ và $M := \lambda \circ r$, với $t_1 := t$ và $t_2 := t'$. Hình vuông tại $a, b, c$ chỉ liên quan tới các đường $p(a, b)$, $q(b, c)$, $r(a, c)$ và $\theta(a, b, c)$, nên ta chứng minh nó cho mọi đường có các kiểu này. Quy nạp đường có gốc theo $\theta(a, b, c)$, với $r(a, c)$ tự do, cho $r(a, c) \equiv p(a, b) \bullet q(b, c)$ và $\theta(a, b, c) \equiv \mathrm{refl}$. Khi đó quy nạp đường có gốc theo $q(b, c)$ rồi theo $p(a, b)$, mỗi lần với đầu mút tự do, đưa cả hai vế về $\mathrm{refl}$. Như trong bước 2, điều này cho các điều kiện của @cor:hits-yoneda-data.

Thứ hai, $\alpha_Y$ đồng luân với tương đương cho $A * (B * C)$. Cho $j : W \to V$, $\delta : \prod_{v : W} (y = j(v))$, $p' : v = v'$ và $t : V \to Y$. Đặt $t\delta := \lambda v.\, \mathrm{ap}_t(\delta(v))$, và lấy $\lambda$ với $t_1 := j$ và $t_2 := t$. Khi đó có một đường
$$ \omega'(t\delta, p') = \mathrm{hc}(\mathrm{refl}, \lambda(p')) \bullet \bigl(\mu_t \bullet \mathrm{ap}_{\mathrm{ap}_t}(\omega'(\delta, p'))\bigr), $$
với $\mu_t := \mu_t(\delta(v), \mathrm{ap}_j(p'))$. Ta dùng quy nạp đường có gốc theo $p'$. Tại $p' \equiv \mathrm{refl}$, các đường $T$, $\lambda(p')$ và $\mu_t$ là $\mathrm{refl}$, và $\mathrm{apd}(\mathrm{refl}) \equiv \mathrm{refl}$. Vậy cả hai vế tính ra $\mathrm{refl}$. Bây giờ lấy $j := \mathrm{inr}$, $\delta := \mathrm{glue}(a, -)$ và $p' := \mathrm{glue}(b, c)$. Hai bộ trùng nhau trên ba ánh xạ, trên $p$ và trên $r$ theo quy tắc tính. Vậy đường này là hình vuông ứng với $H$ và $M$ là hằng tại $\mathrm{refl}$, và với $K(b, c) := \lambda(\mathrm{glue}(b, c))$.

Thứ ba, $\alpha'_Y$ đồng luân với tương đương cho $(A * B) * C$. Phần 2 của @lem:hits-glue-square, với $j := \mathrm{inl}$, $y := \mathrm{inr}(c)$, $\gamma := \gamma'_c$ và $p := \mathrm{glue}(a, b)$, cho
$$ \omega(t\gamma'_c, p) \bullet K_0 = \lambda(p) \bullet \mathrm{ap}_{\mathrm{ap}_t}(\omega(\gamma'_c, p)). $$
Ở đây $K_0$ là đường $K$ của bổ đề đó, và ta cần cùng sự kiện này sau khi áp dụng $\zeta$. Vậy cho $e_1 : y_0 = y_1$, $e_2 : y_1 = y_2$ và $e_3 : y_0 = y_2$ là các đường trong $V$. Cho $x : e_1 = e_3 \bullet e_2^{-1}$, $\hat e : t(y_0) = t(y_1)$ và $H : \hat e = \mathrm{ap}_t(e_1)$. Cho $z : \hat e = \mathrm{ap}_t(e_3) \bullet \mathrm{ap}_t(e_2)^{-1}$ với $z \bullet K_0 = H \bullet \mathrm{ap}_{\mathrm{ap}_t}(x)$. Khi đó
$$ \zeta_{\mathrm{ap}_t(e_2)}(z) = \mathrm{hc}(H, \mathrm{refl}) \bullet \bigl(\mu_t(e_1, e_2) \bullet \mathrm{ap}_{\mathrm{ap}_t}(\zeta_{e_2}(x))\bigr). $$
Ta dùng quy nạp đường có gốc theo $e_2$, cho mọi $e_3$, $x$, $z$ và mọi đường của giả thiết. Vậy ta lấy $e_2 \equiv \mathrm{refl}$. Ở đó $K_0$ và $\mu_t(e_1, \mathrm{refl})$ là $\mathrm{refl}$, vì các phần 1 và 2 của @prop:pths-ap-laws là $\mathrm{refl}$ tại $\mathrm{refl}$. Cả hai ánh xạ $\zeta$ là ánh xạ đồng nhất. Vậy đích là $z = \mathrm{hc}(H, \mathrm{refl}) \bullet (\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{ap}_t}(x))$. Đích này suy ra từ giả thiết, từ $\mathrm{hc}(H, \mathrm{refl}) = H$ và từ $\mathrm{lu}$. Bây giờ lấy $e_1 := \mathrm{ap}_{\mathrm{inl}}(\mathrm{glue}(a, b))$, $e_2 := \mathrm{glue}(\mathrm{inr}(b), c)$, $e_3 := \mathrm{glue}(\mathrm{inl}(a), c)$ và $H := \lambda(\mathrm{glue}(a, b))$. Điều này cho hình vuông ứng với $H$ này, và với $K$ và $M$ là hằng tại $\mathrm{refl}$.

Khi đó @cor:hits-yoneda-data cho $(A * B) * C \simeq A * (B * C)$. Chứng minh dùng tính ngoại diên của hàm và không dùng tính đơn trị.
:::

::: solution exr:hits-cofiber-wedge
Viết $g := \mathrm{glue}(\star) : \mathrm{inl}(a_0) = \mathrm{inr}(b_0)$ trong $A \vee B$, và $X$ cho đối thớ của $\mathrm{inl}$. Đối thớ này có các điểm $\mathrm{inl}(\star)$ và $\mathrm{inr}(y)$ với $y : A \vee B$, và các đường $\mathrm{glue}(a) : \mathrm{inl}(\star) = \mathrm{inr}(\mathrm{inl}(a))$.

Định nghĩa $\rho : A \vee B \to B$ nhờ đệ quy, với $\mathrm{inl}(a) \mapsto b_0$, $\mathrm{inr}(b) \mapsto b$ và $g \mapsto \mathrm{refl}_{b_0}$. Định nghĩa $\mathrm{pr} : X \to B$ nhờ đệ quy, với $\mathrm{inl}(\star) \mapsto b_0$, $\mathrm{inr}(y) \mapsto \rho(y)$ và $\mathrm{glue}(a) \mapsto \mathrm{refl}_{b_0}$. Đặt $j(b) := \mathrm{inr}(\mathrm{inr}(b))$. Khi đó $\mathrm{pr}(j(b)) \equiv b$, nên một trong hai đồng luân là $\mathrm{refl}$.

Với $j \circ \mathrm{pr} \sim \mathrm{id}$, trước hết dựng $L(y) : \mathrm{inr}(\mathrm{inr}(\rho(y))) = \mathrm{inr}(y)$ với $y : A \vee B$, nhờ dạng của phép quy nạp cho các đồng luân:
$$ L(\mathrm{inl}(a)) := \bigl(\mathrm{glue}(a)^{-1} \bullet \mathrm{glue}(a_0) \bullet \mathrm{ap}_{\mathrm{inr}}(g)\bigr)^{-1}, \qquad L(\mathrm{inr}(b)) := \mathrm{refl}. $$
Hình vuông tại $g$ đòi hỏi $\mathrm{ap}_{\mathrm{inr} \circ \mathrm{inr} \circ \rho}(g) \bullet \mathrm{refl} = L(\mathrm{inl}(a_0)) \bullet \mathrm{ap}_{\mathrm{inr}}(g)$. Vế trái bằng $\mathrm{refl}$ theo phần 3 của @prop:pths-ap-laws và $\beta'_{\sqcup}$ cho $\rho$. Vế phải bằng $\mathrm{ap}_{\mathrm{inr}}(g)^{-1} \bullet \mathrm{ap}_{\mathrm{inr}}(g)$ theo @exr:pths-inverse-concat và các luật nghịch đảo, và do đó bằng $\mathrm{refl}$.

Bây giờ định nghĩa $K$ trên $X$. Đặt $K(\mathrm{inl}(\star)) := (\mathrm{glue}(a_0) \bullet \mathrm{ap}_{\mathrm{inr}}(g))^{-1}$ và $K(\mathrm{inr}(y)) := L(y)$. Hình vuông tại $\mathrm{glue}(a)$ đòi hỏi
$$ \mathrm{ap}_{j \circ \mathrm{pr}}(\mathrm{glue}(a)) \bullet L(\mathrm{inl}(a)) = K(\mathrm{inl}(\star)) \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{glue}(a)). $$
Nhân tử thứ nhất bằng $\mathrm{refl}$, nên vế trái bằng $\mathrm{ap}_{\mathrm{inr}}(g)^{-1} \bullet \mathrm{glue}(a_0)^{-1} \bullet \mathrm{glue}(a)$, theo $\mathrm{lu}$ và @exr:pths-inverse-concat. Vế phải cũng bằng đường này, theo phần 4 của @prop:pths-ap-laws và @exr:pths-inverse-concat. Phần 2 của @lem:eqvt-biinv-inverse cho $X \simeq B$, và không dùng tiên đề nào.
:::

::: solution exr:hits-betti-joins
Các ô như sau. Đường tròn có một $0$-ô và một $1$-ô với biên $0$, và $\mathrm{Fin}(n)$ có $n$ ô có số chiều $0$. Tích có các tích của các ô, và phép nối là trụ ánh xạ kép của hai phép chiếu. Với $S^1 * S^1$, tích có $1$, $2$ và $1$ ô trong các số chiều $0$, $1$ và $2$. Vậy phép nối có $2$, $3$, $2$ và $1$ ô, và đặc trưng Euler của nó là $0$.

```go file=examples/F11/pushouts/pushouts_test.go region=bettijoins
// Exercise exr:hits-betti-joins.
func TestBettiJoins(t *testing.T) {
    cases := []struct {
        name string
        x    Complex
        want []int
    }{
        {"S1 * S1", Join(circle(), circle()), []int{1, 0, 0, 1}},
        {"S1 * 2", Join(circle(), Discrete(2)), []int{1, 0, 1}},
        {"S1 * Fin 3", Join(circle(), Discrete(3)), []int{1, 0, 2}},
    }
    for _, c := range cases {
        if !SquareZero(c.x) {
            t.Fatalf("%s: d d != 0", c.name)
        }
        if got := Betti(c.x); !slices.Equal(got, c.want) {
            t.Errorf("Betti(%s) = %v, want %v", c.name, got, c.want)
        }
    }
}
```

Phép kiểm thử đạt. Các số Betti $1, 0, 0, 1$ là các số Betti của $S^3$, như @cor:hits-join-circles dự đoán. Các số $1, 0, 1$ là các số Betti của $S^2$, như @prop:hits-join-two và tính đối xứng trong @exr:hits-join-assoc dự đoán: $S^1 * \mathbf{2} \simeq \mathbf{2} * S^1 \simeq \Sigma S^1 \equiv S^2$. Với $\mathrm{Fin}(3)$, có ba đỉnh nón ở phía trên đường tròn, và các số $1, 0, 2$ là các số Betti của hai mặt cầu $S^2$ được dán tại một điểm. Chương trình tính các bất biến của một phức tế bào. Nó không chứng minh định lý nào của lý thuyết kiểu.
:::

::: solution exr:hits-lean-pushout
```lean
def r : Unit ⊕ Unit → Unit ⊕ Unit → Prop :=
  fun x y => ∃ _b : Bool, x = Sum.inl () ∧ y = Sum.inr ()

theorem allEq : ∀ p q : Quot r, p = q := by
  have key : Quot.mk r (Sum.inl ()) = Quot.mk r (Sum.inr ()) :=
    Quot.sound ⟨true, rfl, rfl⟩
  intro p q
  induction p using Quot.ind with
  | mk x =>
    induction q using Quot.ind with
    | mk y =>
      rcases x with ⟨⟩ | ⟨⟩ <;> rcases y with ⟨⟩ | ⟨⟩
      · rfl
      · exact key
      · exact key.symm
      · rfl
```

Lời giải này đã được kiểm tra bằng Lean 4.36.0 trên máy kiểm thử của chúng tôi.

Quan hệ `r` liên hệ điểm bên trái với điểm bên phải một lần cho mỗi `b : Bool`, giống như span $\mathbf{1} \leftarrow \mathbf{2} \rightarrow \mathbf{1}$ dán một lần cho mỗi phần tử của $\mathbf{2}$. Trong Lean, `Quot.sound` cho một đẳng thức giữa hai lớp, và một đẳng thức là một mệnh đề. Vậy hai phép dán cho cùng một đẳng thức, và thương có đúng một phần tử. Trong lý thuyết kiểu, hai phép dán là các đường $\mathrm{glue}(0_{\mathbf{2}})$ và $\mathrm{glue}(1_{\mathbf{2}})$ của @ex:hits-two-poles. Vòng do chúng tạo thành là ảnh của $\mathrm{loop}$ qua @thm:hits-circle-suspension, và @prop:hits-loop-nontrivial cho thấy vòng này không phải là $\mathrm{refl}$. Chương trình cho cùng sự tương phản đó: đối tích thớ của các tập hợp có một phần tử, còn đối tích thớ đồng luân có các số Betti $1, 1$.

```go file=examples/F11/pushouts/pushouts.go region=sets
// SetPushout returns the number of elements of the pushout of the finite sets {0..nb-1} <-f- {0..na-1} -g-> {0..nc-1},
// the quotient of the disjoint union by f(a) ~ g(a). It has no paths: two glued points become one point.
func SetPushout(nb, nc int, f, g []int) int {
    u := NewUnionFind(nb + nc)
    for a := range f {
        u.Union(f[a], nb+g[a])
    }
    return u.Classes()
}
```
:::
