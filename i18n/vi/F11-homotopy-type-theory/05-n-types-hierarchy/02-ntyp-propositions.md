---
title: "Mệnh đề và tập hợp"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/02-ntyp-propositions.md
source_hash: "3ca9892e"
translator: agent
reviewed_by: ""
---

Mục này nghiên cứu hai bậc thấp nhất đáng quan tâm. F7 đã định nghĩa chúng (@def:idty-contractible), và ta nhắc lại các định nghĩa theo ký hiệu của cuốn sách này. Với một kiểu $A$,

$$ \mathrm{isProp}(A) := \prod_{x, y : A} (x = y), \qquad \mathrm{isSet}(A) := \prod_{x, y : A} \mathrm{isProp}(x = y). $$

Một kiểu $A$ cùng với một phần tử của $\mathrm{isProp}(A)$ là một **mệnh đề thuần** (mere proposition), gọi tắt là mệnh đề. Một kiểu cùng với một phần tử của $\mathrm{isSet}(A)$ là một **tập hợp trong lý thuyết kiểu**, gọi tắt là tập hợp. Với $A : \mathcal{U}_i$, cả hai kiểu đều nằm trong $\mathcal{U}_i$. Từ “thuần” nói rằng một chứng minh của một mệnh đề không mang thông tin nào ngoài việc có một chứng minh: hai chứng minh bất kỳ đều bằng nhau. Các kiểu $\mathbf{0}$ và $\mathbf{1}$ là các mệnh đề, còn $\mathbf{2}$ thì không (@exr:ntyp-small-props).

Ta không bao giờ viết $\mathrm{Prop}$ cho kiểu các mệnh đề. Trong Lean, `Prop` là một vũ trụ mà tính không phân biệt chứng minh có sẵn trong các quy tắc, nên mỗi kiểu trong đó là một mệnh đề theo phán đoán. Trong cuốn sách này, việc là một mệnh đề là một tính chất cần được chứng minh.

## Ba dạng của một tính chất

::: proposition prop:ntyp-prop-characterization (Mệnh đề) {lean="none: in Lean the statement is about subsingletons and holds by proof irrelevance, and math3-lean has no tie yet"}
Với một kiểu $A$, từ mỗi dữ liệu sau đây ta dựng được hai dữ liệu còn lại:

1. một phần tử của $\mathrm{isProp}(A)$;
2. một ánh xạ $A \to \mathrm{isContr}(A)$;
3. một phần tử của $\prod_{x, y : A} \mathrm{isContr}(x = y)$.

Vậy một mệnh đề có một phần tử thì co rút được, và mỗi mệnh đề đều là một tập hợp.
:::

::: proof
Từ 1 tới 2. Cho $f : \mathrm{isProp}(A)$ và $a : A$. Khi đó $(a, f(a)) : \sum_{c : A} \prod_{x : A} (c = x)$, nên $\lambda a.\, (a, f(a))$ là ánh xạ cần tìm.

Từ 2 tới 3. Cho $h : A \to \mathrm{isContr}(A)$ và $x, y : A$. Khi đó $h(x)$ làm cho $A$ co rút được, và các kiểu đường của một kiểu co rút được đều co rút được (@sec:eqvt-contractible). Vậy $x = y$ co rút được.

Từ 3 tới 1. Cho $k : \prod_{x, y : A} \mathrm{isContr}(x = y)$. Khi đó họ các tâm $\lambda x\, y.\, \mathrm{pr}_1(k(x, y))$ là một phần tử của $\mathrm{isProp}(A)$.

Với câu cuối, cho $A$ là một mệnh đề. Theo 3, mỗi $x = y$ co rút được. Một kiểu co rút được với tâm $c$ và phép co rút $K$ là một mệnh đề, nhờ $u, v \mapsto K(u)^{-1} \bullet K(v)$. Vậy mỗi $x = y$ là một mệnh đề, và $A$ là một tập hợp.
:::

Còn một dạng nữa cũng có ích. Nếu $h : A \to \mathrm{isProp}(A)$ thì $A$ là một mệnh đề, nhờ $x, y \mapsto h(x)(x, y)$. Vậy để chứng minh rằng $A$ là một mệnh đề, ta có thể giả thiết đã có một phần tử của $A$.

Một ánh xạ giữa hai mệnh đề, khi có một ánh xạ theo chiều ngược lại, là một tương đương, và ta có ngay các đồng luân.

::: lemma lem:ntyp-logical-equivalence (Các ánh xạ theo hai chiều giữa hai mệnh đề) {lean="none: the statement holds in Lean for subsingletons, and math3-lean has no tie yet"}
Cho $A$ và $B$ là các mệnh đề, với các ánh xạ $f : A \to B$ và $g : B \to A$. Khi đó $f$ là một tương đương có nghịch đảo là $g$.
:::

::: proof
Với $a : A$, chứng minh của $\mathrm{isProp}(A)$ cho một đường $g(f(a)) = a$, và với $b : B$, chứng minh của $\mathrm{isProp}(B)$ cho $f(g(b)) = b$. Vậy $g$ là một nghịch đảo của $f$ kèm hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(f)$.
:::

Cũng lập luận ấy chuyển tính chất này ngược lại, dọc theo một ánh xạ có một nghịch đảo trái. Nếu $e : X \to Y$ có một nghịch đảo trái $g$ với $\eta : g \circ e \sim \mathrm{id}_X$ và $Y$ là một mệnh đề, thì $X$ là một mệnh đề. Thật vậy, với $x, x' : X$, đường $e(x) = e(x')$ cho $x = g(e(x)) = g(e(x')) = x'$, với $\eta$ ở cả hai đầu. Nói riêng, một kiểu tương đương với một mệnh đề là một mệnh đề.

## Việc là một mệnh đề là một mệnh đề

Từ đây trở đi ta dùng tính ngoại diên của hàm, vốn là một định lý kể từ Chương 4. Mỗi lần dùng, ta nói rõ nó được dùng ở đâu.

::: lemma lem:ntyp-isprop-prop (isProp và isSet là các mệnh đề) {lean="none: in Lean these two types lie in its own universe of propositions, so the statement holds there by proof irrelevance, and math3-lean has no tie yet"}
Với mỗi kiểu $A : \mathcal{U}_i$, các kiểu $\mathrm{isProp}(A)$ và $\mathrm{isSet}(A)$ là các mệnh đề. Chứng minh dùng @thm:uafe-funext với tiên đề cho $\mathcal{U}_i$.
:::

::: proof
Cho $f, g : \mathrm{isProp}(A)$. Khi đó $A$ là một tập hợp theo @prop:ntyp-prop-characterization, nên hai đường $f(x, y)$ và $g(x, y)$ từ $x$ tới $y$ bằng nhau. Vậy với mỗi $x$ có một đồng luân $\sigma_x : \prod_{y : A} \bigl(f(x)(y) = g(x)(y)\bigr)$, và @thm:uafe-funext biến nó thành một đường $f(x) = g(x)$. Các đường này tạo thành một đồng luân $f \sim g$, và dùng @thm:uafe-funext lần nữa, ta được $f = g$.

Cho $s, t : \mathrm{isSet}(A)$. Với $x, y : A$, các giá trị $s(x, y)$ và $t(x, y)$ nằm trong $\mathrm{isProp}(x = y)$, và kiểu này là một mệnh đề theo phần thứ nhất, áp dụng cho kiểu $x = y$. Vậy $s(x, y) = t(x, y)$, và dùng @thm:uafe-funext hai lần, ta được $s = t$.
:::

## Tập hợp và vòng

Bổ đề tiếp theo là dạng của tiên đề K cho một kiểu (@def:idty-uip). Nó nói rằng tập hợp là kiểu mà trong đó mọi vòng đều tầm thường.

::: lemma lem:ntyp-set-loops (Tập hợp qua các vòng) {lean="none: every type of Lean is a set, so both sides of the statement hold there, and math3-lean has no tie yet"}
Một kiểu $A$ là một tập hợp khi và chỉ khi có một phần tử của $\prod_{x : A} \prod_{p : x = x} (p = \mathrm{refl}_x)$.
:::

::: proof
Nếu $A$ là một tập hợp thì mỗi $p : x = x$ bằng $\mathrm{refl}_x$, vì $x = x$ là một mệnh đề. Ngược lại, cho $\ell$ với $\ell(x, p) : p = \mathrm{refl}_x$. Cố định $x$, và chứng minh $\prod_{p : x = y} (p = q)$ với mọi $y$ và $q : x = y$, nhờ quy nạp đường có gốc theo $q$. Với $q \equiv \mathrm{refl}_x$, mục tiêu là $\prod_{p : x = x} (p = \mathrm{refl}_x)$, và $\ell(x)$ là một phần tử của kiểu này.
:::

Đây là nửa đầu của chứng minh @thm:idty-k-uip, trong đó K cho trường hợp $q \equiv \mathrm{refl}_x$. Một mình quy nạp đường có gốc không thể cho trường hợp này, vì động cơ cố định cả hai đầu của $p$.

## Tính ngoại diên của mệnh đề

Hai mệnh đề kéo theo lẫn nhau thì bằng nhau. Điều này cần tiên đề đơn trị, và vũ trụ đóng vai trò quan trọng, nên ta phát biểu kết quả cùng với các cấp vũ trụ.

::: proposition prop:ntyp-prop-extensionality (Tính ngoại diên của mệnh đề) {lean="none: Lean takes this as an axiom for its own universe of propositions, which is another notion, and math3-lean has no tie yet"}
Cho $A, B : \mathcal{U}_i$ là các mệnh đề với các ánh xạ $f : A \to B$ và $g : B \to A$. Đặt
$$ \mathrm{hProp}_{\mathcal{U}_i} := \sum_{X : \mathcal{U}_i} \mathrm{isProp}(X), $$
một kiểu của $\mathcal{U}_{i+1}$. Khi đó:

1. $A \simeq B$;
2. với tiên đề cho $\mathcal{U}_i$, có một đường $A = B$ trong $\mathcal{U}_i$;
3. với $u : \mathrm{isProp}(A)$ và $v : \mathrm{isProp}(B)$, có một đường $(A, u) = (B, v)$ trong $\mathrm{hProp}_{\mathcal{U}_i}$.

Chính xác hơn, ánh xạ $\mathrm{ap}_{\mathrm{pr}_1}$ từ $(A, u) = (B, v)$ tới $A = B$ là một tương đương, và các kiểu này tương đương với $A \simeq B$ và với $(A \to B) \times (B \to A)$.
:::

::: proof
Phần 1 là @lem:ntyp-logical-equivalence, cho $e := (f, w) : A \simeq B$. Với phần 2, đặt $p := \mathrm{ua}(e) : A = B$.

Với phần 3, ta dùng @thm:pths-sigma-paths. Một đường $(A, u) = (B, v)$ được dựng từ một cặp gồm một đường $p : A = B$ và một đường $\mathrm{transport}^{\mathrm{isProp}}(p, u) = v$ trong $\mathrm{isProp}(B)$. Lấy $p$ từ phần 2. Đường thứ hai có được vì $\mathrm{isProp}(B)$ là một mệnh đề theo @lem:ntyp-isprop-prop, và bước này dùng @thm:uafe-funext với tiên đề cho $\mathcal{U}_i$.

Với khẳng định cuối, @prop:ntyp-subtype-paths của mục tiếp theo chỉ ra rằng $\mathrm{ap}_{\mathrm{pr}_1}$ là một tương đương, vì mỗi $\mathrm{isProp}(X)$ là một mệnh đề. Tiên đề cho $(A = B) \simeq (A \simeq B)$. Cuối cùng, $A \simeq B$ là một kiểu $\Sigma$ trên $A \to B$ với các thớ $\mathrm{biinv}(h)$. Các thớ này là các mệnh đề: theo @thm:uafe-equivalence-property, mỗi $\mathrm{biinv}(h)$ co rút được ngay khi nó có một phần tử, nên @prop:ntyp-prop-characterization áp dụng được. Ánh xạ $(h, w) \mapsto (h, g)$ đi từ $A \simeq B$ tới $(A \to B) \times (B \to A)$, và @lem:ntyp-logical-equivalence cho một ánh xạ ngược lại. Cả hai kiểu đều là mệnh đề: kiểu thứ nhất nhờ @prop:ntyp-subtype-paths và việc $A \to B$ là một mệnh đề, kiểu thứ hai vì nó là tích của các mệnh đề (@exr:ntyp-product-prop). Ở đây $A \to B$ là một mệnh đề vì hai ánh xạ tới mệnh đề $B$ có giá trị bằng nhau tại mỗi điểm, và @thm:uafe-funext áp dụng được. Vậy @lem:ntyp-logical-equivalence chỉ ra rằng ánh xạ này là một tương đương.
:::

Kiểu $\mathrm{hProp}_{\mathcal{U}_i}$ nằm trong $\mathcal{U}_{i+1}$ chứ không nằm trong $\mathcal{U}_i$, vì nó là một kiểu $\Sigma$ trên $\mathcal{U}_i : \mathcal{U}_{i+1}$. Nó có một bản sao trong $\mathcal{U}_i$ hay không, đó là câu hỏi về phép hạ bậc vũ trụ cho mệnh đề trong @sec:ntyp-logic. @exr:ntyp-prop-type-set chứng minh rằng $\mathrm{hProp}_{\mathcal{U}_i}$ là một tập hợp.

::: example ex:ntyp-nat-codes (Các số tự nhiên tạo thành một tập hợp, nhờ các mã)
Theo @prop:pths-nat-codes, có một tương đương $(m = n) \simeq \mathrm{code}(m, n)$ với mọi $m, n : \mathbb{N}$. Ta dùng quy nạp theo $m$ và $n$ để chứng minh rằng mỗi $\mathrm{code}(m, n)$ là một mệnh đề. Trong ba trường hợp cơ sở, mã là $\mathbf{1}$ hoặc $\mathbf{0}$, và cả hai đều là mệnh đề. Trong bước quy nạp, $\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(n)) \equiv \mathrm{code}(m, n)$, và kiểu này là một mệnh đề theo giả thiết quy nạp. Một kiểu tương đương với một mệnh đề là một mệnh đề, nên mỗi $m = n$ là một mệnh đề, và $\mathbb{N}$ là một tập hợp. Không bước nào dùng tính ngoại diên của hàm.
:::

::: check chk:ntyp-propositions

1. Hãy đưa ra một phần tử của $\mathbf{1} \to \mathrm{isContr}(\mathbf{1})$ và một phần tử của $\mathbf{0} \to \mathrm{isContr}(\mathbf{0})$.
2. Chứng minh của @lem:ntyp-isprop-prop dùng việc $A$ là một tập hợp ở đâu, và dùng tính ngoại diên của hàm ở đâu?
3. Vũ trụ nào chứa $\mathrm{hProp}_{\mathcal{U}_0}$, và phần 2 của @prop:ntyp-prop-extensionality dùng tiên đề đơn trị nào với $A, B : \mathcal{U}_0$?
:::
