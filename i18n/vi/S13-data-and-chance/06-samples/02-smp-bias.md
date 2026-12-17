---
title: Mẫu bị lệch
source: content/S13-data-and-chance/06-samples/02-smp-bias.md
source_hash: "f948d255"
translator: agent
reviewed_by: ""
---

Leo cũng muốn biết học sinh khối 7 đọc sách bao nhiêu. Vào giờ ăn trưa, bạn ấy đến thư viện, hỏi 10 học sinh khối 7 mà bạn ấy gặp ở đó, và được số trung bình cộng 134.5 phút mỗi tuần. Sau đó Mai hỏi cả 60 học sinh khối 7, và số trung bình cộng của các bạn là 70 phút. @fig:smp-bias cho thấy điều gì đã sai.

::: figure fig:smp-bias {fig=s13-smp-bias width=1}
Thời gian đọc sách của 60 học sinh khối 7. Các chấm tô đậm là 10 học sinh ở thư viện. Số trung bình cộng của các bạn ấy, 134.5 phút, cao hơn nhiều so với số trung bình cộng của cả 60 học sinh, 70 phút.
:::

Những học sinh dành giờ ăn trưa ở thư viện đọc sách nhiều hơn phần lớn học sinh khác. Cách chọn của Leo chủ yếu gặp những bạn mê đọc sách, nên câu trả lời của bạn ấy quá cao.

## Một cách chọn thiên vị một số phần tử

::: definition def:smp-biased (Mẫu bị lệch) {lean="none: the school word for a sample whose way of choosing favours some members of the population, so that its results tend to be too high or too low"}
Một mẫu là một **mẫu bị lệch** khi cách chọn nó thiên vị một số phần tử của tổng thể hơn những phần tử khác, khiến kết quả của nó có xu hướng quá cao hoặc quá thấp.
:::

Sự lệch là một tính chất của cách chọn. Một số cách thường cho mẫu bị lệch là:

- hỏi những người dễ gặp, như bạn bè hoặc học sinh ở một chỗ;
- để mọi người tự chọn có trả lời hay không, như với một cuộc bình chọn trên trang web, vì những người quan tâm nhất trả lời nhiều nhất;
- hỏi ở một nơi hoặc vào một lúc có liên quan đến câu hỏi, như hỏi về việc đi xe đạp ở chỗ để xe đạp.

Vì sao một mẫu lấy từ một phần của tổng thể lại dễ gây hiểu sai đến vậy? Mệnh đề tiếp theo cho thấy số trung bình cộng của một tổng thể được tạo thành từ số trung bình cộng của các phần của nó như thế nào.

::: proposition prop:smp-parts (Số trung bình cộng của một tổng thể gồm hai phần)
Một tổng thể gồm hai phần, với $N_1$ và $N_2$ phần tử. Một dữ liệu nào đó có số trung bình cộng $m_1$ ở phần thứ nhất và $m_2$ ở phần thứ hai. Khi đó số trung bình cộng của cả tổng thể là
$$
m = \frac{N_1 \times m_1 + N_2 \times m_2}{N_1 + N_2},
$$
và $m$ nằm từ số nhỏ hơn đến số lớn hơn trong hai số $m_1$ và $m_2$.
:::

::: proof
Tổng các giá trị của phần thứ nhất là $N_1 \times m_1$, và tổng của phần thứ hai là $N_2 \times m_2$. Cả tổng thể có $N_1 + N_2$ phần tử, nên số trung bình cộng của nó là tổng chung chia cho $N_1 + N_2$, chính là công thức trên. Giả sử $m_1 \leq m_2$. Khi đó $N_1 \times m_1 + N_2 \times m_2$ không nhỏ hơn $N_1 \times m_1 + N_2 \times m_1 = (N_1 + N_2) \times m_1$, và không lớn hơn $(N_1 + N_2) \times m_2$. Chia cho $N_1 + N_2$ ta được $m_1 \leq m \leq m_2$.
:::

Vậy một mẫu lấy từ một phần chỉ có thể ước lượng số trung bình cộng của phần đó. Ở khối 7, 10 học sinh ở thư viện có số trung bình cộng 134.5 phút. 50 học sinh còn lại có số trung bình cộng 57.1 phút, vì $(10 \times 134.5 + 50 \times 57.1) \div 60 = 4200 \div 60 = 70$. Mẫu của Leo chỉ lấy từ phần thứ nhất, và số trung bình cộng của tổng thể thấp hơn nó nhiều.

::: example ex:smp-find-bias (Tìm sự lệch)
Với mỗi cuộc khảo sát, hãy cho biết mẫu có bị lệch không, và câu trả lời của nó có khả năng quá cao hay quá thấp.

Bước 1. Sam muốn biết có bao nhiêu học sinh đi xe đạp đến trường, và bạn ấy hỏi những học sinh ở chỗ để xe đạp. Mẫu bị lệch: mọi người ở đó đều có xe đạp. Câu trả lời quá cao.

Bước 2. Một tạp chí cho người chạy bộ hỏi độc giả của mình mỗi tuần họ chơi thể thao bao nhiêu giờ. Mẫu bị lệch: độc giả là những người chạy bộ. Câu trả lời quá cao đối với cả thị trấn.

Bước 3. Minh muốn biết các bạn trong lớp được bao nhiêu tiền tiêu vặt, và bạn ấy hỏi bốn người bạn thân nhất. Mẫu bị lệch nếu các bạn thân của Minh không giống cả lớp. Ta không thể nói lệch về phía nào, nhưng ta cũng không thể tin câu trả lời.
:::

::: example ex:smp-not-biased (Một phản ví dụ: nhỏ, nhưng không bị lệch)
Kim viết tên 60 học sinh khối 7 lên các tấm thẻ giống nhau, trộn chúng trong một cái hộp và bốc 5 thẻ mà không nhìn. Mẫu của bạn ấy nhỏ, và số trung bình cộng của nó có thể cách xa 70. Nhưng mẫu không bị lệch: cách chọn của bạn ấy cho mỗi học sinh cùng một cơ hội. Nhỏ và bị lệch là hai lỗi khác nhau. Một mẫu nhỏ có thể trượt do may rủi, về bất kỳ phía nào. Một mẫu bị lệch trượt hết lần này đến lần khác về cùng một phía.
:::

::: pitfall pit:smp-bigger-biased (Một mẫu bị lệch lớn hơn vẫn bị lệch)
Leo nghĩ rằng 10 học sinh là quá ít, và tuần sau bạn ấy hỏi 25 học sinh ở thư viện. Số trung bình cộng mới của bạn ấy vẫn quá cao. Hỏi thêm nhiều người theo cùng một cách chỉ cho thêm nhiều người giống như vậy. Một mẫu lớn hơn không thể sửa một cách chọn bị lệch.
:::

::: check chk:smp-bias
1. Để biết học sinh đến trường bằng cách nào, Ben hỏi những học sinh đang chờ ở bến xe buýt. Mẫu có bị lệch không? Lệch về phía nào?
2. Một trang web hỏi độc giả: “Bạn có thích trang web này không?” Vì sao mẫu các câu trả lời bị lệch?
3. Một trường có 20 học sinh trong câu lạc bộ cờ vua, trung bình ngủ 8 giờ mỗi đêm, và 30 học sinh khác, trung bình ngủ 9 giờ. Tìm số trung bình cộng của cả 50 học sinh.
4. Vì sao hỏi thêm nhiều học sinh ở thư viện không giúp được Leo?
:::
