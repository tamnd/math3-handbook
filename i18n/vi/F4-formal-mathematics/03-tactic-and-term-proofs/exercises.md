---
title: Bài tập
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/exercises.md
source_hash: "8d473f57"
translator: agent
reviewed_by: ""
---

::: exercise exr:tac-ten-facts {level=1 lean=true}
Hãy chứng minh mỗi sự kiện của F1, Chương 1 hai lần: một lần trong chế độ tactic, và một lần dưới dạng hạng thức không có `by`.

```lean
example (p q : Prop) (hp : p) (hq : q) : q ∧ p := sorry
example (p q : Prop) (h : p ∧ q) : p := sorry
example (p q : Prop) (hp : p) : p ∨ q := sorry
example (p q : Prop) (h : p ∨ q) : q ∨ p := sorry
example (p q r : Prop) (h : p → q) (h' : q → r) : p → r := sorry
example (p q : Prop) (h : p → q) (hnq : ¬q) : ¬p := sorry
example (p : Prop) (hp : p) : ¬¬p := sorry
example (p q : Prop) : p ∧ q ↔ q ∧ p := sorry
example (P : ℕ → Prop) (h : ∀ n, P n) : P 5 := sorry
example (P Q : ℕ → Prop) (h : ∃ n, P n ∧ Q n) : ∃ n, Q n := sorry
```
:::

::: exercise exr:tac-read-state {level=1}
Đây là một trạng thái tactic.

```text
case succ
k : ℕ
ih : 2 ∣ k * (k + 1)
⊢ 2 ∣ (k + 1) * (k + 1 + 1)
```

(a) Tactic nào đã tạo ra mục tiêu này, và mệnh đề ban đầu là gì? (b) Kiểu của `ih` là gì, và vì sao nó có mặt ở đó? (c) Có bao nhiêu mục tiêu? (d) `exact ih` làm gì ở đây?
:::

::: exercise exr:tac-intro-apply {level=1 lean=true}
Hãy chứng minh mỗi mệnh đề chỉ bằng `intro`, `apply` và `exact`. Rồi in hạng thức bằng `#print`, và ghép mỗi phần của nó với một tactic.

```lean
theorem F4.ex_s (p q r : Prop) : (p → q → r) → (p → q) → p → r := sorry
theorem F4.ex_all (P Q : ℕ → Prop) (h : ∀ n, P n → Q n) (hP : ∀ n, P n) : ∀ n, Q n := sorry
theorem F4.ex_neg (p q : Prop) (h : p → ¬q) : q → ¬p := sorry
```
:::

::: exercise exr:tac-rcases {level=1 lean=true}
Hãy chứng minh mỗi mệnh đề bằng một `obtain` và vài tactic nữa.

```lean
example (P Q : ℕ → Prop) (h : ∃ x, P x ∧ Q x) : ∃ x, Q x ∧ P x := sorry
example (p q r : Prop) (h : (p ∧ q) ∨ (p ∧ r)) : p := sorry
example (h : ∃ n : ℕ, 0 < n ∧ n < 1) : False := sorry
```
:::

::: exercise exr:tac-show-term {level=2 lean=true}
Hãy đặt `show_term` trước mỗi khối tactic, và đọc hạng thức nó in ra. Với mỗi khối, hãy nói phần nào của hạng thức do tactic nào viết.

```lean
example (p q : Prop) (h : p ∧ q) : q ∧ p := by
  obtain ⟨hp, hq⟩ := h
  exact ⟨hq, hp⟩
example (p q : Prop) (hq : q) : p → q := by
  intro _
  exact hq
example (p q : Prop) (h : p ∨ q) (hp : ¬p) : q := by
  rcases h with h1 | h2
  · exact absurd h1 hp
  · exact h2
example (n : ℕ) : n + 0 = n := by
  rfl
example (a b : ℕ) (h : a = b) : b = a := by
  rw [h]
```
:::

::: exercise exr:tac-calc {level=2 lean=true}
Hãy chứng minh mỗi bất đẳng thức bằng một chuỗi `calc`. Cho mỗi bước một chứng minh riêng.

```lean
example (a b : ℝ) : (a + b) ^ 2 ≤ 2 * (a ^ 2 + b ^ 2) := sorry
example (a b : ℝ) (ha : 0 ≤ a) (h : a ≤ b) : a ^ 3 ≤ b ^ 3 := sorry
```
:::

::: exercise exr:tac-ext {level=2 lean=true}
Hãy chứng minh mệnh đề của F1, Chương 5 rằng nghịch ảnh của một giao là giao của các nghịch ảnh. Hãy bắt đầu bằng `ext x`, và dùng `constructor` và `rintro`.

```lean
example (f : ℕ → ℕ) (A B : Set ℕ) : f ⁻¹' (A ∩ B) = f ⁻¹' A ∩ f ⁻¹' B := sorry
```
:::

::: exercise exr:tac-rw-term {level=2 lean=true}
Hãy chứng minh mệnh đề dưới đây bằng một hạng thức dùng `Eq.mpr` và `congrArg`, không dùng tactic nào. Rồi chứng minh nó bằng `rw [h]`, và so sánh hạng thức của bạn với hạng thức mà `show_term` in ra.

```lean
example (a b : ℕ) (h : a = b) : a * 2 = b * 2 := sorry
```
:::

::: exercise exr:tac-structure {level=2 lean=true}
Chứng minh dưới đây đúng, nhưng cấu trúc của nó không hiện ra. Hãy viết lại nó với các dấu chấm tập trung. Rồi viết nó dưới dạng một hạng thức với `match`.

```lean
example (p q r : Prop) (h : p ∧ (q ∨ r)) : (p ∧ q) ∨ (p ∧ r) := by
  obtain ⟨hp, hq | hr⟩ := h
  left
  exact ⟨hp, hq⟩
  right
  exact ⟨hp, hr⟩
```
:::

::: exercise exr:tac-term-or-tactic {level=2 lean=true}
Hãy viết chứng minh thứ nhất trong chế độ tactic và chứng minh thứ hai dưới dạng hạng thức. Với mỗi chứng minh, dạng nào rõ hơn, và vì sao?

```lean
example (p q r : Prop) : (p ∧ q → r) → p → q → r :=
  fun h hp hq => h ⟨hp, hq⟩
example (P : ℕ → Prop) (h : ∀ n, P n → P (n + 1)) (h0 : P 0) : P 2 := by
  apply h
  apply h
  exact h0
```
:::

::: exercise exr:tac-push-neg {level=3 lean=true}
Hãy chứng minh bằng `by_contra` và `push Not`: một số thực $x$ không vượt quá $y + \varepsilon$ với mọi $\varepsilon > 0$ thì không vượt quá $y$. Hãy viết chứng minh trên giấy trước, như trong F1.

```lean
example (x y : ℝ) (h : ∀ ε > 0, x ≤ y + ε) : x ≤ y := sorry
```
:::

::: exercise exr:tac-odd-sum {level=3 lean=true}
Hãy chứng minh công thức của F1, Chương 7 cho tổng $n$ số lẻ đầu tiên, bằng quy nạp. Hãy vẽ cây các mục tiêu của chứng minh của bạn, như trong @fig:tac-goal-tree.

```lean
theorem F4.odd_sum (n : ℕ) : ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := sorry
```
:::

::: exercise exr:tac-bernoulli {level=3 lean=true}
Hãy chứng minh bất đẳng thức Bernoulli $1 + nx \le (1 + x)^n$ với $x \ge -1$ bằng quy nạp theo $n$. Hãy viết bước quy nạp như một chuỗi `calc`.

```lean
theorem F4.bernoulli (x : ℝ) (hx : -1 ≤ x) (n : ℕ) : 1 + n * x ≤ (1 + x) ^ n := sorry
```
:::

::: exercise exr:tac-axioms {level=3 lean=true}
Hãy chạy `#print axioms` trên năm định lý này của Lean và Mathlib. Với mỗi định lý, hãy nói nó dùng những tiên đề nào, và đưa ra lý do vì sao một chứng minh của nó cần hoặc không cần chúng.

```lean
#print axioms Nat.mul_comm
#print axioms Finset.sum_range_succ
#print axioms Nat.exists_infinite_primes
#print axioms funext
#print axioms Set.ext
```
:::

::: exercise exr:tac-diaconescu {level=4 lean=true source=diaconescu1975}
Hãy chứng minh luật bài trung từ các tiên đề của Lean, theo lập luận của Diaconescu. Cho `U x` là `x = True ∨ p` và `V x` là `x = False ∨ p`, với `x : Prop`. Cả hai đều đúng với một `x` nào đó, nên `Classical.choose` chọn được một `u` với `U u` và một `v` với `V v`. (a) Hãy chứng minh `u ≠ v ∨ p` từ hai sự kiện đó. (b) Hãy chứng minh rằng `p` cho `U = V` nhờ `funext` và `propext`, và do đó `u = v`. (c) Hãy kết luận `p ∨ ¬p`. Hãy kiểm tra bằng `#print axioms` rằng chứng minh của bạn dùng ba tiên đề.

```lean
theorem F4.em' (p : Prop) : p ∨ ¬p := sorry
```
:::

::: exercise exr:tac-native-decide {level=4 lean=true source=demoura2021}
Hãy chứng minh `Nat.Prime 1000003` bằng `native_decide` và bằng `norm_num`, và so sánh đầu ra của `#print axioms` cho hai chứng minh. Rồi thử `decide`. Hãy giải thích `decide` gặp trục trặc gì, và vì sao nhân kiểm tra không tự kiểm tra được chứng minh bằng `native_decide`. Bạn phải tin vào cái gì để chấp nhận chứng minh bằng `native_decide`?
:::

::: exercise exr:tac-goal-engine {level=2 compute=true}
Bộ máy của `examples/F4/goals` có các tactic `Intro`, `Apply`, `Split` và `Exact`. Hãy thêm một tactic `Assumption` đóng mục tiêu đầu tiên bằng một giả thiết có kiểu là đích, và thất bại khi không có giả thiết nào như vậy. Hãy dùng nó để chứng minh $(p \times q) \to p \to p$, và kiểm tra hạng thức bằng `stlc.Check`. Vì sao bộ máy không cần một chứng minh rằng `Assumption` đúng?
:::
