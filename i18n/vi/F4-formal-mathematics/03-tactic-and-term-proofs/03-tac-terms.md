---
title: Chế độ hạng thức
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/03-tac-terms.md
source_hash: "0c67f273"
translator: agent
reviewed_by: ""
---

Một chứng minh bằng tactic dựng nên một hạng thức. Bạn cũng có thể tự viết hạng thức đó, không cần `by`. Với một chứng minh ngắn đi theo hình dạng của mệnh đề, hạng thức thường ngắn hơn các tactic, và nó nói cùng một điều. Mục này đưa ra các dạng hạng thức bạn dùng nhiều nhất trong chứng minh.

::: definition def:tac-term-proof (Chứng minh bằng hạng thức) {lean="none: a form of Lean source, not a declaration"}
Một **chứng minh bằng hạng thức** của một mệnh đề $B$ là một hạng thức có kiểu $B$, viết trực tiếp sau `:=` và không do một danh sách tactic tạo ra. Bên trong nó, một phần vẫn có thể được cho bởi một tactic, dưới dạng `by tac`.
:::

Ranh giới giữa hai dạng không rõ nét. Một chứng minh bằng hạng thức có thể chứa một khối `by` cho một phần, và một chứng minh bằng tactic có thể chứa một hạng thức sau `exact`. Các tên gọi cho biết chứng minh bắt đầu bằng gì: bằng một hạng thức, hay bằng `by`.

## Cặp và hàm

Chương 2 đã đưa ra các hạng thức cho các phép nối: một hàm cho $\to$ và $\forall$, một cặp cho $\wedge$ và $\exists$, một hàm tạo có nhãn cho $\vee$. Hai ký hiệu làm chúng ngắn lại. *Hàm tạo vô danh* `⟨a, b⟩` áp dụng hàm tạo duy nhất của kiểu được chờ đợi, dù tên nó là gì: `And.intro`, `Exists.intro`, `Iff.intro` hay hàm tạo của một cấu trúc. Lean đọc kiểu được chờ đợi để biết là hàm tạo nào. Một mẫu trong `fun` tách một cặp ngay lập tức.

```lean
example (p q : Prop) : p ∧ q → q ∧ p := fun ⟨hp, hq⟩ => ⟨hq, hp⟩
example (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

Ở dòng thứ nhất, đối số của hàm là một chứng minh của `p ∧ q`, và mẫu `⟨hp, hq⟩` đặt tên hai phần của nó. Ở dòng thứ hai, `h.1` và `h.2` là hai phép chiếu `And.left h` và `And.right h`. Cả hai chứng minh có cùng nội dung với chứng minh bằng tactic dùng `intro`, `obtain` và `constructor`, gói trong một dòng.

Hàm tạo vô danh lồng được vào nhau. Với $\exists x, P\,x \wedge Q\,x$, hạng thức `⟨w, hp, hq⟩` thay cho `⟨w, ⟨hp, hq⟩⟩`: các dấu ngoặc nhóm về bên phải, giống như mệnh đề.

## Chia trường hợp bằng match

Một chứng minh chia trường hợp trên $p \vee q$ là một `match` trên chứng minh. Mỗi dòng của `match` cho một hàm tạo của `Or` và hạng thức cho trường hợp đó.

```lean
example (p q : Prop) (h : p ∨ q) : q ∨ p :=
  match h with
  | .inl hp => .inr hp
  | .inr hq => .inl hq
```

Các tên `.inl` và `.inr` có một dấu chấm phía trước: Lean tìm chúng trong không gian tên của kiểu được chờ đợi, ở đây là `Or`. Cùng một `match` dùng được trên mọi kiểu quy nạp, với một dòng cho mỗi hàm tạo. Trên `ℕ`, các dòng là `| 0 => ...` và `| n + 1 => ...`, như trong các định nghĩa bằng đệ quy của @sec:typ-recursion.

## Viết lại bằng ▸

Từ `h : a = b` và một chứng minh của `P a`, hạng thức `h ▸ ha` là một chứng minh của `P b`. Hình tam giác viết lại kiểu của `ha` bằng phương trình, theo chiều làm cho các kiểu khớp nhau.

```lean
example (a b : ℕ) (P : ℕ → Prop) (h : a = b) (ha : P a) : P b := h ▸ ha
```

Hình tam giác là dạng hạng thức của `rw`. Mục 3.5 cho thấy bên dưới nó là gì: một lần dùng hàm khử của kiểu `Eq`.

## Các bước với have và show

Một hạng thức dài dễ đọc hơn khi nó được cắt thành các bước có tên. Hạng thức `have h : A := t; u` chứng minh `A` bằng `t`, rồi cho `u`, trong đó `h` là tên của chứng minh đó. Hạng thức `show B from u` nói ra kiểu `B` mà `u` phải có. Cả hai có thể đứng trên các dòng riêng:

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q :=
  have hqp : q ∧ p := ⟨hq, hp⟩
  show p ∧ q from ⟨hqp.2, hqp.1⟩
```

Đây là một chứng minh trên giấy, viết dưới dạng hạng thức: trước hết là một sự kiện, rồi đến mục tiêu, với lý do cho mỗi bước. Các tactic `have` và `show` của @sec:tac-basic làm cùng việc đó trong chế độ tactic, và chúng dựng nên cùng một hạng thức.

## Một tactic bên trong một hạng thức

Ở chỗ một phần của hạng thức khó viết, hãy đặt `by` và một tactic vào chỗ đó. Ở đây nhân chứng là một hạng thức, còn hai bất đẳng thức được để cho `linarith`.

```lean
example (x y : ℝ) (h : x < y) : ∃ z, x < z ∧ z < y :=
  ⟨(x + y) / 2, by linarith, by linarith⟩
```

Lean tinh chế hạng thức từ ngoài vào trong. Nó thấy kiểu được chờ đợi là một `∃`, nên các dấu ngoặc là `Exists.intro` và `And.intro`. Khi đó nó biết kiểu của mỗi khối `by`: `x < (x + y) / 2` và `(x + y) / 2 < y`. Mỗi khối `by` là một chứng minh bằng tactic nhỏ với một mục tiêu, và hạng thức của nó thế vào chỗ của khối.

::: example ex:tac-two-forms (Một chứng minh ở hai dạng)
Mệnh đề $(p \to q) \to \neg q \to \neg p$ là phép phản đảo của F1. Dưới dạng hạng thức, nó là một hàm ba đối số, vì $\neg p$ là $p \to$ `False`:

```lean
example (p q : Prop) : (p → q) → ¬q → ¬p :=
  fun hpq hnq hp => hnq (hpq hp)
```

Trong chế độ tactic, cùng chứng minh đó là một `intro` cho mỗi đối số và một `exact`:

```lean
example (p q : Prop) : (p → q) → ¬q → ¬p := by
  intro hpq hnq hp
  exact hnq (hpq hp)
```

Hai chứng minh cho cùng một hạng thức chứng minh. Chứng minh bằng tactic cho thấy các mục tiêu trên đường đi. Chứng minh bằng hạng thức ngắn hơn, và nó cho thấy phép phản đảo là một phép hợp các hàm.
:::

## Nên dùng dạng nào

Một quy tắc dùng được trong thực hành: hãy viết một hạng thức khi chứng minh đi theo hình dạng của mệnh đề, và dùng tactic khi không như vậy. Hạng thức `⟨h.2, h.1⟩` rõ hơn bốn tactic. Nhưng một chứng minh cần tìm bổ đề, cần tính toán, hay cần mười bước viết lại thì rõ hơn trong chế độ tactic, nơi khung infoview cho thấy những gì còn lại sau mỗi bước. Mathlib dùng cả hai dạng, thường trong cùng một chứng minh. Các hạng thức ngắn xuất hiện sau `exact` và trong các đối số của bổ đề, còn các tactic tạo nên cấu trúc của chứng minh.

::: check chk:tac-terms
1. Hãy viết một hạng thức có kiểu `p ∧ q → p ∨ q`.
2. Hàm tạo vô danh `⟨x, hx⟩` có nghĩa gì khi kiểu được chờ đợi là `∃ n : ℕ, n > 3`? Và khi kiểu đó là `{n : ℕ // n > 3}`?
3. Trong `⟨(x + y) / 2, by linarith, by linarith⟩`, làm sao Lean biết mục tiêu của `by linarith` thứ nhất?
:::
