---
title: Hàm
source: content/F1-proofs/05-functions/index.md
source_hash: "18bc0a70"
translator: agent
reviewed_by: ""
---

Lấy các số $-2$, $-1$, $0$, $1$ và $2$, rồi bình phương từng số. Bạn được $4$, $1$, $0$, $1$ và $4$. Quy tắc này đưa mỗi số của danh sách đầu tới đúng một số. Hai số có thể đi tới cùng một chỗ, vì $(-2)^2 = 2^2$, và có những số ở phía đích không nhận được gì, chẳng hạn 2 và 3. @fig:arrow-diagram vẽ quy tắc này thành một tập các mũi tên, mỗi số bên trái có đúng một mũi tên đi ra.

::: figure fig:arrow-diagram {fig=f1-arrow-diagram width=0.5}
Quy tắc bình phương từ $A = \{-2, -1, 0, 1, 2\}$ tới $B = \{0, 1, 2, 3, 4\}$. Mỗi phần tử của $A$ có đúng một mũi tên đi ra. Các phần tử được đánh dấu của $B$, cụ thể là 0, 1 và 4, là các giá trị mà quy tắc nhận.
:::

Một quy tắc như vậy là một hàm. Ở trường phổ thông, bạn đã gặp hàm dưới dạng công thức, như $f(x) = 2x + 1$, và dưới dạng đồ thị trong mặt phẳng. Trong chương này, một hàm là một quy tắc bất kỳ cho một đầu ra ứng với mỗi đầu vào, và đầu vào, đầu ra có thể là số, điểm, tập hợp, từ ngữ hay các đối tượng khác. Ta định nghĩa hàm bằng các tập hợp của Chương 4, để mỗi phát biểu về một hàm trở thành một phát biểu về tập hợp mà bạn có thể chứng minh. Sau đó ta đặt ba câu hỏi về một hàm. Các đầu vào khác nhau có luôn cho các đầu ra khác nhau không? Mỗi đầu ra có thể có đều xuất hiện không? Ta có thể chạy quy tắc theo chiều ngược lại không? Các câu trả lời dẫn tới đơn ánh, toàn ánh, song ánh và hàm ngược. Những ý này trở lại trong mọi chương sau: Chương 10 dùng song ánh để đếm các tập vô hạn, còn đại số tuyến tính nghiên cứu các hàm tương thích với phép cộng. Mục cuối cho thấy Lean viết hàm như thế nào và kiểm tra một chứng minh về hàm ra sao.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định một quy tắc với tập xác định và tập đích cho trước có phải là một hàm hay không, và vẽ nó thành một sơ đồ mũi tên hoặc một đồ thị;
- tính ảnh của một tập và nghịch ảnh của một tập qua một hàm;
- lập hàm hợp của hai hàm, và giải thích vì sao $g \circ f$ và $f \circ g$ thường khác nhau;
- chứng minh một hàm là đơn ánh, toàn ánh hay song ánh, và bác bỏ điều đó bằng một phản ví dụ;
- chứng minh một hàm có hàm ngược khi và chỉ khi nó là song ánh, và tìm hàm ngược;
- phân biệt nghịch đảo trái với nghịch đảo phải và liên hệ chúng với đơn ánh và toàn ánh;
- đọc một dãy và một họ được đánh chỉ số như một hàm, và đếm số hàm giữa hai tập hữu hạn;
- đọc một chứng minh Lean ngắn về hàm.

## Kiến thức cần có

Bạn cần các tập hợp của Chương 4: phần tử và tập con (@def:subset), cách chứng minh hai tập bằng nhau bằng hai bao hàm thức (@prop:extensionality), hợp, giao và phần bù, họ được đánh chỉ số (@def:indexed-union) và tích Descartes (@def:cartesian-product). Từ Chương 1 đến Chương 3, bạn cần logic của “với mọi” và “tồn tại”, chứng minh trực tiếp, chứng minh bằng phản chứng và phản ví dụ. Từ trường phổ thông, bạn cần các công thức của hàm như $2x + 1$, $x^2$ và $\sqrt{x}$, cùng đồ thị của chúng.
