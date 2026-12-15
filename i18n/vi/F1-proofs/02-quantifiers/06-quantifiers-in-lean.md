---
title: Lượng từ trong Lean
source: content/F1-proofs/02-quantifiers/06-quantifiers-in-lean.md
source_hash: "5a6e390a"
translator: agent
reviewed_by: ""
---

Ở @sec:lean, một chứng minh của $p \wedge q$ là một cặp, và một chứng minh của $p \Rightarrow q$ là một cỗ máy biến một chứng minh của $p$ thành một chứng minh của $q$. Các lượng từ theo cùng ý tưởng đó. Một chứng minh của “với mọi” là một cỗ máy nhận một đối tượng và trả về một chứng minh về đối tượng đó. Một chứng minh của “tồn tại” là một cặp gồm một phần tử chứng và một chứng minh về phần tử chứng đó. Mục này cho thấy cả hai trong các dòng Lean ngắn. Như trước, các dòng này là để đọc. Bạn có thể gõ chúng vào trình soạn thảo trên web để thấy Lean chấp nhận chúng.

## Với mọi là một hàm

Trong Lean, $\forall n \in \mathbb{N}, \; P(n)$ được viết là `∀ n : ℕ, P n`. Lean viết `P n` với một dấu cách thay cho $P(n)$, và dấu hai chấm cho biết chữ đó nhận giá trị ở đâu. Bạn gõ `∀` bằng `\forall` và `ℕ` bằng `\N`. Sau đây là một mệnh đề cùng chứng minh của nó:

```lean
example : ∀ n : ℕ, n + 0 = n := fun n => rfl
```

Chứng minh `fun n => rfl` là một hàm. Cho một số tự nhiên `n`, nó trả về `rfl`, một chứng minh của `n + 0 = n` bằng cách tính. Đây là cách chứng minh ở @sec:for-all-there-exists cho một mệnh đề có “với mọi”: lấy một `n` tùy ý, và chứng minh khẳng định cho nó. Trong Lean, đối tượng tùy ý là đầu vào của hàm. @fig:quant-lean-forall vẽ một chứng minh `h` của `∀ n, P n` như một cỗ máy gửi mỗi số tới một chứng minh.

::: figure fig:quant-lean-forall {fig=f1-lean-forall width=0.75}
Một chứng minh `h` của $\forall n, \; P\,n$ là một hàm: nó gửi mỗi số tự nhiên $n$ tới một chứng minh của $P\,n$. Một chứng minh của $\exists n, \; n \cdot n = 49$ là một cặp gồm một phần tử chứng, 7, và một chứng minh rằng phần tử chứng đó thỏa mãn.
:::

Để dùng một chứng minh của “với mọi”, hãy áp dụng nó cho một đối tượng, như bạn áp dụng một hàm cho một số. Nếu `h` chứng minh `∀ n : ℕ, 0 < n + 1`, thì `h 5` chứng minh `0 < 5 + 1`:

```lean
example (h : ∀ n : ℕ, 0 < n + 1) : 0 < 5 + 1 := h 5
```

## Tồn tại là một cặp

Một chứng minh của `∃ n : ℕ, P n` là một cặp trong dấu ngoặc nhọn: trước là phần tử chứng, sau là một chứng minh rằng phần tử chứng có tính chất đó.

```lean
example : ∃ n : ℕ, n * n = 49 := ⟨7, rfl⟩
```

Phần tử chứng là 7, và `rfl` chứng minh `7 * 7 = 49` bằng cách tính. Để dùng một chứng minh `h` của “tồn tại”, hãy tách cặp đó ra. Dòng `let ⟨n, hn⟩ := h` đặt tên `n` cho phần tử chứng và tên `hn` cho chứng minh của nó. Bạn không biết gì về `n` ngoài điều mà `hn` nói. Sau đây là @prop:exists-forall-implies-forall-exists trong Lean, cho một vị từ `P` có hai chữ trên hai miền bất kỳ `α` và `β`:

```lean
theorem exists_forall_imp {α β : Type} (P : α → β → Prop)
    (h : ∃ y, ∀ x, P x y) : ∀ x, ∃ y, P x y :=
  let ⟨y, hy⟩ := h
  fun x => ⟨y, hy x⟩
```

Hãy đọc nó như chứng minh bằng lời. Từ `h`, ta lấy được phần tử chứng `y` và một chứng minh `hy` của `∀ x, P x y`. Bây giờ ta phải chứng minh `∀ x, ∃ y, P x y`, nên ta đưa ra một hàm của `x`. Với mỗi `x`, hàm trả về cặp gồm phần tử chứng `y` và chứng minh `hy x` của `P x y`. Phần tử chứng `y` là như nhau với mọi `x`. Đó là tấm thẻ vạn năng ở phần mở đầu.

Trò chơi ở @ex:quant-game-integers cũng là một dòng ngắn. Quy tắc của Người chứng minh, đáp lại bằng $-x$, là hàm trong chứng minh, và `by ring` kiểm tra phép tính đại số $x + (-x) = 0$:

```lean
example : ∀ x : ℤ, ∃ y : ℤ, x + y = 0 := fun x => ⟨-x, by ring⟩
```

## Phủ định và push Not

Mathlib có quy tắc đổi lượng từ của @sec:negating-quantifiers dưới các tên `not_forall` và `not_exists`:

```lean
example (P : ℕ → Prop) : (¬ ∀ n, P n) ↔ ∃ n, ¬ P n := not_forall

example (P : ℕ → Prop) : (¬ ∃ n, P n) ↔ ∀ n, ¬ P n := not_exists
```

Với các mệnh đề dài hơn, Mathlib có một tactic, `push Not`, đẩy mỗi `¬` vào trong xa hết mức có thể, với quy tắc đổi lượng từ ở mỗi lượng từ. Các phiên bản cũ hơn của Mathlib gọi tactic này là `push_neg`. Một tactic là một lệnh thay đổi mục tiêu, tức là mệnh đề còn lại cần chứng minh. Từ `by` mở đầu một danh sách các tactic. Sau đây là một chứng minh rằng không phải mọi số tự nhiên đều nhỏ hơn 5:

```lean
example : ¬ ∀ n : ℕ, n < 5 := by
  push Not
  exact ⟨5, le_refl 5⟩
```

Sau `push Not`, mục tiêu là `∃ n, 5 ≤ n`. Dòng `exact` đưa ra cặp: phần tử chứng 5 và chứng minh `le_refl 5` của `5 ≤ 5`. Tương tự, trò chơi thứ hai ở @ex:quant-game-integers trở thành một chứng minh rằng không có số nguyên $y$ nào sao cho $x + y = 0$ với mỗi $x$:

```lean
example : ¬ ∃ y : ℤ, ∀ x : ℤ, x + y = 0 := by
  push Not
  intro y
  exact ⟨1 - y, by omega⟩
```

Sau `push Not`, mục tiêu là `∀ y, ∃ x, x + y ≠ 0`. Tactic `intro y` lấy một `y` tùy ý. Sau đó `exact` đưa ra câu trả lời $x = 1 - y$ của Người hoài nghi, và `omega`, một tactic cho số học tuyến tính trên các số nguyên, kiểm tra $(1 - y) + y \ne 0$. Chương 3 nói thêm về các tactic.

## Đúng một

Lean viết $\exists! \, x$ là `∃! x`. Một chứng minh gồm một phần tử chứng, một chứng minh rằng nó thỏa mãn, và một hàm biến mỗi nghiệm khác thành một chứng minh rằng nghiệm đó bằng phần tử chứng:

```lean
example : ∃! x : ℕ, x + 2 = 5 := ⟨3, rfl, fun y hy => by omega⟩
```

Ba phần này khớp với @def:unique-existence: phần tử chứng 3, chứng minh `rfl` của `3 + 2 = 5`, và với mỗi `y` có `hy : y + 2 = 5`, một chứng minh của `y = 3` bằng `omega`.

::: check chk:quant-lean
1. Hãy viết mệnh đề `∀ x : ℤ, ∃ y : ℤ, y > x` bằng các ký hiệu của sách này. Nó có đúng không?
2. Phần tử chứng trong `⟨4, rfl⟩ : ∃ n : ℕ, n + n = 8` là gì?
3. Sau `push Not`, mục tiêu của `¬ ∃ n : ℕ, ∀ m : ℕ, m ≤ n` là gì?
:::
