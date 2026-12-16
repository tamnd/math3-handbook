---
title: Bài tập
source: content/F4-formal-mathematics/11-math3-lean/exercises.md
source_hash: "4429ed9a"
translator: agent
reviewed_by: ""
---

Các bài tập dùng math3-lean tại điểm ghim của cuốn sách này, tag v0.2.8. Với các bài tập có Lean, hãy dùng Mathlib tại cùng điểm ghim. Với các bài hỏi về `book.json`, hãy dùng bản sao trong thư mục `lean/` của sổ tay.

::: exercise exr:m3l-find-ties {level=1}
Hãy dùng `book.json` để tìm khai báo Lean, tệp và trạng thái của các nhãn `thm:cauchy-schwarz`, `thm:rank-nullity` và `def:orthogonal` của A1.
:::

::: exercise exr:m3l-read-entry {level=1}
Định lý `Math3Test.double_ne_one` của thư viện kiểm thử mang nhãn `cor:double-ne-one`, và chứng minh của nó dùng tiên đề `Math3Test.fixtureAxiom`. Trạng thái của nó trong `book.json` là gì, và quy tắc nào của Mục 11.2 cho trạng thái đó? Một khai báo như vậy có được phép trong A1 không?
:::

::: exercise exr:m3l-labels {level=1}
Những chuỗi nào sau đây là nhãn theo nghĩa của @def:m3l-tie, định nghĩa của liên kết sách? Với mỗi chuỗi không phải nhãn, hãy nêu lý do: `thm:cauchy-schwarz`, `thm:Cauchy-Schwarz`, `exr:2x2`, `alg:-euclid`, `ex:sum`, `lem:a--b`, `def:`.
:::

::: exercise exr:m3l-extra-axiom {level=2 lean=true}
Hãy viết một tệp với một tiên đề của riêng bạn, một định lý dùng nó, và một định lý được chứng minh bằng `native_decide`. Chạy `#print axioms` trên cả hai định lý. Định lý nào trong số đó sẽ bị `checkaxioms` từ chối trong một thư viện chính, và vì sao? Hãy chứng minh lại định lý thứ hai để nó vượt qua.
:::

::: exercise exr:m3l-stub {level=2 lean=true}
Hãy viết, theo dạng của math3-lean, một bài tập nói rằng $n(n+1)$ là số chẵn với mỗi số tự nhiên $n$: một phát biểu kiểu `Prop` có nhãn, một khung với `sorry`, và một lời giải. Chứng minh lời giải bằng `Nat.even_mul_succ_self`. Hãy cho biết không gian tên và tệp của mỗi phần, như thể bài tập thuộc Chương 1 của F1.
:::

::: exercise exr:m3l-imports {level=2}
Hãy dùng `volumes.json` (Mục 11.1) và các quy tắc của `checkimports` để quyết định những import nào sau đây vượt qua. Với mỗi import thất bại, hãy nêu lý do.

1. `Math3/P1/Ch02Random.lean` import `Math3.A1.Basic`.
2. `Math3/N2/Ch01Paths.lean` import `Math3.F1.Basic`.
3. `Math3/D1/Ch03Counting.lean` import `Math3.Exercises.D1.Ch03Counting`.
4. `Math3/Solutions/N1/Ch02Sequences.lean` import `Math3.Exercises.N1.Ch02Sequences`.
5. `Math3/Core/Order.lean` import `Mathlib.Order.Basic`.
:::

::: exercise exr:m3l-stated-predicate {level=2}
Nhãn `def:orthogonal` của A1 thuộc về `Math3.A1.Orthogonal`, với trạng thái `stated`, còn `def:dot-product` thuộc về `Math3.A1.dot`, với trạng thái `defined`. Cả hai đều là định nghĩa. Hãy giải thích sự khác nhau từ các quy tắc của Mục 11.2. Một mục `stated` có phải là một lỗ hổng trong thư viện không?
:::

::: exercise exr:m3l-solution-form {level=3 lean=true}
Hãy phát biểu, theo dạng của thư viện `Exercises`, rằng $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ với mọi ma trận thực $2 \times 2$ $A$ và $B$, và chứng minh nó theo dạng của `Solutions` bằng `Matrix.trace_mul_comm`. `book.json` nhận những mục nào cho nhãn, với những loại và trạng thái nào?
:::

::: exercise exr:m3l-renamed {level=3 lean=true}
Tại điểm ghim, mỗi chứng minh sau biên dịch được kèm một cảnh báo lỗi thời. Hãy sửa cả hai, và kiểm tra các cách sửa bằng `#print axioms`.

```text
example : ¬ BddAbove {p | Nat.Prime p} := Nat.not_bddAbove_setOf_prime

example (s : Finset ℕ) (f g : ℕ → ℕ) (h : ∀ i ∈ s, f i ≤ g i) :
    ∏ i ∈ s, f i ≤ ∏ i ∈ s, g i :=
  Finset.prod_le_prod' h
```
:::

::: exercise exr:m3l-golden {level=3}
Một pull request đổi `bookexport` để nó còn ghi ngày chạy vào `book.json`. Bước nào của `scripts/ci.sh` thất bại, và vì sao? Giả sử sau đó tác giả cập nhật tệp chuẩn. Vì sao thay đổi này vẫn là một ý tồi đối với sổ tay?
:::

::: exercise exr:m3l-axioms-exercises {level=3}
Hãy phát biểu và chứng minh dạng tương tự của @prop:m3l-axioms-check, những gì checkaxioms chấp nhận, cho một khai báo của thư viện `Exercises`. Sau đó giải thích dòng thứ hai trong đầu ra của `checkaxioms` trên mô-đun kiểm thử ở Mục 11.3: vì sao `Math3Test.fixtureAxiom` bị báo cáo, dù nó không phải một định lý?
:::

::: exercise exr:m3l-design {level=4 source=math3lean2026}
Trong math3-lean, một liên kết nối một nhãn với một khai báo. Hãy thiết kế một liên kết mịn hơn, nối một chứng minh của sách, từng bước một, với các phần của một chứng minh Lean, chẳng hạn một liên kết cho mỗi bổ đề của chứng minh. Hãy nói thuộc tính sẽ lưu gì, `book.json` sẽ chứa gì, khi đó `mhb check` có thể kiểm tra gì, và cái gì sẽ hỏng khi Lean hoặc Mathlib thay đổi.
:::
