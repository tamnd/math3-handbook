---
title: Phạm trù đơn trị
source: content/F11-homotopy-type-theory/11-structure-identity-principle/03-sipr-univalent.md
source_hash: "401944c0"
translator: agent
reviewed_by: ""
---

Một tiền phạm trù có hai loại mũi tên giữa hai vật: các đường trong $\mathcal{A}_0$ và các đẳng cấu. Một đường cho một đẳng cấu nhờ quy nạp đường. Một phạm trù đơn trị là một tiền phạm trù trong đó ánh xạ này là một tương đương, để các đường chính là các đẳng cấu. Mục này định nghĩa ánh xạ đó, chứng minh các luật của nó, và chỉ ra rằng các tập hợp của một vũ trụ tạo thành một phạm trù đơn trị.

## Từ đường tới đẳng cấu

Cho $\mathcal{A}$ là một tiền phạm trù và $a : \mathcal{A}_0$. Bằng quy nạp đường có gốc, ta định nghĩa
$$ \mathrm{idtoiso}_{a,b} : (a = b) \to (a \cong b), \qquad \mathrm{idtoiso}_{a,a}(\mathrm{refl}_a) := 1_a, $$
trong đó $1_a$ là đẳng cấu với nghịch đảo $1_a$ và hai luật đơn vị làm các đường. Ta bỏ các chỉ số $a, b$ khi chúng đã rõ.

::: lemma lem:sipr-idtoiso-laws (Các luật của idtoiso) {lean="none: in Lean the equality of objects is a proposition with one proof, so the map from equalities to isomorphisms carries no data; no tie in math3-lean yet"}
Cho $p : a = b$ và $q : b = c$ trong $\mathcal{A}_0$. Có các đường

1. $\mathrm{idtoiso}(p \bullet q) = \mathrm{idtoiso}(q) \circ \mathrm{idtoiso}(p)$;
2. $\mathrm{idtoiso}(p^{-1}) = \mathrm{idtoiso}(p)^{-1}$;
3. $\mathrm{transport}^{x \mapsto \mathrm{hom}(x, d)}(p, f) = f \circ \mathrm{idtoiso}(p)^{-1}$ với mỗi $f : \mathrm{hom}(a, d)$;
4. $\mathrm{transport}^{y \mapsto \mathrm{hom}(d, y)}(p, g) = \mathrm{idtoiso}(p) \circ g$ với mỗi $g : \mathrm{hom}(d, a)$.

Trong các phần 1 và 2, các đường nối các đẳng cấu, và trong các phần 3 và 4, các đường nối các cấu xạ.
:::

::: proof
Theo phần 2 của @prop:sipr-isomorphism-property, trong các phần 1 và 2, chỉ cần cho các đường giữa các cấu xạ nằm dưới. Mỗi phần được chứng minh bằng quy nạp đường.

Phần 1. Bằng quy nạp đường có gốc theo $q$, ta có thể lấy $q \equiv \mathrm{refl}_b$. Khi đó $p \bullet \mathrm{refl}_b \equiv p$ theo quy tắc của @def:pths-concatenation, và $\mathrm{idtoiso}(\mathrm{refl}_b) \circ \mathrm{idtoiso}(p) \equiv 1_b \circ \mathrm{idtoiso}(p)$. Luật đơn vị cho một đường từ cấu xạ này tới $\mathrm{idtoiso}(p)$.

Phần 2. Bằng quy nạp đường theo $p$, ta có thể lấy $p \equiv \mathrm{refl}_a$. Khi đó $\mathrm{refl}_a^{-1} \equiv \mathrm{refl}_a$ theo @def:pths-concatenation, nên cả hai vế đều là $1_a$.

Các phần 3 và 4. Lấy $p \equiv \mathrm{refl}_a$. Phép vận chuyển dọc theo $\mathrm{refl}_a$ là ánh xạ đồng nhất theo quy tắc tính của nó. Các vế phải là $f \circ 1_a$ và $1_a \circ g$, và các luật đơn vị kết thúc chứng minh.
:::

Phần 1 theo thứ tự của @sec:sipr-precategories: đường $p \bullet q$ đi dọc theo $p$ trước, và cấu xạ hợp thành $\mathrm{idtoiso}(q) \circ \mathrm{idtoiso}(p)$ áp dụng $\mathrm{idtoiso}(p)$ trước.

::: definition def:sipr-univalent-category (Phạm trù đơn trị) {lean="none: in Lean the map from equalities of objects to isomorphisms cannot be an equivalence unless every isomorphism is an identity, so Mathlib has no counterpart; it has CategoryTheory.Skeletal for categories in which isomorphic objects are equal; no tie in math3-lean yet"}
Một tiền phạm trù $\mathcal{A}$ là một **phạm trù đơn trị** nếu $\mathrm{idtoiso}_{a,b}$ là một tương đương với mọi $a, b : \mathcal{A}_0$. Ta viết
$$ \mathrm{isotoid}_{a,b} : (a \cong b) \to (a = b) $$
cho một nghịch đảo, và $\mathrm{isUnivalent}(\mathcal{A})$ cho kiểu $\prod_{a, b : \mathcal{A}_0} \mathrm{biinv}(\mathrm{idtoiso}_{a,b})$.
:::

Cuốn sách [@hottbook2013, Section 9.1] gọi một phạm trù đơn trị là một *phạm trù*. Ta giữ tên dài hơn, và trong chương này ta không dùng từ “phạm trù” mà không có từ đi kèm. Trong một phạm trù đơn trị, một đẳng cấu $f : a \cong b$ cho một đường $\mathrm{isotoid}(f)$ với $\mathrm{idtoiso}(\mathrm{isotoid}(f)) = f$. Khi đó các phần 3 và 4 của @lem:sipr-idtoiso-laws tính phép vận chuyển các cấu xạ dọc theo đường này: hợp thành trước với $f^{-1}$, hoặc hợp thành sau với $f$.

::: example ex:sipr-univalent-examples (Ví dụ nào là đơn trị)
1. *Một nhóm.* Trong $\mathbf{B}G$, kiểu $\star = \star$ co rút được, vì $\mathbf{1}$ co rút được. Nếu $\mathbf{B}G$ đơn trị thì $\star \cong \star$ cũng co rút được, nên mọi phần tử của $G$ đều bằng đơn vị. Vậy $\mathbf{B}G$ chỉ đơn trị với nhóm tầm thường.
2. *Một tiền thứ tự.* Cho $\le$ là một tiền thứ tự trên $A$, như trong @ex:sipr-precategory-examples. Ở đây $x \cong y$ tương đương với $(x \le y) \times (y \le x)$, một mệnh đề. Nếu tiền phạm trù này đơn trị thì mỗi $x = y$ là một mệnh đề, nên $A$ là một tập hợp, và $x \le y$ cùng với $y \le x$ cho $x = y$. Ngược lại, cho $A$ là một tập hợp có tính phản xứng này. Khi đó $x = y$ và $x \cong y$ là các mệnh đề với các ánh xạ theo cả hai chiều, nên $\mathrm{idtoiso}$ là một tương đương theo @lem:ntyp-logical-equivalence. Vậy các tiền thứ tự đơn trị chính là các thứ tự bộ phận trên các tập hợp.
3. *Các tập hữu hạn theo kích thước.* Trong $\mathcal{F}$, kiểu $2 = 2$ là một mệnh đề, vì $\mathbb{N}$ là một tập hợp. Kiểu $2 \cong 2$ có ánh xạ đồng nhất của $\mathrm{Fin}(2)$ và ánh xạ đổi chỗ hai phần tử. Hai ánh xạ này khác nhau, vì các giá trị của chúng tại $\mathrm{inr}(\star)$ khác nhau theo @thm:pths-coproduct. Vậy $2 \cong 2$ không phải là một mệnh đề, và $\mathcal{F}$ không đơn trị.
:::

::: proposition prop:sipr-objects-level (Các vật của một phạm trù đơn trị) {lean="none: every type of Lean is a set, so part 1 says nothing there; no tie in math3-lean yet"}
Cho $\mathcal{A}$ là một tiền phạm trù với các vật trong $\mathcal{U}_i$ và các cấu xạ trong $\mathcal{U}_j$.

1. Nếu $\mathcal{A}$ đơn trị thì $\mathcal{A}_0$ là một 1-kiểu.
2. Kiểu $\mathrm{isUnivalent}(\mathcal{A})$ là một mệnh đề.

Chứng minh phần 2 dùng tiên đề đơn trị cho $\mathcal{U}_{\max(i, j)}$, thông qua tính ngoại diên của hàm.
:::

::: proof
Phần 1. Mỗi $a = b$ tương đương với $a \cong b$, là một tập hợp theo phần 3 của @prop:sipr-isomorphism-property. Vậy $a = b$ là một tập hợp theo phần 2 của @thm:ntyp-closure, và $\mathcal{A}_0$ là một 1-kiểu theo @def:ntyp-n-type.

Phần 2. Mỗi $\mathrm{biinv}(\mathrm{idtoiso}_{a,b})$ co rút được ngay khi nó có một phần tử, theo phần 2 của @thm:uafe-equivalence-property. Vậy nó là một mệnh đề theo @prop:ntyp-prop-characterization. Một tích các mệnh đề là một mệnh đề theo phần 4 của @thm:ntyp-closure với $n = -1$, và phần này dùng tiên đề.
:::

Vậy một phạm trù đơn trị có thể có các vật với những vòng khác $\mathrm{refl}$, nhưng các vòng của nó không có cấu trúc bậc cao hơn. Mỗi đẳng cấu $f : a \cong a$ cho một vòng $\mathrm{isotoid}(f)$, và hai đẳng cấu khác nhau cho hai vòng khác nhau.

## Các tập hợp tạo thành một phạm trù đơn trị

Tiền phạm trù $\mathsf{Set}_i$ của @ex:sipr-precategory-examples có kiểu $\mathcal{U}_i^{\leq 0}$ các tập hợp làm các vật. Các đường của nó được cho bởi @thm:ntyp-type-of-types, và các đẳng cấu của nó là các ánh xạ có nghịch đảo. Hai thứ này khớp nhau, như @fig:sipr-univalent cho thấy.

::: figure fig:sipr-univalent {fig=f11-sipr-univalent width=0.95}
Chứng minh rằng $\mathsf{Set}_i$ đơn trị. Ba tương đương nối tiếp nhau đưa một đường giữa các tập hợp tới một đẳng cấu. Ở bên dưới, ánh xạ $\mathrm{idtoiso}$ đi theo cùng chiều, và nó trùng với ánh xạ hợp thành của ba tương đương đó.
:::

::: theorem thm:sipr-sets-univalent (Các tập hợp tạo thành một phạm trù đơn trị) {lean="none: the statement needs univalence, which contradicts the proof irrelevant equality of Lean; no tie in math3-lean yet"}
Tiền phạm trù $\mathsf{Set}_i$ là một phạm trù đơn trị. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$.
:::

::: proof
Cho $(X, u)$ và $(Y, v)$ là các tập hợp trong $\mathcal{U}_i$. Ta cho ba tương đương
$$ \bigl((X, u) = (Y, v)\bigr) \xrightarrow{\ \mathrm{ap}_{\mathrm{pr}_1}\ } (X = Y) \xrightarrow{\ \mathrm{idtoeqv}\ } (X \simeq Y) \xrightarrow{\ \mathrm{tot}(\varphi)\ } \bigl((X, u) \cong (Y, v)\bigr), $$
rồi chỉ ra rằng ánh xạ hợp thành $\Phi$ của chúng đồng luân với $\mathrm{idtoiso}$.

Bước 1. Họ $\mathrm{isSet}$ trên $\mathcal{U}_i$ là một họ các mệnh đề, theo phần 5 của @thm:ntyp-closure. Vậy $\mathrm{ap}_{\mathrm{pr}_1}$ là một tương đương theo @prop:ntyp-subtype-paths.

Bước 2. Ánh xạ $\mathrm{idtoeqv}$ là một tương đương theo tiên đề đơn trị cho $\mathcal{U}_i$.

Bước 3. Theo định nghĩa, $X \simeq Y \equiv \sum_{f : X \to Y} \mathrm{biinv}(f)$ và $(X, u) \cong (Y, v) \equiv \sum_{f : X \to Y} \mathrm{isIso}(f)$, trong đó $\mathrm{isIso}(f)$ đòi hỏi các đường $g \circ f = \mathrm{id}_X$ và $f \circ g = \mathrm{id}_Y$ giữa các hàm. Cố định $f$. Một phần tử của $\mathrm{biinv}(f)$ cho một nghịch đảo $g$ cùng với các đồng luân $g \circ f \sim \mathrm{id}_X$ và $f \circ g \sim \mathrm{id}_Y$, theo phần 1 của @lem:eqvt-biinv-inverse. Tính ngoại diên của hàm (@thm:uafe-funext) biến chúng thành các đường, nên ta được $\varphi_f : \mathrm{biinv}(f) \to \mathrm{isIso}(f)$. Theo chiều ngược lại, $\mathrm{happly}$ biến hai đường thành các đồng luân, và phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(f)$. Cả hai kiểu đều là mệnh đề, theo @thm:uafe-equivalence-property cùng với @prop:ntyp-prop-characterization, và theo phần 1 của @prop:sipr-isomorphism-property. Vậy $\varphi_f$ là một tương đương theo @lem:ntyp-logical-equivalence, và $\mathrm{tot}(\varphi)$ là một tương đương theo phần 1 của @thm:eqvt-total.

Bước 4. Ánh xạ hợp thành $\Phi$ của ba ánh xạ là một tương đương theo phần 1 của @prop:eqvt-two-of-three, dùng hai lần. Ta cho một đường $\Phi(e) = \mathrm{idtoiso}(e)$ với mọi $(Y, v)$ và $e : (X, u) = (Y, v)$, bằng quy nạp đường có gốc theo $e$. Với $e \equiv \mathrm{refl}$, ta có $\mathrm{ap}_{\mathrm{pr}_1}(\mathrm{refl}) \equiv \mathrm{refl}_X$ và $\mathrm{idtoeqv}(\mathrm{refl}_X) \equiv \mathrm{id}_X$. Vậy $\Phi(\mathrm{refl})$ là một đẳng cấu có cấu xạ là $\lambda x.\, x$. Đẳng cấu $\mathrm{idtoiso}(\mathrm{refl}) \equiv 1_{(X, u)}$ có cùng cấu xạ đó. Phần 2 của @prop:sipr-isomorphism-property cho một đường giữa chúng. Vậy $\Phi \sim \mathrm{idtoiso}$, và @lem:eqvt-homotopic-equivalence cho thấy $\mathrm{idtoiso}$ là một tương đương.
:::

Bước 4 là một khuôn mẫu mà ta còn dùng lại. Thường thì dễ tìm một tương đương nào đó từ các đường tới các đẳng cấu. Để biết rằng $\mathrm{idtoiso}$ là một tương đương, chỉ cần kiểm tra rằng tương đương tìm được đưa $\mathrm{refl}$ tới một đẳng cấu có cấu xạ $1_a$. Chứng minh cũng cho biết cách tính $\mathrm{isotoid}(f)$ trong $\mathsf{Set}_i$. Cho $e$ là tương đương mà $f$ và nghịch đảo của nó cho. Khi đó $\mathrm{isotoid}(f)$ là cặp gồm $\mathrm{ua}(e)$ và đường giữa hai chứng minh của $\mathrm{isSet}(Y)$.

Các vật của $\mathsf{Set}_i$ tạo thành một 1-kiểu, theo @prop:sipr-objects-level, và nói chung không phải là một tập hợp. Chẳng hạn, tại vật $\mathbf{2}$ của $\mathsf{Set}_0$, vòng cho bởi phép đổi chỗ không phải là $\mathrm{refl}$, theo @prop:uafe-universe-not-set.

::: check chk:sipr-univalent

1. Trong $\mathsf{Set}_0$, có bao nhiêu vòng tại vật $\mathrm{Fin}(3)$, sai khác các đường giữa các vòng?
2. Vì sao phần 2 của @lem:sipr-idtoiso-laws suy ra từ phần 1 cùng với sự kiện $\mathrm{idtoiso}(\mathrm{refl}) = 1_a$?
3. Trong một phạm trù đơn trị, cho $f : a \cong b$ và $g : b \cong c$. Hãy biểu diễn $\mathrm{isotoid}(g \circ f)$ qua $\mathrm{isotoid}(f)$ và $\mathrm{isotoid}(g)$.
:::
