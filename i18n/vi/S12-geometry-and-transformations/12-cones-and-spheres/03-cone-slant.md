---
title: Mặt ngoài của hình nón
source: content/S12-geometry-and-transformations/12-cones-and-spheres/03-cone-slant.md
source_hash: "978f64da"
translator: agent
reviewed_by: ""
---

Một cái mũ dự tiệc, một túi giấy đựng bỏng ngô và một cái chụp đèn đều được làm từ giấy phẳng. Bạn cần bao nhiêu giấy? Trong mục này, ta trải mặt bên cong của một hình nón đứng thành một hình khai triển phẳng, và ta tìm diện tích của nó. Trong mục này, mọi hình nón đều là hình nón đứng.

## Đường sinh

::: definition def:cone-slant-height (Đường sinh)
**Đường sinh** $l$ của một hình nón đứng là độ dài của một đoạn thẳng trên mặt bên cong của nó, đi từ đỉnh đến đường viền của đáy.
:::

Mọi đoạn thẳng như thế đều có cùng độ dài, vì đỉnh nằm ngay phía trên tâm của đáy, và mọi điểm của đường viền đều cách tâm một khoảng $r$. Đường sinh dài hơn chiều cao. Bạn tìm nó bằng một tam giác vuông bên trong hình nón, như trong @fig:cone-slant.

::: figure fig:cone-slant {fig=s12-cone-slant width=0.75}
(a) Một hình nón đứng có bán kính $r$, chiều cao $h$ và đường sinh $l$. (b) Tam giác vuông lấy ra từ hình nón. Hai cạnh góc vuông của nó là $h$ và $r$, và cạnh dài của nó là $l$.
:::

Chiều cao đi từ đỉnh xuống tâm của đáy. Bán kính đi từ tâm đến một điểm của đường viền. Chúng gặp nhau theo một góc vuông, vì chiều cao vuông góc với đáy. Đường sinh nối hai đầu còn lại của chúng. Vậy ba đoạn thẳng tạo thành một tam giác vuông có hai cạnh góc vuông $h$ và $r$ và cạnh dài $l$.

::: proposition prop:cone-slant (Đường sinh của hình nón)
Một hình nón đứng có bán kính $r$ và chiều cao $h$ có đường sinh
$$l = \sqrt{r^2 + h^2}.$$
:::

::: proof
Tam giác vuông ở @fig:cone-slant (b) có hai cạnh góc vuông $r$ và $h$ và cạnh dài $l$. Theo định lý Pythagore (@thm:pyth-theorem), $l^2 = r^2 + h^2$. Đường sinh là một độ dài, nên nó là căn bậc hai dương của $r^2 + h^2$.
:::

Với một hình nón có bán kính 6 cm và chiều cao 8 cm,
$$l = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10\ \text{cm}.$$

## Hình khai triển của hình nón

Cắt mặt bên cong của một hình nón giấy theo một đường sinh, và trải nó ra phẳng. Bạn được một phần của một hình tròn bán kính $l$, một [[sector|hình quạt]], như trong @fig:cone-net. Tâm của hình quạt là đỉnh của hình nón, và cung của nó là đường viền của đáy. Thêm đáy, một hình tròn bán kính $r$, và bạn có hình khai triển của hình nón.

::: figure fig:cone-net {fig=s12-cone-net width=0.75}
Hình khai triển của một hình nón có bán kính 3 và đường sinh 5. Mặt bên cong trải ra thành một hình quạt của hình tròn bán kính 5 với góc $216^\circ$. Cung của nó dài bằng đường viền của đáy, $2\pi \times 3$. Đáy là một hình tròn bán kính 3.
:::

Hình quạt lớn bao nhiêu? Cung của nó có độ dài bằng đường viền của đáy, $2\pi r$. Cả hình tròn bán kính $l$ có chu vi $2\pi l$. Vậy cung là phần
$$\frac{2\pi r}{2\pi l} = \frac{r}{l}$$
của cả đường tròn. Một cung và hình quạt của nó chiếm cùng một phần của hình tròn, vì các góc ở tâm bằng nhau chắn các cung bằng nhau và các hình quạt bằng nhau. Vậy hình quạt có góc $\frac{r}{l} \times 360^\circ$. Theo @prop:disc-sector, diện tích của nó là phần $\frac{r}{l}$ của diện tích $\pi l^2$ của cả hình tròn.

::: theorem thm:cone-curved-area (Mặt bên cong của hình nón)
Một hình nón đứng có bán kính $r$ và đường sinh $l$ có mặt bên cong với diện tích
$$\pi r l.$$
Diện tích toàn phần của nó, tính cả đáy, là
$$S = \pi r^2 + \pi r l.$$
Hình khai triển của mặt bên cong là một hình quạt có bán kính $l$ và góc $\frac{r}{l} \times 360^\circ$.
:::

::: proof
Mặt bên cong trải ra thành một hình quạt bán kính $l$ chiếm phần $\frac{r}{l}$ của hình tròn của nó. Vậy diện tích của nó là $\frac{r}{l} \times \pi l^2 = \pi r l$. Đáy là một hình tròn có diện tích $\pi r^2$.
:::

Với hình nón ở @fig:cone-net, $r = 3$ và $l = 5$. Hình quạt có góc $\frac{3}{5} \times 360^\circ = 216^\circ$. Mặt bên cong có diện tích $\pi \times 3 \times 5 = 15\pi$, và diện tích toàn phần là $9\pi + 15\pi = 24\pi \approx 75.4$ đơn vị vuông.

::: example ex:cone-roof (Một mái nhà tròn)
Một tòa tháp tròn có mái là một hình nón với bán kính 6 m và chiều cao 8 m. Cần bao nhiêu mét vuông ngói để lợp mái? Đường sinh là $l = 10$ m, như ta đã tìm ở trên. Mái không có đáy, nên chỉ tính mặt bên cong:
$$\pi \times 6 \times 10 = 60\pi \approx 188.5\ \text{m}^2.$$
:::

::: example ex:cone-hat (Một cái mũ dự tiệc)
Lan cắt một nửa hình tròn bán kính 20 cm từ bìa và cuộn nó thành một cái mũ. Đường sinh là $l = 20$ cm. Cung bằng một nửa của $2\pi \times 20$, nên nó dài $20\pi$ cm. Nó trở thành vành mũ, nên $2\pi r = 20\pi$ và $r = 10$ cm. Chiều cao của cái mũ là
$$h = \sqrt{20^2 - 10^2} = \sqrt{300} \approx 17.3\ \text{cm}.$$
:::

## Mặt ngoài của hình chóp

Một hình chóp có các mặt phẳng, nên hình khai triển của nó gồm đáy và một số tam giác. Với một hình chóp đứng đáy vuông, bốn tam giác là các bản sao của nhau. Để tìm diện tích của một tam giác, bạn cần chiều cao của nó, đi từ đỉnh đến trung điểm một cạnh của đáy. Một lần nữa, một tam giác vuông bên trong hình chóp cho ta chiều cao đó.

::: example ex:cone-pyramid-surface (Một hình chóp đáy vuông)
Một hình chóp đứng đáy vuông có cạnh đáy 10 cm và chiều cao 12 cm. Đỉnh nằm cách tâm của đáy 12 cm về phía trên, và trung điểm một cạnh của đáy cách tâm 5 cm. Vậy mỗi tam giác có chiều cao $\sqrt{5^2 + 12^2} = \sqrt{169} = 13$ cm. Diện tích của nó là $\frac{1}{2} \times 10 \times 13 = 65\ \text{cm}^2$. Diện tích toàn phần là
$$S = 10^2 + 4 \times 65 = 100 + 260 = 360\ \text{cm}^2.$$
:::

::: pitfall pit:cone-height-slant (Chiều cao hay đường sinh)
Kim tính diện tích mái nhà ở @ex:cone-roof là $\pi \times 6 \times 8 = 48\pi$. Bạn ấy dùng chiều cao $h = 8$ m thay cho đường sinh $l = 10$ m. Quy tắc $\pi r l$ cần đường sinh, nằm trên mặt ngoài. Quy tắc $\frac{1}{3}\pi r^2 h$ cho thể tích cần chiều cao, đi xuyên qua bên trong.
:::

::: check chk:cone-slant
1. Một hình nón có bán kính 5 cm và chiều cao 12 cm. Tìm đường sinh của nó và diện tích mặt bên cong của nó.
2. Hình khai triển của mặt bên cong của một hình nón là một hình quạt có bán kính 10 cm và góc $144^\circ$. Tìm bán kính của hình nón.
3. Tìm diện tích toàn phần của một hình nón có bán kính 4 cm và đường sinh 9 cm. Hãy cho đáp số theo $\pi$.
:::
