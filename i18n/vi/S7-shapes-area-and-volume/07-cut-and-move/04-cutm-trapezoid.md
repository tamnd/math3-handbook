---
title: Diện tích hình thang
source: content/S7-shapes-area-and-volume/07-cut-and-move/04-cutm-trapezoid.md
source_hash: "32557375"
translator: agent
reviewed_by: ""
---

Một hình thang có một cặp cạnh song song. Trong cuốn sách này, ta gọi chúng là hai đáy của hình thang. Chiều cao của nó là khoảng cách giữa hai đáy, đo theo phương vuông góc. Mẹo của hình tam giác cũng dùng được cho hình thang: hai bản sao ghép thành một hình bình hành.

## Hai hình thang ghép thành một hình bình hành

Hãy nhìn @fig:cutm-trap-double (a). Hình thang ABCD có hai cạnh song song 7 cm và 3 cm, và chiều cao của nó là 4 cm. Cắt hai hình như vậy từ giấy. Quay bản sao nửa vòng và đặt nó áp vào cạnh xiên BC, như ở (b). Hai hình thang ghép thành một hình bình hành.

::: figure fig:cutm-trap-double {fig=s7-cutm-trap-double width=0.95}
(a) Một hình thang có hai cạnh song song 7 cm và 3 cm và chiều cao 4 cm. (b) Một bản sao, quay nửa vòng quanh M, ghép với nó thành một hình bình hành.
:::

Dọc theo cạnh dưới của hình bình hành là cạnh dài của hình thang thứ nhất và cạnh ngắn của bản sao: $7 + 3 = 10$ cm. Dọc theo cạnh trên là cạnh ngắn và cạnh dài: $3 + 7 = 10$ cm. Chiều cao vẫn là 4 cm. Vậy hình bình hành có diện tích $10 \times 4 = 40\ \text{cm}^2$, và hình thang là một nửa của nó: $40 \div 2 = 20\ \text{cm}^2$.

::: proposition prop:cutm-trapezoid (Diện tích hình thang)
Một hình thang có hai cạnh song song $a$ và $b$, và chiều cao $h$ của nó là khoảng cách giữa hai cạnh đó. Diện tích của nó bằng tổng hai cạnh song song, nhân với chiều cao, chia cho 2:
$$\text{diện tích} = (a + b) \times h \div 2.$$
:::

::: proof (Vì sao lại như vậy)
Quay một bản sao của hình thang nửa vòng quanh điểm chính giữa của một cạnh xiên, như ở @fig:cutm-trap-double. Bản sao vừa khít với cạnh đó. Đáy của hình mới là $a + b$, và cạnh trên của nó cũng vậy. Cạnh trên và cạnh dưới của nó song song và dài bằng nhau, nên nó là một hình bình hành có đáy $a + b$ và chiều cao $h$. Theo @prop:cutm-para, diện tích của nó là $(a + b) \times h$. Nó được ghép từ hai hình thang có cùng diện tích, nên mỗi hình thang có diện tích $(a + b) \times h \div 2$.
:::

Một hình bình hành cũng là một hình thang, với $a$ và $b$ dài bằng nhau. Khi đó quy tắc cho $(a + a) \times h \div 2 = a \times h$, quy tắc cho hình bình hành. Một hình tam giác giống như một hình thang có cạnh trên co lại thành một điểm, nên $b = 0$. Khi đó quy tắc cho $a \times h \div 2$, quy tắc cho hình tam giác. Một quy tắc chứa cả ba.

## Thêm hai cách nữa

Bạn có thể kiểm tra quy tắc bằng những cách cắt khác. Ở @fig:cutm-trap-split (a), đường chéo DB cắt hình thang thành hai hình tam giác. Cả hai đều có chiều cao 4 cm, vì đáy của chúng nằm trên hai cạnh song song. Hình ở dưới có đáy 7 cm, và hình ở trên có đáy 3 cm. Diện tích là $7 \times 4 \div 2 + 3 \times 4 \div 2 = 14 + 6 = 20\ \text{cm}^2$.

::: figure fig:cutm-trap-split {fig=s7-cutm-trap-split width=0.95}
(a) Một đường chéo cắt hình thang thành hai hình tam giác. (b) Cắt nó ở giữa chiều cao, quay mảnh trên và đặt nó vào đầu bên phải: các mảnh ghép thành một hình bình hành dài 10 cm và cao 2 cm.
:::

Ở (b), cắt hình thang ở giữa chiều cao, cách đáy 2 cm. Quay mảnh trên nửa vòng quanh đầu bên phải của đường cắt. Nó vừa khít với đầu bên phải của mảnh dưới. Hình mới là một hình bình hành có đáy $7 + 3 = 10$ cm và chiều cao 2 cm, bằng một nửa chiều cao cũ. Diện tích của nó là $10 \times 2 = 20\ \text{cm}^2$. Cách này chỉ cần một hình thang, và nó cho thấy quy tắc dưới dạng $(a + b) \times (h \div 2)$.

::: example ex:cutm-bed-c (Luống C)
Luống C ở @fig:cutm-opening có hai cạnh song song 5 m và 3 m, và chiều cao 3 m. Diện tích của nó là $(5 + 3) \times 3 \div 2 = 8 \times 3 \div 2 = 12\ \text{m}^2$. Vậy ba luống cần $12 + 6 + 12 = 30$ bao phân.
:::

::: example ex:cutm-field (Một cánh đồng)
Một cánh đồng là một hình thang có hai cạnh song song 120 m và 80 m. Chúng cách nhau 50 m. Diện tích của nó là $(120 + 80) \times 50 \div 2 = 200 \times 50 \div 2 = 5000\ \text{m}^2$. Đó là nửa héc-ta, vì $1\ \text{ha} = 10\,000\ \text{m}^2$ (Chương 6).
:::

::: pitfall pit:cutm-trap-sides (Dùng hai cạnh song song)
Trong quy tắc, $a$ và $b$ là hai cạnh song song, và $h$ là khoảng cách giữa chúng. Đừng dùng các cạnh xiên. Nếu hình thang nằm nghiêng sang một bên, hãy xoay trang giấy để hai cạnh song song nằm ngang, rồi tìm chiều cao.
:::

::: check chk:cutm-trapezoid
1. Một hình thang có hai cạnh song song 6 cm và 10 cm và chiều cao 5 cm. Tìm diện tích của nó.
2. Kiểm tra câu trả lời của bạn ở câu 1: cắt hình thang theo một đường chéo thành hai hình tam giác, và cộng diện tích của chúng.
3. Một hình thang có diện tích $36\ \text{cm}^2$ và chiều cao 4 cm. Một cạnh song song dài 7 cm. Cạnh kia dài bao nhiêu?
:::
