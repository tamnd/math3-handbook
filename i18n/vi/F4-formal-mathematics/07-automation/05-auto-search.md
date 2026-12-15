---
title: Logic và tìm kiếm
source: content/F4-formal-mathematics/07-automation/05-auto-search.md
source_hash: "c9d4842a"
translator: agent
reviewed_by: ""
---

Các tactic cho tới giờ quyết định một lớp mục tiêu cố định. Các tactic của mục này tìm kiếm: chúng áp dụng các quy tắc cho mục tiêu, tách nó ra, và quay lui khi một nhánh thất bại. Chúng chứng minh được các mục tiêu có nhiều dạng, nhưng một lần thất bại không có nghĩa là mục tiêu sai.

## tauto

Tactic `tauto` chứng minh các hằng đúng của logic mệnh đề, những công thức của F1, @sec:tautologies đúng với mọi giá trị chân lý của các chữ cái của chúng. Các chữ cái có thể đại diện cho mệnh đề bất kỳ:

```lean
example (p q : Prop) : (p → q) → (¬ q → ¬ p) := by tauto
example (p q r : Prop) : (p ∨ q) ∧ r ↔ (p ∧ r) ∨ (q ∧ r) := by tauto
example (p q : Prop) : (p → q) ∨ (q → p) := by tauto
```

Mục tiêu thứ ba cần logic cổ điển, và `tauto` dùng nó. `tauto` tách các giả thiết và mục tiêu thành các phần của chúng, và đóng mỗi nhánh bằng một giả thiết. Logic mệnh đề quyết định được, nên trên những mục tiêu như vậy `tauto` thành công khi và chỉ khi mục tiêu là một hằng đúng. Trên $(p \to q) \to (q \to p)$ nó thất bại với `Tactic tauto failed`, và các giá trị chân lý $p$ sai, $q$ đúng cho thấy vì sao.

## aesop

Tactic `aesop` tìm một chứng minh bằng một tập quy tắc [@limperg2023aesop]. Một quy tắc tác động lên một mục tiêu và cho không, một hoặc nhiều mục tiêu mới. Có ba loại:

- các quy tắc chuẩn hóa chạy trước trên mỗi mục tiêu. Quy tắc chính là `simp_all`, quy tắc này rút gọn mục tiêu và mọi giả thiết bằng nhau;
- các quy tắc an toàn không bao giờ làm mất một mục tiêu chứng minh được, như tách `p ∧ q` thành `p` và `q`, hay đưa vào một biến. Aesop áp dụng chúng mà không quay lui;
- các quy tắc không an toàn có thể dẫn vào ngõ cụt, như áp dụng một bổ đề mà các giả thiết của nó có thể sai. Mỗi quy tắc có một xác suất thành công, như 50%.

Aesop giữ một cây các mục tiêu, như ở @fig:auto-aesop-search. Ở mỗi bước, nó mở rộng mục tiêu mở có xác suất cao nhất, trong đó xác suất của một mục tiêu là tích các xác suất của những quy tắc không an toàn đã dẫn tới nó. Đây là một phép tìm kiếm tốt nhất trước. Nó kết thúc khi gốc được chứng minh: một quy tắc nào đó áp dụng cho gốc để lại các mục tiêu mà tất cả đều được chứng minh theo cùng cách.

::: figure fig:auto-aesop-search {fig=f4-auto-aesop-search width=1.0}
Một cây tìm kiếm của `aesop`. Mỗi ô là một mục tiêu, và mỗi mũi tên là một quy tắc cùng xác suất của nó. Phép tìm kiếm mở rộng mục tiêu mở có xác suất cao nhất trước: ở đây mục tiêu bên trái, với 0.5, thất bại, và phép tìm kiếm đi tiếp với mục tiêu có xác suất 0.25, mục tiêu này được đóng. Các quy tắc an toàn không có số, vì phép tìm kiếm không bao giờ quay lại chúng.
:::

Giống như `simp?`, `aesop?` in ra chứng minh mà nó tìm được dưới dạng một kịch bản tactic:

```lean
example {α : Type*} (s t : Set α) (x : α) (h : x ∈ s) : x ∈ s ∪ t := by
  simp_all only [Set.mem_union, true_or]
example {α : Type*} (p q : α → Prop) (h : ∀ x, p x → q x) (a : α) (ha : p a) :
    ∃ x, q x := by
  apply Exists.intro
  · apply h
    exact ha
```

Đây là các kịch bản mà `aesop?` đã in ra cho hai mục tiêu. Ở kịch bản thứ hai, `apply Exists.intro` để ngỏ nhân chứng dưới dạng một biến meta. Rồi `apply h` để lại mục tiêu `p ?w`, và `exact ha` cố định nhân chứng là `a`. Mathlib thêm các quy tắc của riêng nó: một bổ đề được đánh dấu `@[aesop safe]` hoặc `@[aesop unsafe 50%]` gia nhập tập quy tắc, như một bổ đề simp gia nhập tập simp.

Aesop có thể thất bại ở những chỗ mà một bước nhỏ sẽ giúp được. Trên mục tiêu `s ∩ u ⊆ t ∩ u`, với `h : s ⊆ t`, nó dừng lại với `failed to prove the goal after exhaustive search`, dù mục tiêu là một bổ đề của Mathlib. Sau `intro x hx`, `aesop` chứng minh được nó. Các quy tắc của nó không chạm tới các phần tử của các tập cho tới khi `intro` đặt tên cho một phần tử.

## grind

Tactic `grind` thu thập các sự kiện trong các giả thiết và phủ định của mục tiêu, và tìm một mâu thuẫn. Trung tâm của nó là bao đóng đồng dư [@nelson1980]. Nó giữ các hạng thức trong các lớp gồm những hạng thức đã biết là bằng nhau, và nó gộp các lớp theo hai quy tắc. Một giả thiết $s = t$ gộp lớp của $s$ và lớp của $t$. Nếu $s$ và $t$ ở cùng một lớp, thì $f(s)$ và $f(t)$ cũng vậy. Đây là một ví dụ:

```lean
example (f : ℕ → ℕ) (a b c : ℕ) (h1 : f a = b) (h2 : f b = c) (h3 : a = b) :
    f c = c := by grind
```

Theo `h3`, $a$ và $b$ ở cùng một lớp, và theo `h1`, $f(a)$ cũng vậy. Vì $a$ và $b$ bằng nhau, $f(a)$ và $f(b)$ bằng nhau, và theo `h2` lớp nhận thêm $c$. Bây giờ lớp chứa $a, b, c, f(a), f(b)$. Vì $c$ và $a$ bằng nhau, $f(c)$ gia nhập lớp của $f(a)$, nên $f(c) = c$. Điều này mâu thuẫn với phủ định của mục tiêu $f(c) \ne c$.

Quanh trung tâm này, `grind` có các bộ giải cho số học tuyến tính trên `ℤ` và trên các trường sắp thứ tự, cho các vành giao hoán, và nhiều hơn nữa. Nó cũng lấy thể hiện của các bổ đề được đánh dấu `@[grind]` khi các mẫu của chúng xuất hiện trong số các hạng thức. Tài liệu của `grind` tại phiên bản cố định nói rằng bộ giải của nó cho số học nguyên tuyến tính là đầy đủ, và Mục 7.6 cho thấy một mục tiêu mà `grind` chứng minh được còn `omega` thì không.

```lean
example (x y : ℤ) (h1 : x ≤ y) (h2 : y < x + 1) : x = y := by grind
example (xs : List ℕ) (h : xs ≠ []) : 0 < xs.length := by grind
```

`grind?` in ra một lời gọi `grind only [...]` với các bổ đề mà nó đã dùng. Từ thư viện, `grind` chỉ dùng các bổ đề được đánh dấu cho nó. Nó thất bại trên $\sin^2 x + \cos^2 x = 1$, đẳng thức mà `simp` chứng minh được bằng một bổ đề simp của Mathlib.

## fun_prop và tính liên tục

Tactic `fun_prop` chứng minh các tính chất của hàm đóng với phép hợp thành: tính liên tục, tính khả vi, tính đo được. Nó tách hàm thành các phần của nó, và dùng các bổ đề cho mỗi phần và cho mỗi cách ghép các phần.

```lean
example : Continuous (fun x : ℝ => x ^ 2 + Real.sin x) := by fun_prop
example : Differentiable ℝ (fun x : ℝ => x ^ 2 + Real.sin x) := by fun_prop
example : Continuous (fun x : ℝ => Real.exp (x ^ 2) * Real.cos x) := by fun_prop
```

Khi một phần cần một điều kiện, `fun_prop` nói đó là điều kiện nào:

```text
example : Continuous (fun x : ℝ => 1 / x) := by fun_prop
error: `fun_prop` was unable to prove `Continuous fun x => 1 / x`

Issues:
  Failed to prove necessary assumption `∀ (x : ℝ), x ≠ 0` when applying theorem `Continuous.div₀`.
```

Hàm $1/x$ không liên tục tại $0$ theo nghĩa của Mathlib, nơi $1/0 = 0$. Tactic cũ hơn `continuity` làm cùng công việc như `fun_prop` cho tính liên tục, bằng một phép tìm kiếm với `aesop`. Nó chậm hơn, và mã mới dùng `fun_prop`.

::: check chk:auto-search
1. `(p → q) → (¬ p → ¬ q)` có phải là một hằng đúng không? `tauto` làm gì với nó?
2. Trong ví dụ của `grind` ở trên, bạn được những lớp hạng thức nào khi bỏ `h3`? Mục tiêu có còn chứng minh được không?
3. Vì sao `aesop` có thể thất bại trên một mục tiêu đúng, trong khi `tauto` không thể thất bại trên một hằng đúng?
:::
