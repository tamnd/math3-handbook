---
title: Lời giải
source: content/F6-category-theory/13-mathlib/solutions.md
source_hash: "e1011e95"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ctml-categories
1. Cấp thứ nhất là cấp của các cấu xạ, nên `X ⟶ Y : Type 2` và `C : Type 3`.
2. `g ≫ h ≫ k`. Nó có nghĩa là `g ≫ (h ≫ k)`, tức là $(k \circ h) \circ g$, bằng $k \circ (h \circ g)$ nhờ tính kết hợp.
3. Nó chứng minh `3 ≤ 5`.
:::

::: answer chk:ctml-bundled
1. `GrpCat.{2} : Type 3`, và các cấu xạ của nó nằm trong `Type 2`.
2. `f.hom : R →+* S`, một đồng cấu vành.
3. Chính kiểu `R`. Đẳng thức `(forget RingCat).obj (RingCat.of R) = R` đúng nhờ `rfl`.
:::

::: answer chk:ctml-automation
1. `G ⋙ F`, tức $F \circ G$ của sách.
2. `foo_assoc : ∀ {Z'} (l : Z ⟶ Z'), f ≫ g ≫ l = h ≫ l`.
3. Cả hai hàm tử hằng đều gửi mỗi cấu xạ của `J` tới một cấu xạ đồng nhất, nên hình vuông có dạng `𝟙 X ≫ f = f ≫ 𝟙 Y`. Cả hai vế đều bằng `f` nhờ `Category.id_comp` và `Category.comp_id`.
:::

::: answer chk:ctml-limits
1. `HasLimit F` và `IsPullback fst snd f g` là các mệnh đề. `IsLimit t` là một kiểu dữ liệu, với nhiều nhất một phần tử.
2. Một lát cắt là một phần tử `x j` của `F.obj j`, và điều kiện duy nhất là `F.map (𝟙 j) (x j) = x j`, điều kiện này luôn đúng. Vậy đỉnh là một bản sao của `F.obj j`.
3. Một chứng minh của `HasLimit F` chỉ nói rằng có một nón giới hạn. Để gọi tên một nón như vậy, Lean phải lấy một phần tử ra khỏi `Nonempty (LimitCone F)`, và việc đó cần `Classical.choice`.
:::

::: answer chk:ctml-adjunctions
1. `(𝟭 (Type u)).obj α ⟶ (GrpCat.free ⋙ forget GrpCat).obj α`. Sau khi mở định nghĩa, đây là một cấu xạ giữa các kiểu từ `α` tới `FreeGroup α`, và nó gửi `a` tới phần tử sinh `FreeGroup.of a`.
2. `(yoneda.obj X').obj (op X)` là `unop (op X) ⟶ X'`, tức là `X ⟶ X'`.
3. Giả thiết `LocallySmall.{w} D`. Các phạm trù của sách là nhỏ địa phương theo định nghĩa. Trong Mathlib các cấu xạ của `D` có thể nằm trong một vũ trụ lớn hơn `Type w`, nên giả thiết phải được nêu ra.
:::

::: answer chk:ctml-library
1. Trong thư mục `Monad`, với $12$ tệp.
2. Nó in ra đẳng thức `F.map (f ≫ g) = F.map f ≫ F.map g`. Ở đây `F : C ⥤ D` là một hàm tử, còn `f : X ⟶ Y` và `g : Y ⟶ Z` là các cấu xạ của `C`.
3. Dưới dạng kiểu `X ⟶ Y` với `X Y : GrpCat`. Các hạng thức của nó là các cấu trúc có kiểu `GrpCat.Hom X Y` bọc một đồng cấu `X →* Y`.
:::

::: answer chk:ctml-project
1. Tại $j = 5$, đó là cấu xạ $4 \to 5$, vì $2 \lfloor 5/2 \rfloor = 4$. Tại $j = 6$, đó là cấu xạ đồng nhất của $6$.
2. Có. Đặt $o(i) = 2i + 1$. Khi đó $\lfloor j/2 \rfloor \le i$ đúng khi $j < 2i + 2$, tức là khi $j \le 2i + 1$. Vậy `half` có liên hợp trên $o$, và nó vừa là liên hợp trên vừa là liên hợp dưới.
3. Mỗi đẳng thức tam giác đồng nhất hai cấu xạ của một tiền thứ tự có cùng nguồn và đích, và kiểu của các cấu xạ này có nhiều nhất một phần tử, nhờ thể hiện `Preorder.subsingleton_hom`.
:::

## Bài tập

::: solution exr:ctml-assoc-check
Các đối số ngầm định là kiểu `obj` của các vật và các vật `W`, `X`, `Y` và `Z`. Đối số thể hiện là `self : Category.{u_1, u_2} obj`, và các đối số tường minh là `f`, `g` và `h`. Cấp `u_2` thuộc về các vật, vì `obj : Type u_2`, còn `u_1` thuộc về các cấu xạ. Theo ký hiệu của sách, đẳng thức có dạng $h \circ (g \circ f) = (h \circ g) \circ f$.
:::

::: solution exr:ctml-preorder-instance
Có một cấu xạ `i ⟶ j` cho mỗi cặp $i \le j$ trong $\{0, 1, 2\}$, nên có $3$ cấu xạ đồng nhất và $3$ cấu xạ nữa, tổng cộng $6$. Cấu xạ cần tìm là `homOfLE (by decide) : (0 : Fin 3) ⟶ 2`. Một cấu xạ `f : (2 : Fin 3) ⟶ 0` sẽ cho `leOfHom f : 2 ≤ 0`, điều này sai. Với các tập con $A \subseteq B$ của $\{a, b\}$, mỗi phần tử hoặc không nằm trong tập nào, hoặc chỉ nằm trong $B$, hoặc nằm trong cả hai, nên có $3^2 = 9$ cấu xạ.
:::

::: solution exr:ctml-op-op
Hạng thức `op (op X)` có kiểu `Cᵒᵖᵒᵖ` còn `X` có kiểu `C`. Một đẳng thức trong Lean so sánh hai hạng thức của cùng một kiểu, nên phát biểu bị từ chối trước mọi chứng minh. Hàm tử `opOp C : C ⥤ Cᵒᵖᵒᵖ` gửi `X` tới `op (op X)` và `f` tới `f.op.op`, và `opOpEquivalence C : Cᵒᵖᵒᵖ ≌ C` nói rằng hai phạm trù tương đương. Trong `αᵒᵖ` một cấu xạ `op a ⟶ op b` là một cấu xạ `b ⟶ a` của `α`, nên nó tồn tại đúng khi `b ≤ a`: đó là phạm trù của thứ tự ngược.
:::

::: solution exr:ctml-forget-grp
Vật là kiểu nền của `G`, một kiểu có $4$ phần tử, và cấu xạ là hàm gửi các lớp đồng dư $0, 1, 2, 3$ tới $0, 1, 0, 1$. Nếu hai cấu xạ `f f' : G ⟶ H` có cùng hàm thì `f.hom = f'.hom` nhờ tính ngoại diên của đồng cấu, và `f = f'` vì `GrpCat.ofHom` đảo ngược `hom`. Vậy hàm tử là trung thành. Hàm hằng với giá trị $1$ của `ZMod 2` không phải là một đồng cấu, vì một đồng cấu gửi phần tử đơn vị $0$ tới phần tử đơn vị $0$.
:::

::: solution exr:ctml-double-direct
```lean
def double2 : ℕ ⥤ ℕ where
  obj n := 2 * n
  map {m n} f := homOfLE (show 2 * m ≤ 2 * n by have := leOfHom f; omega)
```
Với `f : m ⟶ n`, `leOfHom f` chứng minh `m ≤ n`, tactic `omega` chứng minh `2 * m ≤ 2 * n`, và `homOfLE` biến nó thành một cấu xạ. Các trường `map_id` và `map_comp` là các đẳng thức giữa các cấu xạ của tiền thứ tự ℕ có cùng nguồn và đích. Các cấu xạ này bằng nhau theo @prop:ctml-preorder-thin, và `cat_disch` chứng minh điều đó.
:::

::: solution exr:ctml-iso-epi
```lean
example {C : Type*} [Category C] {X Y : C} (f : X ⟶ Y) [IsIso f] : Epi f :=
  ⟨fun g h w => by simpa using congrArg (inv f ≫ ·) w⟩
```
Từ `w : f ≫ g = f ≫ h`, hợp thành với `inv f` ở bên trái cho `inv f ≫ f ≫ g = inv f ≫ f ≫ h`. Bổ đề `simp` `IsIso.inv_hom_id_assoc` triệt tiêu `inv f ≫ f`, và còn lại `g = h`. Mathlib cũng có điều này dưới dạng một thể hiện, nên `inferInstance` cũng chứng minh được.
:::

::: solution exr:ctml-const-nat
Hai phép biến đổi tự nhiên bằng nhau khi các thành phần của chúng bằng nhau. Các thành phần của `constNat (𝟙 X) J` và của `𝟙 _` đều là `𝟙 X`. Các thành phần của `constNat (f ≫ g) J` và của `constNat f J ≫ constNat g J` đều là `f ≫ g`. Vậy `ext` chứng minh cả hai đẳng thức. Chúng là hai tiên đề của một hàm tử `C ⥤ (J ⥤ C)` gửi `X` tới hàm tử hằng tại `X` và `f` tới `constNat f J`. Đây là hàm tử `Functor.const J` của Mathlib, mà định nghĩa của `constNat` đã dùng các vật của nó.
:::

::: solution exr:ctml-map-comp
```lean
example {C D E : Type*} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E)
    {X Y Z : C} (f : X ⟶ Y) (g : Y ⟶ Z) :
    (F ⋙ G).map (f ≫ g) = (F ⋙ G).map f ≫ (F ⋙ G).map g := by
  simp only [Functor.comp_map, Functor.map_comp]
```
Theo ký hiệu của sách: $(G \circ F)(g \circ f) = G(F(g \circ f)) = G(F(g) \circ F(f)) = G(F(g)) \circ G(F(f)) = (G \circ F)(g) \circ (G \circ F)(f)$.
:::

::: solution exr:ctml-reassoc-read
Hợp thành hai vế của `F.map f ≫ α.app Y = α.app X ≫ G.map f` với `h` ở bên phải, và chuyển các dấu ngoặc sang phải nhờ `Category.assoc`. Một hạng thức ở dạng chuẩn tắc của `simp` chứa `F.map f ≫ (α.app Y ≫ h)`, trong đó `F.map f ≫ α.app Y` không phải là một hạng thức con. Vậy hình vuông tự nhiên thông thường không khớp, còn dạng `_assoc` thì khớp. Trên $W$: đường $f, g, l$ gửi $0, 1, 2, 3$ qua $0, 1, 0, 1$ và $0, 2, 0, 2$ tới $0, 1, 0, 1$. Đường $h, k, l$ gửi chúng qua $0, 3, 6, 9$ và $0, 2, 0, 2$ tới $0, 1, 0, 1$.
:::

::: solution exr:ctml-floor
Phần nguyên $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$. Nếu $n \le \lfloor x \rfloor$ thì $n \le \lfloor x \rfloor \le x$. Nếu $n \le x$ thì $n$ là một số nguyên không vượt quá $x$, nên $n \le \lfloor x \rfloor$. Trong Mathlib đây là `Int.gc_coe_floor`, và phép liên hợp là `(Int.gc_coe_floor (α := ℚ)).adjunction`. Đơn vị tại $n$ là $n \le \lfloor n \rfloor = n$, một cấu xạ đồng nhất, nên nó là một đẳng cấu. Đối đơn vị tại $x$ là $\lfloor x \rfloor \le x$, một đẳng cấu đúng khi $x$ là số nguyên. Phần nguyên không phải là liên hợp trái của phép bao hàm: $\lfloor 1/2 \rfloor \le 0$ trong khi $1/2 \not\le 0$. Phần nguyên trên thì là liên hợp trái.
:::

::: solution exr:ctml-product-types
Hình dạng của `pair X Y` là phạm trù rời rạc trên hai vật, `left` và `right`, chỉ có các cấu xạ đồng nhất. Một lát cắt là một họ gồm một phần tử của `X` tại `left` và một phần tử của `Y` tại `right`, và điều kiện tương thích đúng với các cấu xạ đồng nhất. Song ánh gửi một lát cắt `x` tới cặp gồm hai thành phần của nó, và gửi một cặp trở lại thành họ. Qua song ánh này các cạnh của nón là hai phép chiếu, và cấu xạ nâng của nón có các cạnh `a` và `b` gửi `w` tới cặp $(a(w), b(w))$.
:::

::: solution exr:ctml-right-triangle
Viết $U$ cho `forget GrpCat`. Đẳng thức có dạng $U(\varepsilon_G) \circ \eta_{UG} = 1_{UG}$, và trong Lean:
```lean
example (G : GrpCat.{u}) :
    GrpCat.adj.unit.app ((forget GrpCat).obj G) ≫ (forget GrpCat).map (GrpCat.adj.counit.app G)
      = 𝟙 _ :=
  GrpCat.adj.right_triangle_components G
```
Trên một phần tử: $\eta_{UG}$ gửi $g$ tới từ $g$ có độ dài $1$ trong nhóm tự do trên tập $G$, và $\varepsilon_G$ nhân các chữ cái của một từ trong $G$. Vậy nó gửi từ đó trở lại $g$. Hợp thành là cấu xạ đồng nhất của kiểu nền.
:::

::: solution exr:ctml-terminal-iso
Đẳng cấu là `IsTerminal.uniqueUpToIso h h' : T ≅ T'`. Nếu `e e' : T ≅ T'` là hai đẳng cấu thì `e.hom = e'.hom` nhờ `h'.hom_ext`, vì cả hai đều là cấu xạ vào `T'`, và hai đẳng cấu có cùng `hom` thì bằng nhau. Trong `Type 0`, các kiểu `Unit` và `Fin 1` mỗi kiểu có một phần tử, nên mỗi kiểu có đúng một ánh xạ vào chúng, và đẳng cấu gửi phần tử này tới phần tử kia.
:::

::: solution exr:ctml-yoneda
Với `F = yoneda.obj X'`, định lý cho `(yoneda.obj X ⟶ yoneda.obj X') ≃ (X ⟶ X')`. Ánh xạ là `η ↦ η.app (op X) (𝟙 X)`, với `𝟙 X : unop (op X) ⟶ X`. Với `Fin 3`, `X = 1` và `X' = 2`, vế phải `1 ⟶ 2` có một phần tử. Ở vế trái, một phép biến đổi tự nhiên có một thành phần tại mỗi `op W`, là một ánh xạ từ `W ⟶ 1` tới `W ⟶ 2`. Với `W ≤ 1` cả hai kiểu đều có một phần tử, và với `W = 2` kiểu thứ nhất rỗng, nên có đúng một phép biến đổi. Cả hai vế đều có một phần tử.
:::

::: solution exr:ctml-design
Thể hiện `[Group G]` là nửa đóng gói: kiểu nền `G` là một tham số, và phép toán nằm trong thể hiện. Vật `G : GrpCat` là đóng gói: một hạng thức chứa cả kiểu nền và thể hiện. Kiểu `G →* H` là một cấu xạ đóng gói: một cấu trúc chứa hàm và các chứng minh rằng hàm tôn trọng phép toán. Hợp thành của các ánh xạ đóng gói là một cấu trúc mới, `g.comp f`, được dựng cùng với chứng minh của nó, nên không cần tìm kiếm thể hiện nào để chứng minh rằng $g \circ f$ là một đồng cấu. Các ánh xạ tuyến tính `M →ₗ[R] N` tạo thành một nhóm abel với phép cộng, nên các kiểu hom của `ModuleCat R` mang cấu trúc mà các phạm trù tiền cộng tính của Chương 9 cần. Các vật của một phạm trù là các hạng thức của cùng một kiểu, còn một nhóm nửa đóng gói là hai thứ, một kiểu và một thể hiện, nên một phạm trù các nhóm cần dạng đóng gói.
:::

::: solution exr:ctml-gaft
Trong chứng minh của sách, phạm trù dấu phẩy $(X \downarrow G)$ là `StructuredArrow X G` trong Mathlib, và tính đầy đủ của nó đến từ các giới hạn của `D` mà `G` bảo toàn. Bước 2, một vật đầu yếu từ một tập nghiệm và một tích, là `has_weakly_initial_of_weakly_initial_set_and_hasProducts`. Bước 3 và 4, một vật đầu từ bộ cân bằng chung của mọi tự đồng cấu, là `hasInitial_of_weakly_initial_and_hasWideEqualizers`. Một vật đầu của mỗi phạm trù dấu phẩy là một mũi tên phổ dụng, và `isRightAdjointOfStructuredArrowInitials` biến chúng thành liên hợp trái. Bộ cân bằng rộng được đánh chỉ số bởi các tự đồng cấu của vật đầu yếu, và `HasLimitsOfSize.{w, w} D` chỉ cho các giới hạn của các biểu đồ có hình dạng nằm trong `Type w`. Vậy chứng minh cần các tự đồng cấu này tương ứng với một kiểu của `Type w`, và `LocallySmall.{w} D` cung cấp điều đó. Sách dùng cùng giả thiết này ở bước 1, nơi phạm trù dấu phẩy của nó đầy đủ và nhỏ địa phương, vì các phạm trù của sách là nhỏ địa phương theo định nghĩa.
:::

::: solution exr:ctml-compute
Ở phiên bản Mathlib mà sách ghim, chương trình in ra $42$ tệp ở cấp trên cùng của `Limits` và $12$ thư mục con. Lớn nhất là `Shapes` với $75$ tệp, `Preserves` với $32$ và `Types` với $18$, và mọi số đếm cộng lại thành $214$. Thư mục `Mathlib/Algebra/Category` có $154$ tệp, và các thư mục con lớn nhất của nó là `ModuleCat` với $76$, `Grp` với $27$ và `Ring` với $17$.
:::

::: solution exr:ctml-lean
Chứng minh tính đơn điệu đưa $m \le n$ tới $2m \le 2n$. Lệnh `show` phát biểu mục tiêu với hàm `fun n => 2 * n` áp dụng cho các đối số của nó, và `omega` chứng minh bất đẳng thức.

```lean
def double : ℕ ⥤ ℕ :=
  Monotone.functor (f := fun n : ℕ => 2 * n) (fun a b h => show 2 * a ≤ 2 * b by omega)

example : double.obj 3 = 6 := rfl
```
:::
