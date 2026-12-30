---
title: Tôpô và bó
source: content/F10-topos-theory/12-topos-mathlib/02-tmlb-topologies.md
source_hash: "5d7a2d56"
translator: agent
reviewed_by: ""
---

Mục này đọc các [[grothendieck-topology|tôpô Grothendieck]], các [[matching-family|họ tương thích]] và các bó trong Mathlib. Sau đó mục này đọc điều kiện bó cho các tiền bó nhận giá trị trong một phạm trù, điều kiện mà cho đến nay tập sách chỉ dùng cho các tập hợp.

## Tôpô Grothendieck

Một tôpô Grothendieck gán cho mỗi vật một tập các [[covering-sieve|sàng phủ]], với ba tiên đề (@def:gtop-topology). Mathlib phát biểu các tiên đề dưới dạng các trường.

```lean
structure GrothendieckTopology where
  sieves : ∀ X : C, Set (Sieve X)
  top_mem' : ∀ X, ⊤ ∈ sieves X
  pullback_stable' : ∀ ⦃X Y : C⦄ ⦃S : Sieve X⦄ (f : Y ⟶ X), S ∈ sieves X → S.pullback f ∈ sieves Y
  transitive' :
    ∀ ⦃X⦄ ⦃S : Sieve X⦄ (_ : S ∈ sieves X) (R : Sieve X),
      (∀ ⦃Y⦄ ⦃f : Y ⟶ X⦄, S f → R.pullback f ∈ sieves Y) → R ∈ sieves X
```

Ba trường là tính cực đại, tính ổn định và tính bắc cầu, theo thứ tự này. Bạn viết `S ∈ J X` cho một sàng phủ. Tệp `Sites/Grothendieck.lean` suy ra các quy tắc khác của @prop:gtop-saturation, và nó sắp thứ tự các tôpô theo phép bao hàm của các sàng phủ, thành một dàn đầy đủ. Tôpô nhỏ nhất có cùng tên như trong @ex:gtop-extremes, còn tôpô lớn nhất có một tên riêng. @exr:tmlb-largest và @exr:tmlb-smallest yêu cầu bạn tìm cả hai tên. Một cơ sở (@def:gtop-pretopology) là cấu trúc `Pretopology C`. Nó cần thể hiện `[HasPullbacks C]`, vì trường về tính ổn định của nó lấy các tích thớ của các mũi tên của một họ, và `Pretopology.toGrothendieck` gửi một cơ sở đến tôpô của nó. Tôpô phủ mở của @ex:gtop-open-cover là `Opens.grothendieckTopology T` trong `Sites/Spaces.lean`. Một sàng trên `U` là phủ khi mỗi điểm của `U` nằm trong một tập mở `V` nào đó có một mũi tên `V ⟶ U` thuộc sàng.

## Họ tương thích và bó các kiểu

Mathlib phát biểu điều kiện bó cho một tiền sàng, không chỉ cho một sàng. Một họ phần tử cho một phần tử của `P(Y)` với mỗi mũi tên `f : Y ⟶ X` của tiền sàng.

```lean
def FamilyOfElements (P : Cᵒᵖ ⥤ Type w) (R : Presieve X) :=
  ∀ ⦃Y : C⦄ (f : Y ⟶ X), R f → P.obj (op Y)

def FamilyOfElements.Compatible (x : FamilyOfElements P R) : Prop :=
  ∀ ⦃Y₁ Y₂ Z⦄ (g₁ : Z ⟶ Y₁) (g₂ : Z ⟶ Y₂) ⦃f₁ : Y₁ ⟶ X⦄ ⦃f₂ : Y₂ ⟶ X⦄ (h₁ : R f₁) (h₂ : R f₂),
    g₁ ≫ f₁ = g₂ ≫ f₂ → P.map g₁.op (x f₁ h₁) = P.map g₂.op (x f₂ h₂)

def FamilyOfElements.IsAmalgamation (x : FamilyOfElements P R) (t : P.obj (op X)) : Prop :=
  ∀ ⦃Y : C⦄ (f : Y ⟶ X) (h : R f), P.map f.op t = x f h

def IsSheafFor (P : Cᵒᵖ ⥤ Type w) (R : Presieve X) : Prop :=
  ∀ x : FamilyOfElements P R, x.Compatible → ∃! t, x.IsAmalgamation t
```

Trong ký hiệu của sách này, `P.map g.op x` là $x \cdot g$. Điều kiện `Compatible` nói rằng $x_{f_1} \cdot g_1 = x_{f_2} \cdot g_2$ mỗi khi $f_1 g_1 = f_2 g_2$. Với một sàng, bổ đề `compatible_iff_sieveCompatible` đưa điều kiện này về quy tắc $x_f \cdot g = x_{fg}$ của @def:gtop-matching. Vậy với một sàng, một họ tương hợp là một họ tương thích, và `IsSheafFor` là điều kiện “bó đối với $S$” của @def:gtop-sheaf. Một tiền sàng và sàng mà nó sinh ra (@def:gtop-generated-sieve) cho cùng một điều kiện, theo `Presieve.isSheafFor_iff_generate`. Một bó các kiểu đối với $J$ là một bó đối với mỗi sàng phủ.

```lean
def IsSheaf (P : Cᵒᵖ ⥤ Type w) : Prop :=
  ∀ ⦃X⦄ (S : Sieve X), S ∈ J X → IsSheafFor P (S : Presieve X)
```

Đây là `Presieve.IsSheaf J P`, các bó của @def:gtop-sheaf.

::: example ex:tmlb-two-opens (Phủ bởi hai tập mở dưới cả hai dạng)
Cho `U V : Opens T` là hai tập mở của một không gian. Tiền sàng gồm hai phép bao hàm vào `U ⊔ V` là `Presieve.ofArrows (fun b : Bool => cond b U V) _`. Máy thử nghiệm của chúng tôi đã biên dịch một chứng minh rằng sàng sinh bởi tiền sàng này phủ `U ⊔ V`, và trường hợp riêng của `Presieve.isSheafFor_iff_generate` cho nó. Dưới dạng tiền sàng, một họ tương hợp là một cặp $x_U \in P(U)$, $x_V \in P(V)$. Với mỗi tập mở $W$ có các mũi tên $W \to U$ và $W \to V$, hai hạn chế xuống $W$ trùng nhau. Mỗi $W$ như vậy nằm trong $U \cap V$, nên điều kiện là $x_U|_{U \cap V} = x_V|_{U \cap V}$. Dưới dạng sàng, một họ tương thích có một phần tử $x_W$ với mỗi tập mở $W$ nằm trong $U$ hoặc nằm trong $V$. Cặp $(x_U, x_V)$ xác định họ đó, vì $x_W$ là hạn chế của $x_U$ hoặc của $x_V$. Cả hai dạng đều đòi hỏi đúng một lát cắt trên $U \cup V$.
:::

## Bó nhận giá trị trong một phạm trù

Tập sách định nghĩa các bó tập hợp. Đại số cần các bó nhóm, bó vành và bó môđun. Mathlib định nghĩa tất cả cùng một lúc, bằng một điều kiện cho mỗi vật của phạm trù giá trị.

::: definition def:tmlb-sheaf-values (Bó nhận giá trị trong một phạm trù) {lean="none: Mathlib có khái niệm này dưới tên CategoryTheory.Presheaf.IsSheaf, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một [[site]] và cho $\mathcal{A}$ là một [[locally-small-category|phạm trù nhỏ địa phương]]. Một hàm tử $P \colon \mathcal{C}^{\mathrm{op}} \to \mathcal{A}$ là một **bó nhận giá trị trong một phạm trù**, ở đây là $\mathcal{A}$, nếu với mỗi vật $E$, tiền bó $\operatorname{Hom}_{\mathcal{A}}(E, P(-))$ là một [[sheaf|bó]] đối với $J$ (@def:gtop-sheaf). Các bó lập thành phạm trù con đầy $\mathsf{Sh}(\mathcal{C}, J; \mathcal{A})$ của phạm trù các hàm tử $\mathcal{C}^{\mathrm{op}} \to \mathcal{A}$.
:::

Trong Lean, tiền bó $\operatorname{Hom}(E, P(-))$ là `P ⋙ coyoneda.obj (op E)`, và định nghĩa được viết như sau.

```lean
def IsSheaf (P : Cᵒᵖ ⥤ A) : Prop :=
  ∀ E : A, Presieve.IsSheaf J (P ⋙ coyoneda.obj (op E))
```

Đây là `Presheaf.IsSheaf J P`, và `Sheaf J A` là phạm trù con đầy của các hàm tử có tính chất này. Một hạng thức `F : Sheaf J A` có hai trường, hàm tử `F.obj` và chứng minh `F.property`. Một họ tương thích cho $\operatorname{Hom}(E, P(-))$ trên $S$ là một họ cấu xạ $y_f \colon E \to P(d)$, mỗi cấu xạ ứng với một $f \colon d \to c$ trong $S$, với $P(g) \circ y_f = y_{fg}$. Điều kiện đòi hỏi đúng một $y \colon E \to P(c)$ sao cho $P(f) \circ y = y_f$ với mọi $f$. Mệnh đề tiếp theo cho hai dạng khác của điều kiện này.

::: proposition prop:tmlb-values (Ba dạng của điều kiện bó) {lean="none: Mathlib có ba phần dưới các tên CategoryTheory.isSheaf_iff_isSheaf_of_type, CategoryTheory.Presheaf.isSheaf_iff_isSheaf' và CategoryTheory.Presheaf.isSheaf_iff_isSheaf_forget, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site, và cho $M$ là tập các cặp $(f, g)$ gồm các mũi tên của $\mathcal{C}$ sao cho $fg$ xác định.

1. Một tiền bó tập hợp là một bó theo nghĩa của @def:tmlb-sheaf-values khi và chỉ khi nó là một bó theo nghĩa của @def:gtop-sheaf.
2. Giả sử $\mathcal{A}$ có các [[categorical-limit|tích]] của mỗi họ được đánh chỉ số bởi một tập không lớn hơn $M$. Với một sàng $S$ trên $c$, cho $M_S$ là tập các $(f, g) \in M$ với $f \in S$. Cho $s, t \colon \prod_{f \in S} P(\operatorname{dom} f) \to \prod_{(f, g) \in M_S} P(\operatorname{dom} g)$ là các cấu xạ với $\pi_{(f,g)} s = \pi_{fg}$ và $\pi_{(f,g)} t = P(g) \pi_f$. Cho $e \colon P(c) \to \prod_{f \in S} P(\operatorname{dom} f)$ là cấu xạ có các thành phần $P(f)$. Khi đó $P$ là một bó nhận giá trị trong $\mathcal{A}$ khi và chỉ khi $e$ là một bộ cân bằng của $s$ và $t$ với mỗi sàng phủ $S$.
3. Cho $P$ là một tiền bó nhóm, và cho $U \colon \mathsf{Grp} \to \mathsf{Set}$ là hàm tử quên. Khi đó $P$ là một bó nhận giá trị trong $\mathsf{Grp}$ khi và chỉ khi $U \circ P$ là một bó tập hợp.
:::

::: proof
Phần 1. Cho $P$ là một bó tập hợp theo nghĩa của @def:gtop-sheaf, và cho $E$ là một tập. Một họ tương thích gồm các ánh xạ $y_f \colon E \to P(d)$ cho, với mỗi $z \in E$, một họ tương thích $(y_f(z))_f$ gồm các phần tử. Mỗi họ này có đúng một phần tử dán $y(z)$, nên $z \mapsto y(z)$ là ánh xạ duy nhất dán họ đã cho. Ngược lại, lấy $E = \{\ast\}$. Một ánh xạ $\{\ast\} \to P(d)$ là một phần tử của $P(d)$, nên $\operatorname{Hom}(\{\ast\}, P(-)) \cong P$ là một bó.

Phần 2. Các tích tồn tại, vì $M_S \subseteq M$ và $f \mapsto (f, 1)$ ánh xạ $S$ vào $M$ mà không lặp lại phần tử nào. Hai hợp thành $s e$ và $t e$ có các thành phần $P(fg)$ và $P(g) P(f)$, hai thành phần này bằng nhau, nên $e$ là một nĩa (fork). Theo tính chất phổ dụng của các tích, một cấu xạ $E \to \prod_{f \in S} P(\operatorname{dom} f)$ là một họ $(y_f)_{f \in S}$ gồm các cấu xạ $y_f \colon E \to P(\operatorname{dom} f)$. Nó cân bằng $s$ và $t$ khi và chỉ khi $y_{fg} = P(g) y_f$ với mọi $(f, g) \in M_S$, tức là khi nó là một họ tương thích cho $\operatorname{Hom}(E, P(-))$ trên $S$. Một cấu xạ $y \colon E \to P(c)$ có $e y = (P(f) y)_f$, nên $y$ dán họ đó khi và chỉ khi $e y = (y_f)_f$. Mà $e$ là một bộ cân bằng khi mỗi nĩa từ mỗi vật $E$ phân tích qua $e$ theo đúng một cách. Theo hai nhận xét trên, điều này nói rằng, với mỗi $E$, mỗi họ tương thích cho $\operatorname{Hom}(E, P(-))$ trên $S$ có đúng một phần tử dán.

Phần 3. Cho $\mathbb{Z}$ là nhóm các số nguyên. Một đồng cấu $\mathbb{Z} \to G$ được xác định bởi ảnh của $1$, và mỗi phần tử của $G$ là một ảnh như vậy, nên $\operatorname{Hom}(\mathbb{Z}, G) \cong U(G)$, tự nhiên theo $G$. Nếu $P$ là một bó nhận giá trị trong $\mathsf{Grp}$, lấy $E = \mathbb{Z}$: khi đó $\operatorname{Hom}(\mathbb{Z}, P(-)) \cong U \circ P$ là một bó. Ngược lại, giả sử $U \circ P$ là một bó, cho $E$ là một nhóm, và cho $(y_f)$ là một họ tương thích gồm các đồng cấu $y_f \colon E \to P(d)$. Như trong phần 1, có đúng một ánh xạ tập hợp $y \colon E \to P(c)$ sao cho $P(f) y = y_f$ với mọi $f$. Với $z, z' \in E$, hạn chế của phần tử $y(z) y(z')$ theo $f$ là $y_f(z) y_f(z') = y_f(z z')$, vì $P(f)$ và $y_f$ là các đồng cấu. Vậy $y(z) y(z')$ và $y(z z')$ là hai phần tử dán của họ $(y_f(z z'))_f$, nên chúng bằng nhau. Vậy $y$ là một đồng cấu, và nó là đồng cấu duy nhất như vậy.
:::

Phần 3 đúng cho mỗi phạm trù các đại số có hàm tử quên biểu diễn được, chẳng hạn phạm trù các vành. Khi đó vành đa thức một biến thay cho $\mathbb{Z}$. Mathlib chứng minh một dạng tổng quát hơn. Định lý `Presheaf.isSheaf_iff_isSheaf_forget` nhận một hàm tử `s : A' ⥤ Type (max v₁ u₁)` bảo toàn các giới hạn và phản ánh các đẳng cấu, trên một phạm trù đầy đủ `A'`. Khi đó `P'` là một bó khi và chỉ khi `P' ⋙ s` là một bó. Chuỗi tài liệu (docstring) của định lý này cảnh báo rằng các không gian tôpô không thỏa mãn các điều kiện ấy. Hàm tử quên của chúng không phản ánh các đẳng cấu, vì một song ánh liên tục không nhất thiết là một phép đồng phôi. Phần 2 là `Presheaf.IsSheaf'` trong `Sites/Sheaf.lean`. Nó nhận một tiền sàng `R` sinh ra một sàng phủ, và các tích trong vũ trụ `max u₁ v₁`. Các tích thớ của `C` thay cho các cặp $(f, g)$. Định lý `isSheaf_iff_isSheaf'` chứng minh sự tương đương khi các cấu xạ của phạm trù giá trị cũng sống trong `max v₁ u₁`.

::: check chk:tmlb-topologies
Cho `A` là một phạm trù, `P : Cᵒᵖ ⥤ A`, và `E : A`. Một phần tử của `(P ⋙ coyoneda.obj (op E)).obj (op X)` là gì? Với một sàng phủ, `Presheaf.IsSheaf J P` phát biểu điều kiện nào về các cấu xạ $E \to P(c)$?
:::
