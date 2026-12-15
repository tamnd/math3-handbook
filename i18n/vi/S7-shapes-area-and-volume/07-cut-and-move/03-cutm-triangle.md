---
title: Diện tích hình tam giác
source: content/S7-shapes-area-and-volume/07-cut-and-move/03-cutm-triangle.md
source_hash: "7e7182fa"
translator: agent
reviewed_by: ""
---

Một hình tam giác không biến thành hình chữ nhật chỉ với một lần cắt. Nhưng hai hình tam giác giống nhau ghép thành một hình bình hành, và bạn đã biết diện tích hình bình hành. Vậy một hình tam giác là một nửa của một hình bình hành.

## Hai hình tam giác ghép thành một hình bình hành

Cắt từ giấy hai hình tam giác giống nhau. Gấp đôi một tờ giấy và cắt qua cả hai lớp, bạn được hai hình chồng khít lên nhau. Đặt một hình lên bàn: đó là hình tam giác ABC ở @fig:cutm-tri-double (a), có đáy 5 cm và chiều cao 3 cm. Quay hình kia nửa vòng, và đặt nó áp vào cạnh BC. Hai hình tam giác ghép thành một hình bình hành, như ở (b).

::: figure fig:cutm-tri-double {fig=s7-cutm-tri-double width=0.95}
(a) Một hình tam giác có đáy 5 cm và chiều cao 3 cm. (b) Một bản sao của nó, quay nửa vòng quanh M, điểm chính giữa của BC, ghép với nó thành một hình bình hành.
:::

Hình bình hành có cùng đáy với hình tam giác, 5 cm, và cùng chiều cao, 3 cm. Diện tích của nó là $5 \times 3 = 15\ \text{cm}^2$. Nó được ghép từ hai hình tam giác giống nhau, nên mỗi hình tam giác là một nửa của nó: $15 \div 2 = 7.5\ \text{cm}^2$.

::: proposition prop:cutm-triangle (Diện tích hình tam giác)
Diện tích hình tam giác bằng đáy nhân chiều cao, chia cho 2:
$$\text{diện tích} = \text{đáy} \times \text{chiều cao} \div 2.$$
Chiều cao phải đi cùng với đáy. Bạn có thể chọn cạnh nào cũng được làm đáy.
:::

::: proof (Vì sao lại như vậy)
Quay một bản sao của hình tam giác nửa vòng quanh điểm chính giữa của một cạnh không phải là đáy, như ở @fig:cutm-tri-double. Bản sao vừa khít với cạnh đó, vì phép quay nửa vòng đưa mỗi đầu của cạnh tới đầu kia. Hình mới có hai cặp cạnh đối diện dài bằng nhau và song song, nên nó là một hình bình hành. Đáy của nó là đáy của hình tam giác, và chiều cao của nó là chiều cao của hình tam giác. Theo @prop:cutm-para, diện tích của nó là đáy nhân chiều cao. Nó được ghép từ hai hình tam giác có cùng diện tích, nên một hình tam giác có diện tích bằng đáy nhân chiều cao chia cho 2.
:::

## Một nửa hình chữ nhật

Có một cách thứ hai để thấy quy tắc này. Ở @fig:cutm-tri-right (a), một đường chéo cắt một hình chữ nhật 6 cm nhân 4 cm thành hai tam giác vuông giống nhau. Mỗi hình là một nửa hình chữ nhật: $6 \times 4 \div 2 = 12\ \text{cm}^2$. Đáy của tam giác vuông là 6 cm và chiều cao là 4 cm.

::: figure fig:cutm-tri-right {fig=s7-cutm-tri-right width=0.95}
(a) Một tam giác vuông là một nửa hình chữ nhật. (b) Mọi hình tam giác có cả đáy nằm trên cạnh dưới của một hình chữ nhật và đỉnh trên cùng nằm trên cạnh trên đều là một nửa hình chữ nhật đó.
:::

Ở (b), hình tam giác có đáy là toàn bộ cạnh dưới của hình chữ nhật, và đỉnh trên cùng của nó chạm vào cạnh trên. Chiều cao cắt hình chữ nhật thành hai hình chữ nhật nhỏ hơn. Trong mỗi hình nhỏ, hình tam giác phủ một nửa (mảnh được tô màu) và để lại nửa kia (mảnh trắng có cùng số). Vậy hình tam giác lại là một nửa hình chữ nhật, $12\ \text{cm}^2$.

## Khi chiều cao nằm bên ngoài

Trong một tam giác tù, chiều cao có thể rơi ra ngoài hình tam giác. Quy tắc vẫn đúng. Hãy nhìn @fig:cutm-tri-obtuse (a). Đáy AB là 4 cm. Chiều cao từ C gặp đường thẳng chứa đáy tại H, ở bên ngoài hình tam giác, và nó dài 3 cm.

::: figure fig:cutm-tri-obtuse {fig=s7-cutm-tri-obtuse width=0.95}
(a) Một tam giác tù ABC có đáy 4 cm và chiều cao 3 cm nằm bên ngoài nó. (b) Hình tam giác ABC là tam giác vuông lớn AHC bớt đi tam giác vuông nhỏ BHC.
:::

Ở (b), tam giác vuông lớn AHC có đáy 7 cm và chiều cao 3 cm. Diện tích của nó là $7 \times 3 \div 2 = 10.5\ \text{cm}^2$. Tam giác vuông nhỏ BHC có đáy 3 cm và chiều cao 3 cm, nên diện tích của nó là $3 \times 3 \div 2 = 4.5\ \text{cm}^2$. Bớt nó đi: $10.5 - 4.5 = 6\ \text{cm}^2$. Quy tắc cho cùng đáp số: $4 \times 3 \div 2 = 6\ \text{cm}^2$.

::: example ex:cutm-bed-b (Luống B)
Luống B ở @fig:cutm-opening là một hình tam giác có đáy 4 m và chiều cao 3 m. Diện tích của nó là $4 \times 3 \div 2 = 6\ \text{m}^2$. Vậy nó cần 6 bao phân.
:::

::: example ex:cutm-missing-height (Tìm chiều cao)
Một hình tam giác có diện tích $24\ \text{cm}^2$ và đáy 8 cm. Chiều cao của nó là bao nhiêu? Đáy nhân chiều cao bằng hai lần diện tích, nên $8 \times \text{chiều cao} = 48$, và chiều cao là $48 \div 8 = 6$ cm.
:::

## Cùng đáy, cùng chiều cao

Hãy nhìn @fig:cutm-tri-same. Ba hình tam giác có cùng đáy 4 cm. Các đỉnh trên cùng của chúng nằm trên một đường thẳng song song với đáy, cách đáy 3 cm. Vậy chúng đều có cùng chiều cao, và mỗi hình có diện tích $4 \times 3 \div 2 = 6\ \text{cm}^2$. Hình thứ ba nghiêng nhiều, và chiều cao của nó nằm bên ngoài, nhưng diện tích của nó vẫn là $6\ \text{cm}^2$.

::: figure fig:cutm-tri-same {fig=s7-cutm-tri-same width=0.95}
Ba hình tam giác có cùng đáy và cùng chiều cao. Mỗi hình có diện tích 6 xăng-ti-mét vuông.
:::

::: pitfall pit:cutm-half (Đừng quên chia cho 2)
Lan tìm diện tích của luống B là $4 \times 3 = 12\ \text{m}^2$. Đó là diện tích của hình bình hành ghép từ hai bản sao của luống. Hình tam giác là một nửa của nó, $6\ \text{m}^2$. Một cách thử nhanh: một hình tam giác nằm trong một hình chữ nhật có cùng đáy và chiều cao thì phủ ít hơn hình chữ nhật, nên diện tích của nó phải nhỏ hơn.
:::

::: check chk:cutm-triangle
1. Tìm diện tích của một hình tam giác có đáy 9 cm và chiều cao 4 cm.
2. Một tam giác vuông có các cạnh 6 cm, 8 cm và 10 cm. Góc vuông nằm giữa hai cạnh 6 cm và 8 cm. Tìm diện tích của nó.
3. Ở @fig:cutm-tri-same, dời đỉnh trên cùng của hình tam giác thứ nhất thêm 5 cm sang trái trên đường chấm chấm. Diện tích bây giờ là bao nhiêu?
4. Một hình tam giác có diện tích $15\ \text{m}^2$ và chiều cao 5 m. Tìm đáy của nó.
:::
