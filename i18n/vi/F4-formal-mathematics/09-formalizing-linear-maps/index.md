---
title: Hình thức hóa trọn vẹn một chương của A1
source: content/F4-formal-mathematics/09-formalizing-linear-maps/index.md
source_hash: "ceb01666"
translator: agent
reviewed_by: ""
---

Các chương trước chương này dạy từng phần của Lean một. Chương này ghép chúng lại trên một mẩu toán học thật. Nó lấy Chương 6 của A1, về ánh xạ tuyến tính, và biến các định nghĩa, định lý và chứng minh của chương đó thành một tệp Lean mà trình kiểm tra chấp nhận. Trên đường đi, nó gặp những câu hỏi của mọi công việc hình thức hóa. Ta tự xây dựng cái gì, và lấy cái gì từ thư viện? Ta phát biểu một định lý thế nào để nó nói đúng điều cuốn sách nói? Ta biến một chứng minh trên giấy thành một chứng minh mà máy kiểm tra được bằng cách nào? @fig:fla-opening cho thấy các phát biểu của A1 mà chương này hình thức hóa, và thứ tự mà chương làm việc đó.

::: figure fig:fla-opening {fig=f4-fla-opening width=1.0}
Các phát biểu của A1, Chương 6 mà chương này hình thức hóa, với một mũi tên từ mỗi phát biểu tới mỗi phát biểu mà chứng minh của nó dùng đến. Nhãn nhỏ tại một nút cho biết mục của chương này chứng minh phát biểu đó, hoặc BT. cho một bài tập. Hai nút màu xám đến từ A1, Chương 5, và chương này lấy chúng từ Mathlib. Định lý hạng và số khuyết nằm ở giữa: mọi hệ quả đều phụ thuộc vào nó.
:::

Mục 9.1 lập kế hoạch: các phát biểu, thứ tự của chúng, những gì chương này xây dựng và những gì nó lấy từ Mathlib, và cách bố trí tệp. Mục 9.2 định nghĩa ánh xạ tuyến tính hai lần, một lần như một cấu trúc riêng và một lần như các ánh xạ của Mathlib, và chứng minh rằng hai định nghĩa là như nhau. Mục 9.3 định nghĩa hạt nhân và ảnh, và chứng minh rằng chúng là các không gian con và rằng một ánh xạ là đơn ánh khi và chỉ khi hạt nhân của nó bằng không. Mục 9.4 chứng minh rằng mỗi ánh xạ tuyến tính từ $K^n$ tới $K^m$ là một ma trận. Mục 9.5 giải thích vì sao chương này lấy lý thuyết số chiều từ Mathlib, và trình bày việc mở rộng một cơ sở. Mục 9.6 chứng minh định lý hạng và số khuyết hai lần, một lần theo chứng minh của A1 và một lần trong năm dòng bằng một thương. Mục 9.7 chứng minh các hệ quả, và xem xét toàn bộ tệp.

## Mục tiêu

Sau chương này, bạn có thể:

- chia một chương toán học thành các phát biểu, tìm thứ tự mà chúng phụ thuộc vào nhau, và quyết định cái gì cần xây dựng và cái gì lấy từ Mathlib;
- viết các phát biểu hình thức cho các định nghĩa và định lý của một cuốn sách, với các giả thiết đúng, và kiểm tra chúng trước khi chứng minh;
- định nghĩa một cấu trúc cho một khái niệm đại số, chứng minh rằng nó khớp với khái niệm của Mathlib, và chuyển qua lại giữa hai khái niệm;
- dùng `LinearMap.ker`, `LinearMap.range`, `Submodule`, `Matrix.mulVecLin` và `Module.finrank` trong các phát biểu và chứng minh;
- biến một chứng minh trên giấy thành một chứng minh Lean, từng bước với `have`, và chọn các đối tượng làm cho chứng minh ngắn;
- so sánh các chứng minh của bạn với các chứng minh của Mathlib, và tìm bổ đề của Mathlib mà một bước cần đến.

## Kiến thức cần có

Bạn cần Chương 1 tới Chương 8 của cuốn sách này. Cụ thể, bạn cần các cấu trúc và lớp từ Chương 4 (@def:cls-subtype), hệ thống phân cấp các lớp đại số từ Chương 5, các cách tìm kiếm của Chương 6, các tactic của Chương 7, và các thương từ Mục 8.6. Về toán học, bạn cần A1, Chương 4 tới Chương 6: không gian vectơ, không gian con, cơ sở và số chiều (@thm:basis-exists), và ánh xạ tuyến tính cùng định lý hạng và số khuyết (@thm:rank-nullity-maps). Mục 9.6 dùng không gian thương từ A2, Chương 2 (@def:quo-quotient-space), nhưng mục này giải thích những gì nó cần.
