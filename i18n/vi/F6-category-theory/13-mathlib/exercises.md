---
title: Bài tập
source: content/F6-category-theory/13-mathlib/exercises.md
source_hash: "9883d00f"
translator: agent
reviewed_by: ""
---

::: exercise exr:ctml-assoc-check {level=1}
Lệnh `#check @Category.assoc` in ra
```lean
@Category.assoc : ∀ {obj : Type u_2} [self : Category.{u_1, u_2} obj] {W X Y Z : obj}
  (f : W ⟶ X) (g : X ⟶ Y) (h : Y ⟶ Z), (f ≫ g) ≫ h = f ≫ g ≫ h
```
Hãy chỉ ra các đối số ngầm định, đối số thể hiện và các đối số tường minh. Cấp vũ trụ nào thuộc về các vật và cấp nào thuộc về các cấu xạ? Viết đẳng thức này theo ký hiệu của sách, với $\circ$.
:::

::: exercise exr:ctml-preorder-instance {level=1}
Trong phạm trù của tiền thứ tự `Fin 3`, hãy liệt kê các cấu xạ và đếm chúng. Viết cấu xạ `(0 : Fin 3) ⟶ 2` bằng `homOfLE`. Dùng `leOfHom` để giải thích vì sao kiểu `(2 : Fin 3) ⟶ 0` không có phần tử nào. Đếm tương tự cho các tập con của một tập có $2$ phần tử, sắp thứ tự bởi $\subseteq$.
:::

::: exercise exr:ctml-op-op {level=1}
Với một vật `X` của `C`, hãy giải thích vì sao đẳng thức `op (op X) = X` thậm chí không phải là một phát biểu đúng kiểu trong Lean. Thay vào đó, `opOp C` và `opOpEquivalence C` cho ta điều gì? Với một tiền thứ tự `α`, hãy mô tả các cấu xạ của `αᵒᵖ`.
:::

::: exercise exr:ctml-forget-grp {level=1}
Cho `G = GrpCat.of (Multiplicative (ZMod 4))` và `H = GrpCat.of (Multiplicative (ZMod 2))`, và cho `f : G ⟶ H` là phép rút gọn theo môđulô $2$ của @fig:ctml-bundled. Hãy mô tả `(forget GrpCat).obj G` và `(forget GrpCat).map f`. Chứng minh rằng `forget GrpCat` trung thành, và cho một hàm giữa hai kiểu nền không phải là ảnh của một cấu xạ nào.
:::

::: exercise exr:ctml-double-direct {level=2}
Định nghĩa trực tiếp hàm tử `ℕ ⥤ ℕ` với `obj n := 2 * n`, bằng các trường `obj` và `map` và không dùng `Monotone.functor`. Dùng `leOfHom`, `homOfLE` và `omega` cho `map`, và giải thích vì sao có thể bỏ qua các trường `map_id` và `map_comp`.
:::

::: exercise exr:ctml-iso-epi {level=2}
Chứng minh trong Lean rằng một đẳng cấu là một toàn cấu. Trong Mathlib, `Epi f` là một lớp kiểu với trường `left_cancellation : ∀ g h, f ≫ g = f ≫ h → g = h`. Hạng thức `inv f` là nghịch đảo của `f` khi có một thể hiện `[IsIso f]`.

```lean
example {C : Type*} [Category C] {X Y : C} (f : X ⟶ Y) [IsIso f] : Epi f := by
  sorry
```
:::

::: exercise exr:ctml-const-nat {level=2}
Cho `constNat f J` là phép biến đổi tự nhiên của @sec:ctml-automation giữa các hàm tử hằng tại `X` và tại `Y`. Chứng minh rằng `constNat (𝟙 X) J = 𝟙 _` và `constNat (f ≫ g) J = constNat f J ≫ constNat g J`. Suy ra rằng `X ↦ (Functor.const J).obj X` là một hàm tử từ `C` vào `J ⥤ C`, và tìm hàm tử đó trong Mathlib.
:::

::: exercise exr:ctml-map-comp {level=2}
Chứng minh rằng một hàm tử hợp thành bảo toàn hợp thành, tức là `(F ⋙ G).map (f ≫ g) = (F ⋙ G).map f ≫ (F ⋙ G).map g`. Chỉ dùng `simp only` với đúng hai bổ đề `Functor.comp_map` và `Functor.map_comp`. Viết lại chứng minh đó theo ký hiệu của sách.
:::

::: exercise exr:ctml-reassoc-read {level=2}
Lệnh `#check @NatTrans.naturality_assoc` in ra phát biểu `F.map f ≫ self.app Y ≫ h = self.app X ≫ G.map f ≫ h` với `h : G.obj Y ⟶ Z`. Hãy suy ra nó từ `NatTrans.naturality` bằng tay, và giải thích vì sao `simp` dùng được nó ở những chỗ không dùng được hình vuông tự nhiên thông thường. Kiểm tra `square_assoc` của @fig:ctml-reassoc trên cả $4$ phần tử của $W$.
:::

::: exercise exr:ctml-floor {level=3}
Chứng minh @thm:ctml-galois-adjunction cho phép bao hàm $\mathbb{Z} \to \mathbb{Q}$ và phần nguyên $\mathbb{Q} \to \mathbb{Z}$: chứng minh rằng $n \le x$ khi và chỉ khi $n \le \lfloor x \rfloor$, với $n \in \mathbb{Z}$ và $x \in \mathbb{Q}$. Mô tả đơn vị và đối đơn vị của phép liên hợp `(Int.gc_coe_floor (α := ℚ)).adjunction`, và cho biết cái nào trong chúng là một đẳng cấu. Phần nguyên có còn là một liên hợp trái của phép bao hàm không?
:::

::: exercise exr:ctml-product-types {level=3}
Cho `X Y : Type u`. Hãy mô tả các lát cắt của hàm tử `pair X Y`, và dựng một song ánh giữa `(Types.limitCone (pair X Y)).pt` và `X × Y`. Qua song ánh này, các cạnh của nón là gì, và cấu xạ nâng của một nón với đỉnh `W` và các cạnh `a : W ⟶ X` và `b : W ⟶ Y` là gì?
:::

::: exercise exr:ctml-right-triangle {level=3}
Phát biểu đẳng thức tam giác phải của `GrpCat.adj` cho một nhóm `G`, theo ký hiệu của sách và trong Lean. Tính hai vế trên một phần tử $g \in G$. Đơn vị tại kiểu nền của `G` gửi $g$ tới phần tử sinh $g$ của nhóm tự do trên tập $G$, và đối đơn vị tính tích của một từ trong $G$. Sau đó chứng minh đẳng thức này trong Lean bằng trường `right_triangle_components`.
:::

::: exercise exr:ctml-terminal-iso {level=3}
Cho `h : IsTerminal T` và `h' : IsTerminal T'`. Viết đẳng cấu `T ≅ T'` bằng `IsTerminal.uniqueUpToIso`, và chứng minh bằng `IsTerminal.hom_ext` rằng nó là đẳng cấu duy nhất. Trong `Type u`, hãy cho hai vật cuối và đẳng cấu giữa chúng.
:::

::: exercise exr:ctml-yoneda {level=3}
Phát biểu bổ đề Yoneda bằng `yonedaEquiv` cho tiền bó `F = yoneda.obj X'`, và chứng minh rằng song ánh này gửi một phép biến đổi tự nhiên `η` tới cấu xạ `η.app (op X) (𝟙 X) : X ⟶ X'`. Với phạm trù của tiền thứ tự `Fin 3`, với `X = 1` và `X' = 2`, hãy đếm cả hai vế.
:::

::: exercise exr:ctml-design {level=4 source=mathlib2020}
Bài báo về Mathlib gọi một định nghĩa nhóm là *đóng gói* khi một nhóm là một cấu trúc duy nhất cùng với kiểu nền của nó. Bài báo gọi nó là *không đóng gói* khi kiểu nền và phép toán đều là tham số, và *nửa đóng gói* khi chỉ kiểu nền là tham số, như trong `Group G`. Hãy phân loại thể hiện `[Group G]`, vật `G : GrpCat` và kiểu cấu xạ `G →* H` theo các thuật ngữ này. Bài báo ưa dùng cấu xạ đóng gói hơn, vì hợp thành của các ánh xạ đóng gói không cần tìm kiếm thể hiện để có chứng minh rằng nó là một đồng cấu, và vì kiểu các ánh xạ có thể mang cấu trúc. Hãy minh họa cả hai lý do với `GrpCat` và với các ánh xạ tuyến tính `M →ₗ[R] N` của `ModuleCat R`. Vì sao các vật của `GrpCat` phải được đóng gói hoàn toàn?
:::

::: exercise exr:ctml-gaft {level=4 source=mathlib2026}
Đọc chứng minh của `isRightAdjoint_of_preservesLimits_of_solutionSetCondition` trong tệp `Adjunction/AdjointFunctorTheorems.lean` và đối chiếu với chứng minh của @thm:aft-general. Ghép mỗi bước trong chứng minh của sách với một tên trong Mathlib. Giải thích vì sao chứng minh cần `LocallySmall.{w} D`, và sách dùng cùng giả thiết đó ở đâu mà không gọi tên nó.
:::

::: exercise exr:ctml-compute {level=2 compute=true}
Đổi thư mục gốc của chương trình trong @sec:ctml-library thành `Mathlib/CategoryTheory/Limits`, và in ra số tệp Lean ở mức trên cùng của nó và trong mỗi thư mục con của nó. Ba thư mục con nào lớn nhất, và các số đếm có cộng lại thành $214$ tệp của @fig:ctml-folders không? Làm lại với `Mathlib/Algebra/Category`, thư mục chứa các phạm trù đóng gói của @sec:ctml-bundled. Trên một phiên bản Mathlib mới hơn, các con số sẽ khác.
:::

::: exercise exr:ctml-lean {level=2 lean=true}
Dựng hàm tử `ℕ ⥤ ℕ` với `obj n = 2 * n` bằng `Monotone.functor`, từ một chứng minh rằng $n \mapsto 2n$ đơn điệu, và kiểm tra rằng nó gửi $3$ tới $6$.

```lean
import Mathlib.CategoryTheory.Category.Preorder
open CategoryTheory

def double : ℕ ⥤ ℕ := Monotone.functor (f := fun n : ℕ => 2 * n) (by sorry)

example : double.obj 3 = 6 := rfl
```
:::

::: lean exr:ctml-lean
:::

## Cùng trao đổi

- Lean viết `f ≫ g` cho $g \circ f$ của sách. Thứ tự nào dễ đọc hơn trong một lần săn biểu đồ dài, và thứ tự nào dễ đọc hơn trong một công thức có các hàm tử áp dụng vào đối số?
- Mệnh đề `HasLimit F` và dữ liệu `IsLimit t` nói “có một giới hạn” và “đây là một giới hạn”. Hãy tìm một định lý của Chương 5 chỉ cần điều thứ nhất, và một định lý cần điều thứ hai.
- Một dự án nhỏ: dựng phép liên hợp giữa các tập con của `Fin 3` và các tập con của `Fin 2` cho bởi ảnh và nghịch ảnh dọc theo một ánh xạ `Fin 3 → Fin 2`. Dùng `Monotone.functor` và `GaloisConnection.adjunction`, và kiểm tra các đẳng thức tam giác.
