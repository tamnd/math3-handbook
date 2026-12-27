---
title: "Các câu hỏi của cuốn sách này"
source: content/F13-proof-theory/01-hilberts-program/08-hilp-questions.md
source_hash: "3b2fd7cc"
translator: agent
reviewed_by: ""
---

Chương trình Hilbert đặt một câu hỏi về một lý thuyết $T$: nó có phi mâu thuẫn không? Sau Gödel, câu trả lời cần đến một lý thuyết thứ hai, lý thuyết mà trong đó ta chứng minh tính phi mâu thuẫn. Điều này biến một câu hỏi thành nhiều câu hỏi, và chúng có những câu trả lời thú vị ngay cả khi không ai nghi ngờ rằng $T$ phi mâu thuẫn.

- *Bằng phép quy nạp nào ta có thể chứng minh rằng $T$ phi mâu thuẫn?* Lý thuyết $\mathsf{PRA}$ không chứng minh $\mathrm{Con}_T$ cho một lý thuyết $T$ chứa nó. Ta thêm một nguyên lý quy nạp dọc theo một thứ tự ngày càng dài cho đến khi chứng minh được. Thứ tự này phải dài bao nhiêu?
- *Lý thuyết $T$ chứng minh những số thứ tự nào được sắp thứ tự tốt?* Nếu $T$ chứng minh quy nạp dọc theo một thứ tự đủ dài cho câu hỏi thứ nhất thì nó sẽ chứng minh tính phi mâu thuẫn của chính nó. Vì vậy hai câu hỏi có liên hệ với nhau, và có một ranh giới.
- *Lý thuyết $T$ chứng minh những hàm nào là toàn phần?* Một lý thuyết có thể biết một chương trình máy tính mà vẫn không chứng minh rằng chương trình ấy dừng với mỗi đầu vào. Các hàm mà $T$ xử lý được có độ tăng bị giới hạn.
- *Lý thuyết $T$ bỏ sót những mệnh đề tổ hợp đúng nào?* Câu $\mathrm{Con}_T$ nói về các chứng minh. Có hay không những mệnh đề về các số, các cây hoặc các màu mà $T$ cũng không chứng minh?
- *Lý thuyết $T$ bảo toàn trên lý thuyết yếu hơn nào, và đối với những câu nào?* Đây là câu hỏi @eq:hilp-remaining-question.

Với $\mathsf{PA}$, cuốn sách này trả lời cả năm câu hỏi. Bảng dưới đây có các câu trả lời cùng với các mục chứng minh chúng, và @fig:hilp-questions chỉ ra con đường. Những từ bạn chưa biết sẽ được giải thích trong các mục đó.

| Câu hỏi | Câu trả lời cho $\mathsf{PA}$ | Mục |
| --- | --- | --- |
| Phép quy nạp nào chứng minh rằng nó phi mâu thuẫn? | lý thuyết $\mathsf{PRA}$ và nguyên lý rằng không dãy đệ quy nguyên thủy nào gồm các số thứ tự nhỏ hơn $\varepsilon_0$ giảm mãi mãi | 4.8 |
| Nó chứng minh những số thứ tự nào được sắp thứ tự tốt? | các số thứ tự nhỏ hơn $\varepsilon_0$, nhưng không gồm chính $\varepsilon_0$ | 4.6, 4.7 |
| Nó chứng minh những hàm nào là toàn phần? | các hàm mà một chương trình tính được trong thời gian $F_{\alpha}(n + 1)$ với một $\alpha < \varepsilon_0$ nào đó, trong đó $F_{\alpha}$ là hệ thống phân cấp tăng nhanh | 5.7 |
| Nó bỏ sót những mệnh đề đúng nào? | định lý Goodstein, sự kết thúc của trò chơi hydra, nguyên lý Paris-Harrington | 6.3, 6.5, 6.7 |
| Nó bảo toàn trên lý thuyết yếu hơn nào? | trên số học với logic trực giác, đối với các câu $\forall x \, \exists y \, \theta$ với $\theta$ bị chặn | 7.4 |

::: figure fig:hilp-questions {fig=f13-hilp-questions width=1.0}
Năm câu hỏi về một lý thuyết và các chương của cuốn sách này trả lời chúng cho số học Peano. Chương 4 trả lời hai câu đầu, Chương 5 trả lời câu thứ ba và Chương 6 trả lời câu thứ tư. Chương 7 trả lời câu cuối cùng. Các Chương 8 đến 12 đặt cùng các câu hỏi đó cho các lý thuyết yếu hơn và mạnh hơn.
:::

Một số thứ tự, $\varepsilon_0$, đứng trong ba hàng đầu, và nó cũng ở phía sau hàng thứ tư. Đây không phải là ngẫu nhiên. Mọi câu trả lời đều đến từ một phương pháp chung. Ta lấy một chứng minh trong $\mathsf{PA}$, biến nó thành một chứng minh không có đường vòng, và đo chiều cao của kết quả bằng một số thứ tự. Phương pháp này bắt đầu ở Chương 2 chỉ với logic.

Còn có một câu hỏi mà bảng không có: một chứng minh của tính phi mâu thuẫn dùng $\varepsilon_0$ có còn hữu hạn luận hay không? Phép quy nạp của Gentzen nói về những thứ tự mà ta tính toán được với chúng, và mỗi bước của nó là một phép kiểm tra hữu hạn. Nhưng cả phép quy nạp ấy thì vượt ra ngoài $\mathsf{PRA}$. Có gọi nó là hữu hạn hay không là chuyện dùng từ. Nó vượt ra ngoài $\mathsf{PRA}$ bao xa là chuyện của toán học, và đó là điều ta nghiên cứu.

::: check chk:hilp-questions

1. Giả sử $T$ chứa $\mathsf{PRA}$ và chứng minh nguyên lý quy nạp được dùng cho $\mathrm{Con}_T$ trong hàng thứ nhất. Từ đó suy ra điều gì?
2. Hàng nào của bảng có loại mệnh đề về $\mathsf{PA}$ mà các định lý Gödel đã cho sẵn một ví dụ?
:::
