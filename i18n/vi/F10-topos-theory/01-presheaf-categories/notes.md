---
title: "Ghi chú"
source: content/F10-topos-theory/01-presheaf-categories/notes.md
source_hash: "7eb31486"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1964 Lawvere đưa ra các tiên đề cho phạm trù các tập hợp chỉ nói về các ánh xạ [@lawvere1964]. Trong cách tiếp cận của ông, một tập hợp là một vật của một phạm trù, và một phần tử là một ánh xạ từ vật cuối, như trong @def:pshf-global-element. Các phạm trù của chương này thỏa mãn nhiều tiên đề trong số đó nhưng không phải tất cả. Chúng có quá ít phần tử toàn cục, và logic của chúng không cổ điển, như @thm:pshf-boolean chỉ ra.

Lawvere trở lại chủ đề này trong một bài báo năm 1976 về các đại lượng biến thiên và các cấu trúc biến thiên trong các topos [@lawvere1976]. Tên bài báo cho thấy quan điểm của chương này. Một tiền bó là một tập hợp biến thiên, và một ánh xạ giữa các tiền bó là một hàm biến thiên cùng với nó.

Logic của các giai đoạn có trước các topos. Heyting công bố các quy tắc hình thức cho logic trực giác vào năm 1930 [@vanatten2008, Mục 4.4], và các đại số của @def:pshf-heyting-algebra mang tên ông. Năm 1965 Kripke đưa ra các mô hình của logic trực giác với một tập các trạng thái hiểu biết, sắp thứ tự theo sự lớn lên [@kripke1965]. Mô hình cho biết công thức nào được biết tại mỗi trạng thái. Một công thức được biết tại một trạng thái thì vẫn được biết tại mỗi trạng thái về sau, như một phần tử của một tiền bó con vẫn nằm trong nó qua phép hạn chế. Kripke chứng minh rằng logic vị từ trực giác là đúng đắn và đầy đủ đối với các mô hình này. @prop:pshf-implication là mệnh đề của các mô hình này cho phép kéo theo, đọc cho các tiền bó con.

Các bài giảng của Moerdijk và van Oosten bắt đầu bằng các tiền bó [@moerdijkvanoosten2007, Chương 1]. Mục 1.1 của các bài giảng ấy hỏi các tiền bó của một phạm trù quyết định phạm trù ấy đến mức nào, và @exr:pshf-cauchy đi theo mục đó.

## Đi tiếp từ đây

Chương 5 lấy các tính chất của Mục 1.2 đến 1.6 làm tiên đề, và các phạm trù các tiền bó là những ví dụ đầu tiên của nó. Chương 6 đọc các công thức trong một topos, và với các tiền bó, cách đọc theo từng giai đoạn của @prop:pshf-implication trở lại ở đó.

Chương 2 chọn một số sàng của @def:pshf-sieve và gọi chúng là sàng phủ. Sau đó Chương 3 đòi hỏi ở một tiền bó rằng các phần tử của nó dán được từ các mảnh tương thích trên một sàng phủ. Các hàm tử $f_! \dashv f^* \dashv f_*$ của @thm:pshf-change-of-base là những ví dụ đầu tiên về các cấu xạ hình học của Chương 7. F7 nghiên cứu riêng các mô hình Kripke của logic trực giác. D3 xem các đồ thị là các tập với một quan hệ. Đó là một phạm trù khác với các đồ thị của chương này, vốn có thể có nhiều cạnh giữa hai đỉnh.

Gói `examples/F10/sieves` liệt kê các sàng trên mỗi vật của một phạm trù hữu hạn và dựng $\Omega$ như một tiền bó. Nó còn tính ánh xạ phân loại của một tiền bó con. Các phép thử của nó kiểm tra các số đếm của @sec:pshf-omega-examples và của một số bài tập.

Trong Mathlib [@mathlib2026], một sàng là `CategoryTheory.Sieve`, và một tiền bó con là `CategoryTheory.Subfunctor`, cùng với dàn đầy đủ của nó. Một bộ phân loại vật con là cấu trúc `CategoryTheory.Subobject.Classifier`, và `CategoryTheory.Presheaf.classifier` cho một bộ phân loại như thế cho các tiền bó trên một phạm trù nhỏ, như trong @thm:pshf-classifier. Các đại số Heyting là lớp `HeytingAlgebra`. Phép tương đương của @thm:pshf-slice là `CategoryTheory.overEquivPresheafCostructuredArrow`.

## Sách khác

Chương I của [@maclanemoerdijk1992], “Categories of Functors” (Các phạm trù hàm tử), là trình bày chuẩn về chủ đề của chương này. Chương đầu tiên trong các bài giảng của Moerdijk và van Oosten trình bày cùng nội dung ở dạng ngắn gọn, có bài tập [@moerdijkvanoosten2007, Chương 1]. Leinster cho một nhập môn ngắn, không hình thức, cho những người đọc đã biết một ít lý thuyết phạm trù [@leinster2011]. Cuốn sách của Riehl trình bày bổ đề Yoneda và phạm trù các phần tử mà chương này dùng [@riehl2016].
