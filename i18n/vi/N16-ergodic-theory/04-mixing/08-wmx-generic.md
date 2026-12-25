---
title: "Điều gì là điển hình?"
source: content/N16-ergodic-theory/04-mixing/08-wmx-generic.md
source_hash: "efec9cfa"
translator: agent
reviewed_by: ""
---

Nếu bạn chọn một ánh xạ mà không theo kế hoạch nào, nó có những tính chất nào trong các tính chất trên? Mục này phát biểu những điều đã biết, không chứng minh.

Cho $G$ là tập các ánh xạ khả nghịch của $[0, 1)$ bảo toàn $m$, trong đó các ánh xạ trùng nhau hầu khắp nơi được coi là một. Ta nói rằng $T_j \to T$ trong tôpô yếu của $G$ nếu $m(T_jA \mathbin{\triangle} TA) \to 0$ với mỗi tập Borel $A$. Đây là sự hội tụ theo một mêtric đầy đủ trên $G$, nên theo định lý Baire một giao đếm được của các tập mở trù mật là trù mật (@thm:baire-category). Đó là một [[g-delta-set|tập $G_\delta$]]. Một tập [[meagre-set|thuộc phạm trù thứ nhất]] nếu phần bù của nó chứa một giao như vậy.

::: theorem thm:wmx-generic (Halmos, Rokhlin)
Trong $G$ với tôpô yếu, các ánh xạ trộn yếu tạo thành một tập $G_\delta$ trù mật [@halmos1944], và các ánh xạ trộn tạo thành một tập thuộc phạm trù thứ nhất [@rokhlin1948].
:::

Vậy theo nghĩa này phần lớn các ánh xạ giống như phép biến đổi Chacon: trộn yếu mà không trộn. Trong @exr:wmx-halmos ta chứng minh nửa thứ nhất. Nhiều ví dụ thường gặp là trộn, nên chúng không điển hình.

Hai bàn bi-a là những ví dụ như vậy. Trong bàn thứ nhất, một quả bóng chuyển động trên một xuyến phẳng có các vật cản hình tròn. Sinai nghiên cứu những bàn như thế, với cạnh cong về phía quả bóng tại mỗi điểm. Ông chứng minh rằng chúng ergodic và có một tính chất kéo theo tính trộn [@sinai1970]. Bàn thứ hai là sân vận động của @fig:apm-stadium, gồm hai nửa đường tròn nối với nhau bằng hai đoạn thẳng. Cạnh của nó cong theo chiều ngược lại. Bunimovich chứng minh rằng nó cũng ergodic và trộn [@bunimovich1979].

Mỗi hệ trộn có trộn bậc $3$ hay không? Tính đến tháng 12 năm 2026 chưa có câu trả lời nào đã được bình duyệt (@sec:wmx-orders). Với các ví dụ của chương này câu trả lời là có.

::: check chk:wmx-generic
1. Cho $R_\alpha$ là một phép quay của $[0, 1)$ và $\alpha_j \to \alpha$. Có phải $R_{\alpha_j} \to R_\alpha$ trong tôpô yếu không?
2. Một tập và phần bù của nó có thể cùng là các tập $G_\delta$ trù mật trong $G$ không?
:::
