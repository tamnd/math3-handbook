---
title: Hệ thống cấp bậc đại số
source: content/F4-formal-mathematics/04-structures-and-classes/05-cls-hierarchy.md
source_hash: "304fb188"
translator: agent
reviewed_by: ""
---

A1 đã định nghĩa không gian vectơ và trường, mỗi cái là một tập với các phép toán và các tiên đề. Nhóm và vành cũng có những định nghĩa như vậy. Mathlib định nghĩa mỗi cấu trúc này là một lớp, và dựng các lớp lớn hơn từ các lớp nhỏ hơn bằng `extends`. Mục này đọc một vài lớp như vậy, và chỉ ra cách tạo một thể hiện cho một lớp.

## Đọc một lớp

Lệnh `#print` cho thấy một lớp: các cấu trúc cha, các trường và hàm tạo của nó. Một nửa nhóm là một kiểu với một phép nhân có tính kết hợp:

```lean
#print Semigroup
```

```text
class Semigroup.{u_2} (G : Type u_2) : Type u_2
number of parameters: 1
parents:
  Semigroup.toMul : Mul G
fields:
  Mul.mul : G → G → G
  Semigroup.mul_assoc : ∀ (a b c : G), a * b * c = a * (b * c)
constructor:
  Semigroup.mk.{u_2} {G : Type u_2} [toMul : Mul G] (mul_assoc : ∀ (a b c : G), a * b * c = a * (b * c)) : Semigroup G
field notation resolution order:
  Semigroup, Mul
```

Cấu trúc cha `Mul G` giữ phép toán, và `Semigroup` thêm một tiên đề. Phép chiếu `Semigroup.toMul` là một thể hiện, nên mỗi nửa nhóm cho một phép nhân thông qua tìm kiếm thể hiện. Một vị nhóm có các cấu trúc cha `One`, `Mul`, `Semigroup`, `MulOneClass` và `NPow`, và tám trường. Một nhóm mở rộng một vị nhóm bằng một phép nghịch đảo:

```lean
#check @Group.mk
```

```text
@Group.mk : {G : Type u_1} → [toDivInvMonoid : DivInvMonoid G] → (∀ (a : G), a⁻¹ * a = 1) → Group G
```

Để tạo một nhóm, bạn đưa một `DivInvMonoid`, tức là một vị nhóm với một phép nghịch đảo và một phép chia, và một tiên đề: nghịch đảo là một nghịch đảo trái. Lớp `Field` có 54 trường, từ `Zero.zero` tới các tiên đề của phép ép kiểu từ các số hữu tỉ. Không ai đưa 54 trường bằng tay. Các lớp lớn hơn được tạo từ các thể hiện nhỏ hơn, và hầu hết các trường có một giá trị mặc định.

::: definition def:cls-algebraic-hierarchy (Hệ thống cấp bậc đại số) {lean="none: a family of classes of Mathlib, not one declaration"}
**Hệ thống cấp bậc đại số** của Mathlib là họ các lớp của đại số, như `Monoid`, `Group`, `Ring`, `Field` và `Module`. Mỗi lớp mở rộng các lớp khác, và mỗi phép chiếu tới một cấu trúc cha là một thể hiện. Do đó một thể hiện của một lớp cho các thể hiện của mỗi lớp nằm trên nó.
:::

Hệ thống cấp bậc là một đồ thị, không phải một cây. Một vành mở rộng một nửa vành và một nhóm cộng, và một trường mở rộng một vành giao hoán và một vành chia. @fig:cls-opening đã cho thấy một phần của nó, và các hình thoi của Mục 4.4 đến từ những chỗ hai con đường gặp nhau.

## Tạo một nhóm

Hàm tạo của `Group` đòi nhiều hơn các tiên đề của A1, vì nó đòi một phép chia và các lũy thừa. Mathlib có các hàm tạo một thể hiện từ một danh sách ngắn các tiên đề. `Group.ofLeftAxioms` nhận một phép nhân, một phép nghịch đảo và một phần tử đơn vị, với ba tiên đề:

```lean
#check @Group.ofLeftAxioms
```

```text
@Group.ofLeftAxioms : {G : Type u_1} →
  [inst : Mul G] →
    [inst_1 : Inv G] →
      [inst_2 : One G] →
        (∀ (a b c : G), a * b * c = a * (b * c)) → (∀ (a : G), 1 * a = a) → (∀ (a : G), a⁻¹ * a = 1) → Group G
```

Các tiên đề này chỉ đặt phần tử đơn vị và nghịch đảo ở bên trái. Các luật $a \cdot 1 = a$ và $a \cdot a^{-1} = 1$ suy ra từ chúng, và `Group.ofLeftAxioms` chứa chứng minh đó. Nhờ nó, một vị nhóm trở thành một nhóm khi mỗi phần tử có một nghịch đảo trái.

::: proposition prop:cls-group-from-monoid (Một vị nhóm có nghịch đảo trái là một nhóm) {lean="none: a definition of the text, F4.groupOfMonoid"}
Cho $G$ là một vị nhóm, và $i : G \to G$ là một hàm với $i(a) \cdot a = 1$ với mỗi $a$. Khi đó $G$ cùng phép nghịch đảo $i$ là một nhóm.
:::

::: proof
```lean
namespace F4
@[instance_reducible]
def groupOfMonoid {G : Type} [Monoid G] (inv : G → G) (h : ∀ a : G, inv a * a = 1) : Group G :=
  letI : Inv G := ⟨inv⟩
  Group.ofLeftAxioms mul_assoc one_mul h
end F4
```

Dòng `letI` làm cho `inv` thành thể hiện của `Inv G` trong phần còn lại của hạng thức, để `a⁻¹` trong kiểu của tiên đề thứ ba có nghĩa là `inv a`. Các tiên đề là `mul_assoc` và `one_mul` của vị nhóm, và giả thiết `h`.
:::

Thuộc tính `@[instance_reducible]` báo cho Lean rằng nó có thể mở định nghĩa trong lúc tìm kiếm thể hiện, như khi nó mở một thể hiện. Không có thuộc tính này, Lean cảnh báo rằng một định nghĩa có kiểu lớp là nửa khả giản (semireducible). Một định nghĩa như `groupOfMonoid` tự nó không phải là một thể hiện, nên bạn dùng nó với `letI` hoặc trong một khai báo `instance`. @exr:cls-zmod5 tạo một nhóm năm phần tử theo cách này, với mỗi tiên đề được chứng minh bằng `decide`.

## Không gian vectơ

A1 đã định nghĩa một không gian vectơ là một tập $V$ với một phép cộng, một phép nhân vô hướng và tám tiên đề (@def:vector-space), rồi cho các vô hướng lấy từ một trường bất kỳ (@def:field). Mathlib không có lớp `VectorSpace`. Nó có `Module R M`, cho một nửa vành `R` và một vị nhóm cộng giao hoán `M`:

```lean
#print Module
```

```text
class Module.{u, v} (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] : Type (max u v)
number of parameters: 4
parents:
  Module.toDistribMulAction : DistribMulAction R M
fields:
  SMul.smul : R → M → M
  SemigroupAction.mul_smul : ∀ (x y : R) (b : M), (x * y) • b = x • y • b
  MulAction.one_smul : ∀ (b : M), 1 • b = b
  DistribMulAction.smul_zero : ∀ (a : R), a • 0 = 0
  DistribMulAction.smul_add : ∀ (a : R) (x y : M), a • (x + y) = a • x + a • y
  Module.add_smul : ∀ (r s : R) (x : M), (r + s) • x = r • x + s • x
  Module.zero_smul : ∀ (x : M), 0 • x = 0
constructor:
  Module.mk.{u, v} {R : Type u} {M : Type v} [Semiring R] [AddCommMonoid M] [toDistribMulAction : DistribMulAction R M]
    (add_smul : ∀ (r s : R) (x : M), (r + s) • x = r • x + s • x) (zero_smul : ∀ (x : M), 0 • x = 0) : Module R M
field notation resolution order:
  Module, DistribMulAction, MulAction, SemigroupAction, SMul
```

Lớp này không đòi một trường hay một nhóm. Cùng một lớp cho các môđun trên một vành, như các nhóm abel xem như môđun trên `ℤ`, và các không gian vectơ. Một không gian vectơ trên một trường `K` được viết là `[Field K] [AddCommGroup V] [Module K V]`: ba đối số thể hiện thay cho một định nghĩa.

::: proposition prop:cls-module-is-vector-space (Một môđun trên một trường là một không gian vectơ) {lean="none: eight lemmas of Mathlib, not one declaration"}
Cho $K$ là một trường, $V$ là một nhóm cộng giao hoán, và `Module K V` là một thể hiện. Khi đó $V$ với phép nhân vô hướng `•` thỏa mãn tám tiên đề của @def:vector-space, với các vô hướng trong $K$ như trong @sec:other-fields.
:::

::: proof
Mỗi tiên đề là một bổ đề của Mathlib, mà tìm kiếm thể hiện áp dụng cho `V`:

```lean
section
variable {K V : Type} [Field K] [AddCommGroup V] [Module K V]
example (u v : V) : u + v = v + u := add_comm u v
example (u v w : V) : u + v + w = u + (v + w) := add_assoc u v w
example (v : V) : v + 0 = v := add_zero v
example (v : V) : v + -v = 0 := add_neg_cancel v
example (v : V) : (1 : K) • v = v := one_smul K v
example (a b : K) (v : V) : (a * b) • v = a • b • v := mul_smul a b v
example (a : K) (u v : V) : a • (u + v) = a • u + a • v := smul_add a u v
example (a b : K) (v : V) : (a + b) • v = a • v + b • v := add_smul a b v
end
```

Bốn tiên đề đầu đến từ `AddCommGroup V`, và bốn tiên đề cuối từ `Module K V`.
:::

Bổ đề `add_comm` được phát biểu cho mỗi magma cộng giao hoán, và `smul_add` cho mỗi kiểu có một tác động vô hướng phân phối. Tìm kiếm thể hiện tìm ra con đường từ `AddCommGroup V` lên tới các lớp nhỏ này. Một bổ đề được chứng minh một lần cho lớp nhỏ nhất mà nó cần sẽ áp dụng được cho mỗi lớp nằm dưới lớp đó. Đây là lý do cho nhiều lớp nhỏ của hệ thống cấp bậc.

::: check chk:cls-hierarchy
1. Bạn phải đưa những trường nào cho `Group.mk`?
2. Vì sao Mathlib có `Module` mà không có lớp cho không gian vectơ?
3. Bổ đề `add_comm` cần một `AddCommMagma`. Lean tìm một cái như vậy cho một không gian vectơ `V` như thế nào?
:::
