---
title: "Lời giải"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/solutions.md
source_hash: "7855b982"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ntyp-opening

1. Một vòng tại một kiểu $X$ trong $\mathcal{U}_0$ là một đường $X = X$, và theo tính đơn trị, các vòng này tương ứng với các tương đương $X \simeq X$. Vậy các vòng phụ thuộc vào $X$. Tại $\mathbf{2}$ có hai vòng. Tại $\mathbf{2} \times \mathbf{2}$, ánh xạ đồng nhất, phép đổi chỗ trong nhân tử thứ nhất và phép đổi chỗ trong nhân tử thứ hai là ba tương đương khác nhau, nên chúng cho ba vòng khác nhau. Một hàng của bảng mô tả một điểm, còn bậc nói về mọi điểm.
2. Ô đó đếm các đường từ một điểm tới một điểm. Từ $0_{\mathbf{2}}$ tới chính nó có một đường, và từ $0_{\mathbf{2}}$ tới $1_{\mathbf{2}}$ không có đường nào. Vậy số đếm phụ thuộc vào cặp điểm.
3. Không có đường nào từ $0_{\mathbf{2}}$ tới $1_{\mathbf{2}}$, theo @prop:mltt-true-false. Vậy không có cặp nào gồm hai đường như thế, và khẳng định “giữa hai đường song song có một đường” không có trường hợp nào phải kiểm tra ở đây.
:::

::: answer chk:ntyp-propositions

1. Với $\mathbf{1}$, lấy $\lambda x.\, (\star, c)$, trong đó $c : \prod_{y : \mathbf{1}} \star = y$ được định nghĩa bằng quy nạp theo $y$ với $c(\star) := \mathrm{refl}_\star$. Với $\mathbf{0}$, lấy $\lambda z.\, \mathrm{ind}_{\mathbf{0}}(z)$.
2. Chứng minh cần việc $A$ là một tập hợp để có một đường giữa hai đường $f(x, y)$ và $g(x, y)$. Đây là chỗ dùng @prop:ntyp-prop-characterization. Tính ngoại diên của hàm được dùng hai lần cho $\mathrm{isProp}(A)$, một lần cho biến $y$ và một lần cho $x$. Tiên đề được dùng là tiên đề cho $\mathcal{U}_i$.
3. $\mathrm{hProp}_{\mathcal{U}_0}$ là một kiểu của $\mathcal{U}_1$, vì nó là một kiểu $\Sigma$ trên $\mathcal{U}_0 : \mathcal{U}_1$. Phần 2 cho một đường trong $\mathcal{U}_0$, và phần này dùng tiên đề cho $\mathcal{U}_0$.
:::

::: answer chk:ntyp-subtypes

1. Cho $a : A$. Nếu $\mathrm{pr}_1$ là một phép nhúng thì $\mathrm{ap}_{\mathrm{pr}_1} : ((a, 0_{\mathbf{2}}) = (a, 1_{\mathbf{2}})) \to (a = a)$ sẽ là một tương đương. Áp dụng nghịch đảo của nó cho $\mathrm{refl}_a$, ta được một đường $(a, 0_{\mathbf{2}}) = (a, 1_{\mathbf{2}})$. Khi đó $\mathrm{ap}_{\mathrm{pr}_2}$ của đường này là một đường $0_{\mathbf{2}} = 1_{\mathbf{2}}$, và @prop:mltt-true-false cho một phần tử của $\mathbf{0}$.
2. Theo @thm:eqvt-ap-equivalence, một tương đương $f$ làm cho mỗi $\mathrm{ap}_f$ là một tương đương. Đây chính là định nghĩa của một phép nhúng.
3. Nhân tử thứ hai của $\mathrm{isPrime}(n)$ là một kiểu $\Pi$ theo $d$ gồm các ánh xạ tới một mệnh đề. Để chỉ ra rằng nó là một mệnh đề, ta dùng @thm:uafe-funext, vì ta chỉ biết hai hàm như thế bằng nhau qua các giá trị của chúng.
:::

::: answer chk:ntyp-hedberg

1. Đó là giả thiết rằng mỗi $R(x, y)$ là một mệnh đề. Với $R(x, y) := (x = y)$, giả thiết này nói rằng $A$ là một tập hợp, và đó chính là kết luận. Với $A := \mathcal{U}_0$, giả thiết này sai, theo @prop:uafe-universe-not-set.
2. Phép quyết định $d$ định nghĩa $\kappa_{x, y}$, và ta chứng minh $\kappa_{x, y}$ là hàm hằng bằng quy nạp theo phần tử $d(x, y)$ của tổng. Quy nạp đường có gốc dựng đường $p = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, y}(p)$.
3. Một đường $e : (x, u) = (y, v)$ cho một thành phần thứ nhất $p'$, và nó không nhất thiết là đường $p$ mà phép quyết định trên $A$ đã cho. Phép bác bỏ $m$ nói về $\mathrm{transport}^B(p, u) = v$. Để dùng $m$, ta phải chuyển $q'$ từ $p'$ sang $p$, và việc này cần một đường $p' = p$. Trong một tập hợp có một đường như thế.
:::

::: answer chk:ntyp-hierarchy

1. Một $1$-kiểu có mức h bằng $3$ trong F7, và một kiểu có mức h bằng $1$ là một $(-1)$-kiểu, tức là một mệnh đề. Nói chung, bậc $n$ ở đây là mức h bằng $n + 2$ trong F7.
2. Giá trị $t(\mathrm{refl}_{s(x)})$ tính ra $H(x)^{-1} \bullet H(x)$. Đường $H(x)$ là một phần của dữ liệu đã cho, và không có gì làm cho nó là $\mathrm{refl}$. Vậy hạng thức này không tính ra $\mathrm{refl}_x$. Luật của @thm:idty-groupoid chỉ cho một đường.
3. Tính ngoại diên của hàm biến $f = g$ thành $\prod_{x : A} (f(x) = g(x))$, và phép quy nạp chỉ xét các giá trị $f(x) = g(x)$. Tại $n = -2$, @thm:uafe-weak-funext đúng với mọi $A$. Vậy lập luận không bao giờ dùng đến kiểu $A$.
:::

::: answer chk:ntyp-universe

1. $\mathcal{U}_0^{\leq 1}$ là một kiểu của $\mathcal{U}_1$, và theo @thm:ntyp-type-of-types, nó là một $2$-kiểu.
2. Mỗi $f : \mathbf{1} \to \mathbf{1}$ là một tương đương, với chính nó làm nghịch đảo trái và nghịch đảo phải, và với các đồng luân có được nhờ quy nạp trên $\mathbf{1}$. Vậy mỗi $\mathrm{biinv}(f)$ co rút được theo phần 2 của @thm:uafe-equivalence-property. Kiểu $\mathbf{1} \to \mathbf{1}$ co rút được theo @thm:uafe-weak-funext. Vậy $\mathbf{1} \simeq \mathbf{1}$ là một kiểu $\Sigma$ của các kiểu co rút được, và nó co rút được theo @prop:eqvt-sigma-contractible. Một phần tử của $\mathbf{0} \simeq \mathbf{1}$ có một nghịch đảo $g : \mathbf{1} \to \mathbf{0}$, và $g(\star) : \mathbf{0}$. Vậy $\mathbf{0} \simeq \mathbf{1}$ rỗng, và nó không phải là một $(-2)$-kiểu, mặc dù $\mathbf{1}$ là một $(-2)$-kiểu.
3. Cho $f$ là một phép nhúng. Mỗi $\mathrm{ap}_f$ là một tương đương. Phần 1 của @lem:eqvt-biinv-inverse và @thm:eqvt-adjointify làm cho nó trở thành một tương đương nửa liên hợp, nên các thớ của nó co rút được theo phần 1 của @thm:eqvt-contractible-fibres, và $\mathrm{ap}_f$ là $(-2)$-chặt cụt. Theo @prop:ntyp-truncated-maps với $n = -1$, $f$ là $(-1)$-chặt cụt.
:::

::: answer chk:ntyp-loops

1. Một kiểu $A$ là một $1$-kiểu khi và chỉ khi, với mọi điểm $a$, kiểu của các $2$-vòng tại $\mathrm{refl}_a$ co rút được. Đó là các đường $\mathrm{refl}_a = \mathrm{refl}_a$ trong $a = a$.
2. Với $n = -2$, bổ đề sẽ nói rằng $A$ là một mệnh đề khi mỗi $a = a$ co rút được. Kiểu $\mathbf{2}$ là một phản ví dụ. Các kiểu vòng của nó co rút được, vì $\mathbf{2}$ là một tập hợp (@lem:ntyp-decidable-closure và @thm:ntyp-hedberg), nhưng $0_{\mathbf{2}} = 1_{\mathbf{2}}$ rỗng (@prop:mltt-true-false).
3. $\Omega^2(\mathcal{U}_0, \mathbf{2})$ co rút được, còn $\Omega(\mathcal{U}_0, \mathbf{2})$ thì không, vì nó có hai phần tử khác nhau là $\mathrm{refl}_{\mathbf{2}}$ và $\mathrm{ua}(\mathrm{exch})$.
:::

::: answer chk:ntyp-logic

1. Bước 4 cho một đường có chứa $f(\mathbf{2})$ tại phần tử đã được vận chuyển $\mathrm{transport}^{X \mapsto \neg\neg X}(p^{-1}, u)$, chứ không phải tại $u$. Nếu không có một đường giữa hai phần tử này thì hai giá trị của $f(\mathbf{2})$ có thể khác nhau, và ta sẽ không thu được một điểm bất động của $\mathrm{exch}$. Vì $\neg\neg\mathbf{2}$ là một mệnh đề, phép vận chuyển này không ảnh hưởng gì.
2. $\mathrm{LEM}_i$ là một kiểu $\Pi$ theo $P : \mathcal{U}_i$. Miền $\mathcal{U}_i$ là một kiểu của $\mathcal{U}_{i+1}$ chứ không phải của $\mathcal{U}_i$, nên kiểu $\Pi$ này nằm trong $\mathcal{U}_{i+1}$.
3. Có. Cho $l : \mathrm{LEM}_i$, cho $P : \mathcal{U}_i$ với $s : \mathrm{isProp}(P)$, và cho $w : \neg\neg P$. Xét từng trường hợp của $l(P, s)$, lấy $p$ khi nó là $\mathrm{inl}(p)$ và lấy $\mathrm{ind}_{\mathbf{0}}(w(n))$ khi nó là $\mathrm{inr}(n)$. Ta được một hàm chỉ trên các mệnh đề, nên @thm:ntyp-no-naive-negation không áp dụng được cho hàm này.
:::

## Bài tập

::: solution exr:ntyp-small-props
Với $\mathbf{0}$, kiểu $\mathrm{isProp}(\mathbf{0})$ có phần tử $\lambda x\, y.\, \mathrm{ind}_{\mathbf{0}}(x)$. Với $\mathbf{1}$, quy nạp theo cả hai đối số đưa mục tiêu về $\star = \star$, và $\mathrm{refl}_\star$ là một phần tử của kiểu này. Nếu $\mathbf{2}$ là một mệnh đề, ta sẽ được một đường $0_{\mathbf{2}} = 1_{\mathbf{2}}$, và @prop:mltt-true-false sẽ cho một phần tử của $\mathbf{0}$.

Chỉ $\mathbf{1}$ co rút được. Kiểu $\mathbf{0}$ không có tâm, và $\mathbf{2}$ không phải là một mệnh đề, trong khi mọi kiểu co rút được đều là một mệnh đề (@prop:ntyp-cumulative).
:::

::: solution exr:ntyp-product-prop
Cho $(a, b)$ và $(a', b')$ là các phần tử của $A \times B$. Các giả thiết cho $p : a = a'$ và $q : b = b'$. Nhờ quy nạp đường có gốc theo $p$ rồi theo $q$, có một đường $(a, b) = (a', b')$: với $p \equiv \mathrm{refl}$ và $q \equiv \mathrm{refl}$, đó là $\mathrm{refl}_{(a, b)}$. Mỗi cặp đều có dạng này theo quy tắc quy nạp của tích. Chứng minh không dùng tính ngoại diên của hàm.
:::

::: solution exr:ntyp-sum-prop
Cho $A + B$ là một mệnh đề, và cho $(a, b) : A \times B$. Khi đó có một đường $\mathrm{inl}(a) = \mathrm{inr}(b)$, và @thm:pths-coproduct đưa đường này tới một phần tử của $\mathbf{0}$.

Ngược lại, cho $e : A \times B \to \mathbf{0}$. Ta dựng một đường $x = y$ với $x, y : A + B$ theo từng trường hợp. Với $\mathrm{inl}(a)$ và $\mathrm{inl}(a')$, áp dụng $\mathrm{ap}_{\mathrm{inl}}$ cho một đường $a = a'$. Với $\mathrm{inr}(b)$ và $\mathrm{inr}(b')$, áp dụng $\mathrm{ap}_{\mathrm{inr}}$ cho một đường $b = b'$. Với $\mathrm{inl}(a)$ và $\mathrm{inr}(b)$, hoặc theo thứ tự ngược lại, từ $e(a, b) : \mathbf{0}$ ta được một phần tử của kiểu bất kỳ nhờ $\mathrm{ind}_{\mathbf{0}}$.
:::

::: solution exr:ntyp-negation-prop
Cho $f, g : A \to \mathbf{0}$. Với $x : A$ ta có $f(x) : \mathbf{0}$, nên $\mathrm{ind}_{\mathbf{0}}(f(x))$ là một đường $f(x) = g(x)$. Đây là một đồng luân $f \sim g$, và @thm:uafe-funext biến nó thành một đường $f = g$. Ở đây $A : \mathcal{U}_i$ và $\mathbf{0} : \mathcal{U}_0$, nên chứng minh dùng tiên đề cho $\mathcal{U}_{\max(i, 0)} = \mathcal{U}_i$.
:::

::: solution exr:ntyp-retract-set
Cho $s : A \to B$, $r : B \to A$ và $H : \prod_{x : A} r(s(x)) = x$. Cho $x, y : A$ và $p, p' : x = y$. Định nghĩa $t(q) := (H(x)^{-1} \bullet \mathrm{ap}_r(q)) \bullet H(y)$ với $q : s(x) = s(y)$. Như trong chứng minh phần 1 của @thm:ntyp-closure, có một đường $t(\mathrm{ap}_s(p)) = p$ với mỗi $p$, nhờ quy nạp đường có gốc. Vì $B$ là một tập hợp, có một đường $\theta : \mathrm{ap}_s(p) = \mathrm{ap}_s(p')$. Khi đó
$$ p = t(\mathrm{ap}_s(p)) = t(\mathrm{ap}_s(p')) = p', $$
với $\mathrm{ap}_t(\theta)$ ở giữa. Vậy $x = y$ là một mệnh đề.
:::

::: solution exr:ntyp-product-factor
Đặt $s(a) := (a, b)$ và $r := \mathrm{pr}_1 : A \times B \to A$. Khi đó $r(s(a)) \equiv a$, nên $H(a) := \mathrm{refl}_a$ là một đồng luân. Vậy $A$ là một cái co rút của $A \times B$, và phần 1 của @thm:ntyp-closure chỉ ra rằng $A$ là một $n$-kiểu.

Trong ví dụ, một phần tử $(x, z)$ của $\mathbf{2} \times \mathbf{0}$ có $z : \mathbf{0}$, nên $\mathbf{2} \times \mathbf{0}$ là một mệnh đề nhờ $\mathrm{ind}_{\mathbf{0}}$. Nhưng $\mathbf{2}$ không phải là một mệnh đề (@exr:ntyp-small-props). Ở đây $B := \mathbf{0}$ không có phần tử nào.
:::

::: solution exr:ntyp-stable-set
Gọi $h$ là phần tử đã cho, và đặt $R(x, y) := \neg\neg(x = y)$. Đặt $\rho(x) := \lambda n.\, n(\mathrm{refl}_x)$ và $f := h$. Mỗi $R(x, y)$ là một mệnh đề theo @exr:ntyp-negation-prop, và bước này dùng @thm:uafe-funext. Bây giờ @thm:ntyp-relation-set chỉ ra rằng $A$ là một tập hợp.
:::

::: solution exr:ntyp-embedding-injective
Cho $f$ là một phép nhúng. Với $x, y : A$, ánh xạ $\mathrm{ap}_f$ là một tương đương, và nghịch đảo trái của nó là một ánh xạ $(f(x) = f(y)) \to (x = y)$. Các ánh xạ này cùng nhau cho một phần tử của $\mathrm{inj}(f)$. Chiều này không cần giả thiết nào về $A$ và $B$.

Ngược lại, cho $j : \mathrm{inj}(f)$. Với $x, y : A$, kiểu $x = y$ là một mệnh đề, vì $A$ là một tập hợp, và $f(x) = f(y)$ là một mệnh đề, vì $B$ là một tập hợp. Các ánh xạ $\mathrm{ap}_f$ và $j(x, y)$ đi theo hai chiều giữa hai kiểu này. Theo @lem:ntyp-logical-equivalence, $\mathrm{ap}_f$ là một tương đương. Vậy $f$ là một phép nhúng.
:::

::: solution exr:ntyp-point-two

1. Nhờ quy nạp theo $x$ và $y$ trong $\mathbf{1}$, chỉ cần đưa ra một ánh xạ $(f(\star) = f(\star)) \to (\star = \star)$. Ánh xạ hằng với giá trị $\mathrm{refl}_\star$ là một ánh xạ như thế.
2. Đặt $C := (\star = \star)$ và $Q(r) := (\mathrm{ap}_f(r) = q)$, vậy thớ này là $W := \sum_{r : C} Q(r)$. Kiểu $C$ co rút được, vì nó là một kiểu đường của mệnh đề $\mathbf{1}$ (@prop:ntyp-prop-characterization). Vậy mỗi kiểu đường $r = \mathrm{refl}_\star$ trong $C$ cũng co rút được. Phép chiếu thứ nhất từ $\sum_{w : W} (\mathrm{pr}_1(w) = \mathrm{refl}_\star)$ tới $W$ có các thớ là các kiểu đường này, theo @prop:eqvt-fibre-projection. Vậy phép chiếu này là một tương đương theo phần 2 của @thm:eqvt-contractible-fibres. Miền của phép chiếu là thớ của $\mathrm{pr}_1 : W \to C$ trên $\mathrm{refl}_\star$, và thớ này tương đương với $Q(\mathrm{refl}_\star)$ theo @prop:eqvt-fibre-projection. Vì $\mathrm{ap}_f(\mathrm{refl}_\star) \equiv \mathrm{refl}_{\mathbf{2}}$, thớ $W$ tương đương với $\mathrm{refl}_{\mathbf{2}} = q$.
3. Kiểu $\mathbf{2} = \mathbf{2}$ tương đương với $\mathbf{2}$ theo @ex:uafe-two-matchings, nên nó là một tập hợp (phần 2 của @thm:ntyp-closure). Trên $\mathrm{refl}_{\mathbf{2}}$, thớ là $\mathrm{refl}_{\mathbf{2}} = \mathrm{refl}_{\mathbf{2}}$, một kiểu đường trong một tập hợp và có một phần tử, nên nó co rút được. Trên $\mathrm{ua}(\mathrm{exch})$, thớ là $\mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})$, và thớ này rỗng theo @prop:uafe-universe-not-set. Một tương đương có các thớ co rút được (phần 1 của @lem:eqvt-biinv-inverse, @thm:eqvt-adjointify và phần 1 của @thm:eqvt-contractible-fibres), nên $\mathrm{ap}_f$ không phải là một tương đương, và $f$ không phải là một phép nhúng.
:::

::: solution exr:ntyp-prop-type-set
Cho $(A, u), (B, v) : \mathrm{hProp}_{\mathcal{U}_i}$. Theo khẳng định cuối của @prop:ntyp-prop-extensionality, kiểu $(A, u) = (B, v)$ tương đương với $(A \to B) \times (B \to A)$. Một kiểu hàm tới một mệnh đề là một mệnh đề, theo phần 4 của @thm:ntyp-closure, và tích của hai mệnh đề là một mệnh đề (@exr:ntyp-product-prop). Vậy $(A, u) = (B, v)$ là một mệnh đề, theo phần 2 của @thm:ntyp-closure. Chứng minh này dùng tiên đề cho $\mathcal{U}_i$.

Kiểu $\mathrm{isProp}(X)$ là một mệnh đề với mỗi $X : \mathcal{U}_i$ (@lem:ntyp-isprop-prop). Vậy theo @prop:ntyp-subtype-paths, mỗi $\mathrm{ap}_{\mathrm{pr}_1}$ là một tương đương, và $\mathrm{pr}_1$ là một phép nhúng.
:::

::: solution exr:ntyp-nat-order

1. Mỗi $\mathrm{le}(m, n)$ là một mệnh đề, nhờ quy nạp: nó là $\mathbf{1}$, là $\mathbf{0}$ hoặc là một trường hợp trước đó (@exr:ntyp-small-props). Vậy mỗi $R(m, n)$ là một mệnh đề (@exr:ntyp-product-prop). Về tính phản xạ, $\mathrm{le}(m, m)$ có một phần tử nhờ quy nạp theo $m$: đó là $\star$ tại $0$, và là phần tử ứng với $m$ tại $\mathrm{succ}(m)$. Một ánh xạ $f : R(m, n) \to (m = n)$ có được nhờ quy nạp kép. Tại $(0, 0)$, lấy $\mathrm{refl}_0$. Tại $(0, \mathrm{succ}(n))$, nhân tử thứ hai $\mathrm{le}(\mathrm{succ}(n), 0)$ là $\mathbf{0}$, và $\mathrm{ind}_{\mathbf{0}}$ áp dụng được. Trường hợp $(\mathrm{succ}(m), 0)$ cũng như vậy, với nhân tử thứ nhất. Tại $(\mathrm{succ}(m), \mathrm{succ}(n))$, kiểu $R$ là $R(m, n)$, và ta áp dụng $\mathrm{ap}_{\mathrm{succ}}$ cho đường ứng với $(m, n)$. Bây giờ @thm:ntyp-relation-set chỉ ra rằng $\mathbb{N}$ là một tập hợp.
2. Để dùng $(m \le n) \times (n \le m)$, ta phải chỉ ra rằng $m \le n$ là một mệnh đề. Các phần tử của nó là các cặp $(k, p)$ với $p : m + k = n$, nên ta phải biết rằng $m + k = n$ là một mệnh đề. Đây là phát biểu rằng $\mathbb{N}$ là một tập hợp, và đó chính là điều ta muốn chứng minh. Các mã của $\mathbb{N}$ (@prop:pths-nat-codes) sẽ phá được vòng luẩn quẩn này, nhưng khi đó các mã chứng minh kết quả mà không cần quan hệ.
:::

::: solution exr:ntyp-truncated-compose
Định nghĩa các ánh xạ giữa $\mathrm{fib}_{g \circ f}(z)$ và $\sum_{w : \mathrm{fib}_g(z)} \mathrm{fib}_f(\mathrm{pr}_1(w))$:
$$ \begin{aligned} \alpha(a, p) &:= ((f(a), p), (a, \mathrm{refl}_{f(a)})), \\ \beta((b, q), (a, r)) &:= (a, \mathrm{ap}_g(r) \bullet q). \end{aligned} $$
Khi đó $\beta(\alpha(a, p)) \equiv (a, \mathrm{refl} \bullet p)$, và áp dụng $\mathrm{ap}$ của $s \mapsto (a, s)$ cho $\mathrm{lu}_p$, ta được một đường tới $(a, p)$. Với phép hợp thành kia, ta cần $((f(a), \mathrm{ap}_g(r) \bullet q), (a, \mathrm{refl})) = ((b, q), (a, r))$ với mọi $b$, $q : g(b) = z$, $a$ và $r : f(a) = b$. Nhờ quy nạp đường có gốc theo $r$, ta có thể lấy $b \equiv f(a)$ và $r \equiv \mathrm{refl}$. Khi đó mục tiêu là $((f(a), \mathrm{refl} \bullet q), (a, \mathrm{refl})) = ((f(a), q), (a, \mathrm{refl}))$, và $\mathrm{lu}_q$ cho đường này. Theo phần 2 của @lem:eqvt-biinv-inverse, $\alpha$ là một tương đương.

Bây giờ $\mathrm{fib}_g(z)$ là một $n$-kiểu, và mỗi $\mathrm{fib}_f(\mathrm{pr}_1(w))$ là một $n$-kiểu. Các phần 3 và 2 của @thm:ntyp-closure chỉ ra rằng $\mathrm{fib}_{g \circ f}(z)$ là một $n$-kiểu.
:::

::: solution exr:ntyp-set-loop-spaces
Cho $A$ là một tập hợp và $a : A$. Khi đó $a = a$ là một mệnh đề có phần tử $\mathrm{refl}_a$, nên nó co rút được theo @prop:ntyp-prop-characterization. Ngược lại, giả sử mỗi $a = a$ co rút được, với một tâm $c_a$ và một phép co rút $k_a : \prod_{p : a = a} c_a = p$. Với $p : a = a$, đường $k_a(p)^{-1} \bullet k_a(\mathrm{refl}_a)$ đi từ $p$ tới $\mathrm{refl}_a$. Theo @lem:ntyp-set-loops, $A$ là một tập hợp. Không bước nào dùng đến tiên đề.

Tiêu chuẩn vòng tại $n = 0$ là một trường hợp của một phát biểu chung cho mọi $n$, và chứng minh của nó bằng quy nạp dùng tiên đề ở các bước $n \ge 0$. Ở bậc của các tập hợp, lập luận trực tiếp ở trên là đủ.
:::

::: solution exr:ntyp-lem-two

1. Cho $l : \mathrm{LEM}_i$. Định nghĩa $\varphi : \mathrm{hProp}_{\mathcal{U}_i} \to \mathbf{2}$ theo từng trường hợp của $l(P, s)$: giá trị là $1_{\mathbf{2}}$ với $\mathrm{inl}$ và là $0_{\mathbf{2}}$ với $\mathrm{inr}$. Định nghĩa $\psi(0_{\mathbf{2}}) := (\mathbf{0}, s_0)$ và $\psi(1_{\mathbf{2}}) := (\mathbf{1}, s_1)$, với $s_0$ và $s_1$ lấy từ @exr:ntyp-small-props. Để có $\psi(\varphi(P, s)) = (P, s)$, ta dùng quy nạp theo phần tử $l(P, s)$. Nếu nó là $\mathrm{inl}(p)$ thì các ánh xạ $\lambda x.\, p : \mathbf{1} \to P$ và $\lambda x.\, \star$ đi theo hai chiều, và @prop:ntyp-prop-extensionality cho một đường $(\mathbf{1}, s_1) = (P, s)$. Nếu nó là $\mathrm{inr}(n)$ thì các ánh xạ $\mathrm{ind}_{\mathbf{0}}$ và $n$ đi theo hai chiều, và ta được $(\mathbf{0}, s_0) = (P, s)$. Để có $\varphi(\psi(c)) = c$, ta dùng quy nạp theo $c$ rồi theo giá trị của $l$ tại $\psi(c)$. Với $c \equiv 1_{\mathbf{2}}$, trường hợp $\mathrm{inl}$ cho $1_{\mathbf{2}}$, và trường hợp $\mathrm{inr}(n)$ cho $n(\star) : \mathbf{0}$. Với $c \equiv 0_{\mathbf{2}}$, trường hợp $\mathrm{inl}(z)$ cho $z : \mathbf{0}$, và trường hợp $\mathrm{inr}$ cho $0_{\mathbf{2}}$. Theo phần 2 của @lem:eqvt-biinv-inverse, $\varphi$ là một tương đương.
2. Cho $l' : \mathrm{LEM}_{i+1}$. Khi đó $l(P, s) := l'(P, s)$ định nghĩa một phần tử $l$ của $\mathrm{LEM}_i$, nhờ tính tích lũy. Phần 1 cho các tương đương $\varphi_i : \mathrm{hProp}_{\mathcal{U}_i} \simeq \mathbf{2}$ từ $l$ và $\varphi_{i+1} : \mathrm{hProp}_{\mathcal{U}_{i+1}} \simeq \mathbf{2}$ từ $l'$, với các nghịch đảo $\psi_i$ và $\psi_{i+1}$. Ta dựng một đồng luân $\iota_i \sim \psi_{i+1} \circ \varphi_i$. Cho $(P, s) : \mathrm{hProp}_{\mathcal{U}_i}$ và dùng quy nạp theo $l(P, s)$. Trong trường hợp $\mathrm{inl}(p)$, vế phải là $(\mathbf{1}, s_1)$, và các ánh xạ theo hai chiều giữa $P$ và $\mathbf{1}$ cho một đường $(P, s) = (\mathbf{1}, s_1)$ trong $\mathrm{hProp}_{\mathcal{U}_{i+1}}$. Trường hợp $\mathrm{inr}(n)$ cũng như vậy, với $\mathbf{0}$. Hợp thành của các tương đương là một tương đương (@prop:eqvt-two-of-three), nên theo @lem:eqvt-homotopic-equivalence, $\iota_i$ là một tương đương. Điều này cho một phần tử của $\mathrm{PR}_i$.
3. Phần 1 dùng tiên đề cho $\mathcal{U}_i$, qua @prop:ntyp-prop-extensionality. Phần 2 dùng các tiên đề cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$, vì nó áp dụng phần 1 ở cả hai cấp vũ trụ và dựng các đường trong $\mathrm{hProp}_{\mathcal{U}_{i+1}}$.
:::

::: solution exr:ntyp-sets-groupoid
Theo @thm:ntyp-type-of-types với $n = 0$ và $i = 0$, kiểu $\mathrm{Set}_{\mathcal{U}_0}$ là một $1$-kiểu. Kiểu $\mathbf{2}$ là một tập hợp (@lem:ntyp-decidable-closure và @thm:ntyp-hedberg), nên nó cho một phần tử $(\mathbf{2}, s)$ với $s : \mathrm{isTrunc}_0(\mathbf{2})$. Vì mỗi $\mathrm{isTrunc}_0(X)$ là một mệnh đề (phần 5 của @thm:ntyp-closure), @prop:ntyp-subtype-paths cho
$$ \bigl((\mathbf{2}, s) = (\mathbf{2}, s)\bigr) \simeq (\mathbf{2} = \mathbf{2}) \simeq \mathbf{2}, $$
với bước cuối lấy từ @ex:uafe-two-matchings. Kiểu $\mathbf{2}$ không phải là một mệnh đề. Vậy kiểu đường này không phải là một mệnh đề, và $\mathrm{Set}_{\mathcal{U}_0}$ không phải là một tập hợp.
:::

::: solution exr:ntyp-local-hedberg
Với $x : A$, định nghĩa $\kappa_x : (a = x) \to (a = x)$ theo từng trường hợp của $d(x)$, như trong chứng minh thứ hai của @thm:ntyp-hedberg. Giá trị là $q$ trong trường hợp $\mathrm{inl}(q)$ của $d(x)$, và là $\mathrm{ind}_{\mathbf{0}}(n(p))$ trong trường hợp $\mathrm{inr}(n)$. Cùng phép quy nạp theo $d(x)$ chỉ ra rằng $\kappa_x$ là hàm hằng. Với $x : A$ và $p : a = x$, có một đường $p = \kappa_a(\mathrm{refl}_a)^{-1} \bullet \kappa_x(p)$. Quy nạp đường có gốc tại điểm cố định $a$ dựng đường này, vì trường hợp $p \equiv \mathrm{refl}_a$ là luật $s^{-1} \bullet s = \mathrm{refl}$. Với $p, p' : a = x$, tính hằng của $\kappa_x$ khi đó cho $p = p'$. Không bước nào cần các phép quyết định tại các điểm gốc khác, vì quy nạp đường có gốc giữ $a$ cố định.

Để có một ví dụ, lấy $A := \mathbf{1} + \mathcal{U}_0$ và $a := \mathrm{inl}(\star)$. Theo @thm:pths-coproduct, $\mathrm{inl}(\star) = \mathrm{inl}(\star)$ tương đương với $\star = \star$, nên nó có một phần tử. Kiểu $\mathrm{inl}(\star) = \mathrm{inr}(X)$ tương đương với $\mathbf{0}$, và điều này cho một phép bác bỏ. Vậy có một $d$ như thế. Nhưng $\mathrm{inr}(\mathbf{2}) = \mathrm{inr}(\mathbf{2})$ tương đương với $\mathbf{2} = \mathbf{2}$, và kiểu này không phải là một mệnh đề. Vậy $A$ không phải là một tập hợp.
:::

::: solution exr:ntyp-groupoid-levels
Chương trình trong `examples/F11/levels` lưu một grupoit dưới dạng một danh sách các thành phần, mỗi thành phần kèm số vật của nó và một bảng Cayley. Hàm `Level` theo đúng quy tắc của bài tập. Một tích có các thành phần là các cặp thành phần, và có các nhóm vòng là các tích của các nhóm vòng. Các phép thử kiểm tra bốn grupoit của @fig:ntyp-groupoids, một tích với grupoit rỗng, và $1000$ cặp ngẫu nhiên. Với mỗi cặp grupoit khác rỗng, bậc của tích là bậc lớn hơn trong hai bậc. Nếu một nhân tử rỗng thì tích rỗng và có bậc $-1$. Lý do nằm ở chính quy tắc này. Một tích có một thành phần khi và chỉ khi cả hai nhân tử đều có một thành phần. Các nhóm vòng của tích tầm thường khi và chỉ khi mọi nhóm vòng của cả hai nhân tử đều tầm thường.
:::

::: solution exr:ntyp-lean-subsingleton
Hai chứng minh của một mệnh đề trong Lean bằng nhau theo định nghĩa, nhờ quy tắc về tính không phân biệt chứng minh. Vậy `rfl` chứng minh `p = q` với mọi `p q : a = b`.

```lean
universe u

example {α : Sort u} (a b : α) : Subsingleton (a = b) :=
  ⟨fun _ _ => rfl⟩
```

Theo cách nói của @def:ntyp-n-type, mỗi kiểu đường của Lean là một mệnh đề, nên mỗi kiểu của Lean là một tập hợp, tức là một $0$-kiểu. Khi đó, theo @prop:ntyp-cumulative, mỗi kiểu của Lean là một $n$-kiểu với mỗi $n \ge 0$, và các bậc trên $0$ không phân biệt được kiểu nào với kiểu nào. Đây là lý do vũ trụ của Lean không thể thỏa mãn tính đơn trị: theo @prop:uafe-universe-not-set, một vũ trụ đơn trị không phải là một tập hợp.
:::
