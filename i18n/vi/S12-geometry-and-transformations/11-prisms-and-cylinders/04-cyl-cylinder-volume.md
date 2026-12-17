---
title: Thể tích của hình trụ
source: content/S12-geometry-and-transformations/11-prisms-and-cylinders/04-cyl-cylinder-volume.md
source_hash: "f455e9a2"
translator: agent
reviewed_by: ""
---

Một cái lon, một ống nước, một đồng xu và một tòa tháp tròn đều là hình trụ. Trong mục này, ta so sánh một hình trụ với một hình hộp bằng nguyên lý Cavalieri, và ta tìm thể tích của nó.

## Các phần của một hình trụ

Một [[cylinder|hình trụ]] có hai đáy là hai hình tròn bằng nhau nằm trên hai mặt phẳng song song, và một mặt bên cong nối chúng. Bán kính $r$ của hình trụ là bán kính của một đáy. Đường thẳng đi qua tâm của hai đáy là trục. Chiều cao $h$ là khoảng cách giữa hai mặt phẳng chứa hai đáy, đo vuông góc với chúng.

Ở một hình trụ đứng, trục vuông góc với hai đáy, như trong @fig:cyl-parts-cylinder (a). Khi đó chiều cao là độ dài của trục. Ở một hình trụ xiên, trục nghiêng, như trong (b), và chiều cao ngắn hơn mặt bên xiên.

::: figure fig:cyl-parts-cylinder {fig=s12-cyl-parts-cylinder width=0.8}
(a) Một hình trụ đứng có bán kính $r$ và chiều cao $h$. Trục (nét đứt) nối tâm của hai đáy. (b) Một hình trụ xiên. Chiều cao $h$ của nó là khoảng cách từ đáy trên xuống mặt phẳng chứa đáy dưới, đo vuông góc với mặt phẳng đó.
:::

Một hình trụ không phải là một hình lăng trụ, vì hai đáy của nó không phải là đa giác. Nhưng các mặt cắt của nó giống các mặt cắt của một hình lăng trụ. Một mặt phẳng song song với hai đáy cắt hình trụ theo một hình tròn có bán kính $r$, giống như hai đáy, như bạn đã thấy trong @fig:cyl-cross-section (b). Lý do giống như trong @prop:cyl-same-section: vết cắt là một bản sao của đáy dưới, được dời đi bởi một phép tịnh tiến.

## Lại nói về diện tích hình tròn

Ở S7, Chương 9, bạn đã cắt một hình tròn bán kính $r$ thành nhiều hình quạt bằng nhau, và xếp chúng cạnh nhau, lần lượt mũi lên rồi mũi xuống, như trong @fig:cyl-disc (a). Các hình quạt tạo thành một hình gần như một hình chữ nhật. Chiều cao của nó là $r$, và chiều dài của nó là một nửa chu vi, $\pi r$. Với càng nhiều hình quạt, hình đó càng gần với hình chữ nhật, nên hình tròn có diện tích $\pi r \times r = \pi r^2$, như @prop:disc-area đã nói.

::: figure fig:cyl-disc {fig=s12-cyl-disc width=0.9}
(a) Một hình tròn bán kính $r$ được cắt thành 16 hình quạt ghép thành gần như một hình chữ nhật dài $\pi r$ và cao $r$. (b) Một hình trụ bán kính $r$ và một hình hộp có đáy $\pi r$ nhân $r$ đứng trên cùng một sàn và có cùng chiều cao. Một mặt phẳng cắt cả hai theo các hình có diện tích $\pi r^2$ (tô đậm).
:::

## Thể tích

::: theorem thm:cyl-cylinder-volume (Thể tích của hình trụ)
**Thể tích hình trụ** có bán kính $r$ và chiều cao $h$ là
$$V = \pi r^2 h.$$
Điều này đúng cho cả hình trụ đứng và hình trụ xiên.
:::

::: proof
Đặt hình trụ đứng trên một đáy, trên một sàn. Bên cạnh nó, đặt một hình hộp có chiều cao $h$ và đáy là một hình chữ nhật $\pi r$ nhân $r$, như trong @fig:cyl-disc (b). Mọi mặt phẳng song song với sàn, nằm giữa sàn và độ cao $h$, cắt hình trụ theo một hình tròn bán kính $r$, có diện tích $\pi r^2$. Nó cắt hình hộp theo một hình chữ nhật $\pi r$ nhân $r$, có diện tích $\pi r \times r = \pi r^2$. Theo nguyên lý Cavalieri, hai vật thể có thể tích bằng nhau. Hình hộp có thể tích $\pi r \times r \times h = \pi r^2 h$.
:::

Đáy của hình trụ có diện tích $B = \pi r^2$. Vậy quy tắc cho hình trụ lại chính là quy tắc cho hình lăng trụ: thể tích bằng diện tích đáy nhân chiều cao.

::: example ex:cyl-can (Một cái lon)
Cái lon ở @fig:cyl-can-pipe (a) rộng 7 cm và cao 11 cm. Bán kính của nó bằng một nửa chiều rộng, $r = 3.5$ cm. Vậy
$$V = \pi \times 3.5^2 \times 11 = \pi \times 12.25 \times 11 = 134.75\pi \approx 423\ \text{cm}^3.$$
Đó là khoảng $423$ mL. Nhãn trên lon ghi 400 mL, vì lon không được đổ đầy đến miệng.
:::

::: figure fig:cyl-can-pipe {fig=s12-cyl-can-pipe width=0.75}
(a) Một cái lon rộng 7 cm và cao 11 cm. (b) Một đoạn ống nước dài 50 cm. Bán kính ngoài là 5 cm và bán kính trong là 4 cm, nên một vết cắt ngang ống là một hình vành khăn.
:::

::: example ex:cyl-tank (Một bồn nước)
Một bồn nước đặt đứng có bán kính 0.5 m và chiều cao 1.2 m. Nó chứa
$$V = \pi \times 0.5^2 \times 1.2 = 0.3\pi \approx 0.942\ \text{m}^3.$$
Một mét khối là 1000 lít, nên bồn chứa khoảng 942 lít.
:::

::: example ex:cyl-tank-height (Một chiều cao còn thiếu)
Một gia đình muốn có một bồn nước bán kính 0.5 m chứa được 1000 lít, tức là $1\ \text{m}^3$. Bồn phải cao bao nhiêu? Đáy có diện tích $\pi \times 0.5^2 = 0.25\pi \approx 0.785\ \text{m}^2$. Gọi chiều cao là $h$. Khi đó $0.785h = 1$, nên $h = \frac{1}{0.785} \approx 1.27$ m.
:::

::: example ex:cyl-pipe (Một đoạn ống)
Đoạn ống ở @fig:cyl-can-pipe (b) dài 50 cm. Một vết cắt ngang nó là một hình vành khăn: một hình tròn bán kính 5 cm bị khoét đi một hình tròn bán kính 4 cm. Hình vành khăn có diện tích
$$\pi \times 5^2 - \pi \times 4^2 = 25\pi - 16\pi = 9\pi \approx 28.3\ \text{cm}^2.$$
Vậy phần nhựa của đoạn ống có thể tích $9\pi \times 50 = 450\pi \approx 1414\ \text{cm}^3$. Lỗ rỗng là một hình trụ bán kính 4 cm. Nó chứa $16\pi \times 50 = 800\pi \approx 2513\ \text{cm}^3$ nước, khoảng 2.5 lít.
:::

Bán kính xuất hiện dưới dạng bình phương trong $V = \pi r^2 h$. Vậy nếu bạn gấp đôi bán kính của một hình trụ và giữ nguyên chiều cao, thể tích trở nên lớn gấp $2^2 = 4$ lần. Nếu bạn gấp đôi chiều cao và giữ nguyên bán kính, thể tích chỉ lớn gấp 2 lần.

::: pitfall pit:cyl-diameter (Hãy dùng bán kính)
Kim tính thể tích cái lon ở @ex:cyl-can với chiều rộng 7 cm thay cho bán kính: $\pi \times 7^2 \times 11 \approx 1693\ \text{cm}^3$. Kết quả này lớn gấp 4 lần. Khi một bài toán cho đường kính, hãy chia đôi nó trước.
:::

::: pitfall pit:cyl-square-pi (Bình phương bán kính, không bình phương pi)
Công thức $\pi r^2 h$ chỉ bình phương $r$. Số $(\pi r)^2 h$ lớn gấp khoảng $\pi$ lần. Hãy tính $r^2$ trước, rồi nhân với $\pi$ và với $h$.
:::

::: check chk:cyl-cylinder-volume
1. Tìm thể tích của một hình trụ có bán kính 2 cm và chiều cao 10 cm. Hãy cho đáp số chính xác theo $\pi$, và một đáp số làm tròn đến một chữ số thập phân.
2. Một cái cốc là một hình trụ có bán kính trong 3 cm. Nước trong cốc cao bao nhiêu nếu cốc chứa $200\ \text{cm}^3$ nước?
3. Một hình trụ xiên có bán kính 1 m. Đáy trên của nó cao hơn sàn 3 m, và mặt bên xiên của nó dài 3.5 m. Tìm thể tích của nó.
:::
