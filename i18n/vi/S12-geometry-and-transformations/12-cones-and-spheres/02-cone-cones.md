---
title: Hình nón
source: content/S12-geometry-and-transformations/12-cones-and-spheres/02-cone-cones.md
source_hash: "f0800ab7"
translator: agent
reviewed_by: ""
---

Một cây kem ốc quế, một cái phễu, một đống cát và mái của một tòa tháp tròn đều là hình nón. Một [[cone|hình nón]] giống như một hình chóp có đáy tròn. Trong mục này, ta so sánh một hình nón với một hình chóp bằng nguyên lý Cavalieri, và ta tìm thể tích của nó.

## Các phần của một hình nón

Một hình nón có đáy là một hình tròn, và một đỉnh nằm ngoài mặt phẳng chứa đáy. Mặt bên cong của nó được tạo thành từ mọi đoạn thẳng nối đỉnh với đường viền của đáy. Bán kính $r$ của hình nón là bán kính của đáy. Chiều cao $h$ là khoảng cách từ đỉnh đến mặt phẳng chứa đáy, đo vuông góc với nó, như trong @fig:cone-parts (c). Ở một hình nón đứng, chân đường cao là tâm của đáy. Ở một hình nón xiên thì không phải.

Một mặt phẳng song song với đáy cắt một hình nón theo một hình tròn. Lý do giống như với hình chóp ở @prop:cone-section. Mỗi điểm của vết cắt nằm trên một đoạn thẳng từ đỉnh đến đường viền, tại phần $k = \frac{h - z}{h}$ của đường đi. Vậy vết cắt là một bản sao của đáy được thu nhỏ với hệ số phóng $k$. Nó là một hình tròn có bán kính $kr$, và diện tích của nó là $k^2 \pi r^2$.

## So sánh hình nón với hình chóp

Đặt một hình nón có bán kính $r$ và chiều cao $h$ đứng trên một sàn. Bên cạnh nó, đặt một hình chóp đáy vuông có cùng chiều cao $h$, với đáy có cùng diện tích $\pi r^2$, như trong @fig:cone-cavalieri.

::: figure fig:cone-cavalieri {fig=s12-cone-cavalieri width=0.75}
Một hình chóp đáy vuông và một hình nón đứng trên cùng một sàn. Đáy của chúng có cùng diện tích 4, và chúng có cùng chiều cao 3. Một mặt phẳng song song với sàn cắt mỗi vật thể. Hai vết cắt (tô đậm) lại có diện tích bằng nhau.
:::

Một mặt phẳng ở độ cao $z$ cắt hình nón theo một hình tròn có diện tích $k^2 \pi r^2$. Nó cắt hình chóp theo một hình vuông có diện tích $k^2 \pi r^2$, với cùng $k$. Vậy các vết cắt có diện tích bằng nhau ở mọi độ cao, và hai vật thể có thể tích bằng nhau. Điều này chứng minh quy tắc cho hình nón.

::: theorem thm:cone-cone-volume (Thể tích của hình nón)
**Thể tích hình nón** có bán kính $r$ và chiều cao $h$ là
$$V = \frac{1}{3}\pi r^2 h.$$
Điều này đúng cho cả hình nón đứng và hình nón xiên.
:::

::: proof
So sánh hình nón với một hình chóp đáy vuông có cùng chiều cao $h$ và diện tích đáy $\pi r^2$, như ở trên. Ở mọi độ cao, hai vết cắt có diện tích bằng nhau, nên hai vật thể có thể tích bằng nhau theo nguyên lý Cavalieri. Hình chóp có thể tích $\frac{1}{3} \times \pi r^2 \times h$ theo @thm:cone-pyramid-volume.
:::

Đáy của hình nón có diện tích $B = \pi r^2$. Vậy quy tắc cho hình nón lại chính là quy tắc cho hình chóp: một phần ba của đáy nhân chiều cao. Một hình trụ có cùng đáy và chiều cao có thể tích $\pi r^2 h$. Vậy một hình nón có thể tích bằng một phần ba thể tích của hình trụ bao quanh nó.

Bây giờ ta có thể trả lời câu hỏi ở đầu chương. Cốc tròn ở @fig:cone-opening là một hình trụ có bán kính 3 cm và chiều cao 9 cm. Cốc hình nón có cùng bán kính và cùng chiều cao. Vậy
$$V_\text{cốc} = \pi \times 3^2 \times 9 = 81\pi \approx 254\ \text{cm}^3, \qquad V_\text{nón} = \frac{1}{3} \times 81\pi = 27\pi \approx 85\ \text{cm}^3.$$
Một cốc tròn rót đầy đúng ba cốc hình nón. Câu trả lời không phụ thuộc vào kích thước: nó là 3 cho mọi hình trụ và hình nón có cùng đáy và chiều cao.

::: example ex:cone-sand-pile (Một đống cát)
Một xe tải đổ cát thành một đống có dạng hình nón. Đống cát rộng 4 m ở dưới và cao 1.5 m. Bán kính của nó là $r = 2$ m, nên
$$V = \frac{1}{3} \times \pi \times 2^2 \times 1.5 = 2\pi \approx 6.28\ \text{m}^3.$$
:::

::: example ex:cone-funnel (Một chiều cao còn thiếu)
Một cái túi giấy hình nón đựng bỏng ngô phải chứa được $300\ \text{cm}^3$, và miệng của nó phải rộng 10 cm. Hình nón phải cao bao nhiêu? Bán kính là 5 cm, nên đáy có diện tích $\pi \times 5^2 = 25\pi \approx 78.5\ \text{cm}^2$. Gọi chiều cao là $h$. Khi đó $\frac{1}{3} \times 78.5 \times h = 300$, nên $78.5h = 900$ và $h = \frac{900}{78.5} \approx 11.5$ cm.
:::

::: example ex:cone-radius (Một bán kính còn thiếu)
Một hình nón cao 6 cm và có thể tích $50\pi\ \text{cm}^3$. Khi đó $\frac{1}{3}\pi r^2 \times 6 = 50\pi$, nên $2r^2 = 50$ và $r^2 = 25$. Bán kính là căn bậc hai dương, $r = \sqrt{25} = 5$ cm.
:::

::: pitfall pit:cone-third (Đừng quên một phần ba)
Ben tính thể tích đống cát ở @ex:cone-sand-pile là $\pi \times 2^2 \times 1.5 = 6\pi \approx 18.8\ \text{m}^3$. Bạn ấy quên thừa số $\frac{1}{3}$ và tìm ra thể tích của một hình trụ, gấp ba lần. Hình nón và hình chóp hẹp dần về phía đỉnh, nên chúng chứa ít hơn hình trụ hay hình lăng trụ có cùng đáy.
:::

Cái bẫy đường kính ở @pit:cyl-diameter cũng có ở đây. Nếu một bài toán cho chiều rộng của một hình nón, hãy chia đôi nó để được bán kính trước khi bình phương.

::: check chk:cone-cones
1. Tìm thể tích của một hình nón có bán kính 3 cm và chiều cao 7 cm. Hãy cho đáp số chính xác theo $\pi$, và một đáp số làm tròn đến một chữ số thập phân.
2. Một hình trụ chứa được $600\ \text{cm}^3$. Một hình nón có cùng đáy và cùng chiều cao chứa được bao nhiêu?
3. Một hình nón có diện tích đáy $20\ \text{cm}^2$ và thể tích $100\ \text{cm}^3$. Tìm chiều cao của nó.
:::
