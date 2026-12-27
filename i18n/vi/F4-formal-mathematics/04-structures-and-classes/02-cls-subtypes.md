---
title: Kiểu con và dữ liệu đóng gói
source: content/F4-formal-mathematics/04-structures-and-classes/02-cls-subtypes.md
source_hash: "0ae22318"
translator: agent
reviewed_by: ""
---

Một cấu trúc có thể chứa một giá trị và một chứng minh về giá trị đó. Trường hợp này phổ biến đến mức Lean có một ký hiệu riêng cho nó, kiểu con. Mathlib dùng cùng ý tưởng đó ở quy mô lớn hơn: một ánh xạ tuyến tính là một cấu trúc chứa một hàm và các chứng minh rằng hàm đó tuyến tính.

## Kiểu con

Với một kiểu `α` và một vị từ `p : α → Prop`, kiểu `{x : α // p x}` có các giá trị là các cặp gồm một `x : α` và một chứng minh của `p x`.

::: definition def:cls-subtype (Kiểu con)
**Kiểu con** `{x : α // p x}` là cấu trúc `Subtype p`, với hai trường: `val : α` và `property : p val`. Một giá trị được viết là `⟨a, h⟩`, trong đó `h : p a`.
:::

::: lean def:cls-subtype
:::

```lean
#check ({n : ℕ // n.Prime})
def F4.seven : {n : ℕ // n.Prime} := ⟨7, by norm_num⟩
#check F4.seven.val
#check F4.seven.property
#eval F4.seven.val
```

```text
{ n // Nat.Prime n } : Type
↑F4.seven : ℕ
F4.seven.property : Nat.Prime ↑F4.seven
7
```

Lean hiển thị `F4.seven.val` dưới dạng `↑F4.seven`. Mũi tên là một phép ép kiểu: ở chỗ cần một số tự nhiên, Lean đặt `val` quanh một giá trị của kiểu con, và mũi tên đi lên đánh dấu chỗ đó (Mục 4.6). Một kiểu con không phải là một tập con. Một tập con `{n | n.Prime}` là một vị từ trên `ℕ`, một hạng thức có kiểu `Set ℕ`, và các phần tử của nó là các số tự nhiên. Kiểu con là một kiểu mới, và các phần tử của nó là các cặp. Mathlib dùng cả hai, và biến một tập thành một kiểu khi cần: với `S : Set α`, kiểu `↥S` là `{x : α // x ∈ S}`.

Một số kiểu của Mathlib là kiểu con. Các số tự nhiên dương là một ví dụ:

```lean
#print PNat
```

```text
def PNat : Type :=
{ n // 0 < n }
```

Một hàm trên một kiểu con phải trả về một chứng minh cùng với giá trị của nó. Tổng của hai số chẵn là số chẵn, và chứng minh đi vào kết quả:

```lean
def F4.addEven (m n : {k : ℕ // Even k}) : {k : ℕ // Even k} :=
  ⟨m.val + n.val, m.property.add n.property⟩
#eval (F4.addEven ⟨4, by decide⟩ ⟨6, by decide⟩).val
```

```text
10
```

## Đóng gói và không đóng gói

Một ánh xạ tuyến tính từ $V$ tới $W$ là một hàm có hai tính chất. Mathlib có thể phát biểu điều này theo hai cách. Ở dạng không đóng gói, ánh xạ là một hàm `f : V → W`, và một giả thiết riêng `hf : IsLinearMap ℝ f` chứa hai tính chất. Ở dạng đóng gói, ánh xạ là một giá trị của cấu trúc `V →ₗ[ℝ] W`, chứa hàm và hai chứng minh.

::: definition def:cls-bundled (Đóng gói và không đóng gói) {lean="none: a design of definitions, not a declaration"}
Một khái niệm được **đóng gói** khi một cấu trúc chứa dữ liệu và các chứng minh của các tính chất của nó, và không đóng gói khi dữ liệu là một giá trị thông thường còn các tính chất là các giả thiết riêng.
:::

```lean
#print LinearMap
```

```text
structure LinearMap.{u_14, u_15, u_16, u_17} {R : Type u_14} {S : Type u_15} [Semiring R] [Semiring S] (σ : R →+* S)
  (M : Type u_16) (M₂ : Type u_17) [AddCommMonoid M] [AddCommMonoid M₂] [Module R M] [Module S M₂] :
  Type (max u_16 u_17)
number of parameters: 11
parents:
  LinearMap.toAddHom : M →ₙ+ M₂
  LinearMap.toMulActionHom : M →ₑ[⇑σ] M₂
fields:
  AddHom.toFun : M → M₂
  AddHom.map_add' : ∀ (x y : M), self.toFun (x + y) = self.toFun x + self.toFun y
  MulActionHom.map_smul' : ∀ (m : R) (x : M), self.toFun (m • x) = σ m • self.toFun x
constructor:
  LinearMap.mk.{u_14, u_15, u_16, u_17} {R : Type u_14} {S : Type u_15} [Semiring R] [Semiring S] {σ : R →+* S}
    {M : Type u_16} {M₂ : Type u_17} [AddCommMonoid M] [AddCommMonoid M₂] [Module R M] [Module S M₂]
    (toAddHom : M →ₙ+ M₂) (map_smul' : ∀ (m : R) (x : M), toAddHom.toFun (m • x) = σ m • toAddHom.toFun x) : M →ₛₗ[σ] M₂
field notation resolution order:
  LinearMap, AddHom, MulActionHom
```

Cấu trúc này tổng quát hơn những gì A1 cần. Nó có một ánh xạ vành `σ` từ các vô hướng của `M` tới các vô hướng của `M₂`, và `V →ₗ[ℝ] W` là trường hợp `σ` là ánh xạ đồng nhất của `ℝ`. Ba trường là những gì A1 đòi hỏi ở một ánh xạ tuyến tính: một hàm, và hai quy tắc. @fig:cls-bundled đặt hai dạng cạnh nhau.

::: figure fig:cls-bundled {fig=f4-cls-bundled width=0.95}
Một ánh xạ tuyến tính ở hai dạng. Khi không đóng gói, một hàm và một giả thiết về nó là hai giá trị riêng. Khi đóng gói, một giá trị của `V →ₗ[ℝ] W` chứa hàm và hai chứng minh, và Lean ép kiểu nó thành một hàm khi bạn áp dụng nó.
:::

Mathlib đóng gói các ánh xạ mà nó thường hợp thành: ánh xạ tuyến tính, ánh xạ vành, ánh xạ liên tục và các đẳng cấu giữa chúng. Khi đó `f.comp g` và `f + g` lại là các ánh xạ đóng gói, với các chứng minh được làm một lần trong thư viện. Một bổ đề nhận `f : V →ₗ[ℝ] W` cần một đối số, trong khi dạng không đóng gói cần hai. Cái giá phải trả là mỗi loại ánh xạ mới cần một cấu trúc mới, và các bổ đề phải chuyển qua lại giữa chúng. Các tính chất không liên quan tới phép hợp thành, như `Continuous f` hay `Injective f`, vẫn không đóng gói. @exr:cls-bundled so sánh hai dạng trên một tổng các ánh xạ tuyến tính.

::: check chk:cls-subtypes
1. Kiểu của `F4.seven` và kiểu của `F4.seven.val` là gì?
2. `{n : ℕ // n.Prime}` có phải là một hạng thức của `Set ℕ` không? Nó khác `{n : ℕ | n.Prime}` ở chỗ nào?
3. Vì sao `F4.addEven` không thể chỉ trả về `m.val + n.val`?
:::
