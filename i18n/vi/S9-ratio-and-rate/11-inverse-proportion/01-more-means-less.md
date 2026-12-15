---
title: "Nhiều hơn thì ít hơn"
source: content/S9-ratio-and-rate/11-inverse-proportion/01-more-means-less.md
source_hash: "75af57d4"
translator: agent
reviewed_by: ""
---

Mai nướng 12 cái bánh quy và chia đều cho các bạn của mình. Nếu 2 bạn đến, mỗi bạn được 6 cái bánh. Nếu 3 bạn đến, mỗi bạn được 4 cái. Nếu 6 bạn đến, mỗi bạn chỉ được 2 cái. @fig:ivp-cookies cho thấy bốn cách chia 12 cái bánh. Trong mỗi bảng xếp, một hàng là phần của một bạn.

::: figure fig:ivp-cookies {fig=s9-ivp-cookies width=1}
Mười hai cái bánh quy được chia đều. (a) 2 bạn, mỗi bạn được 6 cái. (b) 3 bạn, mỗi bạn được 4 cái. (c) 4 bạn, mỗi bạn được 3 cái. (d) 6 bạn, mỗi bạn được 2 cái. Số hàng nhân với số cái trong một hàng luôn bằng 12.
:::

Càng nhiều bạn, mỗi phần càng nhỏ. Nhưng các phần không nhỏ đi một cách tùy ý. Số bánh không đổi, nên số bạn nhân với số bánh của một phần luôn bằng 12. Đây là ý tưởng của cả chương.

## Hai kiểu thay đổi

Ở Chương 9 bạn đã gặp [[proportional-relationship|quan hệ tỉ lệ thuận]]. Ở đó, khi một đại lượng được nhân với 2, đại lượng kia cũng được nhân với 2. Với những cái bánh thì điều ngược lại xảy ra. Đi từ 2 bạn đến 4 bạn: số bạn được nhân với 2, và phần của mỗi bạn đi từ 6 xuống 3, nên nó được chia cho 2. Đi từ 2 bạn đến 6 bạn: số bạn được nhân với 3, và phần của mỗi bạn đi từ 6 xuống 2, nên nó được chia cho 3.

::: example ex:ivp-cookie-table (Bảng những cái bánh)
| Số bạn | 1 | 2 | 3 | 4 | 6 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| Số bánh của mỗi bạn | 12 | 6 | 4 | 3 | 2 | 1 |
| Số bạn nhân số bánh | 12 | 12 | 12 | 12 | 12 | 12 |

Hãy đọc bảng từ trái sang phải. Hàng trên tăng lên và hàng giữa giảm xuống. Hàng dưới không đổi: đó là số bánh mà Mai đã nướng.
:::

::: proposition prop:ivp-fair-share (Một phần chia đều)
Một lượng $T$ được chia đều cho $n$ người. Khi đó mỗi người được $T \div n$, và số người nhân với độ lớn của một phần bằng $T$, với mọi số người.
:::

::: proof
Chia đều nghĩa là cắt lượng đó thành $n$ phần bằng nhau, mỗi người một phần. Vậy mỗi phần là $T \div n$. Ghép $n$ phần lại với nhau: $n$ phần bằng nhau, mỗi phần $T \div n$, lại tạo thành cả lượng ban đầu, nên $n \times (T \div n) = T$. Lập luận này không dùng giá trị của $n$, nên nó đúng với mọi số người.
:::

## Nhiều hơn thì ít hơn, nhưng không phải lúc nào cũng theo cách này

Nhiều câu chuyện có dạng “cái này nhiều hơn thì cái kia ít hơn”. Không phải tất cả đều giống những cái bánh. Đây là một câu chuyện trông giống nhưng lại khác.

::: example ex:ivp-tank (Một phản ví dụ: bể nước)
Một bể chứa 60 lít nước. Một vòi ở đáy cho chảy ra 10 lít mỗi phút. Sau 1 phút còn lại 50 lít, sau 2 phút còn 40 lít, và sau 6 phút bể cạn. @fig:ivp-tank cho thấy lượng nước còn lại.

Khi thời gian tăng, lượng nước còn lại giảm. Nhưng hãy nhân hai đại lượng: sau 1 phút, $1 \times 50 = 50$; sau 2 phút, $2 \times 40 = 80$; sau 3 phút, $3 \times 30 = 90$. Tích thay đổi. Nước không được chia cho các phút. Mỗi phút lấy đi cùng một lượng, 10 lít, nên lượng nước còn lại giảm theo phép trừ, không phải theo phép chia.
:::

::: figure fig:ivp-tank {fig=s9-ivp-tank width=0.85}
Lượng nước còn lại trong một bể 60 L mất 10 L mỗi phút. Các điểm nằm trên một đường thẳng đi xuống và cắt cả hai trục. Thời gian nhân với lượng nước còn lại không như nhau ở mọi điểm.
:::

Vậy những từ “nhiều hơn thì ít hơn” là chưa đủ. Bạn phải tìm cái không đổi. Với những cái bánh, tích không đổi. Với bể nước, tổng của lượng nước còn lại và lượng nước đã chảy ra không đổi: nó luôn là 60 lít.

::: example ex:ivp-more-or-less (Nhiều hơn hay ít hơn?)
Với mỗi câu chuyện, hãy cho biết đại lượng thứ nhất nhiều hơn thì đại lượng thứ hai nhiều hơn hay ít hơn.

1. Số xe buýt cho một chuyến đi của trường, và số học sinh trên mỗi xe. Nhiều xe hơn nghĩa là ít học sinh hơn trên mỗi xe.
2. Vận tốc của một chiếc ô tô, và thời gian cho một chuyến đi 100 km. Vận tốc lớn hơn nghĩa là ít thời gian hơn.
3. Số trang bạn đã đọc trong một cuốn sách, và số trang còn lại. Đọc nhiều trang hơn nghĩa là còn lại ít trang hơn.
4. Số vé bạn mua, và chi phí. Nhiều vé hơn nghĩa là chi phí nhiều hơn.

Trong các câu chuyện 1 và 2 một tổng lượng được chia ra. Trong câu chuyện 3 hai phần cộng lại thành một tổng. Trong câu chuyện 4 các đại lượng cùng tăng. Các phép thử của @sec:direct-or-inverse phân biệt các câu chuyện này.
:::

::: pitfall pit:ivp-not-every-less (Gấp đôi thời gian, một nửa lượng nước?)
Leo nhìn bể nước ở @fig:ivp-tank. Bạn ấy nói: “Sau 3 phút bể còn 30 L. Gấp đôi thời gian thì được một nửa lượng nước, nên sau 6 phút bể còn 15 L.” Nhưng sau 6 phút bể đã cạn. Quy tắc “gấp đôi cái này, một nửa cái kia” chỉ đúng khi tích cố định. Trước khi chia đôi, hãy tìm cái không đổi.
:::

::: check chk:ivp-more-less
1. Hai mươi bốn cái nhãn dán được chia đều. Mỗi người được bao nhiêu cái nếu có 3 người? 4 người? 8 người?
2. Một cây nến dài 20 cm và cháy 2 cm mỗi giờ. Hãy lập một bảng độ dài còn lại sau 0, 1, 2 và 3 giờ. Độ dài nhân với thời gian có như nhau mỗi lần không?
3. Một lớp 30 học sinh làm việc theo các nhóm có cùng số người. Hãy lập một bảng số nhóm và số người của một nhóm cho các nhóm 2, 3, 5, 6 và 10 người. Cái gì không đổi?
:::
