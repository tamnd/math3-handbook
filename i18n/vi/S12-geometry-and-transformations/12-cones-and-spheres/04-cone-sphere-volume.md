---
title: Thể tích của hình cầu
source: content/S12-geometry-and-transformations/12-cones-and-spheres/04-cone-sphere-volume.md
source_hash: "b484c56a"
translator: agent
reviewed_by: ""
---

Một quả bóng không có đáy, không có đỉnh và không có mặt phẳng nào. Vì thế các quy tắc cho hình lăng trụ và hình chóp không dùng được cho nó. Hơn 2200 năm trước, Archimedes đã tìm ra một cách khéo léo: ông so sánh một nửa quả bóng với một hình trụ bị khoét đi một hình nón. Trong mục này, ta đi theo ý tưởng của ông.

## Hình cầu và nửa hình cầu

Một [[sphere|hình cầu]] có tâm $O$ và bán kính $r$ là vật thể gồm mọi điểm có khoảng cách đến $O$ không lớn hơn $r$. Mặt ngoài của nó gồm các điểm có khoảng cách đến $O$ đúng bằng $r$. Nói theo lời thường ngày, hình cầu là một quả bóng.

Mọi mặt phẳng đi qua tâm đều cắt hình cầu thành hai nửa bằng nhau. Mỗi nửa là một **nửa hình cầu**. Nó có một mặt phẳng là một hình tròn bán kính $r$, và một mặt cong. Một cái bát và một mái vòm là các nửa hình cầu.

## Ý tưởng của Archimedes

Đặt một nửa hình cầu bán kính $r$ úp trên mặt phẳng của nó, như trong @fig:cone-archimedes (a). Bên cạnh nó, đặt một hình trụ có bán kính $r$ và chiều cao $r$. Khoét đi một hình nón khỏi hình trụ: đỉnh của hình nón ở tâm của đáy dưới, và đáy của nó là mặt trên của hình trụ, như trong (b).

::: figure fig:cone-archimedes {fig=s12-cone-archimedes width=0.95}
(a) Một nửa hình cầu bán kính $r$ đứng trên mặt phẳng của nó. (b) Một hình trụ có bán kính $r$ và chiều cao $r$, bị khoét đi một hình nón. Đỉnh của hình nón ở tâm của đáy dưới. Một mặt phẳng ở độ cao $z$ cắt (a) theo một hình tròn và cắt (b) theo một hình vành khăn (tô đậm).
:::

Cả hai vật thể đều có chiều cao $r$. Bây giờ cắt chúng bằng một mặt phẳng song song với sàn ở độ cao $z$. @fig:cone-profile cho thấy hai vật thể bị cắt đôi qua chính giữa, nhìn từ bên cạnh, để ta có thể đo các vết cắt.

::: figure fig:cone-profile {fig=s12-cone-profile width=0.75}
Hai vật thể ở @fig:cone-archimedes bị cắt đôi và nhìn từ bên cạnh. (a) Nửa hình cầu là một phần tư hình tròn. Ở độ cao $z$, vết cắt của nó vươn tới khoảng cách $\sqrt{r^2 - z^2}$ tính từ trục. (b) Hình trụ bị khoét đi hình nón là một hình vuông bớt đi một tam giác. Ở độ cao $z$, vết cắt của nó chạy từ $z$ đến $r$.
:::

::: proposition prop:cone-equal-cuts (Các vết cắt của Archimedes)
Ở mọi độ cao $z$ với $0 \le z \le r$, mặt phẳng cắt nửa hình cầu và hình trụ bị khoét đi hình nón theo các hình có cùng diện tích,
$$\pi r^2 - \pi z^2.$$
:::

::: proof
Vết cắt của nửa hình cầu là một hình tròn có tâm nằm trên trục, ở độ cao $z$ phía trên tâm $O$. Gọi bán kính của nó là $s$. Lấy một điểm $P$ trên đường viền của hình tròn này, như trong @fig:cone-profile (a). Khoảng cách $OP$ là $r$, vì $P$ nằm trên mặt cầu. Tam giác có các đỉnh $O$, $P$ và tâm của hình tròn có một góc vuông tại tâm của hình tròn. Hai cạnh góc vuông của nó là $z$ và $s$, và cạnh dài của nó là $r$. Theo định lý Pythagore (@thm:pyth-theorem), $s^2 + z^2 = r^2$, nên $s^2 = r^2 - z^2$. Hình tròn có diện tích $\pi s^2 = \pi r^2 - \pi z^2$.

Vết cắt của hình trụ là một hình tròn bán kính $r$. Vết cắt của hình nón ở độ cao $z$ là một hình tròn có bán kính $z$. Hình nón lớn dần từ một điểm ở dưới đáy đến bán kính $r$ ở độ cao $r$. Vậy ở mỗi độ cao, bán kính của nó bằng độ cao, như đường chéo ở @fig:cone-profile (b) cho thấy. Khi ta khoét hình nón đi, vết cắt là một hình vành khăn: hình tròn bán kính $r$ bớt đi hình tròn bán kính $z$. Diện tích của nó là $\pi r^2 - \pi z^2$.
:::

## Thể tích

Phía trên độ cao $r$, không vật thể nào bị cắt. Vậy nguyên lý Cavalieri nói rằng nửa hình cầu có cùng thể tích với hình trụ bị khoét đi hình nón. Hình trụ có thể tích $\pi r^2 \times r = \pi r^3$. Hình nón có thể tích $\frac{1}{3}\pi r^2 \times r = \frac{1}{3}\pi r^3$. Vậy nửa hình cầu có thể tích
$$\pi r^3 - \frac{1}{3}\pi r^3 = \frac{2}{3}\pi r^3.$$
Một hình cầu gồm hai nửa hình cầu.

::: theorem thm:cone-sphere-volume (Thể tích của hình cầu)
**Thể tích hình cầu** có bán kính $r$ là
$$V = \frac{4}{3}\pi r^3.$$
Một nửa hình cầu bán kính $r$ có thể tích $\frac{2}{3}\pi r^3$.
:::

::: proof
Theo @prop:cone-equal-cuts và nguyên lý Cavalieri, một nửa hình cầu có thể tích bằng thể tích của một hình trụ có bán kính $r$ và chiều cao $r$, trừ đi hình nón có cùng đáy và chiều cao. Đó là $\pi r^3 - \frac{1}{3}\pi r^3 = \frac{2}{3}\pi r^3$. Hai nửa hình cầu ghép thành hình cầu, nên $V = 2 \times \frac{2}{3}\pi r^3 = \frac{4}{3}\pi r^3$.
:::

Bán kính được lập phương trong quy tắc này, vì một thể tích có ba độ dài. Một quả bóng bán kính 3 cm có thể tích
$$V = \frac{4}{3} \times \pi \times 3^3 = \frac{4}{3} \times 27\pi = 36\pi \approx 113.1\ \text{cm}^3.$$

## Hình cầu trong hình trụ

Đặt một quả bóng bán kính $r$ vào cái lon nhỏ nhất chứa được nó, như trong @fig:cone-in-cylinder. Cái lon là một hình trụ có bán kính $r$ và chiều cao $2r$. Quả bóng chạm vào đáy, nắp và chạm mặt bên của lon suốt một vòng.

::: figure fig:cone-in-cylinder {fig=s12-cone-in-cylinder width=0.4}
Một quả bóng bán kính $r$ trong một hình trụ vừa khít bao quanh nó. Hình trụ có bán kính $r$ và chiều cao $2r$.
:::

Hình trụ có thể tích $\pi r^2 \times 2r = 2\pi r^3$. Quả bóng có thể tích $\frac{4}{3}\pi r^3$, bằng $\frac{2}{3}$ của $2\pi r^3$. Vậy quả bóng chiếm hai phần ba cái lon. Một hình nón trong cùng cái lon, có cùng đáy và chiều cao, có thể tích $\frac{1}{3} \times 2\pi r^3 = \frac{2}{3}\pi r^3$. Thể tích của hình nón, quả bóng và hình trụ có tỉ số
$$\frac{2}{3}\pi r^3 : \frac{4}{3}\pi r^3 : 2\pi r^3 = 1 : 2 : 3.$$
Archimedes đã chứng minh tỉ số này, và ông tự hào về nó.

::: example ex:cone-football (Một quả bóng đá)
Một quả bóng đá có bán kính 11 cm. Thể tích của nó là
$$V = \frac{4}{3} \times \pi \times 11^3 = \frac{4}{3} \times 1331\pi \approx 5575\ \text{cm}^3,$$
tức là khoảng 5.6 lít không khí.
:::

::: example ex:cone-bowl (Một cái bát)
Một cái bát là một nửa hình cầu có bán kính trong 6 cm. Nó chứa được
$$V = \frac{2}{3} \times \pi \times 6^3 = \frac{2}{3} \times 216\pi = 144\pi \approx 452\ \text{cm}^3,$$
ít hơn nửa lít một chút.
:::

::: pitfall pit:cone-cube-radius (Lập phương bán kính)
Ben tính thể tích quả bóng bán kính 3 cm là $\frac{4}{3}\pi \times 3^2 = 12\pi$. Bạn ấy bình phương bán kính thay vì lập phương nó. Một thể tích cần ba độ dài, nên bán kính xuất hiện ba lần: $r^3 = r \times r \times r$. Ngoài ra, khi một bài toán cho đường kính của một quả bóng, hãy chia đôi nó trước.
:::

::: check chk:cone-sphere-volume
1. Tìm thể tích của một quả bóng bán kính 6 cm. Hãy cho đáp số theo $\pi$.
2. Một viên bi thủy tinh có đường kính 2 cm. Tìm thể tích của nó, làm tròn đến một chữ số thập phân.
3. Một mái vòm là một nửa hình cầu bán kính 10 m. Bên trong nó có bao nhiêu mét khối không khí?
:::
