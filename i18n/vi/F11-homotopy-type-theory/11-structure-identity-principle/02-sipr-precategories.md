---
title: Tiền phạm trù
source: content/F11-homotopy-type-theory/11-structure-identity-principle/02-sipr-precategories.md
source_hash: "b904f76e"
translator: agent
reviewed_by: ""
---

Một phạm trù trong lý thuyết tập hợp có một tập hoặc một lớp các vật. Ở đây các vật tạo thành một kiểu, cùng với các đường của nó, và các cấu xạ tạo thành các tập hợp. Ta cố định hai bậc vũ trụ $i$ và $j$: các vật nằm trong $\mathcal{U}_i$ và các cấu xạ nằm trong $\mathcal{U}_j$.

::: definition def:sipr-precategory (Tiền phạm trù) {lean="none: Mathlib has CategoryTheory.Category, whose objects form a type with the proof irrelevant equality of Lean, so it has no counterpart of a type of objects with paths; no tie in math3-lean yet"}
Một **tiền phạm trù** $\mathcal{A}$ với các vật trong $\mathcal{U}_i$ và các cấu xạ trong $\mathcal{U}_j$ gồm:

1. một kiểu $\mathcal{A}_0 : \mathcal{U}_i$, các phần tử của nó là các *vật*;
2. với $a, b : \mathcal{A}_0$, một kiểu $\mathrm{hom}_{\mathcal{A}}(a, b) : \mathcal{U}_j$, các phần tử của nó là các *cấu xạ* từ $a$ tới $b$, cùng với một phần tử của $\mathrm{isSet}(\mathrm{hom}_{\mathcal{A}}(a, b))$;
3. với mỗi $a$, một cấu xạ đồng nhất $1_a : \mathrm{hom}_{\mathcal{A}}(a, a)$;
4. với $f : \mathrm{hom}_{\mathcal{A}}(a, b)$ và $g : \mathrm{hom}_{\mathcal{A}}(b, c)$, một cấu xạ hợp thành $g \circ f : \mathrm{hom}_{\mathcal{A}}(a, c)$;
5. các đường $f \circ 1_a = f$, $1_b \circ f = f$ và $h \circ (g \circ f) = (h \circ g) \circ f$ với mọi cấu xạ hợp thành được.
:::

Ta bỏ chỉ số $\mathcal{A}$ của $\mathrm{hom}$ khi chỉ có một tiền phạm trù đang được xét. Cấu xạ hợp thành $g \circ f$ có nghĩa là trước hết $f$ rồi đến $g$. Đây là thứ tự hợp thành của các hàm, và ngược với thứ tự trong $p \bullet q$, có nghĩa là trước hết $p$ rồi đến $q$. Các vật có thể tạo thành một kiểu ở bậc bất kỳ, nhưng các luật của phần 5 là các đường trong các tập hợp, nên chúng là các mệnh đề (@prop:ntyp-prop-characterization). Do đó hai tiền phạm trù có cùng các vật, các cấu xạ, các cấu xạ đồng nhất và các cấu xạ hợp thành thì bằng nhau ngay khi chúng bằng nhau mà không kể các luật, theo @prop:ntyp-subtype-paths.

::: example ex:sipr-precategory-examples (Bốn tiền phạm trù)
1. *Các tập hợp.* Tiền phạm trù $\mathsf{Set}_i$ có các vật là kiểu $\mathcal{U}_i^{\leq 0}$ các tập hợp của @thm:ntyp-type-of-types, và $\mathrm{hom}((X, u), (Y, v)) := X \to Y$. Kiểu này là một tập hợp theo phần 4 của @thm:ntyp-closure, phần này dùng tính ngoại diên của hàm cho $\mathcal{U}_i$. Các cấu xạ đồng nhất và các cấu xạ hợp thành là của các hàm, và các luật đúng theo phán đoán. Các vật của nó nằm trong $\mathcal{U}_{i+1}$ và các cấu xạ của nó nằm trong $\mathcal{U}_i$.
2. *Một nhóm.* Cho $G$ là một nhóm với tập nền $X$, một tập hợp trong $\mathcal{U}_i$. Tiền phạm trù $\mathbf{B}G$ có $\mathbf{1}$ làm kiểu các vật, $\mathrm{hom}(\star, \star) := X$, đơn vị của $G$ làm $1_\star$, và $g \circ h := gh$.
3. *Một tiền thứ tự.* Cho $A : \mathcal{U}_i$ mang một họ các mệnh đề $x \le y$ với các phần tử $r_x : x \le x$ và $t : x \le y \to y \le z \to x \le z$. Đặt $\mathrm{hom}(x, y) := (x \le y)$, một mệnh đề, do đó là một tập hợp. Mọi luật đều đúng vì hai phần tử bất kỳ của một mệnh đề thì bằng nhau.
4. *Các tập hữu hạn theo kích thước.* Tiền phạm trù $\mathcal{F}$ có các vật $\mathbb{N}$ và $\mathrm{hom}(m, n) := \mathrm{Fin}(m) \to \mathrm{Fin}(n)$, với các cấu xạ đồng nhất và các cấu xạ hợp thành của các hàm. Các cấu xạ tạo thành các tập hợp, vì $\mathrm{Fin}(n)$ là một tập hợp theo nhận xét sau @ex:ntyp-nat-hedberg.
:::

::: definition def:sipr-isomorphism (Đẳng cấu) {lean="none: Mathlib has CategoryTheory.Iso, a structure with the inverse as data; no tie in math3-lean yet"}
Cho $f : \mathrm{hom}(a, b)$ trong một tiền phạm trù. Đặt
$$ \mathrm{isIso}(f) := \sum_{g : \mathrm{hom}(b, a)} (g \circ f = 1_a) \times (f \circ g = 1_b), \qquad (a \cong b) := \sum_{f : \mathrm{hom}(a, b)} \mathrm{isIso}(f). $$
Một phần tử của $a \cong b$ là một *đẳng cấu* từ $a$ tới $b$. Ta viết $f$ thay cho đẳng cấu $(f, g, \eta, \varepsilon)$ và $f^{-1}$ thay cho $g$.
:::

Cấu xạ đồng nhất $1_a$ là một đẳng cấu với nghịch đảo $1_a$, theo hai luật đơn vị. Với các đẳng cấu $f : a \cong b$ và $g : b \cong c$, cấu xạ hợp thành $g \circ f$ là một đẳng cấu với nghịch đảo $f^{-1} \circ g^{-1}$, theo tính kết hợp. Nghịch đảo $f^{-1}$ là một đẳng cấu $b \cong a$ với nghịch đảo $f$. Trong $\mathsf{Set}_i$, một đẳng cấu là một ánh xạ có một nghịch đảo hai phía, sai khác các đường giữa các hàm. Trong $\mathbf{B}G$, mọi cấu xạ đều là một đẳng cấu, với nghịch đảo lấy từ $G$.

::: proposition prop:sipr-isomorphism-property (Việc là một đẳng cấu là một tính chất) {lean="none: in Lean any two proofs of a proposition are equal by definition, so the statement is about subsingletons there; no tie in math3-lean yet"}
Cho $f : \mathrm{hom}(a, b)$ trong một tiền phạm trù. Khi đó:

1. $\mathrm{isIso}(f)$ là một mệnh đề;
2. với các đẳng cấu $f, f' : a \cong b$, ánh xạ $\mathrm{ap}_{\mathrm{pr}_1}$ từ $f = f'$ tới $\mathrm{pr}_1(f) = \mathrm{pr}_1(f')$ là một tương đương;
3. $a \cong b$ là một tập hợp.

Chứng minh không dùng tiên đề nào.
:::

::: proof
Phần 1. Cho $(g, \eta, \varepsilon)$ và $(g', \eta', \varepsilon')$ là các phần tử của $\mathrm{isIso}(f)$. Trước hết, hai nghịch đảo trùng nhau. Các luật đơn vị, tính kết hợp, $\varepsilon'$ và $\eta$ cho các đường
$$ g = g \circ 1_b = g \circ (f \circ g') = (g \circ f) \circ g' = 1_a \circ g' = g'. $$
Gọi đường ghép lại là $p : g = g'$. Tiếp theo, các thành phần còn lại trùng nhau. Kiểu $(g' \circ f = 1_a) \times (f \circ g' = 1_b)$ là một tích của các kiểu đường trong các tập hợp $\mathrm{hom}(a, a)$ và $\mathrm{hom}(b, b)$. Vậy nó là một mệnh đề, và phép vận chuyển của $(\eta, \varepsilon)$ dọc theo $p$ bằng $(\eta', \varepsilon')$. Theo @thm:pths-sigma-paths, hai đường này cho một đường $(g, \eta, \varepsilon) = (g', \eta', \varepsilon')$. Đây là bước duy nhất của phần 1 dùng việc các cấu xạ tạo thành các tập hợp.

Phần 2 suy ra từ phần 1 và @prop:ntyp-subtype-paths. Với phần 3, $a \cong b$ là một kiểu $\Sigma$ trên tập hợp $\mathrm{hom}(a, b)$ với các thớ là các mệnh đề, và phần 3 của @thm:ntyp-closure cho thấy nó là một tập hợp.
:::

Theo phần 2, hai đẳng cấu bằng nhau khi các cấu xạ của chúng bằng nhau. Ta dùng điều này nhiều lần mà không nêu tên. @fig:sipr-precategory cho thấy hai loại mũi tên giữa các vật mà mục sau so sánh.

::: figure fig:sipr-precategory {fig=f11-sipr-precategory width=0.8}
Ba vật $a$, $b$, $c$ của một tiền phạm trù. Các mũi tên liền nét là các đẳng cấu, các đường cong nét đứt là các đường trong $\mathcal{A}_0$. Giữa $a$ và $b$ có hai đẳng cấu $f$ và $f'$ và một đường $p$. Vật $c$ có một đẳng cấu $g$ từ $b$ và không có đường nào tới $a$ hay $b$.
:::

Ta cần thêm ba khái niệm, mỗi khái niệm một câu; F6 trình bày chúng trong lý thuyết tập hợp.

::: definition def:sipr-functor (Hàm tử và phép biến đổi tự nhiên) {lean="none: Mathlib has CategoryTheory.Functor, CategoryTheory.NatTrans and CategoryTheory.Functor.FullyFaithful; no tie in math3-lean yet"}
Cho $\mathcal{A}$ và $\mathcal{B}$ là các tiền phạm trù.

1. Một *hàm tử* $F : \mathcal{A} \to \mathcal{B}$ là một ánh xạ $F_0 : \mathcal{A}_0 \to \mathcal{B}_0$ cùng với các ánh xạ $F_{a,b} : \mathrm{hom}(a, b) \to \mathrm{hom}(F_0 a, F_0 b)$ và các đường $F(1_a) = 1_{F_0 a}$ và $F(g \circ f) = F(g) \circ F(f)$.
2. Một *phép biến đổi tự nhiên* $\gamma : F \Rightarrow G$ là một họ $\gamma_a : \mathrm{hom}(F_0 a, G_0 a)$ cùng với các đường $G(f) \circ \gamma_a = \gamma_b \circ F(f)$ với mọi $f : \mathrm{hom}(a, b)$.
3. Một *tương đương tiền phạm trù* là một hàm tử $F : \mathcal{A} \to \mathcal{B}$ cùng với một hàm tử $G : \mathcal{B} \to \mathcal{A}$ và các phép biến đổi tự nhiên $\eta : 1_{\mathcal{A}} \Rightarrow G F$ và $\varepsilon : F G \Rightarrow 1_{\mathcal{B}}$ mà các thành phần đều là đẳng cấu, được cho như dữ liệu.
:::

Ta viết $F(a)$ thay cho $F_0(a)$ và $F(f)$ thay cho $F_{a,b}(f)$. Trong phần 3, hàm tử hợp thành $G F$ đưa $a$ tới $G(F(a))$, và $1_{\mathcal{A}}$ là hàm tử đồng nhất. Một hàm tử đưa một đẳng cấu $f$ tới một đẳng cấu $F(f)$ với nghịch đảo $F(f^{-1})$, theo hai luật của hàm tử. Phần 3 không đòi hỏi các luật tam giác, nên đây là dạng không có phép liên hợp; @sec:sipr-equivalences dựng đúng các dữ liệu này.

::: check chk:sipr-precategories

1. Trong tiền phạm trù của một tiền thứ tự, khi nào một cấu xạ là một đẳng cấu?
2. Vì sao chứng minh phần 1 của @prop:sipr-isomorphism-property không dùng được cho một cấu xạ chỉ có một nghịch đảo trái?
3. Trong $\mathcal{F}$, có bao nhiêu đẳng cấu $2 \cong 2$, và bao nhiêu đường $2 = 2$?
:::
