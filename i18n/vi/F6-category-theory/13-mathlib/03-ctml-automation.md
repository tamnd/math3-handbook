---
title: Hàm tử, phép biến đổi tự nhiên và tự động hóa
source: content/F6-category-theory/13-mathlib/03-ctml-automation.md
source_hash: "8cea1925"
translator: agent
reviewed_by: ""
---

Mục này viết các hàm tử và các phép biến đổi tự nhiên trong Lean. Các tiên đề của chúng là các đẳng thức giữa các cấu xạ, và Mathlib chứng minh phần lớn các đẳng thức đó bằng tự động hóa. Mục này trình bày tactic làm việc đó, các bổ đề `simp` mà nó dùng, và thuộc tính `reassoc`.

## Hàm tử

Một [[functor|hàm tử]] (@def:fnt-functor) là một cấu trúc.

```lean
structure Functor (C : Type u₁) [Category.{v₁} C] (D : Type u₂) [Category.{v₂} D] :
    Type max v₁ v₂ u₁ u₂ where
  obj : C → D
  map : ∀ {X Y : C}, (X ⟶ Y) → ((obj X) ⟶ (obj Y))
  map_id : ∀ X : C, map (𝟙 X) = 𝟙 (obj X) := by cat_disch
  map_comp : ∀ {X Y Z : C} (f : X ⟶ Y) (g : Y ⟶ Z), map (f ≫ g) = map f ≫ map g := by cat_disch
```

Kiểu của các hàm tử được viết là `C ⥤ D`. Các ký hiệu $F(X)$ và $F(f)$ của cuốn sách là `F.obj X` và `F.map f`, hợp thành $G \circ F$ là `F ⋙ G`, lại theo thứ tự của các mũi tên, và `𝟭 C` là hàm tử đồng nhất. Sau đây là ba hàm tử.

1. *Option.* Kiểu `Option X` thêm một phần tử mới `none` vào `X`, và `Option.map f` áp dụng `f` cho các phần tử còn lại. Chỉ cần cho dữ liệu:
   ```lean
   def optionF : Type u ⥤ Type u where
     obj X := Option X
     map f := ↾(Option.map f)
   ```
   Các trường `map_id` và `map_comp` được bỏ qua, nên Lean chứng minh chúng bằng `cat_disch`. Mathlib có cùng hàm tử này dưới tên `ofTypeFunctor Option`, với các chứng minh của hai trường được viết bằng tay.
2. *Hàm kế tiếp.* Ánh xạ $n \mapsto n + 1$ đơn điệu trên $\mathbb{N}$, nên nó là một hàm tử `ℕ ⥤ ℕ` của phạm trù tiền thứ tự. @sec:ctml-project dựng nó bằng `Monotone.functor`.
3. *Phép quên.* Hàm tử `forget GrpCat : GrpCat ⥤ Type u` của @sec:ctml-bundled gửi một nhóm tới tập nền của nó.

## Phép biến đổi tự nhiên

Một [[natural-transformation|phép biến đổi tự nhiên]] (@def:fnt-natural) cũng là một cấu trúc.

```lean
structure NatTrans (F G : C ⥤ D) : Type max u₁ v₂ where
  app (X : C) : F.obj X ⟶ G.obj X
  naturality ⦃X Y : C⦄ (f : X ⟶ Y) : F.map f ≫ app Y = app X ≫ G.map f := by cat_disch
```

Các hàm tử `C ⥤ D` tạo thành một phạm trù, và các cấu xạ `F ⟶ G` của nó là các phép biến đổi tự nhiên. Thành phần $\alpha_X$ là `α.app X`. Hình vuông tự nhiên có chứng minh mặc định `cat_disch`, nên một phép biến đổi mà tính tự nhiên thấy ngay chỉ cần các thành phần của nó. Cho `f : X ⟶ Y` là một cấu xạ của `C`. Các hàm tử hằng `(Functor.const J).obj X` và `(Functor.const J).obj Y` gửi mỗi vật của `J` tới `X` và tới `Y`, và gửi mỗi cấu xạ tới một cấu xạ đồng nhất. Cấu xạ `f` cho một phép biến đổi giữa chúng, với mọi thành phần đều là `f`.

```lean
def constNat {C : Type*} [Category C] {X Y : C} (f : X ⟶ Y) (J : Type*) [Category J] :
    (Functor.const J).obj X ⟶ (Functor.const J).obj Y where
  app _ := f
```

Hình vuông tự nhiên có dạng `𝟙 X ≫ f = f ≫ 𝟙 Y`, và `cat_disch` chứng minh nó. Hai ví dụ nữa là cấu xạ đồng nhất `𝟙 F` của một hàm tử và các phép bao hàm `X → Option X`, chúng tạo thành một phép biến đổi từ `𝟭 (Type u)` tới `optionF`. Hai phép biến đổi tự nhiên bằng nhau khi các thành phần của chúng bằng nhau. Với các cấu xạ `F ⟶ G` của phạm trù hàm tử, bổ đề `NatTrans.ext'` với thuộc tính `@[ext]` biến điều này thành quy tắc của tactic `ext`.

```lean
example {C D : Type*} [Category C] [Category D] {F G : C ⥤ D} (a b : F ⟶ G)
    (h : ∀ X, a.app X = b.app X) : a = b := by
  ext X
  exact h X
```

## Tự động hóa

Tactic `cat_disch` chứng minh các đẳng thức dễ của lý thuyết phạm trù. Ở phiên bản Mathlib mà cuốn sách dùng, theo mặc định nó chạy `aesop_cat`: một phép tìm kiếm bằng tactic `aesop` với một tập quy tắc cho phạm trù, áp dụng `simp` và các bổ đề tính ngoại diên. Khi tùy chọn `mathlib.tactic.category.grind` được bật, nó chạy tactic `grind` thay vào đó, và $9$ tệp của Mathlib bật tùy chọn này. Các phiên bản trước của Mathlib viết `aesop_cat` trong các chứng minh mặc định, và tactic đó vẫn còn.

Các bổ đề `simp` gánh phần lớn công việc. Một số trong đó chính là các tiên đề: `Category.id_comp`, `Category.comp_id` và `Category.assoc`. Bổ đề cuối viết lại `(f ≫ g) ≫ h` thành `f ≫ g ≫ h`, nên `simp` dời mọi dấu ngoặc sang bên phải. Các tiên đề hàm tử `Functor.map_id` và `Functor.map_comp` cũng là bổ đề `simp`, và `Functor.comp_map` cũng vậy, bổ đề này nói rằng `(F ⋙ G).map f = G.map (F.map f)`. Với các bổ đề đó, `simp` chứng minh rằng một hàm tử hợp thành bảo toàn hợp thành.

```lean
example {C D E : Type*} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E)
    {X Y Z : C} (f : X ⟶ Y) (g : Y ⟶ Z) :
    (F ⋙ G).map (f ≫ g) = (F ⋙ G).map f ≫ (F ⋙ G).map g := by simp
```

Tactic `simp` đặt mọi dấu ngoặc về bên phải. Vì vậy một đẳng thức `f ≫ g = h ≫ k` không còn khớp bên trong một hợp thành dài hơn `f ≫ g ≫ l`, tức là `f ≫ (g ≫ l)`. Thuộc tính `@[reassoc]` khắc phục điều này. Trên một bổ đề `square` có kết luận `f ≫ g = h ≫ k`, nó thêm một bổ đề thứ hai `square_assoc`:
```lean
square_assoc : ∀ {Z'} (l : Z ⟶ Z'), f ≫ g ≫ l = h ≫ k ≫ l
```
Bổ đề mới phát biểu cùng hình vuông đó với thêm một mũi tên phía sau, theo cách đặt dấu ngoặc mà `simp` tạo ra. Mathlib gắn thuộc tính này cho các hình vuông tự nhiên của nó, nên `NatTrans.naturality_assoc` có mặt bên cạnh `NatTrans.naturality`. @fig:ctml-reassoc vẽ một hình vuông và dạng `reassoc` của nó, và kiểm tra cả hai trên các ánh xạ giữa các tập hữu hạn.

::: figure fig:ctml-reassoc {fig=f6-ctml-reassoc width=0.95}
Một đẳng thức và dạng `reassoc` của nó, được kiểm tra trên các ánh xạ giữa các tập hữu hạn. Bên trái: hình vuông `f ≫ g = h ≫ k`, với $W = \{0, 1, 2, 3\}$, $X = \{0, 1\}$, $Y = \{0, \dots, 9\}$ và $Z = \{0, 1, 2\}$. Các ánh xạ là $f(w) = w \bmod 2$, $g(x) = 2x$, $h(w) = 3w$ và $k(y) = 2 (y \bmod 2)$, và cả hai đường đi đều gửi $0, 1, 2, 3$ tới $0, 2, 0, 2$. Bên phải: bổ đề `square_assoc` thêm một ánh xạ $l \colon Z \to \{0, 1\}$ sau hình vuông, với $l(0) = 0$ và $l(1) = l(2) = 1$. Cả hai đường đi, khi tiếp nối bởi $l$, đều gửi $0, 1, 2, 3$ tới $0, 1, 0, 1$.
:::

Bổ đề `square_assoc` áp dụng cho `f ≫ g ≫ l` ở dạng mà `simp` để lại, và viết lại nó thành `h ≫ k ≫ l`. Không có bổ đề này, chứng minh trước hết sẽ phải đặt lại dấu ngoặc cho hợp thành bằng tay.

::: check chk:ctml-automation
1. Theo ký hiệu của Lean, hàm tử hợp thành áp dụng `G` trước rồi đến `F` là gì?
2. `@[reassoc]` thêm bổ đề nào cho một bổ đề `foo : f ≫ g = h`?
3. Vì sao hình vuông tự nhiên của `constNat` đúng với mọi `f`?
:::
