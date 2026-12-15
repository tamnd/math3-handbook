---
title: Lời giải
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/solutions.md
source_hash: "6a4688ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tac-state
1. Hai: `?left : p` và `?right : q`, các đối số của `And.intro ?left ?right`. Mỗi biến meta có ngữ cảnh `p q : Prop`, `hp : p`, `hq : q`, và Lean hiển thị chúng dưới dạng `case left` và `case right`.
2. Một lỗi. `exact` tác động lên mục tiêu chính, tức `p`, còn `hq` có kiểu `q`. Lean không tìm một mục tiêu khác mà `hq` khớp.
3. Mệnh đề là `∀ (p q : Prop), p → q → p ∧ q`, và hạng thức chứng minh là một hàm của `p`, `q`, `hp` và `hq`. Ngữ cảnh của một mục tiêu liệt kê mọi tên mà hạng thức được dùng tại chỗ đó, với kiểu bất kỳ, nên các biến có kiểu `Prop` cũng có trong đó.
:::

::: answer chk:tac-basic
1. Hai mục tiêu, `p` và `q`, theo thứ tự này: `apply h` viết `h ?m₁ ?m₂`.
2. Không gì cả. `use 3` để lại mục tiêu `3 + 2 = 5`, rồi thử `rfl`, phép này đóng mục tiêu đó, vì `3 + 2` tính ra `5`.
3. `obtain ⟨hp, hq⟩ | hr := h`. Dấu gạch đứng tách `∨`, và các dấu ngoặc tách `∧` trong trường hợp bên trái.
:::

::: answer chk:tac-terms
1. `fun h => Or.inl h.1`.
2. Với kiểu được chờ đợi `∃ n : ℕ, n > 3`, nó là `Exists.intro x hx`, trong đó `hx : x > 3`: một chứng minh. Với `{n : ℕ // n > 3}`, nó là `Subtype.mk x hx`: một số tự nhiên cùng một chứng minh rằng số đó lớn hơn $3$, một hạng thức của một kiểu trong `Type`.
3. Từ kiểu được chờ đợi. Lean tinh chế các dấu ngoặc theo `∃ z, x < z ∧ z < y`, với nhân chứng `(x + y) / 2`. Vậy phần thứ hai phải có kiểu `x < (x + y) / 2 ∧ (x + y) / 2 < y`, và khối `by` thứ nhất nhận nửa bên trái của nó.
:::

::: answer chk:tac-translate
1. Không đi đâu cả. `assumption` đã thử các giả thiết và tìm được `hp` cho mục tiêu thứ nhất và `hq` cho mục tiêu thứ hai. Chỉ những giả thiết nó tìm được mới đi vào hạng thức.
2. Một lần tìm kiếm tốn thời gian, và Lean tìm lại mỗi lần nó kiểm tra tệp. Gợi ý cũng nêu tên bổ đề, nên người đọc thấy lý do của bước đó. Và một phiên bản sau của Mathlib có thể khiến việc tìm kiếm ra một bổ đề khác, hoặc không ra gì.
3. Các mục tiêu `p` và `r`, theo thứ tự này. Các dấu ngoặc thay cho `⟨?_, ⟨hq, ?_⟩⟩`.
:::

::: answer chk:tac-rewrite
1. Motive là `fun _a => f _a = f (2 * a)`, và mục tiêu mới là `f (2 * a) = f (2 * a)`, mà `rfl` đóng lại.
2. `rw [h]` tìm vế trái `x` trong mục tiêu, và mục tiêu không có `x`, nên phép viết lại thất bại với một lỗi. `rw [← h]` viết lại `y` thành `x`, và mục tiêu trở thành `x + 1 = 3`.
3. `a < d`. Một bước `<` giữa các bước `=` và `≤` làm cả chuỗi thành một `<`.
:::

::: answer chk:tac-structure
1. Với `have`, sự kiện đến trước và việc dùng nó đến sau:

```lean
example (n : ℕ) (h : 3 ≤ n) : 9 ≤ n ^ 2 := by
  have h' : 3 * 3 ≤ n * n := Nat.mul_le_mul h h
  rw [sq]
  exact h'
```

2. `constructor <;> assumption` chạy `assumption` trên mỗi mục tiêu mà `constructor` tạo ra. Trong `constructor; assumption`, dấu `;` chỉ ngăn cách hai tactic, như một dòng mới, nên `assumption` tác động lên mục tiêu đầu tiên, và mục tiêu thứ hai còn mở.
3. `h : Even ((2 * k + 1) ^ 2)`. Mẫu `rfl` đã đặt `2 * k + 1` vào chỗ của `n` trong mọi giả thiết và trong mục tiêu.
:::

::: answer chk:tac-kernel
1. Tactic dựng nên một hạng thức, và nhân kiểm tra kiểm tra nó khi khai báo kết thúc. Phép kiểm tra thất bại, Lean báo lỗi tại khai báo, và định lý không đi vào môi trường. Cái giá của lỗi là một chứng minh thất bại, không phải một định lý sai.
2. Một hạng thức sai có thể có kiểu, nhưng là kiểu sai. Hạng thức của `Trust` là một chứng minh của $p \to q \to q$, không phải của $p \to q \to r$. Một phép kiểm tra chỉ hỏi hạng thức có kiểu hay không sẽ chấp nhận một chứng minh của một mệnh đề khác.
3. Không. `#print axioms` liệt kê các tiên đề của mọi bổ đề mà chứng minh dùng, và một bổ đề có thể dùng phép chọn ở chỗ có một chứng minh kiến thiết. `F4.prime_97` là một phép tính bằng `decide`, nhưng danh sách của nó có `Classical.choice`, đến từ các bổ đề của Mathlib về số nguyên tố. Danh sách cho biết chứng minh này dùng gì, không phải mọi chứng minh của mệnh đề phải dùng gì.
:::

## Bài tập

::: solution exr:tac-ten-facts
Trong chế độ tactic:

```lean
example (p q : Prop) (hp : p) (hq : q) : q ∧ p := by
  constructor
  · exact hq
  · exact hp
example (p q : Prop) (h : p ∧ q) : p := by
  obtain ⟨hp, _⟩ := h
  exact hp
example (p q : Prop) (hp : p) : p ∨ q := by
  left
  exact hp
example (p q : Prop) (h : p ∨ q) : q ∨ p := by
  rcases h with hp | hq
  · right
    exact hp
  · left
    exact hq
example (p q r : Prop) (h : p → q) (h' : q → r) : p → r := by
  intro hp
  exact h' (h hp)
example (p q : Prop) (h : p → q) (hnq : ¬q) : ¬p := by
  intro hp
  exact hnq (h hp)
example (p : Prop) (hp : p) : ¬¬p := by
  intro hnp
  exact hnp hp
example (p q : Prop) : p ∧ q ↔ q ∧ p := by
  constructor
  · rintro ⟨hp, hq⟩
    exact ⟨hq, hp⟩
  · rintro ⟨hq, hp⟩
    exact ⟨hp, hq⟩
example (P : ℕ → Prop) (h : ∀ n, P n) : P 5 := by
  exact h 5
example (P Q : ℕ → Prop) (h : ∃ n, P n ∧ Q n) : ∃ n, Q n := by
  obtain ⟨n, _, hq⟩ := h
  exact ⟨n, hq⟩
```

Dưới dạng hạng thức:

```lean
example (p q : Prop) (hp : p) (hq : q) : q ∧ p := ⟨hq, hp⟩
example (p q : Prop) (h : p ∧ q) : p := h.1
example (p q : Prop) (hp : p) : p ∨ q := Or.inl hp
example (p q : Prop) (h : p ∨ q) : q ∨ p := h.elim Or.inr Or.inl
example (p q r : Prop) (h : p → q) (h' : q → r) : p → r := fun hp => h' (h hp)
example (p q : Prop) (h : p → q) (hnq : ¬q) : ¬p := fun hp => hnq (h hp)
example (p : Prop) (hp : p) : ¬¬p := fun hnp => hnp hp
example (p q : Prop) : p ∧ q ↔ q ∧ p :=
  ⟨fun ⟨hp, hq⟩ => ⟨hq, hp⟩, fun ⟨hq, hp⟩ => ⟨hp, hq⟩⟩
example (P : ℕ → Prop) (h : ∀ n, P n) : P 5 := h 5
example (P Q : ℕ → Prop) (h : ∃ n, P n ∧ Q n) : ∃ n, Q n :=
  let ⟨n, _, hq⟩ := h
  ⟨n, hq⟩
```

Hạng thức thứ tư dùng `Or.elim` với hai phép nhúng theo thứ tự ngược lại. Trong hạng thức cuối, `let` có mẫu thế vào chỗ của `obtain`.
:::

::: solution exr:tac-read-state
(a) Tactic `induction n with`, trong trường hợp `succ k ih`. Mệnh đề là `∀ n : ℕ, 2 ∣ n * (n + 1)`, và mục tiêu là mệnh đề cho `k + 1`. (b) Kiểu của `ih` là mệnh đề cho `k`. Đó là giả thiết quy nạp: bước của hàm đệ quy nguyên thủy nhận chứng minh cho `k` làm đối số. (c) Một mục tiêu, trường hợp `succ`. Trường hợp `zero` đã được đóng, hoặc nằm trong khối riêng của nó trong `induction n with`, và Lean chỉ hiển thị các mục tiêu của khối mà con trỏ đang ở trong. (d) Nó thất bại. Kiểu của `ih` nói về `k * (k + 1)`, còn mục tiêu nói về `(k + 1) * (k + 1 + 1)`, và hai kiểu không bằng nhau theo định nghĩa. Một chứng minh trước hết viết mục tiêu thành một tổng:

```lean
example (n : ℕ) : 2 ∣ n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    have h : (k + 1) * (k + 1 + 1) = k * (k + 1) + 2 * (k + 1) := by ring
    rw [h]
    exact dvd_add ih (dvd_mul_right 2 _)
```
:::

::: solution exr:tac-intro-apply
```lean
theorem F4.ex_s (p q r : Prop) : (p → q → r) → (p → q) → p → r := by
  intro hpqr hpq hp
  apply hpqr
  · exact hp
  · apply hpq
    exact hp
#print F4.ex_s
theorem F4.ex_all (P Q : ℕ → Prop) (h : ∀ n, P n → Q n) (hP : ∀ n, P n) : ∀ n, Q n := by
  intro n
  apply h
  exact hP n
#print F4.ex_all
theorem F4.ex_neg (p q : Prop) (h : p → ¬q) : q → ¬p := by
  intro hq hp
  apply h hp
  exact hq
#print F4.ex_neg
```

```text
theorem F4.ex_s : ∀ (p q r : Prop), (p → q → r) → (p → q) → p → r :=
fun p q r hpqr hpq hp => hpqr hp (hpq hp)
theorem F4.ex_all : ∀ (P Q : ℕ → Prop), (∀ (n : ℕ), P n → Q n) → (∀ (n : ℕ), P n) → ∀ (n : ℕ), Q n :=
fun P Q h hP n => h n (hP n)
theorem F4.ex_neg : ∀ (p q : Prop), (p → ¬q) → q → ¬p :=
fun p q h hq hp => h hp hq
```

Trong `F4.ex_s`, `intro` viết `fun hpqr hpq hp =>`, `apply hpqr` viết `hpqr ?_ ?_`, `exact` thứ nhất lấp lỗ thứ nhất bằng `hp`, và `apply hpq` cùng `exact` của nó lấp lỗ thứ hai bằng `hpq hp`. Trong `F4.ex_neg`, mục tiêu `¬p` là `p → False`, nên `intro` nhận cả `hp`, và `apply h hp` viết `h hp ?_`, với một lỗ có kiểu `q`.
:::

::: solution exr:tac-rcases
```lean
example (P Q : ℕ → Prop) (h : ∃ x, P x ∧ Q x) : ∃ x, Q x ∧ P x := by
  obtain ⟨x, hp, hq⟩ := h
  exact ⟨x, hq, hp⟩
example (p q r : Prop) (h : (p ∧ q) ∨ (p ∧ r)) : p := by
  obtain ⟨hp, _⟩ | ⟨hp, _⟩ := h
  · exact hp
  · exact hp
example (h : ∃ n : ℕ, 0 < n ∧ n < 1) : False := by
  obtain ⟨n, h0, h1⟩ := h
  omega
```

Trong chứng minh cuối, `omega` thấy rằng không có số tự nhiên $n$ nào có $0 < n$ và $n < 1$. Chương 7 cho biết nó làm việc này như thế nào.
:::

::: solution exr:tac-show-term
Lean in ra năm hạng thức này.

```text
Try this:
  [apply] exact And.casesOn h fun hp hq => ⟨hq, hp⟩
Try this:
  [apply] exact fun a => hq
Try this:
  [apply] exact Or.casesOn h (fun h1 => absurd h1 hp) fun h2 => h2
Try this:
  [apply] exact Eq.refl (n + 0)
Try this:
  [apply] exact Eq.mpr (id (congrArg (fun _a => b = _a) h)) (Eq.refl b)
```

(1) `obtain` viết `And.casesOn h fun hp hq =>`, và `exact` viết cặp. (2) `intro _` viết `fun a =>`, với một tên do Lean đặt, và `exact` viết `hq`. (3) `rcases` viết `Or.casesOn h` và hai hàm, và mỗi `exact` viết thân của một hàm. (4) `rfl` viết `Eq.refl (n + 0)`: nhân kiểm tra chấp nhận nó vì `n + 0` rút gọn về `n`. (5) `rw [h]` viết toàn bộ hạng thức. Motive là `fun _a => b = _a`, và sau phép viết lại, mục tiêu `b = b` được đóng bằng `Eq.refl b`.
:::

::: solution exr:tac-calc
```lean
example (a b : ℝ) : (a + b) ^ 2 ≤ 2 * (a ^ 2 + b ^ 2) := by
  calc (a + b) ^ 2 = 2 * (a ^ 2 + b ^ 2) - (a - b) ^ 2 := by ring
    _ ≤ 2 * (a ^ 2 + b ^ 2) := by
      have h := sq_nonneg (a - b)
      linarith
example (a b : ℝ) (ha : 0 ≤ a) (h : a ≤ b) : a ^ 3 ≤ b ^ 3 := by
  have hb : 0 ≤ b := ha.trans h
  calc a ^ 3 = a * a * a := by ring
    _ ≤ b * b * b := by gcongr
    _ = b ^ 3 := by ring
```

Trong chứng minh thứ hai, `gcongr` cần $0 \le b$ và $0 \le b \cdot b$ cho bước đó, vì tích của hai bất đẳng thức chỉ đúng với các thừa số không âm. Không có dòng `have hb`, nó để lại hai mục tiêu phụ này còn mở.
:::

::: solution exr:tac-ext
```lean
example (f : ℕ → ℕ) (A B : Set ℕ) : f ⁻¹' (A ∩ B) = f ⁻¹' A ∩ f ⁻¹' B := by
  ext x
  constructor
  · rintro ⟨ha, hb⟩
    exact ⟨ha, hb⟩
  · rintro ⟨ha, hb⟩
    exact ⟨ha, hb⟩
```

Sau `ext x`, mục tiêu là `x ∈ f ⁻¹' (A ∩ B) ↔ x ∈ f ⁻¹' A ∩ f ⁻¹' B`. Cả hai vế mở ra thành `f x ∈ A ∧ f x ∈ B`, nên hai chiều có cùng chứng minh. Chứng minh trên giấy của F1 có cùng hai chiều đó.
:::

::: solution exr:tac-rw-term
```lean
example (a b : ℕ) (h : a = b) : a * 2 = b * 2 :=
  Eq.mpr (congrArg (fun x => x * 2 = b * 2) h) rfl
example (a b : ℕ) (h : a = b) : a * 2 = b * 2 := by
  show_term rw [h]
```

```text
Try this:
  [apply] exact Eq.mpr (id (congrArg (fun _a => _a * 2 = b * 2) h)) (Eq.refl (b * 2))
```

Hai hạng thức có cùng motive, chỉ khác tên biến. Hạng thức của `rw` có thêm một `id`, và nó đóng mục tiêu `b * 2 = b * 2` bằng `Eq.refl (b * 2)` thay cho `rfl`.
:::

::: solution exr:tac-structure
```lean
example (p q r : Prop) (h : p ∧ (q ∨ r)) : (p ∧ q) ∨ (p ∧ r) := by
  obtain ⟨hp, hq | hr⟩ := h
  · left
    exact ⟨hp, hq⟩
  · right
    exact ⟨hp, hr⟩
example (p q r : Prop) (h : p ∧ (q ∨ r)) : (p ∧ q) ∨ (p ∧ r) :=
  match h with
  | ⟨hp, .inl hq⟩ => .inl ⟨hp, hq⟩
  | ⟨hp, .inr hr⟩ => .inr ⟨hp, hr⟩
```

Các dấu chấm cho thấy `obtain` đã tạo ra hai mục tiêu và mỗi trường hợp có một chứng minh hai dòng. `match` cho thấy cùng hai trường hợp đó dưới dạng mẫu.
:::

::: solution exr:tac-term-or-tactic
```lean
example (p q r : Prop) : (p ∧ q → r) → p → q → r := by
  intro h hp hq
  exact h ⟨hp, hq⟩
example (P : ℕ → Prop) (h : ∀ n, P n → P (n + 1)) (h0 : P 0) : P 2 :=
  h 1 (h 0 h0)
```

Hạng thức của mệnh đề thứ nhất ngắn hơn, và nó nói toàn bộ chứng minh trên một dòng: tạo cặp, và áp dụng `h` vào cặp đó. Hạng thức của mệnh đề thứ hai cũng ngắn, nhưng người đọc phải tìm ra các đối số `1` và `0`, mà `apply` đã tìm bằng phép hợp nhất. Với một chuỗi dài các bước như vậy, chứng minh bằng tactic dễ đọc hơn, vì mỗi bước cho thấy mục tiêu của nó.
:::

::: hint exr:tac-push-neg
Sau `push Not`, giả thiết là `y < x`. Hãy áp dụng `h` cho một nửa khoảng cách, $(x - y)/2$.
:::

::: solution exr:tac-push-neg
Trên giấy: giả sử $x > y$. Đặt $\varepsilon = (x - y)/2 > 0$. Khi đó $x \le y + (x - y)/2$, nên $x - y \le (x - y)/2$, và điều này sai khi $x - y > 0$.

```lean
example (x y : ℝ) (h : ∀ ε > 0, x ≤ y + ε) : x ≤ y := by
  by_contra hxy
  push Not at hxy
  have h1 := h ((x - y) / 2) (by linarith)
  linarith
```

`linarith` thứ nhất chứng minh $(x - y)/2 > 0$ từ `hxy`, và lần thứ hai tìm ra mâu thuẫn trong `hxy` và `h1`.
:::

::: solution exr:tac-odd-sum
```lean
theorem F4.odd_sum (n : ℕ) : ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

Cây có cùng hình dạng với @fig:tac-goal-tree. `induction` tạo ra hai mục tiêu. `simp` đóng trường hợp `zero`, nơi tổng là rỗng. Trong trường hợp `succ`, phép viết lại biến mục tiêu thành `k ^ 2 + (2 * k + 1) = (k + 1) ^ 2`, và `ring` đóng nó.
:::

::: hint exr:tac-bernoulli
Trong bước quy nạp, hãy nhân giả thiết quy nạp với $1 + x \ge 0$. Số hạng thêm vào $k x^2$ không âm.
:::

::: solution exr:tac-bernoulli
```lean
theorem F4.bernoulli (x : ℝ) (hx : -1 ≤ x) (n : ℕ) : 1 + n * x ≤ (1 + x) ^ n := by
  induction n with
  | zero => simp
  | succ k ih =>
    have h1 : 0 ≤ 1 + x := by linarith
    have h2 : 0 ≤ (k : ℝ) * x ^ 2 := by positivity
    calc 1 + ((k + 1 : ℕ) : ℝ) * x ≤ (1 + k * x) * (1 + x) := by
          push_cast
          nlinarith
      _ ≤ (1 + x) ^ k * (1 + x) := by gcongr
      _ = (1 + x) ^ (k + 1) := by ring
```

Bước thứ nhất là $1 + (k+1)x \le 1 + (k+1)x + kx^2 = (1 + kx)(1 + x)$. `push_cast` biến phép ép kiểu của `k + 1` thành `k + 1` trong `ℝ`, và `nlinarith` dùng `h2`. Bước thứ hai nhân `ih` với $1 + x$, và `gcongr` dùng `h1` cho mục tiêu phụ.
:::

::: solution exr:tac-axioms
```lean
#print axioms Nat.mul_comm
#print axioms Finset.sum_range_succ
#print axioms Nat.exists_infinite_primes
#print axioms funext
#print axioms Set.ext
```

```text
'Nat.mul_comm' does not depend on any axioms
'Finset.sum_range_succ' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.exists_infinite_primes' depends on axioms: [propext, Classical.choice, Quot.sound]
'funext' depends on axioms: [Quot.sound]
'Set.ext' depends on axioms: [propext, Quot.sound]
```

`Nat.mul_comm` là một chứng minh bằng quy nạp từ các định nghĩa, nên nó không cần tiên đề nào. `funext` là một định lý trong Lean, chứng minh từ `Quot.sound`: một hàm giống như lớp của nó theo quan hệ có giá trị bằng nhau. `Set.ext` dùng `funext` cho các vị từ, và `propext` để làm hai mệnh đề tương đương bằng nhau. Hai định lý còn lại dùng các bổ đề của Mathlib có dùng `Classical.choice` ở đâu đó. Mỗi định lý đều có một chứng minh không dùng phép chọn, nhưng `#print axioms` cho thấy chứng minh này dùng gì, như trong @chk:tac-kernel.
:::

::: hint exr:tac-diaconescu
Với (a), hãy tách cả `U u` lẫn `V v`. Nếu `u = True` và `v = False` thì `u ≠ v`. Trong mỗi trường hợp còn lại, `p` đúng. Với (b), sau `U = V`, hai hạng thức `Classical.choose` chỉ khác nhau ở một chứng minh, và hai chứng minh của cùng một mệnh đề thì bằng nhau.
:::

::: solution exr:tac-diaconescu
```lean
theorem F4.em' (p : Prop) : p ∨ ¬p := by
  let U (x : Prop) : Prop := x = True ∨ p
  let V (x : Prop) : Prop := x = False ∨ p
  have exU : ∃ x, U x := ⟨True, Or.inl rfl⟩
  have exV : ∃ x, V x := ⟨False, Or.inl rfl⟩
  have u_def : U (Classical.choose exU) := Classical.choose_spec exU
  have v_def : V (Classical.choose exV) := Classical.choose_spec exV
  have not_uv_or_p : Classical.choose exU ≠ Classical.choose exV ∨ p := by
    rcases u_def with hut | hp
    · rcases v_def with hvf | hp
      · left
        rw [hut, hvf]
        exact true_ne_false
      · exact Or.inr hp
    · exact Or.inr hp
  have p_implies_uv : p → Classical.choose exU = Classical.choose exV := by
    intro hp
    have hpred : U = V := by
      funext x
      exact propext ⟨fun _ => Or.inr hp, fun _ => Or.inr hp⟩
    have h₀ : ∀ eU eV, @Classical.choose _ U eU = @Classical.choose _ V eV := by
      rw [hpred]
      intros
      rfl
    exact h₀ _ _
  rcases not_uv_or_p with hne | hp
  · exact Or.inr (fun hp => hne (p_implies_uv hp))
  · exact Or.inl hp
#print axioms F4.em'
```

```text
'F4.em'' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Trong (b), `rw [hpred]` biến `U` thành `V` trong mệnh đề `h₀`, mệnh đề này nói về mọi chứng minh `eU` và `eV`. Sau đó, cả hai vế là `Classical.choose` của `V` với hai chứng minh của `∃ x, V x`, và `rfl` đóng mục tiêu nhờ đẳng thức định nghĩa giữa các chứng minh. Với (c): nếu `u ≠ v` thì `p` sai, vì `p` cho `u = v`. Chính chứng minh `Classical.em` của Lean cũng theo cùng kế hoạch này.
:::

::: solution exr:tac-native-decide
```lean
theorem F4.prime_nd : Nat.Prime 1000003 := by native_decide
theorem F4.prime_nn : Nat.Prime 1000003 := by norm_num
#print axioms F4.prime_nd
#print axioms F4.prime_nn
```

```text
'F4.prime_nd' depends on axioms: [propext, Classical.choice, Quot.sound, F4.prime_nd._native.native_decide.ax_1_1]
'F4.prime_nn' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Với `decide`, Lean dừng lại:

```text
error: maximum recursion depth has been reached
use `set_option maxRecDepth <num>` to increase limit
use `set_option diagnostics true` to get diagnostic information
```

`decide` yêu cầu nhân kiểm tra rút gọn phép thử tính nguyên tố về `true` theo các quy tắc đẳng thức định nghĩa của nó. Phép thử thử nhiều ước số lần lượt từng cái một. Mỗi bước đều chậm trên các hạng thức của nhân kiểm tra, và phép rút gọn vượt quá giới hạn đệ quy. `native_decide` biên dịch phép thử ra mã máy rồi chạy. Nhân kiểm tra không kiểm tra được lần chạy đó: nó chỉ thấy một tiên đề mới, ở đây là `F4.prime_nd._native.native_decide.ax_1_1`, nói rằng phép thử đã cho `true`. Để chấp nhận chứng minh, bạn phải tin trình biên dịch của Lean, mã mà nó gọi, và cái máy. `norm_num` dựng một chứng minh từ các bổ đề của Mathlib và các bước số học nhỏ, và nhân kiểm tra kiểm tra toàn bộ chứng minh đó. Vậy danh sách của nó chỉ có ba tiên đề thông thường.
:::

::: solution exr:tac-goal-engine
Tactic tìm trong các giả thiết từ cuối lên đầu, như `assumption` của Lean.

```go file=examples/F4/goals/goals.go region=assumption
// Assumption closes the first goal with a hypothesis whose type is the
// target. It searches the context from the last hypothesis to the first.
func (s *State) Assumption() error {
    g, err := s.first()
    if err != nil {
        return err
    }
    for i := len(g.Hyps) - 1; i >= 0; i-- {
        if stlc.Equal(g.Hyps[i].Type, g.Target) {
            s.fill[g.Hole] = stlc.Var(g.Hyps[i].Name)
            s.Goals = s.Goals[1:]
            return nil
        }
    }
    return fmt.Errorf("assumption: no hypothesis has type %s", g.Target)
}
```

```go file=examples/F4/goals/goals_test.go region=assumption-run
target := stlc.Arrow(stlc.Prod(p, q), stlc.Arrow(p, p))
s := Start(target)
s.Intro("h")
s.Intro("hp")
err := s.Assumption()
term, _ := s.Term()
a, _ := stlc.Check(stlc.Context{}, term)
fmt.Println(err, Show(term), stlc.Equal(a, target))
```

```text
<nil> fun h => fun hp => hp true
```

Bộ máy không cần một chứng minh rằng `Assumption` đúng, vì bước cuối kiểm tra hạng thức bằng `stlc.Check`. Nếu `Assumption` đặt một tên sai vào lỗ, phép kiểm tra sẽ thất bại hoặc cho một kiểu khác, như trong phép thử `trust` của @sec:tac-kernel.
:::
