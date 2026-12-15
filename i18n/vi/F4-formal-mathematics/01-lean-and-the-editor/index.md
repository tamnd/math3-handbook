---
title: Lean 4, trình soạn thảo và khung infoview
source: content/F4-formal-mathematics/01-lean-and-the-editor/index.md
source_hash: "285dc3b6"
translator: agent
reviewed_by: ""
---

Trong F1 bạn đã viết các chứng minh ngắn bằng Lean, phần lớn trong một trang web. Cuốn sách này đòi hỏi nhiều hơn: các chứng minh dài một trăm dòng, các tệp nhập lẫn nhau, và một thư viện có một phần tư triệu định lý. Cho công việc đó bạn cần Lean trên máy tính của chính bạn, một trình soạn thảo trao đổi với nó, và kỹ năng đọc những gì Lean nói lại. @fig:ide-opening cho thấy nơi mọi việc của cuốn sách này diễn ra: mã nguồn của một chứng minh ở bên trái, và ở bên phải là trạng thái của chứng minh tại con trỏ.

::: figure fig:ide-opening {fig=f4-ide-opening width=1.0}
Trình soạn thảo và khung infoview. Khung bên trái chứa một tệp Lean với một chứng minh rằng tổng của hai số chẵn là số chẵn. Con trỏ ở cuối dòng 7. Khung bên phải, khung infoview, cho thấy những gì còn phải chứng minh tại điểm đó: các biến, hai giả thiết và đích sau dấu chữ T ngang.
:::

Chương này nói về công cụ, không nói về toán học mới. Nó cài đặt Lean 4 và Mathlib, và mở một tệp đầu tiên. Sau đó nó đọc khung infoview từng dòng một, và đọc bốn thông báo lỗi mà bạn sẽ gặp nhiều nhất. Cuối cùng, nó tạo một dự án của riêng bạn và chỉ ra chỗ cần tìm khi bạn bị mắc kẹt. Các chứng minh trong chương cố ý được làm dễ, để bạn có thể dồn toàn bộ sự chú ý vào những gì các công cụ hiển thị.

Hãy đọc chương này với Lean mở bên cạnh. Hãy gõ từng đoạn mã, di chuyển con trỏ qua nó, và so sánh khung infoview với văn bản. Mỗi đoạn mã của cuốn sách đã được kiểm tra trên một phiên bản cố định của Lean và Mathlib. @sec:ide-project nói đó là phiên bản nào, và vì sao phiên bản lại quan trọng.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được một trợ lý chứng minh là gì, và Lean, Lake, elan và Mathlib mỗi thứ làm gì;
- cài đặt Lean 4 và Mathlib, và mở một tệp trong VS Code hay trong trình soạn thảo web;
- viết một tệp Lean với `import`, `#check`, `#eval`, `#print`, `example`, `theorem`, chú thích và chuỗi tài liệu, và gõ các ký hiệu của nó bằng chữ viết tắt;
- đọc một mục tiêu trong khung infoview: các biến, các giả thiết, dấu chữ T ngang và đích, trước và sau mỗi tactic;
- đọc một lỗi không khớp kiểu, một định danh không xác định, một tactic thất bại và một mục tiêu chưa giải xong, và sửa từng lỗi;
- dùng `sorry` để để lại một phần của chứng minh cho sau, và tìm từng `sorry` bằng `#print axioms`;
- tạo một dự án Lake phụ thuộc vào một phiên bản cố định của Mathlib;
- tìm một bổ đề trong tài liệu, đọc mã nguồn của nó, và đặt một câu hỏi kèm một ví dụ tối thiểu chạy được.

## Kiến thức cần có

Bạn cần Chương 12 của F1, và nhất là @sec:paper-to-lean: các tactic `intro`, `exact`, `rw`, `rcases`, `use`, `constructor` và `ring`, và ý nghĩa của một [[tactic|tactic]] (@def:tactic). Các ví dụ dùng số chẵn, tổng và quy nạp từ Chương 3 và 7 của F1. Chương này không dùng A1.

Bạn cần một máy tính mà bạn có thể cài chương trình lên, và khoảng 7 GB dung lượng đĩa trống cho Mathlib. Nếu bạn không cài được chương trình, trình soạn thảo web của @sec:ide-install chạy được mọi đoạn mã của chương này trừ các đoạn của @sec:ide-project.
