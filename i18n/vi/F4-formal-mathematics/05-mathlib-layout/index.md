---
title: Cách sắp xếp và quy ước đặt tên của Mathlib
source: content/F4-formal-mathematics/05-mathlib-layout/index.md
source_hash: "932dc13c"
translator: agent
reviewed_by: ""
---

Các chứng minh của Chương 1 tới Chương 4 dùng những bổ đề như `Nat.succ_le_iff`, `mul_comm` và `Finset.sum_range_succ`, và chúng bắt đầu bằng `import Mathlib`. Chương này nói về thư viện đứng sau các tên đó. Mathlib chứa hơn 270 000 định lý trong 8712 tệp, và không ai biết hết nó. Nhưng nó có một trật tự: một vài thư mục cấp trên cùng, một đồ thị import cho biết tệp nào có thể dùng tệp nào, và các quy tắc đặt tên cho phép bạn đoán tên của một bổ đề từ phát biểu của nó. @fig:mlib-opening cho thấy các thư mục cấp trên cùng và kích thước của chúng.

::: figure fig:mlib-opening {fig=f4-mlib-opening width=1.0}
Các thư mục cấp trên cùng của Mathlib tại phiên bản cố định của cuốn sách này, với diện tích tỉ lệ với số tệp. Đại số và lý thuyết phạm trù là lớn nhất. Thư mục đại số tuyến tính, nơi chứa phần lớn A1, được tô màu. 15 thư mục nhỏ nhất, từ `FieldTheory` trở xuống, chung một hình chữ nhật. Một tên dài được ngắt thành hai dòng.
:::

Mục 5.1 nói Mathlib là gì, nó lớn đến đâu, nó đã phát triển ra sao, và một thay đổi đi vào nó như thế nào. Mục 5.2 là một chuyến tham quan các thư mục, với một bản đồ từ các chương của A1 tới các thư mục chứa nội dung của chúng. Mục 5.3 đọc các import của một tệp và đồ thị import của thư viện, với một chương trình Go tính độ sâu của mỗi tệp. Mục 5.4 giải thích không gian tên và ký hiệu dấu chấm, những thứ làm cho các tên dài trở nên ngắn. Mục 5.5 đưa ra các quy ước đặt tên, và Mục 5.6 đưa ra các quy tắc phong cách giữ cho thư viện đồng nhất.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói Mathlib là gì, cho biết kích thước của nó tại phiên bản cố định, và mô tả đường đi của một thay đổi từ một nhánh tới nhánh master;
- kể tên các thư mục chính của Mathlib, và tìm mô-đun khai báo một tên cho trước;
- đọc phần đầu của một tệp Mathlib, và giải thích một import tốn kém những gì;
- dùng không gian tên, `open`, các section và `variable`, và đọc ký hiệu dấu chấm như `h.trans h'`;
- đoán tên của một bổ đề từ phát biểu của nó, và viết một phát biểu từ một tên;
- đọc đầu ra của các linter, và thay một tên đã lỗi thời.

## Kiến thức cần có

Bạn cần Chương 1 tới Chương 4 của cuốn sách này: một tệp Lean, khung infoview, chứng minh bằng tactic, cấu trúc và lớp. Mục 5.3 dùng đồ thị có hướng (@def:kcon-directed-graph) và khái niệm đường đi trong đó. Các ví dụ lấy từ F1 và từ A1, chủ yếu là định lý hạng và số khuyết của ánh xạ tuyến tính (@thm:rank-nullity-maps).
