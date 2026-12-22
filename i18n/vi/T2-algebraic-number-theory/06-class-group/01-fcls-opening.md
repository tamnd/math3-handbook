---
title: "Một bảng"
source: content/T2-algebraic-number-theory/06-class-group/01-fcls-opening.md
source_hash: "b4c9fbf8"
translator: agent
reviewed_by: ""
---


Trong $\mathbb{Z}[\sqrt{-5}]$, số $6$ có hai cách phân tích $2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ thành các phần tử bất khả quy. Chương 3 giải thích chúng bằng các iđêan. Bốn thừa số tách thành các iđêan nguyên tố $\mathfrak{p}_2$, $\mathfrak{p}_3$ và $\mathfrak{p}_3'$, và hai cách phân tích ghép các iđêan nguyên tố này theo hai cách. Nhóm lớp $\operatorname{Cl}(K)$ đo xem một vành cho phép bao nhiêu cách ghép lại như vậy. Nó có cấp $1$ khi và chỉ khi $\mathcal{O}_K$ là một miền iđêan chính, và điều này xảy ra khi và chỉ khi $\mathcal{O}_K$ có tính phân tích duy nhất (A7, @prop:dede-class-trivial). Với $\mathbb{Z}[\sqrt{-5}]$, cấp là $2$ (@prop:dede-class-z-sqrt-5).

Vậy câu hỏi của chương này là: $\operatorname{Cl}(K)$ lớn đến đâu? Thậm chí nó có hữu hạn không? Chương 3 đã trả lời cho các trường bậc hai ảo. Ở đó, mọi lớp chứa một iđêan có chuẩn nhiều nhất là $\sqrt{\lvert d_K\rvert/3}$ (@prop:idfn-class-bound), và chỉ hữu hạn iđêan có chuẩn bị chặn (@prop:idfn-finite). Chứng minh đó dùng một vectơ ngắn nhất của một dàn trong mặt phẳng, và nó không mở rộng được cho $\mathbb{Q}(\sqrt 2)$ hay cho $\mathbb{Q}(\sqrt[3]{7})$.

## Các con số

Bảng dưới đây liệt kê cấp của $\operatorname{Cl}(K)$ với các trường bậc hai $K = \mathbb{Q}(\sqrt{-d})$ và $K = \mathbb{Q}(\sqrt d)$ với $d$ không có nhân tử bình phương từ $2$ đến $47$. Các cột $-d$ cho cấp với $\mathbb{Q}(\sqrt{-d})$, và các cột $+d$ cho cấp với $\mathbb{Q}(\sqrt d)$. @sec:fcls-finite gọi cấp này là số lớp $h_K$.

| $d$ | $-d$ | $+d$ | $d$ | $-d$ | $+d$ | $d$ | $-d$ | $+d$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $2$ | $1$ | $1$ | $17$ | $4$ | $1$ | $34$ | $4$ | $2$ |
| $3$ | $1$ | $1$ | $19$ | $1$ | $1$ | $35$ | $2$ | $2$ |
| $5$ | $2$ | $1$ | $21$ | $4$ | $1$ | $37$ | $2$ | $1$ |
| $6$ | $2$ | $1$ | $22$ | $2$ | $1$ | $38$ | $6$ | $1$ |
| $7$ | $1$ | $1$ | $23$ | $3$ | $1$ | $39$ | $4$ | $2$ |
| $10$ | $2$ | $2$ | $26$ | $6$ | $2$ | $41$ | $8$ | $1$ |
| $11$ | $1$ | $1$ | $29$ | $6$ | $1$ | $42$ | $4$ | $2$ |
| $13$ | $2$ | $1$ | $30$ | $4$ | $2$ | $43$ | $1$ | $1$ |
| $14$ | $4$ | $1$ | $31$ | $3$ | $1$ | $46$ | $4$ | $1$ |
| $15$ | $2$ | $2$ | $33$ | $4$ | $1$ | $47$ | $5$ | $1$ |

Mắt ta thấy ít trật tự ở đây. Ở phía ảo, các giá trị nhảy lung tung: $1$ tại $d = 43$, $8$ tại $d = 41$, và $5$ tại $d = 47$. Các giá trị chẵn hay gặp, còn các giá trị lẻ khác $1$ thì hiếm. Ở phía thực, hầu như mọi giá trị là $1$ hoặc $2$. @fig:fcls-opening cho thấy cùng điều đó với $\lvert d \rvert \leq 200$. Trong $122$ trường ảo ở đó, $9$ trường có số lớp $1$, và số lớp lớn nhất là $20$, tại $d = -194$. Trong $121$ trường thực, $68$ trường có số lớp $1$, và chỉ $d = 79$, $142$ và năm giá trị $82$, $130$, $145$, $170$, $195$ cho $3$ hoặc $4$.

Với một trường thực, ta dùng nhóm lớp của Chương 3, trong đó mọi iđêan chính nằm trong một lớp. Chương 8 còn có một nhóm lớp hẹp, trong đó một iđêan chính phải có một phần tử sinh có chuẩn dương. Cấp của nhóm đó có thể lớn gấp đôi.

## Điều ta chứng minh

Bảng này gợi ra hai loại câu hỏi. Các câu hỏi loại thứ nhất có câu trả lời trong chương này.

1. Nhóm lớp của mọi trường số có hữu hạn không? Có (@thm:fcls-finite).
2. Ta tính nó như thế nào, và làm sao biết rằng câu trả lời là đúng? @sec:fcls-by-hand làm điều đó bằng tay, và @sec:fcls-machine bằng một ma trận.
3. Ta làm được gì với tính hữu hạn? @sec:fcls-equations dùng nó để giải các phương trình, và @sec:fcls-s-integers làm cho mọi iđêan trở thành iđêan chính.

Các câu hỏi loại thứ hai là về sự phân bố của các con số. Những trường ảo nào có số lớp $1$? Có vô hạn trường thực với số lớp $1$ không? $3$ chia hết $h_K$ thường xuyên đến mức nào? Câu thứ nhất có một câu trả lời đầy đủ, nhưng không dễ. Câu thứ hai vẫn còn mở. Với câu thứ ba, có một giả thuyết mà @exr:fcls-cohen-lenstra kiểm thử.

::: remark rem:fcls-nine-fields (Số lớp một)
Các trường bậc hai ảo có số lớp $1$ là chín trường $\mathbb{Q}(\sqrt{-d})$ với $d = 1, 2, 3, 7, 11, 19, 43, 67, 163$ (@thm:qfld-class-number-one). Chứng minh rằng không còn trường nào khác đến sau Gauss hơn một thế kỷ, và Chương 8 kể câu chuyện của nó.
:::

Mỗi số trong bảng được tính hai lần: bằng các iđêan với chương trình của @sec:fcls-machine, và bằng các dạng rút gọn của Chương 8. Hai phép tính khớp nhau với cả $243$ trường có $\lvert d \rvert \leq 200$.

::: check chk:fcls-opening
1. Đọc từ bảng các trường $\mathbb{Q}(\sqrt{-d})$ với $2 \leq d \leq 47$ mà trong đó mọi iđêan là iđêan chính.
2. Trong $\mathbb{Z}[\sqrt{-6}]$, viết $6$ thành tích các phần tử bất khả quy theo hai cách.
3. Bảng cho $6$ với $\mathbb{Q}(\sqrt{-26})$. Số này giải thích nghiệm nào của $y^2 + 26 = x^3$ (@sec:idfn-equations)?
:::
