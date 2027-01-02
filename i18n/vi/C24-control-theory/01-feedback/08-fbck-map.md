---
title: Các câu hỏi của cuốn sách này
source: content/C24-control-theory/01-feedback/08-fbck-map.md
source_hash: "cbfd0c08"
translator: agent
reviewed_by: ""
---

Cây chổi của Mục 1.1 đặt ra một câu hỏi: có một luật điều khiển nào giữ nó thẳng đứng không? Phía sau câu hỏi đó có nhiều câu hỏi khác, và mỗi chương của cuốn sách này trả lời một trong số đó. Với mỗi câu hỏi, bảng dưới đây nêu các hệ, điều quyết định câu trả lời, và các chương.

| Câu hỏi | Hệ | Điều quyết định | Chương |
|---|---|---|---|
| Điều khiển có đưa được mọi trạng thái tới mọi trạng thái không? | $x' = A x + B u$; $x' = \sum_i u_i f_i(x)$ | hạng của $[B, A B, \dots, A^{n - 1} B]$; các móc Lie của các $f_i$ | 2 và 11 |
| Có tìm được trạng thái từ đầu ra không? | $x' = A x$, $y = C x$ | một hạng, đối ngẫu với hạng ở trên | 3 |
| Có luật điều khiển nào giữ trạng thái tại $0$ không? | $x' = A x + B u$, $u = K x$; $x' = f(x, u)$ | các trị riêng của $A + B K$; một hàm Lyapunov | 4 và 5 |
| Điều khiển nào có chi phí nhỏ nhất? | một chi phí $\int_0^T \ell(x, u) \, dt$ | một phương trình Riccati; nguyên lý cực đại; hàm giá trị | 6, 9 và 10 |
| Nếu dữ liệu có nhiễu thì sao? | $x$ và $y$ với sai số ngẫu nhiên | hệ số Kalman | 7 |
| Nếu mô hình sai thì sao? | một họ đối tượng điều khiển | một chuẩn của vòng kín | 8 |
| Có làm được như vậy cho một sợi dây và một thanh nóng không? | phương trình sóng và phương trình nhiệt | một bất đẳng thức quan sát | 12 |

Ba hàng đầu hỏi một hệ có thể làm được gì. Với các hệ tuyến tính, câu trả lời của chúng là các phép kiểm tra về hạng và về dấu, như trong Mục 1.6. Mục 1.7 thêm hai giới hạn vào các câu hỏi này: chỉ một cận cho điều khiển và một độ trễ đã quyết định điều mà phản hồi làm được. Hàng thứ tư gắn một cái giá cho mỗi điều khiển. Hàng thứ năm và hàng thứ sáu hỏi bao nhiêu phần của câu trả lời còn đứng vững khi thế giới khác với các phương trình. Hàng cuối chuyển sang các hệ có trạng thái là một hàm.

::: check chk:fbck-map
1. Hàng nào của bảng hỏi về cây chổi trên xe của Mục 1.4, khi phép đo duy nhất là góc?
2. Một mô hình $x' = a x + u$ bỏ qua độ trễ của Mục 1.7 là sai. Hàng nào hỏi một sai số như vậy phải trả giá bao nhiêu?
:::
