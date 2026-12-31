---
title: "Lời giải"
source: content/F10-topos-theory/12-topos-mathlib/solutions.md
source_hash: "678a756c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tmlb-opening
Hạng thức đó là `S.downward_closed hf g`, trong đó `hf : S f`. Hợp thành `g ≫ f` nghĩa là “trước hết `g`, rồi `f`”, nên nó là hợp thành $fg$ của sách này.
:::

::: answer chk:tmlb-topologies
Một phần tử là một cấu xạ `E ⟶ P.obj (op X)`, vì `coyoneda.obj (op E)` gửi `Y` đến `E ⟶ Y`. Cho $S$ là một sàng phủ trên $c$. Lấy các ánh xạ $x_f \colon E \to P(\operatorname{dom} f)$ với $f \in S$, sao cho $P(g) \circ x_f = x_{fg}$. Điều kiện nói rằng có đúng một ánh xạ $x \colon E \to P(c)$ sao cho $P(f) \circ x = x_f$ với mọi $f \in S$.
:::

::: answer chk:tmlb-sheafification
Ở đây $u = 2$ và $v = 0$, nên $\max(u, v) = 2$. Lean tìm thấy thể hiện cho `Type w` với $w \ge 2$. Máy thử nghiệm của chúng tôi đã biên dịch nó với $w = 2, 3, 5$, và Lean đã không tìm thấy nó với $w = 1$.
:::

::: answer chk:tmlb-classifier
Đó là `c.χ c.truth`, ánh xạ phân loại của chính đơn cấu `c.truth`. Hình vuông có `c.truth` ở hai cạnh và các ánh xạ đồng nhất ở hai cạnh còn lại là một hình vuông tích thớ, nên ánh xạ đồng nhất của `c.Ω` phân loại `c.truth`. Theo trường `uniq`, ánh xạ phân loại là duy nhất, nên `c.hom c` là ánh xạ đồng nhất. Đây là bổ đề `Classifier.hom_refl`.
:::

::: answer chk:tmlb-points
Một cấu xạ `point x ⟶ point y` có một thành phần từ thớ của `point y` đến thớ của `point x`. Tại một tập mở $U$, thành phần đó là một ánh xạ từ $\{ \ast : y \in U \}$ đến $\{ \ast : x \in U \}$. Ánh xạ này tồn tại khi và chỉ khi mỗi tập mở chứa $y$ cũng chứa $x$, tức là khi $x$ đặc biệt hóa thành $y$, `x ⤳ y`. Khi đó nó là duy nhất. Đây là `pointGrothendieckTopologyHomEquiv`.
:::

::: answer chk:tmlb-functors
Cả hai câu trả lời đều là có. Cho $V \subseteq U$ là một tập mở. Một họ các tập con mở của $V$ phủ $V$ trong $U$ thì cũng phủ $V$ trong $X$, nên phép bao hàm bảo toàn phủ. Ngược lại, cho $R$ là một sàng phủ trên $V$ trong $X$. Mỗi mũi tên $W \to V$ của $R$ có $W \subseteq V \subseteq U$, nên nó là một mũi tên giữa các tập mở của $U$. Vậy kéo lùi của $R$ là cùng họ các tập mở đó, và nó phủ $V$ trong $U$. Phép bao hàm là đối liên tục.
:::

::: answer chk:tmlb-gaps
Định lý nói rằng mỗi topos Grothendieck là một topos sơ cấp. Mathlib có các phần cho một topos các bó: các giới hạn hữu hạn, một bộ phân loại và các vật hàm. Phép tìm kiếm của chúng tôi không tìm thấy lớp nào của Lean cho các topos sơ cấp gom các phần này lại. Vậy thư viện có các phần, nhưng không có bản thân định lý.
:::

::: answer chk:tmlb-outlook
Site `CompHaus.{u}` có các vật trong `Type (u + 1)` và các mũi tên trong `Type u`, và các giá trị nằm trong `Type (u + 1)`. Site này là lớn, nên theo Mục 12.3, Lean tìm thấy phép bó hóa khi các giá trị có cấp ít nhất là $\max(u + 1, u) = u + 1$. Với giá trị trong `Type u`, thể hiện của Mục 12.3 không áp dụng được.
:::

## Bài tập

::: solution exr:tmlb-presieve
Một sàng đóng với phép hợp thành bên phải. Vậy tiền sàng này là một sàng khi và chỉ khi mỗi mũi tên `g : Z ⟶ X` nằm trong nó. Điều này nghĩa là ánh xạ đồng nhất là mũi tên duy nhất vào `X`. Sàng mà nó sinh ra chứa `g ≫ 𝟙 X = g` với mọi `g`, nên đó là sàng cực đại `⊤`. Trong Lean, `Sieve.generate_of_contains_isSplitEpi (𝟙 X) (Presieve.singleton_self _)` chứng minh `Sieve.generate (Presieve.singleton (𝟙 X)) = ⊤`.
:::

::: solution exr:tmlb-largest
Đó là `GrothendieckTopology.discrete C`, và `discrete_eq_top` phát biểu rằng nó bằng `⊤`, phần tử lớn nhất của dàn. Mỗi sàng đều phủ: chứng minh của `S ∈ (⊤ : GrothendieckTopology C) X` là `trivial`.
:::

::: solution exr:tmlb-smallest
Đó là `GrothendieckTopology.trivial C`, và `trivial_eq_bot` phát biểu rằng nó bằng `⊥`. Một sàng phủ đối với `⊥` khi và chỉ khi nó là `⊤`. Từ “trivial” của Mathlib trùng với từ “tầm thường” trong @ex:gtop-extremes. Trong Mathlib, tôpô lớn nhất có tên còn lại, “discrete” (rời rạc).
:::

::: solution exr:tmlb-intersection
Đó là `GrothendieckTopology.intersection_covering`, với dạng `intersection_covering_iff` cho cả hai chiều. Chứng minh dùng tiên đề bắc cầu cho phủ $R$. Với $f \in R$, kéo lùi $f^\ast(R \cap S) = f^\ast R \cap f^\ast S = f^\ast S$, và sàng này phủ theo tiên đề ổn định. Chiều từ $R \cap S$ đến $R$ và $S$ dùng sự kiện một sàng lớn hơn thì phủ, `superset_covering`.
:::

::: solution exr:tmlb-empty-cover
Theo @def:tmlb-sheaf-values, $\mathcal{A}(E, F(-))$ là một bó tập hợp với mỗi vật $E$. Sàng rỗng có đúng một họ tương thích, đó là họ rỗng. Vậy điều kiện bó cho đúng một phần tử dán: có đúng một ánh xạ $E \to F(X)$. Điều này đúng với mọi $E$, nên $F(X)$ là vật cuối. Trong Mathlib, đây là `Sheaf.isTerminalOfBotCover F X H`.
:::

::: solution exr:tmlb-groups
Một bó nhận giá trị trong `AddCommGrpCat` là một trường hợp riêng của @def:tmlb-sheaf-values, nên `Sheaf J AddCommGrpCat` không cần gì mới. Bổ đề `Presheaf.isSheaf_iff_isSheaf_forget` nói rằng `P` là một bó khi và chỉ khi `P ⋙ s` là một bó các kiểu. Bổ đề này đòi hỏi `A` có các giới hạn, và `s` bảo toàn các giới hạn và phản ánh đẳng cấu. Hàm tử quên của các nhóm abel có các tính chất này. Máy thử nghiệm của chúng tôi đã biên dịch bổ đề này cho một site nhỏ và `forget AddCommGrpCat.{u}`.
:::

::: solution exr:tmlb-space-levels
`Opens T` là một kiểu trong `Type u`, và các mũi tên `U ⟶ V` của nó là `ULift (PLift (U ≤ V))`, cũng trong `Type u`. Vậy site này là nhỏ với $u = v$, và Lean tìm thấy phép bó hóa với mọi $w \ge u$, theo câu trả lời của @chk:tmlb-sheafification. Bộ phân loại `Sheaf.classifier` sống ở `Type u`, như trong @ex:tmlb-opens-classifier.
:::

::: solution exr:tmlb-types-classifier
Một đơn cấu `m : A ⟶ X` trong `Type u` là một hàm đơn ánh. Cho $\chi(x)$ là mệnh đề “$x$ nằm trong ảnh của $m$”, được nâng lên `ULift Prop`. Kéo lùi của `True` theo $\chi$ là tập con gồm các $x$ có $\chi(x)$ đúng, tức là ảnh của $m$. Ánh xạ $m$ là một song ánh từ $A$ lên tập con đó. Nếu một ánh xạ thứ hai $\chi'$ có cùng kéo lùi, thì $\chi'(x)$ đúng trên ảnh và chỉ trên ảnh, nên $\chi' = \chi$ theo tính ngoại diên của mệnh đề. Vậy ánh xạ phân loại của một tập con $S$ là vị từ của nó, $x \mapsto (x \in S)$. Kiểu `Prop` sống trong `Type 0`, và `ULift` chuyển nó lên `Type u`. Trong Lean, bộ phân loại của các tiền bó trên phạm trù có một vật được chuyển theo `Classifier.ofEquivalence`, và máy thử nghiệm của chúng tôi đã biên dịch hạng thức này.
:::

::: solution exr:tmlb-germs
Thớ của $\Phi$ tại một tập mở $U$ có một phần tử nếu $0 \in U$, và không có phần tử nào nếu ngược lại. Vậy phạm trù các phần tử là tập các lân cận mở của $0$, sắp thứ tự theo phép bao hàm. Thớ của tiền bó là đối giới hạn của $P(U)$ trên các lân cận này, từ lớn đến nhỏ. Vậy nó là tập các mầm tại $0$: hai hàm bằng nhau trong thớ khi chúng trùng nhau trên một lân cận nào đó của $0$. Chẳng hạn, $0$ và $x \mapsto \max(0, \lvert x \rvert - 1)$ trùng nhau trên $(-1, 1)$, nên chúng có cùng mầm.
:::

::: solution exr:tmlb-transport
Lấy tôpô cảm sinh `e.inverse.inducedTopology J`: theo `mem_inducedTopology_iff_of_isCoverDense`, một sàng trên $d$ là phủ khi ảnh của nó qua hàm tử ngược là phủ đối với $J$. Tệp `Sites/Equivalence.lean` chỉ ra rằng khi đó `e.functor` là một site con trù mật, và `e.sheafCongr J _ A` là phép tương đương `Sheaf J A ≌ Sheaf (e.inverse.inducedTopology J) A`. Nó không đòi hỏi điều kiện nào về `A`. Máy thử nghiệm của chúng tôi đã biên dịch nó.
:::

::: solution exr:tmlb-cont-not-cocont
Cho $\mathcal{C}$ có một vật $\ast$ và một mũi tên, với tôpô tầm thường, và cho $u(\ast) = \varnothing$ trong các tập mở của một không gian $X$. Mỗi tiền bó trên $\mathcal{C}$ là một bó, vì chỉ có sàng cực đại là phủ. Vậy $F u^{\mathrm{op}}$ là một bó với mọi bó $F$ trên $X$, và $u$ là liên tục. Sàng cực đại đi đến sàng cực đại, nên $u$ bảo toàn phủ. Sàng rỗng phủ $\varnothing$, vì $\varnothing$ không có điểm nào. Kéo lùi của nó là sàng rỗng trên $\ast$, và sàng này không phủ. Vậy $u$ không đối liên tục.
:::

::: solution exr:tmlb-well-powered
Bộ phân loại biểu diễn hàm tử các vật con, nên `X ⟶ c.Ω` tương đương với `Subobject X`, và `X ⟶ c.Ω` sống trong `Type v`. Máy thử nghiệm của chúng tôi đã biên dịch chứng minh này.

```lean
theorem wellPowered_of_classifier {E : Type u} [Category.{v} E] [HasPullbacks E]
    (c : Subobject.Classifier E) : WellPowered.{v} E :=
  ⟨fun X => ⟨⟨X ⟶ c.Ω, ⟨(c.representableBy.homEquiv (X := X)).symm⟩⟩⟩⟩
```
:::

::: solution exr:tmlb-geom-structure
Các trường là ảnh ngược, một chứng minh rằng nó là một liên hợp trái, và một chứng minh rằng nó bảo toàn các giới hạn hữu hạn. Phát biểu có `sorry` ở chỗ chứng minh của nó, như bài tập yêu cầu. Máy thử nghiệm của chúng tôi đã biên dịch nó cùng với cấu trúc `GeometricMorphism` của Mục 12.6.

```lean
structure GeometricMorphism' (F : Type u₁) [Category.{v₁} F]
    (E : Type u₂) [Category.{v₂} E] where
  inverseImage : E ⥤ F
  isLeftAdjoint : inverseImage.IsLeftAdjoint
  lex : PreservesFiniteLimits inverseImage

def GeometricMorphism.forget {F : Type u₁} [Category.{v₁} F] {E : Type u₂} [Category.{v₂} E]
    (f : GeometricMorphism F E) : GeometricMorphism' F E :=
  ⟨f.inverseImage, f.adj.isLeftAdjoint, f.lex⟩

theorem forget_surjective (F : Type u₁) [Category.{v₁} F] (E : Type u₂) [Category.{v₂} E] :
    Function.Surjective (GeometricMorphism.forget (F := F) (E := E)) := by
  sorry
```

Ánh xạ này là toàn ánh, vì một liên hợp trái có một liên hợp phải và một phép liên hợp. Nói chung nó không đơn ánh: hai cách chọn liên hợp phải đẳng cấu với nhau nhưng không nhất thiết bằng nhau. Đây là quyết định thứ hai của Mục 12.6.
:::

::: solution exr:tmlb-giraud
Mỗi điều kiện có một vị từ trong Mục 12.7. Phát biểu có `sorry` ở chỗ chứng minh của nó, như bài tập yêu cầu, và máy thử nghiệm của chúng tôi đã biên dịch nó.

```lean
structure GiraudConditions (E : Type (u + 1)) [Category.{u} E] : Prop where
  g1 : HasFiniteLimits E
  g2_exists : HasCoproducts.{u} E
  g2_disjoint : ∀ ι : Type u, CoproductsOfShapeDisjoint E ι
  g2_stable : ∀ (ι : Type u) (X : ι → E) (c : Cofan X), IsColimit c → IsUniversalColimit c
  g3 : ∀ {R A : E} (p₁ p₂ : R ⟶ A), IsEquivalenceRelation p₁ p₂ →
    IsEffectiveEquivalenceRelation p₁ p₂
  g4_effective : ∀ {X Y : E} (f : X ⟶ Y), Epi f → EffectiveEpi f
  g4_stable : (MorphismProperty.epimorphisms E).IsStableUnderBaseChange
  g5 : ∃ P : ObjectProperty E, ObjectProperty.Small.{u} P ∧ P.IsSeparating

theorem giraud (E : Type (u + 1)) [Category.{u} E] :
    (∃ (C : Type u) (_ : SmallCategory C) (J : GrothendieckTopology C),
      Nonempty (E ≌ Sheaf J (Type u))) ↔ GiraudConditions E := by
  sorry
```

Các cấp làm cho $\mathcal{E}$ nhỏ địa phương, và làm cho site nhỏ. Một họ tách là một tập sinh theo nghĩa của (G5).
:::

::: solution exr:tmlb-points-equiv
Một phép biến đổi giữa các cấu xạ hình học là một phép biến đổi giữa các ảnh ngược. Vậy nó đi từ thớ của điểm thứ nhất đến thớ của điểm thứ hai. Một cấu xạ `Φ₁ ⟶ Φ₂` giữa các điểm đi từ thớ của `Φ₂` đến thớ của `Φ₁`. Vậy phép tương đương đi đến phạm trù đối của phạm trù các điểm. Phát biểu có `sorry` ở chỗ chứng minh của nó, như bài tập yêu cầu. Máy thử nghiệm của chúng tôi đã biên dịch nó cùng với thể hiện `Category (GeometricMorphism F E)` của Mục 12.6.

```lean
theorem points_equiv {C : Type u} [SmallCategory C] (J : GrothendieckTopology C) :
    Nonempty (GeometricMorphism (Type u) (Sheaf J (Type u)) ≌
      (GrothendieckTopology.Point.{u} J)ᵒᵖ) := by
  sorry
```
:::
