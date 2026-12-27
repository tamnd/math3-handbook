---
title: Mệnh đề là kiểu
source: content/F4-formal-mathematics/02-terms-and-types/05-typ-propositions.md
source_hash: "d8b58ae7"
translator: agent
reviewed_by: ""
---

Một mệnh đề là một kiểu trong `Prop`, và một chứng minh là một hạng thức của kiểu đó. Mục này đọc mỗi phép nối của logic theo cách này. Khi đó các quy tắc của logic trở thành các quy tắc dựng hạng thức, và việc kiểm tra một chứng minh trở thành việc kiểm tra một kiểu.

## Phép kéo theo là một kiểu hàm

Một chứng minh của $p \to q$ biến một chứng minh của $p$ thành một chứng minh của $q$. Trong Lean đó là một hàm, và mệnh đề `p → q` là kiểu hàm từ `p` đến `q`. Để dùng chứng minh, hãy áp dụng nó; để tạo ra một chứng minh, hãy viết một `fun`.

```lean
example (p q : Prop) (hp : p) (hpq : p → q) : q := hpq hp
example (p q r : Prop) : (p → q) → (q → r) → p → r :=
  fun hpq hqr hp => hqr (hpq hp)
```

Dòng đầu là modus ponens: phép áp dụng `hpq hp` có kiểu `q`. Dòng thứ hai là quy tắc bắc cầu của phép kéo theo, và chứng minh của nó là hợp của hai hàm. Ở đây mũi tên vừa có nghĩa “kéo theo” vừa có nghĩa “hàm”, và Lean không phân biệt hai nghĩa đó.

::: definition def:typ-propositions-as-types (Mệnh đề là kiểu) {lean="none: a way to read the logic of Lean, not a declaration"}
**Mệnh đề là kiểu** là cách đọc trong đó mỗi mệnh đề $p$ là một kiểu, và một chứng minh của $p$ là một hạng thức kiểu $p$. Một mệnh đề là đúng khi kiểu của nó có một hạng thức, và là sai khi có một hạng thức kiểu $p \to$ `False`. Kiểm tra một chứng minh của $p$ là kiểm tra rằng một hạng thức có kiểu $p$.
:::

Cách đọc này còn được gọi là tương ứng Curry-Howard. Curry thấy nó cho các tiên đề của phép kéo theo vào những năm 1930, và Howard trình bày nó cho toàn bộ logic trực giác trong một bản thảo năm 1969 [@howard1980]. Trong Lean, đó không phải là một tương ứng giữa hai hệ: chỉ có một hệ, và logic là một phần của nó.

## Các phép nối

Mỗi phép nối là một kiểu, với các quy tắc để dựng một hạng thức của nó (phép *đưa vào*) và các quy tắc để dùng một hạng thức như vậy (phép *khử*). @fig:typ-connectives-table liệt kê chúng.

::: figure fig:typ-connectives-table {fig=f4-typ-connectives-table width=1.0}
Các phép nối như các kiểu. Với mỗi phép nối, bảng cho dạng Lean, một hạng thức chứng minh nó (phép đưa vào) và một cách dùng một chứng minh của nó (phép khử). Phép kéo theo và `∀` là các kiểu hàm, còn `∧` là một kiểu của các cặp. Kiểu `∨` có hai hàm tạo, và `False` không có hạng thức nào. Kiểu `¬p` là `p → False`, và `∃` là một kiểu của các cặp gồm một nhân chứng và một chứng minh.
:::

Một chứng minh của $p \wedge q$ là một cặp gồm một chứng minh của $p$ và một chứng minh của $q$. Bạn dựng nó bằng `And.intro hp hq`, hay bằng ngoặc `⟨hp, hq⟩`, và bạn tách nó ra bằng `h.1` và `h.2`.

```lean
#check @And.intro
example (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

```text
@And.intro : ∀ {a b : Prop}, a → b → a ∧ b
```

Một chứng minh của $p \vee q$ là một chứng minh của $p$ với nhãn “trái”, hoặc một chứng minh của $q$ với nhãn “phải”: `Or.inl hp` hoặc `Or.inr hq`. Để dùng nó, bạn đưa ra một chứng minh của đích trong mỗi trường hợp. Đó là quy tắc `Or.elim`, chứng minh bằng cách xét trường hợp của F1.

```lean
#check @Or.elim
example (p q : Prop) (h : p ∨ q) : q ∨ p :=
  h.elim (fun hp => Or.inr hp) (fun hq => Or.inl hq)
```

```text
@Or.elim : ∀ {a b c : Prop}, a ∨ b → (a → c) → (b → c) → c
```

Mệnh đề `False` là một kiểu không có hạng thức nào, nên nó không có chứng minh. Từ một chứng minh của `False` suy ra được mọi thứ: `False.elim h` có bất kỳ kiểu nào bạn yêu cầu. Phủ định không phải là một phép nối mới. Mệnh đề `¬p` được định nghĩa là `p → False`, một hàm biến một chứng minh của $p$ thành một chứng minh của `False`.

```lean
#print Not
example (p : Prop) (hp : p) : ¬¬p := fun hnp => hnp hp
example (p q : Prop) (hp : p) (hnp : ¬p) : q := (hnp hp).elim
example (p q : Prop) : p ∧ q ↔ q ∧ p :=
  ⟨fun h => ⟨h.2, h.1⟩, fun h => ⟨h.2, h.1⟩⟩
```

```text
@[implicit_reducible] def Not : Prop → Prop :=
fun a => a → False
```

Nhãn `@[implicit_reducible]` đặt mức độ sẵn lòng mở định nghĩa ra của Lean, và không thay đổi ý nghĩa của nó. Chứng minh của $\neg\neg p$ từ $p$ nhận một chứng minh `hnp` của $\neg p$, và áp dụng nó vào `hp`. Chiều ngược lại, $\neg\neg p \to p$, không có chứng minh theo các quy tắc của mục này, vì một hàm vào `False` không chứa chứng minh nào của $p$ để lấy ra. Lean chứng minh nó bằng `Classical.em`, luật bài trung, suy ra từ tiên đề chọn (Chương 3). Một phép tương đương `p ↔ q` là một cặp gồm hai phép kéo theo.

Một chứng minh của $\exists x, P\,x$ là một cặp gồm một nhân chứng $a$ và một chứng minh của $P\,a$. Để dùng nó, bạn lấy nhân chứng và chứng minh ra khỏi cặp, bằng `match` hay bằng `obtain` trong một chứng minh bằng tactic.

```lean
example : ∃ n : ℕ, n + n = 6 := ⟨3, rfl⟩
example (P : ℕ → Prop) (h : ∃ n, P n ∧ P (n + 1)) : ∃ n, P n :=
  match h with
  | ⟨n, hn, _⟩ => ⟨n, hn⟩
```

Phép nối cuối cùng là `∀`. Một chứng minh của `∀ x, P x` là một hàm phụ thuộc (@sec:typ-dependent), và bạn dùng nó bằng phép áp dụng.

## Tactic dựng hạng thức

Các chứng minh bằng tactic của F1 cũng dựng hạng thức. Mỗi tactic thêm một phần của một hạng thức, và cuối cùng Lean kiểm tra toàn bộ hạng thức với mệnh đề. Lệnh `#print` cho thấy hạng thức đó.

```lean
theorem F4.and_swap (p q : Prop) (h : p ∧ q) : q ∧ p := by
  constructor
  · exact h.2
  · exact h.1

#print F4.and_swap
```

```text
theorem F4.and_swap : ∀ (p q : Prop), p ∧ q → q ∧ p :=
fun p q h => ⟨h.right, h.left⟩
```

Tactic `constructor` đã chọn `And.intro`, và mỗi `exact` điền một đối số. Chương 3 nghiên cứu tactic dưới góc nhìn này.

## Tính không phân biệt chứng minh

Một kiểu trong `Type` có thể có nhiều hạng thức khác nhau, và sự khác nhau đó quan trọng: `2 : ℕ` và `3 : ℕ` không phải cùng một số. Một mệnh đề cũng có thể có nhiều chứng minh, nhưng trong Lean chúng đều bằng nhau. Đây là **tính không phân biệt chứng minh**: với `p : Prop`, hai hạng thức bất kỳ `h₁ h₂ : p` đều bằng nhau.

::: proposition prop:typ-proof-irrelevance (Tính không phân biệt chứng minh)
Với mỗi `p : Prop` và mọi `h₁ h₂ : p`, `h₁ = h₂`.
:::

::: proof
Chứng minh là `rfl`. Nhân kiểm tra coi hai chứng minh bất kỳ của cùng một mệnh đề là cùng một hạng thức, nên đẳng thức đúng theo định nghĩa.

```lean
example (p : Prop) (h₁ h₂ : p) : h₁ = h₂ := rfl
#check @proof_irrel
```

```text
@proof_irrel : ∀ {a : Prop} (h₁ h₂ : a), h₁ = h₂
```
:::

::: lean prop:typ-proof-irrelevance
:::

Quy tắc này có ích. Các hạng thức của `Fin 3` là các cặp gồm một số và một chứng minh rằng số đó nhỏ hơn 3. Theo tính không phân biệt chứng minh, hai cặp như vậy bằng nhau khi các số của chúng bằng nhau, bất kể các chứng minh. Không có quy tắc này, `Fin 3` có thể có nhiều hơn ba hạng thức.

## Một bộ kiểm tra kiểu

Kiểm tra một chứng minh là tính kiểu của một hạng thức và so sánh nó với mệnh đề. Với các hạng thức dựng từ biến, `fun` và phép áp dụng, phép tính tuân theo ba quy tắc, mỗi quy tắc cho một dạng. Một *ngữ cảnh* $\Gamma$ liệt kê các biến trong phạm vi cùng kiểu của chúng.

::: algorithm alg:typ-type-check (Kiểm tra kiểu các hạng thức đơn giản)
1. cho một ngữ cảnh $\Gamma$ và một hạng thức $t$
2. nếu $t$ là một biến $x$, trả về kiểu của $x$ trong $\Gamma$, hoặc thất bại nếu $x$ không có trong $\Gamma$
3. nếu $t$ là `fun (x : A) => b`
4. | kiểm tra $b$ trong $\Gamma$ có thêm $x : A$, và nhận được kiểu $B$ của nó
5. | trả về $A \to B$
6. nếu $t$ là một phép áp dụng $f\,u$
7. | kiểm tra $f$, và nhận được kiểu $F$ của nó; kiểm tra $u$, và nhận được kiểu $A$ của nó
8. | nếu $F$ là $A \to B$ với $A$ này, trả về $B$; nếu không thì thất bại
:::

Chương trình `examples/F4/stlc` làm việc này bằng Go, cho các kiểu đơn giản: các kiểu cơ sở $p, q, r, \dots$, mũi tên, tích $\times$ và tổng $+$. Các cặp, các phép chiếu, `inl`, `inr` và `case` có các quy tắc cùng dạng. Ba quy tắc trên là các dòng sau.

```go file=examples/F4/stlc/stlc.go region=fun-app
case "var": // a variable has the type that the context gives it
    if a, ok := g[t.Name]; ok {
        return a, nil
    }
    return nil, fmt.Errorf("unknown variable %s", t.Name)
case "fun": // fun (x : A) => body has type A -> B if body : B when x : A
    b, err := Check(g.with(t.Name, t.Ann), t.A)
    if err != nil {
        return nil, err
    }
    return Arrow(t.Ann, b), nil
case "app": // f u has type B if f : A -> B and u : A
    f, err := Check(g, t.A)
    if err != nil {
        return nil, err
    }
    u, err := Check(g, t.B)
    if err != nil {
        return nil, err
    }
    if f.Kind != "->" {
        return nil, fmt.Errorf("%s is not a function type", f)
    }
    if !Equal(f.Left, u) {
        return nil, fmt.Errorf("argument has type %s but %s is expected", u, f.Left)
    }
    return f.Right, nil
```

Hãy đọc các kiểu cơ sở như các mệnh đề, khi đó bộ kiểm tra kiểm tra các chứng minh trong logic của $\to$, $\wedge$ và $\vee$. Hạng thức `fun (x : p) => fun (y : q) => x` nhận kiểu $p \to q \to p$, nên nó là một chứng minh của hằng đúng đó. Các phép thử của chương trình kiểm tra năm chứng minh như vậy, và năm hạng thức sai, mỗi hạng thức bị từ chối kèm một thông báo. Nhân kiểm tra của Lean làm cùng công việc này, với nhiều dạng hạng thức hơn, cùng các vũ trụ và các kiểu quy nạp. Chương 3 nói nhân kiểm tra kiểm tra những gì.

::: check chk:typ-propositions
1. Hãy cho một hạng thức có kiểu `(p → q) → ¬q → ¬p`.
2. Kiểu của `fun (h : p ∧ q) => h.1` là gì?
3. Vì sao không hạng thức nào của `Prop` phân biệt được hai chứng minh của một mệnh đề?
:::
