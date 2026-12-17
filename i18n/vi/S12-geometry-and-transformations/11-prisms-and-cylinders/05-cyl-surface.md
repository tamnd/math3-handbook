---
title: Mặt ngoài của hình lăng trụ và hình trụ
source: content/S12-geometry-and-transformations/11-prisms-and-cylinders/05-cyl-surface.md
source_hash: "6ffd62de"
translator: agent
reviewed_by: ""
---

Thể tích cho bạn biết một cái lon chứa được bao nhiêu. Diện tích toàn phần cho bạn biết cần bao nhiêu kim loại để làm cái lon, hay cần bao nhiêu giấy để làm nhãn của nó. Ở S7, Chương 11, bạn đã tìm diện tích toàn phần của một hình hộp từ hình khai triển của nó. Trong mục này, bạn làm tương tự cho mọi hình lăng trụ đứng và cho một hình trụ.

## Hình khai triển của một hình lăng trụ đứng

Cắt một hình lăng trụ đứng dọc theo một số cạnh của nó và trải nó ra phẳng. Bạn được [[net|hình khai triển]] của nó: hai đáy, và một hình chữ nhật ứng với mỗi cạnh của đáy. Trong @fig:cyl-prism-net, đáy là một tam giác vuông có các cạnh 3 cm, 4 cm và 5 cm, và hình lăng trụ cao 6 cm.

::: figure fig:cyl-prism-net {fig=s12-cyl-prism-net width=0.8}
Hình khai triển của một hình lăng trụ đứng cao 6 cm có đáy là một tam giác vuông với các cạnh 3 cm, 4 cm và 5 cm. Ba hình chữ nhật bên ghép thành một hình chữ nhật dài, dài 12 cm và cao 6 cm.
:::

Các hình chữ nhật bên đều có chiều cao $h$ của hình lăng trụ. Chiều rộng của chúng là các cạnh của đáy. Xếp cạnh nhau, chúng tạo thành một hình chữ nhật dài. Chiều dài của nó là chu vi $P$ của đáy, và chiều cao của nó là $h$.

::: proposition prop:cyl-prism-surface (Diện tích toàn phần của hình lăng trụ đứng)
Một hình lăng trụ đứng có diện tích đáy $B$, chu vi đáy $P$ và chiều cao $h$ có diện tích toàn phần
$$S = 2B + Ph.$$
:::

::: proof
Mặt ngoài gồm hai đáy và các mặt bên. Mỗi đáy có diện tích $B$, nên hai đáy có tổng diện tích $2B$. Các mặt bên là các hình chữ nhật có chiều cao $h$. Chiều rộng của chúng cộng lại bằng $P$, nên chúng ghép thành một hình chữ nhật $P$ nhân $h$, có diện tích $Ph$.
:::

Với hình lăng trụ ở @fig:cyl-prism-net, đáy có diện tích $B = \frac{1}{2} \times 3 \times 4 = 6\ \text{cm}^2$ và chu vi $P = 3 + 4 + 5 = 12$ cm. Vậy
$$S = 2 \times 6 + 12 \times 6 = 12 + 72 = 84\ \text{cm}^2.$$

Với một hình hộp có các cạnh $a$, $b$ và $c$, lấy đáy $a$ nhân $b$. Khi đó $B = ab$ và $P = 2a + 2b$, nên $S = 2ab + (2a + 2b)c = 2ab + 2bc + 2ca$. Đây là quy tắc của @prop:nets-box-surface.

## Hình khai triển của một hình trụ

Lấy một cái lon rỗng và cắt bỏ hai đáy. Sau đó cắt mặt bên cong thẳng xuống, từ trên xuống dưới, và trải nó ra phẳng. Bạn được một hình chữ nhật, như trong @fig:cyl-net.

::: figure fig:cyl-net {fig=s12-cyl-net width=0.7}
Hình khai triển của một hình trụ có bán kính $r$ và chiều cao $h$: hai hình tròn bán kính $r$ và một hình chữ nhật. Hình chữ nhật cao $h$, và chiều dài của nó là chu vi của một đáy, $2\pi r$.
:::

Chiều cao của hình chữ nhật là chiều cao $h$ của hình trụ. Chiều dài của nó đã đi đúng một vòng quanh mép của một đáy, nên nó là chu vi $2\pi r$. Vì thế mặt bên cong có diện tích $2\pi r \times h$. Hình trụ giống như một hình lăng trụ có rất nhiều mặt bên nhỏ, và $2\pi r$ đóng vai trò chu vi đáy của nó.

::: proposition prop:cyl-cylinder-surface (Diện tích toàn phần của hình trụ)
**Diện tích toàn phần của hình trụ** là tổng diện tích của hai đáy và mặt bên cong của nó. Một hình trụ đứng có bán kính $r$ và chiều cao $h$ có mặt bên cong với diện tích $2\pi r h$, và diện tích toàn phần
$$S = 2\pi r^2 + 2\pi r h.$$
:::

::: proof
Hình khai triển của hình trụ gồm hai hình tròn bán kính $r$ và một hình chữ nhật $2\pi r$ nhân $h$. Mỗi hình tròn có diện tích $\pi r^2$, và hình chữ nhật có diện tích $2\pi r h$. Hình khai triển phủ kín mặt ngoài, không có khe hở và không chồng lên nhau, nên các diện tích cộng lại.
:::

::: example ex:cyl-label (Nhãn của một cái lon)
Cái lon ở @ex:cyl-can có bán kính 3.5 cm và chiều cao 11 cm. Nhãn phủ mặt bên cong:
$$2\pi \times 3.5 \times 11 = 77\pi \approx 241.9\ \text{cm}^2.$$
Hai đáy có diện tích $2 \times \pi \times 3.5^2 = 24.5\pi \approx 77.0\ \text{cm}^2$. Vậy cả cái lon cần $101.5\pi \approx 318.9\ \text{cm}^2$ kim loại, nếu không có kim loại nào bị hao ở các mối nối.
:::

::: example ex:cyl-pillar (Sơn một cây cột)
Một cây cột tròn có bán kính 0.3 m và chiều cao 4 m. Hai đáy của nó chạm sàn và trần, nên chỉ có mặt bên cong được sơn:
$$2\pi \times 0.3 \times 4 = 2.4\pi \approx 7.54\ \text{m}^2.$$
Một lít sơn phủ được $8\ \text{m}^2$, nên một lít là đủ cho một lớp sơn.
:::

::: example ex:cyl-open-tank (Một bồn không nắp)
Bồn nước ở @ex:cyl-tank có bán kính 0.5 m và chiều cao 1.2 m, và nó không có nắp. Mặt ngoài của nó gồm một đáy và mặt bên cong:
$$\pi \times 0.5^2 + 2\pi \times 0.5 \times 1.2 = 0.25\pi + 1.2\pi = 1.45\pi \approx 4.56\ \text{m}^2.$$
:::

Diện tích toàn phần và thể tích tăng theo những cách khác nhau. Nếu bạn gấp đôi bán kính và chiều cao của một hình trụ, mỗi độ dài trong hình khai triển của nó gấp đôi, nên diện tích toàn phần trở nên lớn gấp 4 lần. Thể tích trở nên lớn gấp $2^2 \times 2 = 8$ lần.

::: pitfall pit:cyl-area-volume (Diện tích hay thể tích)
Hai số $2\pi r h$ và $\pi r^2 h$ trông giống nhau, nhưng chúng đo những thứ khác nhau. Số thứ nhất là một diện tích, tính bằng đơn vị vuông như $\text{cm}^2$. Số thứ hai là một thể tích, tính bằng đơn vị khối như $\text{cm}^3$. Hãy ghi đơn vị kèm theo mỗi đáp số, và tự hỏi bài toán cần số nào.
:::

::: pitfall pit:cyl-slanted-net (Mặt bên xiên không phải là hình chữ nhật)
Quy tắc $S = 2B + Ph$ dành cho hình lăng trụ đứng, và $2\pi r h$ dành cho hình trụ đứng. Các mặt bên của một hình lăng trụ xiên là hình bình hành, và chiều cao của chúng không phải là $h$. Thể tích không thay đổi khi bạn đẩy một chồng, nhưng diện tích toàn phần thì có.
:::

::: check chk:cyl-surface
1. Một hình lăng trụ đứng cao 10 cm, và đáy của nó là một hình vuông cạnh 4 cm. Tìm diện tích toàn phần của nó.
2. Một hình trụ có bán kính 2 cm và chiều cao 5 cm. Tìm diện tích mặt bên cong và diện tích toàn phần của nó. Hãy cho đáp số chính xác theo $\pi$.
3. Một ống giấy hở cả hai đầu. Nó có bán kính 2 cm và dài 30 cm. Cần bao nhiêu giấy để làm nó?
:::
