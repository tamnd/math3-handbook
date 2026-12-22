---
title: Phạm trù trong Lean
source: content/F6-category-theory/13-mathlib/01-ctml-categories.md
source_hash: "e4d7ca64"
translator: agent
reviewed_by: ""
---

Mục này đọc lớp `Category` của Mathlib, các ký hiệu của nó và hai cấp vũ trụ của nó. Sau đó mục này đưa ra bốn phạm trù trong Lean: phạm trù các kiểu, phạm trù của một tiền thứ tự, phạm trù của một vị nhóm và phạm trù đối.

## Lớp `Category`

Mathlib đặt lý thuyết phạm trù của nó trong không gian tên `CategoryTheory`, và mỗi dòng Lean của chương này bắt đầu sau `open CategoryTheory Opposite`. Đây là lớp các phạm trù, lấy từ tệp `Mathlib/CategoryTheory/Category/Basic.lean`, đã bỏ các chú thích.

```lean
class Category (obj : Type u) : Type max u (v + 1) extends CategoryStruct.{v} obj where
  id_comp : ∀ {X Y : obj} (f : X ⟶ Y), 𝟙 X ≫ f = f := by cat_disch
  comp_id : ∀ {X Y : obj} (f : X ⟶ Y), f ≫ 𝟙 Y = f := by cat_disch
  assoc : ∀ {W X Y Z : obj} (f : W ⟶ X) (g : X ⟶ Y) (h : Y ⟶ Z), (f ≫ g) ≫ h = f ≫ g ≫ h := by
    cat_disch
```

Cấu trúc `CategoryStruct` chứa dữ liệu: các cấu xạ, các cấu xạ đồng nhất và phép hợp thành. Lớp này thêm ba tiên đề.

::: definition def:ctml-category (Phạm trù trong Mathlib)
Cho `C : Type u` là một kiểu. Một [[category|phạm trù]] trên `C` trong Mathlib là một thể hiện của lớp `Category.{v} C`. Nó cho một kiểu `X ⟶ Y : Type v` các cấu xạ với mọi vật `X` và `Y`, và một cấu xạ đồng nhất `𝟙 X : X ⟶ X`. Nó cũng cho một hợp thành `f ≫ g : X ⟶ Z` với `f : X ⟶ Y` và `g : Y ⟶ Z`. Các tiên đề `id_comp`, `comp_id` và `assoc` nói rằng $f \circ 1_X = f$, $1_Y \circ f = f$ và $h \circ (g \circ f) = (h \circ g) \circ f$.
:::

::: lean def:ctml-category
:::

Hợp thành `f ≫ g` là $g \circ f$ của sách, viết theo thứ tự của các mũi tên: trước là $f$, rồi đến $g$. Đây là ký hiệu $f \gg g$ của phần đầu tập. Mũi tên dài `⟶` của cấu xạ khác với mũi tên `→` của kiểu hàm. Phép hợp thành `≫` kết hợp về bên phải, nên `f ≫ g ≫ h` nghĩa là `f ≫ (g ≫ h)`. Mỗi tiên đề có chứng minh mặc định `by cat_disch`, một tactic của @sec:ctml-automation, nên một thể hiện có thể bỏ qua các tiên đề khi tactic này chứng minh được chúng. @fig:ctml-notation đặt ký hiệu của sách cạnh ký hiệu của Lean.

::: figure fig:ctml-notation {fig=f6-ctml-notation width=0.95}
Ký hiệu của sách đặt cạnh ký hiệu của Mathlib, cho $12$ khái niệm của Chương 1 đến 6. Lean viết hợp thành của $f$ và $g$ là `f ≫ g`, theo thứ tự của các mũi tên. Nó viết giá trị của một hàm tử tại một vật là `F.obj X` và tại một cấu xạ là `F.map f`. Một phép biến đổi tự nhiên trong Lean là một cấu xạ của phạm trù các hàm tử, nên nó mang mũi tên dài của cấu xạ.
:::

## Các cấp vũ trụ

Một kiểu trong Lean sống trong một vũ trụ `Type u`, và `Type u : Type (u + 1)` (@def:stl-universe-level). Lớp `Category.{v} C` có hai [[universe-level|cấp vũ trụ]], `u` cho các vật và `v` cho các cấu xạ: `C : Type u` và `X ⟶ Y : Type v`. Mathlib đặt tên cho hai trường hợp.

- Một *phạm trù nhỏ* có `v = u`: `SmallCategory C` với `C : Type u` là một viết tắt (`abbrev`) của `Category.{u} C`.
- Một *phạm trù lớn* có các vật ở cao hơn một vũ trụ: `LargeCategory C` với `C : Type (u + 1)` là một viết tắt của `Category.{u} C`.

Phạm trù các kiểu là một phạm trù lớn. Các vật của nó là các kiểu `X : Type u`, nên kiểu của các vật là `Type u`, kiểu này sống trong `Type (u + 1)`. Các cấu xạ từ `X` tới `Y` là các hàm từ `X` tới `Y`, và chúng sống trong `Type u`. Nếu chỉ có một cấp vũ trụ, Mathlib sẽ phải nâng mỗi kiểu hàm lên `Type (u + 1)`, và mọi hàm sẽ mang theo phép nâng đó. Hai cấp tránh được điều này, và các định lý của Mathlib được phát biểu với mọi `v` và `u`. @fig:ctml-universes vẽ ba trường hợp: một phạm trù nhỏ, một phạm trù lớn, và một phạm trù có các cấu xạ sống cao hơn các vật.

::: figure fig:ctml-universes {fig=f6-ctml-universes width=0.95}
Các vật trong `Type u` và các cấu xạ trong `Type v`, trong ba trường hợp. Bên trái: phạm trù của tiền thứ tự $\mathbb{N}$, với các vật và các cấu xạ trong `Type 0`, nên $u = v = 0$. Ở giữa: phạm trù các kiểu, với các vật `X : Type 0` và các cấu xạ `X ⟶ Y : Type 0`. Kiểu của các vật chính là `Type 0`, kiểu này sống trong `Type 1`, nên $u = 1$ và $v = 0$. Bên phải: phạm trù một vật của một vị nhóm `M : Type 1`, với vật của nó trong `Type 0` và các cấu xạ của nó trong `Type 1`, nên $u = 0$ và $v = 1$.
:::

## Phạm trù các kiểu

Thể hiện `CategoryTheory.types` biến `Type u` thành một phạm trù.

```lean
example : Category.{u} (Type u) := inferInstance
example : LargeCategory (Type u) := inferInstance
example (X Y : Type u) (f : X → Y) : X ⟶ Y := ↾f
```

Hạng thức `inferInstance` yêu cầu Lean tìm thể hiện, như tactic `infer_instance` vẫn làm, và hai dòng đầu nói cùng một điều. Ở phiên bản Mathlib mà cuốn sách dùng, một cấu xạ `X ⟶ Y` giữa các kiểu không phải chính là kiểu hàm `X → Y`. Nó là một cấu trúc `TypeCat.Hom` bọc quanh `TypeCat.Fun`, một cấu trúc một trường chứa hàm đó. Ký hiệu `↾f`, gõ bằng `\upr`, biến một hàm `f : X → Y` thành một cấu xạ, và một cấu xạ `f : X ⟶ Y` vẫn áp dụng được cho `x : X` dưới dạng `f x`. Song ánh giữa hai kiểu này là `TypeCat.homEquiv : (X ⟶ Y) ≃ (X → Y)`. Lớp bọc này làm cho `Type u` hoạt động giống các phạm trù đóng gói của @sec:ctml-bundled.

## Tiền thứ tự, vị nhóm và phạm trù đối

Một tiền thứ tự là một phạm trù có nhiều nhất một cấu xạ giữa hai vật (@ex:cat-preorder-category). Trong Mathlib, thể hiện `Preorder.smallCategory` cho mỗi tiền thứ tự `α` một phạm trù nhỏ, với
```lean
Hom U V := ULift (PLift (U ≤ V))
```
Mệnh đề `U ≤ V` sống trong `Prop`, nên `PLift` biến nó thành một kiểu, và `ULift` nâng kiểu đó lên vũ trụ của `α`. Các hàm `homOfLE` và `leOfHom` chuyển qua lại giữa các chứng minh của `U ≤ V` và các cấu xạ `U ⟶ V`.

::: proposition prop:ctml-preorder-thin (Tiền thứ tự là phạm trù mỏng)
Cho `α` là một tiền thứ tự. Trong phạm trù `Preorder.smallCategory α`, có một cấu xạ `U ⟶ V` khi và chỉ khi `U ≤ V`, và hai cấu xạ `U ⟶ V` bất kỳ thì bằng nhau.
:::

::: proof
Hàm `homOfLE` gửi một chứng minh của `U ≤ V` tới một cấu xạ, và `leOfHom` gửi một cấu xạ tới một chứng minh. Một cấu xạ là một chứng minh của `U ≤ V` nằm trong hai lớp bọc. Trong Lean, hai chứng minh của một mệnh đề thì bằng nhau, nên hai cấu xạ bằng nhau, và Mathlib ghi nhận điều này thành thể hiện `Preorder.subsingleton_hom`.
:::

::: lean prop:ctml-preorder-thin
:::

```lean
example (m n : ℕ) (h : m ≤ n) : m ⟶ n := homOfLE h
example (m n : ℕ) (f : m ⟶ n) : m ≤ n := leOfHom f
example (m n : ℕ) (f g : m ⟶ n) : f = g := Subsingleton.elim f g
```

Mệnh đề này áp dụng cho các số tự nhiên với `≤`, cho các tập `Set X` của một kiểu với `⊆`, và cho `Fin n`, các số nhỏ hơn $n$. Dự án của @sec:ctml-project dùng `Fin 4` và `Fin 8`.

Một vị nhóm $M$ là một phạm trù $\mathsf{B}M$ có một vật (@ex:cat-monoid-category). Mathlib gọi nó là `SingleObj M`, với vật `SingleObj.star M` và các phần tử của $M$ làm cấu xạ. Bổ đề `SingleObj.comp_as_mul` nói rằng `f ≫ g = g * f`, tức quy tắc $g \circ f = gf$ của sách viết theo thứ tự của Lean. Kiểu `SingleObj M` có một phần tử, nên các vật của nó sống trong `Type 0`, còn các cấu xạ sống trong vũ trụ của $M$. Với vị nhóm cộng $\mathbb{N}$, Lean viết `SingleObj (Multiplicative ℕ)`, vì `SingleObj` dùng tích `*`. Hai thể hiện nữa là nhóm cyclic `Multiplicative (ZMod 3)` và vị nhóm `Function.End X` của các ánh xạ `X → X`.

Phạm trù đối $\mathcal{C}^{\mathrm{op}}$ (@def:cat-opposite) là `Cᵒᵖ`. Các vật của nó là một bản sao của các vật của `C`: cấu trúc `Opposite C` bọc một vật `X` thành `op X`, và `unop` gỡ lớp bọc đó. Một cấu xạ `f : X ⟶ Y` cho `f.op : op Y ⟶ op X`.

```lean
example (C : Type u) [Category.{v} C] (X : C) : unop (op X) = X := rfl
example (C : Type u) [Category.{v} C] {X Y : C} (f : X ⟶ Y) : op Y ⟶ op X := f.op
```

Chứng minh `rfl` nghĩa là hai vế bằng nhau theo định nghĩa. Phạm trù đối của phạm trù đối là một bản sao của một bản sao: `op (op X)` là một vật của `Cᵒᵖᵒᵖ`, không phải của `C`. Hàm tử `opOp C : C ⥤ Cᵒᵖᵒᵖ` và tương đương `opOpEquivalence C` liên hệ hai phạm trù này.

::: check chk:ctml-categories
1. Các vật và các cấu xạ của `Category.{2, 3} C` sống trong những vũ trụ nào?
2. Hãy viết $k \circ (h \circ g)$ theo ký hiệu của Lean, với ít dấu ngoặc nhất.
3. Với `f : (3 : ℕ) ⟶ 5` trong phạm trù của tiền thứ tự $\mathbb{N}$, `leOfHom f` chứng minh điều gì?
:::
