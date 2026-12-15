---
title: Tìm bổ đề
source: content/F4-formal-mathematics/06-lemma-search/index.md
source_hash: "8ddc950c"
translator: agent
reviewed_by: ""
---

Phần lớn các bước của một chứng minh trong Lean dùng một bổ đề mà Mathlib đã có. Phần khó thường là tìm ra nó. Chương 5 đã đưa ra các quy tắc tạo một tên từ một phát biểu, nên bạn đoán được nhiều tên. Chương này đưa ra các cách khác: các tactic tìm trong thư viện một bổ đề đóng được mục tiêu, tìm kiếm theo dạng của một phát biểu, và tìm kiếm bằng lời. Chương cũng nói phải làm gì khi việc tìm kiếm thất bại vì bổ đề không có ở đó. @fig:srch-opening cho thấy thứ tự nên thử các cách này.

::: figure fig:srch-opening {fig=f4-srch-opening width=1.0}
Thứ tự các cách tìm kiếm của chương này. Mỗi bước tốn nhiều thời gian hơn bước trước, và mỗi lần thất bại đưa bạn xuống một bước. Đoán tên tốn vài giây, còn `exact?` tốn từ vài giây tới một phút. Loogle và tìm kiếm bằng lời cần một trình duyệt web. Cuối cùng, bạn tự chứng minh sự kiện đó.
:::

Mục 6.1 đoán một tên và kiểm tra lời đoán. Mục 6.2 giải thích các tactic `exact?`, `apply?` và `rw?`: chúng tìm gì, chúng in ra gì và chúng tốn bao nhiêu. Mục 6.3 tìm theo mẫu, với Loogle và lệnh `#find`. Mục 6.4 tìm bằng lời, với LeanSearch, tài liệu và mã nguồn. Mục 6.5 nói phải làm gì khi bổ đề không có trong Mathlib. Mục 6.6 đi theo một lần tìm kiếm từ lời đoán đầu tiên tới chứng minh cuối cùng, cho một bất đẳng thức của hàm lôgarit từ N1.

## Mục tiêu

Học xong chương này, bạn có thể:

- đoán tên của một bổ đề, và kiểm tra lời đoán bằng `#check`, rê chuột và tự động hoàn thành;
- dùng `exact?`, `apply?` và `rw?`, đọc đầu ra của chúng, và nói chúng tìm gì;
- giải thích vì sao một chứng minh mà `exact?` tìm ra cũng an toàn như một chứng minh do bạn viết;
- viết các truy vấn Loogle theo hằng, theo tên, theo mẫu và theo kết luận;
- tìm kiếm bằng lời, và kiểm tra câu trả lời trong tài liệu và mã nguồn;
- chứng minh một sự kiện còn thiếu, cho nó dạng tổng quát và cái tên mà Mathlib sẽ đặt cho nó.

## Kiến thức cần có

Bạn cần Chương 1 tới Chương 5 của cuốn sách này, chủ yếu là các quy ước đặt tên của Mục 5.5 và cách sắp xếp của Mục 5.2. F1, @sec:finding-lemmas đã gặp `exact?` và tài liệu lần đầu tiên, và Mục 3.4 đã dùng `exact?` và `apply?`; chương này đi xa hơn. Ví dụ chi tiết của Mục 6.6 lấy từ N1: bất đẳng thức $\ln(1 + x) < x$ của @exr:elem-exp-inequalities.
