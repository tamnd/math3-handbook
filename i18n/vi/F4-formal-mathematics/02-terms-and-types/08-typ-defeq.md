---
title: Đẳng thức định nghĩa
source: content/F4-formal-mathematics/02-terms-and-types/08-typ-defeq.md
source_hash: "8603f52d"
translator: agent
reviewed_by: ""
---

Có những phương trình Lean chứng minh bằng `rfl`, và có những phương trình cần một chứng minh. Ranh giới giữa chúng không phải là ranh giới giữa các sự kiện dễ và khó: `n + 0 = n` là `rfl`, còn `0 + n = n` thì không. Mục này nói ranh giới đó nằm ở đâu, và vì sao.

## Bằng nhau nhờ tính toán

Lean tính toán với hạng thức bằng một vài quy tắc. Một tên định nghĩa bằng `def` có thể được thay bằng định nghĩa của nó. Một hàm `fun x => b` áp dụng vào `a` trở thành `b` với `a` thay cho `x`. Một hàm đệ quy nguyên thủy áp dụng vào một hạng thức dựng bằng một hàm tạo trở thành trường hợp cho hàm tạo đó. Hai hạng thức bằng nhau nhờ tính toán khi các quy tắc này đưa chúng về cùng một hạng thức.

::: definition def:typ-definitional-equality (Đẳng thức định nghĩa) {lean="none: a relation of the kernel, not a proposition of Lean"}
Hai hạng thức **bằng nhau theo định nghĩa** khi các quy tắc tính toán (mở một định nghĩa, áp dụng một `fun` vào đối số của nó, tính một hàm đệ quy nguyên thủy trên một hàm tạo) đưa chúng về cùng một hạng thức. Quan hệ này được gọi là **đẳng thức định nghĩa**. Nhân kiểm tra quyết định quan hệ này khi nó kiểm tra kiểu. Nếu `a` và `b` bằng nhau theo định nghĩa, thì `rfl : a = b`.
:::

@fig:typ-defeq-unfold cho thấy các bước với `2 + 2`. Phép cộng trên `ℕ` được định nghĩa bằng đệ quy theo đối số thứ hai, với `m + 0 = m` và `m + (n + 1) = (m + n) + 1`. Vậy `2 + 2` tính ra `4`, và `rfl` chứng minh `2 + 2 = 4`.

::: figure fig:typ-defeq-unfold {fig=f4-typ-defeq-unfold width=1.0}
Hạng thức `2 + 2` được tính từng bước. Đối số thứ hai `2` là `succ 1`, nên quy tắc cho `succ` được áp dụng và cho `succ (2 + 1)`. Cùng quy tắc đó cho `succ (succ (2 + 0))`, và quy tắc cho `0` cho `succ (succ 2)`, tức là `4`. Mỗi bước là một quy tắc tính toán.
:::

```lean
example : 2 + 2 = 4 := rfl
example (n : ℕ) : n + 0 = n := rfl
example (n : ℕ) : n + 1 = Nat.succ n := rfl
example : (fun x : ℕ => x * x) 7 = 49 := rfl
```

Ở dòng thứ hai `n` là một biến, vậy mà quy tắc cho `0` vẫn áp dụng được, vì nó chỉ nhìn vào đối số thứ hai. Cùng quy tắc đó không giúp gì với `0 + n`: đối số thứ hai là `n`, không phải `0` cũng không phải `succ` của một hạng thức nào, nên phép tính dừng lại.

```text
example (n : ℕ) : 0 + n = n := rfl
```

Lean từ chối dòng này với một lỗi.

```text
error: Type mismatch
  rfl
has type
  ?m.9 = ?m.9
but is expected to have type
  0 + n = n
```

Hạng thức `?m.9` là một chỗ trống mà Lean không điền được: không có hạng thức `a` nào làm cho `a = a` trùng với `0 + n = n` nhờ tính toán.

## Một chứng minh bằng quy nạp

Mệnh đề `0 + n = n` đúng với mọi `n`, nhưng chứng minh của nó cần quy nạp: hai vế bằng nhau với mỗi giá trị của `n`, nhưng không phải nhờ tính toán khi `n` chưa biết.

::: proposition prop:typ-zero-add (Số không ở bên trái)
Với mọi `n : ℕ`, `0 + n = n`.
:::

::: proof
Quy nạp theo `n`. Tại `0`, `0 + 0 = 0` nhờ tính toán. Nếu `0 + k = k`, thì `0 + (k + 1)` tính ra `(0 + k) + 1`, bằng `k + 1` theo giả thiết. Dưới dạng hạng thức, đây là `Nat.rec` với motive `fun n => 0 + n = n`, như trong @sec:typ-recursion; dưới dạng chứng minh bằng tactic, đó là `induction`.

```lean
theorem F4.zero_add (n : ℕ) : 0 + n = n :=
  Nat.rec (motive := fun n => 0 + n = n) rfl
    (fun _ ih => congrArg (· + 1) ih) n

theorem F4.zero_add' (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]
```
:::

::: lean prop:typ-zero-add
:::

Trong bước của chứng minh bằng hạng thức, `congrArg (· + 1) ih` có kiểu `0 + k + 1 = k + 1`, còn đích là `0 + (k + 1) = k + 1`. Hai kiểu khác nhau, nhưng chúng bằng nhau theo định nghĩa, nên nhân kiểm tra chấp nhận hạng thức. Phần lớn công việc của một trợ lý chứng minh dành cho những phép kiểm tra như vậy.

## Hai loại đẳng thức

Vậy Lean có hai loại đẳng thức. Đẳng thức định nghĩa là một quan hệ mà nhân kiểm tra quyết định bằng tính toán, và bạn không bao giờ chứng minh nó; bạn dùng nó, thường là mà không thấy nó. Đẳng thức `a = b` là một mệnh đề, một kiểu trong `Prop`, có các chứng minh: `rfl` khi hai vế bằng nhau theo định nghĩa, và một chứng minh dài hơn trong các trường hợp khác. Mỗi đẳng thức định nghĩa cho một chứng minh của mệnh đề, nhưng không phải chứng minh nào của mệnh đề cũng đến từ một đẳng thức định nghĩa.

Cách chọn định nghĩa làm dịch chuyển ranh giới. Nếu phép cộng được định nghĩa bằng đệ quy theo đối số thứ nhất, thì `0 + n = n` sẽ là `rfl` và `n + 0 = n` sẽ cần quy nạp. Mathlib phát biểu các phương trình nó cần thành các bổ đề, như `Nat.zero_add` và `Nat.add_zero`, để một chứng minh không phụ thuộc vào cách chọn đó. Hãy dùng `rfl` cho các phép tính, và dùng bổ đề cho các sự kiện.

## Quyết định bằng tính toán

Lệnh `#reduce` cho thấy kết quả của phép tính, và tactic `decide` chứng minh một mệnh đề mà tính đúng sai của nó tính được. Tactic này tìm một thuật toán cho mệnh đề, chạy nó trong nhân kiểm tra, và kiểm tra rằng câu trả lời là “đúng”.

```lean
#reduce (fun x : ℕ => x + 1) 2
#reduce fun n : ℕ => n + 0
example : 10 ∣ 100 := by decide
example : ∀ k < 5, k * k < 30 := by decide
```

```text
3
fun n => n
```

Một mệnh đề về mọi số tự nhiên không có thuật toán như vậy, và `decide` không chứng minh nó; đó là việc của quy nạp. Một phép tính cũng có thể quá dài đối với nhân kiểm tra. Nhân kiểm tra của Lean tính với chữ số ở dạng nhị phân, nên `2 ^ 64` tính nhanh, nhưng `decide` trên một mệnh đề có một nghìn trường hợp vẫn có thể hết thời gian. Chương 7 cho thấy những tactic làm công việc này theo cách tốt hơn.

::: check chk:typ-defeq
1. `rfl` chứng minh được những đẳng thức nào trong các đẳng thức sau: `3 * 1 = 3`, `1 * n = n` với `n : ℕ`, `n * 1 = n` với `n : ℕ`? Phép nhân trên `ℕ` được định nghĩa bằng đệ quy theo đối số thứ hai, với `m * 0 = 0` và `m * (n + 1) = m * n + m`.
2. Vì sao `rfl` không chứng minh `0 + n = n`, dù mệnh đề đúng với mỗi giá trị của `n`?
3. `decide` có chứng minh được `∀ n : ℕ, n + 0 = n` không? Vì sao?
:::
