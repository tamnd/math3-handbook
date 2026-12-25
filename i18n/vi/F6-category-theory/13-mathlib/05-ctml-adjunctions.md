---
title: Phép liên hợp, bổ đề Yoneda và định lý hàm tử liên hợp
source: content/F6-category-theory/13-mathlib/05-ctml-adjunctions.md
source_hash: "cb4c7a4a"
translator: agent
reviewed_by: ""
---

Mục này đọc các phép liên hợp của Chương 6 trong Mathlib, với nhóm tự do là ví dụ chính. Sau đó mục này phát biểu bổ đề Yoneda của Chương 4 và định lý hàm tử liên hợp tổng quát của Chương 7 theo cách Mathlib phát biểu chúng.

## Phép liên hợp

Một [[adjunction|phép liên hợp]] $F \dashv G$ (@def:adj-adjunction) là một cấu trúc trong Mathlib, cho bởi đơn vị và đối đơn vị của nó (@thm:adj-unit-counit).

```lean
structure Adjunction (F : C ⥤ D) (G : D ⥤ C) where
  unit : 𝟭 C ⟶ F.comp G
  counit : G.comp F ⟶ 𝟭 D
  left_triangle_components (X : C) :
    dsimp% F.map (unit.app X) ≫ counit.app (F.obj X) = 𝟙 (F.obj X) := by cat_disch
  right_triangle_components (Y : D) :
    dsimp% unit.app (G.obj Y) ≫ G.map (counit.app Y) = 𝟙 (G.obj Y) := by cat_disch
```

Kiểu `F ⊣ G` là `Adjunction F G`, và `F.comp G` là `F ⋙ G`. Hai trường sau đối đơn vị là các đẳng thức tam giác, viết theo từng thành phần. Trong ký hiệu của cuốn sách, chúng là $\varepsilon_{FX} \circ F(\eta_X) = 1_{FX}$ và $G(\varepsilon_Y) \circ \eta_{GY} = 1_{GY}$. Dấu `dsimp%` yêu cầu Lean rút gọn phát biểu theo các định nghĩa trước, để `(F ⋙ G).obj X` xuất hiện dưới dạng `G.obj (F.obj X)`.

Còn @def:adj-adjunction thì dùng một song ánh tự nhiên giữa các tập hom. Hàm `Adjunction.mkOfHomEquiv` biến một song ánh như vậy thành một phép liên hợp. Đầu vào của nó là một cấu trúc có một trường `homEquiv X Y : (F.obj X ⟶ Y) ≃ (X ⟶ G.obj Y)` và hai phương trình về tính tự nhiên. Từ song ánh này, nó dựng đơn vị, là ảnh của `𝟙 (F.obj X)`, và đối đơn vị. Một hạng thức `adj : F ⊣ G` cho lại song ánh dưới dạng `adj.homEquiv X Y`.

## Nhóm tự do

Nhóm tự do trên một kiểu `α` là `FreeGroup α`, và tính chất phổ dụng của nó là song ánh `FreeGroup.lift : (α → G) ≃ (FreeGroup α →* G)` với mỗi nhóm `G`. Hàm tử `GrpCat.free : Type u ⥤ GrpCat` gửi `α` tới `GrpCat.of (FreeGroup α)`.

::: theorem thm:ctml-free-group-adjunction (Phép liên hợp nhóm tự do trong Mathlib)
Hàm tử `GrpCat.free` là liên hợp trái của hàm tử quên `forget GrpCat`. Trong Mathlib, phép liên hợp này là `GrpCat.adj : GrpCat.free ⊣ forget GrpCat.{u}`.
:::

::: proof
Mathlib áp dụng `Adjunction.mkOfHomEquiv` cho một song ánh
```lean
(GrpCat.free.obj α ⟶ G) ≃ (α ⟶ (forget GrpCat).obj G)
```
Song ánh này được dựng qua ba bước. Một cấu xạ của `GrpCat` trở thành một đồng cấu `FreeGroup α →* G` qua `ConcreteCategory.homEquiv`, một đồng cấu trở thành một hàm `α → G` qua `FreeGroup.lift.symm`, và một hàm trở thành một cấu xạ giữa các kiểu qua `TypeCat.homEquiv.symm`. Tính tự nhiên theo `α` đúng vì hai đồng cấu từ một nhóm tự do trùng nhau trên các phần tử sinh thì bằng nhau, đó là `FreeGroup.ext_hom`. Đây là chứng minh của @prop:adj-free-group.
:::

::: lean thm:ctml-free-group-adjunction
:::

Hai hàm tử tự do khác của Mathlib có cùng dạng. `AddCommGrpCat.adj` là phép liên hợp cho nhóm abel tự do, và `CommRingCat.adj` là phép liên hợp cho vành giao hoán `MvPolynomial α ℤ` các đa thức trên $\mathbb{Z}$ theo các biến `α`. Đây là các vật tự do của @ex:adj-free-three. Các đẳng thức tam giác của một phép liên hợp là các trường, nên chúng có sẵn cho từng phép liên hợp này.

```lean
example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C} (adj : F ⊣ G) (Y : D) :
    adj.unit.app (G.obj Y) ≫ G.map (adj.counit.app Y) = 𝟙 (G.obj Y) :=
  adj.right_triangle_components Y
```

## Bổ đề Yoneda

Phép nhúng Yoneda (@def:yon-embedding) là `yoneda : C ⥤ Cᵒᵖ ⥤ Type v₁`, với một phạm trù `C` có các cấu xạ nằm trong `Type v₁`. Nó gửi `X` tới tiền bó `yoneda.obj X` với các giá trị `unop Y ⟶ X`. Vì các cấu xạ của `C` nằm trong `Type v₁`, tiền bó này nhận giá trị trong `Type v₁`, và điều kiện `C` nhỏ địa phương được thỏa nhờ các cấp vũ trụ.

::: theorem thm:ctml-yoneda (Bổ đề Yoneda trong Mathlib)
Với một vật `X` của `C` và một tiền bó `F : Cᵒᵖ ⥤ Type v₁`, Mathlib có song ánh
```lean
yonedaEquiv : (yoneda.obj X ⟶ F) ≃ F.obj (op X)
```
gửi một phép biến đổi tự nhiên `η` tới `η.app (op X) (𝟙 X)`. Nghịch đảo của nó gửi `ξ` tới phép biến đổi có các thành phần `f ↦ F.map f.op ξ`.
:::

::: proof
Đây là phần 1 của @thm:yon-lemma, với $\alpha \mapsto \alpha_X(1_X)$ và nghịch đảo của nó $\alpha^x_Y(f) = F(f)(x)$. Trong Mathlib, chứng minh rằng hai ánh xạ là nghịch đảo của nhau là `ext` rồi đến `simp`, với tính tự nhiên của `η` ở dạng `NatTrans.naturality_apply`.
:::

::: lean thm:ctml-yoneda
:::

$\operatorname{Hom}(-, X)$ của cuốn sách là `yoneda.obj X`, $F(X)$ của cuốn sách là `F.obj (op X)`, và cấu xạ $f \colon Y \to X$ của cuốn sách xuất hiện trong `Cᵒᵖ` dưới dạng `f.op`. Ba ví dụ của bổ đề: với `F = yoneda.obj X'`, nó cho song ánh giữa các phép biến đổi tự nhiên của các tiền bó biểu diễn được và các cấu xạ `X ⟶ X'`, tức phép nhúng Yoneda của @thm:yon-embedding. Với tiền bó của một tiền thứ tự, nó nói rằng `U ≤ V` khi và chỉ khi mọi `W ≤ U` đều thỏa `W ≤ V`. Với phạm trù một vật của một vị nhóm, nó nói rằng các ánh xạ giữa các $M$-tập phải từ $M$ tới một $M$-tập phải $S$ tương ứng với các phần tử của $S$.

## Định lý hàm tử liên hợp tổng quát

Định lý hàm tử liên hợp tổng quát (@thm:aft-general) nằm trong tệp `Adjunction/AdjointFunctorTheorems.lean`. Điều kiện tập nghiệm (@def:aft-solution-set) là một định nghĩa, `SolutionSetCondition G`, trong đó kiểu chỉ số `ι` của tập nghiệm nằm trong một vũ trụ cố định `Type w`. Định lý được phát biểu như sau.

```lean
lemma isRightAdjoint_of_preservesLimits_of_solutionSetCondition [HasLimitsOfSize.{w, w} D]
    [PreservesLimitsOfSize.{w, w} G] (hG : SolutionSetCondition.{w} G)
    [LocallySmall.{w} D] : G.IsRightAdjoint
```

“Đầy đủ” của cuốn sách là `HasLimitsOfSize.{w, w} D`, tức các giới hạn của các biểu đồ có hình dạng nhỏ trong `Type w`. Các tập của cuốn sách là các kiểu của `Type w`, và `LocallySmall.{w} D` đòi hỏi mỗi kiểu hom của `D` tương đương với một kiểu của `Type w`. Kết luận `G.IsRightAdjoint` là một mệnh đề: nó nói rằng tồn tại một liên hợp trái, và `G.leftAdjoint` chọn một liên hợp trái bằng tiên đề chọn. Chiều ngược lại của @thm:aft-general nằm trong cùng tệp đó dưới tên `solutionSetCondition_of_isRightAdjoint`, và sự kiện các liên hợp phải bảo toàn giới hạn (@thm:adj-preserves-limits) là `Adjunction.rightAdjoint_preservesLimits`, trong tệp `Adjunction/Limits.lean`. Chứng minh trong Mathlib đi theo chứng minh của cuốn sách: một vật đầu yếu từ tập nghiệm và các tích, rồi một vật đầu từ vật đó và các bộ cân bằng rộng, trong mỗi phạm trù dấu phẩy.

::: check chk:ctml-adjunctions
1. Kiểu của `GrpCat.adj.unit.app α` là gì, với một kiểu `α`?
2. Với `F = yoneda.obj X'`, kiểu `F.obj (op X)` của @thm:ctml-yoneda là gì?
3. Giả thiết nào của định lý hàm tử liên hợp tổng quát trong Mathlib không có giả thiết tương ứng trong phát biểu của cuốn sách, và tại sao?
:::
