---
title: Tìm sự trợ giúp ở đâu
source: content/F4-formal-mathematics/01-lean-and-the-editor/06-ide-help.md
source_hash: "cd1d699c"
translator: agent
reviewed_by: ""
---

Sớm hay muộn bạn cũng bị mắc kẹt: bạn không biết tên của một bổ đề, một tactic không làm điều bạn chờ đợi, hay một thông báo lỗi không có nghĩa gì với bạn. Mục này liệt kê những chỗ cần tìm, từ gần nhất đến xa nhất. Phần ghi chú ở cuối chương nêu tên các sách và khóa học. Chương 6 quay lại việc tìm bổ đề một cách sâu hơn.

## Trong trình soạn thảo

Sự trợ giúp đầu tiên nằm ngay trong tệp. Thông tin khi rê chuột và khung infoview của @sec:ide-infoview cho biết mỗi tên là gì. Một cú nhấp vào một tên khi giữ Ctrl (Cmd trên máy Mac) mở mã nguồn của nó. Ba lệnh cho thêm thông tin.

- `#check` với một tên đoán thử sẽ kiểm tra phỏng đoán đó. Nếu tên sai, lỗi ngắn và nhanh.
- `#help tactic` với tên của một tactic in ra tài liệu của tactic đó.
- `exact?` tìm trong Mathlib một bổ đề đóng được mục tiêu.

Các dòng đầu của `#help tactic omega` ở dưới đây. Câu trả lời đầy đủ tiếp tục nói tactic dùng những giả thiết nào, và liệt kê các tùy chọn của nó.

```lean
#help tactic omega
```

```text
syntax "omega"... [Lean.Parser.Tactic.omega]
  The `omega` tactic, for resolving integer and natural linear arithmetic problems.
```

Tactic `exact?` tự thay mình bằng một chứng minh, nếu nó tìm được một chứng minh. Dưới đây, mục tiêu là $a < b + 1$ với các số tự nhiên thỏa $a \leq b$.

```lean
example (a b : ℕ) (h : a ≤ b) : a < b + 1 := by
  exact?
```

```text
Try this:
  [apply] exact Order.lt_add_one_iff.mpr h
```

Bổ đề mà nó tìm được nói về một thứ tự bất kỳ có phần tử kế tiếp, không chỉ `ℕ`: `Order.lt_add_one_iff` nói rằng `x < y + 1 ↔ x ≤ y`, và `.mpr` dùng nó từ phải sang trái. Một cú nhấp vào gợi ý trong khung infoview đặt nó vào tệp thay cho `exact?`. Hãy giữ lại gợi ý, không giữ cuộc tìm kiếm: cuộc tìm kiếm có thể mất vài giây, còn dòng mà nó tìm được thì kiểm tra nhanh. Khi `exact?` không tìm được gì, bổ đề có thể không tồn tại ở dạng này. Khi đó hãy tách mục tiêu thành các bước nhỏ hơn và tìm cho từng bước.

## Tài liệu

Tài liệu của Mathlib là một trang web ở `leanprover-community.github.io/mathlib4_docs`. Nó có một trang cho mỗi tệp của Mathlib. Trên một trang, mỗi khai báo có phát biểu đầy đủ, chuỗi tài liệu và một liên kết “source” tới dòng của nó trong mã nguồn. Một ô tìm kiếm ở đầu trang tìm các khai báo theo tên, hay theo các phần của tên.

Hai điều giúp bạn dùng trang web cho tốt. Thứ nhất, trang web hiển thị phiên bản mới nhất của Mathlib, có thể mới hơn phiên bản của dự án của bạn. Nếu một tên trên trang web là không xác định trong dự án của bạn, tên đó có thể mới, hoặc nó có thể là một tên cũ đã chuyển chỗ (@ex:ide-renamed). Thứ hai, hầu như mọi tệp của Mathlib đều bắt đầu bằng một chuỗi tài liệu nói tệp đó nói về gì, các định nghĩa chính và các định lý chính của nó. Hãy đọc phần này trước khi bạn đến một lĩnh vực mới của thư viện.

Bản thân mã nguồn nằm trong dự án của bạn, trong thư mục `.lake/packages/mathlib`. Các bổ đề nằm gần một bổ đề thường là thứ bạn cần tiếp theo. Chẳng hạn, một bổ đề về `≤` thường có một bổ đề sinh đôi cho `<` cách đó vài dòng.

## Kênh trò chuyện Zulip

Cộng đồng Lean trao đổi trên một kênh trò chuyện có tên Zulip, ở `leanprover.zulipchat.com`. Bạn có thể đọc nó mà không cần tài khoản. Để viết, bạn tạo một tài khoản, và cộng đồng đề nghị bạn dùng tên thật. Kênh “new members” là nơi cho câu hỏi đầu tiên. Mọi người ở đó không chờ đợi rằng bạn biết nhiều về Lean. Trước khi hỏi, hãy tìm trong kênh trò chuyện: nhiều câu hỏi đã có câu trả lời ở đó.

Một câu hỏi nhận được câu trả lời tốt một cách nhanh chóng khi nó có một ví dụ tối thiểu chạy được. Trang web của cộng đồng định nghĩa đó là một đoạn mã mà bạn có thể chép vào một tệp Lean trống, và nó cho thấy vấn đề [@leancommunity2026]. Nó có mọi lệnh nhập, mọi định nghĩa mà nó cần, và không có gì hơn.

::: example ex:ide-mwe (Một ví dụ tối thiểu chạy được)
Bạn làm việc với một tệp 300 dòng về dãy số. Ở dòng 280, tactic `rw [h2]` thất bại. Lần thử đầu tiên của bạn để đặt câu hỏi là toàn bộ tệp và mấy chữ “rw không chạy”. Không ai chạy được câu hỏi đó nếu không có dự án của bạn, và không ai thấy được chỗ thất bại trong 300 dòng.

Vậy hãy cắt tệp cho ngắn lại. Giữ `import Mathlib`. Chỉ giữ định lý bị thất bại, và đặt `sorry` vào chỗ của mỗi phần trong chứng minh của nó không liên quan đến chỗ thất bại. Hãy làm cho các đối tượng đơn giản hơn trong khi lỗi vẫn còn: một dãy số trở thành một số, một giả thiết dài trở thành một giả thiết ngắn. Sau vài lần cắt, bạn có tệp dưới đây, tệp này cho thấy cùng lỗi đó trong trình soạn thảo web.

```text
import Mathlib

example (a b : ℕ) (h : a = b) (h2 : b = 3) : a = 3 := by
  rw [h2]
```

Bên dưới mã, hãy viết thông báo lỗi và điều bạn đã chờ đợi. Chẳng hạn: “Tôi chờ đợi `rw [h2]` đặt `3` vào chỗ của `b`.” Thường thì bạn tìm ra câu trả lời trong lúc cắt, như ở đây: đích không có `b` nào. Nếu không, câu hỏi giờ đây là một câu hỏi mà ai cũng trả lời được.
:::

::: check chk:ide-help
1. Tài liệu cho thấy một bổ đề mà tên của nó là không xác định trong dự án của bạn. Hãy nêu hai lý do vì sao điều này có thể xảy ra.
2. Lệnh nào cho bạn biết tactic `linarith` làm gì?
3. Ví dụ tối thiểu chạy được của bạn dùng một định nghĩa của dự án của riêng bạn. Bạn phải làm gì với nó trước khi đăng ví dụ?
:::
