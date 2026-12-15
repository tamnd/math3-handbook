---
title: Diện tích hình bình hành
source: content/S7-shapes-area-and-volume/07-cut-and-move/02-cutm-parallelogram.md
source_hash: "d2ae67ad"
translator: agent
reviewed_by: ""
---

Kim đã biến luống A thành một hình chữ nhật bằng một lần cắt và một lần dời. Trong mục này, bạn làm như vậy với một hình bình hành bất kỳ. Rồi bạn tìm ra một quy tắc cho ngay diện tích của nó.

## Cắt và dời

Vẽ một hình bình hành trên giấy và cắt nó ra. Đáy của nó là 6 cm và chiều cao là 4 cm, như ở @fig:cutm-para-cut (a). Vẽ chiều cao từ đỉnh trên bên trái, và cắt dọc theo nó. Một hình tam giác rời ra ở đầu bên trái. Dời nó sang đầu bên phải. Nó vừa khít ở đó, vì hai cạnh xiên của một hình bình hành song song và bằng nhau (Chương 3). Hình ở (b) là một hình chữ nhật.

::: figure fig:cutm-para-cut {fig=s7-cutm-para-cut width=0.95}
(a) Một hình bình hành có đáy 6 cm và chiều cao 4 cm, được cắt dọc theo một chiều cao. (b) Hình tam giác dời từ đầu bên trái (nét đứt) sang đầu bên phải, và hình trở thành một hình chữ nhật.
:::

Hình chữ nhật dài bao nhiêu? Hình tam giác rời khỏi bên trái và ghép vào bên phải, nên cạnh dưới vẫn là 6 cm, bằng đáy của hình bình hành. Nó cao bao nhiêu? Cạnh bên của nó là đường cắt, nên nó cao 4 cm, bằng chiều cao của hình bình hành. Hình chữ nhật có diện tích $6 \times 4 = 24\ \text{cm}^2$. Ta không làm mất hay thêm chút giấy nào, nên hình bình hành có cùng diện tích: $24\ \text{cm}^2$.

::: proposition prop:cutm-para (Diện tích hình bình hành)
Diện tích hình bình hành bằng đáy nhân chiều cao:
$$\text{diện tích} = \text{đáy} \times \text{chiều cao}.$$
Chiều cao phải là chiều cao đi cùng với đáy đó. Cả hai độ dài phải cùng một đơn vị.
:::

::: proof (Vì sao lại như vậy)
Cắt dọc theo một chiều cao từ một đỉnh ở trên, như ở @fig:cutm-para-cut. Nếu chân của chiều cao rơi trên đáy, bạn cắt ra được một tam giác vuông. Cạnh xiên của nó là một cạnh của hình bình hành. Dời hình tam giác dọc theo đáy, một quãng bằng độ dài của đáy. Khi đó cạnh xiên của nó nằm đúng trên cạnh đối diện của hình bình hành, vì hai cạnh này song song và bằng nhau. Các mảnh ghép thành một hình chữ nhật có chiều dài là đáy và chiều rộng là chiều cao. Cắt và dời không làm thay đổi diện tích, nên hình bình hành có diện tích bằng đáy nhân chiều cao. Nếu hình bình hành nghiêng nhiều đến mức chân của chiều cao rơi ra ngoài đáy, thì @prop:cutm-same-base ở dưới vẫn cho quy tắc này.
:::

Với một hình chữ nhật, chiều cao chính là cạnh, nên quy tắc lại là chiều dài nhân chiều rộng. Một hình chữ nhật là một hình bình hành không nghiêng.

::: example ex:cutm-bed-a (Lại là luống A)
Luống A ở @fig:cutm-opening có đáy 4 m. Chiều cao của nó là 3 m, vì luống phủ 3 hàng ô vuông. Diện tích của nó là $4 \times 3 = 12\ \text{m}^2$, giống như Kim đã tìm được bằng kéo. Cạnh xiên của luống A dài hơn 3 m, nhưng ta không cần đến nó.
:::

::: example ex:cutm-tile (Một viên gạch lát nền)
Một viên gạch có hình bình hành với đáy 20 cm và chiều cao 15 cm. Diện tích của nó là $20 \times 15 = 300\ \text{cm}^2$. Cần bao nhiêu viên gạch để lát $3\ \text{m}^2$? Đó là $30\,000\ \text{cm}^2$, nên ta cần $30\,000 \div 300 = 100$ viên gạch, nếu không viên nào bị cắt.
:::

## Cùng đáy, cùng chiều cao

Hãy nhìn @fig:cutm-para-same (a). Hai đường thẳng song song cách nhau 3 cm. Giữa chúng là một hình chữ nhật và hai hình bình hành, mỗi hình có đáy 4 cm nằm trên đường thẳng ở dưới. Mỗi hình có diện tích $4 \times 3 = 12\ \text{cm}^2$, kể cả hình nghiêng nhiều.

::: figure fig:cutm-para-same {fig=s7-cutm-para-same width=0.95}
(a) Ba hình bình hành có cùng đáy và cùng chiều cao. (b) và (c) Vì sao một hình bình hành nghiêng nhiều có cùng diện tích với hình chữ nhật: bớt đi hai hình tam giác giống nhau.
:::

::: proposition prop:cutm-same-base (Cùng đáy, cùng chiều cao)
Hai hình bình hành có đáy dài bằng nhau và có cùng chiều cao thì có cùng diện tích.
:::

::: proof (Vì sao lại như vậy)
Đặt hai hình bình hành trên cùng đáy AB, với cạnh trên của chúng nằm trên cùng một đường thẳng, như ở @fig:cutm-para-same (b) và (c). Một trong hai hình là hình chữ nhật ABEF. Hình kia là hình bình hành ABCD, nghiêng sang phải. Cùng nhau chúng lấp đầy hình ABCF. Ở (b), bớt hình tam giác AFD khỏi ABCF, và còn lại hình bình hành ABCD. Ở (c), bớt hình tam giác BEC khỏi ABCF, và còn lại hình chữ nhật ABEF. Hình tam giác BEC là hình tam giác AFD được dời đi một quãng bằng độ dài AB, nên chúng có cùng diện tích. Bớt cùng một diện tích khỏi cùng một hình, thì phần còn lại có cùng diện tích. Vậy ABCD và ABEF có cùng diện tích. Cách chứng minh này đúng dù hình bình hành nghiêng nhiều đến đâu.
:::

## Khung nghiêng

Làm một cái khung từ bốn que, dài 6 cm, 5 cm, 6 cm và 5 cm, với một cái ghim ở mỗi đỉnh để khung có thể nghiêng. @fig:cutm-para-lean cho thấy khung ba lần. Khi dựng thẳng, nó là một hình chữ nhật có diện tích $6 \times 5 = 30\ \text{cm}^2$. Khi nó nghiêng, các cạnh vẫn giữ nguyên, nhưng chiều cao ngắn đi. Với chiều cao 4 cm, diện tích là $24\ \text{cm}^2$, và với chiều cao 3 cm, diện tích là $18\ \text{cm}^2$.

::: figure fig:cutm-para-lean {fig=s7-cutm-para-lean width=0.95}
Một cái khung có các cạnh 6 cm và 5 cm. (a) Khi dựng thẳng, diện tích của nó là 30 xăng-ti-mét vuông. (b) và (c) Khi nó nghiêng, chiều cao và diện tích nhỏ đi.
:::

Vậy bốn cạnh của một hình bình hành không cho bạn biết diện tích của nó. [[perimeter|Chu vi]] của khung vẫn là 22 cm, nhưng diện tích thay đổi. Khi khung nằm gần như phẳng, diện tích gần bằng không.

::: pitfall pit:cutm-slant-times (Đừng nhân hai cạnh)
Ben tìm diện tích của khung ở @fig:cutm-para-lean (b) là $6 \times 5 = 30\ \text{cm}^2$. Nhưng 5 cm là cạnh xiên, không phải chiều cao. Diện tích là $6 \times 4 = 24\ \text{cm}^2$. Hãy nhân đáy với chiều cao, không nhân với cạnh kia.
:::

::: check chk:cutm-para
1. Một hình bình hành có đáy 8 cm và chiều cao 3.5 cm. Tìm diện tích của nó.
2. Một hình bình hành có diện tích $42\ \text{cm}^2$ và đáy 7 cm. Tìm chiều cao của nó.
3. Ở @fig:cutm-base-height, kiểm tra rằng đáy AD nhân chiều cao của nó cho cùng diện tích với đáy AB nhân chiều cao của nó.
4. Một cái khung như ở @fig:cutm-para-lean có các cạnh 10 cm và 4 cm. Diện tích lớn nhất nó có thể có là bao nhiêu?
:::
