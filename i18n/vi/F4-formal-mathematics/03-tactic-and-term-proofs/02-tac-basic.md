---
title: Các tactic cơ bản
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/02-tac-basic.md
source_hash: "44e28b65"
translator: agent
reviewed_by: ""
---

Khoảng hai mươi tactic làm phần lớn công việc trong các chứng minh của cuốn sách này. Mục này đi qua chúng theo từng nhóm, theo thứ tự các quy tắc logic. Với mỗi tactic, mục này cho biết sự thay đổi của mục tiêu và mẩu hạng thức mà tactic đó viết ra. Các hạng thức đến từ `show_term`, mà Mục 3.4 sẽ giải thích; ở đây chỉ cần đọc chúng.

## intro, exact và apply

Một mục tiêu $p \to r$ đòi một hàm. Tactic `intro hp` bắt đầu một hàm như vậy: nó viết `fun hp => ?m` và đưa `hp : p` vào ngữ cảnh, nên mục tiêu mới là `r`. Tactic `exact t` đóng mục tiêu bằng hạng thức `t`, khi `t` có kiểu của đích. Tactic `apply f` làm việc theo chiều ngược: khi `f : q → r` và đích là `r`, nó viết `f ?m` và để lại mục tiêu `q` cho đối số.

```lean
theorem F4.imp_trans (p q r : Prop) (hpq : p → q) (hqr : q → r) : p → r := by
  intro hp
  apply hqr
  apply hpq
  exact hp
```

Các mục tiêu sau `intro hp` và sau `apply hqr` là như sau; @fig:tac-intro-apply cho thấy sự thay đổi.

```text
p q r : Prop
hpq : p → q
hqr : q → r
hp : p
⊢ r
p q r : Prop
hpq : p → q
hqr : q → r
hp : p
⊢ q
```

::: figure fig:tac-intro-apply {fig=f4-tac-intro-apply width=1.0}
Mục tiêu trước và sau `intro hp` và `apply hqr`, không hiển thị các biến `p q r : Prop`. `intro` đưa vế trái của mũi tên vào ngữ cảnh. `apply hqr` khớp phần cuối `r` của `hqr : q → r` với đích, và để lại tiền đề `q` làm mục tiêu mới.
:::

Sau `apply hpq` mục tiêu là `p`, và `exact hp` đóng nó. Hạng thức có một `fun` cho `intro` và một phép áp dụng cho mỗi `apply`:

```lean
#print F4.imp_trans
```

```text
theorem F4.imp_trans : ∀ (p q r : Prop), (p → q) → (q → r) → p → r :=
fun p q r hpq hqr hp => hqr (hpq hp)
```

Khi `f` có nhiều tiền đề, `apply f` để lại một mục tiêu cho mỗi tiền đề mà nó không tìm ra được từ đích. Vậy `apply` là quy tắc của F1 "để chứng minh $r$, chỉ cần chứng minh các tiền đề của một định lý kết thúc bằng $r$". Tactic `intro` cũng dùng được trên một mục tiêu `∀ x, P x`, vì đó cũng là một kiểu hàm: `intro x` cho một biến mới `x` và mục tiêu `P x`. Nó nhận nhiều tên cùng lúc, như trong `intro x hx`.

## constructor, refine và use

Tactic `constructor` áp dụng hàm tạo đầu tiên phù hợp của kiểu đích, và để lại một mục tiêu cho mỗi đối số. Trên `p ∧ q` nó viết `And.intro ?left ?right`, như trong Mục 3.1. Trên `p ↔ q` nó viết `Iff.intro` và để lại hai chiều.

Tactic `refine t` là `exact t` có lỗ: mỗi `?_` trong `t` trở thành một mục tiêu mới. Vậy `refine ⟨?_, ?_⟩` làm điều `constructor` làm trên `p ∧ q`, và đặt tên các mục tiêu là `refine_1` và `refine_2`. Với `refine`, bạn có thể đưa ra một phần của hạng thức và để lại phần còn lại.

Tactic `use w` chứng minh một mục tiêu `∃ x, P x` với nhân chứng `w`. Nó để lại mục tiêu `P w`, nhưng trước hết nó thử đóng mục tiêu đó bằng `rfl`. Ở đây mục tiêu `7 * 7 = 49` đóng ngay:

```lean
example : ∃ n : ℕ, n * n = 49 := by
  use 7
```

Hạng thức là `Exists.intro 7 (Eq.refl (7 * 7))`: nhân chứng, và một chứng minh rằng `7 * 7` bằng chính nó, chứng minh này qua được kiểm tra vì `7 * 7` tính ra `49`.

## Tách giả thiết: obtain và rcases

Một giả thiết `h : ∃ x, P x ∧ (Q x ∨ R x)` chứa ba mảnh: một nhân chứng, một chứng minh của `P x`, và một chứng minh của một `∨`. Tactic `obtain` với một mẫu tách nó ra trong một dòng. Mẫu `⟨x, hp, hq | hr⟩` đặt tên các phần, và dấu gạch đứng tách `∨` thành hai trường hợp.

```lean
example (P Q R : ℕ → Prop) (h : ∃ x, P x ∧ (Q x ∨ R x)) :
    ∃ x, P x ∧ (R x ∨ Q x) := by
  obtain ⟨x, hp, hq | hr⟩ := h
  · exact ⟨x, hp, Or.inr hq⟩
  · exact ⟨x, hp, Or.inl hr⟩
```

Sau `obtain` có hai mục tiêu, một cho mỗi vế của `∨`, như @fig:tac-rcases-pattern cho thấy:

```text
case inl
P Q R : ℕ → Prop
x : ℕ
hp : P x
hq : Q x
⊢ ∃ x, P x ∧ (R x ∨ Q x)

case inr
P Q R : ℕ → Prop
x : ℕ
hp : P x
hr : R x
⊢ ∃ x, P x ∧ (R x ∨ Q x)
```

::: figure fig:tac-rcases-pattern {fig=f4-tac-rcases-pattern width=1.0}
Cách mẫu `⟨x, hp, hq | hr⟩` tách `h : ∃ x, P x ∧ (Q x ∨ R x)`. Các dấu ngoặc tách `∃` và `∧` thành ba phần và đặt tên chúng. Dấu gạch đứng tách `∨` thành hai mục tiêu, `inl` và `inr`, chỉ khác nhau ở giả thiết cuối cùng.
:::

Hạng thức dùng các hàm khử của ba kiểu, cái này lồng trong cái kia:

```text
Try this:
  [apply] exact Exists.casesOn h fun x h =>
    And.casesOn h fun hp right =>
      Or.casesOn right (fun hq => Exists.intro x ⟨hp, Or.inr hq⟩) fun hr => Exists.intro x ⟨hp, Or.inl hr⟩
```

Tactic `rcases h with ⟨x, hp, hq | hr⟩` giống như dòng `obtain`. Dạng `obtain ⟨x, hx⟩ := t` cũng tách được một hạng thức `t` chưa phải là giả thiết, chẳng hạn một bổ đề được áp dụng vào các đối số.

## left, right và exfalso

Trên một mục tiêu `p ∨ q`, tactic `left` chọn vế trái và `right` chọn vế phải. Chúng viết `Or.inl ?m` và `Or.inr ?m`. Trên mọi mục tiêu, `exfalso` đổi đích thành `False`: nó viết `False.elim ?m`, vì một chứng minh của `False` chứng minh được mọi thứ.

```lean
example (p q : Prop) (hq : q) : p ∨ q := by
  right
  exact hq
example (p q : Prop) (hp : p) (hnp : ¬p) : q := by
  exfalso
  exact hnp hp
```

Các hạng thức là `Or.inr hq` và `False.elim (hnp hp)`. Trong chứng minh thứ hai, `hnp : ¬p` là một hàm từ các chứng minh của `p` vào các chứng minh của `False`, nên `hnp hp : False`.

## by_contra và push Not

Tactic `by_contra h` bắt đầu một chứng minh bằng phản chứng: nó thêm phủ định của đích dưới tên `h` và biến đích thành `False`. Ở đây nó chứng minh rằng một số nhỏ hơn mọi $\varepsilon$ dương thì không vượt quá $0$.

```lean
example (x : ℝ) (h : ∀ ε > 0, x ≤ ε) : x ≤ 0 := by
  by_contra hx
  push Not at hx
  have h2 := h (x / 2) (by linarith)
  linarith
```

Sau `by_contra hx`, giả thiết là `hx : ¬x ≤ 0`. Tactic `push Not at hx` đẩy phép phủ định vào trong, theo các quy tắc phủ định của F1, và cho `hx : 0 < x`:

```text
x : ℝ
h : ∀ ε > 0, x ≤ ε
hx : ¬x ≤ 0
⊢ False
x : ℝ
h : ∀ ε > 0, x ≤ ε
hx : 0 < x
⊢ False
```

Rồi `h2 : x ≤ x / 2` đến từ `h` tại $\varepsilon = x/2$, và `linarith` tìm ra mâu thuẫn với $0 < x$. Tactic `push Not` từng được gọi là `push_neg` trong các phiên bản trước của Mathlib. Trong phiên bản của cuốn sách này, `push_neg` vẫn chạy nhưng đưa ra một cảnh báo yêu cầu dùng `push Not`.

Hạng thức của `by_contra` là `Classical.byContradiction fun hx => ?m`, hoặc `Decidable.byContradiction` khi mệnh đề có một thủ tục quyết định; ở đây thứ tự trên `ℝ` có một thủ tục như vậy, nhờ logic cổ điển. Hạng thức của phần còn lại của chứng minh này dài. `show_term` in ra 200 dòng cho nó, gần như tất cả là các bước mà `linarith` và `ring` tìm ra. Một tactic ngắn có thể đại diện cho một hạng thức dài.

## specialize, have và show

Tactic `specialize h a` thay một giả thiết `h : ∀ x, P x` bằng `h : P a`. Nó không viết hạng thức mới nào: trong hạng thức cuối cùng, `h a` đứng ở chỗ chứng minh dùng `h`.

```lean
example (f : ℕ → ℕ) (h : ∀ n, f n = n + 1) : f 2 = 3 := by
  specialize h 2
  exact h
```

Sau `specialize h 2`, giả thiết là `h : f 2 = 2 + 1`, và `exact h` đóng mục tiêu `f 2 = 3`, vì `2 + 1` tính ra `3`. Hạng thức là `h 2`.

Tactic `have h : A := t` thêm một giả thiết `h : A` với chứng minh `t`, và `have h : A := by tac` thêm một giả thiết với một chứng minh bằng tactic. Tactic `show B` đổi đích thành `B`; đích mới phải trùng với đích cũ khi tính toán. Đó là một sự kiểm tra cho người đọc, và nó thất bại khi `B` không phải là đích:

```lean
example (a b : ℕ) (h1 : a ≤ b) (h2 : b ≤ a + 0) : a = b := by
  have h3 : b ≤ a := by simpa using h2
  show a = b
  omega
```

Với `show b = a` ở chỗ của `show a = b`, Lean dừng lại:

```text
error: `show` tactic failed, pattern
  b = a
is not definitionally equal to target
  a = b
```

## cases và induction

Tactic `cases n` tách theo các hàm tạo của kiểu của `n`. Với một số tự nhiên, các trường hợp là `zero` và `succ k`. Tactic `induction n` làm cùng việc đó và thêm giả thiết quy nạp vào trường hợp `succ`. Hạng thức của nó là một phép áp dụng hàm đệ quy nguyên thủy của @sec:typ-recursion; `#print` cho thấy `Nat.recAux`, một dạng của `Nat.rec`. Trong dạng `induction n with`, mỗi dòng đặt tên một trường hợp và các biến của nó:

```lean
theorem F4.lt_two_pow (n : ℕ) : n < 2 ^ n := by
  induction n with
  | zero => norm_num
  | succ k ih =>
    rw [pow_succ]
    omega
```

Trong trường hợp `succ`, mục tiêu trước và sau phép viết lại là:

```text
case succ
k : ℕ
ih : k < 2 ^ k
⊢ k + 1 < 2 ^ (k + 1)
case succ
k : ℕ
ih : k < 2 ^ k
⊢ k + 1 < 2 ^ k * 2
```

Bổ đề `pow_succ` nói rằng $a^{n+1} = a^n \cdot a$. Sau phép viết lại, `omega` xem `2 ^ k` như một ẩn $y$. Từ $k < y$ nó suy ra $k + 1 \le y$, và $y \ge 1$ cho $k + 1 < 2y$. Tactic `cases` dùng được trên mọi kiểu quy nạp, và trên cả các giả thiết: `cases h` trên `h : p ∨ q` cho hai trường hợp `inl` và `inr`.

## Các tactic và hạng thức của chúng

Bảng liệt kê các tactic của mục này cùng mẩu hạng thức mà mỗi tactic viết ra. Một lỗ `?m` là một mục tiêu mới.

| tactic | mục tiêu trước | mẩu hạng thức |
| --- | --- | --- |
| `intro h` | `A → B` | `fun h => ?m` |
| `exact t` | `A` | `t` |
| `apply f` | `B`, với `f : A → B` | `f ?m` |
| `constructor` | `A ∧ B` | `And.intro ?left ?right` |
| `refine ⟨?_, ?_⟩` | `A ∧ B` | `⟨?m₁, ?m₂⟩` |
| `use w` | `∃ x, P x` | `Exists.intro w ?m` |
| `obtain ⟨x, hx⟩ := h` | bất kỳ | `Exists.casesOn h fun x hx => ?m` |
| `left`, `right` | `A ∨ B` | `Or.inl ?m`, `Or.inr ?m` |
| `exfalso` | bất kỳ | `False.elim ?m` |
| `by_contra h` | `A` | `byContradiction fun h => ?m` |
| `specialize h a` | bất kỳ | `h a` ở chỗ của `h` |
| `induction n` | `P n` | một phép áp dụng `Nat.rec` |

Các tactic `rw` và `calc` ở Mục 3.5, và các tactic tìm kiếm, như `simp`, `linarith` và `omega`, ở Chương 7. Hạng thức của chúng không ngắn, nhưng ý tưởng vẫn vậy: một tactic viết một hạng thức có lỗ, và các lỗ là các mục tiêu mới.

::: check chk:tac-basic
1. Những mục tiêu nào còn lại sau `apply h` khi `h : p → q → r` và đích là `r`?
2. Đích là `∃ n : ℕ, n + 2 = 5`. `use 3` để lại gì?
3. Hãy viết một mẫu cho `obtain` tách `h : (p ∧ q) ∨ r` thành hai trường hợp.
:::
