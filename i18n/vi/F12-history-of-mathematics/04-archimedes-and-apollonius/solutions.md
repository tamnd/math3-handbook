---
title: Lời giải
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/solutions.md
source_hash: "d09d0ad7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:arch-opening
1. Dây cung là $y = 2x$, nên mảnh có diện tích $\int_0^2 (2x - x^2)\,dx = 4 - \frac83 = \frac43$. Tiếp tuyến song song với dây cung ở chỗ $2x = 2$, tại $(1, 1)$. Tam giác có các đỉnh $(0, 0)$, $(2, 4)$ và $(1, 1)$ có diện tích $\frac12|2 \cdot 1 - 4 \cdot 1| = 1$.
2. Cho dây cung nằm trên $y = mx + q$. Khoảng cách từ $(x, f(x))$ tới nó bằng $g(x)/\sqrt{1 + m^2}$, với $g(x) = mx + q - f(x)$. Vậy khoảng cách này lớn nhất ở chỗ $g$ lớn nhất, nghĩa là ở chỗ $g'(x) = m - f'(x) = 0$.
3. $(x - a)(b - x) = bx - x^2 - ab + ax = (a + b)x - ab - x^2$.
:::

::: answer chk:arch-texts
1. $1998 - 1906 = 92$ năm.
2. Method, tác phẩm đã bị mất; phần lớn On Floating Bodies, tác phẩm chỉ được biết bằng tiếng Latinh; và hai mệnh đề ngắn cùng lời tựa của Stomachion [@heath1912, p. 6].
3. Một tác giả không trích dẫn chính mình bằng tên như một nguồn có thẩm quyền. Các trích dẫn cho thấy rằng một người viết về sau đã ghép văn bản lại và nêu tên Archimedes như một nguồn.
:::

::: answer chk:arch-circle
1. Sự kiện 1 và 3 loại bỏ $C > K$: sự kiện 3 cho một đa giác nội tiếp có diện tích lớn hơn $K$, và sự kiện 1 làm cho diện tích của nó nhỏ hơn $K$. Sự kiện 2 và 3 loại bỏ $C < K$ theo cùng cách, với một đa giác ngoại tiếp.
2. $1162\tfrac18^2 + 153^2 = 1350534.52 + 23409 = 1373943.52$ và $1172\tfrac18^2 = 1373877.02$, nên bất đẳng thức đúng.
3. Chuỗi bên trong chặn dưới $p_n = n/\csc(\pi/n)$, nên nó cần chặn trên $\csc$. Chuỗi bên ngoài chặn trên $P_n = n/\cot(\pi/n)$, nên nó cần chặn dưới $\cot$.
:::

::: answer chk:arch-quadrature
1. $48 + 12 + 3 + 1 = 64 = \frac43 \cdot 48$.
2. Sự kiện 2 cho công thức của $\Pi_k$. Sự kiện 3 cho $2R_{k+1} < R_k$, điều mà trường hợp thứ nhất cần.
3. Trường hợp thứ hai tìm ra $\Pi_k > S$, và nó cần $\Pi_k < S$ để có mâu thuẫn. Một đa giác nằm bên trong mảnh có diện tích nhỏ hơn mảnh.
:::

::: answer chk:arch-method
1. Tại $x = 1$, ta được $b\,s(x) = 2 \cdot 1 \cdot 1 = 2$ và $x\,t(x) = 1 \cdot 2 \cdot 1 = 2$.
2. Phát biểu lại lấy tích phân đẳng thức của các lát, và nó tính mômen $\int_0^b x\,t(x)\,dx$ bằng định lý cơ bản. Archimedes cần trọng tâm của tam giác cho mômen này.
3. Tại $x = r$, vế trái bằng $2r(\pi r^2 + \pi r^2) = 4\pi r^3$, và vế phải bằng $4\pi r^2 \cdot r = 4\pi r^3$.
4. Họ viết “một cái gì đó khá giống một tương ứng một-một” và “gần như thể chúng có số”.
:::

::: answer chk:arch-spiral
1. Đường tròn cắt đường xoắn ốc ở chỗ $\theta/\pi = \frac13$, nên tại $\theta = \pi/3$. Đây là góc $60^\circ$.
2. $\angle BCO = 30^\circ$ và $OC = 2r\cos 30^\circ = r\sqrt3$.
3. Thước kẻ và compa chia một đoạn thẳng thành ba phần bằng nhau nhờ các đường thẳng song song, như trong Elements VI.9.
:::

::: answer chk:arch-apollonius
1. $\ell = 2 \cdot 2 \cdot \frac12 \cdot 1 / \frac{\sqrt3}{2} = 4/\sqrt3$, $c = (-\frac12) \cdot 1 / \frac34 = -\frac23$ và $d = 2 \cdot 2 \cdot \frac12 \cdot \frac{\sqrt3}{2} / \frac12 = 2\sqrt3$. Ở đây $\ell/d = \frac23 = |c|$, và $c < 0$, nên thiết diện là một đường elip.
2. Tại $\varphi = 0$, ta được $c = \sin^2\alpha/\cos^2\alpha > 0$, một đường hypebol. Một parabol cần $\varphi = \alpha > 0$.
3. Đường hypebol: *hyperbole* là sự vượt quá.
:::

::: answer chk:arch-tools
1. $\cos 20^\circ = 0.93969$, và $4c^3 - 3c = 3.31908 - 2.81908 = 0.50000$.
2. Tại $(0, 0)$ và tại $(\pm\sqrt3/2, \frac34)$. Khi đó $\cos 3\theta = 0$, nên $3\theta = 90^\circ$. Các nghiệm $0$ và $\pm\sqrt3/2$ là $\cos 90^\circ$, $\cos 30^\circ$ và $\cos 150^\circ$.
3. Khối: Menaechmus giải nó bằng hai đường cônic.
:::

::: answer chk:arch-transmission
1. Method: Suidas nhắc tới nó, và Metrica của Heron trích dẫn ba mệnh đề của nó [@heath1912, p. 6]. On Floating Bodies đã được biết bằng tiếng Latinh trước khi bản viết đè được tìm thấy.
2. Chỉ một số tác phẩm của ông còn lại. Trước năm 1906, không tác phẩm còn lại nào cho thấy phương pháp cơ học như một cách tìm ra kết quả, nhưng Archimedes đã dùng nó.
:::

## Bài tập

::: solution exr:arch-sqrt3
$265^2 = 70225 < 70227 = 3 \cdot 153^2$, và $1351^2 = 1825201 > 1825200 = 3 \cdot 780^2$. Vì mọi số ở đây đều dương, điều này cho $265/153 < \sqrt3 < 1351/780$. Hiệu bằng
$$ \frac{1351 \cdot 153 - 265 \cdot 780}{780 \cdot 153} = \frac{206703 - 206700}{119340} = \frac{3}{119340} = \frac{1}{39780}. $$
:::

::: solution exr:arch-pi-width
$3\tfrac{10}{71} = 223/71 = 3.140845$ và $3\tfrac17 = 22/7 = 3.142857$. Hiệu bằng $(22 \cdot 71 - 223 \cdot 7)/497 = (1562 - 1561)/497 = 1/497$. Vì $3.140845 < 3.14159 < 3.142857$, số $3.14159$ nằm trong khoảng đó.
:::

::: solution exr:arch-unit-segment
Diện tích bằng $\int_{-1}^{1} (1 - x^2)\,dx = 2 - \frac23 = \frac43$. Tam giác có đáy $2$ và chiều cao $1$, nên diện tích của nó bằng $1$. Dây cung từ $(0, 0)$ tới $(1, 1)$ có hệ số góc $1$, và tiếp tuyến có hệ số góc $1$ tại $(\frac12, \frac14)$. Tam giác có ba đỉnh này có diện tích $\frac12|1 \cdot \frac14 - 1 \cdot \frac12| = \frac18$. Tam giác kia là ảnh đối xứng của nó qua trục $y$.
:::

::: solution exr:arch-finite-sum
Với mẫu số chung $48$, vế trái bằng $(48 + 12 + 3 + 1)a/48 = 64a/48 = \frac43 a$. Trong trường hợp tổng quát,
$$ \Big(1 - \frac14\Big)\sum_{k=0}^{n} 4^{-k} = 1 - 4^{-(n+1)}, \qquad \text{nên} \qquad \sum_{k=0}^{n} \frac{a}{4^k} = \frac43 a - \frac43 \cdot \frac{a}{4^{n+1}} = \frac43 a - \frac13 \cdot \frac{a}{4^n}. $$
Cộng $\frac13 \cdot a/4^n$ vào cả hai vế để được @eq:arch-finite-sum.
:::

::: solution exr:arch-sphere-surface
Theo @thm:cone-sphere-volume, hình cầu có thể tích $\frac43\pi r^3$ và diện tích mặt $4\pi r^2$. Hình trụ có thể tích $\pi r^2 \cdot 2r = 2\pi r^3$, và $\frac43 \pi r^3 = \frac23 \cdot 2\pi r^3$. Mặt cong của nó có diện tích $2\pi r \cdot 2r = 4\pi r^2$, bằng diện tích mặt của hình cầu. Kể cả hai đáy, diện tích mặt của nó bằng $4\pi r^2 + 2\pi r^2 = 6\pi r^2$, và $4\pi r^2 = \frac23 \cdot 6\pi r^2$.
:::

::: solution exr:arch-doubling-bisector
Đặt $\theta = \pi/n$, $a = 1/p_n$ và $b = 1/P_n$. Khi đó $\cot\theta = nb$, $\csc\theta = na$, $\cot(\theta/2) = 2n/P_{2n}$ và $\csc(\theta/2) = 2n/p_{2n}$. Quy tắc thứ nhất của @eq:arch-bisector cho $2n/P_{2n} = nb + na$, nên $2/P_{2n} = a + b$. Đây là $P_{2n} = 2p_nP_n/(p_n + P_n)$.

Quy tắc thứ hai cho $4n^2/p_{2n}^2 = 4n^2/P_{2n}^2 + 1$. Tại góc $\theta$, ta có $1 = \csc^2\theta - \cot^2\theta = n^2(a^2 - b^2)$. Vậy
$$ \frac{4}{p_{2n}^2} = (a + b)^2 + a^2 - b^2 = 2a(a + b) = a \cdot \frac{4}{P_{2n}} = \frac{4}{p_nP_{2n}}. $$
Do đó $p_{2n}^2 = p_nP_{2n}$.
:::

::: solution exr:arch-p96
Một chương trình ngắn cho các giá trị sau. Chúng khớp với @ex:arch-perimeters.

| $n$ | $P_n$ | $p_n$ | $P_n - p_n$ |
| --- | --- | --- | --- |
| $12$ | $3.215390$ | $3.105829$ | $0.109562$ |
| $24$ | $3.159660$ | $3.132629$ | $0.027031$ |
| $48$ | $3.146086$ | $3.139350$ | $0.006736$ |
| $96$ | $3.142715$ | $3.141032$ | $0.001683$ |

Mỗi lần nhân đôi chia độ rộng cho khoảng $4$.
:::

::: solution exr:arch-lever-integrals
Tiếp tuyến tại $C$ có hệ số góc $-2$, nên nó là $y = 2 - 2x$, và nó cắt đường thẳng $x = -1$ tại $F = (-1, 4)$. Đỉnh là $B = (0, 1)$. Đường thẳng $CB$ là $y = 1 - x$, và nó cắt $AF$ tại $K = (-1, 2)$. Khi đó $H = K + (K - C) = (-3, 4)$, ở khoảng cách ngang $2$ tới $K$.

Phía trên điểm $x$, lát của mảnh là $s(x) = 1 - x^2$, và lát của tam giác $CFA$ là $t(x) = 2 - 2x$. Điểm giữa của lát của tam giác là $(x, 1 - x)$, nằm trên đường thẳng $CK$, ở khoảng cách ngang $x + 1$ tới $K$. Các lát cân bằng:
$$ 2\,s(x) = 2(1 - x)(1 + x) = (x + 1)\,t(x). $$
Theo định lý cơ bản, $\int_{-1}^{1} (x + 1)(2 - 2x)\,dx = \int_{-1}^{1} 2(1 - x^2)\,dx = \frac83$. Vậy $2 \int_{-1}^{1} s(x)\,dx = \frac83$, và mảnh có diện tích $\frac43$. Tam giác $CFA$ có diện tích $\frac12 \cdot 4 \cdot 2 = 4$, và tam giác $ABC$ có diện tích $1$.
:::

::: solution exr:arch-spiral-60
Cạnh ở góc $60^\circ$ cắt đường xoắn ốc ở chỗ $\theta = \pi/3$, nên $OQ = \frac13$. Đường tròn có bán kính $\frac19$, và nó cắt vòng thứ nhất ở chỗ $\theta/\pi = \frac19$, nên tại $\theta = \pi/9$, tức là $20^\circ$.

Điểm $O$, đường thẳng ban đầu và điểm $(-1, 0)$ ở cuối nửa vòng đầu tiên cho một đơn vị. Khi đó đường tròn bán kính $\frac19$ dựng được. Giả sử rằng thước kẻ và compa có thể tìm được điểm $R$ của nó trên đường xoắn ốc. Khi đó chúng có thể vẽ tia $OR$ ở góc $20^\circ$, và vì vậy chia ba được góc $60^\circ$, một góc dựng được. Theo @thm:rcc-trisection, điều này không thể xảy ra.
:::

::: solution exr:arch-neusis-exists
Vì $x < 45^\circ$, ta có $\cos^2 x > \frac12$ và $OC = 2r\cos x > r$, nên $C$ nằm bên ngoài đường tròn. Gọi $B$ là điểm của đường tròn, ở phía của $DE$ có $A$, với $\angle BOC = x$. Theo định lý côsin,
$$ BC^2 = r^2 + 4r^2\cos^2 x - 2 \cdot r \cdot 2r\cos x \cdot \cos x = r^2. $$
Vậy $BC = r$. Đường thẳng $CB$ cắt đường tròn tại $B$ và tại một điểm thứ hai $A'$, cả hai đều nằm trên tia từ $C$ qua $B$. Theo phương tích của điểm $C$, $CB \cdot CA' = OC^2 - r^2 = r^2(4\cos^2 x - 1)$. Vậy $CA' = r(4\cos^2 x - 1) > r = CB$, và $B$ nằm giữa $C$ và $A'$. Bây giờ @prop:arch-neusis-trisect cho $\angle A'OE = 3x = \angle AOE$. Điểm $A'$ nằm cùng phía của $DE$ với $B$ và $A$, nên $A' = A$.

Tại $135^\circ$, ta có $x = 45^\circ$ và $CA' = r = CB$. Đường thẳng tiếp xúc với đường tròn tại $B$, và $A = B$, nên không có dây cung $AB$ nào.
:::

::: solution exr:arch-parabola-cone
Ở đây $\sin\alpha = \frac35$ và $\cos\alpha = \frac45$. Vậy $P = (-3, 0, 4)$ và $u = (\frac35, 0, \frac45)$. Điểm $P + xu + ye_2$ có $x_1 = \frac35 x - 3$, $x_2 = y$ và $x_3 = 4 + \frac45 x$. Hình nón là $x_1^2 + x_2^2 = \frac{9}{16}x_3^2$, nên
$$ y^2 = 9\Big(1 + \frac{x}{5}\Big)^2 - 9\Big(\frac{x}{5} - 1\Big)^2 = \frac{36}{5}x. $$
Vậy $\ell = \frac{36}{5}$. Điều này khớp với $4s\sin^2\alpha = 4 \cdot 5 \cdot \frac{9}{25}$. Tại $x = 5$, ta được $y^2 = 36$, và các tung độ là $y = \pm 6$.
:::

::: solution exr:arch-hyperbola
Tính chất đặc trưng trở thành
$$ y^2 = \frac{2b^2}{a}x + \frac{b^2}{a^2}x^2 = \frac{b^2}{a^2}(x^2 + 2ax) = \frac{b^2}{a^2}\big((x + a)^2 - a^2\big). $$
Với $X = x + a$, đây là $y^2 = \frac{b^2}{a^2}(X^2 - a^2)$, nghĩa là $X^2/a^2 - y^2/b^2 = 1$. Đỉnh $P$ nằm tại $X = a$, và $P'$ tại $x = -d$ nằm tại $X = -a$.
:::

::: solution exr:arch-fact3
Kế hoạch là chỉ ra rằng khoảng chênh giữa đa giác và hình tròn mất nhiều hơn một nửa sau mỗi lần nhân đôi. Khi đó @lem:eucl-x1 làm cho khoảng chênh nhỏ hơn $e$. Ta dùng tính cộng được của diện tích, và dùng rằng một miền nằm trong một miền khác có diện tích nhỏ hơn, như Archimedes làm.

Các đa giác nội tiếp. Gọi $g_k$ là $C$ trừ diện tích của đa giác đều $4 \cdot 2^k$ cạnh nội tiếp. Khoảng chênh $g_k$ gồm các hình viên phân trên các cạnh. Lấy một cạnh $AB$, gọi $E$ là điểm giữa của cung của nó, và vẽ tiếp tuyến tại $E$. Tiếp tuyến này song song với $AB$. Cung nhỏ hơn một nửa đường tròn, nên hình viên phân nằm trong hình chữ nhật trên $AB$ có cạnh kia nằm trên tiếp tuyến. Lần nhân đôi thêm vào tam giác $AEB$, tam giác này bằng một nửa hình chữ nhật đó. Tiếp tuyến chỉ cắt đường tròn tại $E$, nên hình viên phân nhỏ hơn hình chữ nhật. Vậy tam giác lớn hơn một nửa hình viên phân, và $g_{k+1} < g_k/2$.

Các đa giác ngoại tiếp. Gọi $G_k$ là diện tích của đa giác đều $4 \cdot 2^k$ cạnh ngoại tiếp trừ $C$. Lấy một đỉnh $T$, với các tiếp điểm $A$ và $B$ trên hai cạnh của nó. Gọi $E$ là điểm giữa của cung $AB$. Theo tính đối xứng, $E$ nằm trên $OT$, và tiếp tuyến tại $E$ vuông góc với $OT$. Cho tiếp tuyến này cắt $TA$ tại $F$ và cắt $TB$ tại $G$. Lần nhân đôi cắt đi tam giác $TFG$ tại mỗi đỉnh. Các tiếp điểm của đa giác mới cách đều nhau, nên nó là đa giác đều, với số cạnh gấp đôi.

Tam giác $TEF$ có một góc vuông tại $E$, nên $TF > FE$. Hai tiếp tuyến từ $F$ bằng nhau, nên $FE = FA$, và $TF > FA$. Các tam giác $TEF$ và $AEF$ có chung đỉnh $E$ và có các đáy $TF$ và $FA$ trên một đường thẳng, nên tam giác $TEF$ lớn hơn. Miền nằm giữa $FA$, $FE$ và cung $AE$ nằm trong tam giác $AEF$. Vậy tam giác $TEF$ lớn hơn một nửa miền nằm giữa $TA$, $TE$ và cung $AE$. Điều tương tự đúng ở phía của $B$. Vậy $G_{k+1} < G_k/2$.

Cho $e > 0$, @lem:eucl-x1 cho một $k$ với $g_k < e$ và một $j$ với $G_j < e$. Khi đó đa giác $4 \cdot 2^k$ cạnh nội tiếp và đa giác $4 \cdot 2^j$ cạnh ngoại tiếp thỏa mãn sự kiện 3.
:::

::: solution exr:arch-convergence
Ta có $P_n - p_n = n\tan\theta - n\sin\theta = n\tan\theta\,(1 - \cos\theta)$. Với $n \ge 6$, ta có $0 < \theta \le \pi/6$, nên $\cos\theta \ge \sqrt3/2$. Cùng với $\sin\theta \le \theta$, điều này cho $\tan\theta \le 2\theta/\sqrt3$. Ngoài ra $1 - \cos\theta = 2\sin^2(\theta/2) \le \theta^2/2$. Do đó
$$ P_n - p_n \le n \cdot \frac{2\theta}{\sqrt3} \cdot \frac{\theta^2}{2} = \frac{n\theta^3}{\sqrt3} = \frac{\pi^3}{\sqrt3\,n^2}. $$
Vì $\pi < 3.1416$, ta có $\pi^3 < 31.01$ và $\pi^3/\sqrt3 < 17.91 < 18$. Như trong chứng minh của @thm:arch-pi-bounds, $p_n < \pi < P_n$. Vậy $0 < P_n - \pi < 18/n^2$ và $0 < \pi - p_n < 18/n^2$, và cả hai dãy đều tiến tới $\pi$.
:::

::: solution exr:arch-multitude
Bài tập này là bài mở, và câu trả lời phụ thuộc vào cách đọc của bạn. Đây là những điểm cần kiểm tra.

1. Lập luận cần các phần tử của mỗi cặp nhóm đối tượng được ghép với nhau từng cái một. Theo cách đọc của bài báo, mỗi đường thẳng của hình chữ nhật và tam giác của nó trong hình lăng trụ đến từ một mặt phẳng cắt (p. 25).
2. Riêng việc bằng nhau về số lượng không thể cho một tỉ số của các diện tích hoặc các thể tích. Theo nghĩa hiện đại, một đoạn thẳng ngắn và một đoạn thẳng dài có số điểm bằng nhau, nhưng độ dài của chúng khác nhau. Vậy lập luận cũng cần một quan hệ giữa các phần tử được ghép, và một bước đi từ các phần tử tới các toàn thể. Tìm chỗ mà văn bản của Heath và bài báo thực hiện bước này.
3. Một người đọc hiện đại có thể thêm vào một song ánh, lực lượng bằng nhau, hoặc một tích phân biến các đường thẳng thành một diện tích. Văn bản ủng hộ một phép ghép. Bài báo viết “gần như thể chúng có số” (p. 26), nên nó không ủng hộ một lý thuyết về các bản số. Nói ra những điều thêm vào nào mà văn bản bị hư hại không thể quyết định.
:::
