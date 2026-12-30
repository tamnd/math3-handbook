---
title: "Lời giải"
source: content/F11-homotopy-type-theory/11-structure-identity-principle/solutions.md
source_hash: "78c2eb18"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sipr-opening

1. Trong $T_2$, nghịch đảo của $i$ là $-i$, vì $i \cdot (-i) = 1$. Trong $T_3$, nghịch đảo của $3$ là $3$, vì $3 \cdot 3 = 9 \equiv 1 \pmod 8$.
2. Phần tử $3$. Có: $0 \mapsto 1$, $1 \mapsto -i$, $2 \mapsto -1$, $3 \mapsto i$ cũng tôn trọng các bảng.
3. Không. Các phần tử của chúng có tên khác nhau. Chúng chỉ như nhau sai khác một phép đặt lại tên.
:::

::: answer chk:sipr-precategories

1. Một cấu xạ $x \le y$ là một đẳng cấu đúng khi $y \le x$ cũng đúng. Khi đó hai đường của $\mathrm{isIso}$ tự động có, vì mỗi $\mathrm{hom}$ là một mệnh đề.
2. Chuỗi $g = g \circ (f \circ g') = \dots$ dùng $f \circ g' = 1_b$, một nghịch đảo phải. Các nghịch đảo trái không nhất thiết duy nhất: phép bao hàm $\mathrm{Fin}(2) \to \mathrm{Fin}(3)$ có hai nghịch đảo trái.
3. Có hai đẳng cấu: ánh xạ đồng nhất và phép đổi chỗ. Có một đường, $\mathrm{refl}_2$, vì $\mathbb{N}$ là một tập hợp.
:::

::: answer chk:sipr-univalent

1. Sáu. Các vòng tạo thành một tập hợp tương đương với $\mathrm{Fin}(3) \cong \mathrm{Fin}(3)$, và có $3! = 6$ song ánh của $\mathrm{Fin}(3)$.
2. Phần 1 với $q := p^{-1}$ cho $\mathrm{idtoiso}(p^{-1}) \circ \mathrm{idtoiso}(p) = \mathrm{idtoiso}(p \bullet p^{-1}) = \mathrm{idtoiso}(\mathrm{refl}) = 1_a$, và cấu xạ hợp thành kia cũng vậy. Một nghịch đảo là duy nhất theo phần 1 của @prop:sipr-isomorphism-property.
3. $\mathrm{isotoid}(g \circ f) = \mathrm{isotoid}(f) \bullet \mathrm{isotoid}(g)$. Áp dụng $\mathrm{idtoiso}$ cho cả hai vế và dùng phần 1 của @lem:sipr-idtoiso-laws; sau đó dùng việc $\mathrm{idtoiso}$ là đơn ánh.
:::

::: answer chk:sipr-principle

1. Ở đây $H_{ab}(f) := (f(a) = b)$. Phần 2: nó là một mệnh đề, vì $Y$ là một tập hợp. Phần 3: $\mathrm{refl}_a$, và $g(f(a)) = g(b) = c$ nhờ $\mathrm{ap}_g$ và phép nối đường. Phần 4: chính là $H_{ab}(\mathrm{id}) \equiv (a = b)$.
2. Cả hai vế phải là mệnh đề để dùng được @lem:ntyp-logical-equivalence. Vế trái là một kiểu đường trong $P(y)$, nên nó là một mệnh đề vì $P(y)$ là một tập hợp.
3. Các vật $\sum_x \mathbf{1}$ và các cấu xạ $\sum_f \mathbf{1}$ của nó tương đương với các vật và các cấu xạ của $\mathcal{A}$. Vậy nó lại là $\mathcal{A}$, sai khác các tương đương này.
:::

::: answer chk:sipr-algebra

1. Chỉ có $H_{\alpha\beta}(\mathrm{id}_X)$, một trong hai giả thiết. Giả thiết kia không cần đến.
2. $Q(G) := \sum_{g : X_G} \neg (m(g, g) = e)$. Trong $\mathbb{Z}/4$, lấy $g := 1$. Trong $V_4$, mỗi bình phương đều là $e$.
3. Hai thứ tự $0 \le 1$ và $1 \le 0$ đẳng cấu với nhau qua phép đổi chỗ. Thứ tự rời rạc có hai vòng, và mỗi thứ tự trong hai thứ tự kia có một vòng.
:::

::: answer chk:sipr-functors

1. Một hàm tử là một tập hợp $X$ cùng với một tác động $F(g) : X \to X$ của $G$. Một phép biến đổi tự nhiên $F \Rightarrow F'$ chỉ là một ánh xạ $\gamma_\star : X \to X'$ với $F'(g) \circ \gamma_\star = \gamma_\star \circ F(g)$ với mọi $g$.
2. Một đường $F = G$ gồm một đường $F_0 = G_0$ giữa các ánh xạ vào $\mathcal{B}_0$ và một đường giữa các dữ liệu cấu xạ. Không có đường nào trong $\mathcal{A}_0$ xuất hiện, và chỉ $\mathrm{isotoid}$ của $\mathcal{B}$ được dùng.
3. Trong phép dựng $\mathrm{isotoid}(\gamma)$, để có đường $\gamma_b \circ F(f) \circ \gamma_a^{-1} = G(f)$.
:::

::: answer chk:sipr-equivalences

1. $\mathrm{isotoid}$ cần một đẳng cấu. Cấu xạ $F^{-1}_{a,a'}(h'^{-1} \circ h)$ là một đẳng cấu, vì một hàm tử đầy đủ và trung thành phản ánh đẳng cấu.
2. Các vòng tại $X$ ứng với các song ánh của $X$. Vậy mỗi tập hợp có từ hai phần tử trở lên đều có một vòng khác $\mathrm{refl}$, và các tập hợp có $0$ hoặc $1$ phần tử không có vòng như vậy.
3. Không. Nó chỉ dùng một ánh xạ $\varepsilon_{\mathbf{2}}$. Vậy không có họ các đẳng cấu nào, dù tự nhiên hay không.
:::

::: answer chk:sipr-rezk

1. Lấy $\mathcal{A} := \mathbf{B}G$ với một nhóm $G$ có từ hai phần tử trở lên. Khi đó $\mathcal{A}_0 \equiv \mathbf{1}$ có một vòng, nhưng $I(\star)$ có một vòng cho mỗi phần tử của $G$.
2. Định lý nói rằng $I$ là một tương đương tiền phạm trù, vì $I$ đầy đủ và trung thành, đồng thời toàn ánh cốt yếu. @exr:sipr-equivalence-path cho nhiều hơn: $I_0$ là một tương đương.
3. $\widehat{\mathbf{B}G}$ đơn trị, nên vòng cho một đẳng cấu $\mathsf{y}(\star) \cong \mathsf{y}(\star)$. Theo phần 2 của @lem:sipr-yoneda, đẳng cấu này là $\mathsf{y}(g)$ với đúng một $g : \mathrm{hom}(\star, \star)$, tức là một phần tử của $G$.
:::

::: answer chk:sipr-known

1. Một cấu trúc theo nghĩa này là một tập hợp cùng với một phần tử của một tập hợp $P(X)$. Một tiền phạm trù có một kiểu các vật, kiểu này không nhất thiết là một tập hợp, và một họ các tập hợp cấu xạ trên các cặp vật.
2. Hai, mỗi vòng ứng với một phần tử của $\mathbb{Z}/2$.
3. Trong Lean, $G = H$ là một mệnh đề, nên nó có nhiều nhất một phần tử. Một kiểu có hai phần tử không tương đương với nó.
:::

## Bài tập

::: solution exr:sipr-inverse-laws
Đường thứ nhất là
$$ (f^{-1} \circ g^{-1}) \circ (g \circ f) = f^{-1} \circ ((g^{-1} \circ g) \circ f) = f^{-1} \circ (1_b \circ f) = f^{-1} \circ f = 1_a, $$
nhờ tính kết hợp dùng hai lần, luật $g^{-1} \circ g = 1_b$, luật đơn vị trái và $f^{-1} \circ f = 1_a$. Đường $(g \circ f) \circ (f^{-1} \circ g^{-1}) = 1_c$ được chứng minh như vậy với các vai trò đổi chỗ cho nhau. Đẳng cấu $f^{-1}$ là $(f^{-1}, f, \varepsilon, \eta)$, nên nghịch đảo của nó có cấu xạ $f$. Phần 2 của @prop:sipr-isomorphism-property cho $(f^{-1})^{-1} = f$.
:::

::: solution exr:sipr-opening-iso
Một đẳng cấu đưa $0$ tới $1$ và đưa phần tử $1$ cấp 4 tới một phần tử cấp 4, là $i$ hoặc $-i$; khi đó $f(k) = f(1)^k$. Ta được phép đặt lại tên trong bài và $0 \mapsto 1$, $1 \mapsto -i$, $2 \mapsto -1$, $3 \mapsto i$. Trong $T_3$ và $T_4$, tích của hai phần tử khác nhau và khác đơn vị là phần tử thứ ba, chẳng hạn $3 \cdot 5 = 15 \equiv 7$. Vậy mỗi song ánh trong sáu song ánh có $1 \mapsto e$ đều là một đẳng cấu, chẳng hạn $3 \mapsto b$, $5 \mapsto a$, $7 \mapsto c$.
:::

::: solution exr:sipr-commutative
$Q(G)$ là một tích các kiểu đường trong tập hợp $X$, nên là một mệnh đề theo phần 4 của @thm:ntyp-closure. Chứng minh thứ nhất là $\mathrm{transport}^Q(p, -)$ với đường $p$ mà @cor:sipr-groups cho ứng với $\varphi$. Bằng tay: cho $f$ là ánh xạ của $\varphi$ và $a, b : Y$. Đặt $x := f^{-1}(a)$ và $y := f^{-1}(b)$. Khi đó
$$ m'(a, b) = m'(f x, f y) = f(m(x, y)) = f(m(y, x)) = m'(f y, f x) = m'(b, a). $$
Chỉ chứng minh thứ nhất dùng tiên đề đơn trị.
:::

::: solution exr:sipr-thin
Mỗi $a \cong b$ là một mệnh đề, vì nó là một kiểu $\Sigma$ các mệnh đề. Khi đó $a = b$ cũng là một mệnh đề, thông qua tương đương $\mathrm{idtoiso}$, nên $\mathcal{A}_0$ là một tập hợp. Quan hệ này có tính phản xạ nhờ $1_a$ và tính bắc cầu nhờ phép hợp thành. Tính phản xứng: cho $f : a \le b$ và $g : b \le a$. Khi đó $g \circ f = 1_a$ và $f \circ g = 1_b$, vì $\mathrm{hom}(a, a)$ và $\mathrm{hom}(b, b)$ là các mệnh đề. Vậy $f$ là một đẳng cấu, và $\mathrm{isotoid}(f) : a = b$.
:::

::: solution exr:sipr-groupoid
Các kiểu $x = y$ là tập hợp, vì $X$ là một 1-kiểu. Các luật là $\mathrm{refl} \bullet p = p$, $p \bullet \mathrm{refl} = p$ và tính kết hợp của $\bullet$, tức là các luật grupoit của @sec:pths-concatenation. Bằng quy nạp đường, $\mathrm{idtoiso}(\mathrm{refl}) \equiv 1_x \equiv \mathrm{refl}_x$, nên cấu xạ của $\mathrm{idtoiso}(p)$ là $p$. Mỗi $p$ là một đẳng cấu với nghịch đảo $p^{-1}$. Vậy $f \mapsto \mathrm{pr}_1(f)$ là một nghịch đảo của $\mathrm{idtoiso}$: một đồng luân là đường ở trên, và đồng luân kia là phần 2 của @prop:sipr-isomorphism-property. Phần 2 của @lem:eqvt-biinv-inverse kết thúc chứng minh.
:::

::: solution exr:sipr-given-equivalence
Viết một nhóm thành $((X, u), \alpha)$ với $\alpha : \mathrm{Grp}(X)$, và đặt $T(X) := \mathrm{isSet}(X) \times \mathrm{Grp}(X)$. Việc sắp xếp lại các thành phần và tiên đề đơn trị cho $\mathcal{U}_0$, cùng với phần 1 của @thm:eqvt-total, cho
$$ W \simeq \sum_{X : \mathcal{U}_0} (X \simeq \mathrm{Fin}(4)) \times T(X) \simeq \sum_{X : \mathcal{U}_0} (X = \mathrm{Fin}(4)) \times T(X). $$
Sau khi sắp xếp lại, kiểu cuối cùng là thớ trên $\mathrm{Fin}(4)$ của phép chiếu thứ nhất $\sum_X T(X) \to \mathcal{U}_0$. Theo @prop:eqvt-fibre-projection, nó tương đương với $T(\mathrm{Fin}(4))$. Kiểu này tương đương với $\mathrm{Grp}(\mathrm{Fin}(4))$, vì $\mathrm{isSet}(\mathrm{Fin}(4))$ là một mệnh đề có một phần tử. Đơn vị và các nghịch đảo được xác định bởi phép nhân, theo Bước 2 của chứng minh @cor:sipr-groups. Vậy các phần tử ứng với các bảng nhóm, và @exr:sipr-sixteen đếm được 16 bảng. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$.
:::

::: solution exr:sipr-two-element
Họ $X \mapsto \| X \simeq \mathbf{2} \|$ gồm các mệnh đề. Vậy $\mathcal{T}$ đơn trị theo @thm:sipr-sets-univalent và @lem:sipr-full-subcategory, với tiên đề cho $\mathcal{U}_0$. Với các vật $X, Y$, đích $\| X = Y \|$ là một mệnh đề. Vậy theo @cor:trnc-recursion, ta có thể lấy $e : X \simeq \mathbf{2}$ và $e' : Y \simeq \mathbf{2}$. Khi đó $e'^{-1} \circ e$ cho một đẳng cấu, và $\mathrm{isotoid}$ cho một đường. Các vòng tại $\mathbf{2}$ tạo thành một tập hợp tương đương với $\mathbf{2} \cong \mathbf{2}$, theo phần 3 của @prop:sipr-isomorphism-property. Theo tính ngoại diên của hàm, có bốn ánh xạ $\mathbf{2} \to \mathbf{2}$. Hai ánh xạ hằng không phải là đơn ánh, còn ánh xạ đồng nhất và phép đổi chỗ khác nhau theo @prop:mltt-true-false.
:::

::: solution exr:sipr-injections
Đặt $\mathrm{inj}(f) := \prod_{x, x'} (f x = f x') \to (x = x')$, một mệnh đề theo phần 4 của @thm:ntyp-closure. Vậy $\mathrm{hom}(X, Y) := \sum_f \mathrm{inj}(f)$ là một tập hợp, và các luật đúng theo @prop:ntyp-subtype-paths. Nếu $f$ có nghịch đảo $g$ trong $\mathsf{Set}_i$ thì $g$ là đơn ánh: $g y = g y'$ cho $y = f(g y) = f(g y') = y'$. Cũng vậy, $f$ là đơn ánh. Vậy $(f, s) \mapsto f$ cho một tương đương $\Psi$ từ các đẳng cấu của $\mathsf{Inj}_i$ tới các đẳng cấu của $\mathsf{Set}_i$. Bằng quy nạp đường, $\Psi \circ \mathrm{idtoiso}_{\mathsf{Inj}} \sim \mathrm{idtoiso}_{\mathsf{Set}}$. @thm:sipr-sets-univalent, @lem:eqvt-homotopic-equivalence và phần 2 của @prop:eqvt-two-of-three kết thúc chứng minh. Chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

::: solution exr:sipr-pointed
Với $P(X) := X$ và $H_{xy}(f) := (f(x) = y)$, @cor:sipr-principle-sets cho
$$ \bigl((X, x) = (Y, y)\bigr) \simeq \sum_{f : X \cong Y} (f(x) = y) \times (f^{-1}(y) = x). $$
Thừa số thứ hai suy ra từ thừa số thứ nhất, vì $f^{-1}(y) = f^{-1}(f(x)) = x$, nên @lem:ntyp-logical-equivalence và phần 1 của @thm:eqvt-total bỏ được nó. Các vòng tại $(\mathrm{Fin}(3), 0)$ là các song ánh giữ cố định $0$: ánh xạ đồng nhất và phép đổi chỗ $1$ và $2$. Vậy có hai vòng.
:::

::: solution exr:sipr-topology
Viết một tôpô trên $X$ thành $\alpha : (X \to \mathrm{hProp}_{\mathcal{U}_i}) \to \mathrm{hProp}_{\mathcal{U}_i}$ cùng với các luật đóng kín của nó, và đặt $H_{\alpha\beta}(f) := \prod_{V} \beta(V) \to \alpha(V \circ f)$. Phần 2: một tích các ánh xạ vào các mệnh đề là một mệnh đề, với tính ngoại diên của hàm cho $\mathcal{U}_{i+1}$. Phần 3: $V \circ \mathrm{id} \equiv V$, và $(W \circ g) \circ f \equiv W \circ (g \circ f)$. Phần 4: các giả thiết cho $\alpha(V) \leftrightarrow \beta(V)$ với mọi $V$. Tính ngoại diên của mệnh đề, với tiên đề cho $\mathcal{U}_i$, cho $\alpha(V) = \beta(V)$. Tính ngoại diên của hàm cho $\mathcal{U}_{i+1}$ cho $\alpha = \beta$, và các luật là các mệnh đề. Vậy chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$.
:::

::: solution exr:sipr-two-operations
Giả thiết là $m(x, y) = m'(x, y)$ với mọi $x, y$. Tính ngoại diên của hàm, dùng hai lần, cho $m = m'$. Với các thứ tự, cho $\le_d$ là thứ tự rời rạc và $\le$ là thứ tự có $0 \le 1$. Khi đó $\mathrm{id}$ đơn điệu từ $\le_d$ tới $\le$, nhưng không đơn điệu theo chiều ngược lại, vì $0 \le 1$ còn $0 \le_d 1$ thì không đúng.
:::

::: solution exr:sipr-opposite-product
Một đẳng cấu $a \cong b$ trong $\mathcal{A}^{\mathrm{op}}$ là $(f, g, \eta, \varepsilon)$ với $f : \mathrm{hom}_{\mathcal{A}}(b, a)$, $g : \mathrm{hom}_{\mathcal{A}}(a, b)$, $f \circ_{\mathcal{A}} g = 1_a$ và $g \circ_{\mathcal{A}} f = 1_b$. Vậy $\Psi(f, g, \eta, \varepsilon) := (g, f, \eta, \varepsilon)$ là một đẳng cấu $a \cong b$ trong $\mathcal{A}$, và $\Psi$ là một tương đương. Vậy các đẳng cấu là các đẳng cấu của $\mathcal{A}$, đọc theo chiều ngược lại. Bằng quy nạp đường, $\Psi \circ \mathrm{idtoiso}_{\mathcal{A}^{\mathrm{op}}} \sim \mathrm{idtoiso}_{\mathcal{A}}$, nên @lem:eqvt-homotopic-equivalence và phần 2 của @prop:eqvt-two-of-three cho thấy $\mathrm{idtoiso}_{\mathcal{A}^{\mathrm{op}}}$ là một tương đương. Với $\mathcal{A} \times \mathcal{B}$, các đường giữa các cặp là các cặp đường, theo @thm:pths-sigma-paths với một họ hằng. Cũng vậy, một cặp $(f, g)$ là một đẳng cấu đúng khi $f$ và $g$ là các đẳng cấu. Các tương đương này và $\mathrm{idtoiso}_{\mathcal{A}} \times \mathrm{idtoiso}_{\mathcal{B}}$ trùng với $\mathrm{idtoiso}$ tại $\mathrm{refl}$, nên @prop:eqvt-two-of-three và @lem:eqvt-homotopic-equivalence kết thúc chứng minh.
:::

::: solution exr:sipr-magma-count
Các phép thử `TestMagmaClasses` và `TestOrbitStabilizer` của `examples/F11/structures` xác nhận mọi con số. Bổ đề Burnside (@thm:act-burnside) cho $S_3$ được áp dụng như sau. Một phép chuyển vị giữ cố định $0$ dời $9$ cặp $(x, y)$ thành $4$ quỹ đạo cỡ 2 và giữ cố định $(0, 0)$. Một bảng được giữ cố định cần $m(0, 0) = 0$, nên có $3^4 = 81$ bảng được giữ cố định. Một chu trình độ dài $3$ có $3$ quỹ đạo cỡ 3 trên các cặp và giữ cố định $3^3 = 27$ bảng. Vậy số lớp là
$$ (19683 + 3 \cdot 81 + 2 \cdot 27)/6 = 19980/6 = 3330. $$
Lớp của một bảng có $|S_n|/|\mathrm{Aut}|$ phần tử, theo @thm:act-orbit-stabilizer. Lấy tổng trên các lớp, ta được $\sum |S_n|/|\mathrm{Aut}| = n^{n^2}$, nên $\sum 1/|\mathrm{Aut}|$ là $16/2 = 8$ và $19683/6 = 6561/2$.
:::

::: solution exr:sipr-sixteen
Một bảng nhóm trên $\mathrm{Fin}(4)$ là cyclic hoặc Klein, theo chứng minh phần 1 của @ex:sipr-order-four. Một bảng cyclic có đúng một phần tử $d$ cấp 2, là bình phương của mỗi phần tử sinh $g$. Đơn vị $e$ và $d$ xác định bảng: $g^2 = d$, $g d = g^{-1}$, $d^2 = e$, và hai phần tử sinh có vai trò như nhau. Có $4 \cdot 3 = 12$ cách chọn, và mỗi cách chọn cho một nhóm, một bản sao của $\mathbb{Z}/4$ sau khi đặt lại tên. Trong một bảng Klein, mọi bình phương đều là $e$, và tích của hai phần tử khác nhau và khác $e$ là phần tử thứ ba. Vậy $e$ xác định bảng, và có $4$ bảng như vậy. Các bảng cyclic và các bảng Klein khác nhau, nên có $12 + 4 = 16$ bảng.
:::

::: solution exr:sipr-groups-direct
Với $G = ((X, u), \alpha)$ và $G' = ((Y, v), \beta)$, ta cho chuỗi
$$ (G = G') \simeq \sum_{p} \bigl(\mathrm{transport}(p, \alpha) = \beta\bigr) \simeq \sum_{p} H_{\alpha\beta}(\mathrm{idtoiso}(p)) \simeq \sum_{f : X \cong Y} H_{\alpha\beta}(f), $$
trong đó $p$ chạy trên $(X, u) = (Y, v)$. Bước thứ nhất là @thm:pths-sigma-paths. Với bước thứ hai, bằng quy nạp đường có gốc, lấy $p \equiv \mathrm{refl}$. Khi đó hai vế là $\alpha = \beta$ và $H_{\alpha\beta}(\mathrm{id})$. Các ánh xạ theo cả hai chiều đến từ Bước 2 của chứng minh @cor:sipr-groups và từ $\mathrm{refl}$. Cả hai vế đều là mệnh đề, vì $\mathrm{Grp}(X)$ là một tập hợp theo @thm:ntyp-relation-set. Bước thứ ba là @thm:sipr-sets-univalent cùng với phần 1 của @prop:eqvt-type-formers. Theo Bước 3 của chứng minh @cor:sipr-groups và phần 3 của @lem:sipr-structures-set, kiểu cuối cùng tương đương với các đẳng cấu của tiền phạm trù các nhóm. Ánh xạ hợp thành đưa $\mathrm{refl}$ tới ánh xạ đồng nhất, và @lem:eqvt-homotopic-equivalence kết thúc chứng minh như trong Bước 4 của @thm:sipr-sets-univalent.
:::

::: solution exr:sipr-equivalence-path
Với $b : \mathcal{B}_0$, thớ $\sum_a (F(a) = b)$ tương đương với $E(b) := \sum_a (F(a) \cong b)$, theo tính đơn trị của $\mathcal{B}$ và phần 1 của @thm:eqvt-total. Các Bước 1 và 2 của chứng minh @thm:sipr-fully-faithful cho thấy $E(b)$ là một mệnh đề có một phần tử. Vậy mỗi thớ của $F_0$ co rút được, và $F_0$ là một tương đương theo phần 2 của @thm:eqvt-contractible-fibres.

Với đường, ta chứng minh nhiều hơn: với mọi $\mathcal{B}$ và $e : \mathcal{A}_0 \simeq \mathcal{B}_0$, mỗi $F$ đầy đủ và trung thành với $F_0 = e$ cho $\mathcal{A} = \mathcal{B}$. Theo @thm:uafe-equivalence-induction, với tiên đề cho $\mathcal{U}_i$, lấy $\mathcal{B}_0 \equiv \mathcal{A}_0$ và $e \equiv \mathrm{id}$. Khi đó $F_0 = \mathrm{id}$, và bằng quy nạp đường, $F_0 \equiv \mathrm{id}$. Các tương đương $F_{a,a'}$ cho các đường $\mathrm{hom}_{\mathcal{A}}(a, a') = \mathrm{hom}_{\mathcal{B}}(a, a')$ theo tiên đề cho $\mathcal{U}_j$. Tính ngoại diên của hàm, dùng hai lần, ghép chúng thành một đường $h$ giữa hai họ. Phép vận chuyển dọc theo $h$ mang $1_a$ tới $F(1_a) = 1_a$ và mang $\circ_{\mathcal{A}}$ tới $\circ_{\mathcal{B}}$, theo @lem:uafe-transport-ua và @prop:pths-transport-functions. Các luật là các mệnh đề, nên @thm:pths-sigma-paths cho đường cần tìm. Các họ nằm trong $\mathcal{U}_{\max(i, j+1)}$, nên chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$, $\mathcal{U}_j$ và $\mathcal{U}_{\max(i, j+1)}$.
:::

::: solution exr:sipr-lean
Kéo đích về dọc theo `e.symm`, ánh xạ này là đơn ánh. Sau đó `map_mul` tách cả hai vế, và `hG` đổi chỗ các thừa số.

```lean
import Mathlib.Algebra.Group.Equiv.Defs

example {G H : Type} [Mul G] [Mul H] (e : G ≃* H)
    (hG : ∀ a b : G, a * b = b * a) : ∀ x y : H, x * y = y * x := by
  intro x y
  apply e.symm.injective
  rw [map_mul, map_mul, hG]
```

Lời giải này đã được kiểm tra bằng Lean 4.36.0 và Mathlib trên máy kiểm thử của chúng tôi.

Đây là chứng minh bằng tay của @exr:sipr-commutative: Lean không có phép vận chuyển dọc theo một đường $G = H$.
:::
