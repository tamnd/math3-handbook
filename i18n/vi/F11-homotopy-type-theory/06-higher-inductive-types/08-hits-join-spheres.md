---
title: "Phép nối các mặt cầu"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/08-hits-join-spheres.md
source_hash: "d7199b9e"
translator: agent
reviewed_by: ""
---

Phép nối của hai đường tròn là mặt cầu ba chiều. Trong mục này ta chứng minh điều đó trong lý thuyết kiểu. Bước chính là một tương đương $(\Sigma A) * B \simeq \Sigma(A * B)$: có thể đưa một phép treo ra ngoài một phép nối. Ta so sánh các ánh xạ đi ra từ hai vế nhờ @cor:hits-yoneda-data. Phép so sánh này cần một bổ đề về các hình vuông do các đường glue tạo thành.

::: lemma lem:hits-glue-square (Các hình vuông từ một họ đường) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $j : W \to V$, $y : V$, $\gamma : \prod_{x : W} (j(x) = y)$ và $p : x = x'$ trong $W$.

1. Với $u : j(x) = y$ và $v : j(x') = y$, có một tương đương
$$ \mathrm{conv}_p : \bigl(u =^{z \mapsto j(z) = y}_p v\bigr) \simeq \bigl(\mathrm{ap}_j(p) = u \bullet v^{-1}\bigr). $$
Đặt $\omega(\gamma, p) := \mathrm{conv}_p(\mathrm{apd}_\gamma(p)) : \mathrm{ap}_j(p) = \gamma(x) \bullet \gamma(x')^{-1}$.
2. Cho $t : V \to Y$, và viết $t\gamma := \lambda x.\, \mathrm{ap}_t(\gamma(x))$, một họ đường $t(j(x)) = t(y)$. Gọi $H : \mathrm{ap}_{t \circ j}(p) = \mathrm{ap}_t(\mathrm{ap}_j(p))$ là nghịch đảo của đường trong phần 3 của @prop:pths-ap-laws, và cho $K : \mathrm{ap}_t(\gamma(x)) \bullet \mathrm{ap}_t(\gamma(x'))^{-1} = \mathrm{ap}_t(\gamma(x) \bullet \gamma(x')^{-1})$ là nghịch đảo của đường có được từ các phần 1 và 2. Khi đó có một đường
$$ \omega(t\gamma, p) \bullet K = H \bullet \mathrm{ap}_{\mathrm{ap}_t}(\omega(\gamma, p)). $$
:::

::: proof
Phần 1, bằng quy nạp đường có gốc theo $p$. Tại $\mathrm{refl}_x$, kiểu ở vế trái là $u = v$ và kiểu ở vế phải là $\mathrm{refl} = u \bullet v^{-1}$. Gọi $\kappa_u : \mathrm{refl} = u \bullet u^{-1}$ là nghịch đảo của đường trong luật nghịch đảo, và đặt $\mathrm{conv}_{\mathrm{refl}}(e) := \kappa_u \bullet \mathrm{ap}_{w \mapsto u \bullet w^{-1}}(e)$. Ánh xạ $w \mapsto u \bullet w^{-1}$ có nghịch đảo là $w' \mapsto (u^{-1} \bullet w')^{-1}$, theo các luật grupoit của @sec:pths-concatenation. Vậy $\mathrm{ap}$ của nó là một tương đương theo @thm:eqvt-ap-equivalence. Phép nối với $\kappa_u$ cũng là một tương đương.

Phần 2, bằng quy nạp đường có gốc theo $p$. Tại $\mathrm{refl}_x$, cả hai hạng thức $\mathrm{apd}(\mathrm{refl})$ là $\mathrm{refl}$, nên đường cần dựng là $\kappa_{\mathrm{ap}_t(q)} \bullet K = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{ap}_t}(\kappa_q)$ với $q := \gamma(x)$. Ta dựng nó cho mọi $q : j(x) = y$ với $y$ tự do, bằng quy nạp đường có gốc theo $q$. Mỗi luật của @sec:pths-concatenation và của @prop:pths-ap-laws được định nghĩa bằng quy nạp đường, với $\mathrm{refl}$ trong trường hợp cơ sở. Vậy tại $q \equiv \mathrm{refl}$, cả hai vế đều tính ra $\mathrm{refl}$, và $\mathrm{refl}$ là đường cần tìm.
:::

Bây giờ cố định $A, B : \mathcal{U}_i$. Dữ liệu cho cả hai vế là một cặp điểm, hai họ đường, và một họ đường giữa các đường. Với $Y : \mathcal{U}_i$, gọi $D(Y)$ là kiểu của các bộ $(n, s, m, q, r)$ với
$$ n, s : Y, \quad m : A \to (n = s), \quad q : B \to (n = s), \quad r : \prod_{a : A} \prod_{b : B} \bigl(m(a) = q(b)\bigr). $$
Ba thành phần cuối tạo thành một ánh xạ đi ra từ $A * B$ và đi vào $n = s$, theo phần 1 của @prop:hits-joins-maps. Không có điểm gốc nào: $n$ và $s$ là các điểm bất kỳ của $Y$. Với $h : Y \to Z$, đặt
$$ D(h)(n, s, m, q, r) := \bigl(h(n), h(s), \mathrm{ap}_h \circ m, \mathrm{ap}_h \circ q, \lambda a.\, \lambda b.\, \mathrm{ap}_{\mathrm{ap}_h}(r(a)(b))\bigr). $$
Để cho một đường giữa hai bộ mà $n$ và $s$ như nhau, chỉ cần đưa ra $H : m \sim m'$, $K : q \sim q'$ và các đường $r(a)(b) \bullet K(b) = H(a) \bullet r'(a)(b)$. Đó là @prop:hits-cocone-paths cho span $A \leftarrow A \times B \rightarrow B$, vì phép curry hóa biến các đối nón của span này thành các bộ ba như trên nhờ các phán đoán về các cặp.

::: proposition prop:hits-join-suspension (Đưa một phép treo ra ngoài một phép nối) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $A, B : \mathcal{U}_i$. Khi đó $(\Sigma A) * B \simeq \Sigma(A * B)$. Chứng minh dùng tính ngoại diên của hàm, và không dùng tính đơn trị.
:::

Chứng minh có bốn bước.

1. Chứng minh rằng $D$ tôn trọng hợp thành: $D(h \circ t)(d) = D(h)(D(t)(d))$.
2. Chọn một bộ $d_0$ trong $D(\Sigma(A * B))$ và một bộ $d'_0$ trong $D((\Sigma A) * B)$. Khi đó các ánh xạ $t \mapsto D(t)(d_0)$ và $t \mapsto D(t)(d'_0)$ thỏa mãn các điều kiện về tính tự nhiên nhờ bước 1.
3. Chứng minh rằng ánh xạ cho $\Sigma(A * B)$ là một tương đương.
4. Chứng minh rằng ánh xạ cho $(\Sigma A) * B$ là một tương đương.

::: proof
Bước 1. Cho $t : Y \to Y'$, $h : Y' \to Z$ và $d := (n, s, m, q, r)$. Cả hai vế có hai thành phần đầu là $h(t(n))$ và $h(t(s))$. Gọi $\lambda(p) : \mathrm{ap}_{h \circ t}(p) = \mathrm{ap}_h(\mathrm{ap}_t(p))$ là nghịch đảo của đường trong phần 3 của @prop:pths-ap-laws. Lấy $H := \lambda \circ m$ và $K := \lambda \circ q$. Hình vuông tại $a, b$ đòi hỏi
$$ \mathrm{ap}_{\mathrm{ap}_{h \circ t}}(r(a)(b)) \bullet \lambda(q(b)) = \lambda(m(a)) \bullet \mathrm{ap}_{\mathrm{ap}_h}(\mathrm{ap}_{\mathrm{ap}_t}(r(a)(b))). $$
Quy nạp đường có gốc theo $r(a)(b)$, với đầu mút $q(b)$ tự do, đưa điều này về $\mathrm{refl} \bullet \lambda(p) = \lambda(p)$, chính là $\mathrm{lu}$.

Bước 2. Đặt $\gamma_b := \lambda x.\, \mathrm{glue}(x, b)$, một họ đường $\mathrm{inl}(x) = \mathrm{inr}(b)$ trong $(\Sigma A) * B$. Định nghĩa
$$ \begin{aligned} d_0 &:= \bigl(\mathrm{N}, \mathrm{S}, \lambda a.\, \mathrm{merid}(\mathrm{inl}(a)), \lambda b.\, \mathrm{merid}(\mathrm{inr}(b)), \lambda a.\, \lambda b.\, \mathrm{ap}_{\mathrm{merid}}(\mathrm{glue}(a, b))\bigr), \\ d'_0 &:= \bigl(\mathrm{inl}(\mathrm{N}), \mathrm{inl}(\mathrm{S}), \mathrm{ap}_{\mathrm{inl}} \circ \mathrm{merid}, \lambda b.\, \gamma_b(\mathrm{N}) \bullet \gamma_b(\mathrm{S})^{-1}, \lambda a.\, \lambda b.\, \omega(\gamma_b, \mathrm{merid}(a))\bigr). \end{aligned} $$
Trong $d'_0$, thành phần cuối có được từ phần 1 của @lem:hits-glue-square với $j := \mathrm{inl}$ và $y := \mathrm{inr}(b)$. Đặt $\alpha_Y(t) := D(t)(d_0)$ và $\alpha'_Y(t) := D(t)(d'_0)$. Khi đó $\alpha_Z(h \circ t) \equiv D(h \circ t)(d_0)$, và bước 1 cho một đường tới $D(h)(\alpha_Y(t))$. Với $\alpha'$ cũng vậy.

Bước 3. Cho $G : \Sigma(A * B) \to Y$ và đặt $M_G := \lambda z.\, \mathrm{ap}_G(\mathrm{merid}(z))$. Phần 2 của @prop:hits-suspension-maps đưa $G$ tới $(G(\mathrm{N}), G(\mathrm{S}), M_G)$. Phần 1 của @prop:hits-joins-maps, cho các ánh xạ đi vào $G(\mathrm{N}) = G(\mathrm{S})$, đưa $M_G$ tới $(M_G \circ \mathrm{inl}, M_G \circ \mathrm{inr}, \lambda a.\, \lambda b.\, \mathrm{ap}_{M_G}(\mathrm{glue}(a, b)))$. Cùng với @thm:eqvt-total, hợp thành là một tương đương $(\Sigma(A * B) \to Y) \simeq D(Y)$. Nó trùng với $\alpha_Y(G)$ trong bốn thành phần đầu theo quy tắc tính. Trong thành phần cuối, phần 3 của @prop:pths-ap-laws cho $\mathrm{ap}_{M_G}(\mathrm{glue}(a, b)) = \mathrm{ap}_{\mathrm{ap}_G}(\mathrm{ap}_{\mathrm{merid}}(\mathrm{glue}(a, b)))$, vì $M_G \equiv \mathrm{ap}_G \circ \mathrm{merid}$. Vậy $\alpha_Y$ đồng luân với một tương đương, và @lem:eqvt-homotopic-equivalence cho thấy chính nó là một tương đương.

Bước 4. Gọi $E(Y)$ là kiểu của các bộ $(n, s, m, k, u, v, c)$ với $n, s : Y$, $m : A \to (n = s)$, $k : B \to Y$ và
$$ u : \prod_{b : B} n = k(b), \quad v : \prod_{b : B} s = k(b), \quad c : \prod_{a : A} \prod_{b : B} \bigl(m(a) = u(b) \bullet v(b)^{-1}\bigr). $$
Với $t : (\Sigma A) * B \to Y$, đặt $k_1 := t \circ \mathrm{inl}$ và định nghĩa
$$ \begin{aligned} F(t) := \bigl(&t(\mathrm{inl}(\mathrm{N})), t(\mathrm{inl}(\mathrm{S})), \lambda a.\, \mathrm{ap}_{k_1}(\mathrm{merid}(a)), t \circ \mathrm{inr}, \\ &\lambda b.\, \mathrm{ap}_t(\gamma_b(\mathrm{N})), \lambda b.\, \mathrm{ap}_t(\gamma_b(\mathrm{S})), \lambda a.\, \lambda b.\, \omega(t\gamma_b, \mathrm{merid}(a))\bigr). \end{aligned} $$
Ánh xạ $F$ là một hợp thành của các tương đương. Thứ nhất, phần 1 của @prop:hits-joins-maps đưa $t$ tới $(k_1, t \circ \mathrm{inr}, \lambda x.\, \lambda b.\, \mathrm{ap}_t(\gamma_b(x)))$; ta đổi thứ tự của $x$ và $b$. Thứ hai, với mỗi $b$, phần 1 của @prop:hits-suspension-maps biến $t\gamma_b$ thành hai đường và một họ đường nằm trên $\mathrm{merid}(a)$. Phần 1 của @lem:hits-glue-square, với $j := k_1$, biến mỗi đường nằm trên $\mathrm{merid}(a)$ ấy thành một đường. @cor:uafe-pi-fibrewise và @thm:eqvt-total áp dụng được ở mỗi giai đoạn. Thứ ba, @prop:uafe-choice, dùng hai lần, đưa $\prod_b$ vào trong hai tổng, và ta đổi thứ tự của $a$ và $b$ trong thành phần cuối. Sau cùng, các dữ liệu còn lại phụ thuộc vào $k_1$ chỉ qua $k_1(\mathrm{N})$, $k_1(\mathrm{S})$ và $\mathrm{ap}_{k_1} \circ \mathrm{merid}$. Phần 2 của @prop:hits-suspension-maps nói rằng phép thay $k_1$ như vậy là một tương đương. Phần 1 của @prop:eqvt-type-formers, với @thm:eqvt-adjointify, đưa tương đương này qua tổng.

Tiếp theo, so sánh $E(Y)$ với $D(Y)$. Đặt $\pi(n, s, m, k, u, v, c) := (n, s, m, \lambda b.\, u(b) \bullet v(b)^{-1}, c)$ và $\iota(n, s, m, q, r) := (n, s, m, \lambda b.\, s, q, \lambda b.\, \mathrm{refl}_s, r)$. Kiểu của $r$ là đúng, vì $q(b) \bullet \mathrm{refl}^{-1} \equiv q(b)$. Với $n, s, m$ cố định, các cặp $(k, v)$ tạo thành một kiểu co rút được với tâm $(\lambda b.\, s, \lambda b.\, \mathrm{refl}_s)$, theo phần 2 của @lem:hits-contract-base. Phần 1 của bổ đề đó và @thm:eqvt-total cho thấy $\iota$ là một tương đương. Quy nạp trên kiểu Σ cho $\pi \circ \iota \sim \mathrm{id}$, với $\mathrm{refl}$ trên các bộ. Vậy $\pi$ đồng luân với một nghịch đảo của $\iota$, nên nó là một tương đương.

Sau cùng, $\pi(F(t)) = \alpha'_Y(t)$. Cả hai có hai thành phần đầu là $t(\mathrm{inl}(\mathrm{N}))$ và $t(\mathrm{inl}(\mathrm{S}))$. Các thành phần còn lại là
$$ \begin{aligned} \pi(F(t)) &: \ \mathrm{ap}_{t \circ \mathrm{inl}}(\mathrm{merid}(a)), \ \ \mathrm{ap}_t(\gamma_b(\mathrm{N})) \bullet \mathrm{ap}_t(\gamma_b(\mathrm{S}))^{-1}, \ \ \omega(t\gamma_b, \mathrm{merid}(a)), \\ \alpha'_Y(t) &: \ \mathrm{ap}_t(\mathrm{ap}_{\mathrm{inl}}(\mathrm{merid}(a))), \ \ \mathrm{ap}_t(\gamma_b(\mathrm{N}) \bullet \gamma_b(\mathrm{S})^{-1}), \ \ \mathrm{ap}_{\mathrm{ap}_t}(\omega(\gamma_b, \mathrm{merid}(a))). \end{aligned} $$
Lấy $H(a)$ và $K(b)$ từ @prop:pths-ap-laws như trong @lem:hits-glue-square. Hình vuông là phần 2 của bổ đề đó, với $j := \mathrm{inl}$, $y := \mathrm{inr}(b)$, $\gamma := \gamma_b$ và $p := \mathrm{merid}(a)$. Vậy $\alpha'_Y$ đồng luân với tương đương $\pi \circ F$, nên nó là một tương đương.

Cả hai kiểu đều nằm trong $\mathcal{U}_i$, và @cor:hits-yoneda-data cho $(\Sigma A) * B \simeq \Sigma(A * B)$.
:::

Chứng minh này không hề dựng trực tiếp một ánh xạ giữa hai kiểu. Có một ánh xạ trực tiếp và một nghịch đảo của nó, nhưng các đồng luân giữa chúng cần các đường giữa các đường giữa các đường. Phép so sánh các ánh xạ đi ra chuyển công việc này vào @lem:hits-glue-square, nơi quy nạp đường làm việc đó.

::: corollary cor:hits-join-circles (Phép nối của hai đường tròn) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Có một tương đương $S^1 * S^1 \simeq S^3$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$.
:::

::: proof
Phép nối hai kiểu và phép treo tôn trọng các tương đương. Nếu $e : X \simeq X'$ thì $e$, $e \times \mathrm{id}_B$ và $\mathrm{id}_B$ tạo thành một tương đương từ span $X \leftarrow X \times B \rightarrow B$ tới span $X' \leftarrow X' \times B \rightarrow B$, với hai đồng luân là $\mathrm{refl}$. Vậy $X * B \simeq X' * B$ theo @prop:hits-pushout-equivalence. Cũng như vậy, $e$ cho một tương đương giữa các span $\mathbf{1} \leftarrow X \rightarrow \mathbf{1}$ và $\mathbf{1} \leftarrow X' \rightarrow \mathbf{1}$, nên $\Sigma X \simeq \Sigma X'$. Bây giờ
$$ S^1 * S^1 \ \simeq \ (\Sigma \mathbf{2}) * S^1 \ \simeq \ \Sigma(\mathbf{2} * S^1) \ \simeq \ \Sigma(\Sigma S^1) \ \equiv \ S^3. $$
Bước thứ nhất là @thm:hits-circle-suspension qua tác động của phép nối trên các tương đương ở nhân tử thứ nhất. Bước thứ hai là @prop:hits-join-suspension với $A := \mathbf{2}$ và $B := S^1$. Bước thứ ba là nghịch đảo của tương đương trong @prop:hits-join-two, qua tác động của phép treo trên các tương đương. Bước cuối là @def:hits-spheres. Mọi kiểu ở đây đều nằm trong $\mathcal{U}_0$, và @prop:hits-pushout-equivalence dùng tiên đề cho $\mathcal{U}_0$.
:::

Cũng dãy tương đương đó, với quy nạp trên mặt cầu thứ nhất, cho phép nối của hai mặt cầu bất kỳ.

::: corollary cor:hits-join-of-spheres (Phép nối của các mặt cầu) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Với mọi $n, m \ge 0$, có một tương đương $S^n * S^m \simeq S^{n+m+1}$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$.
:::

::: proof
Với mỗi $k \ge 0$, có một tương đương $\Sigma S^k \simeq S^{k+1}$. Với $k = 0$, đó là nghịch đảo của tương đương trong @thm:hits-circle-suspension, và với $k \ge 1$, đó là ánh xạ đồng nhất, vì $S^{k+1} \equiv \Sigma S^k$ theo @def:hits-spheres. Cố định $m$. Ta dùng quy nạp theo $n$. Một số tổng, chẳng hạn $0 + m$ và $m$, chỉ bằng nhau nhờ một đường trong $\mathbb{N}$. Ở đó, phép vận chuyển trong họ $k \mapsto S^k$ cho phép đổi chỉ số.

Với $n = 0$, ta có $S^0 \equiv \mathbf{2}$, và nghịch đảo của tương đương trong @prop:hits-join-two với $A := S^m$ cho $\mathbf{2} * S^m \simeq \Sigma S^m$. Khi đó $\Sigma S^m \simeq S^{m+1}$.

Ở bước quy nạp, giả sử $S^n * S^m \simeq S^{n+m+1}$. Khi đó
$$ S^{n+1} * S^m \ \simeq \ (\Sigma S^n) * S^m \ \simeq \ \Sigma(S^n * S^m) \ \simeq \ \Sigma S^{n+m+1} \ \simeq \ S^{n+m+2}. $$
Bước thứ nhất là nghịch đảo của $\Sigma S^n \simeq S^{n+1}$, qua tác động của phép nối trên các tương đương ở nhân tử thứ nhất. Bước thứ hai là @prop:hits-join-suspension với $A := S^n$ và $B := S^m$. Bước thứ ba là giả thiết quy nạp qua tác động của phép treo trên các tương đương. Bước cuối là ánh xạ đồng nhất, vì $n + m + 1 \ge 1$. Đoạn đầu của chứng minh @cor:hits-join-circles cho cả hai tác động, theo @prop:hits-pushout-equivalence. Mọi kiểu ở đây đều nằm trong $\mathcal{U}_0$, nên mệnh đề đó dùng tiên đề cho $\mathcal{U}_0$.
:::

Với $n = m = 1$, ta lại được @cor:hits-join-circles. @exr:hits-join-assoc chứng minh rằng phép nối hai kiểu có tính đối xứng và tính kết hợp, và hệ quả này không cần các tính chất đó.

::: check chk:hits-join-spheres

1. Trong @lem:hits-glue-square, vì sao đầu mút $y$ phải tự do trong phép quy nạp thứ hai?
2. Hãy viết năm thành phần của $d_0$ và cho biết kiểu của mỗi thành phần.
3. Bước nào của chứng minh @cor:hits-join-circles dùng tính đơn trị, và vì sao?
:::
