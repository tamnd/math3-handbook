---
title: Phong cách và các linter
source: content/F4-formal-mathematics/05-mathlib-layout/06-mlib-style.md
source_hash: "cb679aa3"
translator: agent
reviewed_by: ""
---

Một thư viện 2,4 triệu dòng do hàng trăm người viết chỉ còn dễ đọc nếu nó có một phong cách duy nhất. Mathlib có một hướng dẫn phong cách, và phần lớn các quy tắc của nó được kiểm tra bởi các chương trình gọi là *linter*, chạy trên mỗi pull request. Một số linter chạy ngay khi bạn gõ, và các linter khác chạy theo yêu cầu với lệnh `#lint`. Mục này cho thấy các quy tắc mà người đọc Mathlib gặp đầu tiên.

## Các quy tắc về hình thức

Mỗi tệp bắt đầu bằng phần đầu của Mục 5.3, và mỗi định nghĩa có một docstring, một chú thích `/-- ... -/` nói nó là gì. Một dòng có nhiều nhất 100 ký tự. Một chứng minh bằng tactic bắt đầu bằng `by` ở cuối dòng của phát biểu, và các tactic của nó được thụt vào hai dấu cách. Một hàm được viết là `fun x ↦ x + 1`, với mũi tên `↦`.

Các linter về phong cách được bật trong Mathlib và tắt trong các dự án khác trừ khi bạn bật chúng. Khi bật linter dòng dài, một phát biểu dài hơn 100 ký tự cho cảnh báo này:

```text
warning: This line exceeds the 100 character limit, please shorten it!

Note: This linter can be disabled with `set_option linter.style.longLine false`
```

Các linter khác là một phần của Lean và được bật ở mọi nơi. Linter về biến không dùng tới cảnh báo về một giả thiết mà chứng minh không dùng, như `h` trong `theorem F4.foo (n : ℕ) (h : 0 < n) : 0 ≤ n := Nat.zero_le n`. Hãy bỏ một giả thiết như thế: mỗi người dùng định lý sẽ phải chứng minh nó.

## Lệnh #lint

Lệnh `#lint` chạy các linter của thư viện trên các khai báo của tệp hiện tại. Tệp này có ba lỗi.

```text
namespace F4

def triple (n : ℕ) : ℕ := 3 * n

theorem triple_pos (n : ℕ) (h : 0 < n) (k : ℕ) : 0 < triple n := by
  unfold triple
  omega

@[simp] theorem triple_zero_add (n : ℕ) : triple (0 + n) = 3 * n := by
  simp [triple]

end F4

#lint only docBlame unusedArguments simpNF
```

Lệnh tìm ra cả ba. Báo cáo của nó là một lỗi, để một dự án không thể dựng được khi còn lỗi.

```text
-- Found 3 errors in 3 declarations (plus 2 automatically generated ones) in the current file with 3 linters

/- The `docBlame` linter reports:
DEFINITIONS ARE MISSING DOCUMENTATION STRINGS:
This linter can be disabled with `@[nolint docBlame]`. -/
#check F4.triple /- definition missing documentation string -/

/- The `simpNF` linter reports:
SOME SIMP LEMMAS ARE NOT IN SIMP-NORMAL FORM.
Please change the lemma to make sure their left-hand sides are in simp normal form.
To learn about simp normal forms, see
https://leanprover-community.github.io/extras/simp.html#simp-normal-form
and https://lean-lang.org/doc/reference/latest/The-Simplifier/Simp-Normal-Forms/.
This linter can be disabled with `@[nolint simpNF]`. -/
#check F4.triple_zero_add /- Left-hand side simplifies from
  F4.triple (0 + n)
to
  F4.triple n
using
  simp only [*, @zero_add]
Try to change the left-hand side to the simplified term! -/

/- The `unusedArguments` linter reports:
UNUSED ARGUMENTS.
This linter can be disabled with `@[nolint unusedArguments]`. -/
#check F4.triple_pos /- 1 unused argument:
  argument 3: (k : ℕ) -/
```

Lỗi đầu tiên và lỗi cuối cùng thì rõ: `triple` không có docstring, và `triple_pos` có một đối số `k` mà nó không bao giờ dùng. Lỗi thứ hai cần nói thêm về `simp`. Thuộc tính `@[simp]` thêm một định lý vào các quy tắc của tactic `simp`, tactic viết lại từ trái sang phải. *Dạng chuẩn simp* của một hạng thức là thứ mà `simp` biến nó thành. Một quy tắc simp có vế trái không ở dạng chuẩn simp thì vô dụng: `simp` trước hết viết lại `0 + n` thành `n` bằng `zero_add`, và sau đó vế trái `triple (0 + n)` không bao giờ xuất hiện. Chương 7 giải thích `simp`. Đây là tệp với ba lỗi đã được sửa. Bây giờ `#lint` báo rằng mọi phép kiểm tra đều qua.

```lean
namespace F4

/-- Three times a natural number. -/
def triple (n : ℕ) : ℕ := 3 * n

theorem triple_pos (n : ℕ) (h : 0 < n) : 0 < triple n := by
  unfold triple
  omega

@[simp] theorem triple_add (m n : ℕ) : triple (m + n) = triple m + triple n := by
  unfold triple
  ring

end F4

#lint only docBlame unusedArguments simpNF
```

## Lỗi thời hóa

Các tên trong Mathlib thay đổi, như trường hợp `add_le_add_left` ở Mục 5.5 cho thấy. Một lần đổi tên sẽ làm hỏng mỗi dự án dùng tên cũ, nên tên cũ được giữ lại vài tháng dưới dạng một bí danh *lỗi thời* (deprecated). Tại phiên bản cố định, định lý nói có vô hạn số nguyên tố có một tên mới, và tệp `Mathlib/Data/Nat/PrimeFin.lean` giữ tên cũ bằng dòng này:

```text
@[deprecated (since := "2026-07-09")] alias infinite_setOf_prime := infinite_setOfPred_prime
```

Một chứng minh dùng tên cũ vẫn chạy, kèm một cảnh báo cho biết tên mới:

```text
example : {p | Nat.Prime p}.Infinite := Nat.infinite_setOf_prime
```

```text
warning: `Nat.infinite_setOf_prime` has been deprecated: Use `Nat.infinite_setOfPred_prime` instead

Hint: Replace the deprecated name:
  Nat.infinite_setOfP̲r̲e̲d̲_prime
```

```lean
example : {p | Nat.Prime p}.Infinite := Nat.infinite_setOfPred_prime
```

Ngày tháng cho biết khi nào tên cũ có thể bị bỏ. Một dự án chuyển sang một phiên bản mới của Mathlib trước hết nên xóa mỗi cảnh báo lỗi thời, rồi mới chuyển tiếp. Tại phiên bản cố định, Mathlib chứa 5820 tên lỗi thời, được đếm bằng một chương trình giống chương trình của Mục 5.1, kiểm tra mỗi khai báo xem có thuộc tính `deprecated` hay không.

## Một chỗ cho mỗi sự kiện

Mathlib phát biểu mỗi sự kiện một lần, ở dạng tổng quát nhất của nó, trong tệp thấp nhất mà ở đó phát biểu có nghĩa. Sự kiện `a < b → a ≤ b` là `le_of_lt` cho mọi tiền thứ tự, trong thư mục `Order`, không phải một định lý cho `ℕ`, một cho `ℤ` và một cho `ℝ`. Một người dùng có `h : (2 : ℝ) < 3` viết `h.le`, và các thể hiện lớp của Chương 4 tìm ra tiền thứ tự của `ℝ`. Hai bản sao của một sự kiện sẽ chia cắt các định lý xây dựng trên chúng, và mỗi người dùng sẽ phải biết cả hai.

Người duyệt hỏi về một định lý mới: nó đã có trong thư viện chưa, có thể ở một dạng tổng quát hơn? Tệp của nó có đủ thấp cho mọi tệp cần tới nó không? Nó có import nhiều hơn mức cần không? Câu hỏi cuối là lý do có `assert_not_exists` (Mục 5.3).

::: check chk:mlib-style
1. Vì sao `#lint` báo một lỗi, không phải một cảnh báo?
2. Một quy tắc simp có vế trái `x * 1`. Vì sao nó vô dụng?
3. Vì sao Mathlib giữ một tên lỗi thời trong vài tháng, mà không xóa nó ngay?
:::
