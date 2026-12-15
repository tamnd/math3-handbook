---
title: Một lần tìm kiếm, làm chi tiết
source: content/F4-formal-mathematics/06-lemma-search/06-srch-worked.md
source_hash: "29b6c736"
translator: agent
reviewed_by: ""
---

Mục này đi theo một lần tìm kiếm từ phát biểu tới chứng minh cuối cùng, với mỗi bước và kết quả của nó như máy chủ đã cho. Sự kiện lấy từ N1, @exr:elem-exp-inequalities: với mọi số thực $x > -1$ mà $x \ne 0$,
$$
\ln(1 + x) < x .
$$
@fig:srch-worked cho thấy các bước trên một dòng.

::: figure fig:srch-worked {fig=f4-srch-worked width=1.0}
Các bước tìm kiếm của mục này. Ba bước đầu thất bại: đoán tên, `exact?` trên mục tiêu, và một mẫu Loogle cho mục tiêu. Bước thứ tư đổi mục tiêu sang dạng $\ln y < y - 1$, và khi đó `exact?` tìm ra bổ đề của Mục 6.1. Tactic `linarith` hoàn tất chứng minh.
:::

## Bước 1: đoán tên

Kết luận là `Real.log (1 + x) < x`. Theo các quy ước, nó đọc là `log`, `one_add`, `lt` và `self`, vì vế phải là biến của vế trái. Vậy lời đoán đầu tiên là `Real.log_one_add_lt_self`.

```text
#check Real.log_one_add_lt_self
```

```text
error: Unknown constant `Real.log_one_add_lt_self`
```

## Bước 2: exact?

```text
example (x : ℝ) (hx : -1 < x) (h0 : x ≠ 0) : Real.log (1 + x) < x := by exact?
```

```text
error: `exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

## Bước 3: một mẫu

Truy vấn Loogle `⊢ Real.log (1 + _) < _` không tìm ra khai báo nào trong 27 khai báo dùng các hằng của nó. Truy vấn lỏng hơn `Real.log (1 + _)` tìm ra 15 bổ đề. Một trong số đó là `Real.log_one_add_le_self`, phát biểu $\ln(1 + x) \le x$ với $x > -1$. Nhưng đây là bất đẳng thức không chặt, và ở phiên bản cố định `#check` báo `Unknown constant`: bổ đề mới hơn phiên bản cố định, như Mục 6.3 đã cảnh báo. Vậy không lần nào trong ba lần tìm kiếm tìm ra một bổ đề cho mục tiêu như nó được phát biểu.

## Bước 4: đổi mục tiêu

Mục 6.1 đã tìm ra bổ đề cho $\ln y < y - 1$, và đó là cùng một sự kiện. Với $y = 1 + x$, các giả thiết $x > -1$ và $x \ne 0$ trở thành $y > 0$ và $y \ne 1$, và kết luận trở thành $\ln(1 + x) < (1 + x) - 1 = x$.

Vậy vì sao `exact?` không tìm ra nó? Kết luận của bổ đề là `Real.log ?y < ?y - 1`. Để hợp nhất nó với `Real.log (1 + x) < x`, việc tìm kiếm đặt `?y` bằng `1 + x`, rồi nó phải làm cho `1 + x - 1` bằng `x`. Hai hạng thức này bằng nhau như những số thực, nhưng chúng không phải là cùng một hạng thức, và phép hợp nhất không làm đại số trên các số thực. Việc tìm kiếm chỉ tìm ra một bổ đề cho một mục tiêu ở dạng của thư viện. Vậy hãy đưa mục tiêu về dạng đó, với các giả thiết cho $y$ trong ngữ cảnh:

```lean
example (x : ℝ) (hx : -1 < x) (h0 : x ≠ 0) : Real.log (1 + x) < 1 + x - 1 := by
  have h1 : 0 < 1 + x := by linarith
  have h2 : 1 + x ≠ 1 := by
    intro h
    apply h0
    linarith
  exact?
```

```text
Try this:
  [apply] exact Real.log_lt_sub_one_of_pos h1 h2
```

## Bước 5: chứng minh

Phần còn lại là số học. Bổ đề cho $\ln(1 + x) < 1 + x - 1$, và `linarith` biến điều này thành $\ln(1 + x) < x$.

```lean
theorem F4.log_one_add_lt_self {x : ℝ} (hx : -1 < x) (h0 : x ≠ 0) :
    Real.log (1 + x) < x := by
  have h1 : 0 < 1 + x := by linarith
  have h2 : 1 + x ≠ 1 := by
    intro h
    apply h0
    linarith
  have h3 := Real.log_lt_sub_one_of_pos h1 h2
  linarith
```

Hai bước `have` chứng minh các giả thiết của bổ đề, và `linarith` hoàn tất cả hai. Định lý mang tên của Bước 1, trong không gian tên `F4`, vì Mathlib không có nó ở phiên bản cố định.

## Việc tìm kiếm dạy ta điều gì

Hãy tính chi phí. Ba bước thất bại tổng cộng mất chưa đến một phút, và Bước 4 cần một ý tưởng: phép thế $y = 1 + x$. Đây là khuôn mẫu thường gặp. Thư viện có dạng gọn gàng của một sự kiện, ở đây là $\ln y < y - 1$, còn mục tiêu có một dạng bị dịch đi bởi một phép thế hoặc một đồng nhất thức đại số. Việc tìm kiếm không nhìn xuyên qua được sự dịch chuyển đó. Bạn nhìn được, và sau đó việc tìm kiếm làm phần còn lại.

N1 đã chứng minh cùng sự kiện này từ $e^x > 1 + x$, bằng cách lấy lôgarit hai vế. @exr:srch-worked-exp đề nghị bạn đi theo con đường đó trong Lean, với `Real.add_one_lt_exp`.

::: check chk:srch-worked
1. Vì sao `exact?` thất bại trên `Real.log (1 + x) < x` nhưng thành công trên `Real.log (1 + x) < 1 + x - 1`?
2. `linarith` dùng gì để đóng mục tiêu ở cuối Bước 5?
3. Phiên bản Mathlib mới hơn của Loogle có `Real.log_one_add_le_self`. Vì sao nó không chứng minh được mục tiêu của mục này?
:::
