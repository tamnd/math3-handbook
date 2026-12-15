---
title: Tìm kiếm theo mẫu
source: content/F4-formal-mathematics/06-lemma-search/03-srch-pattern.md
source_hash: "cd155d4f"
translator: agent
reviewed_by: ""
---

Tactic `exact?` cần một mục tiêu, và nó chỉ tìm các bổ đề đóng được mục tiêu đó. Thường thì bạn muốn một điều khác: mọi bổ đề về `Real.log` và phép trừ, hoặc một bổ đề có một dạng mà bạn viết ra được nhưng không biết các giả thiết của nó. Khi đó, hãy tìm theo dạng của phát biểu.

::: definition def:srch-type-search (Tìm kiếm theo mẫu) {lean="none: a service and a command, not a declaration"}
Một **tìm kiếm theo mẫu** nhận một hạng thức có các chỗ trống và trả về các khai báo có kiểu chứa một thể hiện của hạng thức đó. Một chỗ trống `_` khớp với mọi hạng thức. Một chỗ trống có tên `?a` cũng khớp với mọi hạng thức, nhưng mọi bản sao của `?a` trong mẫu phải khớp với cùng một hạng thức.
:::

## Loogle

Loogle là một dịch vụ web của Joachim Breitner, tìm kiếm trong Mathlib theo mẫu [@breitner2026loogle]. Một truy vấn là một danh sách các bộ lọc cách nhau bởi dấu phẩy, và một khai báo phải qua được tất cả các bộ lọc. Có bốn loại bộ lọc.

| Bộ lọc | Ví dụ | Nó giữ lại các khai báo |
| ------------------- | ------------------------------- | -------------------------------------------- |
| một hằng | `Real.log` | có phát biểu dùng `Real.log` |
| một phần của tên | `"sub_one"` | có tên chứa `sub_one` |
| một mẫu | `Real.log ?x ≤ ?x - 1` | có phát biểu chứa mẫu |
| một kết luận | `⊢ Real.log _ < _ - 1` | có kết luận khớp với mẫu |

Ở loại cuối cùng, ký hiệu `⊢` có thể gõ là `|-`. Đây là các câu trả lời của dịch vụ vào ngày viết sách, cùng các số đếm mà nó in ra.

| Truy vấn | Câu trả lời |
| --------------------------------- | ----------------------------------------------------- |
| `Real.log` | 710 khai báo |
| `Real.log, "sub_one"` | 7, bắt đầu từ `Real.log_le_sub_one_of_pos` |
| `Real.log ?x ≤ ?x - 1` | 1 trong 34: `Real.log_le_sub_one_of_pos` |
| `⊢ Real.log _ < _ - 1` | 1 trong 32: `Real.log_lt_sub_one_of_pos` |
| `Nat.Prime ?p → 2 ≤ ?p` | 1 trong 94: `Nat.Prime.two_le` |
| `_ ∣ _ → _ ≤ _` | 58 trong 354, bắt đầu từ `Nat.le_of_dvd` |

Dạng “1 trong 34” cho thấy việc tìm kiếm hoạt động thế nào. Ở bước thứ nhất, nó tìm các khai báo dùng mọi hằng của mẫu: với `Real.log ?x ≤ ?x - 1`, đó là `Real.log`, `≤`, phép trừ và `1` trên `ℝ`, và có 34 khai báo dùng tất cả các hằng đó. Bước này nhanh, vì với mỗi hằng, Loogle giữ danh sách các khai báo dùng hằng đó. Ở bước thứ hai, nó thử mỗi khai báo trong 34 khai báo với mẫu bằng phép hợp nhất, như `exact?` làm. @fig:srch-loogle-pattern cho thấy hai bước này.

::: figure fig:srch-loogle-pattern {fig=f4-srch-loogle-pattern width=1.0}
Hai bước của một lần tìm kiếm Loogle với mẫu `Real.log ?x ≤ ?x - 1`, các chỗ trống được tô màu. Trong 710 khai báo dùng `Real.log`, có 34 khai báo dùng mọi hằng của mẫu. Trong số này, chỉ `Real.log_le_sub_one_of_pos` chứa mẫu. `Real.one_sub_inv_le_log_of_pos` dùng cùng các hằng, nhưng ở một dạng khác, nên nó không khớp.
:::

## Viết một truy vấn tốt

Một truy vấn tốt có đủ hằng để làm cho bước thứ nhất nhỏ, và có một mẫu đủ lỏng để bắt được dạng mà Mathlib dùng để phát biểu sự kiện.

- **Dùng `?a` để ràng các vị trí với nhau.** Mẫu `Real.log ?x ≤ ?x - 1` đòi cùng một hạng thức ở cả hai vế. Với `_` thay cho `?x`, nó cũng sẽ khớp với $\ln x \le y - 1$.
- **Đặt kết luận sau `⊢`.** Một mẫu không có `⊢` có thể khớp với bất kỳ phần nào của phát biểu. Truy vấn `_ ∣ _ → _ ≤ _` tìm ra 58 khai báo. Truy vấn `⊢ _ ∣ _ → _ ≤ _` đòi một giả thiết `_ ∣ _` và kết luận `_ ≤ _`, và tìm ra 53 khai báo.
- **Viết theo dạng của Mathlib.** Mathlib viết `a < b`, không viết `b > a`, và nó phát biểu các sự kiện cho kiểu tổng quát nhất. Một mẫu có `>` hoặc có `ℝ` thay cho một kiểu biến có thể bỏ lỡ bổ đề.
- **Cho một hằng.** Một mẫu chỉ có các ký hiệu chung có quá nhiều ứng viên. Truy vấn `?a * ?b = ?b * ?a` chỉ dùng phép nhân và dấu bằng, và dịch vụ đã dừng nó ở giới hạn thời gian, không có câu trả lời.

Một mẫu không tìm ra gì cũng cho bạn biết một điều: sự kiện đó không có trong Mathlib ở dạng này. Mục 6.5 bắt đầu từ một truy vấn như vậy.

## Tìm kiếm bên trong Lean

Mathlib có thư viện `LeanSearchClient` [@gadgil2024leansearchclient], gửi một truy vấn tới Loogle từ tệp và hiện các câu trả lời trong khung infoview. Lệnh `#loogle` của nó nhận cùng các truy vấn. Đây là ba câu trả lời đầu tiên của nó, mỗi câu trả lời có một nút đặt dòng `#check` vào tệp:

```text
#loogle Real.log, "sub_one"
```

```text
Loogle Search Results
  [apply] #check Real.log_le_sub_one_of_pos --  {x : ℝ} (hx : 0 < x) : Real.log x ≤ x - 1
  [apply] #check Real.log_lt_sub_one_of_pos --  {x : ℝ} (hx1 : 0 < x) (hx2 : x ≠ 1) : Real.log x < x - 1
  [apply] #check Real.self_sub_one_le_mul_log --  {x : ℝ} (h0 : 0 ≤ x) : x - 1 ≤ x * Real.log x
```

Lệnh này gửi truy vấn tới cùng dịch vụ web và hiện 6 câu trả lời đầu tiên của dịch vụ; trang web hiện 7 câu trả lời. Vậy `#loogle` cũng tìm trong phiên bản Mathlib mà dịch vụ chạy, là phiên bản mới hơn phiên bản cố định của cuốn sách này. Đây là một lời cảnh báo chung: một dịch vụ web hiện phiên bản Mathlib của riêng nó. Một tên mà nó đưa ra có thể không có ở phiên bản cố định của bạn, hoặc đã bị đổi tên. Chẳng hạn, dịch vụ liệt kê `Real.log_one_add_le_self`, $\ln(1 + x) \le x$ với $x > -1$, nhưng ở phiên bản cố định thì `#check` báo `Unknown constant`. Hãy kiểm tra mỗi tên trong dự án của chính bạn trước khi dùng nó.

Lệnh `#find` của Mathlib tìm theo mẫu bên trong Lean, giữa các khai báo của các import của bạn, nên nó luôn cho thấy phiên bản của bạn. Chi phí của nó tăng theo các import. Với hai import nhỏ, nó trả lời ngay lập tức:

```text
import Mathlib.Tactic.Find
import Mathlib.Data.Nat.Prime.Defs

#find Nat.Prime _ → 2 ≤ _
```

```text
Nat.Prime.two_le: ∀ {p : ℕ}, Nat.Prime p → 2 ≤ p
```

Với `import Mathlib`, cùng lệnh đó chạy trên máy chủ trong 25 phút mà không có câu trả lời, cho tới khi một giới hạn thời gian dừng nó lại. Vậy hãy dùng `#find` trong một tệp nhỏ với các import mà sự kiện cần, và dùng Loogle để tìm trong toàn bộ Mathlib.

::: check chk:srch-pattern
1. Hãy viết một truy vấn Loogle cho các bổ đề nói rằng căn bậc hai của một bình phương là giá trị tuyệt đối.
2. Mẫu `Real.log _ ≤ _ - 1` có thể khớp với nhiều khai báo hơn `Real.log ?x ≤ ?x - 1` không? Vì sao?
3. Loogle đưa ra một tên, và `#check` trong dự án của bạn báo `Unknown constant`. Hãy nêu hai lý do.
:::
