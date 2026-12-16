---
title: Ánh xạ tuyến tính
source: content/F4-formal-mathematics/09-formalizing-linear-maps/02-fla-maps.md
source_hash: "0eed9b28"
translator: agent
reviewed_by: ""
---

A1 định nghĩa ánh xạ tuyến tính trong @def:linear-map: một ánh xạ $T \colon V \to W$ với $T(\mathbf{u} + \mathbf{v}) = T\mathbf{u} + T\mathbf{v}$ và $T(c\mathbf{v}) = cT\mathbf{v}$. Mathlib có ánh xạ tuyến tính, nhưng trước hết ta tự xây dựng ánh xạ tuyến tính của riêng mình, như Chương 4 đã xây dựng các cấu trúc. Điều này cho thấy các lựa chọn thiết kế mà thư viện đã làm thay ta. Sau đó ta chứng minh rằng các ánh xạ của ta và các ánh xạ của Mathlib là như nhau.

## Một cấu trúc riêng

Một ánh xạ tuyến tính là một hàm cùng với hai chứng minh. Một cấu trúc chứa ba phần đó.

::: definition def:fla-linmap (Ánh xạ tuyến tính, phiên bản riêng) {lean="none: the structure LinMap of this chapter, below"}
Với một trường `K` và các không gian vectơ `V` và `W` trên `K`, một hạng thức của `LinMap K V W` chứa một hàm `toFun : V → W` và các chứng minh của hai luật `map_add` và `map_smul`. Nó hình thức hóa @def:linear-map.
:::

```lean
variable {K V W U : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W] [AddCommGroup U] [Module K U]

namespace F4

structure LinMap (K V W : Type*) [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] where
  toFun : V → W
  map_add : ∀ u v, toFun (u + v) = toFun u + toFun v
  map_smul : ∀ (c : K) (v : V), toFun (c • v) = c • toFun v

namespace LinMap

instance : CoeFun (LinMap K V W) (fun _ => V → W) := ⟨LinMap.toFun⟩
```

Thể hiện của `CoeFun` cho phép ta viết `T v` thay cho `T.toFun v`, như Mục 4.6 đã giải thích. Trường `K` là một đối số tường minh của `LinMap`, vì Lean không thể tìm ra nó từ `V` và `W`: cùng một nhóm `V` có thể là không gian vectơ trên nhiều trường.

Hai ánh xạ tuyến tính có cùng các giá trị thì bằng nhau. Các chứng minh là một phần của cấu trúc, nhưng hai chứng minh của một mệnh đề bằng nhau theo tính không phân biệt chứng minh, nên chỉ các hàm là đáng kể. Thuộc tính `@[ext]` làm cho bổ đề này dùng được với tactic `ext`.

```lean
@[ext] theorem ext {S T : LinMap K V W} (h : ∀ v, S v = T v) : S = T := by
  cases S
  cases T
  congr
  funext v
  exact h v
```

Sau `cases`, mục tiêu là một đẳng thức giữa hai cấu trúc được dựng bằng `LinMap.mk`. Tactic `congr` rút gọn nó về đẳng thức giữa các hàm, và tự đóng các đẳng thức giữa các chứng minh.

## Ánh xạ đồng nhất, phép hợp và các quy tắc đầu tiên

Ánh xạ đồng nhất là tuyến tính, và một hợp cũng vậy. Đây là @prop:composition-linear của A1. Trong Lean, chứng minh là một định nghĩa: ta dựng ánh xạ hợp, và hai chứng minh bên trong nó là chứng minh của A1.

```lean
def id : LinMap K V V where
  toFun v := v
  map_add _ _ := rfl
  map_smul _ _ := rfl

def comp (S : LinMap K W U) (T : LinMap K V W) : LinMap K V U where
  toFun v := S (T v)
  map_add u v := by rw [T.map_add, S.map_add]
  map_smul c v := by rw [T.map_smul, S.map_smul]
```

Phần đầu của @prop:linear-map-rules nói rằng $T\mathbf{0} = \mathbf{0}$ và $T(-\mathbf{v}) = -T\mathbf{v}$. A1 chứng minh cả hai từ luật cho vô hướng, với $c = 0$ và $c = -1$. Các chứng minh Lean cũng làm như vậy.

```lean
theorem map_zero (T : LinMap K V W) : T 0 = 0 := by
  have h := T.map_smul 0 0
  rwa [zero_smul, zero_smul] at h

theorem map_neg (T : LinMap K V W) (v : V) : T (-v) = -T v := by
  have h := T.map_smul (-1) v
  rwa [neg_one_smul, neg_one_smul] at h

theorem map_sub (T : LinMap K V W) (u v : V) : T (u - v) = T u - T v := by
  rw [sub_eq_add_neg, T.map_add, T.map_neg, ← sub_eq_add_neg]
```

Trong `map_zero`, giả thiết `h` là `T (0 • 0) = 0 • T 0`. `zero_smul` thứ nhất biến `0 • 0` thành `0` ở vế trái, và lần viết lại thứ hai biến `0 • T 0` thành `0` ở vế phải. Khi đó `h` chính là mục tiêu, và `rwa` đóng nó. Quy tắc cho các tổ hợp tuyến tính, phần cuối của @prop:linear-map-rules, là @exr:fla-linear-map-rules.

## Các ánh xạ tuyến tính của Mathlib

Mathlib viết kiểu của các ánh xạ tuyến tính là `V →ₗ[K] W`. Nó cũng là một cấu trúc, với cùng ba phần. Lệnh `#print LinearMap` liệt kê các trường của nó; đây là các trường đó, như Lean in ra.

```text
fields:
  AddHom.toFun : M → M₂
  AddHom.map_add' : ∀ (x y : M), self.toFun (x + y) = self.toFun x + self.toFun y
  MulActionHom.map_smul' : ∀ (m : R) (x : M), self.toFun (m • x) = σ m • self.toFun x
```

Hai điểm khác với `LinMap` cho thấy thiết kế của một thư viện lớn. Thứ nhất, `LinearMap` mở rộng các cấu trúc nhỏ hơn: `AddHom` cho các ánh xạ giữ nguyên tổng, và `MulActionHom` cho các ánh xạ giữ nguyên một tác động vô hướng. Các bổ đề được chứng minh một lần cho những cấu trúc nhỏ hơn này khi đó đúng cho các ánh xạ tuyến tính. Thứ hai, luật cho vô hướng có một ánh xạ vành `σ`: nó nói rằng $T(m\mathbf{x}) = \sigma(m)\,T\mathbf{x}$. Những ánh xạ như vậy được gọi là nửa tuyến tính, và phép liên hợp phức là ví dụ chính. Ký hiệu `V →ₗ[K] W` là trường hợp `σ` là ánh xạ đồng nhất của `K`, nên `σ m` là `m`.

## Hai định nghĩa là như nhau

Các ánh xạ của hai loại tương ứng với nhau. Theo một chiều, ta đặt các trường của một `LinMap` vào một `LinearMap`. Theo chiều kia, ta lấy chúng ra. Vì `σ m` rút gọn về `m` bằng tính toán, chứng minh `T.map_smul` khớp với trường `map_smul'` mà không cần thay đổi.

```lean
def toLinearMap (T : LinMap K V W) : V →ₗ[K] W where
  toFun := T
  map_add' := T.map_add
  map_smul' := T.map_smul

def ofLinearMap (T : V →ₗ[K] W) : LinMap K V W where
  toFun := T
  map_add := T.map_add
  map_smul := T.map_smul

def equivLinearMap : LinMap K V W ≃ (V →ₗ[K] W) where
  toFun := toLinearMap
  invFun := ofLinearMap
  left_inv _ := rfl
  right_inv _ := rfl
```

Hai chứng minh `rfl` nói rằng một vòng đi và về cho lại đúng cấu trúc ban đầu, bằng tính toán. @fig:fla-two-definitions cho thấy hai cấu trúc và `Equiv` giữa chúng. `Equiv` còn giữ nguyên các phép toán. Phép hợp của `LinMap` đi tới phép hợp `∘ₗ` của Mathlib, và một lần nữa chứng minh là `rfl`.

::: figure fig:fla-two-definitions {fig=f4-fla-two-definitions width=1.0}
Bên trái: cấu trúc `LinMap K V W` của mục này, với ba trường của nó. Bên phải: cấu trúc `V →ₗ[K] W` của Mathlib, với cùng ba trường, trong đó hai trường đến từ các cấu trúc cha `AddHom` và `MulActionHom`. Các mũi tên `toLinearMap` và `ofLinearMap` chuyển các trường qua lại, và chúng tạo thành `Equiv` có tên `equivLinearMap`.
:::

```lean
example (S : LinMap K W U) (T : LinMap K V W) :
    (S.comp T).toLinearMap = S.toLinearMap ∘ₗ T.toLinearMap := rfl

end LinMap

end F4
```

## Nên dùng cái nào

Từ đây trở đi, tệp làm việc với `V →ₗ[K] W`. `Equiv` cho thấy không mất gì cả: mỗi phát biểu về `LinMap` có thể chuyển sang `→ₗ[K]` và ngược lại. Đổi lại, Mathlib cho mỗi `T : V →ₗ[K] W` các bổ đề `map_zero`, `map_neg`, `map_sub`, `map_sum` và nhiều bổ đề khác, và tactic `simp` biết chúng. Đây là con đường thường gặp của một công việc hình thức hóa. Xây dựng một khái niệm bằng tay một lần để thấy nó cần gì, chứng minh rằng nó khớp với thư viện, rồi dùng thư viện.

::: check chk:fla-maps
1. Vì sao kiểu `LinMap K V W` nêu tên trường `K`? Hãy cho một nhóm là không gian vectơ trên hai trường khác nhau.
2. Trong `ext`, vì sao không cần giả thiết nào về các trường `map_add` và `map_smul`?
3. `σ` trong `V →ₗ[K] W` là gì, và `σ m` rút gọn về gì?
:::
