---
title: Ép kiểu
source: content/F4-formal-mathematics/04-structures-and-classes/06-cls-coercions.md
source_hash: "50879ee0"
translator: agent
reviewed_by: ""
---

Trên giấy, một số tự nhiên là một số thực, và $\mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R} \subseteq \mathbb{C}$. Trong Lean đây là năm kiểu, và không hạng thức nào có hai trong số đó. Số tự nhiên `3 : ℕ` và số thực `3 : ℝ` là hai hạng thức khác nhau. Khi một hạng thức của một kiểu được dùng ở chỗ cần một kiểu khác, Lean chèn vào một hàm giữa hai kiểu. Mục này cho thấy các hàm đó, và các tactic di chuyển chúng trong một phát biểu.

## Mũi tên

```lean
#check fun (n : ℕ) => (n : ℝ)
set_option pp.coercions false in
#check fun (n : ℕ) => (n : ℝ)
#check @Nat.cast
```

```text
fun n => ↑n : ℕ → ℝ
fun n => n.cast : ℕ → ℝ
@Nat.cast : {R : Type u_1} → [NatCast R] → ℕ → R
```

Chú thích kiểu `(n : ℝ)` đòi một số thực. Hạng thức `n` là một số tự nhiên, nên Lean chèn `Nat.cast`, và in nó thành một mũi tên hướng lên `↑n`. Với `pp.coercions false` Lean cho thấy hàm đó. `Nat.cast` là phép chiếu của lớp `NatCast R`, nên mỗi kiểu có một thể hiện của `NatCast` có phép ép kiểu riêng từ `ℕ`.

::: definition def:cls-coercion (Ép kiểu) {lean="none: a step of the elaborator, not a declaration"}
Một phép **ép kiểu** từ một kiểu $\alpha$ sang một kiểu $\beta$ là một hàm $\alpha \to \beta$ mà Lean tự chèn vào khi một hạng thức kiểu $\alpha$ được dùng ở chỗ cần một hạng thức kiểu $\beta$. Lean tìm nó bằng tìm kiếm thể hiện, trong các lớp như `Coe α β` và `NatCast β`, và hiển thị nó là `↑`.
:::

Các số của Mathlib tạo thành một chuỗi các phép ép kiểu như vậy. Với `pp.coercions false`, Lean gọi tên từng phép:

```lean
set_option pp.coercions false in
#check fun (n : ℕ) => (n : ℤ)
set_option pp.coercions false in
#check fun (z : ℤ) => (z : ℚ)
set_option pp.coercions false in
#check fun (q : ℚ) => (q : ℝ)
set_option pp.coercions false in
#check fun (x : ℝ) => (x : ℂ)
#check fun (n : ℕ) => ((n : ℤ) : ℚ)
```

```text
fun n => n.cast : ℕ → ℤ
fun z => z.cast : ℤ → ℚ
fun q => q.cast : ℚ → ℝ
fun x => Complex.ofReal x : ℝ → ℂ
fun n => ↑↑n : ℕ → ℚ
```

Ba phép đầu là `Nat.cast`, `Int.cast` và `Rat.cast`, các phép chiếu của các lớp `NatCast`, `IntCast` và `RatCast`. Dòng cuối có hai mũi tên: một số tự nhiên đi tới `ℤ` rồi tới `ℚ`. Cũng có một phép ép kiểu trực tiếp từ `ℕ` sang `ℚ`, và @fig:cls-coercion-arrows cho thấy hai cách khớp nhau.

::: figure fig:cls-coercion-arrows {fig=f4-cls-coercion-arrows width=1.0}
Các phép ép kiểu giữa các kiểu số của Mathlib, với hàm mà Lean chèn vào trên mỗi mũi tên. Mũi tên cong phía trên là phép ép kiểu trực tiếp từ `ℕ` sang `ℚ`, và mũi tên phía dưới là phép ép kiểu trực tiếp từ `ℤ` sang `ℝ`. Bổ đề `Int.cast_natCast` nói rằng phép thứ nhất bằng con đường qua `ℤ`, và `Rat.cast_intCast` nói rằng phép thứ hai bằng con đường qua `ℚ`.
:::

```lean
#check @Int.cast_natCast
#check @Rat.cast_intCast
example (n : ℕ) : ((n : ℤ) : ℝ) = n := Int.cast_natCast n
```

```text
@Int.cast_natCast : ∀ {R : Type u_1} [inst : AddGroupWithOne R] (n : ℕ), ↑↑n = ↑n
@Rat.cast_intCast : ∀ {α : Type u_1} [inst : DivisionRing α] (n : ℤ), ↑↑n = ↑n
```

Đây là các phương trình, không phải định nghĩa, nên một chứng minh phải dùng chúng. Trên giấy bạn không bao giờ thấy bước này, vì $\mathbb{N} \subseteq \mathbb{Z}$ làm cho hai vế là cùng một số.

Lớp tổng quát là `Coe`, và lớp `CoeFun` làm cho một hạng thức hoạt động như một hàm:

```lean
#check @Coe
#check @CoeFun
```

```text
Coe : semiOutParam (Sort u_1) → Sort u_2 → Sort (max (max 1 u_1) u_2)
CoeFun : (α : Sort u_1) → outParam (α → Sort u_2) → Sort (max (max 1 u_1) u_2)
```

Một ánh xạ tuyến tính `f : ℝ →ₗ[ℝ] ℝ` là một cấu trúc, như Mục 4.2 đã chỉ ra, nhưng bạn viết `f 3` như với một hàm. Lean chèn phép ép kiểu `DFunLike.coe`, lấy hàm ra khỏi cấu trúc:

```lean
set_option pp.coercions false in
#check fun (f : ℝ →ₗ[ℝ] ℝ) => f 3
```

```text
fun f => DFunLike.coe f (OfNat.ofNat 3) : (ℝ →ₗ[ℝ] ℝ) → ℝ
```

Cùng cơ chế đó biến một kiểu con thành kiểu cơ sở của nó: với `x : {n : ℕ // Even n}`, hạng thức `(x : ℕ)` là `x.val`.

## Phép ép kiểu và các phép toán

Một phát biểu về số tự nhiên thường cần số thực trong chứng minh, để chia hoặc để lấy căn. Khi đó mỗi phép toán của phát biểu phải đi qua phép ép kiểu. Phép cộng thì đi qua được:

::: proposition prop:cls-cast-add (Phép ép kiểu bảo toàn phép cộng) {lean="none: Mathlib's Nat.cast_add"}
Cho $R$ là một kiểu với một phép cộng, một phần tử không và một phần tử đơn vị, tạo thành một vị nhóm cộng có đơn vị. Với mọi số tự nhiên $m$ và $n$, $\uparrow(m + n) = \uparrow m + \uparrow n$ trong $R$.
:::

::: proof
Phép ép kiểu được định nghĩa bằng đệ quy: $\uparrow 0 = 0$ và $\uparrow(n + 1) = \uparrow n + 1$. Quy nạp theo $n$. Với $n = 0$, cả hai vế đều là $\uparrow m$, vì $\uparrow 0 = 0$ và $0$ là phần tử đơn vị phải của phép cộng. Ở bước quy nạp, $\uparrow(m + (n + 1)) = \uparrow((m + n) + 1) = \uparrow(m + n) + 1 = \uparrow m + \uparrow n + 1 = \uparrow m + \uparrow(n + 1)$, với giả thiết quy nạp ở bước thứ ba và tính kết hợp ở bước cuối.
:::

Mathlib phát biểu điều này là `Nat.cast_add`:

```lean
#check @Nat.cast_add
example (m n : ℕ) : ((m + n : ℕ) : ℝ) = m + n := Nat.cast_add m n
```

```text
@Nat.cast_add : ∀ {R : Type u_1} [inst : AddMonoidWithOne R] (m n : ℕ), ↑(m + n) = ↑m + ↑n
```

Có những bổ đề như vậy cho phép nhân, lũy thừa, thứ tự và các phép ép kiểu khác. Bạn hiếm khi gọi tên chúng. Tactic `push_cast` dùng tất cả chúng để đẩy các phép ép kiểu vào trong, về phía các biến. Tactic `norm_cast` đẩy chúng ra ngoài và đóng mục tiêu nếu có thể, còn `exact_mod_cast h` đóng một mục tiêu là `h` sai khác các phép ép kiểu.

```lean
example (m n : ℕ) : ((m + n : ℕ) : ℝ) = m + n := by push_cast; ring
example (a b : ℕ) : ((a * b : ℕ) : ℝ) = (a : ℝ) * b := by norm_cast
example (m n : ℕ) (h : (m : ℝ) < n) : m < n := by exact_mod_cast h
```

Ví dụ thứ ba là trường hợp thường gặp: một sự kiện chứng minh trong `ℝ` được đưa về `ℕ`. Phép ép kiểu một số tự nhiên bảo toàn thứ tự và là đơn ánh, nên `exact_mod_cast` có thể bỏ nó khỏi cả hai vế.

## Phép trừ

Có một phép toán không đi qua phép ép kiểu. Trên `ℕ`, phép trừ dừng ở không, nên `5 - 7 = 0`:

```lean
#eval ((5 - 7 : ℕ) : ℤ)
#eval (5 - 7 : ℤ)
```

```text
0
-2
```

Phép ép kiểu của `b - a` là `↑b - ↑a` chỉ khi `a ≤ b`. `push_cast` dùng sự kiện này khi bạn đưa cho nó giả thiết:

```lean
example (a b : ℕ) (h : a ≤ b) : ((b - a : ℕ) : ℝ) = b - a := by push_cast [h]; ring
```

Không có giả thiết, phép ép kiểu không di chuyển, vì phát biểu có thể sai. Với $n = 0$, vế trái dưới đây là $-1$ còn vế phải là $0$:

```text
example (n : ℕ) : (n - 1 : ℤ) = ((n - 1 : ℕ) : ℤ) := by
  push_cast
```

```text
error: unsolved goals
n : ℕ
⊢ ↑n - 1 = ↑(n - 1)
```

Mục tiêu còn lại là chính phát biểu, với phép ép kiểu của `n` đã được di chuyển và phép ép kiểu của `n - 1` giữ nguyên. Khi một mục tiêu có phép ép kiểu không đóng được, hãy tìm trước hết một phép trừ hoặc một phép chia các số tự nhiên.

::: check chk:cls-coercions
1. Lean chèn hàm nào vào `((n : ℤ) : ℚ)` với `n : ℕ`?
2. Vì sao `f 3` dùng được cho một ánh xạ tuyến tính `f`, vốn là một cấu trúc?
3. Với `a b : ℕ`, khi nào `((b - a : ℕ) : ℝ) = b - a` đúng?
:::
