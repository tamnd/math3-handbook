---
title: Bài tập
source: content/F4-formal-mathematics/06-lemma-search/exercises.md
source_hash: "a1d11072"
translator: agent
reviewed_by: ""
---

::: exercise exr:srch-exact-ten {level=1 lean=true}
Hãy tìm một bổ đề cho mỗi mục tiêu bằng `exact?`, rồi thay `exact?` bằng dòng mà nó in ra. Các biến là số thực trừ khi mục tiêu nói khác. (a) $|a \cdot b| = |a| \cdot |b|$. (b) $a \le |a|$. (c) $0 < e^x$. (d) $a < b \to e^a < e^b$. (e) $0 \le \sqrt{x}$. (f) $\ln 1 = 0$. (g) với $n : \mathbb{N}$, $n < n + 1$. (h) với $m, n : \mathbb{N}$, $\gcd(m, n) \mid m$. (i) với một tập hữu hạn $s$ các số tự nhiên, $s \subseteq t \to |s| \le |t|$. (j) $\min(a, b) \le a$.
:::

::: exercise exr:srch-loogle-five {level=1}
Hãy viết một truy vấn Loogle cho mỗi sự kiện, chạy nó, và nêu tên mà nó tìm ra. (a) Hàm mũ của một tổng là tích của các hàm mũ. (b) Hàm lôgarit tăng chặt trên $(0, \infty)$, dưới dạng một `↔`. (c) Một số nguyên tố chia hết một tích thì chia hết một trong các thừa số. (d) Giá trị tuyệt đối của một hiệu có tính đối xứng. (e) Một ước của một số tự nhiên dương thì nhỏ hơn hoặc bằng số đó. Với mỗi truy vấn, hãy nói có bao nhiêu khai báo qua được bước thứ nhất.
:::

::: exercise exr:srch-guess-family {level=1 lean=true}
Bổ đề `Real.add_one_le_exp` phát biểu $x + 1 \le e^x$. Hãy đoán tên của các bổ đề lân cận sau, và kiểm tra mỗi lời đoán bằng `#check`: (a) $x + 1 < e^x$ với $x \ne 0$; (b) $0 < e^x$; (c) $e^a \le e^b \leftrightarrow a \le b$; (d) $e^a < e^b \leftrightarrow a < b$.
:::

::: exercise exr:srch-rw-choose {level=1 lean=true}
Hãy chạy `rw?` trên mục tiêu `(a + b) * c = c * (a + b)` với các số thực. Nó gợi ý bổ đề nào, và vì sao đó là một lựa chọn kỳ quặc? Bạn sẽ tự viết phép viết lại nào?
:::

::: exercise exr:srch-f1-steps {level=2 lean=true}
Chứng minh của F1 rằng có vô hạn số nguyên tố lấy một thừa số nguyên tố $p$ của $n! + 1$ và chỉ ra $p > n$. Bằng các phương pháp của chương này, hãy tìm một bổ đề cho mỗi bước, và chứng minh mỗi mục tiêu trong một dòng.

```text
example (n : ℕ) : 0 < n ! := sorry
example (n : ℕ) : n ! + 1 ≠ 1 := sorry
example (m : ℕ) (h : m ≠ 1) : (Nat.minFac m).Prime := sorry
example (m : ℕ) : Nat.minFac m ∣ m := sorry
example (p n : ℕ) (hp : 0 < p) (h : p ≤ n) : p ∣ n ! := sorry
```

Hãy đặt `open Nat` phía trên các mục tiêu, cho ký hiệu `n !`.
:::

::: exercise exr:srch-missing-style {level=2 lean=true}
Hãy chỉ ra rằng sự kiện $0 < x^2 + x + 1$ với $x$ thực không có trong Mathlib, bằng `exact?` và bằng một truy vấn Loogle. Chứng minh nó bằng `nlinarith` và một tổng các bình phương. Rồi phát biểu nó theo phong cách của Mathlib: cho kiểu tổng quát nhất của nó, với tên theo các quy ước, một chuỗi tài liệu, và trong không gian tên của riêng bạn.
:::

::: exercise exr:srch-apply-read {level=2 lean=true}
Hãy chạy `apply?` trên mục tiêu `a ^ 2 + 1 < b ^ 2 + 1` với các số tự nhiên và `h : a < b`. Trong mười gợi ý đầu tiên, hãy đánh dấu các gợi ý để lại một mục tiêu sai. Chọn một gợi ý chỉ để lại các mục tiêu đúng, và hoàn tất chứng minh.
:::

::: exercise exr:srch-worked-exp {level=2 lean=true}
N1 chứng minh $\ln(1 + x) < x$ từ $e^x > 1 + x$. Hãy đi theo con đường này trong Lean. Bắt đầu từ `Real.add_one_lt_exp`, và bằng một lần tìm kiếm, hãy tìm bổ đề biến $1 + x < e^x$ thành $\ln(1 + x) < x$ với $1 + x > 0$. So sánh độ dài chứng minh của bạn với chứng minh của Mục 6.6.
:::

::: exercise exr:srch-unify {level=2}
Với mỗi cặp gồm một mục tiêu và kết luận của một bổ đề, hãy nêu các giá trị của các ẩn hợp nhất chúng, hoặc nói vì sao không có. (a) `a * c ≤ b * c` và `?a * ?c ≤ ?b * ?c`. (b) `2 * x = x + x` và `2 * ?a = ?a + ?a`. (c) `x + x = 2 * x` và `2 * ?a = ?a + ?a`. (d) `Real.log (x * y) = Real.log x + Real.log y` và `Real.log (?a * ?b) = Real.log ?a + Real.log ?b`. (e) `Real.log (1 + x) < x` và `Real.log ?y < ?y - 1`. Với việc đổi chỗ hai vế của một đẳng thức, `exact?` vẫn đóng được những mục tiêu nào trong số đó?
:::

::: exercise exr:srch-words-translate {level=2 lean=true}
Hãy viết mỗi sự kiện thành một phát biểu Lean, tìm bổ đề của nó bằng bất kỳ phương pháp nào, và nêu tên. (a) Hợp của hai hàm đơn ánh là đơn ánh. (b) Một số nguyên tố chia hết một tích của hai số tự nhiên khi và chỉ khi nó chia hết một trong hai số đó. (c) Căn bậc hai của $x^2$ là $|x|$. (d) Tổng của hai hàm liên tục từ $\mathbb{R}$ tới $\mathbb{R}$ là liên tục.
:::

::: exercise exr:srch-a1-fact {level=3 lean=true}
A1 chứng minh rằng một ánh xạ tuyến tính $T \colon V \to V$ trên một không gian hữu hạn chiều là đơn ánh khi và chỉ khi nó là toàn ánh. Hãy tìm sự kiện này trong Mathlib bằng cách tìm kiếm, không dùng tên. Ghi lại mỗi truy vấn bạn đã thử và kết quả của nó, rồi phát biểu sự kiện trong Lean cho một trường `K` và một không gian `V`, và chứng minh nó bằng bổ đề.
:::

::: exercise exr:srch-time-imports {level=3 lean=true}
Hãy đo thời gian của lần `exact?` đầu tiên trong một tệp trên mục tiêu `a + c ≤ b + c` với các số tự nhiên, một lần với `import Mathlib` và một lần với `import Mathlib.Order.Basic`. Rồi đặt một `exact?` thứ hai với một mục tiêu khác vào mỗi tệp. Hãy giải thích vì sao lần tìm kiếm thứ hai tốn ít hơn lần thứ nhất, bằng các bước của Mục 6.2.
:::

::: exercise exr:srch-generalize {level=3 lean=true}
Hãy chứng minh $2ab \le a^2 + b^2$ với các số thực. Rồi tìm kiểu tổng quát nhất mà chứng minh của bạn dùng được, phát biểu bổ đề ở đó với một tên theo các quy ước, và tìm nó trong Mathlib. Nếu nó có ở đó, hãy so sánh tên và các lớp của nó với của bạn.
:::

::: exercise exr:srch-discrimination-tree {level=4 source=lean2026librarysearch}
Hãy đọc mã nguồn của tìm kiếm thư viện trong Lean 4 (`src/Lean/Meta/Tactic/LibrarySearch.lean` tại tag `v4.36.0`) và các cây phân biệt mà nó dùng. Hãy giải thích trong một trang cây lưu kết luận của một bổ đề như thế nào. Nói vì sao một bổ đề có kết luận chỉ là một ẩn, như `?p`, cần được xử lý đặc biệt, và việc tìm kiếm làm gì với một `↔`.
:::

::: exercise exr:srch-history {level=4 source=mathlib2020}
Bài báo về Mathlib năm 2020 nói rằng một số tactic tìm kiếm của Lean 3 có thể báo cáo vết của một lần tìm kiếm thành công, để lời gọi có thể tự thay thế chính nó. Hãy đọc đoạn văn đó. Rồi so sánh nó với những gì `exact?`, `apply?` và `simp?` in ra trong Lean 4, và viết một trang về cái lợi và các giới hạn của những lời gọi tự thay thế chính chúng.
:::
