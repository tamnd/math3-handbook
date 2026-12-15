---
title: Lời giải
source: content/F4-formal-mathematics/02-terms-and-types/solutions.md
source_hash: "4f2dacfe"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:typ-terms
1. `1 / 3 : ℚ` và `[1, 2] : List ℝ`. Trong danh sách, kiểu của phần tử thứ nhất cố định kiểu của phần tử thứ hai.
2. `ℕ` là một kiểu, không phải một tập hợp, và `3 : ℕ` là một phán đoán về hạng thức, không phải một mệnh đề. Ký hiệu `∈` cần một hạng thức của `Set ℕ` ở bên phải, và `{n : ℕ | n < 5}` là một hạng thức như vậy, nên `3 ∈ {n : ℕ | n < 5}` là một mệnh đề của `Prop`.
3. Tại `a` và `b`: mệnh đề là `↑a - ↑b < 0`, với cả hai số được ép kiểu sang `ℤ` trước phép trừ.
:::

::: answer chk:typ-functions
1. `ℕ → Bool → ℕ`.
2. `f a b + c` là `((f a) b) + c`: phép áp dụng nhóm về bên trái và gắn chặt hơn `+`. `α → β → γ` là `α → (β → γ)`.
3. `7`. Hạng thức áp dụng `fun x => x + 3` hai lần vào `1`.
:::

::: answer chk:typ-dependent
1. `(n : ℕ) → Fin (n + 1)`. Đây là một kiểu hàm phụ thuộc: kiểu của giá trị tại `n` là `Fin (n + 1)`, kiểu này phụ thuộc vào `n`.
2. `(x : ℝ) → 0 ≤ x ^ 2`.
3. Đối số thứ nhất là `ℕ`, tức kiểu `α`. Không có `@`, Lean tìm nó bằng phép hợp nhất: hàm `fun n => n + 3` và số `10` phải có các kiểu `α → α` và `α`, và `10` là một số tự nhiên.
:::

::: answer chk:typ-universes
1. `ℕ → Prop : Type`, `Prop → Prop : Type` và `Type → Prop : Type 1`.
2. Cả hai đều thuộc `Type 1`, và chúng là cùng một hạng thức. Các giá trị `α → α` là những kiểu trong `Type`, không phải mệnh đề, nên quy tắc cho `Prop` không áp dụng; đối số chạy trên `Type`, vốn thuộc `Type 1`.
3. Hạng thức `Type` có kiểu `Type 1`. Một quy tắc `Type : Type` sẽ làm lý thuyết mâu thuẫn (@prop:typ-no-type-in-type).
:::

::: answer chk:typ-propositions
1. `fun hpq hnq hp => hnq (hpq hp)`.
2. `p ∧ q → p`.
3. Một mệnh đề `P h₁` về một chứng minh `h₁ : p` có thể được viết lại bằng `proof_irrel h₁ h₂` để cho `P h₂`. Vậy mỗi mệnh đề đúng với một chứng minh thì đúng với mọi chứng minh của `p`.
:::

::: answer chk:typ-inductive
1. Ba: `a`, `b` và `c`. Các hàm tạo khác nhau cho các hạng thức khác nhau, và không có hạng thức nào khác.
2. Các hàm tạo là `none` và `some`. Các hạng thức là `none`, `some false` và `some true`.
3. Một định nghĩa theo các trường hợp cần một trường hợp cho mỗi hàm tạo, và `False` không có hàm tạo nào. Vậy danh sách các trường hợp là rỗng, và định nghĩa là đầy đủ.
:::

::: answer chk:typ-recursion
1. Trên `l` và `r`, các đối số có kiểu `BTree`. Số `a` có kiểu `ℕ`, không phải `BTree`.
2. Motive là `fun _ => ℕ`, giá trị tại `0` là `1`, và bước là `fun _ r => 2 * r`.
3. Nếu không, một định nghĩa như `f n = f n + 1` sẽ được chấp nhận. Khi đó `f 0 = f 0 + 1`, điều này cho `0 = 1`, một chứng minh của `False`.
:::

::: answer chk:typ-defeq
1. Chỉ `3 * 1 = 3`. Trong `1 * n`, đối số thứ hai là biến `n`, nên phép tính dừng lại. Trong `n * 1`, một bước cho `n * 0 + n` rồi `0 + n`, ở đó nó dừng như trong @sec:typ-defeq.
2. Phép tính trên `0 + n` nhìn vào đối số thứ hai, `n`, vốn không phải là hàm tạo nào. Mệnh đề đúng với mỗi giá trị của `n`, nhưng chứng minh cần quy nạp theo `n`.
3. Không. `decide` cần một thuật toán quyết định mệnh đề, và Lean không có thuật toán nào như vậy cho một mệnh đề về mọi số tự nhiên. Nó báo rằng nó không tìm được thể hiện `Decidable` nào.
:::

## Bài tập

::: solution exr:typ-check-ten
Lean trả lời như dưới đây.

```text
7 : ℕ
7 - 10 : ℤ
(1, 2) : ℕ × ℝ
[true, false] : List Bool
fun n => n = 0 : ℕ → Prop
∃ n, n > 3 : Prop
Nat.succ : ℕ → ℕ
(Nat.succ, Nat.pred) : (ℕ → ℕ) × (ℕ → ℕ)
ℕ × Bool : Type
Fin (n : ℕ) : Type
```

Chữ số `7` nhận kiểu `ℕ` khi không có gì khác cố định kiểu của nó. `Fin` là một hàm từ `ℕ` vào các kiểu, nên nó thuộc `ℕ → Type`; Lean in nó với đối số được đặt tên, dưới dạng `Fin (n : ℕ) : Type`.
:::

::: solution exr:typ-five-funs
Chẳng hạn, với mỗi hàm một giá trị:

```lean
#eval (fun (x : ℤ) => 3 * x + 1) (-2)
#eval (fun (p : ℕ × Bool) => (p.2, p.1)) (3, true)
#eval (fun (f : ℕ → ℕ) => f 0 + f 1) (fun n => n + 10)
#eval (fun (g f : ℕ → ℕ) => g ∘ f) (· + 1) (2 * ·) 5
#eval (fun (n : ℕ) => [n, n, n]) 4
```

```text
-5
(true, 3)
21
11
[4, 4, 4]
```
:::

::: hint exr:typ-tautologies
Hãy bắt đầu mỗi hạng thức bằng `fun` và một tên cho mỗi giả thiết. Với `¬`, hãy nhớ rằng `¬p` là `p → False`.
:::

::: solution exr:typ-tautologies
```lean
example (p q : Prop) : p → q → p := fun hp _ => hp
example (p q : Prop) : p ∧ q → p ∨ q := fun h => Or.inl h.1
example (p q r : Prop) : (p → q → r) → (p → q) → p → r :=
  fun f g hp => f hp (g hp)
example (p : Prop) : ¬(p ∧ ¬p) := fun h => h.2 h.1
example (p q : Prop) : (p ∨ q) ∧ ¬p → q :=
  fun h => h.1.elim (fun hp => (h.2 hp).elim) (fun hq => hq)
```

Hạng thức thứ ba là quy tắc S của logic tổ hợp. Trong hạng thức cuối, trường hợp `p` cho `False`, và `False.elim` biến nó thành `q`.
:::

::: solution exr:typ-universe-of
```lean
#check Bool
#check Bool → Prop
#check Prop → Bool
#check Type → Type
#check ∀ n : ℕ, n = n
#check List Prop
#check List Type
```

```text
Bool : Type
Bool → Prop : Type
Prop → Bool : Type
Type → Type : Type 1
∀ (n : ℕ), n = n : Prop
List Prop : Type
List Type : Type 1
```

Chỉ `∀ n : ℕ, n = n` thuộc `Prop`. Đây là một kiểu hàm phụ thuộc mà các giá trị là mệnh đề, nên nó là một mệnh đề. Kiểu `Bool → Prop` là một kiểu của các hàm mà giá trị là mệnh đề; kiểu hàm này thuộc `Type`, vì `Prop` là một hạng thức của `Type`.
:::

::: solution exr:typ-curry
```lean
example (p q r : Prop) : (p ∧ q → r) ↔ (p → q → r) :=
  ⟨fun h hp hq => h ⟨hp, hq⟩, fun h hpq => h hpq.1 hpq.2⟩
```

Một hàm của một cặp, `α × β → γ`, khớp với một hàm nhận hai thành phần lần lượt từng cái một, `α → β → γ`. Phép tương đương này là sự khớp đó cho các kiểu `p ∧ q` và `p → q → r`: chiều thứ nhất chuyển sang dạng curry, và chiều thứ hai chuyển ngược lại.
:::

::: hint exr:typ-de-morgan
Trong luật thứ ba, nếu `p` đúng thì `q` phải sai, nên hãy chứng minh `¬q`.
:::

::: solution exr:typ-de-morgan
```lean
example (p q : Prop) : ¬(p ∨ q) ↔ ¬p ∧ ¬q :=
  ⟨fun h => ⟨fun hp => h (Or.inl hp), fun hq => h (Or.inr hq)⟩,
   fun h hpq => hpq.elim h.1 h.2⟩
example (p q : Prop) : ¬p ∨ ¬q → ¬(p ∧ q) :=
  fun h hpq => h.elim (fun hnp => hnp hpq.1) (fun hnq => hnq hpq.2)
example (p q : Prop) : ¬(p ∧ q) → ¬p ∨ ¬q :=
  fun h => (Classical.em p).elim
    (fun hp => Or.inr (fun hq => h ⟨hp, hq⟩))
    (fun hnp => Or.inl hnp)
```

Hai luật đầu không cần tiên đề nào. Trong luật thứ ba, hạng thức phải chọn giữa `¬p` và `¬q`, và chỉ luật bài trung cho biết chọn cái nào.
:::

::: solution exr:typ-exists
```lean
example (P Q : ℕ → Prop) : (∃ x, P x ∧ Q x) → (∃ x, P x) ∧ (∃ x, Q x) :=
  fun ⟨x, hp, hq⟩ => ⟨⟨x, hp⟩, ⟨x, hq⟩⟩
example (P : ℕ → Prop) : (¬∃ x, P x) ↔ ∀ x, ¬P x :=
  ⟨fun h x hx => h ⟨x, hx⟩, fun h ⟨x, hx⟩ => h x hx⟩
```

Chiều ngược lại của mệnh đề thứ nhất sai với `P x := x = 0` và `Q x := x = 1`. Mỗi vị từ có một nhân chứng, nhưng không có số nào vừa là `0` vừa là `1`.
:::

::: solution exr:typ-compose
```lean
def compose {α β γ : Type} (g : β → γ) (f : α → β) : α → γ :=
  fun x => g (f x)
#check @compose
#eval compose (· + 1) (2 * ·) 5
```

```text
@compose : {α β γ : Type} → (β → γ) → (α → β) → α → γ
11
```

Ba kiểu là đối số ẩn. Lean tìm chúng từ kiểu của `g` và `f`: `f : α → β` cố định `α` và `β`, và `g : β → γ` cố định `γ`.
:::

::: hint exr:typ-tree-size
Trong trường hợp `node l a r`, hai giả thiết quy nạp nói về `l` và `r`. Sau `simp only` với các định nghĩa và các giả thiết, đích là một phương trình giữa các tổng.
:::

::: solution exr:typ-tree-size
```lean
namespace F4

inductive BTree where
  | leaf : BTree
  | node (l : BTree) (a : ℕ) (r : BTree) : BTree

def BTree.mirror : BTree → BTree
  | leaf => leaf
  | node l a r => node r.mirror a l.mirror

def BTree.size : BTree → ℕ
  | leaf => 0
  | node l _ r => l.size + 1 + r.size

theorem BTree.size_mirror (t : BTree) : t.mirror.size = t.size := by
  induction t with
  | leaf => rfl
  | node l a r ihl ihr =>
    simp only [BTree.mirror, BTree.size, ihl, ihr]
    omega

end F4
```

Trường hợp `leaf` đúng bằng phép tính. Trong trường hợp `node`, đích trở thành `r.size + 1 + l.size = l.size + 1 + r.size`, và `omega` chứng minh nó.
:::

::: solution exr:typ-append
```lean
namespace F4

inductive MyList (α : Type) where
  | nil : MyList α
  | cons (a : α) (l : MyList α) : MyList α

def MyList.append {α : Type} : MyList α → MyList α → MyList α
  | nil, l => l
  | cons a k, l => cons a (append k l)

theorem MyList.nil_append {α : Type} (l : MyList α) :
    append nil l = l := rfl

theorem MyList.append_nil {α : Type} (l : MyList α) :
    append l nil = l := by
  induction l with
  | nil => rfl
  | cons a k ih => rw [MyList.append, ih]

end F4
```

`append nil l = l` là trường hợp thứ nhất của định nghĩa, nên `rfl` chứng minh nó. Trong `append l nil`, phép đệ quy là theo `l`, một biến, nên phép tính dừng lại, và chứng minh cần quy nạp theo `l`, như `0 + n = n` đã cần trong @sec:typ-defeq.
:::

::: solution exr:typ-option
```lean
def F4.head? {α : Type} : List α → Option α
  | [] => none
  | a :: _ => some a

example {α : Type} (a : α) (l : List α) : F4.head? (a :: l) = some a := rfl

example {α : Type} (l : List α) : F4.head? l = none ↔ l = [] := by
  cases l with
  | nil => simp [F4.head?]
  | cons a k => simp [F4.head?]
```

Sự kiện thứ nhất là một trường hợp của định nghĩa. Với sự kiện thứ hai, hãy tách theo hai hàm tạo của `List`. Với `[]` cả hai vế đều đúng; với `a :: k` cả hai vế đều sai, vì `some a ≠ none` và `a :: k ≠ []`.
:::

::: solution exr:typ-rfl-or-not
`rfl` chứng minh (a), (c), (f) và (g). Mỗi phương trình còn lại có biến `n` ở chỗ định nghĩa nhìn vào, tức đối số thứ hai, và cần một bổ đề.

```lean
example (n : ℕ) : n + 1 = Nat.succ n := rfl
example (n : ℕ) : 1 + n = Nat.succ n := Nat.one_add n
example (n : ℕ) : n * 0 = 0 := rfl
example (n : ℕ) : 0 * n = 0 := Nat.zero_mul n
example (n : ℕ) : n * 1 = n := Nat.mul_one n
example : 2 * 3 = 6 := rfl
example : [1, 2] ++ [3] = [1, 2, 3] := rfl
```

Trong (e), một bước tính cho `n * 0 + n`, rồi `0 + n`, và ở đó phép tính dừng. Vậy rốt cuộc `Nat.mul_one` là bổ đề `Nat.zero_add`.
:::

::: hint exr:typ-add-left
Trước hết hãy chứng minh `add zero n = n` và `add (succ m) n = succ (add m n)`, bằng quy nạp theo `n`. Rồi chứng minh mệnh đề chính bằng quy nạp theo `m`.
:::

::: solution exr:typ-add-left
Đúng bằng `rfl`: `add m zero = m`, `add m (succ n) = succ (add m n)`, `add' zero n = n` và `add' (succ m) n = succ (add' m n)`. Hai bổ đề của gợi ý chuyển `zero` và `succ` qua đối số thứ nhất của `add`.

```lean
inductive MyNat where
  | zero : MyNat
  | succ (n : MyNat) : MyNat

namespace MyNat

def add : MyNat → MyNat → MyNat
  | m, zero => m
  | m, succ n => succ (add m n)

def add' : MyNat → MyNat → MyNat
  | zero, n => n
  | succ m, n => succ (add' m n)

theorem add_succ (m n : MyNat) : add m (succ n) = succ (add m n) := rfl
theorem add'_zero (n : MyNat) : add' zero n = n := rfl
theorem add'_succ (m n : MyNat) : add' (succ m) n = succ (add' m n) := rfl

theorem zero_add (n : MyNat) : add zero n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih]

theorem succ_add (m n : MyNat) : add (succ m) n = succ (add m n) := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih, add_succ]

theorem add'_eq_add (m n : MyNat) : add' m n = add m n := by
  induction m with
  | zero => rw [add'_zero, zero_add]
  | succ k ih => rw [add'_succ, ih, succ_add]

end MyNat
```
:::

::: hint exr:typ-even
Từ trái sang phải, trường hợp `step` cho `n % 2 = 0` và đòi `(n + 2) % 2 = 0`, mà `omega` chứng minh được. Từ phải sang trái, hãy viết `n = 2 * k` và dùng quy nạp theo `k`.
:::

::: solution exr:typ-even
```lean
inductive Ev : ℕ → Prop where
  | zero : Ev 0
  | step (n : ℕ) : Ev n → Ev (n + 2)

theorem ev_iff (n : ℕ) : Ev n ↔ n % 2 = 0 := by
  constructor
  · intro h
    induction h with
    | zero => rfl
    | step k _ ih => omega
  · intro h
    obtain ⟨k, rfl⟩ : ∃ k, n = 2 * k := ⟨n / 2, by omega⟩
    clear h
    induction k with
    | zero => exact Ev.zero
    | succ j ih =>
      have e : 2 * (j + 1) = 2 * j + 2 := by ring
      rw [e]
      exact Ev.step _ ih
```

Chiều thứ nhất là một phép quy nạp theo chứng minh `h`, một hạng thức của một họ quy nạp: các trường hợp của nó là hai hàm tạo của `Ev`.
:::

::: solution exr:typ-btree-rec
Hàm đệ quy nguyên thủy nhận motive, một giá trị cho `leaf`, và với `node l a r` một hàm của `l`, `a`, `r` và hai giá trị tại `l` và `r`.

```lean
namespace F4

def BTree.sum : BTree → ℕ
  | leaf => 0
  | node l a r => l.sum + a + r.sum

#check @BTree.rec

noncomputable def BTree.sum' (t : BTree) : ℕ :=
  BTree.rec (motive := fun _ => ℕ) 0 (fun _ a _ sl sr => sl + a + sr) t

theorem BTree.sum'_eq (t : BTree) : t.sum' = t.sum := by
  induction t with
  | leaf => rfl
  | node l a r ihl ihr =>
    show l.sum' + a + r.sum' = l.sum + a + r.sum
    rw [ihl, ihr]

end F4
```

```text
@BTree.rec : {motive : BTree → Sort u_1} →
  motive BTree.leaf →
    ((l : BTree) → (a : ℕ) → (r : BTree) → motive l → motive r → motive (l.node a r)) → (t : BTree) → motive t
```

Từ `noncomputable` là cần thiết vì bộ sinh mã của Lean không hỗ trợ hàm đệ quy nguyên thủy `BTree.rec`. Nhân kiểm tra vẫn tính được với nó, và đó là điều `show` dùng đến.
:::

::: hint exr:typ-ackermann
Hãy viết `termination_by m n => (m, n)`. Lean sắp thứ tự các cặp theo thành phần thứ nhất, rồi theo thành phần thứ hai.
:::

::: solution exr:typ-ackermann
```lean
def F4.ack : ℕ → ℕ → ℕ
  | 0, n => n + 1
  | m + 1, 0 => F4.ack m 1
  | m + 1, n + 1 => F4.ack m (F4.ack (m + 1) n)
termination_by m n => (m, n)

#eval F4.ack 2 3
```

```text
9
```

Các lời gọi `F4.ack m 1` và `F4.ack m (...)` đi xuống ở thành phần thứ nhất, từ `m + 1` xuống `m`, bất kể thành phần thứ hai là gì. Lời gọi `F4.ack (m + 1) n` giữ nguyên thành phần thứ nhất và đi xuống ở thành phần thứ hai. Trong thứ tự này, một dãy đi xuống ở mỗi bước chỉ có thể đi xuống ở thành phần thứ hai hữu hạn lần trước khi thành phần thứ nhất đi xuống. Thành phần thứ nhất chỉ có thể đi xuống hữu hạn lần. Vậy mỗi dãy là hữu hạn, và phép đệ quy dừng. Lean tự chứng minh ba sự đi xuống, một khi nó có độ đo. Các giá trị tăng rất nhanh: $A(4, 2) = 2^{65536} - 3$ có 19 729 chữ số.
:::

::: solution exr:typ-girard
Lập luận của Hurkens [@hurkens1995] đi theo Girard. Với `U : U`, kiểu của mọi "thứ tự" (một kiểu trong `U` cùng một quan hệ có cơ sở trên nó) tự nó là một hạng thức của `U`. Vậy nó cũng có thể được sắp thứ tự: đặt một thứ tự ở dưới một thứ tự khác khi nó đẳng cấu với một đoạn đầu thực sự của thứ tự kia. Quan hệ này có cơ sở, nên tập hợp mọi thứ tự, cùng quan hệ này, là một trong các thứ tự. Khi đó nó ở dưới chính nó, điều mà một quan hệ có cơ sở không cho phép. Mỗi bước là một hạng thức, và bước cuối là một hạng thức của `False`.

Quy tắc `U : U` xuất hiện ở chỗ kiểu của mọi thứ tự, vốn lượng hóa trên `U`, được đặt trở lại vào `U`. Trong lý thuyết tập hợp, nghịch lý Burali-Forti có cùng dạng: các số thứ tự được sắp tốt, nên tập hợp mọi số thứ tự sẽ là một số thứ tự lớn hơn mọi số thứ tự, kể cả chính nó. Lý thuyết tập hợp của Zermelo tránh được nghịch lý vì các số thứ tự không lập thành một tập hợp; Lean tránh được nó nhờ chồng các vũ trụ, đặt kiểu của mọi thứ tự lên trên `U` một bậc.
:::

::: solution exr:typ-go-checker
Bộ kiểm tra trong `examples/F4/stlc` nhận các hạng thức dựng bằng `Var`, `Fun`, `App`, `Pair`, `Fst`, `Snd`, `Inl`, `Inr` và `Case`. Với các lần thất bại, ba quy tắc của @alg:typ-type-check cho các thông báo: một biến không biết, một phép áp dụng một hạng thức không phải hàm, và một đối số sai kiểu. Hạng thức cho phần cuối áp dụng `f` vào thành phần thứ nhất của cặp và giữ thành phần thứ hai.

```go file=examples/F4/stlc/stlc_test.go region=pair-map
term := Fun("f", Arrow(p, q), Fun("h", Prod(p, r),
    Pair(App(Var("f"), Fst(Var("h"))), Snd(Var("h")))))
want := Arrow(Arrow(p, q), Arrow(Prod(p, r), Prod(q, r)))
```

Phép thử `TestPairMap` kiểm tra rằng kiểu của `term` là `want`.
:::
