---
title: Tự động hóa
source: content/F4-formal-mathematics/07-automation/index.md
source_hash: "5ebc550c"
translator: agent
reviewed_by: ""
---

Trong các chương trước, phần lớn các bước của một chứng minh dùng một bổ đề. Nhiều bước của một chứng minh trên giấy là việc thường lệ: khai triển một bình phương, cộng hai bất đẳng thức, kiểm tra rằng 97 là số nguyên tố, thấy rằng một tổng các bình phương không âm. Lean có các tactic làm những bước như vậy mà không cần trợ giúp. Chương này cho thấy mỗi tactic giải được gì, nó hoạt động bên trong ra sao, nó in ra gì khi thất bại, và khi đó cần làm gì. @fig:auto-opening xếp chúng theo các bài toán mà chúng giải.

::: figure fig:auto-opening {fig=f4-auto-opening width=1.0}
Các tactic của chương này, xếp theo các bài toán mà chúng giải. Mỗi ô cho biết loại mục tiêu, các tactic dành cho nó, và mục giải thích chúng. Các tactic ở hàng trên quyết định một lớp phát biểu cố định. Các tactic ở hàng dưới tìm kiếm, và chúng có thể thất bại trên một phát biểu đúng.
:::

Mục 7.1 giải thích `simp`, tactic viết lại một biểu thức bằng nhiều bổ đề cho tới khi không bổ đề nào áp dụng được nữa. Mục 7.2 tính toán với các số: `norm_num`, `decide`, `omega` và các tactic cho ép kiểu. Mục 7.3 chứng minh các phương trình trong vành, trường và nhóm bằng `ring`, `field_simp`, `linear_combination`, `abel` và `group`. Mục 7.4 chứng minh các bất đẳng thức bằng `linarith`, `nlinarith`, `positivity` và `gcongr`, và chứng minh bổ đề Farkas, lý do khiến `linarith` hoạt động. Mục 7.5 tìm chứng minh trong logic bằng `tauto`, `aesop` và `grind`, và chứng minh tính liên tục bằng `fun_prop`. Mục 7.6 nói tự động hóa không làm được gì, và khi nào nên tự viết các bước.

## Mục tiêu

Học xong chương này, bạn có thể:

- chọn một tactic cho một mục tiêu dựa trên dạng của nó, và nói vì sao các tactic khác thất bại trên nó;
- dùng `simp`, `simp only` và `simp?`, gắn thẻ một bổ đề cho `simp`, và tránh một vòng lặp;
- tính toán bằng `norm_num`, `decide` và `omega`, và di chuyển các phép ép kiểu bằng `push_cast`;
- chứng minh các phương trình bằng `ring`, `field_simp` và `linear_combination`, và giải thích dạng chuẩn tắc mà `ring` tính ra;
- chứng minh các bất đẳng thức bằng `linarith`, `nlinarith`, `positivity` và `gcongr`, và giải thích chứng chỉ mà `linarith` tìm ra;
- chứng minh bổ đề Farkas bằng phép khử Fourier và Motzkin;
- dùng `aesop`, `grind` và `fun_prop`, và đọc các kịch bản của chúng;
- nhận ra khi nào một tactic chậm hoặc dễ gãy, và thay nó bằng các bước tường minh.

## Kiến thức cần có

Bạn cần Chương 1 tới Chương 6 của cuốn sách này. Cụ thể, bạn cần trạng thái tactic và các chứng minh bằng tactic của Chương 3, các mệnh đề quyết định được ở Mục 4.7, cách sắp xếp của Mathlib ở Chương 5, và các cách tìm kiếm của Chương 6. Về toán, bạn cần các bất đẳng thức tuyến tính từ S11 và đa thức từ S15. Nhóm và vành xuất hiện như các ví dụ; Chương 4 đã gặp chúng dưới dạng các lớp, và A3 nghiên cứu nhóm. Mục 7.4 dùng phép khử một biến khỏi hai bất đẳng thức, như khi giải một hệ hai bất đẳng thức tuyến tính trong mặt phẳng.
