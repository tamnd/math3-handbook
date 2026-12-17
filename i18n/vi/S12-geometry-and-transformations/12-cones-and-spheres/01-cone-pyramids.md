---
title: Hình chóp
source: content/S12-geometry-and-transformations/12-cones-and-spheres/01-cone-pyramids.md
source_hash: "413dd214"
translator: agent
reviewed_by: ""
---

Một [[pyramid|hình chóp]] có một mặt là một đa giác, gọi là đáy, và một điểm nằm ngoài mặt phẳng chứa đáy, gọi là đỉnh. Các mặt còn lại là những tam giác nối các cạnh của đáy với đỉnh. Trong mục này, ta tìm thể tích của một hình chóp. Trước hết ta đoán nó bằng cát, sau đó ta nhìn thấy nó trong một hình lập phương, rồi ta chứng minh nó.

## Các phần của một hình chóp

Chiều cao $h$ của một hình chóp là khoảng cách từ đỉnh đến mặt phẳng chứa đáy, đo vuông góc với đáy. Điểm của mặt phẳng nằm ngay bên dưới đỉnh là chân đường cao. Ở một hình chóp đứng, như trong @fig:cone-parts (a), chân đường cao là tâm của đáy. Ở một hình chóp xiên, như trong (b), chân đường cao có thể nằm ngoài đáy. Khi đó chiều cao không phải là độ dài của cạnh nào cả.

::: figure fig:cone-parts {fig=s12-cone-parts width=0.9}
(a) Một hình chóp đứng đáy vuông. Chiều cao $h$ (nét đứt) đi từ đỉnh xuống tâm của đáy, vuông góc với đáy. (b) Một hình chóp xiên. Chân đường cao của nó nằm ngoài đáy. (c) Một hình nón có bán kính $r$ và chiều cao $h$.
:::

Một hình chóp được gọi tên theo đáy của nó: một hình chóp tam giác đứng trên một tam giác, và một hình chóp đáy vuông đứng trên một hình vuông. Một hình chóp tam giác có bốn mặt, và mỗi mặt đều là một tam giác. Vậy mặt nào cũng có thể là đáy của nó, với đỉnh đối diện là đỉnh của hình chóp.

## Một thí nghiệm với cát

Lấy một hình chóp đáy vuông rỗng và một hình lăng trụ đáy vuông rỗng, làm bằng bìa, có cùng đáy và cùng chiều cao, như trong @fig:cone-sand (a). Đổ đầy cát khô vào hình chóp rồi đổ cát sang hình lăng trụ. Làm lại như thế cho đến khi hình lăng trụ đầy.

::: figure fig:cone-sand {fig=s12-cone-sand width=0.85}
(a) Một hình chóp đáy vuông rỗng và một hình lăng trụ đáy vuông rỗng có cùng đáy và cùng chiều cao. (b) Cát của một hình chóp đầy lấp hình lăng trụ đến một phần ba chiều cao của nó.
:::

Cát của một hình chóp lấp hình lăng trụ đến một phần ba chiều cao của nó, như trong (b). Ba hình chóp cát lấp đầy hình lăng trụ. Vậy có vẻ hình chóp có thể tích bằng một phần ba thể tích của hình lăng trụ. Một thí nghiệm không phải là một chứng minh, vì cát không bao giờ chính xác. Nhưng nó cho ta một dự đoán để chứng minh.

## Ba hình chóp ghép thành một hình lập phương

Lấy một hình lập phương cạnh $a$, và một đỉnh $V$ của nó. Ba mặt của hình lập phương gặp nhau tại $V$, và ba mặt còn lại không chạm vào $V$. Nối $V$ với mọi đỉnh của ba mặt xa này, như trong @fig:cone-cube-three (a). Các đường thẳng này cắt hình lập phương thành ba hình chóp.

::: figure fig:cone-cube-three {fig=s12-cone-cube-three width=1.0}
(a) Một hình lập phương cạnh $a$. Các đường thẳng từ đỉnh $V$ đến các đỉnh của ba mặt xa cắt hình lập phương thành ba hình chóp. (b) Ba hình chóp đặt cạnh nhau. Mỗi hình chóp có đỉnh $V$, một mặt của hình lập phương làm đáy, và chiều cao $a$.
:::

Mỗi hình chóp có một mặt hình vuông của hình lập phương làm đáy và $V$ làm đỉnh. Đáy có diện tích $a^2$. Một cạnh của hình lập phương đi từ $V$ đến đáy và vuông góc với đáy, nên chiều cao là $a$. Một phép quay hình lập phương quanh đường chéo dài của nó đi qua $V$ đưa mỗi hình chóp đến trùng với hình chóp tiếp theo. Vậy ba hình chóp là các bản sao của nhau và có thể tích bằng nhau. Chúng cùng nhau lấp đầy hình lập phương, nên mỗi hình chóp có thể tích
$$\frac{1}{3}a^3 = \frac{1}{3} \times a^2 \times a.$$
Đây là một phần ba của đáy nhân chiều cao, như cát đã cho ta biết. Bây giờ ta chứng minh cùng quy tắc đó cho mọi hình chóp.

## Các vết cắt của một hình chóp

Cắt một hình chóp bằng một mặt phẳng song song với đáy của nó, ở độ cao $z$ phía trên đáy, như trong @fig:cone-sections. Vết cắt là một đa giác có một đỉnh trên mỗi cạnh bên. Nó trông giống đáy, nhưng nhỏ hơn.

::: figure fig:cone-sections {fig=s12-cone-sections width=0.6}
Một hình chóp đáy vuông có chiều cao $h$, bị cắt bởi một mặt phẳng song song với đáy ở độ cao $z$. Vết cắt (tô đậm) nằm dưới đỉnh một khoảng $h - z$. Nó là một bản sao nhỏ hơn của đáy.
:::

::: proposition prop:cone-section (Vết cắt của một hình chóp)
Một hình chóp có diện tích đáy $B$ và chiều cao $h$. Một mặt phẳng song song với đáy ở độ cao $z$, với $0 \le z \le h$, cắt hình chóp theo một bản sao của đáy được thu nhỏ với hệ số phóng
$$k = \frac{h - z}{h}.$$
Vậy vết cắt có diện tích $k^2 B$.
:::

::: proof (Vì sao điều này đúng)
Mặt phẳng nằm dưới đỉnh một khoảng $h - z$, và đáy nằm dưới đỉnh một khoảng $h$. Đi từ đỉnh xuống theo một cạnh bên bất kỳ. Bạn gặp mặt phẳng sau phần $\frac{h - z}{h}$ của cạnh, vì cạnh đi xuống đều. Vậy mỗi đỉnh của vết cắt nằm trên đường đi từ đỉnh hình chóp đến một đỉnh của đáy, tại cùng một phần $k$ của đường đi. Đây là một phép thu nhỏ từ đỉnh hình chóp với hệ số phóng $k$, và theo @prop:simf-basic của Chương 6, nó cho một bản sao của đáy với mọi độ dài nhân với $k$. Theo S9, một bản sao với hệ số phóng $k$ có diện tích gấp $k \times k$ lần.
:::

Tại đáy, $z = 0$ và $k = 1$, nên vết cắt là đáy. Tại đỉnh, $z = h$ và $k = 0$, nên vết cắt là một điểm. Ở lưng chừng, $k = \frac{1}{2}$, và vết cắt có diện tích bằng một phần tư diện tích đáy.

Hệ số phóng chỉ phụ thuộc vào $z$ và $h$, không phụ thuộc vào hình dạng của đáy. Điều này cho ta một cách so sánh hai hình chóp.

::: proposition prop:cone-same-volume (Đáy bằng nhau, chiều cao bằng nhau)
Hai hình chóp có diện tích đáy bằng nhau và chiều cao bằng nhau thì có thể tích bằng nhau.
:::

::: proof
Đặt hai hình chóp đứng trên cùng một sàn. Gọi $B$ là diện tích mỗi đáy và $h$ là mỗi chiều cao. Một mặt phẳng song song với sàn ở độ cao $z$ cắt mỗi hình chóp theo một hình có diện tích $k^2 B$, với cùng $k = \frac{h - z}{h}$, theo @prop:cone-section. Phía trên độ cao $h$, mặt phẳng không cắt hình chóp nào. Vậy các vết cắt có diện tích bằng nhau ở mọi độ cao, và nguyên lý Cavalieri (@prop:cyl-cavalieri) nói rằng các thể tích bằng nhau.
:::

Hai đáy có thể có hình dạng khác nhau. Một hình chóp đáy vuông và một hình chóp tam giác có cùng diện tích đáy và cùng chiều cao thì có cùng thể tích.

## Thể tích của hình chóp

::: theorem thm:cone-pyramid-volume (Thể tích của hình chóp)
**Thể tích hình chóp** có diện tích đáy $B$ và chiều cao $h$ là
$$V = \frac{1}{3}Bh.$$
:::

::: proof
Trước hết, giả sử đáy là một tam giác $ABC$. Dựng trên nó một hình lăng trụ tam giác $ABCA'B'C'$ có chiều cao $h$, như trong @fig:cone-prism-three (a). Đầu trên $A'B'C'$ của nó là một bản sao của $ABC$, và hình lăng trụ có thể tích $Bh$ theo @thm:cyl-slanted-prism. Cắt hình lăng trụ theo các mặt phẳng $A'BC$ và $A'B'C$. Bạn được ba hình chóp có đáy tam giác, như trong (b):

- $T_1 = ABCA'$, với đáy $ABC$ và đỉnh $A'$;
- $T_2 = BCB'A'$, với đáy $BCB'$ và đỉnh $A'$;
- $T_3 = CB'C'A'$, với đáy $CB'C'$ và đỉnh $A'$.

Hãy nhìn $T_3$ theo một cách khác, với đáy $A'B'C'$ và đỉnh $C$. Khi đó $T_1$ và $T_3$ có các đáy cùng diện tích $B$, là hai đầu của hình lăng trụ. Cả hai đều có chiều cao $h$, là khoảng cách giữa hai đầu. Vậy $T_1$ và $T_3$ có thể tích bằng nhau theo @prop:cone-same-volume.

Bây giờ hãy nhìn $T_2$ và $T_3$ với đỉnh $A'$. Các đáy $BCB'$ và $CB'C'$ của chúng là hai nửa của mặt bên $BCC'B'$, bị cắt bởi đường chéo $B'C$ của nó. Mặt bên là một hình bình hành, nên hai nửa có diện tích bằng nhau. Hai đáy nằm trong cùng một mặt phẳng và có cùng đỉnh, nên hai hình chóp có cùng chiều cao. Vậy $T_2$ và $T_3$ cũng có thể tích bằng nhau.

Ba hình chóp có thể tích bằng nhau, và chúng cùng nhau lấp đầy hình lăng trụ. Vậy $T_1$ có thể tích $\frac{1}{3}Bh$.

Bây giờ lấy một hình chóp bất kỳ có diện tích đáy $B$ và chiều cao $h$. Một hình chóp tam giác có diện tích đáy $B$ và chiều cao $h$ có thể tích $\frac{1}{3}Bh$, theo phần đầu của chứng minh. Theo @prop:cone-same-volume, hai hình chóp có thể tích bằng nhau.
:::

::: figure fig:cone-prism-three {fig=s12-cone-prism-three width=1.0}
(a) Một hình lăng trụ tam giác $ABCA'B'C'$ bị cắt theo các mặt phẳng $A'BC$ và $A'B'C$. (b) Ba hình chóp được kéo tách rời: $ABCA'$, $BCB'A'$ và $CB'C'A'$. Chúng có thể tích bằng nhau.
:::

Chương 11 đã để lại một câu hỏi mở ở @pit:cyl-only-base: một hình chóp và một hình hộp có cùng đáy và chiều cao thì có thể tích khác nhau. Bây giờ ta biết câu trả lời. Hình chóp có thể tích bằng một phần ba thể tích của hình hộp.

::: example ex:cone-giza (Kim tự tháp Lớn)
Kim tự tháp Lớn ở Giza, Ai Cập, được xây dựng khoảng 4500 năm trước. Nó là một hình chóp đáy vuông. Mỗi cạnh đáy của nó dài khoảng 230 m, và nó cao khoảng 146 m. Thể tích của nó khoảng
$$V = \frac{1}{3} \times 230^2 \times 146 = \frac{1}{3} \times 52\,900 \times 146 \approx 2\,570\,000\ \text{m}^3.$$
Đó là hơn hai triệu rưỡi mét khối đá.
:::

::: check chk:cone-pyramids
1. Một hình chóp đáy vuông có cạnh đáy 9 cm và chiều cao 10 cm. Tìm thể tích của nó.
2. Một hình chóp có thể tích $40\ \text{cm}^3$ và diện tích đáy $15\ \text{cm}^2$. Tìm chiều cao của nó.
3. Trong @fig:cone-sections, hình chóp cao 12 cm, và mặt phẳng cách đáy 9 cm. Vết cắt bằng bao nhiêu phần của diện tích đáy?
:::
