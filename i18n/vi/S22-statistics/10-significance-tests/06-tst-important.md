---
title: "Có ý nghĩa thống kê không có nghĩa là quan trọng"
source: content/S22-statistics/10-significance-tests/06-tst-important.md
source_hash: "c244c0a9"
translator: agent
reviewed_by: ""
---

Từ “có ý nghĩa” trong lời nói hằng ngày có nghĩa là “lớn” hay “đáng chú ý”. Trong thống kê, nó chỉ có nghĩa là “khó giải thích bằng ngẫu nhiên”. Mục này cho thấy ba cách mà hai nghĩa đó tách rời nhau.

## Mẫu lớn tìm ra hiệu ứng nhỏ

::: example ex:tst-million (Một triệu lần tung)
Một đồng xu được tung $n = 1\,000\,000$ lần và cho 501 000 lần ngửa. Vậy $\hat{p} = 0.501$. Dưới $H_0\colon p = 0.5$, sai số chuẩn là $\sqrt{0.25/1\,000\,000} = 0.0005$, và
$$ z = \frac{0.501 - 0.5}{0.0005} = 2 . $$
Giá trị p hai phía là $2\bigl(1 - \Phi(2)\bigr) \approx 0.046$, có ý nghĩa ở mức 5%. Nhưng khoảng 95% cho $p$ là $0.501 \pm 1.96 \cdot 0.0005$, từ 0.50002 đến 0.50198. Đồng xu lệch nhiều nhất là 0.2 điểm phần trăm, điều chẳng quan trọng với bất kỳ ai tung đồng xu.
:::

Thống kê $z$ là hiệu chia cho sai số chuẩn, và sai số chuẩn co lại như $\frac{1}{\sqrt{n}}$ theo @prop:sdi-square-root. Vậy với một hiệu cố định $\hat{p} - p_0 \neq 0$, giá trị $|z|$ tăng như $\sqrt{n}$. Với đủ dữ liệu, mọi hiệu đều trở nên có ý nghĩa, dù nhỏ đến đâu. Một giá trị p đo độ mạnh của bằng chứng, không đo độ lớn của hiệu ứng.

Vậy hãy báo cáo độ lớn của hiệu ứng bằng một khoảng tin cậy, như ở Chương 9, chứ không chỉ báo cáo giá trị p. Khi đó người đọc có thể tự quyết định hiệu ứng có quan trọng không.

::: pitfall
Điều ngược lại cũng xảy ra. Một nghiên cứu nhỏ có thể tìm ra một hiệu ứng lớn mà không có ý nghĩa, vì sai số chuẩn lớn. “Không có ý nghĩa” trong một nghiên cứu nhỏ không có nghĩa là “không có hiệu ứng”. Nó có thể có nghĩa là nghiên cứu có lực thấp, như ở Mục 5.
:::

## Nhiều phép kiểm định

Giả sử một nhà nghiên cứu kiểm định 20 loại thực phẩm xem có liên hệ với chứng đau đầu không, và không loại nào có liên hệ cả. Mỗi phép kiểm định có mức 0.05. Khả năng có ít nhất một phép kiểm định có ý nghĩa là bao nhiêu?

::: proposition prop:tst-many (Nhiều phép kiểm định)
Thực hiện $k$ phép kiểm định độc lập, mỗi phép có xác suất $\alpha$ mắc sai lầm loại I, và giả sử mọi giả thuyết không đều đúng. Khi đó xác suất để ít nhất một phép kiểm định cho kết quả có ý nghĩa là $1 - (1 - \alpha)^k$.
:::

::: proof
Mỗi phép kiểm định không có ý nghĩa với xác suất $1 - \alpha$. Với các phép kiểm định ở mức $\alpha$, điều này đúng một cách xấp xỉ, theo @prop:tst-type-one. Các phép kiểm định là độc lập, nên xác suất để cả $k$ phép đều không có ý nghĩa là tích $(1 - \alpha)^k$. Biến cố “ít nhất một phép có ý nghĩa” là phần bù của “không phép nào có ý nghĩa”, nên xác suất của nó là $1 - (1 - \alpha)^k$.
:::

Với 20 phép kiểm định ở mức 0.05, xác suất là $1 - 0.95^{20} \approx 0.64$. Vậy khả năng xuất hiện một loại thực phẩm “có ý nghĩa” là lớn hơn một nửa, kể cả khi không loại nào có tác dụng gì. @fig:tst-many cho thấy xác suất này với từ 1 đến 30 phép kiểm định.

::: figure fig:tst-many {fig=s22-tst-many width=1}
Xác suất có ít nhất một kết quả có ý nghĩa trong $k$ phép kiểm định độc lập ở mức 0.05, khi mọi giả thuyết không đều đúng. Nó là 0.05 với một phép kiểm định, 0.23 với 5 phép và 0.64 với 20 phép.
:::

::: pitfall
Một nghiên cứu báo cáo một kết quả có ý nghĩa trong số nhiều phép kiểm định, mà không nói đã chạy bao nhiêu phép kiểm định, có thể gây hiểu lầm. Hãy hỏi đã có bao nhiêu phép so sánh. Một kết quả tìm ra theo cách này cần một nghiên cứu mới, với dữ liệu mới, để kiểm định lại.
:::

## Điều mà một phép kiểm định không thấy được

Một phép kiểm định chỉ đo sai số ngẫu nhiên. Nó giả định rằng dữ liệu là một mẫu ngẫu nhiên, hoặc rằng các nhóm được lập một cách ngẫu nhiên. Nếu mẫu có [[selection-bias|sai lệch chọn mẫu]] hay [[nonresponse-bias|sai lệch do không trả lời]], một giá trị p nhỏ không sửa được điều đó. Nếu dữ liệu đến từ một [[observational-study|nghiên cứu quan sát]], một sự khác biệt có ý nghĩa có thể đến từ một [[confounding-variable|biến gây nhiễu]], chứ không phải từ nguyên nhân mà ta nghĩ đến. Một phép kiểm định nói rằng sự ngẫu nhiên hiếm khi cho một kết quả như vậy. Nó không nói vì sao có kết quả đó.

::: check chk:tst-important
1. Một nghiên cứu trên 50 000 học sinh thấy rằng học sinh ăn sáng đạt điểm cao hơn 0.3 điểm trong một bài kiểm tra thang 100 điểm, với $p = 0.001$. Hiệu ứng có ý nghĩa không? Nó có quan trọng không?
2. Mười phép kiểm định độc lập được thực hiện ở mức 0.05, và cả mười giả thuyết không đều đúng. Xác suất có ít nhất một kết quả có ý nghĩa là bao nhiêu?
3. Vì sao một khoảng tin cậy thường hữu ích hơn một giá trị p?
:::
