---
title: Lean kiểm tra những gì
source: content/F1-proofs/12-lean-proofs/06-what-lean-checks.md
source_hash: "9e36d6d7"
translator: agent
reviewed_by: ""
---

Khi Lean chấp nhận một chứng minh, mỗi bước của nó đều suy ra từ các quy tắc của logic, các định nghĩa và các tiên đề. Không bước nào bị bỏ qua, và không trường hợp nào bị quên. Điều này vượt xa những gì một người đọc kiểm tra được bằng tay. Nhưng Lean kiểm tra chứng minh của mệnh đề mà bạn đã viết. Nó không kiểm tra rằng mệnh đề nói đúng điều bạn muốn nói. Mục này cho thấy Lean kiểm tra những gì, và bốn cách mà một chứng minh đúng lại chứng minh nhầm điều.

## Các tiên đề đứng sau một chứng minh

Lệnh `#print axioms` liệt kê các tiên đề mà một định lý dùng, qua mọi bổ đề mà chứng minh của nó dùng. Ở đây ta áp dụng nó cho `exists_prime_gt`, định lý của @exr:pc-lean-euclid: với mỗi $n$ có một số nguyên tố $p$ với $n < p$. Chứng minh đầy đủ của nó nằm trong phần lời giải của Chương 9.

```lean
#print axioms exists_prime_gt
```

```text
'exists_prime_gt' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Đây là ba tiên đề chuẩn của Mathlib. Tiên đề `propext` nói rằng hai mệnh đề tương đương thì bằng nhau, `Classical.choice` là tiên đề chọn, và `Quot.sound` là quy tắc cho các tập thương, mà Chương 6 đã xây dựng từ các lớp tương đương. Mathlib dùng chúng ở khắp nơi, và một chứng minh chỉ dùng ba tiên đề này là hoàn chỉnh.

Một chứng minh dùng `sorry` thì không hoàn chỉnh. Lean chấp nhận tệp kèm một cảnh báo, và `#print axioms` cho thấy chỗ hổng:

```lean
theorem bad_sorry (n : ℕ) : n * n = n + n := by sorry
#print axioms bad_sorry
```

```text
'bad_sorry' depends on axioms: [sorryAx]
```

Tiên đề `sorryAx` chứng minh mọi mệnh đề, kể cả các mệnh đề sai: mệnh đề ở trên sai với $n = 1$. Vì thế việc kiểm tra đầu tiên với một chứng minh Lean là nó không có `sorry` và không có cảnh báo nào về nó.

## Một mệnh đề nói ít hơn tên của nó

Tên của một định lý chỉ là một cái tên. Lean không đọc nó.

```lean
theorem infinitely_many_primes : ∃ p : ℕ, p.Prime := ⟨2, Nat.prime_two⟩
```

Lean chấp nhận định lý này, vì 2 là số nguyên tố. Nhưng mệnh đề chỉ nói rằng có một số nguyên tố. Một phát biểu về tính vô hạn của các số nguyên tố phải nói rằng với mỗi $n$ có một số nguyên tố lớn hơn $n$, như `exists_prime_gt` nói, hoặc rằng tập các số nguyên tố là vô hạn. @fig:statement-intent đặt hai mệnh đề cạnh nhau.

::: figure fig:statement-intent {fig=f1-statement-intent width=1.0}
Hai mệnh đề mà Lean chấp nhận. (a) Định lý tên là `infinitely_many_primes` chỉ phát biểu $\exists p$, $p$ là số nguyên tố, và số nguyên tố 2 là một chứng minh. (b) Định lý `exists_prime_gt` phát biểu $\forall n \; \exists p$, $n < p$ và $p$ là số nguyên tố. Chỉ (b) nói rằng có vô hạn số nguyên tố.
:::

## Các giả thiết không thể đồng thời đúng

Một định lý có các giả thiết mâu thuẫn chứng minh được mọi thứ.

```lean
theorem odd_bad (n : ℕ) (h1 : n < 3) (h2 : 5 < n) : n = 100 := by
  omega
```

Không số tự nhiên nào vừa nhỏ hơn 3 vừa lớn hơn 5, nên định lý đúng với mỗi $n$, theo cách mà “nếu $P$ thì $Q$” đúng khi $P$ sai (Chương 1). Một định lý như vậy đúng và vô dụng. Lỗi thường khó thấy hơn, chẳng hạn một giả thiết `0 < x` đi cùng với `x < 0` ẩn trong một định nghĩa. Khi chứng minh của một mệnh đề khó ngắn một cách đáng ngờ, hãy kiểm tra rằng các giả thiết của nó có thể đồng thời đúng, bằng cách đưa ra một ví dụ thỏa mãn tất cả chúng.

## Các phép toán khác với trên giấy

Trong Lean, mỗi hàm đều được định nghĩa với mọi đầu vào. Vì thế phép trừ trên $\mathbb{N}$ và phép chia phải cho một giá trị nào đó trong những trường hợp mà trên giấy ta nói “không xác định”.

```lean
#eval (2 : ℕ) - 5      -- 0
#eval (7 : ℕ) / 2      -- 3
#eval (1 : ℚ) / 0      -- 0
```

Phép trừ trên $\mathbb{N}$ dừng lại ở 0, phép chia trên $\mathbb{N}$ bỏ đi số dư, và phép chia cho 0 cho kết quả 0. Đây là các định nghĩa, không phải lỗi, và chúng làm cho nhiều bổ đề được phát biểu đơn giản hơn. Nhưng một mệnh đề có thể đúng trong Lean và sai trên giấy, hoặc ngược lại. Chẳng hạn, `a - b + b = a` sai trong $\mathbb{N}$ với $a = 2$ và $b = 5$, và nó đúng khi có giả thiết `b ≤ a`:

```lean
theorem sub_add_cancel' (a b : ℕ) (h : b ≤ a) : a - b + b = a := by
  omega
```

Khi một mệnh đề có phép trừ hay phép chia, hãy kiểm tra các trường hợp mà trên giấy không cho phép.

## Các định nghĩa khác với ý định

Một định nghĩa có thể sai theo cùng cách như một mệnh đề. Sau đây là một định nghĩa số nguyên tố chép lại lời “các ước của nó chỉ là 1 và chính nó”:

```lean
def MyPrime (p : ℕ) : Prop := ∀ d, d ∣ p → d = 1 ∨ d = p

example : MyPrime 1 := by
  intro d hd
  left
  exact Nat.dvd_one.mp hd
```

Số 1 thỏa mãn định nghĩa, nhưng 1 không phải là số nguyên tố. Lời định nghĩa đã quên điều kiện $p \geq 2$: một số nguyên tố là một số tự nhiên $p \geq 2$ mà các ước dương của nó chỉ là 1 và $p$ (@def:prime). Mỗi định lý về `MyPrime` giờ là một định lý về một tập số khác. Một cách thử một định nghĩa là chứng minh rằng nó khớp với định nghĩa của Mathlib, hoặc kiểm tra nó trên các trường hợp nhỏ: 0, 1, 2, 4.

::: check chk:lp-checks
1. Mệnh đề `∀ n : ℕ, n - 1 < n` có đúng trong Lean không? Nếu không, hãy đưa ra một phản ví dụ, và sửa mệnh đề.
2. Hãy viết một mệnh đề trong Lean, cùng tên của nó, mà Lean chứng minh được ngay và nói ít hơn tên của nó.
3. `MyPrime` chấp nhận số nào không phải là số nguyên tố? Số 0 có được chấp nhận không?
:::
