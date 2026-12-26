---
title: Thương
source: content/F4-formal-mathematics/08-sets-functions-quotients/06-sfq-quotients.md
source_hash: "be9609ec"
translator: agent
reviewed_by: ""
---

F1, Mục 6.5 đã xây dựng tập thương $A/{\sim}$ của một quan hệ tương đương (@def:quotient-set), mà các phần tử của nó là các lớp. Một hàm trên nó xác định tốt khi nó cho cùng một giá trị trên các phần tử tương đương (@prop:well-defined-quotient-map). Trong Lean, một lớp không phải là một tập các phần tử. Thương là một kiểu mới, do nhân kiểm tra cung cấp cùng bốn hằng. Mục này giới thiệu chúng, và dùng chúng để xây dựng các số nguyên modulo $n$ và các số hữu tỉ.

## Setoid và kiểu thương

::: definition def:sfq-setoid (Setoid) {lean="none: the class Setoid of Lean core"}
Một **setoid** trên một kiểu `α` là một hạng thức `s : Setoid α`. Nó giữ một quan hệ `s.r : α → α → Prop` và một chứng minh `s.iseqv` rằng đó là một quan hệ tương đương. Với `a b : α`, ký hiệu `a ≈ b` có nghĩa là `s.r a b`.
:::

::: definition def:sfq-quotient-type (Kiểu thương) {lean="none: the constants Quot and Quotient of Lean core"}
Với một setoid `s` trên `α`, **kiểu thương** `Quotient s` là một kiểu kèm một ánh xạ `Quotient.mk s : α → Quotient s`. Với `a b : α`, quy tắc `Quotient.sound` cho `Quotient.mk s a = Quotient.mk s b` từ `a ≈ b`.
:::

Hạng thức `Quotient.mk s a` đóng vai lớp $[a]$ của F1, và nó cũng được viết là `⟦a⟧`. Quy tắc `Quotient.sound` nói rằng các phần tử tương đương cho các lớp bằng nhau. Chiều đảo của nó, `Quotient.exact`, cũng đúng: từ `⟦a⟧ = ⟦b⟧` nó cho `a ≈ b`. Bên dưới các định nghĩa, `Quotient s` là `Quot s.r`, và kiểu `Quot` là một trong các thành phần nguyên thủy của nhân kiểm tra:

```lean
#print Quot
#check @Quot.mk
#check @Quot.ind
#print Quot.lift
#check @Quot.sound
```

```text
Quotient primitive Quot.{u} : {α : Sort u} → (α → α → Prop) → Sort u
@Quot.mk : {α : Sort u_1} → (r : α → α → Prop) → α → Quot r
@Quot.ind : ∀ {α : Sort u_1} {r : α → α → Prop} {β : Quot r → Prop}, (∀ (a : α), β (Quot.mk r a)) → ∀ (q : Quot r), β q
Quotient primitive Quot.lift.{u, v} : {α : Sort u} →
  {r : α → α → Prop} → {β : Sort v} → (f : α → β) → (∀ (a b : α), r a b → f a = f b) → Quot r → β
@Quot.sound : ∀ {α : Sort u_1} {r : α → α → Prop} {a b : α}, r a b → Quot.mk r a = Quot.mk r b
```

Bốn hằng đầu tiên là các hằng có một quy tắc tính toán, và Lean thêm chúng vào cùng với các kiểu thương. Hằng thứ năm, `Quot.sound`, là một tiên đề: nó là một trong ba tiên đề của Mục 3.7 (@def:tac-standard-axioms). `Quot.ind` nói rằng mỗi hạng thức của thương là một lớp `Quot.mk r a`, nên một tính chất của mọi lớp suy ra từ một tính chất của mọi phần tử.

## Hàm trên một thương

::: definition def:sfq-quotient-lift (Phép nâng qua thương) {lean="none: the constant Quotient.lift of Lean core"}
Cho `s` là một setoid trên `α`, cho `f : α → β`, và cho `h` chứng minh `∀ a b, a ≈ b → f a = f b`. **Phép nâng qua thương** `Quotient.lift f h : Quotient s → β` là ánh xạ với `Quotient.lift f h ⟦a⟧ = f a` với mọi `a`.
:::

Chứng minh `h` là điều kiện để `f` xác định tốt trên các lớp. Lean đòi nó trước khi cho ánh xạ, nên một hàm trên một thương mà không xác định tốt thì hoàn toàn không viết ra được. @fig:sfq-quotient-lift cho thấy tam giác các ánh xạ.

::: figure fig:sfq-quotient-lift {fig=f4-sfq-quotient-lift width=1.0}
Một hàm trên một thương. Kiểu `α` được chia thành ba lớp của setoid `s`, và `Quotient.mk` gửi mỗi phần tử tới lớp của nó. Ánh xạ `f` là hằng trên mỗi lớp. Phép nâng gửi mỗi lớp tới giá trị chung, và tam giác giao hoán: `Quotient.mk` rồi tới phép nâng chính là `f`.
:::

::: theorem thm:sfq-lift (Tính chất phổ dụng của thương)
Cho `f : α → β` là hằng trên các lớp của `s`. Khi đó có đúng một `g : Quotient s → β` với `g ⟦a⟧ = f a` với mọi `a : α`.
:::

::: proof
Sự tồn tại: `g = Quotient.lift f h`, và `g ⟦a⟧ = f a` đúng theo quy tắc tính toán của phép nâng. Tính duy nhất: cho `g` có tính chất đó. Theo tính ngoại diên của hàm, chỉ cần chỉ ra rằng `g q` và phép nâng trùng nhau tại mỗi `q`, và theo `Quot.ind`, chỉ cần chỉ ra điều đó tại mỗi `⟦a⟧`. Ở đó cả hai đều là `f a`. ∎
:::

::: lean thm:sfq-lift
:::

Chứng minh tính duy nhất trong Lean dài ba dòng:

```lean
theorem F4.lift_unique {α β : Type} (s : Setoid α) (f : α → β)
    (h : ∀ a b, a ≈ b → f a = f b) (g : Quotient s → β)
    (hg : ∀ a, g (Quotient.mk s a) = f a) : g = Quotient.lift f h := by
  funext q
  induction q using Quotient.ind with
  | _ a => exact hg a
```

`#print axioms F4.lift_unique` báo `[Quot.sound]`. Tiên đề này đến từ `funext`, như Mục 8.7 giải thích.

## Các số nguyên modulo n

Đây là @ex:rel-integers-mod-n của F1 trong Lean. Quan hệ là sự bằng nhau của các số dư, tức là quan hệ đồng dư theo @prop:pc-same-remainder:

```lean
def F4.modRel (n : ℤ) : Setoid ℤ where
  r a b := a % n = b % n
  iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h1 h2 => h1.trans h2⟩

def F4.Mod (n : ℤ) : Type := Quotient (F4.modRel n)

def F4.Mod.mk (n : ℤ) (a : ℤ) : F4.Mod n := Quotient.mk (F4.modRel n) a
```

Chứng minh `iseqv` cho tính phản xạ, tính đối xứng và tính bắc cầu, mỗi tính chất từ cùng tính chất đó của `=`. @fig:sfq-zmod vẽ các lớp với $n = 5$.

::: figure fig:sfq-zmod {fig=f4-sfq-zmod width=0.6}
Các số nguyên từ $-5$ tới $9$ trên một đường xoắn ốc quay một vòng sau mỗi năm số. Các số trên một tia có cùng số dư modulo 5, nên mỗi tia là một lớp của `F4.modRel 5`. Lớp `⟦2⟧` chứa $-3$, $2$ và $7$.
:::

Số đối của một lớp là lớp của số đối. Để nâng `fun a => F4.Mod.mk n (-a)`, hãy chứng minh rằng các số đồng dư có các số đối đồng dư:

```lean
def F4.Mod.neg {n : ℤ} : F4.Mod n → F4.Mod n :=
  Quotient.lift (fun a => F4.Mod.mk n (-a)) (by
    intro a b h
    apply Quotient.sound
    exact Int.ModEq.neg h)

example : F4.Mod.neg (F4.Mod.mk 5 2) = F4.Mod.mk 5 3 := Quotient.sound rfl
example (n a : ℤ) : F4.Mod.neg (F4.Mod.mk n a) = F4.Mod.mk n (-a) := rfl
```

Sau `apply Quotient.sound`, mục tiêu là `-a ≈ -b`, tức là `-a % n = -b % n`. Theo định nghĩa của `Int.ModEq`, đây là `Int.ModEq n (-a) (-b)`, nên bổ đề `Int.ModEq.neg` đóng nó lại. Ví dụ thứ nhất cần `Quotient.sound`, vì `⟦-2⟧` và `⟦3⟧` bằng nhau chỉ nhờ quan hệ. Ví dụ thứ hai đúng bằng `rfl`: phép nâng tính toán được trên một lớp. Với một hàm của hai lớp, chẳng hạn phép cộng, Lean có `Quotient.lift₂`, và @exr:sfq-mod-add yêu cầu dùng nó.

Không phải mọi hàm đều xác định tốt. Ánh xạ `fun a => a` trên `ℤ` không phải là hằng trên các lớp, và chứng minh mà `Quotient.lift` cần sẽ là một chứng minh của `a % n = b % n → a = b`, một phát biểu sai. Đây là tình huống của @ex:rel-not-well-defined của F1. Một ánh xạ chọn một phần tử của mỗi lớp phải chọn cùng một phần tử cho mọi thành viên của lớp đó. Số dư `fun a => a % n` làm được điều này, và nó nâng được.

Mathlib không định nghĩa các số nguyên modulo $n$ theo cách này. Nó định nghĩa `ZMod n` theo từng trường hợp:

```lean
#print ZMod
```

```text
def ZMod : ℕ → Type :=
fun x =>
  match x with
  | 0 => ℤ
  | n.succ => Fin (n + 1)
```

Vậy `ZMod 5` là `Fin 5` với phép toán số học modulo 5, và nó tính toán được: `#eval (3 : ZMod 5) + 4` in ra `2`. Phép dựng bằng thương và kiểu `ZMod n` được nối với nhau bằng một tương đương: Mathlib có `Int.quotientZMultiplesNatEquivZMod`, đồng nhất thương của `ℤ` theo các bội của $n$ với `ZMod n`. Ánh xạ từ thương của ta tới `ZMod n` cũng là một phép nâng:

```lean
def F4.Mod.toZMod (n : ℕ) : F4.Mod n → ZMod n :=
  Quotient.lift (fun a => (a : ZMod n)) (by
    intro a b h
    exact (ZMod.intCast_eq_intCast_iff' a b n).2 h)
```

## Các số hữu tỉ

F1 đã xây dựng các số hữu tỉ dưới dạng các lớp của các cặp (@def:rat-pair). Trong Lean, một cặp có mục thứ hai khác không là một cấu trúc, và quan hệ là tích chéo:

```lean
structure F4.Frac where
  num : ℤ
  den : ℤ
  den_ne : den ≠ 0

def F4.fracRel : Setoid F4.Frac where
  r p q := p.num * q.den = q.num * p.den
  iseqv := by
    refine ⟨fun p => rfl, fun h => h.symm, ?_⟩
    intro p q r h1 h2
    have hq := q.den_ne
    have : (p.num * r.den) * q.den = (r.num * p.den) * q.den := by
      linear_combination r.den * h1 + p.den * h2
    exact mul_right_cancel₀ hq this

def F4.Q : Type := Quotient F4.fracRel
```

Chứng minh tính bắc cầu là chứng minh của F1: nhân, kết hợp, và giản ước `q.den` khác không bằng `mul_right_cancel₀`. Bước “kết hợp” là một lệnh `linear_combination` (Mục 7.3). @fig:sfq-rationals cho thấy các lớp dưới dạng các đường thẳng.

::: figure fig:sfq-rationals {fig=f4-sfq-rationals width=0.6}
Các cặp `⟨a, b, _⟩` của `F4.Frac`, được vẽ tại các điểm $(b, a)$. Hai cặp có quan hệ `F4.fracRel` khi các điểm của chúng nằm trên một đường thẳng qua gốc tọa độ, nên mỗi đường thẳng là một lớp của `F4.Q`. Các đường thẳng của $1/2$, $2$ và $-1$ được vẽ ra. Không cặp nào nằm trên trục đứng nét đứt, vì `den_ne` loại trừ $b = 0$.
:::

Giá trị của một phân số như một số hữu tỉ của Mathlib là xác định tốt, và chứng minh khử các mẫu số:

```lean
def F4.Q.toRat : F4.Q → ℚ :=
  Quotient.lift (fun p => (p.num : ℚ) / p.den) (by
    intro p q h
    have h' : p.num * q.den = q.num * p.den := h
    have hp : (p.den : ℚ) ≠ 0 := by exact_mod_cast p.den_ne
    have hq : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne
    rw [div_eq_div_iff hp hq]
    exact_mod_cast h')
```

Tử số thì không xác định tốt. Các cặp $(1, 2)$ và $(2, 4)$ có quan hệ với nhau, nhưng tử số của chúng khác nhau:

```lean
example : ¬ ∀ p q : F4.Frac, F4.fracRel.r p q → p.num = q.num := by
  intro h
  have := h ⟨1, 2, by norm_num⟩ ⟨2, 4, by norm_num⟩
    (by show (1 : ℤ) * 4 = 2 * 2; norm_num)
  norm_num at this
```

Kiểu `ℚ` của Mathlib không phải là thương này. Nó là một cấu trúc giữ một phân số ở dạng tối giản, với mẫu số dương, nên mỗi số hữu tỉ có đúng một cách biểu diễn (@prop:nq-lowest-terms của F1). Sự bằng nhau trên một kiểu như vậy là sự bằng nhau của các trường, điều mà một chương trình kiểm tra được. Thương là công cụ đúng cho một chứng minh rằng một phép dựng tồn tại, còn một dạng chuẩn tắc thường tốt hơn cho việc tính toán.

## Đa tập

Mục 8.4 đã in ra định nghĩa của `Multiset α` là `Quotient (List.isSetoid α)`: quan hệ là `List.Perm`, “là một hoán vị của”. Vậy một hàm trên các đa tập là một hàm trên các danh sách không phụ thuộc vào thứ tự. Tổng là một hàm như vậy:

```lean
def F4.msum : Multiset ℕ → ℕ :=
  Quotient.lift (fun l : List ℕ => l.sum) (by
    intro l₁ l₂ h
    exact List.Perm.sum_eq h)

example : F4.msum ([3, 1, 4] : Multiset ℕ) = 8 := rfl
example : ([3, 1, 4] : Multiset ℕ) = [4, 3, 1] := by decide
```

Chứng minh `List.Perm.sum_eq` nói rằng một hoán vị không làm thay đổi tổng. Ví dụ thứ nhất tính được bằng `rfl`, vì phép nâng tính toán được trên một lớp. Ví dụ thứ hai quyết định được, vì Mathlib quyết định được hai danh sách có là hoán vị của nhau hay không.

::: check chk:sfq-quotients
1. `Quotient.sound` và `Quotient.exact` khác nhau ở chỗ nào?
2. Vì sao `Quotient.lift (fun a => a)` không cho ánh xạ `F4.Mod 5 → ℤ` nào? Ánh xạ `ℤ → ℤ` nào nâng được và gửi mỗi lớp tới một trong các phần tử của nó?
3. Mẫu số `fun p : F4.Frac => p.den` có xác định tốt trên `F4.Q` không? Hãy nêu lý do.
:::
