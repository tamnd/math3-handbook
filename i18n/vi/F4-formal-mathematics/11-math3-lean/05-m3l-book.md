---
title: Từ sách sang Lean và quay lại
source: content/F4-formal-mathematics/11-math3-lean/05-m3l-book.md
source_hash: "e6bf831a"
translator: agent
reviewed_by: ""
---

Mục này theo các liên kết theo cả hai chiều: từ một phát biểu của sách tới dạng Lean của nó, và từ `book.json` quay lại tệp PDF mà bạn đọc.

## Một phát biểu và liên kết của nó

Trong Markdown của A1, định lý về hạng và số khuyết cho ánh xạ tuyến tính là một khối có nhãn, và không có gì hơn:

```markdown
::: theorem thm:rank-nullity-maps (Rank-nullity theorem)
Let $V$ be a vector space of finite dimension, and let $T \colon V \to W$ be linear. ...
:::
```

Trong `book.json` tại điểm ghim, nhãn `thm:rank-nullity-maps` thuộc về định lý `Math3.A1.finrank_eq_finrank_ker_add_finrank_range`, các dòng 164 tới 172 của `Math3/A1/Ch06LinearMaps.lean`, với trạng thái `proved`. Khi sách được dựng, tệp PDF in một dấu nhỏ và tên này sau định lý, và phụ lục các phát biểu hình thức liệt kê nó.

Công cụ `mhb check` của sổ tay kiểm tra các liên kết từ phía văn bản. Mỗi định nghĩa, định lý, mệnh đề, bổ đề và hệ quả cần một liên kết trong `book.json` hoặc một lý do `lean="none: ..."`. Thiếu một liên kết là một cảnh báo, vì mã Lean theo sau văn bản và có thể đến sau. Một liên kết mà khai báo của nó có `sorry` hoặc một tiên đề khác là một lỗi ở cấp phổ thông và đại học. Nhiều phát biểu của tập này nói về chính Lean, nên chúng mang lý do, như @def:m3l-tie cho thấy.

## Một bài tập từ sách sang Lean

Một bài tập có dấu `lean=true` có ba dạng, và một nhãn nối chúng lại. @fig:m3l-exercise-flow theo bài tập `exr:eig-commuting` của A1.

::: figure fig:m3l-exercise-flow {fig=f4-m3l-exercise-flow width=1.0}
Một bài tập ở ba nơi. Sách phát biểu nó bằng lời. Thư viện `Exercises` phát biểu nó như một `def` kiểu `Prop` có nhãn, bên cạnh một khung với `sorry`. Thư viện `Solutions` chứng minh nó, với cùng nhãn. `book.json` có hai mục cho nhãn: một bài tập với trạng thái `stated`, và một lời giải với trạng thái `proved`.
:::

Đây là cùng khuôn mẫu đó cho một bài tập nhỏ, trong một tệp đã được kiểm tra tại điểm ghim. Phát biểu mang nhãn. Khung, thứ không mang nhãn, chứa `sorry`.

```lean
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring
import Math3.Core

namespace Math3.Exercises.F4

/-- **Exercise (sum of odd numbers).** The first `n` odd numbers add up to `n ^ 2`. -/
@[book "exr:m3l-odd-sum"]
def OddSum : Prop :=
  ∀ n : ℕ, ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2

end Math3.Exercises.F4
```

```text
/-- Replace `sorry` by your proof. -/
theorem oddSum : OddSum := by
  sorry
```

Lời giải nằm trong một thư viện khác và một không gian tên khác, và nó mang nhãn của bài tập.

```lean
namespace Math3.Solutions.F4

@[book "exr:m3l-odd-sum"]
theorem oddSum : Math3.Exercises.F4.OddSum := by
  intro n
  induction n with
  | zero => simp
  | succ k ih => rw [Finset.sum_range_succ, ih]; ring

end Math3.Solutions.F4
```

`checkaxioms` chấp nhận khung, vì nó nằm trong `Exercises` và không có nhãn. Nó sẽ từ chối phát biểu hoặc lời giải nếu một trong hai dùng `sorry`.

## Làm các bài tập

Để làm các bài tập của một tập trong Lean, hãy clone math3-lean, chạy `lake exe cache get` để tải Mathlib đã biên dịch, và chạy `lake build` một lần. Sau đó mở tệp của chương trong `Math3/Exercises/`, thay một `sorry` bằng chứng minh của bạn, và kiểm tra nó bằng `#print axioms`. Các lời giải nằm trong `Math3/Solutions/`. Chỉ đọc một lời giải sau khi bạn đã thử.

## Các liên kết đi xa tới đâu

@fig:m3l-coverage đếm, cho mỗi tập có thư viện, các phát biểu hình thức của văn bản và các liên kết của chúng tại điểm ghim.

::: figure fig:m3l-coverage {fig=f4-m3l-coverage width=1.0}
Các phát biểu hình thức của mỗi tập có thư viện tại điểm ghim, chia theo trạng thái của chúng: có liên kết trong `book.json`, mang một lý do `lean="none: ..."`, hoặc chưa có cái nào. Mỗi phát biểu của F1, A1, N1, S1, S11 và S23 có một liên kết hoặc một lý do. A2, N2 và D1 có thư viện nhưng chưa có liên kết, và P1 được liên kết tới hết Chương 8 của nó. Các con số lấy từ Markdown của sổ tay và bản sao `book.json` của nó.
:::

Các tập của năm thứ nhất đã được liên kết, hoặc sẽ được liên kết, từng chương một, bởi một người theo sau (Lean follower) viết Lean sau văn bản. Tập này sẽ có thư viện của nó theo cùng cách.

::: check chk:m3l-book
1. Khai báo Lean và tệp nào thuộc về `thm:rank-nullity-maps`?
2. Vì sao `checkaxioms` chấp nhận khung nhưng không chấp nhận một lời giải có `sorry`?
3. Những tập nào trong @fig:m3l-coverage có các phát biểu chưa được liên kết cũng chưa được cho lý do?
:::
