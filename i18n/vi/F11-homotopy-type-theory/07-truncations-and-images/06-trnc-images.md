---
title: "Ảnh"
source: content/F11-homotopy-type-theory/07-truncations-and-images/06-trnc-images.md
source_hash: "cbf8eaca"
translator: agent
reviewed_by: ""
---

Trong lý thuyết tập hợp, một ánh xạ $f : A \to B$ được phân tích qua ảnh của nó: trước hết là một toàn ánh lên ảnh, rồi phép bao hàm của ảnh vào $B$. Mục này làm điều tương tự ở mỗi bậc $n$. Mỗi ánh xạ là một ánh xạ $n$-liên thông, tiếp theo là một ánh xạ $n$-chặt cụt, và phân tích đó là duy nhất: kiểu của mọi phân tích như thế co rút được.

## Ảnh và toàn ánh

::: definition def:trnc-image (Ảnh và toàn ánh) {lean="none: Mathlib's Set.range is a subset with a Prop membership, so the n-image for n above -1 has no counterpart there"}
Cho $n \ge -2$, $A : \mathcal{U}_i$, $B : \mathcal{U}_j$ và $f : A \to B$.

1. **n-ảnh** (n-image) của $f$ là kiểu
$$ \mathrm{im}_n(f) := \sum_{b : B} \lVert \mathrm{fib}_f(b) \rVert_n, $$
một kiểu của $\mathcal{U}_{\max(i, j)}$. Đi kèm với nó là $h_f : A \to \mathrm{im}_n(f)$, $h_f(a) := (f(a), \lvert (a, \mathrm{refl}_{f(a)}) \rvert_n)$, và $g_f := \mathrm{pr}_1 : \mathrm{im}_n(f) \to B$. Ảnh của $f$ là $\mathrm{im}(f) := \mathrm{im}_{-1}(f)$.
2. Ánh xạ $f$ là một **toàn ánh giữa các kiểu** (surjective map of types), hay gọn hơn là một toàn ánh, nếu có một phần tử của
$$ \prod_{b : B} \lVert \mathrm{fib}_f(b) \rVert. $$
:::

Ta có $g_f \circ h_f \equiv f$ theo phán đoán. Nói bằng lời, $f$ là toàn ánh nếu với mỗi $b : B$, tồn tại thuần túy một $a : A$ với $f(a) = b$. Phần tử $a$ không phải là dữ liệu. Một mệnh đề có một phần tử thì co rút được, nên $f$ là toàn ánh khi và chỉ khi nó là $(-1)$-liên thông. Một phần tử của $\mathrm{im}(f)$ là một $b : B$ kèm một chứng minh rằng $b$ thuộc ảnh theo nghĩa tồn tại thuần túy, và một chứng minh của một mệnh đề không thêm cấu trúc nào. Vậy $\mathrm{im}(f)$ là một kiểu con của $B$ theo nghĩa của @def:ntyp-subtype.

Hai ánh xạ này thuộc đúng loại cần có. Để chứng minh, ta cần thêm một sự kiện về các ánh xạ liên thông.

::: lemma lem:trnc-connected-to-ntype (Các ánh xạ liên thông đi vào một n-kiểu) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $n \ge -2$, cho $T, Y : \mathcal{U}_k$ với $Y$ là một $n$-kiểu, và cho $e : \lVert T \rVert_n \to Y$. Khi đó $e \circ \lvert \cdot \rvert_n$ là $n$-liên thông khi và chỉ khi $e$ là một tương đương. Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_k$.
:::

::: proof
Với $n = -2$, cả hai vế đều đúng: mỗi ánh xạ đều là $(-2)$-liên thông, và $e$ là một ánh xạ giữa hai kiểu co rút được. Cho $n \ge -1$ và $u := e \circ \lvert \cdot \rvert_n$.

Cho $e$ là một tương đương. Cho $P$ là một họ các $n$-kiểu trên $Y$. Ánh xạ $s \mapsto s \circ e$ là một tương đương theo @cor:uafe-precompose, và $s' \mapsto s' \circ \lvert \cdot \rvert_n$ là một tương đương theo @prop:trnc-universal. Hợp thành $s \mapsto s \circ u$ của chúng là một tương đương. Nghịch đảo của nó cho lát cắt và đồng luân của phần 2 của @thm:trnc-connected-induction, nên $u$ là $n$-liên thông.

Cho $u$ là $n$-liên thông. Đặt $P(y) := \mathrm{fib}_e(y)$. Đó là một họ các $n$-kiểu theo phần 3 của @thm:ntyp-closure, vì $\lVert T \rVert_n$ và các kiểu đường của $Y$ là các $n$-kiểu. Ta có $(\lvert t \rvert_n, \mathrm{refl}) : P(u(t))$, vì $e(\lvert t \rvert_n) \equiv u(t)$. Phần 1 của @thm:trnc-connected-induction cho $s : \prod_{y} P(y)$ và một đồng luân $K : s \circ u \sim \lambda t.\, (\lvert t \rvert_n, \mathrm{refl})$. Đặt $g(y) := \mathrm{pr}_1(s(y))$. Khi đó $\mathrm{pr}_2(s(y)) : e(g(y)) = y$, tức là một đồng luân $e \circ g \sim \mathrm{id}_Y$. Để có $g(e(z)) = z$, dùng quy nạp vào các đường. Tại $z \equiv \lvert t \rvert_n$, đường $\mathrm{ap}_{\mathrm{pr}_1}(K(t))$ đi từ $g(u(t))$ tới $\lvert t \rvert_n$. Vậy $g$ là một nghịch đảo kèm hai đồng luân.
:::

::: lemma lem:trnc-image-parts (Hai phần của ảnh) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the n-image for n above -1 has no counterpart there"}
Cho $n \ge -2$ và $f : A \to B$. Khi đó $g_f$ là $n$-chặt cụt, và $h_f$ là $n$-liên thông. Chứng minh không dùng tiên đề nào.
:::

::: proof
Thớ của $g_f = \mathrm{pr}_1$ trên $b$ tương đương với $\lVert \mathrm{fib}_f(b) \rVert_n$ theo @prop:eqvt-fibre-projection, và đây là một $n$-kiểu. Phần 2 của @thm:ntyp-closure cho khẳng định thứ nhất.

Với khẳng định thứ hai, cho $\beta : A \simeq \sum_{b} \mathrm{fib}_f(b)$, $\beta(a) := (f(a), (a, \mathrm{refl}))$, là tương đương của @prop:eqvt-total-fibres. Cho $\varphi_b := \lvert \cdot \rvert_n : \mathrm{fib}_f(b) \to \lVert \mathrm{fib}_f(b) \rVert_n$. Khi đó $h_f \equiv \mathrm{tot}(\varphi) \circ \beta$. Nhờ quy nạp trên kiểu Σ, một điểm của $\mathrm{im}_n(f)$ là một cặp $(b, v)$, và
$$ \mathrm{fib}_{h_f}((b, v)) \simeq \mathrm{fib}_{\mathrm{tot}(\varphi)}((b, v)) \simeq \mathrm{fib}_{\varphi_b}(v). $$
Tương đương thứ nhất là phần 1 của @prop:eqvt-type-formers, áp dụng cho $\beta$ với dữ liệu nửa liên hợp của nó từ @thm:eqvt-adjointify. Tương đương thứ hai là @lem:eqvt-fibres-agree. Thớ cuối cùng là $n$-liên thông theo @lem:trnc-unit-connected, và phần 3 của @lem:trnc-functor chuyển tính chất này dọc theo các tương đương.
:::

## Tính duy nhất của phân tích

::: theorem thm:trnc-image-factorization (Phân tích qua ảnh) {lean="none: univalence is false in Lean, and the uniqueness is a statement about paths in a universe"}
Cho $n \ge -2$, $A : \mathcal{U}_i$, $B : \mathcal{U}_j$ và $f : A \to B$, và cho $k \ge \max(i, j)$. Kiểu
$$ \mathrm{Fact}_n(f) := \sum_{X : \mathcal{U}_k} \ \sum_{h : A \to X} \ \sum_{g : X \to B} \mathrm{isConn}_n(h) \times \mathrm{isTrunc}_n(g) \times (g \circ h \sim f) $$
co rút được. Ở đây $\mathrm{isConn}_n(h)$ và $\mathrm{isTrunc}_n(g)$ nói rằng mọi thớ của $h$ là $n$-liên thông và mọi thớ của $g$ là $n$-kiểu. Bộ $(\mathrm{im}_n(f), h_f, g_f, \ldots, \lambda a.\, \mathrm{refl})$ là một phần tử, nên nó là một tâm. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_k$ và $\mathcal{U}_{k+1}$.
:::

Bộ trong định lý là một phần tử theo @lem:trnc-image-parts, vì $\mathrm{im}_n(f)$ nằm trong $\mathcal{U}_{\max(i, j)}$ nên cũng nằm trong $\mathcal{U}_k$. Chứng minh đi theo một kế hoạch bốn bước.

1. Thay cặp $(X, g)$, với $g$ là $n$-chặt cụt, bằng một họ $Q$ các $n$-kiểu trên $B$.
2. Thay cặp $(h, H)$ bằng một lát cắt $d : \prod_{a : A} Q(f(a))$.
3. Chỉ ra rằng $h$ là $n$-liên thông khi và chỉ khi các ánh xạ $e_b : \lVert \mathrm{fib}_f(b) \rVert_n \to Q(b)$ mà $d$ cho là các tương đương.
4. Chỉ ra rằng kiểu còn lại $\prod_{b} \sum_{Y} (\lVert \mathrm{fib}_f(b) \rVert_n \simeq Y)$ co rút được.

::: proof
Mỗi bước thay kiểu đang xét bằng một kiểu tương đương, và một kiểu tương đương với một kiểu co rút được thì co rút được, theo phần 2 của @thm:ntyp-closure. Có hai công cụ được dùng nhiều lần. Thứ nhất, nếu $\psi : D' \to D$ là một tương đương thì $\sum_{y : D} C(y) \simeq \sum_{x : D'} C(\psi(x))$, theo phần 1 của @prop:eqvt-type-formers cùng với @thm:eqvt-adjointify. Thứ hai, hai mệnh đề có các ánh xạ theo cả hai chiều thì tương đương (@lem:ntyp-logical-equivalence). Ta cũng có thể đổi thứ tự các thành phần của một kiểu Σ, nhờ quy nạp trên kiểu Σ. Viết $F_b := \lVert \mathrm{fib}_f(b) \rVert_n$.

Bước 1. Đổi thứ tự để viết $\mathrm{Fact}_n(f)$ thành $\sum_{(X, g)} C(X, g)$ với
$$ C(X, g) := \mathrm{isTrunc}_n(g) \times \sum_{h : A \to X} \ (g \circ h \sim f) \times \mathrm{isConn}_n(h). $$
Ánh xạ $\psi(Q) := (\sum_{b : B} Q(b), \mathrm{pr}_1)$ là một tương đương $(B \to \mathcal{U}_k) \to \sum_{X : \mathcal{U}_k} (X \to B)$ theo @thm:uafe-families-maps, với các tiên đề cho $\mathcal{U}_k$ và $\mathcal{U}_{k+1}$. Công cụ thứ nhất cho $\mathrm{Fact}_n(f) \simeq \sum_{Q} C(\psi(Q))$. Trong $C(\psi(Q))$, thừa số thứ nhất là $\mathrm{isTrunc}_n(\mathrm{pr}_1)$. Các thớ của $\mathrm{pr}_1$ tương đương với các $Q(b)$ theo @prop:eqvt-fibre-projection. Vậy thừa số này tương đương với $\prod_b \mathrm{isTrunc}_n(Q(b))$, theo công cụ thứ hai.

Bước 2. Cố định $Q$ với $t : \prod_b \mathrm{isTrunc}_n(Q(b))$. Với $d : \prod_{a} Q(f(a))$, đặt $h_d(a) := (f(a), d(a))$. Khi đó $\mathrm{pr}_1 \circ h_d \equiv f$, với đồng luân $\lambda a.\, \mathrm{refl}$. Ánh xạ $d \mapsto (h_d, \lambda a.\, \mathrm{refl})$ là một tương đương
$$ \prod_{a : A} Q(f(a)) \simeq \sum_{h : A \to \sum_b Q(b)} (\mathrm{pr}_1 \circ h \sim f). $$
Thật vậy, theo @prop:uafe-choice, vế phải là $\prod_a \mathrm{fib}_{\mathrm{pr}_1}(f(a))$, và @prop:eqvt-fibre-projection cùng với @cor:uafe-pi-fibrewise đồng nhất kiểu này với vế trái. Ánh xạ $v \mapsto ((f(a), v), \mathrm{refl})$ của @prop:eqvt-fibre-projection làm cho hợp thành trở thành ánh xạ đã nêu. Công cụ thứ nhất cho
$$ \mathrm{Fact}_n(f) \simeq \sum_{Q : B \to \mathcal{U}_k} \ \sum_{t} \ \sum_{d : \prod_a Q(f(a))} \mathrm{isConn}_n(h_d). $$

Bước 3. Cố định $Q$ và $t$.

Trước hết, cho $n = -2$. Khi đó $F_b \equiv \mathbf{1}$, và $t$ nói rằng mỗi $Q(b)$ co rút được. Vậy $\prod_a Q(f(a))$ co rút được, theo @thm:uafe-weak-funext. Với mỗi $d$, kiểu $\mathrm{isConn}_{-2}(h_d)$ là một mệnh đề có một phần tử, nên nó co rút được. Theo phần 3 của @thm:ntyp-closure, $\sum_d \mathrm{isConn}_{-2}(h_d)$ co rút được. Ở vế kia, $\mathbf{1} \to Q(b)$ co rút được theo phần 4 của @thm:ntyp-closure. Với mỗi $e : \mathbf{1} \to Q(b)$, kiểu $\mathrm{biinv}(e)$ là một mệnh đề, theo phần 2 của @thm:uafe-equivalence-property. Nó có một phần tử, vì một ánh xạ giữa hai kiểu co rút được là một tương đương. Vậy $F_b \simeq Q(b)$ co rút được với mỗi $b$, và $\prod_b (F_b \simeq Q(b))$ cũng vậy. Hai kiểu co rút được thì tương đương với nhau, và điều này cho công thức ở cuối bước này.

Từ đây trở đi, cho $n \ge -1$ và cố định $d$. Định nghĩa $e_b : F_b \to Q(b)$ bằng quy nạp vào $n$-kiểu $Q(b)$, với $e_b(\lvert (a, p) \rvert_n) \equiv \mathrm{transport}^Q(p, d(a))$. Đặt $\varphi_b := e_b \circ \lvert \cdot \rvert_n : \mathrm{fib}_f(b) \to Q(b)$. Với $\beta$ như trong chứng minh của @lem:trnc-image-parts,
$$ \mathrm{tot}(\varphi)(\beta(a)) \equiv (f(a), \mathrm{transport}^Q(\mathrm{refl}, d(a))) \equiv h_d(a). $$
Như trong chứng minh đó, $\mathrm{fib}_{h_d}((b, v)) \simeq \mathrm{fib}_{\varphi_b}(v)$. Vậy $h_d$ là $n$-liên thông khi và chỉ khi mỗi $\varphi_b$ là như thế. Theo @lem:trnc-connected-to-ntype, điều này đúng khi và chỉ khi mỗi $e_b$ là một tương đương. Cả $\mathrm{isConn}_n(h_d)$ và $\prod_b \mathrm{biinv}(e_b)$ đều là mệnh đề, theo @thm:ntyp-closure, phần 2 của @thm:uafe-equivalence-property và @prop:ntyp-prop-characterization. Vậy công cụ thứ hai cho $\mathrm{isConn}_n(h_d) \simeq \prod_b \mathrm{biinv}(e_b)$.

Tiếp theo, $d \mapsto e$ là một tương đương $\prod_a Q(f(a)) \simeq \prod_b (F_b \to Q(b))$. Nghịch đảo của nó đưa $e$ tới $\lambda a.\, e_{f(a)}(\lvert (a, \mathrm{refl}) \rvert_n)$. Một hợp thành là $\lambda a.\, \mathrm{transport}^Q(\mathrm{refl}, d(a)) \equiv d$. Với hợp thành kia, một đường giữa hai giá trị tại $w : F_b$ có được từ quy nạp vào các đường, đưa về $w \equiv \lvert (a, p) \rvert_n$, và từ quy nạp đường có gốc theo $p$ với $b$ tự do. Tính ngoại diên của hàm kết thúc chứng minh. Với công cụ thứ nhất và @prop:uafe-choice, ta được
$$ \mathrm{Fact}_n(f) \simeq \sum_{Q} \ \sum_{t} \ \prod_{b : B} (F_b \simeq Q(b)). $$

Bước 4. Hai lần dùng @prop:uafe-choice đưa phép lấy tích ra ngoài:
$$ \mathrm{Fact}_n(f) \simeq \prod_{b : B} \ \sum_{Y : \mathcal{U}_k} \mathrm{isTrunc}_n(Y) \times (F_b \simeq Y). $$
Cố định $b$. Nếu $F_b \simeq Y$ thì $Y$ là một $n$-kiểu theo phần 2 của @thm:ntyp-closure, nên $\mathrm{isTrunc}_n(Y)$ là một mệnh đề có một phần tử, và nó co rút được. Vậy phép chiếu bỏ đi $\mathrm{isTrunc}_n(Y)$ có các thớ co rút được, theo @prop:eqvt-fibre-projection, và nó là một tương đương theo phần 2 của @thm:eqvt-contractible-fibres. Bây giờ $\sum_{Y : \mathcal{U}_k} (F_b \simeq Y)$ co rút được theo @lem:uafe-equivalences-contractible, với tiên đề cho $\mathcal{U}_k$, vì $F_b : \mathcal{U}_k$. Tích trên $b$ của các kiểu co rút được thì co rút được theo @thm:uafe-weak-funext.
:::

Vậy phân tích qua ảnh là phân tích duy nhất, sai khác một đường. Nếu $f = g \circ h$ với $h$ là $n$-liên thông và $g$ là $n$-chặt cụt, thì kiểu ở giữa $X$ bằng $\mathrm{im}_n(f)$, qua một đường đưa $h$ tới $h_f$ và $g$ tới $g_f$. Với mỗi $k \ge \max(i, j)$, tâm có cùng một kiểu ở giữa là $\mathrm{im}_n(f)$, nằm trong $\mathcal{U}_{\max(i, j)}$.

## Hai hệ quả

::: corollary cor:trnc-surjective-embedding (Một phép nhúng là toàn ánh thì là một tương đương) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the proof by fibers and truncation has no content there"}
Cho $n \ge -2$ và $f : A \to B$.

1. Nếu $f$ là $n$-liên thông và $n$-chặt cụt thì $f$ là một tương đương.
2. Nếu $f$ là một toàn ánh và là một phép nhúng thì $f$ là một tương đương.
:::

::: proof
Phần 1. Cho $b : B$. Thớ $\mathrm{fib}_f(b)$ là một $n$-kiểu, nên $\lvert \cdot \rvert_n : \mathrm{fib}_f(b) \simeq \lVert \mathrm{fib}_f(b) \rVert_n$ theo @cor:trnc-of-ntype. Vế phải co rút được, nên thớ co rút được. Phần 2 của @thm:eqvt-contractible-fibres cho khẳng định.

Phần 2. Mỗi thớ $\mathrm{fib}_f(b)$ của phép nhúng $f$ là một mệnh đề, theo @cor:ntyp-embedding-fibres. Tính toàn ánh cho một phần tử của $\lVert \mathrm{fib}_f(b) \rVert$. @cor:trnc-recursion, áp dụng cho ánh xạ đồng nhất của mệnh đề $\mathrm{fib}_f(b)$, đưa nó tới một phần tử của $\mathrm{fib}_f(b)$. Một mệnh đề có một phần tử thì co rút được, và phần 2 của @thm:eqvt-contractible-fibres kết thúc chứng minh.
:::

Trong phần 2, ta lấy được dữ liệu ra khỏi $\lVert \mathrm{fib}_f(b) \rVert$ chỉ vì $\mathrm{fib}_f(b)$ là một mệnh đề. Với một toàn ánh không phải là phép nhúng, như $\mathbf{2} \to \mathbf{1}$, phép chặt cụt không cho phần tử nào của một thớ với thành phần thứ nhất được nêu tên.

::: example ex:trnc-image-fin (Ảnh của một ánh xạ Fin 6 → Fin 4)
Cho $f : \mathrm{Fin}(6) \to \mathrm{Fin}(4)$ có các giá trị $0, 2, 0, 3, 2, 0$ tại $0, 1, 2, 3, 4, 5$. Theo @thm:pths-coproduct, mỗi kiểu đường giữa hai phần tử của $\mathrm{Fin}(4)$ hoặc rỗng hoặc co rút được. Vậy $\mathrm{fib}_f(0)$ có ba phần tử $(0, \mathrm{refl})$, $(2, \mathrm{refl})$ và $(5, \mathrm{refl})$ sai khác các đường, $\mathrm{fib}_f(2)$ có hai và $\mathrm{fib}_f(3)$ có một. Thớ $\mathrm{fib}_f(1)$ rỗng: xét từng trường hợp trên sáu phần tử của $\mathrm{Fin}(6)$, ta được một ánh xạ $\mathrm{fib}_f(1) \to \mathbf{0}$.

1. Ảnh. Kiểu $\lVert \mathrm{fib}_f(b) \rVert$ co rút được với $b = 0, 2, 3$, vì nó là một mệnh đề có một phần tử. Với $b = 1$, nó rỗng, theo @cor:trnc-recursion. Vậy $\mathrm{im}(f)$ có ba điểm, mỗi điểm nằm trên một trong các số $0, 2, 3$. Ánh xạ $h_f$ là một toàn ánh lên ảnh, và $g_f$ là một phép nhúng vào $\mathrm{Fin}(4)$.
2. $0$-ảnh. Mỗi thớ là một tập hợp theo phần 3 của @thm:ntyp-closure, vì $\mathrm{Fin}(6)$ là một tập hợp theo @thm:ntyp-hedberg. Vậy $\lVert \mathrm{fib}_f(b) \rVert_0 \simeq \mathrm{fib}_f(b)$, và $\mathrm{im}_0(f) \simeq \sum_b \mathrm{fib}_f(b) \simeq \mathrm{Fin}(6)$ theo @prop:eqvt-total-fibres. Sai khác một tương đương, phân tích này là ánh xạ đồng nhất rồi tới $f$. Điều này đúng với mỗi ánh xạ giữa các tập hợp: ánh xạ đó vốn đã là $0$-chặt cụt.

@fig:trnc-factorization vẽ cả hai phân tích. Phép tính hữu hạn này cho thấy ảnh là gì với ánh xạ này. Nó không nói gì về các ánh xạ giữa những kiểu không phải là tập hợp, nơi các thớ mang theo các đường.
:::

::: figure fig:trnc-factorization {fig=f11-trnc-factorization width=0.9}
Ánh xạ $f : \mathrm{Fin}(6) \to \mathrm{Fin}(4)$ với các giá trị $0, 2, 0, 3, 2, 0$. Ở hàng trên, nó được phân tích qua $\mathrm{im}(f)$, có ba điểm: một toàn ánh $h_f$, rồi một phép nhúng $g_f$. Ở hàng dưới, nó được phân tích qua $\mathrm{im}_0(f)$, có sáu điểm: ánh xạ đồng nhất, rồi $f$, sai khác tương đương $\mathrm{im}_0(f) \simeq \mathrm{Fin}(6)$.
:::

::: check chk:trnc-images

1. Ánh xạ $\mathbf{2} \to \mathbf{1}$ có phải là một toàn ánh không? Nó có phải là một phép nhúng không?
2. $\mathrm{im}_{-2}(f)$ và $h_f$ là gì với một ánh xạ $f : A \to B$? Vì sao $g_f$ là $(-2)$-chặt cụt khi và chỉ khi nó là một tương đương?
3. Trong bước 4 của chứng minh của @thm:trnc-image-factorization, vì sao $\mathrm{isTrunc}_n(Y)$ co rút được một khi $F_b \simeq Y$?
:::
