---
title: Giới hạn trong Mathlib
source: content/F6-category-theory/13-mathlib/04-ctml-limits.md
source_hash: "fb0882ee"
translator: agent
reviewed_by: ""
---

Mục này đọc các giới hạn của Chương 5 trong Mathlib. Mathlib tách một giới hạn được cho, dưới dạng dữ liệu, khỏi sự kiện rằng một giới hạn tồn tại, dưới dạng một mệnh đề. Mục này trình bày cả hai, các giới hạn của các kiểu, và các hình vuông tích thớ.

## Nón và nón giới hạn

Các tên của mục này nằm trong không gian tên `CategoryTheory.Limits`. Một biểu đồ hình dạng `J` trong `C` là một hàm tử `F : J ⥤ C`, và một [[cone-over-diagram|nón]] (@def:lim-cone) là một cấu trúc gồm một đỉnh và một phép biến đổi tự nhiên.

```lean
structure Cone (F : J ⥤ C) where
  pt : C
  π : (Functor.const J).obj pt ⟶ F
```

Đỉnh là `t.pt`, và cạnh tới `F.obj j` là `t.π.app j`. Một nón giới hạn (@def:lim-limit) là một nón có tính chất phổ dụng, và Mathlib lưu tính chất phổ dụng dưới dạng dữ liệu.

```lean
structure IsLimit (t : Cone F) where
  lift : ∀ s : Cone F, s.pt ⟶ t.pt
  fac : ∀ (s : Cone F) (j : J), lift s ≫ t.π.app j = s.π.app j := by cat_disch
  uniq : ∀ (s : Cone F) (m : s.pt ⟶ t.pt) (_ : ∀ j : J, m ≫ t.π.app j = s.π.app j), m = lift s := by
    cat_disch
```

Một hạng thức `h : IsLimit t` chứa một cấu xạ `h.lift s` với mỗi nón `s`, chứng minh `fac` rằng cấu xạ đó giao hoán với các cạnh, và chứng minh `uniq` rằng nó là cấu xạ duy nhất như vậy. Vì `uniq` xác định `lift`, hai hạng thức của `IsLimit t` bằng nhau, và Mathlib có thể hiện `Subsingleton (IsLimit t)`. Điều tương tự đúng với các vật cuối: `IsTerminal T` là một giới hạn của biểu đồ rỗng, và `IsTerminal.uniqueUpToIso` cho đẳng cấu giữa hai vật cuối trong @prop:lim-terminal-unique.

## Mệnh đề `HasLimit`

Sự tồn tại của một giới hạn là một mệnh đề.

::: definition def:ctml-has-limit (HasLimit)
Với một hàm tử `F : J ⥤ C`, mệnh đề `HasLimit F` nói rằng có một nón giới hạn của `F`. Trường của nó là `exists_limit : Nonempty (LimitCone F)`, trong đó một `LimitCone F` là một nón cùng với một hạng thức của `IsLimit`.
:::

::: lean def:ctml-has-limit
:::

Một chứng minh của một mệnh đề không mang dữ liệu, nên một chứng minh của `HasLimit F` không cho biết đó là giới hạn nào. Khi đó Mathlib chọn một giới hạn bằng tiên đề chọn: `getLimitCone F` là `Classical.choice HasLimit.exists_limit`. Đỉnh của nón được chọn là `limit F`, và các cạnh của nó là `limit.π F j`. Cấu xạ từ một nón `c` tới nó là `limit.lift F c : c.pt ⟶ limit F`. Bổ đề `limit.hom_ext` nói rằng hai cấu xạ `f f' : X ⟶ limit F` bằng nhau khi `f ≫ limit.π F j = f' ≫ limit.π F j` với mỗi `j`. Đó là phần tính duy nhất của tính chất phổ dụng trong @def:lim-limit, ở dạng mà một chứng minh sử dụng. @fig:ctml-limits đặt hai dạng này cạnh nhau.

::: figure fig:ctml-limits {fig=f6-ctml-limits width=0.95}
Dữ liệu `IsLimit` so với mệnh đề `HasLimit`, cho tích của $X = \{0, 1\}$ và $Y = \{0, 1, 2\}$ trong phạm trù các kiểu. Bên trái: một hạng thức của `IsLimit t` cho nón $t$ có đỉnh $X \times Y$. Nó chứa cấu xạ nâng của mỗi nón $s$, được vẽ cho nón có đỉnh $\{0, 1, 2, 3\}$ và các cạnh $n \mapsto n \bmod 2$ và $n \mapsto n \bmod 3$. Phần nâng gửi $0, 1, 2, 3$ tới $(0, 0), (1, 1), (0, 2), (1, 0)$, ánh xạ duy nhất giao hoán với các cạnh. Bên phải: một chứng minh của `HasLimit F` không chứa dữ liệu, và `limit F` là đỉnh của một nón được chọn bằng `Classical.choice`.
:::

Hai dạng này phục vụ hai mục đích. Một cách dựng gọi tên giới hạn của nó, chẳng hạn giới hạn của các kiểu dưới đây, cho `IsLimit`, và nó tính toán được. Một định lý chỉ cần một giới hạn nào đó thì giả thiết `HasLimit`, rồi làm việc với `limit F`, `limit.lift` và `limit.hom_ext`. Một phạm trù có mọi giới hạn của một cỡ cho trước qua lớp `HasLimitsOfSize.{v₁, u₁} C`. Lớp này đòi hỏi `HasLimit F` với mọi `F : J ⥤ C` với `J : Type u₁` và các cấu xạ trong `Type v₁`. Lớp `HasLimits C` là trường hợp `J` và các cấu xạ của nó nằm trong vũ trụ của các cấu xạ của `C`.

## Giới hạn của các kiểu

Theo @prop:lim-set, giới hạn của một biểu đồ các tập là tập các họ tương thích của nó. Mathlib dựng giới hạn này cho các kiểu.

::: proposition prop:ctml-types-limits (Giới hạn của các kiểu)
Cho `J : Type v` là một phạm trù, và cho `F : J ⥤ Type (max v u)` là một hàm tử. Đỉnh của nón `Types.limitCone F` là kiểu `F.sections` của các họ `x` với `x j : F.obj j`. Một họ như vậy thỏa `F.map f (x j) = x j'` với mỗi `f : j ⟶ j'`. Các cạnh của nón là các ánh xạ `x ↦ x j`. Nó là một nón giới hạn, theo `Types.limitConeIsLimit F`.
:::

::: proof
Với một nón `s` và một phần tử `v` của đỉnh của nó, cấu xạ nâng gửi `v` tới họ `j ↦ s.π.app j v`. Họ này tương thích nhờ tính tự nhiên của `s.π`, và cấu xạ nâng giao hoán với các cạnh theo định nghĩa của nó. Một cấu xạ `m` giao hoán với các cạnh thỏa `(m v) j = s.π.app j v` với mỗi `j`, nên `m` là cấu xạ nâng. Đây là chứng minh của @prop:lim-set, và định nghĩa của `Types.limitConeIsLimit` đi theo chứng minh đó.
:::

::: lean prop:ctml-types-limits
:::

Vũ trụ `max v u` cho phép hình dạng `J` nằm trong một vũ trụ thấp hơn vũ trụ của các kiểu trong biểu đồ. Với một thể hiện trong cùng tệp, phạm trù `Type u` có mọi giới hạn, và dòng `example : HasLimits (Type u) := inferInstance` kiểm tra điều đó. Sau đây là ba giới hạn của các kiểu.

1. *Tích.* Với `X Y : Type u`, hàm tử `pair X Y` có phạm trù rời rạc trên hai vật làm hình dạng. Một lát cắt là một phần tử của `X` và một phần tử của `Y`, nên `(Types.limitCone (pair X Y)).pt` là một tích của `X` và `Y`.
2. *Một kiểu cuối.* Biểu đồ rỗng có một lát cắt, là họ rỗng, nên giới hạn của nó là một kiểu có một phần tử, một vật cuối của `Type u`.
3. *Tích thớ.* Với các ánh xạ `f : X ⟶ Z` và `g : Y ⟶ Z`, các lát cắt của cospan là các bộ ba $(x, y, z)$ với $f(x) = z = g(y)$, tức tích thớ trong @ex:lim-pullbacks.

## Hình vuông tích thớ

Với tích thớ, Mathlib còn có một mệnh đề về một hình vuông đã được vẽ sẵn.

```lean
structure IsPullback {P X Y Z : C} (fst : P ⟶ X) (snd : P ⟶ Y) (f : X ⟶ Z) (g : Y ⟶ Z) : Prop
    extends CommSq fst snd f g where
  isLimit' : Nonempty (IsLimit (PullbackCone.mk _ _ w))
```

Phát biểu `IsPullback fst snd f g` nói rằng hình vuông giao hoán, qua `CommSq`, và nón của nó là một giới hạn. Trường `isLimit'` bọc dữ liệu `IsLimit` trong `Nonempty`, để `IsPullback` là một mệnh đề. Một phát biểu như vậy có thể được truyền đi và kết hợp, như trong bổ đề dán (@prop:lim-pasting), mà không cần các lựa chọn mà dữ liệu mang theo.

::: check chk:ctml-limits
1. Trong `IsLimit t`, `HasLimit F` và `IsPullback fst snd f g`, những cái nào là mệnh đề?
2. Trong phạm trù các kiểu, đỉnh của `Types.limitCone F` là gì khi `J` có một vật và chỉ có cấu xạ đồng nhất của nó?
3. Vì sao `limit F` cần tiên đề chọn?
:::
