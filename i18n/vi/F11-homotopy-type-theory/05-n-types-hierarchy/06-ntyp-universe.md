---
title: "Kiểu của các n-kiểu, và ánh xạ n-chặt cụt"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/06-ntyp-universe.md
source_hash: "468f2615"
translator: agent
reviewed_by: ""
---

Các kiểu ở một bậc tạo thành một kiểu riêng, và đó là một kiểu con của vũ trụ. Các đường của kiểu này là các tương đương, theo tính đơn trị, nên bậc của nó lớn hơn bậc của các phần tử của nó nhiều nhất một đơn vị. Sau đó ta chuyển từ các kiểu sang các ánh xạ: một ánh xạ có bậc $n$ khi các thớ của nó có bậc $n$.

## Các tương đương giữa các n-kiểu

::: lemma lem:ntyp-equiv-level (Kiểu các tương đương) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Cho $n \ge -1$, cho $A : \mathcal{U}_i$ là một kiểu và $B : \mathcal{U}_j$ là một $n$-kiểu. Khi đó $A \simeq B$ là một $n$-kiểu. Chứng minh dùng tiên đề cho $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Theo định nghĩa, $A \simeq B \equiv \sum_{f : A \to B} \mathrm{biinv}(f)$. Kiểu đáy $A \to B$ là một $n$-kiểu theo phần 4 của @thm:ntyp-closure, áp dụng cho họ hằng $B$. Mỗi thớ $\mathrm{biinv}(f)$ co rút được ngay khi nó có một phần tử, theo phần 2 của @thm:uafe-equivalence-property, nên nó là một mệnh đề theo @prop:ntyp-prop-characterization. Vì $n \ge -1$, một mệnh đề là một $n$-kiểu, theo @prop:ntyp-cumulative. Phần 3 của @thm:ntyp-closure kết thúc chứng minh.
:::

Điều kiện $n \ge -1$ là cần thiết. Kiểu $\mathbf{1}$ là một $(-2)$-kiểu, nhưng $\mathbf{0} \simeq \mathbf{1}$ không co rút được: một tương đương có một ánh xạ nghịch đảo $\mathbf{1} \to \mathbf{0}$, và giá trị của ánh xạ này tại $\star$ sẽ là một phần tử của $\mathbf{0}$. Chứng minh hỏng ở các thớ. Mỗi $\mathrm{biinv}(f)$ là một mệnh đề, nhưng một mệnh đề không nhất thiết co rút được.

## Kiểu của các n-kiểu

Với một vũ trụ $\mathcal{U}_i$ và $n \ge -2$, đặt
$$ \mathcal{U}_i^{\leq n} := \sum_{X : \mathcal{U}_i} \mathrm{isTrunc}_n(X). $$
Đó là một kiểu của $\mathcal{U}_{i+1}$ chứ không phải của $\mathcal{U}_i$, vì kiểu đáy của nó là $\mathcal{U}_i : \mathcal{U}_{i+1}$. Theo phần 5 của @thm:ntyp-closure, mỗi $\mathrm{isTrunc}_n(X)$ là một mệnh đề, nên $\mathcal{U}_i^{\leq n}$ là một kiểu con của $\mathcal{U}_i$ theo nghĩa của @def:ntyp-subtype. Kiểu $\mathrm{hProp}_{\mathcal{U}_i}$ của @sec:ntyp-propositions tương đương với $\mathcal{U}_i^{\leq -1}$, theo @thm:eqvt-total trên cùng một kiểu đáy, vì $\mathrm{isProp}(X) \simeq \mathrm{isTrunc}_{-1}(X)$ với mỗi $X$.

::: theorem thm:ntyp-type-of-types (Kiểu của các n-kiểu) {lean="none: the proof uses univalence, which contradicts proof irrelevance in Lean, and for n at least 0 the equivalence of the statement fails there"}
Với mỗi $n \ge -2$, kiểu $\mathcal{U}_i^{\leq n}$ là một $(n + 1)$-kiểu. Với $(X, u), (Y, v) : \mathcal{U}_i^{\leq n}$, có một tương đương
$$ \bigl((X, u) = (Y, v)\bigr) \simeq (X \simeq Y). $$
Với $n = -2$, kiểu $\mathcal{U}_i^{\leq -2}$ thậm chí co rút được. Chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

::: proof
Ánh xạ $\mathrm{ap}_{\mathrm{pr}_1}$ là một tương đương từ $(X, u) = (Y, v)$ tới $X = Y$, theo @prop:ntyp-subtype-paths. Tiên đề cho $\mathcal{U}_i$ làm cho $\mathrm{idtoeqv}$ thành một tương đương từ $X = Y$ tới $X \simeq Y$. Hợp thành của hai ánh xạ này là tương đương trong phát biểu (@prop:eqvt-two-of-three).

Cho $n \ge -1$. Khi đó $X \simeq Y$ là một $n$-kiểu theo @lem:ntyp-equiv-level, vì $Y$ là một $n$-kiểu. Theo phần 2 của @thm:ntyp-closure, mỗi kiểu đường của $\mathcal{U}_i^{\leq n}$ là một $n$-kiểu, nên $\mathcal{U}_i^{\leq n}$ là một $(n + 1)$-kiểu.

Cho $n = -2$, vậy $X$ và $Y$ co rút được, với các tâm $c$, $d$ và các phép co rút $K$, $L$. Khi đó $X \simeq Y$ có một phần tử: các ánh xạ hằng $\lambda x.\, d$ và $\lambda y.\, c$ là nghịch đảo của nhau, với các đồng luân $K$ và $L$, và phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}$. Kiểu $Y$ cũng là một $(-1)$-kiểu, nên $X \simeq Y$ là một mệnh đề theo @lem:ntyp-equiv-level với $n = -1$. Một mệnh đề có một phần tử thì co rút được. Vậy mọi kiểu đường của $\mathcal{U}_i^{\leq -2}$ co rút được, và nó là một $(-1)$-kiểu. Nó có phần tử $(\mathbf{1}, (\star, k))$, trong đó $k$ là phép co rút của $\mathbf{1}$ dựng bằng quy nạp trên $\mathbf{1}$. Một mệnh đề có một phần tử thì co rút được.
:::

Với $n = -1$, định lý nói rằng $\mathrm{hProp}_{\mathcal{U}_i}$ là một tập hợp (@exr:ntyp-prop-type-set). Với $n = 0$, định lý nói rằng các tập hợp của $\mathcal{U}_i$ tạo thành một $1$-kiểu. Chúng không tạo thành một tập hợp: các đường từ $\mathbf{2}$ tới chính nó trong $\mathcal{U}_0^{\leq 0}$ tương ứng với $\mathbf{2} \simeq \mathbf{2}$, và kiểu này có hai phần tử khác nhau (@exr:ntyp-sets-groupoid).

::: example ex:ntyp-groups (Kiểu các nhóm là một 1-kiểu)
Với một kiểu $X$, ta định nghĩa các cấu trúc nhóm trên $X$ là
$$ \mathrm{Grp}(X) := \sum_{m : X \to X \to X} \ \sum_{e : X} \ \sum_{i : X \to X} \mathrm{Laws}(m, e, i), $$
trong đó $\mathrm{Laws}(m, e, i)$ là tích của các kiểu đường $m(m(x, y), z) = m(x, m(y, z))$, $m(e, x) = x$, $m(x, e) = x$, $m(i(x), x) = e$ và $m(x, i(x)) = e$, mỗi kiểu nằm dưới $\prod$ theo các biến của nó trong $X$. Đặt
$$ \mathrm{Group}_{\mathcal{U}_i} := \sum_{(X, u) : \mathcal{U}_i^{\leq 0}} \mathrm{Grp}(X). $$
Ta chỉ ra rằng đây là một $1$-kiểu. Cho $X$ là một tập hợp. Mỗi kiểu đường trong $X$ là một mệnh đề, nên $\mathrm{Laws}(m, e, i)$ là một mệnh đề theo phần 4 của @thm:ntyp-closure và @exr:ntyp-product-prop. Các kiểu $X \to X \to X$, $X$ và $X \to X$ là các tập hợp theo phần 4. Vậy $\mathrm{Grp}(X)$ là một tập hợp theo phần 3, cùng với @prop:ntyp-cumulative áp dụng cho các luật. Kiểu đáy $\mathcal{U}_i^{\leq 0}$ là một $1$-kiểu theo @thm:ntyp-type-of-types, và mỗi thớ là một tập hợp, do đó là một $1$-kiểu. Phần 3 của @thm:ntyp-closure chỉ ra rằng $\mathrm{Group}_{\mathcal{U}_i}$ là một $1$-kiểu, một kiểu của $\mathcal{U}_{i+1}$.

Kiểu nền phải là một tập hợp. Với một $X : \mathcal{U}_i$ tổng quát, các luật là các đường mà giữa chúng lại có các đường riêng, nên $\mathrm{Laws}(m, e, i)$ không nhất thiết là một mệnh đề. Khi đó hai chứng minh của tính kết hợp có thể khác nhau, và một “nhóm” sẽ mang lựa chọn này như dữ liệu.
:::

Các đường trong $\mathrm{Group}_{\mathcal{U}_i}$ là các đẳng cấu nhóm. Đây là một trường hợp của nguyên lý đồng nhất cấu trúc trong Chương 11. Coquand và Danielsson đã chứng minh một phát biểu như thế cho một lớp lớn các cấu trúc đại số trên các tập hợp, trong đó có các vị nhóm [@coquanddanielsson2013].

## Ánh xạ có bậc n

::: definition def:ntyp-truncated-map (Ánh xạ n-chặt cụt) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Cho $n \ge -2$. Một ánh xạ $f : A \to B$ là một **ánh xạ n-chặt cụt** nếu mỗi thớ $\mathrm{fib}_f(b)$ là một $n$-kiểu.
:::

Các ánh xạ $(-2)$-chặt cụt là các ánh xạ có thớ co rút được. Mỗi ánh xạ có thớ co rút được là một tương đương theo phần 2 của @thm:eqvt-contractible-fibres. Ngược lại, một tương đương có một nghịch đảo kèm hai đồng luân theo phần 1 của @lem:eqvt-biinv-inverse. Khi đó @thm:eqvt-adjointify làm cho nó thành một tương đương nửa liên hợp, và phần 1 của @thm:eqvt-contractible-fibres làm cho nó thành một ánh xạ có thớ co rút được. Một kiểu $A$ là một $n$-kiểu khi và chỉ khi ánh xạ $A \to \mathbf{1}$ là $n$-chặt cụt, vì thớ của ánh xạ này trên $\star$ tương đương với $A$.

Kết quả tiếp theo hạ bậc của một ánh xạ xuống một đơn vị, qua $\mathrm{ap}_f$. Nó dựa trên hai tương đương giữa các kiểu đường trong các thớ. @lem:eqvt-fibre-paths chỉ cho một ánh xạ theo một chiều, từ các cặp đường tới các đường trong một thớ, nên ta dựng các tương đương này ở đây.

::: lemma lem:ntyp-fibre-paths (Các đường trong các thớ của f và của ap) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$ và $x, y : A$.

1. Với $r : f(x) = f(y)$, có một tương đương $\mathrm{fib}_{\mathrm{ap}_f}(r) \simeq \bigl((x, r) = (y, \mathrm{refl}_{f(y)})\bigr)$, trong đó vế phải là một kiểu đường trong $\mathrm{fib}_f(f(y))$.
2. Với $b : B$, $r : f(x) = b$ và $s : f(y) = b$, có một tương đương $\bigl((x, r) = (y, s)\bigr) \simeq \bigl((x, r \bullet s^{-1}) = (y, \mathrm{refl}_{f(y)})\bigr)$, từ một kiểu đường trong $\mathrm{fib}_f(b)$ tới một kiểu đường trong $\mathrm{fib}_f(f(y))$.
:::

::: proof
Phần 1. Theo @thm:pths-sigma-paths, vế phải tương đương với
$$ \sum_{\gamma : x = y} \bigl(\mathrm{transport}^{P}(\gamma, r) = \mathrm{refl}_{f(y)}\bigr), \qquad P(z) := \bigl(f(z) = f(y)\bigr). $$
Vế trái là $\sum_{\gamma : x = y} (\mathrm{ap}_f(\gamma) = r)$. Theo @thm:eqvt-total, chỉ cần đưa ra, với mỗi $\gamma$, một tương đương giữa $\mathrm{transport}^{P}(\gamma, r) = \mathrm{refl}_{f(y)}$ và $\mathrm{ap}_f(\gamma) = r$. Ta dựng tương đương này với mọi $y$, $\gamma : x = y$ và $r : f(x) = f(y)$, nhờ quy nạp đường có gốc theo $\gamma$. Với $\gamma \equiv \mathrm{refl}_x$, ta cần một tương đương từ $r = \mathrm{refl}_{f(x)}$ tới $\mathrm{refl}_{f(x)} = r$, vì phép vận chuyển dọc theo $\mathrm{refl}$ và $\mathrm{ap}_f(\mathrm{refl}_x)$ đều tính được. Phép lấy nghịch đảo của một đường là một tương đương như thế: ánh xạ này là nghịch đảo của chính nó, nhờ luật $(e^{-1})^{-1} = e$ của @thm:idty-groupoid.

Phần 2. Ta dựng tương đương này với mọi $b$, $s : f(y) = b$ và $r : f(x) = b$, nhờ quy nạp đường có gốc theo $s$, với điểm gốc $f(y)$. Với $s \equiv \mathrm{refl}_{f(y)}$, ta có $r \bullet \mathrm{refl}^{-1} \equiv r \bullet \mathrm{refl} \equiv r$, nên cả hai vế là cùng một kiểu, và ánh xạ đồng nhất là tương đương cần tìm.
:::

::: proposition prop:ntyp-truncated-maps (Ánh xạ chặt cụt qua ap) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Cho $n \ge -1$ và $f : A \to B$. Khi đó $f$ là $n$-chặt cụt khi và chỉ khi mỗi ánh xạ $\mathrm{ap}_f : (x = y) \to (f(x) = f(y))$ là $(n - 1)$-chặt cụt. Ở đây $n - 1$ là bậc $m$ với $m + 1 \equiv n$.
:::

Phát biểu cần $n \ge -1$, vì $\mathbb{N}_{-2}$ không có bậc nào dưới $-2$. Với $n = -1$, phát biểu nói rằng các ánh xạ $(-1)$-chặt cụt là các ánh xạ mà mỗi $\mathrm{ap}_f$ của chúng là một ánh xạ có thớ co rút được. @cor:ntyp-embedding-fibres biến điều này thành một phát biểu về các phép nhúng của @def:ntyp-embedding.

::: proof
Viết $n = m + 1$. Trước hết cho $f$ là $n$-chặt cụt, và cố định $x, y : A$ và $r : f(x) = f(y)$. Theo phần 1 của @lem:ntyp-fibre-paths, thớ $\mathrm{fib}_{\mathrm{ap}_f}(r)$ tương đương với một kiểu đường của $(m + 1)$-kiểu $\mathrm{fib}_f(f(y))$. Vậy nó là một $m$-kiểu theo phần 2 của @thm:ntyp-closure, và $\mathrm{ap}_f$ là $m$-chặt cụt.

Ngược lại, cho mỗi $\mathrm{ap}_f$ là $m$-chặt cụt, và cho $b : B$ và $(x, r), (y, s) : \mathrm{fib}_f(b)$. Theo phần 2 và phần 1 của @lem:ntyp-fibre-paths, kiểu $(x, r) = (y, s)$ tương đương với $\mathrm{fib}_{\mathrm{ap}_f}(r \bullet s^{-1})$, và kiểu này là một $m$-kiểu. Vậy $\mathrm{fib}_f(b)$ là một $(m + 1)$-kiểu, và $f$ là $n$-chặt cụt.
:::

::: corollary cor:ntyp-embedding-fibres (Phép nhúng qua các thớ) {lean="none: every type of Lean is a set, so the statement reduces there to a fact about injective maps, and math3-lean has no tie yet"}
Một ánh xạ $f : A \to B$ là một phép nhúng khi và chỉ khi mỗi thớ $\mathrm{fib}_f(b)$, với $b : B$, là một mệnh đề.
:::

::: proof
Theo @prop:ntyp-truncated-maps với $n = -1$, mỗi thớ của $f$ là một mệnh đề khi và chỉ khi mỗi ánh xạ $\mathrm{ap}_f : (x = y) \to (f(x) = f(y))$ là $(-2)$-chặt cụt, tức là một ánh xạ có thớ co rút được. Đoạn văn sau @def:ntyp-truncated-map chỉ ra rằng một ánh xạ là một ánh xạ có thớ co rút được khi và chỉ khi nó là một tương đương, theo @lem:eqvt-biinv-inverse, @thm:eqvt-adjointify và @thm:eqvt-contractible-fibres. Áp dụng điều này cho mỗi $\mathrm{ap}_f$.
:::

Không bước nào dùng tính ngoại diên của hàm hay tính đơn trị. Hợp thành của các ánh xạ $n$-chặt cụt cũng là $n$-chặt cụt (@exr:ntyp-truncated-compose).

::: check chk:ntyp-universe

1. Vũ trụ nào chứa $\mathcal{U}_0^{\leq 1}$, và định lý cho nó bậc nào?
2. Vì sao $\mathbf{1} \simeq \mathbf{1}$ co rút được, còn $\mathbf{0} \simeq \mathbf{1}$ thì rỗng?
3. Hãy dùng @prop:ntyp-truncated-maps để chỉ ra rằng mỗi phép nhúng là một ánh xạ $(-1)$-chặt cụt.
:::
