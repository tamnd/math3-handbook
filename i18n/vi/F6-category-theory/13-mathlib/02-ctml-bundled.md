---
title: Phạm trù đóng gói
source: content/F6-category-theory/13-mathlib/02-ctml-bundled.md
source_hash: "7b222b6d"
translator: agent
reviewed_by: ""
---

Mục này dựng các phạm trù của nhóm, vành, môđun và không gian trong Mathlib. Mỗi vật gói một kiểu cùng cấu trúc của nó, và mỗi cấu xạ bọc một đồng cấu. Sau đó mục này cho thấy việc bọc như vậy tốn kém gì trong một chứng minh.

## Các vật đóng gói

Phần lớn Mathlib phát biểu các sự kiện về nhóm ở dạng *nửa đóng gói*: một kiểu `G` với một thể hiện `[Group G]`, và một đồng cấu `φ : G →* H`. Các vật của một phạm trù là các hạng thức của một kiểu, nên một phạm trù các nhóm cần một kiểu mà các hạng thức của nó là các nhóm. Mathlib gói mỗi nhóm vào một cấu trúc.

```lean
structure GrpCat : Type (u + 1) where
  (carrier : Type u)
  [str : Group carrier]

structure GrpCat.Hom (A B : GrpCat.{u}) where
  hom' : A →* B
```

Dấu ngoặc vuông quanh `str` làm cho cấu trúc nhóm thành một thể hiện, nên Lean tự tìm thấy nó. Một vật `G : GrpCat` được dùng như một kiểu, tức kiểu nền của nó, và `GrpCat.of M` gói một kiểu `M` cùng một thể hiện `[Group M]`. Một cấu xạ `f : G ⟶ H` là một cấu trúc có một trường. Hàm `f.hom` cho đồng cấu `G →* H`, và `GrpCat.ofHom φ` bọc một đồng cấu `φ : M →* N` thành một cấu xạ `GrpCat.of M ⟶ GrpCat.of N`.

::: definition def:ctml-bundled (Phạm trù đóng gói)
Cho một lớp các cấu trúc trên kiểu, chẳng hạn nhóm, vành hay không gian tôpô, cùng với các đồng cấu của lớp đó. Một **phạm trù đóng gói** cho lớp này có các vật là các cấu trúc gói một kiểu cùng một thể hiện của lớp, và có các cấu xạ là các cấu trúc bọc một đồng cấu của lớp.
:::

::: lean def:ctml-bundled
:::

Kiểu `GrpCat.{u}` sống trong `Type (u + 1)` và các cấu xạ của nó sống trong `Type u`, nên `GrpCat` là một phạm trù lớn, giống `Type u`. Mathlib cũng có một cấu trúc tổng quát `Bundled c`, với một kiểu `α` và một thể hiện `str : c α`, cho mọi lớp `c`. Các phạm trù của mục này lặp lại khuôn mẫu đó, mỗi phạm trù với một cấu trúc riêng. @fig:ctml-bundled vẽ một vật và một cấu xạ của `GrpCat`.

::: figure fig:ctml-bundled {fig=f6-ctml-bundled width=0.95}
Phạm trù đóng gói `GrpCat`. Bên trái: vật `GrpCat.of (Multiplicative (ZMod 4))`, một cấu trúc chứa kiểu của $4$ số dư modulo $4$ và thể hiện `Group` trên kiểu đó. Bên phải: một cấu xạ từ vật đó tới `GrpCat.of (Multiplicative (ZMod 2))`, một cấu trúc chứa đồng cấu rút gọn modulo $2$. Đồng cấu này gửi các số dư $0, 1, 2, 3$ tới $0, 1, 0, 1$, và nó bảo toàn phép toán trên cả $16$ cặp.
:::

Cùng khuôn mẫu đó cho các phạm trù của Chương 1 và 2.

| Phạm trù | Vật | Trường của một cấu xạ |
| --- | --- | --- |
| `GrpCat` | nhóm | `hom' : A →* B` |
| `AddCommGrpCat` | nhóm abel, viết với `+` | `hom' : A →+ B` |
| `RingCat` | vành | `hom' : R →+* S` |
| `ModuleCat R` | môđun trên một vành `R` | `hom' : M →ₗ[R] N` |
| `TopCat` | không gian tôpô | `hom' : C(X, Y)` |

Vậy các nhóm abel lập thành phạm trù `AddCommGrpCat`, các vành lập thành `RingCat` và các không gian lập thành `TopCat`, với các ánh xạ liên tục `C(X, Y)` làm đồng cấu của không gian. Đây là ba sự kiện đọc ra từ trường `hom'`.

```lean
example (G H : GrpCat) (f : G ⟶ H) : G →* H := f.hom
example (R S : RingCat) (f : R ⟶ S) : R →+* S := f.hom
example (X Y : TopCat) (f : X ⟶ Y) : Continuous f := f.hom.continuous
```

## Phạm trù cụ thể và hàm tử quên

Mỗi phạm trù này là một [[concrete-category|phạm trù cụ thể]] (@def:fnt-concrete): các vật của nó có phần tử và các cấu xạ của nó là hàm. Mathlib ghi nhận điều này bằng một lớp.

```lean
class ConcreteCategory (C : Type u) [Category.{v} C]
    (FC : outParam <| C → C → Type*) {CC : outParam <| C → Type w}
    [outParam <| ∀ X Y, FunLike (FC X Y) (CC X) (CC Y)] where
  (hom : ∀ {X Y}, (X ⟶ Y) → FC X Y)
  (ofHom : ∀ {X Y}, FC X Y → (X ⟶ Y))
```

Phần còn lại của lớp, bị cắt ở đây, nói rằng `hom` và `ofHom` là nghịch đảo của nhau và `hom` gửi các cấu xạ đồng nhất và các hợp thành tới các hàm đồng nhất và các hợp thành của hàm. Ở đây `FC X Y` là kiểu của các đồng cấu, `X →* Y` với nhóm, và `FunLike` nói rằng một đồng cấu áp dụng được cho các phần tử. Thể hiện `ConcreteCategory GrpCat (· →* ·)` lấy `hom f` là `f.hom`. Khi đó [[forgetful-functor|hàm tử quên]] là một định nghĩa duy nhất cho mọi phạm trù cụ thể.

```lean
abbrev forget : C ⥤ Type w where
  obj X := ToType X
  map f := ↾f
```

Vật `ToType X` là kiểu các phần tử của `X`, và cấu xạ `↾f` là hàm của `f`. Vậy `forget GrpCat : GrpCat ⥤ Type u` gửi một nhóm tới kiểu nền của nó và một cấu xạ tới hàm của nó. Cùng định nghĩa đó cho `forget RingCat` và `forget TopCat`.

## Cái giá của các lớp bọc

Với một cấu xạ nhóm `f : G ⟶ H` và `x y : G`, biểu thức `f x` đi qua ba lớp. Nhóm `G` đại diện cho kiểu nền của nó, `f` đại diện cho đồng cấu `f.hom`, và đồng cấu đại diện cho hàm của nó. Lean tự chèn ba phép chuyển đổi này, và các dòng tiếp theo kiểm tra rằng `f` bảo toàn tích.

```lean
example (G H : GrpCat) (f : G ⟶ H) (x y : G) : f (x * y) = f x * f y := by simp
example (G H : GrpCat) (f : G ⟶ H) (x y : G) : f (x * y) = f x * f y := map_mul f.hom x y
example (G H : GrpCat) (f : G ⟶ H) (x : G) : (forget GrpCat).map f x = f x := rfl
```

Tactic `simp` mở các phép chuyển đổi và dùng bổ đề `map_mul`. Chứng minh thứ hai gọi tên chính `f.hom`, vì `map_mul` là một bổ đề về đồng cấu, không phải về cấu xạ của `GrpCat`. Dòng thứ ba cho thấy hàm tử quên không thay đổi gì: nó trả lại đúng hàm đó. Cái giá xuất hiện khi một bổ đề của thư viện không đóng gói gặp một cấu xạ của một phạm trù. Chứng minh phải đi qua `f.hom`, hoặc dựa vào `simp` để làm việc đó. Cũng vì lý do này, một hợp thành `f ≫ g` áp dụng dưới dạng `(f ≫ g) x = g (f x)` nhờ bổ đề `simp` có tên `comp_apply`, được chứng minh từ trường `ConcreteCategory.comp_apply`.

::: check chk:ctml-bundled
1. Kiểu của `GrpCat.{2}` là gì, và các cấu xạ của nó sống trong vũ trụ nào?
2. Với `f : R ⟶ S` trong `RingCat`, kiểu của `f.hom` là gì?
3. Với một vành `R`, `(forget RingCat).obj (RingCat.of R)` cho ra gì?
:::
