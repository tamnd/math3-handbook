---
title: "Các phần của hình tròn, hình vành khăn và các hình khác"
source: content/S7-shapes-area-and-volume/09-area-of-a-circle/04-disc-parts.md
source_hash: "5741360e"
translator: agent
reviewed_by: ""
---


Nhiều vật tròn không phải là cả một hình tròn. Trong mục này, bạn tìm diện tích của chúng bằng quy tắc cho hình tròn. Như ở Chương 6, bạn cộng thêm các mảnh hoặc bớt các mảnh đi.

## Nửa hình tròn, một phần tư hình tròn và hình quạt

Một [[semicircle|nửa hình tròn]] là một nửa của hình tròn, nên diện tích của nó bằng một nửa diện tích của hình tròn. Một phần tư hình tròn có một phần tư diện tích. Hãy nhìn @fig:disc-parts.

::: figure fig:disc-parts {fig=s7-disc-parts width=0.85}
(a) Một nửa hình tròn có bán kính 4 cm. (b) Một phần tư hình tròn có bán kính 6 cm. (c) Một hình quạt có góc $60^\circ$ và bán kính 6 cm.
:::

::: example ex:disc-half-quarter (Một nửa và một phần tư)
(a) Cả hình tròn bán kính 4 cm có diện tích $3.14 \times 16 = 50.24\ \text{cm}^2$. Nửa hình tròn có $50.24 \div 2 = 25.12\ \text{cm}^2$. (b) Cả hình tròn bán kính 6 cm có $3.14 \times 36 = 113.04\ \text{cm}^2$. Một phần tư hình tròn có $113.04 \div 4 = 28.26\ \text{cm}^2$.
:::

Nửa hình tròn là một hình quạt có góc $180^\circ$, và một phần tư hình tròn là một hình quạt có góc $90^\circ$. Mọi hình quạt đều là một phần của cả hình tròn, và góc của nó cho bạn biết đó là phần nào.

::: proposition prop:disc-sector (Diện tích hình quạt)
Một hình quạt có góc $a$ độ ở tâm bằng $a \div 360$ hình tròn của nó. Diện tích của nó là
$$\text{diện tích} = \frac{a}{360} \times 3.14 \times r \times r.$$
:::

::: proof (Vì sao lại như vậy)
Giả sử 360 chia cho $a$ được một số tự nhiên $n$, như khi $a = 60$ và $n = 6$. Khi đó $n$ bản sao của hình quạt xếp vừa quanh tâm, không hở và không chồng lên nhau, vì các góc của chúng cộng lại được $360^\circ$, một vòng trọn (Chương 1). Các bản sao giống hệt nhau, nên mỗi bản sao có $1 \div n$ diện tích của hình tròn, và $1 \div n = a \div 360$. Với các góc khác, hãy cắt hình tròn thành các hình quạt $1^\circ$. Có 360 hình quạt như vậy, tất cả giống hệt nhau, và một hình quạt $a$ độ gồm $a$ hình quạt trong số đó.
:::

::: example ex:disc-sixth (Một phần sáu hình tròn)
Hình quạt ở @fig:disc-parts (c) có góc $60^\circ$, và $60 \div 360 = \frac{1}{6}$. Diện tích của nó là $113.04 \div 6 = 18.84\ \text{cm}^2$.
:::

## Hình vành khăn

Một hình vành khăn là phần nằm giữa hai hình tròn có cùng tâm. Một cái vòng đệm, một lối đi quanh một cái ao tròn và một chiếc bánh vòng có dạng hình vành khăn. Để tìm diện tích của một hình vành khăn, hãy lấy hình tròn lớn bớt đi hình tròn nhỏ. Hãy nhìn @fig:disc-ring.

::: figure fig:disc-ring {fig=s7-disc-ring width=0.8}
(a) Một hình tròn có bán kính 4 cm. (b) Một hình tròn có bán kính 2 cm, được bỏ đi ở chính giữa. (c) Hình vành khăn còn lại.
:::

::: example ex:disc-ring (Một hình vành khăn)
Hình tròn lớn có diện tích $3.14 \times 4 \times 4 = 50.24\ \text{cm}^2$. Hình tròn nhỏ có $3.14 \times 2 \times 2 = 12.56\ \text{cm}^2$. Hình vành khăn có $50.24 - 12.56 = 37.68\ \text{cm}^2$.

Có một cách ngắn hơn. Cả hai diện tích đều có thừa số 3.14, nên hãy trừ các hình vuông bán kính trước: $16 - 4 = 12$, và $3.14 \times 12 = 37.68\ \text{cm}^2$.
:::

::: pitfall pit:disc-ring (Đừng trừ các bán kính trước)
Kim trừ các bán kính trước: $4 - 2 = 2$, và $3.14 \times 2 \times 2 = 12.56\ \text{cm}^2$. Đó là diện tích của hình tròn nhỏ, chứ không phải của hình vành khăn. Hình vành khăn rộng, nhưng nó chạy trọn một vòng, nên nó có diện tích lớn hơn nhiều. Hãy trừ các diện tích, hoặc trừ các hình vuông bán kính, đừng bao giờ trừ các bán kính.
:::

## Các hình ghép từ hình chữ nhật và các phần của hình tròn

Một hình được ghép từ những hình đơn giản hơn là một [[composite-shape|hình ghép]]. Ở Chương 6, bạn đã tìm diện tích của các hình ghép từ hình chữ nhật. Bây giờ các mảnh cũng có thể là nửa hình tròn và một phần tư hình tròn. Hãy nhìn @fig:disc-composite.

::: figure fig:disc-composite {fig=s7-disc-composite width=0.9}
(a) Một sân thể thao: một hình chữ nhật dài 100 m và rộng 60 m, với một nửa hình tròn ở mỗi đầu. (b) Một ô cửa sổ: một hình chữ nhật rộng 60 cm và cao 80 cm, với một nửa hình tròn ở trên. (c) Một hình vuông cạnh 8 cm, bị cắt bỏ một phần tư hình tròn bán kính 8 cm.
:::

::: example ex:disc-field (Một sân thể thao)
Sân ở @fig:disc-composite (a) là một hình chữ nhật với một nửa hình tròn ở mỗi đầu. Đường kính của mỗi nửa hình tròn là 60 m, nên bán kính của nó là 30 m. Hai nửa hình tròn tạo thành một hình tròn nguyên: $3.14 \times 30 \times 30 = 2826\ \text{m}^2$. Hình chữ nhật có $100 \times 60 = 6000\ \text{m}^2$. Sân có $6000 + 2826 = 8826\ \text{m}^2$, ít hơn 1 héc-ta một chút.
:::

::: example ex:disc-window (Một ô cửa sổ)
Ô cửa sổ ở @fig:disc-composite (b) là một hình chữ nhật $60 \times 80 = 4800\ \text{cm}^2$ với một nửa hình tròn bán kính 30 cm ở trên. Nửa hình tròn có $3.14 \times 30 \times 30 \div 2 = 1413\ \text{cm}^2$. Kính phủ $4800 + 1413 = 6213\ \text{cm}^2$.
:::

::: example ex:disc-corner (Bỏ đi một phần)
Hình ở @fig:disc-composite (c) là một hình vuông cạnh 8 cm bị bỏ đi một phần tư hình tròn bán kính 8 cm. Hình vuông có $64\ \text{cm}^2$. Một phần tư hình tròn có $3.14 \times 8 \times 8 \div 4 = 50.24\ \text{cm}^2$. Phần còn lại là $64 - 50.24 = 13.76\ \text{cm}^2$.
:::

Trước khi bắt đầu, hãy hỏi hai câu. Những mảnh nào tạo nên hình này? Mình cộng thêm từng mảnh, hay bớt nó đi?

::: check chk:disc-parts
1. Tìm diện tích của một nửa hình tròn có đường kính 20 cm.
2. Một hình vành khăn nằm giữa hai hình tròn có bán kính 10 cm và 6 cm. Tìm diện tích của nó.
3. Một khu vườn là một hình chữ nhật 6 m nhân 4 m với một nửa hình tròn ở một cạnh ngắn của nó. Tìm diện tích của khu vườn.
4. Một hình quạt có góc $90^\circ$ và bán kính 2 cm. Nó là phần nào của một hình tròn? Tìm diện tích của nó.
:::
