---
title: "Việc là một tương đương là một tính chất"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/05-uafe-property.md
source_hash: "3a62a036"
translator: agent
reviewed_by: ""
---

Chương 3 đã đưa ra ba loại dữ liệu làm cho một ánh xạ $f : A \to B$ là một tương đương: $\mathrm{biinv}(f)$, $\mathrm{isHAE}(f)$ và $\mathrm{isContrMap}(f)$ (@sec:eqvt-adjoint). Ta đã dựng mỗi loại trong đó từ mỗi loại còn lại, nhưng chưa chỉ ra rằng các ánh xạ giữa chúng là nghịch đảo của nhau. Với tính ngoại diên của hàm, bây giờ ta chứng minh rằng mỗi kiểu trong ba kiểu này có nhiều nhất một phần tử, sai khác các đường. Khi đó hai phần tử của cùng một kiểu mang cùng một thông tin, và “$f$ là một tương đương” không cho thêm thông tin nào ngoài $f$.

“Nhiều nhất một phần tử” có một dạng chính xác ở đây. Một kiểu $X$ có tính chất này nếu $X \to \mathrm{isContr}(X)$ có một phần tử: ngay khi cho một phần tử của $X$, kiểu $X$ co rút được. Khi đó hai phần tử bất kỳ $x, x' : X$ bằng nhau, vì $x$ làm cho $X$ co rút được, và một kiểu co rút được có một đường giữa hai phần tử bất kỳ (@sec:eqvt-contractible). Chương 5 đặt tên cho các kiểu này. Trong mục này mọi kiểu đều nằm trong một vũ trụ $\mathcal{U}$, như trong Chương 3, và ta dùng tiên đề cho $\mathcal{U}$.

## Co rút được là một tính chất

::: proposition prop:uafe-contractible-property (Tính co rút được có nhiều nhất một chứng minh) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $A : \mathcal{U}$. Nếu $\mathrm{isContr}(A)$ có một phần tử thì $\mathrm{isContr}(A)$ co rút được. Nói riêng, hai phần tử bất kỳ của $\mathrm{isContr}(A)$ đều bằng nhau.
:::

::: proof
Cho $(a, k) : \mathrm{isContr}(A)$, vậy $A$ co rút được. Kiểu $\mathrm{isContr}(A) \equiv \sum_{c : A} \prod_{x : A} (c = x)$ là một kiểu Σ trên $A$. Với mỗi $c$ và $x$, kiểu đường $c = x$ co rút được, vì $A$ co rút được (@sec:eqvt-contractible). Theo @thm:uafe-weak-funext, mỗi $\prod_{x : A} (c = x)$ co rút được. Khi đó @prop:eqvt-sigma-contractible chỉ ra rằng kiểu Σ này co rút được.
:::

## Ba loại dữ liệu

Với $f : A \to B$, ta tách $\mathrm{biinv}(f) \equiv \mathrm{linv}(f) \times \mathrm{rinv}(f)$ thành các nghịch đảo trái và các nghịch đảo phải:

$$ \mathrm{linv}(f) := \sum_{g : B \to A} (g \circ f \sim \mathrm{id}_A), \qquad \mathrm{rinv}(f) := \sum_{h : B \to A} (f \circ h \sim \mathrm{id}_B). $$

::: theorem thm:uafe-equivalence-property (Việc là một tương đương là một tính chất) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $f : A \to B$ với $A, B : \mathcal{U}$.

1. Nếu $\mathrm{isContrMap}(f)$ có một phần tử thì kiểu này co rút được.
2. Nếu $f$ là một tương đương thì $\mathrm{linv}(f)$ và $\mathrm{rinv}(f)$ co rút được. Vậy nếu $\mathrm{biinv}(f)$ có một phần tử thì kiểu này co rút được.
3. Nếu $\mathrm{isHAE}(f)$ có một phần tử thì kiểu này co rút được.
4. Mỗi ánh xạ giữa hai trong các kiểu $\mathrm{biinv}(f)$, $\mathrm{isHAE}(f)$ và $\mathrm{isContrMap}(f)$ là một tương đương.
:::

Kế hoạch: phần 1 suy ra từ @prop:uafe-contractible-property và tính ngoại diên yếu của hàm. Với phần 2, ta biến các đồng luân thành các đường. Khi đó một nghịch đảo phải là một điểm của một thớ của $f \circ -$ trên $\mathrm{id}_B$, và $f \circ -$ là một tương đương, nên các thớ của nó co rút được. Với các nghịch đảo trái, ta làm tương tự với $- \circ f$. Với phần 3, ta sắp xếp lại dữ liệu của $\mathrm{isHAE}(f)$. Một nghịch đảo phải đứng trước, và phần còn lại là một tích của các thớ của $\mathrm{ap}_f$. Phần 4 suy ra từ các phần 1 đến 3.

::: proof
Phần 1. Giả sử $\mathrm{isContrMap}(f) \equiv \prod_{b : B} \mathrm{isContr}(\mathrm{fib}_f(b))$ có một phần tử. Khi đó mỗi $\mathrm{fib}_f(b)$ co rút được, nên mỗi $\mathrm{isContr}(\mathrm{fib}_f(b))$ co rút được theo @prop:uafe-contractible-property. Theo @thm:uafe-weak-funext, tích này co rút được.

Phần 2. Gọi $e$ là tương đương $f$ cùng với dữ liệu của nó. Với mỗi $h : B \to A$, @thm:uafe-funext cho một tương đương $\mathrm{happly} : (f \circ h = \mathrm{id}_B) \to (f \circ h \sim \mathrm{id}_B)$. Theo phần 1 của @thm:eqvt-total, các ánh xạ này cho một tương đương
$$ \sum_{h : B \to A} (f \circ h = \mathrm{id}_B) \to \mathrm{rinv}(f). $$
Miền xác định là thớ của $f \circ - : (B \to A) \to (B \to B)$ trên $\mathrm{id}_B$. Theo @lem:uafe-postcompose với $X := B$, ánh xạ $f \circ -$ là một tương đương. @lem:eqvt-biinv-inverse, @thm:eqvt-adjointify và phần 1 của @thm:eqvt-contractible-fibres chỉ ra rằng các thớ của nó co rút được. Một nghịch đảo phải của tương đương vừa viết biến $\mathrm{rinv}(f)$ thành một cái co rút của miền xác định, nên $\mathrm{rinv}(f)$ co rút được theo @prop:eqvt-retract-contractible. Với $\mathrm{linv}(f)$, ta lập luận tương tự với thớ của $- \circ f : (B \to A) \to (A \to A)$ trên $\mathrm{id}_A$. Ánh xạ này là một tương đương theo @cor:uafe-precompose, áp dụng cho họ hằng $A$ trên $B$. Tích của hai kiểu co rút được cũng co rút được (@sec:eqvt-contractible). Nếu $\mathrm{biinv}(f)$ có một phần tử thì $f$ là một tương đương, và do đó $\mathrm{biinv}(f)$ co rút được.

Phần 3. Cho $(g_0, \eta_0, \varepsilon_0, \tau_0) : \mathrm{isHAE}(f)$. Bỏ $\tau_0$ đi và áp dụng phần 2 của @lem:eqvt-biinv-inverse: $f$ là một tương đương. Ánh xạ $(g, \eta, \varepsilon, \tau) \mapsto ((g, \varepsilon), \eta, \tau)$ đi từ $\mathrm{isHAE}(f)$ tới
$$ D := \sum_{(g, \varepsilon) : \mathrm{rinv}(f)} \ \sum_{\eta : g \circ f \sim \mathrm{id}_A} \ \prod_{x : A} \bigl(\mathrm{ap}_f(\eta(x)) = \varepsilon(f(x))\bigr). $$
Ánh xạ $((g, \varepsilon), \eta, \tau) \mapsto (g, \eta, \varepsilon, \tau)$ đi ngược lại. Cả hai hợp thành đều là ánh xạ đồng nhất trên các bộ, nên quy nạp Σ cho hai đồng luân, với $\mathrm{refl}$ tại mỗi bộ. Vậy chỉ cần chỉ ra rằng $D$ co rút được. Kiểu đáy $\mathrm{rinv}(f)$ của nó co rút được theo phần 2. Cố định $(g, \varepsilon)$. @thm:mltt-choice-map, với $B(x) := (g(f(x)) = x)$ và $R(x, u) := (\mathrm{ap}_f(u) = \varepsilon(f(x)))$, biến thớ của $D$ trên $(g, \varepsilon)$ thành một cái co rút của
$$ \prod_{x : A} \ \sum_{u : g(f(x)) = x} \bigl(\mathrm{ap}_f(u) = \varepsilon(f(x))\bigr) \equiv \prod_{x : A} \mathrm{fib}_{\mathrm{ap}_f}\bigl(\varepsilon(f(x))\bigr), $$
với lát cắt $\mathrm{back}$ và phép rút $\mathrm{ac}$, như trong chứng minh của @thm:uafe-funext. Ở đây $\mathrm{ap}_f : (g(f(x)) = x) \to (f(g(f(x))) = f(x))$. Nó là một tương đương theo @thm:eqvt-ap-equivalence, nên các thớ của nó co rút được, như trong phần 2. Theo @thm:uafe-weak-funext, tích này co rút được, và cái co rút của nó cũng vậy. Bây giờ @prop:eqvt-sigma-contractible chỉ ra rằng $D$ co rút được.

Phần 4. Cho $X$ và $Y$ là hai trong ba kiểu, với các ánh xạ $u : X \to Y$ và $v : Y \to X$. Chương 3 cho các ánh xạ như thế (@sec:eqvt-adjoint). Cho $x : X$. Khi đó $X$ co rút được theo các phần 1 đến 3, nên có một đường $v(u(x)) = x$. Tương tự, mỗi $y : Y$ làm cho $Y$ co rút được và cho $u(v(y)) = y$. Vậy $v$ là một nghịch đảo của $u$ kèm hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(u)$.
:::

Vậy các ánh xạ giữa ba kiểu này trong @sec:eqvt-adjoint là các tương đương, như Chương 3 đã báo trước. Kiểu của các nghịch đảo kèm hai đồng luân, mà mục đó dùng làm bước trung gian, không nằm trong ba kiểu này (@rem:uafe-qinv). Phần 2 có một hệ quả mà ta thường dùng: một tương đương được xác định bởi các giá trị của nó.

::: corollary cor:uafe-equal-maps (Các tương đương có cùng các giá trị) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $e, e' : A \simeq B$ cùng với một đường $e(x) = e'(x)$ với mỗi $x : A$. Khi đó $e = e'$.
:::

::: proof
Nhờ quy nạp Σ theo $e$ và $e'$, ta có thể viết $e = (f, w)$ và $e' = (f', w')$, với $w : \mathrm{biinv}(f)$ và $w' : \mathrm{biinv}(f')$. @thm:uafe-funext biến đồng luân đã cho thành một đường $q : f = f'$. Phép vận chuyển dọc theo $q$ trong họ $\mathrm{biinv}$ trên $A \to B$ đưa $w$ tới một phần tử của $\mathrm{biinv}(f')$. Theo phần 2 của @thm:uafe-equivalence-property, $\mathrm{biinv}(f')$ co rút được, vì nó có phần tử $w'$. Vậy có một đường từ $\mathrm{transport}^{\mathrm{biinv}}(q, w)$ tới $w'$. @thm:pths-sigma-paths ghép $q$ và đường này thành một đường $(f, w) = (f', w')$.
:::

::: remark rem:uafe-qinv (Nghịch đảo kèm hai đồng luân)
Kiểu của các nghịch đảo kèm hai đồng luân, $\sum_{g} \sum_{\eta : g \circ f \sim \mathrm{id}_A} (f \circ g \sim \mathrm{id}_B)$, không nằm trong ba kiểu này. @exr:eqvt-qinv-id đã tính kiểu đó cho $f := \mathrm{id}_A$, với tính ngoại diên của hàm làm giả thiết, và giả thiết đó nay là một định lý. Có một tương đương giữa kiểu đó và $\prod_{x : A} (x = x)$. Cuốn sách năm 2013 đưa ra một kiểu $A$ mà với nó kiểu này có hai phần tử khác nhau, dùng phép chặt cụt của Chương 7 [@hottbook2013, Section 4.1]. Vậy kiểu này có thể có hai phần tử khác nhau, và luật nửa liên hợp của @def:eqvt-half-adjoint là dữ liệu thêm vào để sửa khuyết điểm đó.
:::

::: example ex:uafe-two-matchings (Hai cách ghép của 2)
Ta dựng một tương đương giữa $\mathbf{2} \simeq \mathbf{2}$ và $\mathbf{2}$. Đưa $e$ tới $e(0_{\mathbf{2}})$. Theo chiều ngược lại, đưa $0_{\mathbf{2}}$ tới $\mathrm{id}_{\mathbf{2}}$ và $1_{\mathbf{2}}$ tới $\mathrm{exch}$, bằng quy nạp trên $\mathbf{2}$. Hợp thành trên $\mathbf{2}$ được tính thành ánh xạ đồng nhất tại $0_{\mathbf{2}}$ và tại $1_{\mathbf{2}}$. Với hợp thành kia, cho $e = (f, w)$ với ánh xạ nghịch đảo $g$. Nhờ quy nạp trên $\mathbf{2}$, mỗi $b : \mathbf{2}$ có một đường $b = 0_{\mathbf{2}}$ hoặc một đường $b = 1_{\mathbf{2}}$. Một đường $f(0_{\mathbf{2}}) = f(1_{\mathbf{2}})$ sẽ cho $0_{\mathbf{2}} = g(f(0_{\mathbf{2}})) = g(f(1_{\mathbf{2}})) = 1_{\mathbf{2}}$, điều mà @prop:mltt-true-false loại trừ. Vậy hoặc $f(0_{\mathbf{2}}) = 0_{\mathbf{2}}$ và $f(1_{\mathbf{2}}) = 1_{\mathbf{2}}$, hoặc $f(0_{\mathbf{2}}) = 1_{\mathbf{2}}$ và $f(1_{\mathbf{2}}) = 0_{\mathbf{2}}$. Trong trường hợp thứ nhất, quy nạp trên $\mathbf{2}$ cho $f \sim \mathrm{id}$, và trong trường hợp thứ hai, nó cho $f \sim \mathrm{exch}$. @cor:uafe-equal-maps cho $e = \mathrm{id}_{\mathbf{2}}$ trong trường hợp thứ nhất và $e = \mathrm{exch}$ trong trường hợp thứ hai. Trong mỗi trường hợp, ta áp dụng ánh xạ ngược lại cho đường $f(0_{\mathbf{2}}) = 0_{\mathbf{2}}$, hoặc cho $f(0_{\mathbf{2}}) = 1_{\mathbf{2}}$. Điều này cho thấy hợp thành đưa $e$ tới $e$, sai khác một đường. Với tiên đề, $(\mathbf{2} = \mathbf{2}) \simeq (\mathbf{2} \simeq \mathbf{2}) \simeq \mathbf{2}$, và hai phần tử $\mathrm{refl}_{\mathbf{2}}$ và $\mathrm{ua}(\mathrm{exch})$ của @prop:uafe-universe-not-set là tất cả các phần tử của $\mathbf{2} = \mathbf{2}$, sai khác các đường.
:::

::: check chk:uafe-property

1. Vì sao phần 2 của @thm:uafe-equivalence-property giả thiết rằng $f$ là một tương đương, chứ không chỉ giả thiết rằng $\mathrm{rinv}(f)$ có một phần tử?
2. Trong phần 3, vì sao ta đặt $\varepsilon$ trước $\eta$ trong $D$?
3. Hãy đưa ra hai phần tử của $\prod_{x : \mathbf{2}} (x = x)$. Chúng có bằng nhau không?
:::
