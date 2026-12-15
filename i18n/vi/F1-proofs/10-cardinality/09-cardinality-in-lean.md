---
title: Lực lượng trong Lean
source: content/F1-proofs/10-cardinality/09-cardinality-in-lean.md
source_hash: "e602322f"
translator: agent
reviewed_by: ""
---

Mục này cho thấy Lean và Mathlib phát biểu các kết quả của chương này như thế nào. Cũng như ở @sec:functions-in-lean, bạn có thể đọc mục này mà không cần chạy Lean, và phần lời giải thích từng dòng. Mọi đoạn mã đều đã được kiểm tra bằng Lean 4 và Mathlib.

## Song ánh như dữ liệu

Mathlib viết một song ánh giữa hai kiểu `α` và `β` dưới dạng một tương đương, có kiểu `α ≃ β`. Một tương đương là một gói gồm bốn thứ: một hàm `toFun` từ `α` tới `β`, một hàm `invFun` theo chiều ngược lại, và các chứng minh `left_inv` và `right_inv` rằng hai hàm là ngược của nhau. Đây là dạng của @thm:bijective-iff-inverse hữu ích nhất trong thực hành: để chỉ ra hai tập cùng lực lượng, bạn đưa ra một hàm và hàm ngược của nó, rồi kiểm tra hai đẳng thức.

Dưới đây là song ánh của @ex:card-even-numbers. Trong Lean, các số chẵn tạo thành kiểu con `{n : ℕ // Even n}`, mỗi phần tử của nó là một cặp gồm một số và một chứng minh rằng số đó chẵn.

```lean
def evenEquiv : ℕ ≃ {n : ℕ // Even n} where
  toFun n := ⟨2 * n, even_two_mul n⟩
  invFun m := m.1 / 2
  left_inv n := by
    show 2 * n / 2 = n
    omega
  right_inv m := by
    obtain ⟨k, hk⟩ := m.2
    ext
    show 2 * (m.1 / 2) = m.1
    omega

#eval (evenEquiv 7).1                    -- 14
#eval evenEquiv.symm ⟨10, by decide⟩     -- 5
```

Hàm `toFun` gửi `n` tới cặp gồm `2 * n` và chứng minh `even_two_mul n` của Mathlib rằng $2n$ chẵn. Hàm ngược `invFun` lấy số `m.1` của cặp `m` và chia đôi nó. Chứng minh `left_inv` nói $2n / 2 = n$, và tactic `omega` của @sec:functions-in-lean chứng minh điều này, vì nó biết phép chia cho 2 của các số tự nhiên. Chứng minh `right_inv` phải chỉ ra rằng chia đôi rồi nhân đôi một số chẵn $m$ thì được lại $m$. Dòng `obtain ⟨k, hk⟩ := m.2` mở chứng minh rằng $m$ chẵn thành một $k$ với `hk : m.1 = k + k`. Dòng `ext` đưa đẳng thức giữa các cặp về đẳng thức giữa các số của chúng, và `omega` kết thúc nhờ `hk`. Tên `evenEquiv.symm` là tương đương ngược.

Mathlib có sẵn nhiều tương đương. Chẳng hạn `Equiv.intEquivNat : ℤ ≃ ℕ` là một song ánh giữa các số nguyên và các số tự nhiên, như trong @ex:card-integers.

## Nguyên lý chuồng bồ câu

Với các kiểu hữu hạn, Mathlib có số phần tử `Fintype.card α`, và `Fin n` là kiểu $\{0, 1, \dots, n - 1\}$ gồm $n$ phần tử. Nguyên lý chuồng bồ câu (@cor:card-pigeonhole) là bổ đề `Fintype.exists_ne_map_eq_of_card_lt`:

```lean
example (f : Fin 5 → Fin 4) : ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```

Bổ đề cần giả thiết `Fintype.card (Fin 4) < Fintype.card (Fin 5)`. Tactic `simp` viết lại hai vế thành 4 và 5 nhờ bổ đề `Fintype.card_fin`, rồi kiểm tra $4 < 5$.

## Tập đếm được

`Countable α` của Mathlib nói rằng có một hàm đơn ánh từ `α` tới `ℕ`, đó là dạng 2 của @prop:countable-iff-injection. Với một tập `s : Set α`, phát biểu là `s.Countable`. Mathlib biết nhiều kiểu đếm được, và Lean tự tìm ra chứng minh rằng $\mathbb{Q}$ đếm được (@thm:rationals-countable):

```lean
example : Countable ℚ := inferInstance

example : Countable (ℕ × ℕ) := by
  rw [countable_iff_exists_injective]
  exact ⟨Nat.pairEquiv, Nat.pairEquiv.injective⟩

example {α : Type} (A B : Set α) (hA : A.Countable) (hB : B.Countable) :
    (A ∪ B).Countable :=
  hA.union hB
```

Từ `inferInstance` yêu cầu Lean tra sự kiện này trong danh sách các sự kiện đã biết về các kiểu. Chứng minh thứ hai đi theo @prop:card-pairing: `countable_iff_exists_injective` biến mục tiêu thành “có một hàm đơn ánh tới `ℕ`”, và hàm ghép cặp `Nat.pairEquiv : ℕ × ℕ ≃ ℕ` cho một hàm như vậy. Chứng minh thứ ba là @prop:card-union-two, với bổ đề `Set.Countable.union`.

Hàm ghép cặp `Nat.pair` của Mathlib không phải là hàm ghép cặp Cantor của @sec:countable-sets. Nó lấp đầy lưới theo các lớp vỏ hình vuông thay vì theo các đường chéo: `Nat.pair 3 4` bằng 19, và `Nat.unpair 100` bằng `(0, 10)`. Cả hai đều là song ánh, và bổ đề `Nat.unpair_pair` nói rằng `Nat.unpair` hoàn tác `Nat.pair`.

## Lập luận đường chéo và định lý Cantor

Một dãy gồm các số 0 và 1 là một hàm `ℕ → Bool`, với `false` và `true` thay cho 0 và 1, và một danh sách các dãy như vậy là một hàm `f : ℕ → ℕ → Bool`. Dưới đây là @thm:cantor-diagonal:

```lean
theorem diagonal (f : ℕ → ℕ → Bool) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨k, hk⟩ := hf (fun n => !f n n)
  have h := congrFun hk k
  simp at h
```

Chứng minh này chính là chứng minh trong bài. Để chứng minh một phủ định, `intro hf` giả sử `f` là toàn ánh, và mục tiêu trở thành `False`. Dãy `fun n => !f n n` là $d$: ký hiệu `!` đổi `true` thành `false` và ngược lại, nên số hạng thứ $n$ của nó là phần tử trên đường chéo $f(n)_n$ đã được lật. Vì `f` là toàn ánh, `obtain` cho một `k` với `hk : f k = fun n => !f n n`. Áp dụng hai vế cho `k`, bổ đề `congrFun` cho `h : f k k = !f k k`. Không giá trị Boolean nào bằng giá trị đã lật của nó, và `simp` tìm ra mâu thuẫn này.

Định lý Cantor (@thm:cantor-power-set) có trong Mathlib dưới tên `Function.cantor_surjective`. Dưới đây là một chứng minh bằng tay, xét từng trường hợp, như trong bài:

```lean
theorem cantor {α : Type} (f : α → Set α) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨a, ha⟩ := hf {x | x ∉ f x}
  by_cases h : a ∈ f a
  · have h' : a ∉ f a := by
      rw [ha] at h
      exact h
    exact h' h
  · have h' : a ∈ f a := by
      rw [ha]
      exact h
    exact h h'
```

Hãy đọc từng dòng.

- `obtain ⟨a, ha⟩ := hf {x | x ∉ f x}` cho một phần tử $a$ với `ha : f a = {x | x ∉ f x}`, tức là $f(a) = D$.
- `by_cases h : a ∈ f a` tách chứng minh thành hai trường hợp như trong bài. Mỗi trường hợp bắt đầu bằng một dấu chấm.
- Trong trường hợp thứ nhất, `rw [ha] at h` biến `h : a ∈ f a` thành `a ∈ {x | x ∉ f x}`, nghĩa là $a \notin f(a)$. Vậy ta có cả $a \in f(a)$ lẫn $a \notin f(a)$, và `exact h' h` áp dụng phủ định cho mệnh đề, điều này chứng minh `False`.
- Trong trường hợp thứ hai, `h` nói $a \notin f(a)$. Khi đó `rw [ha]` biến mục tiêu `a ∈ f a` thành `a ∈ {x | x ∉ f x}`, chính là `h`. Một lần nữa ta có một mệnh đề và phủ định của nó.

Với bổ đề của Mathlib, chứng minh chỉ còn một dòng, và nó cho tính không đếm được của $\mathcal{P}(\mathbb{N})$ (@cor:card-power-nat-uncountable) nhờ dạng danh sách của tập đếm được:

```lean
example {α : Type} (f : α → Set α) : ¬ Function.Surjective f :=
  Function.cantor_surjective f

example : ¬ Countable (Set ℕ) := by
  intro h
  obtain ⟨f, hf⟩ := (countable_iff_exists_surjective).mp h
  exact Function.cantor_surjective f hf
```

## Định lý Schröder-Bernstein

Mathlib chứng minh @thm:schroeder-bernstein dưới tên `Function.Embedding.schroeder_bernstein`:

```lean
example {α β : Type} (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h :=
  Function.Embedding.schroeder_bernstein hf hg
```

Chứng minh của Mathlib tìm tập $C$ như một điểm bất động của một ánh xạ trên các tập, chứ không như hợp của các tập $C_n$. Tập và song ánh vẫn như cũ: $f$ trên $C$ và ngược của $g$ trên phần còn lại. Mathlib cũng có các bản số của @sec:continuum-choice, dưới dạng kiểu `Cardinal`. Ở đó, định lý Cantor là `Cardinal.cantor`, nói rằng $\kappa < 2^\kappa$ với mỗi bản số $\kappa$.

::: check chk:card-lean
1. Trong `evenEquiv`, giá trị của `evenEquiv.symm ⟨10, by decide⟩` là gì, và dòng nào của định nghĩa tính ra nó?
2. Trong chứng minh `diagonal`, số hạng thứ `n` của dãy `fun n => !f n n` là gì, theo ký hiệu trong bài?
3. Mục tiêu nào còn lại sau `intro hf` trong chứng minh `cantor`?
:::
