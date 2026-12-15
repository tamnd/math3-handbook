---
title: Chứng minh trong Lean
source: content/F1-proofs/03-proofs/07-proofs-in-lean.md
source_hash: "13925a23"
translator: agent
reviewed_by: ""
---

Mục này viết một số chứng minh của chương bằng Lean. Hãy đọc chậm các đoạn mã, và so sánh mỗi dòng với chứng minh trên giấy. Bây giờ bạn chưa cần chạy chúng. Trong Lean, một chứng minh ở chế độ tactic là một danh sách các lệnh, gọi là các tactic, đứng sau từ `by`. Mỗi tactic thay đổi phần còn phải chứng minh.

## Mục tiêu và ngữ cảnh

Ở mỗi thời điểm của một chứng minh, Lean cho thấy hai thứ: ngữ cảnh, tức là danh sách các đối tượng và giả thiết mà bạn có, và mục tiêu, tức là điều bạn còn phải chứng minh. Mục tiêu đứng sau dấu `⊢`. @fig:pf-lean-goal cho thấy hai thứ đó với tổng của hai số nguyên chẵn.

::: figure fig:pf-lean-goal {fig=f1-lean-goal-view width=0.9}
Ngữ cảnh và mục tiêu trong Lean. (a) Sau `intro`: hai số nguyên, hai giả thiết, và mục tiêu `Even (m + n)`. (b) Sau `rcases` trên cả hai giả thiết: các số nguyên $r$ và $s$, và mục tiêu trong đó $m$ và $n$ đã được thay thế.
:::

Mathlib, thư viện toán học của Lean, có các từ `Even` và `Odd`. Nó viết `Even n` là “có một $r$ sao cho $n = r + r$”, tức là $n = 2r$ dưới một dạng khác. Nó viết `Odd n` là “có một $k$ sao cho $n = 2k + 1$”, như @def:odd.

## intro, rcases và exact

Sau đây là @prop:sum-of-odds-even trong Lean.

```lean
example : ∀ m n : ℤ, Odd m → Odd n → Even (m + n) := by
  intro m n hm hn
  rcases hm with ⟨k, hk⟩
  rcases hn with ⟨l, hl⟩
  exact ⟨k + l + 1, by omega⟩
```

Từng dòng một:

1. `intro m n hm hn` là “cho $m$ và $n$ là các số nguyên, và giả sử chúng lẻ”. Nó chuyển cụm “với mọi” và các giả thiết của mục tiêu vào ngữ cảnh.
2. `rcases hm with ⟨k, hk⟩` tách giả thiết “$m$ lẻ” ra. Nó cho một nhân chứng `k` và sự kiện `hk : m = 2 * k + 1`. Đây là câu “theo @def:odd, có một số nguyên $k$ sao cho $m = 2k + 1$”.
3. Dòng tiếp theo làm điều tương tự với $n$, dùng chữ `l`. Lean cũng cần hai chữ khác nhau (@pit:pf-same-letter).
4. `exact ⟨k + l + 1, by omega⟩` đưa ra nhân chứng $k + l + 1$ cho “$m + n$ chẵn”, cùng một chứng minh của đẳng thức $m + n = (k + l + 1) + (k + l + 1)$. Tactic `omega` chứng minh các đẳng thức và bất đẳng thức loại này về số nguyên, từ các giả thiết `hk` và `hl`.

Từ `exact` nói: đây là một chứng minh đầy đủ của mục tiêu. Nếu chứng minh không khớp với mục tiêu, Lean báo lỗi, và chứng minh không được chấp nhận.

## apply

Tactic `apply` dùng một định lý có kết luận khớp với mục tiêu. Các mục tiêu còn lại là các giả thiết của định lý đó. Trong Mathlib, `Odd.mul` nói rằng tích của hai số lẻ là số lẻ, như @prop:pf-odd-product.

```lean
example (n : ℤ) (h : Odd n) : Odd (n * n) := by
  apply Odd.mul
  · exact h
  · exact h
```

Sau `apply Odd.mul` có hai mục tiêu, `Odd n` và `Odd n`, mỗi mục tiêu cho một thừa số. Mỗi dấu chấm `·` mở đầu chứng minh của một mục tiêu.

## Các trường hợp

Tactic `rcases` cũng tách một mệnh đề “hoặc” thành các trường hợp. Mathlib chứng minh @prop:even-or-odd dưới tên `Int.even_or_odd`. Sau đây là @prop:pf-consecutive-product, với hai trường hợp của @fig:pf-cases-tree.

```lean
example (n : ℤ) : Even (n * (n + 1)) := by
  rcases Int.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
  · exact ⟨k * (2 * k + 1), by rw [hk]; ring⟩
  · exact ⟨(2 * k + 1) * (k + 1), by rw [hk]; ring⟩
```

Thanh dọc `|` ngăn cách hai trường hợp. Trong trường hợp thứ nhất `hk : n = k + k`, và trong trường hợp thứ hai `hk : n = 2 * k + 1`. Tactic `rw [hk]` đặt vế phải của `hk` vào chỗ của $n$, và `ring` chứng minh đẳng thức bằng các quy tắc của đại số.

## Phản đảo và phản chứng

Tactic `by_contra h` mở đầu một chứng minh bằng phản chứng. Nó thêm phủ định của mục tiêu vào ngữ cảnh dưới tên `h`, và mục tiêu mới là `False`. Sau đây là chiều khó của @prop:square-even-iff.

```lean
example (n : ℤ) (h : Even (n ^ 2)) : Even n := by
  by_contra hn
  rw [Int.not_even_iff_odd] at hn
  have h2 : Odd (n ^ 2) := hn.pow
  rw [← Int.not_even_iff_odd] at h2
  exact h2 h
```

Dòng thứ hai biến “$n$ không chẵn” thành “$n$ lẻ”, như @prop:even-or-odd làm trên giấy. Dòng thứ ba nói rằng bình phương của một số lẻ là số lẻ. Dòng thứ tư biến điều này thành “$n^2$ không chẵn”, và dòng cuối ghép nó với `h`, giả thiết nói rằng $n^2$ chẵn. Một mệnh đề cùng với phủ định của nó chứng minh `False`.

Định lý của @sec:proof-by-contradiction có trong Mathlib dưới tên `irrational_sqrt_two`. Phát biểu của nó là `Irrational √2`, trong đó `Irrational x` có nghĩa là $x$ không bằng bất kỳ số hữu tỉ nào. Chứng minh của nó trong Mathlib dùng những sự thật tổng quát hơn về số nguyên tố.

## Một phản ví dụ

Trong Lean, một phản ví dụ là một chứng minh của một phủ định. Mục tiêu `¬ ∀ n, ...` có nghĩa là “nếu điều này đúng với mọi $n$ thì `False`”. Vậy ta giả sử mệnh đề đó, và áp dụng nó cho phản ví dụ.

```lean
example : ¬ ∀ n : ℕ, Nat.Prime (n ^ 2 + n + 41) := by
  intro h
  have h40 := h 40
  norm_num at h40
```

Ở đây `h 40` nói rằng $40^2 + 40 + 41$ là số nguyên tố. Tactic `norm_num` tính số này, tìm ra thừa số 41, và nhờ đó biến `h40` thành `False`. Đây là @ex:pf-euler-fails trong ba dòng.

::: check chk:pf-lean
1. Trong đoạn mã thứ nhất, ngữ cảnh và mục tiêu là gì sau dòng `rcases hn with ⟨l, hl⟩`?
2. Trong đoạn mã thứ nhất, hãy đổi phát biểu thành `Even (m - n)`. Dòng nào cũng phải thay đổi, và thay đổi thế nào?
3. Trong đoạn mã có `apply`, vì sao có hai mục tiêu sau `apply Odd.mul`?
:::
