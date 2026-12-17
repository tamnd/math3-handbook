---
title: Đa giác đều
source: content/S23-vectors-and-complex-numbers/10-roots-of-unity/04-polygons.md
source_hash: "1ae87cd8"
translator: agent
reviewed_by: ""
---

Các căn của đơn vị cho ta những đa giác đều có tâm $0$ và một đỉnh tại $1$. Một đa giác đều trong hình vẽ có thể có tâm ở bất kỳ đâu và có thể bị xoay theo bất kỳ cách nào. Số phức xử lý trường hợp này bằng một phép trừ và một phép nhân.

## Đa giác đều khi biết tâm và một đỉnh

Cho một đa giác đều có $n$ cạnh, tâm $c$ và một đỉnh $v$. Tịnh tiến mặt phẳng theo $-c$, để tâm đến $0$ và đỉnh đến $v - c$. Bây giờ các đỉnh là các căn bậc $n$ của $(v - c)^n$, và theo @thm:uni-nth-roots, chúng là $(v - c)\,\omega^k$. Tịnh tiến ngược lại theo $c$. Các đỉnh của đa giác, theo thứ tự ngược chiều kim đồng hồ, là
$$ c + (v - c)\,\omega^k, \qquad k = 0, 1, \dots, n - 1. $$ {#eq:uni-polygon}

::: example ex:uni-square-centre
Một hình vuông có tâm $c = 1 + i$ và một đỉnh $3 + i$. Tìm các đỉnh còn lại của nó.

Ở đây $n = 4$, $\omega = i$ và $v - c = 2$. Theo @eq:uni-polygon, các đỉnh là $1 + i + 2i^k$:
$$ 3 + i, \qquad 1 + 3i, \qquad -1 + i, \qquad 1 - i. $$
Mỗi mũi tên từ tâm đến một đỉnh là ảnh của mũi tên đứng trước nó qua phép quay $90^\circ$, tức là mũi tên trước nhân với $i$ (@fig:unity-square-centre).
:::

::: figure fig:unity-square-centre {fig=s23-unity-square-centre width=0.5}
Hình vuông có tâm $c = 1 + i$ và một đỉnh $3 + i$. Mũi tên từ $c$ đến đỉnh kế tiếp bằng mũi tên từ $c$ đến $3 + i$ nhân với $i$.
:::

## Các cạnh quay dần

Hãy đi quanh một đa giác đều có $n$ cạnh theo chiều ngược chiều kim đồng hồ. Tại mỗi đỉnh, bạn rẽ trái cùng một góc, và sau $n$ lần rẽ, bạn lại quay mặt về hướng ban đầu. Vậy mỗi lần rẽ là một góc $\frac{2\pi}{n}$, và mỗi cạnh, xem như một mũi tên, bằng cạnh đứng trước nó nhân với $\omega$. Với các đỉnh $a_0, a_1, \dots, a_{n - 1}$ theo thứ tự ngược chiều kim đồng hồ,
$$ a_{k + 1} - a_k = \omega\,(a_k - a_{k - 1}). $$
Với tam giác, quy tắc này cho một phép kiểm tra chỉ gồm một phương trình.

::: proposition prop:uni-equilateral (Tam giác đều)
Cho $a$ và $b$ là hai số phức khác nhau, $c$ là một số phức, và $\omega = \cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}$. Tam giác có các đỉnh $a$, $b$, $c$ theo thứ tự ngược chiều kim đồng hồ là tam giác đều khi và chỉ khi
$$ a + \omega b + \omega^2 c = 0. $$ {#eq:uni-equilateral}
:::

::: proof
Trước hết ta chứng minh rằng tam giác là tam giác đều và có thứ tự ngược chiều kim đồng hồ khi và chỉ khi $c - b = \omega\,(b - a)$. Nếu tam giác đều và có thứ tự ngược chiều kim đồng hồ thì tại $b$, đường đi từ $a$ rẽ trái (@fig:unity-equilateral) một góc $\frac{2\pi}{3}$, và các cạnh có độ dài bằng nhau. Do đó $c - b$ là ảnh của $b - a$ qua phép quay $\frac{2\pi}{3}$, tức là $\omega\,(b - a)$. Ngược lại, giả sử $c - b = \omega\,(b - a)$. Khi đó $|c - b| = |b - a|$, và đường đi rẽ trái tại $b$. Theo @thm:uni-sum-zero, $1 + \omega = -\omega^2$, nên
$$ a - c = -(b - a) - (c - b) = -(1 + \omega)(b - a) = \omega^2\,(b - a), $$
và ta cũng có $|a - c| = |b - a|$. Vậy cả ba cạnh bằng nhau.

Tiếp theo, $c - b = \omega\,(b - a)$ tương đương với $\omega a - (1 + \omega)\,b + c = 0$, tức là $\omega a + \omega^2 b + c = 0$. Nhân với $\omega^2 \ne 0$ và dùng $\omega^3 = 1$ và $\omega^4 = \omega$: ta được $a + \omega b + \omega^2 c = 0$.
:::

::: lean prop:uni-equilateral
:::

::: figure fig:unity-equilateral {fig=s23-unity-equilateral width=0.55}
Một tam giác đều $a$, $b$, $c$ theo thứ tự ngược chiều kim đồng hồ. Tại mỗi đỉnh, đường đi rẽ trái một góc $\frac{2\pi}{3}$, nên mỗi cạnh bằng cạnh đứng trước nó nhân với $\omega$.
:::

::: example ex:uni-third-vertex
Tìm điểm $c$ sao cho $0$, $2$, $c$ là một tam giác đều theo thứ tự ngược chiều kim đồng hồ.

Theo chứng minh của @prop:uni-equilateral, $c = b + \omega\,(b - a)$ với $a = 0$ và $b = 2$. Vậy
$$ c = 2 + 2\omega = 2 + 2\left(-\frac{1}{2} + \frac{\sqrt{3}}{2}\,i\right) = 1 + \sqrt{3}\,i. $$
Chiều cao của tam giác đều cạnh $2$ là $\sqrt{3}$, khớp với kết quả trên.
:::

::: pitfall pit:uni-orientation (Hai tam giác chung một cạnh)
Có hai tam giác đều nhận đoạn từ $a$ đến $b$ làm cạnh: mỗi tam giác nằm ở một phía của đường thẳng $ab$. Công thức $c = b + \omega\,(b - a)$ cho tam giác nằm bên trái mũi tên từ $a$ đến $b$, với $a$, $b$, $c$ theo thứ tự ngược chiều kim đồng hồ. Tam giác kia là $c' = b + \overline{\omega}\,(b - a)$. Khi kiểm tra bằng @eq:uni-equilateral, phải lấy các đỉnh theo thứ tự ngược chiều kim đồng hồ; với thứ tự kia, hãy dùng $a + \omega c + \omega^2 b = 0$.
:::

## Ngũ giác đều

Giá trị của $\cos 72^\circ$ trong @eq:uni-cos72 cho ta độ dài cạnh của ngũ giác đều nội tiếp đường tròn đơn vị.

::: example ex:uni-pentagon-side
Cho $\omega = \cos 72^\circ + i\sin 72^\circ$, và gọi $s = |1 - \omega|$ là độ dài cạnh của ngũ giác đều tạo bởi các căn bậc năm của đơn vị. Khi đó
$$ s^2 = (1 - \omega)(1 - \overline{\omega}) = 1 - (\omega + \overline{\omega}) + \omega\overline{\omega} = 2 - 2\cos 72^\circ = 2 - \frac{\sqrt{5} - 1}{2} = \frac{5 - \sqrt{5}}{2}. $$
Vậy $s = \sqrt{\frac{5 - \sqrt{5}}{2}} \approx 1.176$ (@fig:unity-pentagon).
:::

::: figure fig:unity-pentagon {fig=s23-unity-pentagon width=0.5}
Ngũ giác đều tạo bởi các căn bậc năm của đơn vị. Chân đường vuông góc hạ từ $\omega$ xuống trục thực nằm tại $\cos 72^\circ = \frac{\sqrt{5} - 1}{4}$, và độ dài cạnh là $s = \sqrt{(5 - \sqrt{5})/2}$.
:::

::: remark rem:uni-construct (Thước và compa)
Số $\frac{\sqrt{5} - 1}{4}$ nhận được từ các số tự nhiên bằng bốn phép tính và một lần lấy căn bậc hai. Những độ dài loại này dựng được bằng thước và compa. Do đó ngũ giác đều dựng được bằng các dụng cụ này: đánh dấu $\cos 72^\circ$ trên trục thực, rồi đi thẳng lên đến đường tròn đơn vị. Khi còn là sinh viên, trước năm 1798, Gauss đã phát hiện rằng $\cos\frac{2\pi}{17}$ cũng chỉ cần các căn bậc hai, nên đa giác đều 17 cạnh cũng dựng được [@oconnor1996b]. Với một số số cạnh khác, chẳng hạn 7, thì không dựng được [@stillwell2010]. Chứng minh điều này cần đến phần đại số của một tập sau.
:::

::: check chk:uni-polygons
1. Một hình vuông có tâm $0$ và một đỉnh $1 + 2i$. Tìm các đỉnh còn lại của nó.
2. Dùng @eq:uni-equilateral để kiểm tra xem $0$, $2$, $1 + \sqrt{3}\,i$ có phải là một tam giác đều hay không.
3. Một tam giác đều có tâm $0$ và một đỉnh $2i$. Tìm các đỉnh còn lại của nó.
:::
