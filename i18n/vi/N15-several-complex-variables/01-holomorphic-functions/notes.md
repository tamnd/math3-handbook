---
title: "Ghi chú"
source: content/N15-several-complex-variables/01-holomorphic-functions/notes.md
source_hash: "93c4fddf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1899, William Osgood chứng minh rằng một hàm bị chặn là giải tích nếu hàm đó giải tích theo từng biến. Ông để ngỏ câu hỏi liệu có cần tính bị chặn hay không [@osgood1899]. Mục 4.3 đưa ra câu trả lời.

Năm 1907, Henri Poincaré chỉ ra rằng không phải lúc nào cũng có thể ánh xạ hai miền trong $\mathbb{C}^2$ lên nhau. Ông cũng tìm ra nhóm của hình cầu [@poincare1907a]. Phương pháp của ông giả thiết rằng các ánh xạ vẫn chính quy trên biên. Karl Reinhardt nhận xét điều này năm 1921 và không dùng đến giả thiết đó. Bài báo của Reinhardt phân biệt hình cầu và song đĩa [@reinhardt1921].

Bài báo dài năm 1931 của Henri Cartan chứng minh định lý duy nhất bằng các ánh xạ lặp và từ đó suy ra định lý về các miền tròn bị chặn (@cor:hsev-circular), cả hai trong trường hợp hai biến. Một chú thích cuối trang nói rằng chứng minh này cho các miền tròn đã có trong bài thông báo ngắn năm 1930 của ông. Chú thích đó nói thêm rằng Heinrich Behnke đã công bố một chứng minh cho một phần trong số các miền này khi Cartan thông báo định lý [@cartan1931].

## Đi tiếp từ đây

Chương 2 nghiên cứu các miền chỉ phụ thuộc vào giá trị tuyệt đối của các tọa độ, và định lý đầu tiên sai với $n = 1$: một lỗ hổng có thể biến mất. Các Chương 5 và 6 giải phương trình $\bar\partial$. Chương 8 trở lại các tập không điểm và các ánh xạ đơn ánh. Chương 11 đo các miền bằng mêtric Bergman.

Nhóm tự đẳng cấu của một miền bị chặn thì nhỏ: một tự đẳng cấu được xác định bởi giá trị và đạo hàm của nó tại một điểm. Nhóm của $\mathbb{C}^2$ lớn hơn nhiều, xem @exr:hsev-shears. Jean-Pierre Rosay và Walter Rudin nghiên cứu các ánh xạ từ $\mathbb{C}^n$ vào chính nó [@rosayrudin1988].

## Sách khác

Lars Hörmander [@hormander1990], R. Michael Range [@range1986] và Steven Krantz [@krantz2001] đã viết các sách giáo khoa về nhiều biến phức.

## Lean

Mathlib có tích phân trên một hình xuyến dưới tên `torusIntegral`, định lý đồng nhất cho các hàm giải tích, nguyên lý cực đại và định lý Liouville [@mathlib2026]. Ở đó ta không tìm thấy công thức Cauchy trên đa đĩa, bổ đề Osgood, hay toán tử $\bar\partial$ trên các dạng. Phát biểu trong @exr:hsev-lean xuất phát từ tính khả vi phức, và các lát cắt thay cho công thức còn thiếu.
