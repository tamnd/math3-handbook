---
title: Diện tích mặt cầu
source: content/S12-geometry-and-transformations/12-cones-and-spheres/05-cone-sphere-area.md
source_hash: "3cf4203d"
translator: agent
reviewed_by: ""
---

Bạn không thể trải mặt ngoài của một quả bóng thành một hình khai triển phẳng, như bạn làm được với hình nón. Hãy thử với vỏ một quả cam: các miếng vỏ bị gãy và không nằm phẳng được. Vì thế ta tìm diện tích mặt cầu theo một cách khác, từ thể tích của nó.

## Các hình chóp mỏng

Cắt một quả bóng có bán kính $r$ và tâm $O$ thành nhiều mảnh mỏng. Mỗi mảnh có mũi ở $O$ và một mảnh nhỏ của mặt ngoài làm đáy, như trong @fig:cone-thin-pyramids. Nếu các mảnh nhỏ, mỗi đáy gần như phẳng. Khi đó mỗi mảnh gần như là một hình chóp có đỉnh $O$, và chiều cao của nó gần bằng $r$.

::: figure fig:cone-thin-pyramids {fig=s12-cone-thin-pyramids width=0.45}
Một quả bóng được cắt thành nhiều hình chóp mỏng. Mỗi hình chóp có đỉnh ở tâm $O$ và một mảnh nhỏ của mặt ngoài làm đáy. Các cạnh bên của nó là các bán kính, nên chiều cao của nó gần bằng $r$.
:::

::: theorem thm:cone-sphere-area (Diện tích mặt cầu)
**Diện tích mặt cầu** có bán kính $r$ là
$$S = 4\pi r^2.$$
:::

::: proof (Vì sao điều này đúng)
Giả sử các mảnh có diện tích đáy $B_1, B_2, B_3$, và cứ thế. Các diện tích này cộng lại bằng diện tích mặt ngoài $S$. Mỗi mảnh gần như là một hình chóp có chiều cao $r$, nên nó có thể tích gần bằng $\frac{1}{3}B_1 r$, $\frac{1}{3}B_2 r$, và cứ thế. Các mảnh cùng nhau lấp đầy quả bóng, nên
$$\frac{4}{3}\pi r^3 \approx \frac{1}{3}B_1 r + \frac{1}{3}B_2 r + \dots = \frac{1}{3}r\,(B_1 + B_2 + \dots) = \frac{1}{3}rS.$$
Với các mảnh ngày càng nhỏ, sai số nhỏ tùy ý ta muốn. Vậy $\frac{1}{3}rS = \frac{4}{3}\pi r^3$. Nhân cả hai vế với 3 và chia cho $r$: $S = 4\pi r^2$.
:::

Lập luận này không phải là một chứng minh đầy đủ, vì chữ “gần như” cần được xử lý cẩn thận. Những cuốn sách sau sẽ làm cho nó chính xác. Archimedes đã chứng minh quy tắc theo một cách khác, với nhiều bước cẩn thận.

Quy tắc $4\pi r^2$ nói rằng mặt ngoài của một quả bóng bằng bốn lần diện tích $\pi r^2$ của một hình tròn đi qua tâm của nó. Bạn có thể kiểm tra điều này bằng một quả cam. Vẽ bốn hình tròn có bán kính bằng bán kính quả cam lên giấy. Bóc vỏ quả cam, và phủ các hình tròn bằng các miếng vỏ. Vỏ cam phủ được khoảng bốn hình tròn.

Quy tắc này cũng cho một sự thật mà Archimedes tự hào. Hình trụ bao quanh quả bóng ở @fig:cone-in-cylinder có mặt bên cong với diện tích $2\pi r \times 2r = 4\pi r^2$, theo @prop:cyl-cylinder-surface. Vậy mặt ngoài của quả bóng có diện tích đúng bằng diện tích mặt bên cong của hình trụ bao quanh nó.

Với một quả bóng bán kính 3 cm,
$$S = 4 \times \pi \times 3^2 = 36\pi \approx 113.1\ \text{cm}^2.$$
Số $36\pi$ giống như thể tích ở Mục 4, nhưng đơn vị khác nhau: ở đây là xăng-ti-mét vuông và ở đó là xăng-ti-mét khối. Với các bán kính khác, hai số này khác nhau.

::: example ex:cone-earth (Bề mặt Trái Đất)
Trái Đất gần như là một quả bóng bán kính 6370 km. Bề mặt của nó có diện tích
$$S = 4 \times \pi \times 6370^2 \approx 4 \times 3.14 \times 40\,580\,000 \approx 510\,000\,000\ \text{km}^2.$$
Khoảng bảy phần mười diện tích đó là biển.
:::

## Bán kính từ thể tích

Đôi khi bạn biết một quả bóng chứa được bao nhiêu, và bạn muốn biết bán kính của nó. Hãy giải $V = \frac{4}{3}\pi r^3$ để tìm $r^3$, rồi lấy [[cube-root|căn bậc ba]] của Chương 7.

::: example ex:cone-litre-ball (Một quả cầu một lít)
Một cái đèn thủy tinh hình cầu phải chứa được 1 lít, tức là $1000\ \text{cm}^3$. Bán kính của nó là bao nhiêu? Từ $\frac{4}{3}\pi r^3 = 1000$, ta được
$$r^3 = \frac{3 \times 1000}{4\pi} \approx 238.7, \qquad r = \sqrt[3]{238.7} \approx 6.2\ \text{cm}.$$
Kiểm tra: $6.2^3 \approx 238.3$, gần với $238.7$. Vậy cái đèn rộng khoảng 12.4 cm.
:::

## Những quả bóng lớn hơn

Gấp đôi bán kính của một quả bóng. Mọi độ dài của nó đều gấp đôi, nên theo S9, diện tích mặt ngoài của nó trở nên lớn gấp $2 \times 2 = 4$ lần, và thể tích của nó trở nên lớn gấp $2 \times 2 \times 2 = 8$ lần. Các quy tắc cũng cho thấy như vậy: $4\pi (2r)^2 = 4 \times 4\pi r^2$ và $\frac{4}{3}\pi (2r)^3 = 8 \times \frac{4}{3}\pi r^3$.

Vậy một quả bóng lớn có ít diện tích mặt ngoài hơn trên mỗi xăng-ti-mét khối so với một quả bóng nhỏ. Đây là lý do một quả dưa lớn có ít vỏ hơn một quả dưa nhỏ, tính trên cùng một khối lượng, và vì sao những giọt nước nhỏ khô nhanh hơn một vũng nước lớn có cùng lượng nước.

::: pitfall pit:cone-area-volume (Bình phương cho diện tích, lập phương cho thể tích)
Kim viết diện tích mặt ngoài của một quả bóng là $\frac{4}{3}\pi r^3$. Bạn ấy lẫn lộn hai quy tắc. Một diện tích tính bằng đơn vị vuông, nên quy tắc của nó có $r^2$. Một thể tích tính bằng đơn vị khối, nên quy tắc của nó có $r^3$.
:::

::: check chk:cone-sphere-area
1. Tìm diện tích mặt ngoài của một quả bóng bán kính 10 cm. Hãy cho đáp số theo $\pi$, và làm tròn đến số tự nhiên gần nhất.
2. Một quả bóng có thể tích $288\pi\ \text{cm}^3$. Tìm bán kính của nó.
3. Bán kính của một quả bóng được nhân với 3. Diện tích mặt ngoài và thể tích của nó lớn gấp bao nhiêu lần?
:::
